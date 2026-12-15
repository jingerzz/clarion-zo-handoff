# Codebase Review: investment-research strategy servers/engines → Clarion integration

Status: COMPLETE
Date: 2026-07-28
Reviewer: Claude (main session, direct read)

Review targets: `/home/workspace/investment-research/` — packages/servers/{spy-tlt,single-stock,fomc}, packages/engines/{regime,stock-signals,es-engine}, fomc-spy-tlt-lab/.
Zo-side counterparts: `Skills/clarion-regime-check/`, `Skills/clarion-single-stock-eval/`, `clarion/SYSTEM-CONTEXT.md`.

## 1. What each component does

### 1.1 spy-tlt server (packages/servers/spy-tlt/) — 7.4k LOC
`spy-tlt-strat-v2`: FastMCP stdio server for the **SPY/TLT color day-trading strategy** plus ES/MES + ZB/ZN/ZF futures, options, and risk tools. Tool modules: strategy (943), equities (955), es (782), risk (618), risk_check (345, deterministic checks from config/risk.yaml), fill_journal (340), zb (296), spy_stats (157), options; provenance stamps on every price-bearing response. Data: CSV history under `marketdata` store (`SPY-history.csv`, `TLT-history.csv`), yfinance auto-fetch/merge. Port of Clarion spy-tlt-strat @1f1a705.

### 1.2 single-stock server (packages/servers/single-stock/) — 1.3k LOC
`single-stock-strat-v2`: FastMCP stdio server, 22 tools over the stock-signals engine. Auto-fetches any ticker via yfinance on first use (CSV cache + merge). Trade levels module (94 LOC) + provenance stamps.

### 1.3 fomc server (packages/servers/fomc/) — 2.9k LOC — brief
`fomc-intel`: 15 tools over `fomc-spy-tlt-lab` data — Fed **stated** regime (parsed from statements), news-evidence lean × FRED balance-sheet axis (two-axis state, quadrant, divergence), conditional SPY/TLT playbook around FOMC dates, statement diffing, Fed corpus search. Data refreshed by lab pipeline commits (repo HEAD is "Refresh FOMC dashboard data (2026-07-28)" — actively maintained).

### 1.4 regime engine (packages/engines/regime/) — 3.7k LOC
`ColorStrategy` V5 ("Magnitude-Weighted Hold & Add", strategy.py 824): daily SPY/TLT **day-trading color system** — per-day evaluate() → target_exposure (1.0-2.0), color (e.g. Blue), tier 1-3 signals (e.g. T1_BOTH_STRONG_BLUE), boost OPEN/HOLD/CLOSE, danger + greed-trim flags. advisor.py (1407): day-by-day report, EOD action recommendation, pattern outcome analysis, yfinance auto-fetch with CSV persistence. spy_analysis.py (431), short_engine.py (210).

### 1.5 stock-signals engine (packages/engines/stock-signals/) — 3.2k LOC
6 signals (3 momentum + 3 mean-reversion), long-only, each with **entry/stop/target_1/target_2/rr_ratio and reason text** (signals.py 425); technicals.py (341) snapshot; trade_levels.py (400); portfolio.py (229) + stock_risk.py (156) sizing/risk; advisor.py (225); strategy.py (258); config-driven.

### 1.6 es-engine (brief)
ES/MES futures analytics behind the spy-tlt server's es/zb tools. Futures are out of scope for the TastyTrade cash book — skip.

### 1.7 fomc-spy-tlt-lab (brief)
The data lab + dashboard producing FOMC intel (statements corpus, news scoring, FRED indicators, per-event truth table). Source of the fomc server's data; refreshed via repo commits.

## 2. Quality assessment

Mature, tested (tests/ in every package), documented (STRATEGY.md, guide tools, honest "Validation Status (2026-07)" notes), provenance-stamped. These are the evolved v2 ports of the Clarion-platform originals — same lineage as our skills' methodology docs. Real caveat: the strategies are *tactical/day-trading* systems with limited live validation (the guides say so themselves).

## 3. Dependencies and runtime requirements

- `uv` workspace at repo root (pyproject.toml); packages: engines/{regime,stock-signals,es-engine}, servers/{spy-tlt,single-stock,fomc}, marketdata, exec-gate, artifacts.
- Engines need: numpy, yfinance, marketdata (workspace-internal). Servers add `mcp` (FastMCP). Python ≥3.11. No API keys for equities paths (yfinance); FRED data comes pre-built in repo for fomc.
- Data: CSV caches (auto-fetch + merge via yfinance); `DATA_DIR` env honored. Run pattern: `uv run --project /home/workspace/investment-research <entry>`.

