# 02 — Lessons Learned & Failure Catalog

Every lesson below came from a real production failure on this Zo between May and December 2026. Future agents should treat these as hard-won invariants — do not "simplify" or "optimize" them away.

---

## A. SEC Filing Indexing & RAG Pipeline

### 1. "A successful extraction of nothing looks identical to success at the status layer"
- **What happened (Aug 2026):** Three separate silent extraction failures went undetected while every status check reported green:
  1. `AEP` was absent from SEC's `company_tickers.json`, so it silently never indexed.
  2. **Every 10-Q in the corpus** was a ~250-byte stub because the extractor applied 10-K item numbering (MD&A = Item 7) to quarterly filings (where MD&A = Item 2).
  3. **Every 20-F (foreign issuer annual report)** fell through to generic heading splitting, indexing EDGAR's recurring page-header `"Table of Contents"` link as hundreds of unreachable `table-of-contents` nodes over ~500 KB of text.
- **Fix & rule:** Built `ops/scripts/sec-queue-watch.py` to check tree sizes and section labels (not just job exit status). Treat every new SEC form type (`40-F`, `F-1`, `6-K`) as broken until verified against at least **three unrelated issuers** (20-F patterns that passed on VIST still missed TSM's plural `"Reviews"` and Shopify's `"Information on Shopify"`).

### 2. Shell env vars are NOT expanded in supervised service configs
- **What happened (May–Jul 2026):** The `sec-indexer` service config passed literal `'$ZO_API_KEY'` in `env_vars`. Because the supervisor does not shell-expand variables, it shadowed the platform token. `tree._ask` silently swallowed auth failures. Result: **1,854 indexed trees (363 full-index) had completely empty LLM summaries for ~2 months** while search quietly degraded to raw text only.
- **Fix & rule:** Never swallow LLM failures silently (`except: pass` is banned). Doctor/health scripts must verify non-empty summaries, not just file existence.

### 3. Index coverage freezes at last enqueue — "Ready to evaluate" can hide a recent earnings print
- **What happened (Sep 2026):** Evaluating `DECK`, the indexer reported `"Ready to evaluate"` based on previously indexed filings — hiding the entire Q1 FY27 print that had been filed after the last enqueue. This caused stale/fabricated numbers in a write-up.
- **Fix & rule:** Before evaluating any ticker, always check live EDGAR for filings newer than the newest indexed accession date. Never treat `"status: ready"` as proof of current-quarter coverage.

### 4. Bulk EDGAR backfills hit HTTP 429 without caching + backoff
- **What happened (Jul 2026):** A corpus backfill produced 6,773 indexed / 3,576 failed jobs; 99.8% of failures were SEC EDGAR HTTP 429 rate-limits caused by fetching the ticker map per job with zero throttle/backoff. 73% of failed jobs were low-value Form 4/144 filings; 10-K/10-Q succeeded ~96%.
- **Fix & rule:** Cache ticker-to-CIK maps locally, enforce strict EDGAR rate-limiting (<=10 req/s with jittered backoff), and prioritize 10-K/10-Q/20-F/8-K over Form 4/144.

### 5. Staleness must be checked by Git ancestry, not `indexer_commit != HEAD`
- **What happened (Aug 2026):** Comparing a filing's build commit string to `git rev-parse HEAD` meant every unrelated doc/skill commit or merge commit flagged ~10,600 filings as stale, burying genuine staleness in noise.
- **Fix & rule:** Compute `indexing_code_commit()` (newest commit touching `secrag/` or `indexer/`) and check `git merge-base --is-ancestor`. Protected by `ops/tests/selftest-sec-queue-watch.sh`.

---

## B. LLM Cost Control & Local Inference (Ollama on gVisor)

### 6. Bulk background jobs MUST NOT bill metered credits or uncapped subscription quotas
- **What happened (Jul 2026):** Two consecutive billing incidents:
  1. `sec-indexer` ran on metered `zo:*` credits and burned through the balance until hitting HTTP 402.
  2. Rewiring to Claude Code Haiku hit a retry loop bug that burned an entire week of Claude Max 20x quota without finishing filings.
