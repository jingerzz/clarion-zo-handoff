---
name: clarion-stock-signals
description: Technical signal scan for a single ticker using the stock-signals engine (6 signals — 3 momentum + 3 mean-reversion, long-only) from the investment-research repo. Returns any active signal with entry/stop/target levels and R:R, plus a technical snapshot (SMA/RSI/MACD/ATR/Bollinger). Use as a TECHNICAL cross-check when setting or reviewing add/trim zones in a thesis Position Mgmt section, or when the user asks "any technical signal on TICKER?", "stock signals for TICKER", "technical levels for TICKER". Tactical/advisory only — never a thesis verdict, never overrides valuation-driven zones or DEPLOYMENT-CHECKLIST rules.
compatibility: Created for Zo Computer
metadata:
  author: cis.zo.computer
---

# Clarion Stock Signals (technical overlay)

Wraps `stock_signals` (engine) from `/home/workspace/investment-research`. Auto-fetches bars via yfinance for any ticker on first use.

## Freshness contract

Bars are refreshed automatically when stale (older than the last completed US market session, 16:15 ET publication boundary). If the refresh fails or is indeterminate, the output marks the ticker **STALE** (latest bar date + sessions behind) and **suppresses entry signals**; read-only technicals still report. Fresh caches never trigger a fetch. Semantics come from the repo's canonical `stock_signals.freshness` / `refresh_stock_bars` (PR #64, commit `0501670b`) — mirror of the single-stock server's staleness gate. Stopgap applied 2026-08-11 per `plans/2026-08-07-zo-skill-freshness-stopgap.md`; repo is canon (`skills/clarion-stock-signals/`), this copy is a deployment.

## Iron rules (from clarion/projects/spy-tlt-single-stock-integration/PLAN.md)

1. **Technical cross-check, not a verdict.** Signals inform WHERE (levels), never WHETHER (that's the thesis + DEPLOYMENT-CHECKLIST).
2. **Long-only engine.** No short signals; absence of a signal is normal and reportable.
3. **Provenance + caveat.** Data-as-of and the limited-live-validation caveat ride along on every output.

## Run

```bash
python3 /home/workspace/Skills/clarion-stock-signals/scripts/signals.py DBX        # scan one ticker
python3 /home/workspace/Skills/clarion-stock-signals/scripts/signals.py DBX BOX    # several
```

Present the output verbatim. When feeding a thesis page's Position Mgmt section, quote the levels under a "Technical levels (tactical)" sub-heading — clearly separate from valuation-derived add zones.

## Upgrading

Engine lives in the repo; `git -C /home/workspace/investment-research pull` upgrades it.