## 4. OVERLAP ANALYSIS vs existing Zo skills (most important)

### 4.1 vs clarion-regime-check
**Different systems that share a word.** Zo's `ai_buffett_zo.regime.snapshot` is an *investing-horizon* regime: SPY/TLT 1d+20d returns, RSP-SPY 60d breadth spread, 252d drawdown → color (GREEN/…/DANGER) + equity hurdle premium + big_blue_day/capitulation daily flags. The `regime` engine's ColorStrategy is a *day-trading exposure* system: per-day colors (Blue/…), tier signals, boost windows, 1.0-2.0x exposure targets. **No true duplication — but both emit "colors" and daily flags. Presented unlabeled side-by-side they WILL be conflated** (e.g. a ColorStrategy "Blue day" vs Clarion's "Big-Blue-Day" flag are different constructs).

### 4.2 vs clarion-single-stock-eval
Complementary, zero overlap: eval.py is fundamental/Buffett-lens (moat, management, financials, risks from filings + regime context); stock-signals is technical (momentum/mean-reversion entries with stops/targets). Together they cover thesis (why own it) + execution (where to add/trim/stop) — exactly the Position Mgmt tab's job.

### 4.3 Conflicts / methodology divergences
1. **Color vocabulary collision** (§4.1) — must namespace: always "Tactical color (SPY-TLT day system)" vs "Clarion regime color".
2. **Horizon conflict**: ColorStrategy may say "reduce to 1.0x today" while the thesis says ADD — not a contradiction (different horizons/mandates) but must be framed as tactical overlay, never as a second verdict on the thesis.
3. **Exposure semantics**: ColorStrategy's 1.0-2.0x targets assume a dedicated trading sleeve; the TastyTrade book is a thesis-driven cash book with bucket limits (SYSTEM-CONTEXT). Exposure targets must NOT flow into DEPLOYMENT-CHECKLIST sizing.
4. stock-signals is long-only — fine for our book; no short-side conflict.

## 5. Integration options on Zo (ranked) and recommendation

- **(c) RECOMMENDED — thin skill wrappers calling the repo via `uv run`**: new Zo skills whose scripts invoke engine entry points (or import engines) from `/home/workspace/investment-research` with uv; repo stays source of truth (`git pull` = upgrade); zero vendoring drift; matches the established Clarion skill pattern; fully non-disruptive (new skills, no existing files touched).
- (d) Data-outputs-only for FOMC: read the lab's pre-built JSON/CSV where a full server run is overkill — used *within* the (c) wrapper for fomc.
- (b) Vendor engines into clarion-intelligence-system: rejected — creates a second copy to keep in sync; the repo is already the maintained home.
- (a) Register MCP servers on Zo: rejected for now — stdio/FastMCP targets Claude Desktop; Zo-native skills+scripts are simpler, and the MCP layer adds nothing when scripts can import the engines directly.

## 6. What these add for thesis generation, Elendil portfolio pages, living letter

- **Thesis generation / Position Mgmt tabs**: stock-signals trade levels (entry/stop/T1/T2, R:R) give the add/trim zones a *technical* cross-check next to valuation-driven zones; signal reason text is quotable evidence.
- **Daily discipline**: tactical SPY-TLT read (exposure lean, danger flag) as clearly-labeled overlay next to the Clarion regime in monitoring output.
- **Elendil pages**: optional "Tactical overlay" line on the homepage/thesis pages — labeled, provenance-stamped.
- **Living letter**: FOMC intel (stated regime, two-axis state, playbook stats) + statement diffs = ready-made macro context paragraphs with citations; pattern stats ("what happened to SPY/TLT around comparable FOMC decisions") strengthen the Year-in-Context sections.

## 7. Risks and unknowns

1. Conflation risk (colors/verdicts) — mitigated by naming + framing rules baked into skill output templates.
2. Tactical systems have limited live validation — outputs must carry their own "Validation Status" caveat into any public page.
3. uv-on-Zo runtime: first `uv run` resolves the workspace (network/time); needs a warm-up during setup. (uv is installed on Zo.)
4. Data freshness: engines auto-fetch yfinance but fomc data updates only via repo commits — surface data-as-of dates in every output (provenance stamps already exist).
5. Real-money guardrail: nothing from these engines may bypass DEPLOYMENT-CHECKLIST.md — wrappers must be advisory-output-only.
