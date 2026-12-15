# 03 — Things We Can Do Better in the Future (Roadmap)

Concrete engineering, infrastructure, and investment-workflow improvements identified from running this system for 8 months. Ordered by leverage.

---

## 1. Move From Reactive Chat to a Proactive Long/Short Research Desk
Full specifications already drafted in `architecture-specs/proactive-ls-desk-prd.md`, `architecture-specs/proactive-ls-desk-business-case.md`, and `architecture-specs/1mhf-build-spec.md`.

- **What was limiting on Zo:** Most deep research still waited for the operator to ask ("evaluate TICKER", "check Q2 earnings"). Between earnings prints, theses could sit weeks without fresh catalyst checks unless manually prompted.
- **What to build next:**
  - **Event-driven earnings & filing watcher:** Poll SEC EDGAR RSS/submissions for every active thesis and watchlist ticker; automatically enqueue new 10-K/10-Q/8-K/20-F filings, index them on local Ollama, and generate a structured "Thesis Delta" brief comparing the new print directly against every kill condition and valuation assumption.
  - **Automated staleness & drift audits:** Weekly job that cross-checks `research/theses/*.md` YAML kill conditions against live web pages and live TastyTrade holdings, flagging any thesis-vs-book mismatch (e.g., holding a position long when the thesis is marked short, or holding a ticker with no thesis file).
  - **Pre-market / post-close actionable digest:** Consolidate the separate 5:00pm snapshot, 5:05pm TP monitor, and 5:45pm daily report into one deterministic pipeline with zero duplicate fetches and unified session state.

---

## 2. Complete the Zo Cloud Ledger Migration (With Clean Decoupling)
Full 5-document port plan and acceptance tests are in `architecture-specs/ledger-zo-cloud-port/`.

- **Open decisions to resolve at cutover:**
  1. Target hostname & custom domain strategy.
  2. Authentication model for private dollar/lot views (replace basic env-var password pairs with proper session/OAuth auth).
  3. Report email delivery transport (SMTP/Resend/Gmail API without interactive OAuth expiry).
  4. Parallel-run verification window (run old + new side-by-side for 5 trading days and diff `stats.json` / `lots.json` before cutover).
- **Decouple runtime from Claude Code OAuth expiry:** Seven scheduled automations stalled in late 2026 when interactive Claude Code subscription auth expired. **Critical improvement:** deterministic data pipelines (portfolio fetch, FIFO lot sync, S&P 500 feed, `stats.json` generation, health sweeps) should run as **pure cron / supervised Python jobs with zero LLM dependency**. Only invoke an LLM when narrative synthesis is genuinely needed — and fail loudly via SMS/email on auth expiry.

---

## 3. Fix Known SEC Indexer Gaps (Open Technical Debt)

1. **Issue #80 — Incorporated-by-reference 10-K MD&A & 8-K `Ex-99.1` earnings releases:**
   - Some issuers incorporate MD&A by reference into the annual report to shareholders (`ARS`), leaving 10-K MD&A thin.
   - `8-K` Item 2.02 exhibits (`Ex-99.1`) are not yet indexed, which means management's non-GAAP revenue/EBITDA guidance and quarterly press releases cannot be verified through the SEC RAG index. Indexing `Ex-99.1` is the single highest-ROI upgrade to earnings-day analysis.
2. **EDGAR HTTP 429 prevention in `loader.py`:**
   - Cache `company_tickers.json` locally (refresh daily, not per job), enforce a global token-bucket rate limiter (<=8 req/s), and add exponential backoff on 429/503.
3. **Unverified foreign & secondary form types:**
   - Audit and add curated section extractors for `40-F` (Canadian issuers), `F-1`, and `6-K` earnings releases, tested against >=3 unrelated issuers each.
4. **Retrieval precision on generic `filing-content` nodes:**
   - In the BM25F + doc2query gold set (83.3% hit@5, 15/18), 2 of 3 misses came from generic `filing-content` nodes (8-K/DEFA14A) outranking curated `business` sections. Down-weight `filing-content` in structural promotion and re-run the DBX/BOX regression gate.
5. **Fine-tune a <=4B open model for SEC section summarization:**
   - Plan drafted in `architecture-specs/sec-indexer-finetune-plan.md`. Training a small specialist model on our existing section -> JSON summary/doc2query pairs would make local CPU indexing 5–10x faster than `gemma4:26b` with consistent schema adherence.
6. **Freshness check inside `eval.py`:**
   - Before `eval.py` prints `"Ready to evaluate"`, query EDGAR's submissions JSON for the ticker and warn loudly if any 10-K/10-Q/20-F/8-K filed in the last 90 days is missing from the local index (permanently preventing the Sep-2026 `DECK` Q1-miss class of bug).

---

## 4. Eliminate Skill-Script Drift & Tighten Single-Source-of-Truth

- **Upstream all remaining local patches:** Permanently merge the `yfinance` after-hours mark-price overlay (repo issue #77) and ET-date snapshot naming into `clarion-intelligence-system` so re-bootstrapping never causes regressions.
- **Generate thesis web pages from thesis markdown + structured JSON:** Hand-editing TSX per ticker created drift (missing kill conditions, stale prices, inconsistent tab keys). Future architecture: render `/<ticker>` dynamically from `research/theses/<TICKER>.md` (YAML + markdown sections) + live `yfinance` quote cache, eliminating 20+ hand-maintained TSX routes.
- **Unify homepage and ledger benchmarks:** The `/ledger` page uses `^SP500TR` (Total Return) with ET session alignment, while the legacy homepage banner still referenced price-only SPX. Standardize every surface on Total Return (`^SP500TR`) and identical session timestamps.
- **Fix historical Oct 6 DuckDB gap & surface `recent_sessions`:** Backfill the missing Oct 6 close row in `portfolio.duckdb` (lost to the old UTC-date collision) and render the already-computed `recent_sessions` (last 10 trading days) table in both `/ledger` and the daily email.

---

## 5. Research Process & Coverage Upgrades

- **Close the feedback loop on passed-on (`SKIP`) and `WATCHLIST` names:** We built a 30/90-day forward-return track-record ledger for `clarion-upside-vet`; extend the exact same forward-return tracking to every `SKIP`, `ADD`, and `SHORT` verdict in `research/theses/` so we can measure whether our filters add alpha or miss winners.
- **Standardize short-thesis accounting & monitoring:** Short theses (`BE`, `NVDA`, `SOXX`, `DRAM`, `CVNA`, `PLTR`, `AAPL`, `CGEH`) have inverted risk mechanics (borrow cost, squeeze risk, catalysts, asymmetric upside loss). Add explicit `direction: short` support in `monitor.py` so `trim_zone` / `stop_loss` / regime overrides behave correctly for shorts instead of requiring manual interpretation.
- **Separate thesis research from brokerage execution state cleanly:** Keep personal brokerage credentials and live dollar balances strictly isolated from the research corpus so research artifacts can be versioned, shared, or migrated across agents with zero scrubbing friction.
- **Automated `yfinance` sanity checks:** Add a validation wrapper that flags suspicious metrics (e.g., dividend yield > 15%, P/E negative or > 500x, 1-day price jump > 40% without split adjustment) before any value screen or thesis page ingests them.
