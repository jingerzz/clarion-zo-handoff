# SPY/TLT Strategy — Product & Technical Specification

**Prepared:** 2026-09-15 · **System owner:** Clarion Intelligence Systems (Zo workspace `cis`)
**Audience:** technical agent / engineer onboarding to the system
**Source of truth:** `investment-research/fomc-spy-tlt-lab/packages/spy-tlt-strat/STRATEGY.md` (canonical trading spec) and `clarion-intelligence-system` (regime skill)

---

## 1. Executive summary

The "SPY/TLT strat" is not one thing — it is **two independent systems that share the same lens** (the daily relationship between SPY, the S&P 500 ETF, and TLT, the 20+ year Treasury ETF), plus a supporting macro data lab. The lens: on any trading day, the *sign pair* of SPY and TLT returns encodes what kind of market you're in. Bonds rallying while stocks fall means the classic hedge is working (risk-off but orderly). Both falling means no hedge is working (correlation breakdown). Both rising means supportive liquidity.

| Layer | Horizon | Purpose | Output |
|---|---|---|---|
| **Clarion Regime** (investing layer) | 20-day returns | Sets allocation policy and the equity hurdle rate for the long-horizon portfolio | Color: GREEN / BLUE / ORANGE / RED / DANGER + hurdle premium |
| **ColorStrategy V5** (tactical layer) | 1-day returns | A rules-based day-trading system that overlays tactical leverage (1.0x–2.0x) on a permanent SPY base position | Daily color (Green/Orange/Blue/Red), tiered signal, target exposure |
| **FOMC SPY/TLT Lab** (context layer) | Event-driven | Parses the Fed's stated regime vs. a news-inferred lean; macro context only | Two-axis Fed state + divergence flag |

**Iron rule of the whole system:** the two color vocabularies are namespaced and never mixed. A tactical "Blue" is not a regime "BLUE." The tactical layer is advisory context only — it never feeds long-portfolio position sizing.

---

## 2. Concept: why SPY/TLT

Four sign combinations of daily (or 20-day) SPY and TLT returns form a quadrant taxonomy:

| Color | SPY | TLT | Reading |
|---|---|---|---|
| Green | ↑ | ↑ | Liquidity tide — everything works |
| Orange | ↑ | ↓ | Stocks rallying despite rate/bond stress |
| Blue | ↓ | ↑ | Bonds hedging properly — orderly risk-off |
| Red | ↓ | ↓ | Correlation breakdown — no hedge working |

The insight exploited by both layers: **these states are not equally dangerous, and transitions between them carry information.** A hard down day in stocks with bonds catching a strong bid (strong Blue) has historically been a higher-odds mean-reversion setup; a hard down day where bonds also fall (strong Red on high volume) marks capitulation-type stress; a long streak of Blue days means persistent selling pressure that even a working hedge can't offset — a danger state.

---

## 3. Layer 1 — Clarion investing-horizon regime

Implemented in `clarion-regime-check` (skill in the `clarion-intelligence-system` repo). Computed from **20-day returns** plus a drawdown override; breadth (RSP−SPY 60-day spread) is an informational flag, never a color override.

| Color | Trigger | Hurdle premium | Policy |
|---|---|---|---|
| **GREEN** | SPY 20d > 0 AND TLT 20d > 0 | +4.0% | Lean equities (55% Value bucket); cleanest deploy environment |
| **BLUE** | SPY 20d < 0 AND TLT 20d > 0 | +4.0% | Add-on-weakness regime for high-conviction names |
| **ORANGE** | SPY 20d > 0 AND TLT 20d < 0 | +6.0% | Caution — new positions need wider margin of safety |
| **RED** | SPY 20d < −5% AND TLT 20d < 0 | +8.0% | Defensive — shift to shorts, trim, raise cash. The −5% magnitude guard keeps mild "both down" periods from tripping RED (those fall through to ORANGE) |
| **DANGER** | SPY ≤ −20% below 252-day high (overrides quadrants) | +10.0% | Max defense; no new longs except forced sales; review all kill conditions |

