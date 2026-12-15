# PLAN — SEC Indexer Upgrade (delta port from sec-rag)

Date: 2026-07-28 · Status: **COMPLETE** — all 5 phases shipped and validated on PR #64; see RESULTS.md for final numbers. Open: corpus backfill decision + PR merge.
Inputs: `REVIEW-sec-rag.md`, `REVIEW-current-indexer.md`

## Framing

The Clarion indexer already vendors the PageIndex/sec-rag design and is *ahead* on extraction (curated sections, R-file recovery). The upgrade is a **retrieval-quality delta port** of what the latest sec-rag added since our vendoring, plus the eval harness we've never had. Non-disruptive by construction: every change is additive, config-gated, or internal to stage-1 scoring; the compatibility surface in REVIEW-current-indexer §5 (SearchHit schema, tree JSON schema, queue/service protocol, skill CLIs, tests) is frozen.

## Phases

### Phase 1 — BM25F stage-1 scoring (in `secrag/search.py`)
Replace naive term-frequency scoring with BM25F: IDF over the searched corpus slice, field weights (title 5 / questions 4 / summary 3 / text 1), per-field length normalization (k1=1.5, b=0.75), exact-phrase bonus, light suffix-stemming in tokenization, structural-intent promotion ("risk factors" → promote that section). `questions` field read with `.get(..., [])` so it works before Phase 2 lands. SearchHit schema unchanged; reasoning threshold semantics unchanged (recalibrate the 3.0 constant against BM25F scale — verify Stage-2 fire rate on existing corpus stays comparable).

### Phase 2 — doc2query questions (in `secrag/tree.py`)
Add `retrieval_questions` (list[str], 3-5) to the summary JSON schema — same LLM call, one added field; store on ChunkNode/SectionNode `summary_data` and surface as node `questions`. Existing indexes remain valid (absent field = no hits from that field). Existing corpus upgrades via the established re-extract/re-summarize-on-upgrade path — no forced re-download (raw HTML retained on disk).

### Phase 3 — RRF + query rewriting (weak path only, in `secrag/search.py`)
When top BM25F score < threshold: LLM rewrites the query into ≤3 paraphrases (ZoClient, schema'd, alias-repaired); run BM25F per variant; fuse original + variants + Stage-2 LLM-navigation results via Reciprocal Rank Fusion (k=60). Config-gated `query_rewrite` (default on, env-overridable); rewrite failure degrades silently to today's behavior.

### Phase 4 — Retrieval eval harness (new `scripts/` + `tests/`)
Small gold QA set (~15-20 questions with expected section labels/accessions) over DBX + BOX filings; score = top-k section hit rate; optional self-critique verifier pass. Run pre/post Phases 1-3 to *prove* the upgrade. Becomes the regression gate for all future retrieval changes.

### Phase 5 — Validation + rollout (DBX, BOX)
1. Index DBX + BOX (10-K, 10-Q) via the normal skill/queue path — also exercises queue/service compatibility.
2. Run harness; record before/after in `RESULTS.md`.
3. Full test suite green; sec-indexer service restart via its own staleness/upgrade path.
4. Spot-check `clarion-single-stock-eval` on DBX (SearchHit consumers unaffected).

## Delivery

Feature branch + PR on clarion-intelligence-system (repo convention), one PR per phase where practical (1+2 may combine); reinstall lib on Zo after merge; service picks up via upgrade-restart hardening (PR #56 path).

## Explicitly NOT doing (from REVIEW-sec-rag §8)
MCP server surface; LLM backend zoo; embeddings fallback; replacing curated extraction with generic HTML→MD; free-text summaries.

## Success criteria
- Harness hit-rate improves (or at minimum holds) vs baseline on DBX/BOX gold set.
- Zero changes required in any consumer skill; all existing tests green.
- Stage-2 LLM fire rate does not increase (BM25F should *reduce* weak-query escalations).