- **Fix & rule:**
  - Default bulk indexing to **local Ollama (`ollama:gemma4:26b`, zero cost)**.
  - For heavy jobs (>5 long filings), use the restart-free fast-path (`ops/scripts/sec-index-turbo.py`): tags specific pending queue tickets with Haiku (never edits `config.json`), sets priority 0, preempts in-flight Ollama tickets safely, enforces a hard ticket-count burn cap, and runs a claim-gated stall watchdog (30-min post-claim stall, wall-clock cap, or completion auto-untags). Protected by `ops/tests/selftest-sec-index-turbo.sh` (26 checks).
  - **Queue-promotion lesson (Sep 2026):** Tagging tickets behind a FIFO backlog without priority promotion caused the watchdog to mistake FIFO wait time for a stall and untag everything. Always promote tagged tickets to priority 0 and gate the stall timer on actual ticket claim.

### 7. gVisor + Ollama CPU performance traps are non-obvious and catastrophic if "optimized" away
- **What happened (Jul 2026):** Default Ollama settings on a 57-vCPU-quota gVisor container collapsed to **0.1 tok/s** (thread contention across the cgroup quota + mmap overhead on 9p + reasoning/thinking tokens on structured JSON calls).
- **Fix & rule (benchmarked in `architecture-specs/ollama-local-llm-performance-tuning.md`):**
  - `use_mmap=false`
  - `num_thread=40` (below the 57-CPU box quota; never set to full vCPU count)
  - `num_batch=1024`
  - `think=false` (thinking mode is 4.5x slower on structured summarization calls)
  - Result: `gemma4:26b` MoE achieved **~220 tok/s prompt eval**, making zero-cost local SEC indexing viable.

---

## C. Portfolio Accounting, Marks & Ledger Accuracy

### 8. TastyTrade after-hours marks silently fall back to yesterday's close (or fill price)
- **What happened (Jul 2026):** Take-profit emails showed wrong holdings prices. TastyTrade's `Position.mark` is `None` after hours; `fetch.py` fell back to `Position.close_price` (previous trading day's close) or same-day fill price (making unrealized P/L = 0). Also, positions with `trim_zone: null` (like `TLT`) were silently dropped instead of listed in a skip section.
- **Fix & rule:** Always overlay live `yfinance` closing prices after the TastyTrade pull and recompute unrealized P/L. Never silently omit any open position from a monitoring report — always list skipped holdings with the reason.

### 9. Six subtle bugs discovered during the Oct 2026 Ledger Accuracy Scrub
A single-day discrepancy (`+5.78%` S&P TR showing one session stale) uncovered **eight interlocking bugs** in the portfolio pipeline (`ops/scripts/ledger-stats.py`, `trade-ledger.py`, `daily-report.py`):
1. **Symlink path resolution:** Calling `trade-ledger.py` via symlink made `Path(__file__).parent / "ledger-stats.py"` fail silently, so the 5pm run never refreshed `stats.json` (only the 10am canonical-path run did). Fix: `.resolve().parent`.
2. **UTC vs. ET session classification:** Checking `hour_utc >= 20` misclassified post-8pm-ET closing snapshots as "intraday", and naming snapshot files by UTC date caused evening runs to overwrite tomorrow's file/DuckDB row. Fix: classify and name everything in `America/New_York` (weekday >= 16:00 ET = closing session; pre-09:30/weekend = prior close; weekday 09:30–16:00 = provisional intraday).
3. **Holiday double-counting:** Market-holiday snapshots (Memorial Day, Juneteenth, July 3, Labor Day) inflated trading-day counts with flat duplicate NLV rows. Fix: filter completed sessions against the S&P trading calendar.
4. **Sampled-mean Sharpe distortion:** Excluding multi-day outage gaps dropped ~3 percentage points of return from the single-session return sample, halving the sampled mean and collapsing Sharpe from 0.88 to 0.30. Fix: compute `Sharpe = (annualized_inception_return - rf) / annualized_vol`, and document the formula in the ledger footnote.
5. **Asset-class drift:** `SLV` was classified as equity instead of metals alongside `GLDM`. Fix: single canonical asset-class map across stats, API, and email.
6. **Divergent daily P/L sources:** Daily email used TastyTrade's `nlv_history_30d` closes (differing by up to $22 from 5pm snapshots), causing email and `/ledger` to disagree. Fix: both import the exact same session classifier from `ledger-stats.py`.
7. **Benchmark vendor alignment:** Switched S&P price benchmark to `yfinance` `^GSPC` (same vendor as `^SP500TR`) with local DuckDB fallback to eliminate vendor drift and same-day 5pm lag.
8. **Wash-sale clarity:** A closed 30-day window prevents *new* wash sales, but does **not** reverse an already-embedded disallowed loss in adjusted basis. Surface both explicitly (embedded washed amount, adjusted basis, window state, and earliest clean loss-sale date).