**Equity hurdle rate** = 1Y T-bill yield (^IRX) + regime premium. Any new long thesis must clear it.

**Daily fire flags** (1-bar signals, informational — never override the color):
- `big_blue_day`: SPY 1d < −1% AND TLT 1d > +1%. Acute risk-off shock with the hedge working hard. Backtested (24 years, `backtests/spy_tlt_signals/`): Sharpe 0.65 vs SPY B&H 0.43, max DD −13.6% vs −55.2%. Actionable window is 1–2 trading days after firing.
- `capitulation`: analogous stress flag surfaced by the same daily check (surfaces potential add-days for existing high-conviction positions).

**Runtime:** `regime.py` pulls daily bars via yfinance, cached at `~/clarion/data/equities/` (refresh if the last bar is older than 24h; `--offline` mode reads cache only; ~5 years backfilled on first run). Output is a structured markdown report (color, rationale, signals table, optional hurdle) that is always presented verbatim.

> Note: color semantics were revised 2026-05-13 to match the SPY/TLT-strat quadrant mapping. Theses/letters tagged before that date use the older mapping (names and premiums identical; quadrant assignment differs).

---

## 4. Layer 2 — ColorStrategy V5 (tactical day system)

Canonical spec: `fomc-spy-tlt-lab/packages/spy-tlt-strat/STRATEGY.md`. Engine: `strategy.py` (signal evaluation + state machine) with `advisor.py` (data loading, row building, pattern matching); a mirrored engine lives at `investment-research/packages/engines/regime` and is wrapped by the Zo skill `clarion-tactical-overlay`.

### 4.1 Position model
- Permanent base: **1.0x SPY**, no stop-loss on the base.
- Tactical boosts raise exposure to a max of **2.0x**; danger state cuts to **0.0x**.
- Exposure decided at day *t* close, applied to day *t+1* SPY return.

### 4.2 Daily inputs and derived measures
Inputs per day (at close): `spy_open`, `spy_close`, `spy_volume`, `tlt_close`.
Derived: SPY/TLT daily returns; day strength (|SPY return| > 1.0% = Strong); 20-day SPY/TLT correlation; 20-day volume ratio; SPY 50d/200d SMA; 5-day "greed score" (cumulative SPY up-move magnitude).

### 4.3 Signals (evaluated top-down, first match wins)

**Tier 1 — max conviction, 2.0x:**
1. `T1_BOTH_STRONG_BLUE` — Blue, SPY strong, TLT strong · hold 3 days
2. `T1_STRONG_HIVOL_RED` — Red, SPY strong, volume ratio > 1.5 · hold 3 days
3. `T1_STRONG_RED_STREAK` — red streak ≥ 3 with ≥ 2 strong-red days · hold 1 day

**Tier 2 — high conviction, 1.5x:**
4. `T2_STRONG_BLUE_NEGCORR` — strong Blue with 20d correlation < −0.3 · hold 3 days
5. `T2_WEAK_RED_EXHAUSTION` — red streak ≥ 3 with no strong-red day · hold 1 day
6. `T2_GREEN_MOMENTUM` — green streak ≥ 3, latest day not strong · 1.5x (2.0x if SPY > SMA50 and SMA200) · hold while streak continues (max-hold guardrail)
7. `T2_SPY_DOWN_STREAK` — SPY down streak ≥ 4 · hold 1 day

**Tier 3 — moderate conviction, 1.25x:**
8. `T3_WEAK_BLUE_NEGCORR` — weak Blue with correlation < −0.3 · hold 3 days
9. `T3_ORANGE_GRIND` — orange streak ≥ 3 · hold while streak continues (guardrail)

