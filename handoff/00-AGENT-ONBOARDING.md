# 00 — Agent Onboarding: Pick Up Where We Left Off

This document is written directly for the next AI agent inheriting this system.

## 1. What This System Is

An AI-native, one-person, multi-strategy, multi-asset investment research and portfolio operations stack originally built on Zo Computer (April–December 2026).

It enforces a **six-stage decision cascade** where discipline is encoded structurally (templates, validators, YAML schemas, checklists, binary kill conditions) rather than relying on conversational willpower:

1. **Macro Regime Gate** (`clarion-regime-check`, `clarion-expected-return-calc`) — SPY/TLT/RSP 5-color regime (`GREEN` / `BLUE` / `ORANGE` / `RED` / `DANGER`) + CAPE expected-return equity-vs-T-bill hurdle (`rf + regime_premium`). In `DANGER`, no new longs — full stop.
2. **Candidate Sourcing** (`clarion-value-screener`, `clarion-watchlist-update`, `clarion-upside-vet`) — 8-factor value-quality composite (P/E, P/FCF, ROE, ROIC, Op Margin, D/E, Profit Margin, Insider), regime-tightened thresholds, max-2-per-sector Top-10 cap, plus holdership-mover vetting.
3. **SEC-Grounded Single-Stock Evaluation** (`clarion-sec-research`, `clarion-single-stock-eval`) — Vectorless tree RAG over SEC EDGAR filings (10-K, 10-Q, 20-F, 8-K, Form 4, DEF 14A) evaluated through a 4-quadrant Buffett lens (Moat, Management, Financial Trends, Risks). Always framed as **equity vs. T-bills**.
4. **Formal Thesis Authoring** (`clarion-thesis-write`, `clarion-zo-page`) — Canonical YAML frontmatter + prose thesis file (`research/theses/<TICKER>.md`) with mandatory `base_case_fair_value`, specific falsifiable kill conditions, explicit add/trim zones, and validated 5-tab (Add/Hold) or 4-section (Skip) published page.
5. **Live Portfolio & Risk Enforcement** (`clarion-portfolio-monitor`, `clarion-thesis-monitor`, `trade-ledger.py`, `ledger-stats.py`, `daily-report.py`) — TastyTrade live fetch + yfinance closing-mark overlay, FIFO tax-lot accounting, wash-sale window tracking, S&P 500 Total Return (`^SP500TR`) close-anchored benchmarking, and binary kill-condition health checks.
6. **Quarterly Self-Accountability** (`clarion-living-letter-update`) — Append-only annual investor letter (`research/letters/2026-letter.md`) with frozen point-in-time archive snapshots. Past quarters are never edited retroactively; mistakes come before wins.

---

## 2. Non-Negotiable Operating Rules

If you only remember eight rules when resuming work, make it these:

1. **Live market data first, never estimate.** Always fetch live prices, market cap, P/E, EPS, and `^IRX` T-bill yields via `yfinance` (or broker API) before writing any thesis, page, or financial summary. Never use web scrapers as primary sources for numbers, and never pass placeholder prices to sub-agents.
2. **Filings are the source of truth.** Search indexed SEC filings before web search. Cite exact filing type, filing date, and section (`TICKER 10-K filed YYYY-MM-DD -> risk_factors`). If indexed sections do not address a claim, say so explicitly.
3. **Deployment checklist before any trade recommendation.** Read `framework/DEPLOYMENT-CHECKLIST.md`. Never recommend buying above the thesis-stated add zone. Never recommend full size unless price is at or below full-position price. Every order needs ticker, shares, dollar amount, and rationale.
4. **Kill conditions are binary and must live in the thesis YAML.** Triggered kill condition -> `EXIT` with a 48-hour review window. Never soften an `EXIT` without explicit operator override. Never store kill conditions only on a web page — the monitor reads only the thesis markdown YAML.
5. **Never burn metered platform credits or unapproved subscription quota on bulk LLM jobs.** Bulk mechanical indexing defaults to local zero-cost inference (`ollama:gemma4:26b`). Fast-path paid models (e.g., Haiku turbo via `sec-index-turbo.py`) require explicit operator approval and hard per-ticket burn caps with a stall watchdog.
6. **Never leave local-only patches in reinstallable skill scripts.** Derived metrics belong in the API/presentation layer (which survives skill reinstalls), or must be committed upstream via PR to the source repo before re-bootstrapping.
7. **Verify renders, not just static syntax.** Static checks missed a broken page (`/rddt` threw a runtime error). After editing any web page, run static validation AND headless browser render checks across every tab plus mobile overflow.
8. **Check SEC index freshness before trusting "ready to evaluate".** Index coverage freezes at the last enqueue date. Always check EDGAR for newer filings (especially recent 10-Q / 8-K earnings prints) before writing an evaluation.