### 10. Architectural boundary: derived metrics belong in API routes, not reinstallable skill scripts
- **What happened (May 2026):** Local fixes to `Skills/clarion-portfolio-monitor/scripts/fetch.py` (true day-over-day P/L and inception P/L) were silently wiped on the next `clarion-setup` re-bootstrap.
- **Fix & rule:** Skill scripts should fetch raw upstream data only (and any bug fix there must be merged into the upstream GitHub repo). Deterministic derived metrics (`daily_pl`, `inception_pl`, aligned benchmark alpha) belong in the API/application layer or dedicated workspace scripts that survive skill reinstalls.

---

## D. Investment Process & Discipline Lessons

### 11. Kill-condition drift between web pages and thesis files
- **What happened (Aug 2026):** When `TTD` broke its thesis on Q2 earnings (first guided revenue decline ever), we discovered its kill conditions existed *only* on the `/ttd` web page and had never been written into `research/theses/TTD.md`. Because `monitor.py` and the Portfolio Manager read only the thesis file YAML, the kill conditions were invisible to automated monitoring.
- **Fix & rule:** The thesis markdown YAML frontmatter is the **sole source of truth**. Web pages are downstream views derived from it.

### 12. Structural enforcement beats prompting (Deployment Checklist & Page Templates)
- **What happened (May 2026):** Conversational reminders failed to prevent two recurring errors: (a) recommending buys above thesis add zones or at full size too early, and (b) inconsistent thesis page layouts (missing tabs, blank Core Thesis tab on `/bby` caused by label-derived keys `"Core Thesis" -> "corethesis" != "thesis"`).
- **Fix & rule:** Built hard gates: `framework/DEPLOYMENT-CHECKLIST.md` + canonical page templates (`zo-space-page-template.tsx`, `zo-space-page-template-skip.tsx`) + `validate-page.py` + explicit `[key, label]` tab tuples + automated daily `--all --render` health sweeps.

### 13. Data quality traps in `yfinance`
- **Observed defect:** `yfinance` reported `PWR` dividend yield as `6.00%` when actual yield was `0.06%` ($0.44/yr on ~$770/sh — 100x decimal error).
- **Rule:** Sanity-check extreme ratios/yields against SEC filings or raw dividend-per-share / price math before publishing.

### 14. ETF & foreign-issuer research workarounds
- **ETFs (e.g., `SOXX`, `DRAM`):** ETFs do not file 10-K/10-Q. Pattern ("Option C"): index and evaluate the top 3–4 US-listed underlying holdings, explicitly disclose non-US coverage gaps (e.g., SK Hynix, Samsung), and use an inverted scorecard with a Top Holdings tab.
- **Foreign issuers (e.g., `ARM`, `TSM`, `VIST`, `TCEHY`, `BABA`, `JD`):** File `20-F`/`6-K` (or OTC/HKEX equivalents), not `10-K`/`10-Q`. Verify section extraction explicitly.

---

## E. Zo Space & Web Publishing Traps

### 15. `write_space_route` payload & minification limits
- Full rewrites >~10 KB can time out, and minified single-line TSX can be silently truncated.
- **Reliable pattern:** Write a tiny multi-line stub, then build/update with targeted `edit_space_route` operations. Keep code formatted multi-line.

### 16. Global CSS & CDN cache busting
- `<style>` tags in `custom_head_html` are sanitized out; `<link rel="stylesheet" href="/assets/site.css?v=N" />` survives.
- Cloudflare caches static assets for ~4 hours — always bump `?v=` in `custom_head_html` after updating `site.css`.
- Always verify mobile overflow separately — `validate-page.py` PASS does not guarantee zero horizontal overflow on 375px viewports.

### 17. Calibrate health checkers to avoid alert fatigue
- Early noisy warnings hid a real dead page (`/rddt`).
- **Rule:** `[FAIL]` = broken page / runtime error / missing required section (exits non-zero, pages operator). `[WARN]` = renders-but-sparse (does not fail exit code). Keep `--all` covering every route, not just thesis pages.