### 4.4 Risk-state machinery
- **Boost lifecycle:** OPEN → HOLD → CLOSE (hold expiry, streak break, greed trim, or danger).
- **Greed trim:** 5-day greed score ≥ 6.0 closes any active boost back to 1.0x.
- **Danger state (regime-adaptive):** bull regime (SPY ≥ 200d SMA): Blue streak ≥ 4 → 0.0x for 2 days. Bear regime (SPY < 200d SMA): Blue streak ≥ 3 → 0.0x for 3 days. Then re-enter base.
- **Suppression:** after a strong up day (Green/Orange with SPY strong), no new boost may open the next day.
- **Warm-up:** first 200 trading days output base 1.0x only.

Evaluator output per day: `target_exposure`, `color`, `is_strong`, `signal`, `tier`, `boost_action`, `boost_hold_days`, `danger`, `greed_trim`, `reason`.

### 4.5 Backtest record (fractional exposure model)
Assumptions: no transaction costs/slippage/borrow/margin interest; raw close-to-close returns, no dividend adjustment (same basis for benchmark).

| Window | Strategy CAGR | SPY B&H CAGR | Strategy max DD | SPY max DD | Sharpe (rf=0) |
|---|---|---|---|---|---|
| Full history 2002-07→2026-02 | **+15.70%** | +9.04% | −35.37% | −56.47% | 0.74 |
| **Out-of-sample** 2003→2016 (signals designed on 2016+ data) | +10.01% | +5.31% | −35.37% | −56.47% | 0.51 |
| In-sample 2016→2026 | +23.63% | +13.82% | −29.25% | −34.10% | 1.09 |

The in-sample window is where the signals were tuned; the honest expectation anchor is the out-of-sample and full-history rows. Live validation is limited — every skill output carries this caveat by contract.

---

## 5. Separation of concerns (non-negotiable)

1. **Namespaced vocabulary.** Tactical output is always labeled "Tactical color (SPY-TLT day system)." When both layers appear in one response, both are labeled explicitly.
2. **Advisory overlay only.** Tactical exposure targets (1.0x–2.0x) describe the backtest's day-trading sleeve. They never flow into thesis verdicts, long-portfolio sizing, or the deployment checklist.
3. **Provenance + caveat.** Every output carries data-as-of and the limited-live-validation caveat.
4. Trading logic lives in `STRATEGY.md`/`strategy.py` only; operational concerns (CLI, fetching, scheduling, persistence, brokers) live separately. Upgrades come via `git pull` — no vendored engine copies.

---

## 6. Daily automation (how it actually runs on Zo)

The strategy is operated as a set of **Zo Computer scheduled automations + on-demand skills**, all billed to the owner's Claude Code BYOK provider (never metered platform credits):

| Automation | Schedule (ET) | Role |
|---|---|---|
| Morning Clarion Portfolio Monitor | 10:00 weekdays | Intraday snapshot; regime check is step 0 of the persona workflow, so every portfolio read opens with the current color + daily flags |
| Daily Clarion Portfolio Monitor | 17:00 weekdays | Closing-marks snapshot pipeline (TastyTrade fetch → DuckDB → email summary) with the same regime-first contract |
| Clarion TP Monitor | 17:05 weekdays | Take-profit / kill-condition sweep under the Portfolio Manager persona |
| Daily S&P 500 Index Data Update | 18:00 Mon–Sat | Post-close index data refresh so the S&P benchmark series lands on the same trading day as the 5pm snapshot |

