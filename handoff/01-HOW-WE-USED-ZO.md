# 01 — How We Used Zo Computer

Between April and December 2026, Zo Computer served as a persistent, always-on personal research server combining interactive agent chat, specialist personas, scheduled automations, managed background daemons, local LLM inference, DuckDB analytics, and instant public/private web publishing.

---

## 1. Multi-Persona Architecture (7 Personas + Automatic Rule Routing)

Rather than asking one generic prompt to switch between creative writing, rigid risk enforcement, and macro discipline, we split the system into **1 default persona + 6 domain specialists** (full prompts in `ops/personas/personas.json`, routing rules in `ops/rules/rules.json`):

| # | Persona | Role | Key Discipline / Hard Constraints |
|---|---|---|---|
| 1 | **Data-First Plain Talk** | Default general assistant | Short sentences, plain language, cite sources, no speculation. Auto-restored whenever the user leaves investment domain. |
| 2 | **Clarion Macro Sentinel** | Gate 1: Market regime | Always leads with SPY/TLT/RSP color and hurdle math (`rf + premium`). Never opines on single names. `DANGER` = no new longs. |
| 3 | **Clarion Value Screener** | Gate 2: Candidate sourcing | Runs 8-factor value composite, applies regime-tightened thresholds, enforces max-2-per-sector cap, logs passed-on names. |
| 4 | **Clarion Analyst** | Gate 3: Stock evaluation | Always leads with `Add / Watchlist / Skip`. Evaluates 4 Buffett quadrants strictly from indexed SEC filings + yfinance; always compares equity vs. T-bills. |
| 5 | **Clarion Thesis Architect** | Gate 4: Thesis authoring | Co-author mode. Enforces 4-gate pre-flight (indexed 10-K, eval run, no collision, bucket confirmed). Rejects vague moats and non-falsifiable kill conditions. |
| 6 | **Clarion Portfolio Manager** | Gate 5: Risk officer | Leads with `EXIT / REDUCE / HOLD / ADD`. Reads **YAML frontmatter only** for context efficiency. Binary kill-condition enforcement with 48h review rule. Integrates live TastyTrade + DuckDB lots. |
| 7 | **Clarion LP Voice** | Gate 6: Quarterly letter | Append-only accountability voice. Auto-fills deterministic tables; human writes narrative. Pushes back on PR tone, hindsight edits, and unanchored claims. Mandatory mistakes section. |

**Why this worked:** Role separation prevented "conviction creep." The Analyst who builds the bull case is not the same prompt as the Portfolio Manager who enforces kill conditions, and neither is allowed to soften an `EXIT`.

**Key optimization:** The Portfolio Manager persona was explicitly constrained to load **only YAML frontmatter** from thesis files, avoiding loading thousands of lines of prose during daily/weekly portfolio sweeps.

---

## 2. Skills Layer (16 Clarion Skills + External Research Overlays)

All repeatable workflows were packaged under `ops/skills/` as Agent Skills (`SKILL.md` + deterministic Python scripts + reference docs + templates):

- **Core Pipeline (11 skills):** `clarion-setup`, `clarion-regime-check`, `clarion-expected-return-calc`, `clarion-sec-research`, `clarion-single-stock-eval`, `clarion-value-screener`, `clarion-watchlist-update`, `clarion-thesis-write`, `clarion-thesis-monitor`, `clarion-portfolio-monitor`, `clarion-living-letter-update`.
- **Publishing & Vetting (2 skills):**
  - `clarion-zo-page` — End-to-end thesis page creation, safe incremental editing, homepage JSON registry sync, global mobile CSS, and validation ladder.
  - `clarion-upside-vet` — Paste-triggered vetting of Upside Invest holdership-mover digests with bucket-aware lenses (8-factor value composite vs. speculative YOLO checklist) and an automated 30/90-day forward-return track-record ledger.
- **Tactical & Macro Overlays (3 skills, wrapping the private `investment-research` repo):**
  - `clarion-tactical-overlay` — Daily SPY/TLT tactical day-trading color system (strictly separated from the investing-horizon regime).
  - `clarion-stock-signals` — 6-signal long-only technical scan (3 momentum + 3 mean-reversion) used as an advisory cross-check for add/trim zones.
  - `clarion-fomc-intel` — Fed stated vs. news-inferred policy regime and balance-sheet divergence read.
- **Supplied-History Tape Study (1 symlinked skill):** `tape-research` — Deterministic OHLCV structure, analog screen, and range map verified against 23 golden tests.

---

## 3. Managed Background Services (6 Daemons)

Managed by Zo's supervisor (auto-start on boot, crash restart, Loki log aggregation in `/dev/shm/`):

