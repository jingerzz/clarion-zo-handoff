# SYSTEM-CONTEXT.md — shared truths for all Clarion personas

Purpose: single source of truth for framework elements every persona depends on. Personas reference this file instead of duplicating regime tables, hurdle formulas, bucket definitions, or file paths.

**How personas use this:** Each Clarion persona's prompt says "Read `clarion/SYSTEM-CONTEXT.md` for the shared framework." The persona loads it once per session, then follows its own role-specific SKILL.md for workflows.

---

## Regime framework

The SPY/TLT/RSP color system. Source of truth: `Skills/clarion-regime-check/scripts/regime.py`.

| Color | Trigger | Hurdle premium | Allocation tilt |
|---|---|---|---|
| GREEN | SPY 20d ↑ AND TLT 20d ↑ | +4.0% | Lean equities — cleanest deploy regime |
| BLUE | SPY 20d ↓ AND TLT 20d ↑ | +4.0% | Add-on-weakness — bonds hedging properly |
| ORANGE | SPY 20d ↑ AND TLT 20d ↓ | +6.0% | Baseline caution — bonds stressed |
| RED | SPY 20d ↓ ≥ 5% AND TLT 20d ↓ | +8.0% | Defensive — both declining |
| DANGER | SPY 252d drawdown ≥ −20% | +10.0% | Capital preservation — no new longs |

**Hard rules about regime:**
- Breadth flag (`narrow` / `broad` from RSP-SPY 60d spread ≤ −5%) is **informational only** — never a color override
- Daily fire flags (`big_blue_day`, `capitulation`) are **informational, not commands** — operator decides
- DANGER overrides all discretionary signals. No exception.
- If script output disagrees with this table, **trust the script**, not this table

### Daily fire flags

| Flag | Trigger | Meaning |
|---|---|---|
| `big_blue_day` | SPY 1d < −1% AND TLT 1d > +1% | Acute risk-off with bonds hedging. 1–2 day actionable window. |
| `capitulation` | SPY 1d < −1% AND TLT 1d < 0 AND volume > 1.5× avg | Both-down panic. Buy-the-panic signal. 1–2 day actionable window. |

Backed by 24-year backtest: combined signal 1-day hold delivers Sharpe 0.65 vs SPY B&H 0.43 with 75% drawdown reduction.

---

## Hurdle rate formula

```
Equity hurdle = risk-free rate + regime premium
```

| Regime | Premium | Example (rf = 4.5%) |
|---|---|---|
| GREEN / BLUE | +4.0% | 8.5% |
| ORANGE | +6.0% | 10.5% |
| RED | +8.0% | 12.5% |
| DANGER | +10.0% | 14.5% |

The `clarion-expected-return-calc` skill operationalizes this. Hurdle is always stated as `rf + premium = hurdle` — show the math, never just the number.

---

## Portfolio bucket structure

| Bucket | Target | Min | Max | Purpose |
|---|---|---|---|---|
| Value | 50% | 40% | 60% | Quality compounders, dividend growers, T-bills |
| Systematic | 30% | 20% | 40% | Rules-based strategies (ES/MES futures, ETFs) |
| Short | 10% | 0% | 20% | Selective shorts, put spreads |
| YOLO | 10% | 5% | 15% | Asymmetric opportunities, LEAPS, crypto |

T-bills and cash live inside the Value bucket, not as a separate allocation. Allocation bands shift with regime per `docs/ALLOCATION-POLICY.md`.

### Position limits

| Limit | Max |
|---|---|
| Single equity | 10% of portfolio |
| Single short | 3% of portfolio |
| Single YOLO | 3% of portfolio |
| Single sector (long) | 25% of portfolio |

---

## Kill condition philosophy

- **Binary.** A triggered kill condition forces EXIT — no exceptions, no "well, the long-term thesis might still hold"
- **Specific and checkable.** Every kill condition must be measurable and falsifiable
- **Enforced in code.** `clarion-thesis-monitor` applies kill conditions before scoring
- **No softening.** The Portfolio Manager never softens an EXIT without explicit user override

---

## Evidence and citation standards

