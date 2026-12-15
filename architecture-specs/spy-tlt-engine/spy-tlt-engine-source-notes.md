# SPY/TLT Engine Source — Code Package & Session Addenda

Fifth installment in the SPY/TLT strategy handoff series (spec → tactical examples → signal runway reference → full-history CSV → this). Prepared 2026-09-16 for agent code review and as an example base for further Python development.

## What's attached

`spy-tlt-engine-source.zip` — three files, 111 KB unzipped, together fully self-contained (numpy + pandas + yfinance are the only third-party deps):

| File | Lines | Role |
|---|---|---|
| `strategy.py` | 824 | Pure decision engine — ColorStrategy V5 |
| `advisor.py` | 1,407 | Operational shell — data loading, auto-fetch, joins, CLI, presentation, CSV export |
| `store.py` | 791 | Market-data primitives advisor.py imports (`DailyBar`, `load_csv_bars`, `write_bars_csv`, `fetch_yfinance_bars`, `merge_auto_fetch`) |

Source of truth: `investment-research/packages/engines/regime/src/regime/` (strategy, advisor) and `packages/marketdata/src/marketdata/data/store.py`, taken unmodified from the repo at commit `03039d8` (2026-08-28), working tree clean. This is the exact code the daily automation executes and the engine that generated every example, statistic, and CSV row in installments 2–4.

## Code map (where to start reading)

**`strategy.py` — read first.** Pure functional core: no I/O, no network, no file paths. Takes daily SPY/TLT (optionally RSP) bars, classifies the day's color, evaluates the 9 tiered signals, runs the danger/greed/suppression state machine, emits a target exposure. Deterministic — same bars in, same decisions out. Everything in installment 3's runway reference (fixed clocks, streak tethers, breadth extension, overrides) lives here.

**`advisor.py` — the imperative shell.** Everything operational wraps the engine:
- `build_rows()` (line 1195) — the one entry point: load CSVs → yfinance auto-fetch merge (persists new bars back to the baseline CSVs) → SPY/TLT/RSP left-join → `run_strategy_rows()`
- `run_strategy_rows()` (line 288) — instantiates `ColorStrategy`, walks the joined bars, assembles the 19-column rows you saw in the CSV
- `latest` / `history` / `patterns` subcommands — presentation layer; `parse_args()`/`main()` at the bottom
- RSP is `Optional` end-to-end — left-joined so the engine handles the pre-2003 era (before RSP existed) with `None`s

**Consumption paths in production:**
1. Daily automation → `Skills/clarion-tactical-overlay/scripts/overlay.py` → subprocess `advisor.py latest|history --auto-fetch --no-color`
2. The MCP server tools import the same engine
3. Programmatic — `build_rows()` called directly (how every export in this email series was generated)

## Patterns worth copying for further development

- **Pure-core / imperative-shell split.** The engine has zero I/O; every messy concern (fetching, caching, joining, formatting) lives one layer out. This is why the engine is trivially backtestable over 24 years and the daily read is the same code path as the backtest.
- **Typed row contracts.** Dataclasses with `Optional` fields for data that begins later than the mains (RSP 2003 vs SPY 1993) — absence is explicit, not sentinel values.
- **Self-healing baselines.** `merge_auto_fetch` + `write_bars_csv`: every `--auto-fetch` run persists newly fetched bars back to the CSV baselines, so the corpus stays current as a side effect of normal reads.
- **Crash-fix archaeology in comments.** See the `extrasaction="ignore"` comment at advisor.py line 426 — it documents the exact failure (DictWriter ValueError), the trigger, and the audit that found it. Comments like this are why drift between copies is detectable at all.

## Session findings not in the earlier emails

**1. The breadth-off CLI gap, now with exact line numbers.** Installment 4 disclosed the behavior; here is the code: `build_rows()` fully supports RSP (`rsp_csv` parameter, line 1195 — load, auto-fetch, left-join all handled), but `parse_args()` defines only `--spy-csv`/`--tlt-csv` (lines 1233–1234) and `main()` calls `build_rows()` without `rsp_csv` (line 1346). So every CLI invocation — including overlay.py and therefore the daily automation — runs breadth-off. Impact is confined to the Tier 1 crash-reversal runway extension (3→4 days on breadth confirmation). The fix is ~5 lines: add an `--rsp-csv` argument and pass it through. Note the RSP staleness found yesterday (baseline frozen at 2026-07-10) would then self-heal on the first `--auto-fetch` run, because `build_rows()` persists fetched RSP bars too.

**2. A drifted duplicate of the engine exists in the repo.** `fomc-spy-tlt-lab/packages/spy-tlt-strat/src/spy_tlt_strat/` carries a second copy of both files. As of today `strategy.py` is byte-identical, but `advisor.py` has drifted: different import roots, and the lab copy **lacks the `extrasaction="ignore"` fix** — its `history --output-csv` will crash with a `ValueError` on the first row. If your review leads to extensions, treat `packages/engines/regime/` as canonical, and consider a shared-package refactor to eliminate the drift class entirely.

**3. Provenance chain for the whole email series.** The examples (installment 2), runway statistics (installment 3), and full-history CSV (installment 4) were all generated by calling `build_rows()` programmatically with RSP loaded — i.e. breadth-on, matching the backtested production config. The attached files are the unmodified code that produced all of it.

## Running it

```bash
# repo venv has the deps (pandas, numpy, yfinance)
cd investment-research/data
python -m regime.advisor --spy-csv SPY-history.csv --tlt-csv TLT-history.csv latest --no-color
```

Programmatic, breadth-on (the pattern used for every export in this series):

```python
from pathlib import Path
from regime.advisor import build_rows

rows, fetched_spy, fetched_tlt, fetched_rsp = build_rows(
    spy_csv=Path("SPY-history.csv"),
    tlt_csv=Path("TLT-history.csv"),
    auto_fetch=True,
    rsp_csv=Path("RSP-history.csv"),   # the CLI never passes this — see finding 1
)
```

If the three files are extracted flat (as in this zip), change `from marketdata.data.store import ...` in advisor.py to `from store import ...` and `from regime.strategy import ColorStrategy` to `from strategy import ColorStrategy` — or just keep the repo layout.

---
the Principal · Founder and President, Clarion Intelligence Systems