---

## 3. Canonical Sources of Truth

| Domain | Source of Truth in This Repo |
|---|---|
| Investment framework, regime table, buckets | `framework/SYSTEM-CONTEXT.md` |
| Persona routing & specialist prompts | `framework/PERSONA-ROUTING.md`, `ops/personas/personas.json` |
| Behavioral guardrails | `ops/rules/rules.json` |
| Pre-trade sizing & order discipline | `framework/DEPLOYMENT-CHECKLIST.md` |
| Active & historical theses (52 tickers) | `research/theses/*.md` |
| Published thesis registry & scores | `research/homepage-theses.json` |
| Investor letter & accountability record | `research/letters/2026-letter.md` + `research/letters/archive/` |
| Portfolio ledger, FIFO lots, wash sales, stats | `ops/scripts/trade-ledger.py`, `ops/scripts/ledger-stats.py`, `ops/scripts/daily-report.py` |
| SEC indexer monitoring & turbo fast-path | `ops/scripts/sec-queue-watch.py`, `ops/scripts/sec-index-turbo.py` |
| Visual design & editorial voice | `framework/DESIGN-SYSTEM.md`, `framework/EDITORIAL-VOICE.md` |
| Zo Cloud migration plan | `architecture-specs/ledger-zo-cloud-port/` |

---

## 4. Day-One Checklist for a Fresh Deployment

If you are reviving this system on a new host (Zo Cloud, Linux server, or local agent workspace):

1. **Secrets / Environment Variables to configure** (never hardcoded):
   - Broker: `TASTYTRADE_CLIENT_SECRET`, `TASTYTRADE_REFRESH_TOKEN`, `TASTYTRADE_ACCOUNT`
   - SEC EDGAR compliance: `SEC_USER_AGENT` (`"FirmName email@domain.com"`)
   - LLM provider: BYOK / API credentials mapped by tier (reasoning vs. mid-tier vs. bulk) + local Ollama endpoint (`127.0.0.1:11434`) for zero-cost indexing
   - Ledger web auth (if deploying the authenticated ledger): `LEDGER_PASS_OPERATOR`, `LEDGER_PASS_PARTNER`
   - Index API secret (if self-hosting `historical-index-api`): `SP500_INDEX_API_SECRET`
2. **Verify data freshness before running reports**:
   - Run `ops/scripts/sec-queue-watch.py --coverage` to confirm SEC indexer health and detect stale extraction commits or missing filings.
   - Run `ops/scripts/daily-report.py --check` to confirm portfolio snapshot freshness in Eastern Time.
3. **Restore scheduled jobs in `America/New_York` (ET)** per `ops/automations/automations.json`:
   - 01:00 ET daily: Memory archive backup (60-day retention)
   - 07:00 ET daily: Web route health sweep (alert only on `[FAIL]`)
   - 10:00 ET weekdays: Morning intraday portfolio snapshot
   - 17:00 ET weekdays: Closing portfolio snapshot + FIFO lots + `stats.json`
   - 17:05 ET weekdays: Take-profit & kill-condition monitor
   - 17:45 ET weekdays: Portfolio daily email report
   - 18:00 ET Mon–Sat: S&P 500 index data update
4. **Run regression self-tests** before modifying operational scripts:
   - `bash ops/tests/selftest-sec-queue-watch.sh`
   - `bash ops/tests/selftest-sec-index-turbo.sh`
   - `bash ops/skills/clarion-thesis-write/tests/selftest.sh`
