# Review: Current Clarion SEC Indexer

Status: COMPLETE
Reviewer: Claude (main session, direct read), 2026-07-28

## 1. End-to-end flow (fetch → parse → section → store → search)

`lib/ai_buffett_zo/` in `clarion-intelligence-system/`:
- **Fetch**: EDGAR download with throttling (per-form allowlist; low-signal forms opt-in via `index --profile eval|full`, PR #59).
- **Parse**: `secrag/parsers/` (html, xml, text) → curated section extraction in `secrag/sections.py` (645 LOC): TOC-aware anchoring on body headers (PR #53), smart retry (PR #34), pointer-only detection (PR #28) + recovery of Items 7/8 from FilingSummary.xml R-files (PR #36), iXBRL metadata stripping (PR #45).
- **Tree build**: `secrag/tree.py` — `TreeBuilder` produces `FilingTree` → `SectionNode` → `ChunkNode` with **schema'd LLM summaries** (one_sentence_summary, severity 1-5, themes, tickers_or_entities) via `ZoClient`; parallel summary calls (PR #50); ARS filings skip LLM tree-build (PR #33). Generic (non-curated) forms fall back to PageIndex markdown tree (`secrag/pageindex/`, vendored from VectifyAI/PageIndex@f50e529 with CIS patches).
- **Store**: `secrag/storage.py` — per filing: `{accession}.meta.json`, `{accession}.raw.html.gz`, `{accession}.tree.json.gz` under `~/clarion/sec/{TICKER}/`.
- **Search**: `secrag/search.py` (493 LOC) — see §3.
- **Service**: `indexer/` (main.py, runtime.py, queue.py, status.py) — the registered `sec-indexer` background service; priority queue + eval-readiness coverage (PR #49), code-staleness detection + upgrade restart hardening (PR #56), re-extract-on-upgrade so extraction fixes reach the existing corpus (PR #58).

## 2. Storage format and on-disk layout

`~/clarion/sec/{TICKER}/{accession}.{meta.json,raw.html.gz,tree.json.gz}`. Tree JSON = FilingTree (metadata, sections[], indexed_at, indexer_model); sections carry label, title, text, summary, summary_data, is_pointer_only, pointer_target, recovered_via, chunks[]. ~40 tickers currently indexed (AAPL…). Raw HTML retained → re-extraction without re-download (this is what makes upgrade re-extract cheap and safe).

## 3. Search mechanism

Two-stage (`search.py`):
- **Stage 1 keyword**: tokenize (stop-words, no stemming), score sections/chunks by naive term frequency with themes weighted 2x. No IDF, no field weights, no length normalization → long sections dominate; common terms not discounted.
- **Stage 2 LLM reasoning**: when top keyword score < 3.0 and a ZoClient is available — condensed catalog (path + title + summary, 220-char cap) sent to /zo/ask with a JSON schema + alias repair; selected paths become hits at fixed score 2.0, merged after dedup.
- `SearchHit` carries citation string, snippet (240 chars around first match), pointer-only metadata, recovered_via.

## 4. Section extraction (10-K/10-Q) and weaknesses

Extraction is the *strength* of this codebase (more evolved than reference sec-rag): curated labels (risk_factors, mdna, business, financials…), TOC-aware body anchoring, pointer-only handling with R-file recovery, retry logic. Remaining weaknesses: generic forms rely on vendored PageIndex markdown heuristics (heading-quality dependent); tables inside sections are plain-text flattened (numbers searchable, structure lost).

## 5. COMPATIBILITY SURFACE (consumers, entry points, contracts)

Must not break:
1. **`Skills/clarion-sec-research/`** — scripts drive index/search/status via the library CLI and read search output; SKILL.md documents the queue/status UX (1-5 min background indexing).
2. **`Skills/clarion-single-stock-eval/scripts/eval.py`** — imports `ai_buffett_zo` directly (regime.snapshot + secrag search for 4-dimension snippets: moat/management/financial trends/risks). `SearchHit` fields (incl. is_pointer_only/pointer_target) are consumed here.
3. **`Skills/clarion-thesis-write/`** — evidence seeding uses the Buffett-lens search (same SearchHit surface + citation strings).
4. **sec-indexer service** — registered Zo user service; queue files under `~/clarion/queue/`; status protocol consumed by skills' polling; staleness/upgrade-restart behavior (PR #56/#58) must keep working.
5. **On-disk format** — `.tree.json.gz` schema read by search + eval; additive changes only (unknown fields must be tolerated — they are: dataclass loaders use explicit field reads).
6. **LLM path** — everything routes through `ai_buffett_zo.llm.ZoClient` (Zo-managed auth; no API keys on disk).
7. **Tests** — 16+ test modules (`test_secrag_*`, `test_indexer_*`, `test_pageindex_vendored.py`) pin current behavior; must stay green.

## 6. Known weaknesses / quality gaps (ranked by research impact)

0. **[FOUND DURING EXECUTION 2026-07-28 — worst of all] Silent LLM-summary failure corpus-wide.** The sec-indexer service env carried a literal `'$ZO_API_KEY'` (Zo services don't shell-expand env_vars), shadowing the platform-injected identity token. Every summarization call failed silently (`tree._ask` returns empty defaults, no logging) — **0 of 1,854 trees had any summary** (363 full-index trees affected). Search has been raw-text+titles only since May. Fixed by removing the env override; DBX/BOX rebuilt as validation; backfill of the remaining ~361 trees is a pending cost decision.
2. **No vocabulary-gap bridge** — query phrasing must roughly match filing phrasing or fall to the LLM path (slower, costlier).
3. **No retrieval eval harness** — changes to search/extraction ship unmeasured.
4. **No stemming** — "margins" doesn't match "margin" in stage 1.
5. Tables flattened (acceptable; numbers remain searchable).

## 7. Test coverage

Strong for extraction/storage/queue (16 test modules covering sections incl. generic forms, tree, storage, loader, recovery, search + search_reasoning, form allowlist, parsers, queue/status/runtime/main, vendored pageindex). Gap: no end-to-end retrieval-quality tests (only mechanical correctness) — consistent with §6.3.
