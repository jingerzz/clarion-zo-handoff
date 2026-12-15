# RESULTS — SEC Indexer Upgrade validation (DBX + BOX)

Date: 2026-07-28 · Branch: `feat/retrieval-bm25f-doc2query-rrf` (PR #64)

## What shipped

- BM25F stage-1 scoring (field weights, IDF, length norm, phrase bonus, stemming)
- doc2query `retrieval_questions` per node (schema + prompts)
- Weak-path RRF fusion + LLM query rewriting (config-gated)
- SEC-aware structural promotion (label-based)
- Retrieval eval harness + DBX/BOX gold set (18 queries)
- Hermetic test env (`tests/conftest.py`) — 786 tests green

## Critical production bug found during validation

**The entire indexed corpus (1,854 trees, 363 full-index) had EMPTY LLM summaries since ~May 2026.** Root cause: the sec-indexer service env carried a literal `'$ZO_API_KEY'` (Zo services don't shell-expand env_vars), shadowing the platform-injected identity token; `tree._ask` swallows failures silently. Stage-1 search has been running on raw text + titles only; themes weighting and the Stage-2 catalog never had data.

Fix applied 2026-07-28: removed the env override (service now uses the platform-injected `ZO_CLIENT_IDENTITY_TOKEN`); DBX + BOX force-reindexed with working auth — summaries, themes, and doc2query questions verified present. **Backfill decision pending:** ~361 other full-index trees still have empty summaries; re-summarizing them is a real LLM cost (est. 1-2 min each) — recommend batch backfill of portfolio + watchlist tickers first.

Follow-up hardening candidate: `tree._ask` should log summarization failures loudly (and the doctor should flag empty-summary corpora).

## Retrieval quality (gold set, hit@5 / MRR) — 2026-07-28 final

| Configuration | hit@5 | MRR |
|---|---|---|
| Mid-rebuild reference run (partial corpus) | 72.2% | — |
| Stage-1 only, rebuilt corpus (BM25F + questions) | **83.3% (15/18)** | **0.639** |
| Full weak path (`--reasoning`: rewrite + RRF) | 83.3% (15/18) | 0.639 |

Baseline JSONs committed to the repo at `eval/baselines/2026-07-28-dbx-box-*.json` — the regression gate for future retrieval changes. (A true pre-upgrade baseline is not measurable retroactively — the old scorer ran against a corpus whose summaries were empty, which the bug fix also changes.)

Known misses (3/18): "what does the company actually sell" on both tickers loses to generic `filing-content` sections from non-curated forms (8-K/DEFA14A), and one BOX billings query lands `financial_statements` instead of `mdna`. Candidate future fix: down-weight `filing-content` labels in structural promotion.

The reasoning path matching Stage-1 exactly means BM25F alone now clears the weak-query threshold on this set — the success criterion "Stage-2 fire rate does not increase" holds.

## Consumer compatibility

- `buffett_lens.py` (single-stock eval): reads hit text/citations only — unaffected. Spot-check 2026-07-28: `eval.py DBX --timing` ran end-to-end clean (lens search 1.0s); all four lens dimensions surfaced real evidence with correct accession/section/chunk citations from both the 2025 and 2026 10-Ks.
- Full test suite: 786 passed.
- DBX 10-K tree verified post-rebuild: 4 curated sections + 31 chunks, 100% with summaries and 5 `retrieval_questions` each.

## Status: Phase 5 complete — PR #64 ready for review/merge

All plan success criteria met. Open item for the operator: corpus backfill decision (~361 full-index trees with empty summaries from the auth bug; recommend portfolio + watchlist tickers first).