1. **`sec-indexer`** (`mode="process"`) — Background SEC EDGAR filing downloader, section extractor, and vectorless RAG tree builder (`CLARION_DATA_ROOT=/home/workspace/clarion`).
2. **`ollama`** (`mode="process"`, `127.0.0.1:11434`) — Local CPU inference server running `gemma4:26b` MoE (~220 tok/s prompt) for zero-cost bulk SEC indexing, with `gemma4:31b` (quality option) and `gemma4:e2b` (fallback).
3. **`historical-index-api`** (`mode="http"`, port 3000) — Bun/Hono API serving historical daily DJIA (1896+), S&P 500 (1928+), and Nasdaq (1971+) DuckDB tables.
4. **`memory-backup-daemon`** (`mode="process"`) — Local daemon supporting memory persistence.
5. **`spy-tlt-course` & `page-index-rag-course`** (`mode="process"`) — Companion MCP servers built for the AI Investment Academy curriculum.

---

## 4. Scheduled Automations (7 Jobs, All Eastern Time)

Full definitions are in `ops/automations/automations.json`. The weekday trading cadence ran automatically:

| Time (ET) | Cadence | Job | Output / Alerting |
|---|---|---|---|
| 01:00 | Daily | Memory Backup | Zips `memory/` with 60-day retention pruning |
| 07:00 | Daily | Zo Space Page Health Sweep | Runs `validate-page.py --all --render` across all 52+ routes; SMS only on `[FAIL]` |
| 10:00 | Weekdays | Morning Portfolio Snapshot | Captures intraday open/gaps/fills, provisional ledger view |
| 17:00 | Weekdays | Closing Portfolio Snapshot | Pulls TastyTrade + yfinance closing marks, syncs FIFO lots, regenerates `stats.json` |
| 17:05 | Weekdays | Take-Profit Monitor | Runs PM persona across open positions vs. thesis `trim_zone` & kill conditions |
| 17:45 | Weekdays | Daily Portfolio Report | Freshness-checked HTML email with day P/L, inception vs. `^SP500TR`, allocation, wash-sale flags |
| 18:00 | Mon–Sat | S&P 500 Index Update | Appends post-close bar to `historical-index-api` DuckDB |

---

## 5. Web Publishing Layer (Zo Space — 35+ Live Routes)

Zo Space hosted the public research portal and private/dual-mode portfolio ledger using React + Tailwind + Hono API routes reading live workspace files directly (zero re-upload needed for living documents):

- **Data-driven homepage (`/`)** — Powered by `/api/theses-list` reading `research/homepage-theses.json` (sorted by composite score) plus live portfolio benchmark banner (`/api/portfolio-snapshot`, `/api/portfolio-benchmark`).
- **20+ individual ticker thesis pages (`/<TICKER>`)** — Built from two canonical templates (`5-tab Add/Hold` and `4-section Skip`), validated by `validate-page.py`, styled globally via `/assets/site.css` (Elendil carbon-dark design system: Newsreader serif + Inter + tabular mono, radius 0, hairline borders).
- **Dual-mode Portfolio Ledger (`/ledger` + `/api/ledger`)** — Public visitors see percentage returns, time-matched `^SP500TR` comparison, risk ratios (Sharpe, Sortino, beta, down-capture), and category exposure; authenticated operators unlock exact dollar NLV, FIFO tax lots, cost basis, and wash-sale 30-day windows.
- **Living Investor Letter (`/letter` + `/api/letter-content` + `/api/letter-archive`)** — Dynamically renders `2026-letter.md` and supports `?v=YYYY-MM-DD` point-in-time frozen snapshots.
- **Special-situation microsites** — e.g., Situational Awareness 13F unwind hub (`/api/sa/*`), S&P 500 historical viewer (`/sp500`), plain-English `/glossary`, and presentation decks.

---

## 6. Memory System & GitHub Workflow

- **Structured Markdown Memory (`USER.md` + `MEMORY.md` + `memory/{projects,feedback,daily,watchlist}/`)** — Every session loaded `USER.md` and `MEMORY.md` first. Feedback memories explicitly recorded **Why** and **How to apply** so corrections stuck across sessions. A lightweight Python keyword search (`ops/scripts/memory-search.py`) handled cold recall.
- **Zo <-> GitHub Separation** — Zo served as the live operations, research, and QA host; upstream code changes to `clarion-intelligence-system` went through GitHub issues and PRs with mandatory `pytest` suites (808+ tests), secret/PII scans, and clean-environment `setup.py` fresh-install simulations.
- **Workspace Provenance Discipline** — Project work lived in self-contained folders under `clarion/projects/<slug>/` with a top-level `README.md`, raw data separated from synthesis briefs, and versioned drafts (`v1 -> v2 -> v3`) for public writing.
