# PLAN — SPY-TLT + Single-Stock Strategy Integration on Zo

Date: 2026-07-28 · Status: **EXECUTED 2026-07-28** — all phases complete. Skills live: clarion-tactical-overlay, clarion-stock-signals, clarion-fomc-intel. Validated on DBX/BOX; SYSTEM-CONTEXT + AGENTS.md routing updated. Note: repo SPY/TLT baseline CSVs (1993+) are tracked — the skills' auto-fetch appends to them; never overwrite with fresh yfinance bootstraps (loses pre-2010 history, risks partial intraday bars).
Input: `REVIEW-codebases.md`

## Framing

The engines are *tactical* (day-trading horizon) and complement — not replace — the Clarion investing-horizon system. Integration = **thin skill wrappers calling `/home/workspace/investment-research` via `uv run`** (repo stays source of truth; `git pull` = upgrade). Iron rules baked into every wrapper's output template:
1. **Namespace the vocabularies** — "Tactical color (SPY-TLT day system)" is never presented as the Clarion regime color.
2. **Advisory overlay only** — tactical output never overrides thesis verdicts and never feeds DEPLOYMENT-CHECKLIST sizing.
3. **Provenance + validation caveat** — every output carries data-as-of and the strategy's own Validation Status caveat.

## Phases

### Phase 1 — Runtime foundation
Warm the uv workspace (`uv sync --project /home/workspace/investment-research`), verify engine imports + yfinance auto-fetch on Zo, confirm `DATA_DIR` placement (reuse repo-local data dirs; do not touch `~/clarion/data/`).

### Phase 2 — Skill: `clarion-tactical-overlay` (regime engine)
Script wraps `regime.advisor`/`ColorStrategy.evaluate()` on fresh SPY/TLT bars → today's tactical color, tier signal, boost state, danger/greed flags, target-exposure lean — rendered with the namespacing + caveat template, side-by-side with (clearly separate from) the Clarion regime color. SKILL.md documents the horizon distinction. No persona changes: Macro Sentinel *may* cite it as labeled overlay.

### Phase 3 — Skill: `clarion-stock-signals` (stock-signals engine)
Script: `signals.py TICKER` → 6-signal scan (momentum/mean-reversion), any active signal with entry/stop/T1/T2/R:R + technical snapshot + trade levels. DBX and BOX are the validation tickers (auto-fetch path). Output feeds: (a) chat use by Analyst/Thesis Architect as *technical cross-check* for add/trim zones; (b) optional "Technical levels" evidence block for thesis Position Mgmt tabs — always labeled tactical, never a verdict.

### Phase 4 — Skill: `clarion-fomc-intel` (data-outputs mode)
Script reads the lab's pre-built data (stated regime, two-axis state, playbook, statement diffs) — no server process. Primary consumers: living letter (macro context paragraphs with citations) and pre-FOMC monitoring notes. Data-freshness line mandatory (updates only via repo pulls).

### Phase 5 — Integration touchpoints (minimal, additive)
- `clarion/SYSTEM-CONTEXT.md`: short "Tactical overlay tools" section defining the namespace rule + the three skills.
- `AGENTS.md` routing table: +3 rows.
- Thesis-monitor/letter usage stays pull-based (skills invoked when wanted) — no automation changes in this pass.

### Phase 6 — Validation
DBX + BOX through clarion-stock-signals; tactical overlay vs clarion-regime-check same-day sanity check (labels distinct, no contradiction confusion); fomc-intel output spot-checked against repo dashboard.

## Explicitly NOT doing
No MCP server registration; no vendoring of engines; no ES/MES/ZB futures tools (out of scope for the cash book); no automation/persona rewiring; no exposure-target flow into sizing.

## Success criteria
- Three new skills runnable end-to-end on Zo with correct, labeled, provenance-stamped output.
- Zero modifications to existing skills' behavior; existing personas unaffected.
- A reader of any output can always tell tactical overlay from Clarion regime/verdict at a glance.
