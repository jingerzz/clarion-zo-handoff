# 04 — Investment Research Index

Complete catalog of the research corpus preserved in `research/`.

---

## 1. Thesis Corpus (`research/theses/` — 52 Tickers)

Every file follows the canonical Clarion format: structured YAML frontmatter (status, bucket, scores, `base_case_fair_value`, `add_zone`, `trim_zone`, binary kill conditions, history log) followed by SEC-cited evidence, Bear/Base/Bull valuation, and position management.

Summary scores and actions are also indexed in `research/homepage-theses.json`.

### By Theme / Coverage Group

- **Big Tech & Cloud / Software (15):** `ADBE`, `AMZN`, `AAPL`, `BOX`, `CRM`, `CRWD`, `DBX`, `FFIV`, `GOOGL`, `IBM`, `META`, `MSFT`, `PLTR`, `SNOW`, `TEAM`
- **Semiconductors, AI Infra & Power (12):** `AMD`, `ARM`, `AVGO`, `BE`, `DRAM`, `IREN`, `LGN`, `NVDA`, `PWR`, `SOXX`, `VIST`, `VST`
- **Consumer, Retail & Internet Platforms (13):** `BABA`, `BBY`, `CVNA`, `DECK`, `JD`, `KO`, `LULU`, `NFLX`, `ONON`, `PG`, `RDDT`, `TCEHY`, `TTD`, `UBER` *(14 names)*
- **Financials, Crypto & Brokers (4):** `COIN`, `HOOD`, `JPM`, `SYF`
- **Macro, Rates, Metals, China & Utilities / Special (7):** `CGEH`, `GLDM`, `KWEB`, `ORLY`, `TLT`, `UNH`, `WT`

*(Note: verify current market prices live via `yfinance` before making any decision — thesis files capture point-in-time prices as of their last review date.)*

---

## 2. Deep-Dive & Special-Situation Research Projects (`research/projects/`)

| Folder | Focus | Key Artifacts |
|---|---|---|
| `aschenbrenner-liquidation/` | Situational Awareness 13F unwind analysis (Jul–Oct 2026) | 7 longbook briefs (`APLD`, `BE`, `CORZ`, `CRWV`, `IREN`, `SKHY`, `SNDK`), 6 shortbook briefs (`ADBE`, `AMD`, `AVGO`, `NVDA`, `ORCL`, `SMH`), `WARSH_scenario_20260730.md`, volume profiles, trade levels, Substack post & chart scripts |
| `be-short/` | Bloom Energy (`BE`) physical supply-chain short thesis | `scandium-constrained-value.md`, `redteam-crossroads.md`, `technicals.md`, Python capacity model (`scandium_capacity_model.py`, `decompose.py`, `grid.json`), SEC filing extracts |
| `nvda-deep-dive/` | NVIDIA (`NVDA`) multi-vector bear/short framework | `fq2-27-review-and-short-framework.md`, `vector-cuda-erosion.md`, `vector-custom-silicon.md`, `claims-ledger.md`, Substack draft & page TSX |
| `thiel-macro-q2-2026/` | Power/utilities & macro cross-sectional study (Q2 2026) | `MEMO.md`, `cross-sectional-notes.md`, 7 fundamental briefs (`AEP`, `CMS`, `DTE`, `FE`, `VIST`, `VST`, `XE`), valuation/technicals JSON, `verification-log.md` |
| `three-name-review-2026-09/` | High-multiple short & compression studies (Sep 2026) | `cvna-findings.md`, `cvna-short-catalog.md`, `pltr-findings.md`, `pltr-compression-study.py` + CSV results |
| `cnh-cycle-2026/` | CNH Industrial ag-equipment cycle memo (Aug 2026) | `CNH-memo-2026-08-22.md`, `cycle-analysis.py` |
| `ttd-reunderwrite/` | The Trade Desk post-Q2 thesis-break review (Aug 2026) | `README.md` (paired with `research/theses/TTD.md`) |
| `gme-analysis/` | GameStop balance-sheet & special-situation notes | Markdown analysis notes |
| `ongoing-coverage/SYF/` | Synchrony Financial weekly coverage log | `AGENTS.md` + 28 weekly briefings (May–Dec 2026) |
| `ongoing-coverage/HOOD/` & `UBER/` | Ongoing coverage workspaces | `AGENTS.md`, `HOOD-history.csv`, notes |

---

## 3. Living Investor Letter (`research/letters/`)

- **`2026-letter.md`** — Append-only 2026 annual investor letter (Q1, Q2, and Q3 close-out entries in Buffett partnership voice; mistakes first, specific reasoning at entry, audited numbers).
- **`archive/`** — Frozen point-in-time snapshots (`2026-letter-2026-05-16.md`, `2026-letter-2026-05-21.md`, etc.) preserved for auditability.

---

## 4. Screens, Monthly Intelligence & Partner Signal Vetting

- **Value Watchlists (`research/watchlists/`):** S&P 500 8-factor value-quality screens (`sp500-screen-2026-05-08.md` through `sp500-screen-2026-08-06.md`) with composite rankings, sector caps, and passed-on logs.
- **Monthly Intelligence Briefs (`research/monthly-briefs/`):** Structured JSON intelligence dashboards for `IREN`, `HOOD`, `SYF`, and `UBER` (separate private monitoring pipeline that does not disturb formal thesis files).
- **Upside Invest Vetting (`research/upside-vet/`):** Parsed holdership-mover snapshots, bucket-aware vetting reports (`2026-09-07-vet.md`, etc.), and `ledger.json` tracking 30/90-day forward returns.
- **Published Research & Content (`research/published-content/`):** Versioned long-form articles (`guest-blog-aspiring-investors-ai-v3.md`, `july-2026-post-PUBLISHED.md`), live-stream series outline, and reproducible Python chart/PDF generation scripts (`pipeline/`).