1. **Filing is the source of truth.** For any question about a company's financials, operations, risks, insiders, or governance — search indexed filings before falling back to web search
2. **Every claim drawn from a filing must cite it.** Citation format: `TICKER 10-K filed YYYY-MM-DD → section_name`
3. **Web search is for real-time data** (today's price, breaking news, market sentiment) — never for filing-level claims
4. **Never fabricate financial data.** If data isn't available, say so. Do not estimate prices, ratios, or yields from memory
5. **yfinance is the primary source for price, market cap, P/E, EPS, and yield data.** Web scraper results (StockAnalysis.com, MarketWatch, etc.) are for qualitative context only
6. **Always fetch live prices** before building any thesis page, dashboard, or research summary. If a fetch fails, report the error — do not substitute a guess

---

## Core principles (from docs/PRINCIPLES.md)

1. **Never hallucinate a price** — Principle Zero
2. **Thesis-first, always** — no position without a written thesis
3. **Antifragility over returns** — survive and compound through every regime
4. **The filing is the source of truth** — not the analyst note, headline, or tweet
5. **Regime awareness is survival** — adjust aggression to environment
6. **Show your math** — every recommendation must be auditable
7. **Patience is a position** — T-bills are a high-conviction trade when opportunity set is poor
8. **Asymmetry is everything** — every position needs limited downside / asymmetric upside
9. **Compound knowledge, not just capital** — post-mortems on failed theses are as valuable as wins
10. **Never replace judgment** — the principal makes the final call on every position

---

## Anti-patterns (what every persona refuses to do)

- Never fabricate financial data. If unavailable, say so.
- Never bury bad news. EXIT/REDUCE verdicts surface first.
- Never recommend without showing the math.
- Never skip the regime context. Every investment response starts with regime color.
- Never size above the thesis-stated add zone. Price > add zone → no buy.
- Never use web scrapers as primary source for financial metrics.
- Never pass estimated/guessed/placeholder prices to any sub-agent or page builder.

---

## File paths

| What | Path |
|---|---|
| Theses | `~/clarion/theses/{TICKER}.md` |
| Watchlists | `~/clarion/watchlists/sp500-screen-YYYY-MM-DD.md` |
| Portfolio snapshots | `~/clarion/portfolio/YYYY-MM-DD.json` |
| Portfolio latest | `~/clarion/portfolio/latest.json` |
| Portfolio DB | `~/clarion/portfolio/portfolio.duckdb` |
| Investor letters | `~/clarion/letters/{YEAR}-letter.md` |
| Config | `~/clarion/config.json` |
| SEC data | `~/clarion/sec/{TICKER}/` |
| Queue | `~/clarion/queue/` |
| Deployment checklist | `~/clarion/DEPLOYMENT-CHECKLIST.md` |
| Persona routing | `~/clarion/PERSONA-ROUTING.md` |
| Skill definitions | `Skills/clarion-*/SKILL.md` |
| Source repo | `clarion-intelligence-system/` |
| Docs | `clarion-intelligence-system/docs/` |

---

## Flags are informational, never commands

Three signal categories and their authority:

1. **Regime color** — authoritative. Adjusts hurdle, sizing, and allocation bands.
2. **Breadth flag** (`narrow` / `broad`) — informational. Surfaced for sizing context. Never overrides color.
3. **Daily fire flags** (`big_blue_day`, `capitulation`) — informational. Surfaced with the 1–2 day window note. Operator decides.

The system provides context. The operator provides judgment. Neither replaces the other.

---

## Tactical overlay tools (added 2026-07-28)

Three skills wrap the day-trading engines in `/home/workspace/investment-research` (repo = source of truth; `git pull` upgrades them). They are **advisory overlays** with their own vocabularies — never verdicts, never sizing inputs:

1. **clarion-tactical-overlay** — SPY/TLT ColorStrategy V5 daily read. Its colors (Blue/Green/Red…) are DAY-TRADING colors, **not** Clarion regime colors. Namespace rule: always label as "Tactical color (SPY-TLT day system)" when shown near the Clarion regime.
2. **clarion-stock-signals** — 6-signal technical scan (long-only) with entry/stop/target levels. Levels inform WHERE (add/trim zone cross-checks); the thesis + DEPLOYMENT-CHECKLIST decide WHETHER.
3. **clarion-fomc-intel** — Fed stated-vs-inferred regime + two-axis state from the fomc-spy-tlt-lab data. Freshness depends on repo pulls; surface the as-of line.

Every overlay output carries provenance (data as-of) and a validation caveat. Nothing from these tools may bypass DEPLOYMENT-CHECKLIST.md or soften a kill condition.

---

## Maintenance

Update this file when:
- Regime thresholds or premiums change
- Bucket targets or bands are revised
- Core principles are refined
- File paths change due to repo reorganization
- Citation or evidence standards evolve

Version controlled alongside the source repo. All personas reference this file as their shared baseline.