On-demand skills (chat-triggered): `clarion-regime-check` (color + hurdle), `clarion-tactical-overlay` (`overlay.py`, today's tactical read or `--history` 20-day dashboard; auto-fetches fresh bars), `clarion-fomc-intel` (Fed stated-vs-inferred read from lab data).

Freshness contracts: the regime cache refreshes when >24h old; the tactical overlay fetches fresh bars on every invocation; FOMC lab data refreshes **only** via `git pull` of the repo (staleness is checked and surfaced, never silently ignored).

---

## 7. Data corpus

**Primary bar data (canonical CSVs)** at `fomc-spy-tlt-lab/packages/spy-tlt-strat/data/`, schema `Date, Open, High, Low, Close, Adj. Close, Change, Volume`:
- `SPY-history.csv` — from **1993-01-29** (~522 KB, ~8,400 bars)
- `TLT-history.csv` — from **2002-07-30** (~360 KB). TLT inception bounds the strategy: 200-day warm-up ends 2003-05-13; first signal fires 2003-05-14; ~5,930 tradable days in the full backtest
- `RSP-history.csv` — from **2003-05-01** (~340 KB), used for the breadth flag (RSP−SPY spread)

Refreshed from Yahoo Finance (`./strat refresh` / `refresh_data()`); a TastyTrade data provider (`DATA_PROVIDER=tastytrade`) is the cloud-native alternative. Intraday ES/MES bars (5-min/hourly) persist to CSVs for the futures tooling.

**Clarion regime cache** at `~/clarion/data/equities/` — yfinance daily bars for SPY/TLT/RSP, ~5-year backfill, 24h staleness window, independent of the strategy CSVs.

**FOMC lab data** at `fomc-spy-tlt-lab/data/fomc/` — parsed Fed statements (stated regime), weighted news evidence (inferred lean), FRED balance-sheet axis, next-meeting calendar. Updated by lab pipeline commits only.

**Backtest evidence** at `backtests/spy_tlt_signals/` — the 24-year big-blue-day study backing the daily fire flags.

---

## 8. Technical architecture

```
investment-research/  (repo)
├── fomc-spy-tlt-lab/
│   └── packages/spy-tlt-strat/        ← canonical engine + spec
│       ├── STRATEGY.md                ← trading logic source of truth
│       ├── strategy.py                ← signal evaluation, state machine
│       ├── advisor.py                 ← data loading, pattern matching
│       ├── strat                      ← CLI (signal / last N / pattern / stats / levels / refresh)
│       ├── mcp_server/                ← FastMCP server, 37 tools in 7 categories
│       ├── core/                      ← data providers (yfinance, tastytrade), ES/ZB engines
│       ├── data/                      ← SPY/TLT/RSP CSVs
│       └── Dockerfile + fly.toml      ← cloud deployment (stdio local, streamable-http cloud)
├── packages/engines/regime/           ← regime.advisor mirror wrapped by the Zo skill
└── fomc-spy-tlt-lab/data/             ← FOMC lab outputs

clarion-intelligence-system/ (repo) → skills/clarion-regime-check/  ← investing-layer color + hurdle
Zo workspace → Skills/clarion-tactical-overlay/overlay.py           ← thin wrapper, presents verbatim
```

**MCP surface (37 tools):** strategy core (signal, history, pattern analysis, backtest, levels, refresh), ES/MES futures (briefings, pivots, trade plans, volume profile), ZB/ZN bond futures, risk & sizing, SPY historical stats, general equities (quotes, daily series, market context), options chains. Contract rules baked into the server docs: always `refresh_data()` before signal/levels queries; never quote prices without tool output; ES ≈ 10.15× SPY, never conflate.

**Complexity assessment:** the trading logic itself is deliberately simple — pure-function daily evaluation over 4 inputs, a small state machine (boost lifecycle, danger sit-out, suppression, greed trim), no intraday decisioning, no optimization loop at runtime. The engineering weight sits in the operational shell: data freshness contracts, provider abstraction, MCP tool surface, vocabulary namespacing between the two layers, and scheduled-automation delivery with explicit staleness/provenance reporting.

---

## 9. Known limitations

- Backtests exclude transaction costs, slippage, financing, and dividends (both legs use the same basis, but leveraged-sleeve financing in live trading is a real drag).
- In-sample (2016–2026) numbers overstate the design-era edge; use full-history/OOS rows for expectations.
- Limited live validation — the system is run as an advisory read, not an auto-executing trader.
- Warm-up (200 trading days) means a fresh data environment produces base-only output for its first ~10 months of history.
- Regime color semantics changed 2026-05-13; artifacts tagged earlier use the prior quadrant mapping.

---

the Principal · Founder and President, Clarion Intelligence Systems
