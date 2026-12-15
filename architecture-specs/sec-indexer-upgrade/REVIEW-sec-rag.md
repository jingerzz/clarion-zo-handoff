# Review: SEC-RAG (`/home/workspace/investment-research/sec-rag/`)

> Purpose: identify attributes worth porting into the Clarion SEC indexer.
> Status: COMPLETE
> Reviewer: Claude (main session, direct read), 2026-07-28.

## 0. At a glance

- Python package `pageindex_rag` (~14.4k LOC incl. eval/bench), built with `uv`, MIT-licensed. Ported out of the old Clarion-trading-platform monorepo (June 2026).
- Core idea: **"vectorless, structure-first" RAG** (PageIndex methodology, inspired by VectifyAI's PageIndex). Instead of chunk+embed+ANN, it parses each SEC filing into a **hierarchical section tree** (Parts → Items → subsections), attaches LLM summaries to large nodes, and retrieves via keyword scoring + optional LLM tree navigation + optional embedding fallback.
- Delivery surface: an **MCP server** (`src/pageindex_rag/server.py`, FastMCP) exposing ~14 tools (`fetch_company_filings`, `search_with_citations`, `get_document_overview`, `get_document_section`, `compare_documents`, `batch_query`, etc.) so an LLM agent (Claude Desktop/Code, Kimi) drives the whole research loop. Also CLI entrypoints: `fetch-sec`, `ingest`, `manage-docs`, `rag-server`.
- Storage: **one JSON file per document** in `data/indexes/` (tree + node text + summaries + optional embeddings). No DB, no vector store.
- LLM layer (`llm.py`): pluggable backends — Ollama (default, e.g. `qwen3-coder:30b`), Anthropic, any OpenAI-compatible endpoint (InferX/vLLM/OpenRouter) — with **per-call stateless failover chain** and runtime backend switching via MCP tools (`get_llm_status` / `set_llm_backend`, passphrase-gated).
- Claims 98.7% accuracy on FinanceBench-style eval vs ~75% typical vector RAG (their own harness; see §5).
- Notable docs: `README.md` (methodology), `CLAUDE.md` (429-line agent playbook: workflow recipes, decision tree, citation format, rate-limit etiquette), `README-SEC_RAG-SETUP.md` (ops).

## 1. Architecture overview

**CRITICAL CONTEXT DISCOVERED DURING REVIEW:** the Clarion indexer (`ai_buffett_zo/secrag/`) is *already a vendored port of this design* — PageIndex core vendored from `VectifyAI/PageIndex@f50e529` with CIS patches, plus Zo-native fetch/section/tree/search layers, iterated through 15+ PRs (curated section extraction, R-file recovery for pointer-only Items 7/8, priority queue, re-extract-on-upgrade). So this review is a **delta review**: what does the latest sec-rag have that the vendored port lacks?

Pipeline: `fetch_sec.py`/`enhanced_sec_fetcher.py` (EDGAR download, ~6.6 req/s with jitter) → `indexer.py` (parse orchestration) → `parsers/` (HTML→markdown via `html_to_markdown.py` 501 LOC, SEC-aware; also PDF/CSV/text) → `pageindex/` (tree build + LLM node summaries) → `tree_store.py` (one JSON per doc) → `tree_search.py` (retrieval) → `server.py` (MCP surface).

## 2. Section extraction / parsing quality

- `html_to_markdown.py` converts SEC HTML to markdown preserving heading structure before tree-building; SEC-aware heading heuristics.
- Tree building in `pageindex/page_index_md.py` from markdown headings; near-identical to our vendored copy (388 vs our 341 lines; ours strips logging).
- **Our port is AHEAD here**: curated section extraction (`sections.py`, 645 LOC — TOC-aware anchoring on body headers, smart retry), pointer-only detection + R-file recovery via FilingSummary.xml (Items 7/8), iXBRL metadata stripping. None of that exists in reference sec-rag.

## 3. Chunking strategy

Same PageIndex philosophy both sides: nodes = document sections (no fixed-size chunks); LLM summaries attached per node above a token threshold (`summary_token_threshold`); raw text always retained on the node — summaries are navigation-only, never answer sources. Our port adds a structured summary schema (severity 1-5, themes, tickers_or_entities) — richer than reference's free-text summaries. **Reference adds one thing ours lacks: the `questions` field (doc2query-lite)** — at summarization time the LLM also generates hypothetical questions each section answers (`llm._get_retrieval_questions()`, config `retrieval_questions`, default true). Backward compatible (`.get("questions", [])`).

## 4. Retrieval design — THE MAIN DELTA

Reference `tree_search.py` (838 LOC) vs our `search.py` (493 LOC). Both share the two-stage shape (keyword baseline → LLM tree navigation when top score < 3.0). The reference is substantially ahead on stage-1 quality:

1. **BM25F field-weighted scoring** (`_bm25f_score`): proper IDF, per-field length normalization, saturation (k1=1.5, b=0.75), field weights `title:5, questions:4, summary:3, text:1`. Ours is naive term-frequency with a 2x theme boost — no IDF, no length normalization, so long sections dominate and common terms aren't discounted.
2. **doc2query `questions` field** indexed at weight 4.0 — bridges query/document vocabulary gap ("how much cash does X have" matches a Liquidity section whose generated questions include exactly that phrasing).
3. **RRF fusion + query rewriting** (`_rrf_fuse`, `_rewrite_query`, `search_trees`): on weak queries, LLM produces N alternate phrasings; each variant's BM25F ranking + reasoning-based results + optional embeddings are merged by Reciprocal Rank Fusion (k=60, rank-based so scale-free). Degenerate rewrites are harmless (original query's results always folded in). Config-gated (`query_rewrite`), fires only on the weak path.
4. **Phrase bonus + intent detection + structural promotion** (`_phrase_bonus`, `_detect_intent`, `_promote_structural`): exact-phrase matches get a bonus; queries like "risk factors" promote the matching structural section directly.
5. Lightweight stemming + stop-words in `_tokenize` (ours has stop-words, no stemming).
6. Optional embeddings fallback (Ollama `nomic-embed-text`, stored in same JSON) — off by default, vectorless remains the philosophy.

## 5. Evaluation harness (eval/ + bench/)

- FinanceBench-style QA harness under `eval/` (question sets with gold answers; summary.md robust to errored questions) + **optional self-critique verifier pass** (commit 84c1202): a second LLM pass grades each answer against gold before scoring — reduces false "correct" grades.
- `bench/` has a **doc2query A/B harness** with a real writeup (MU FY2025): A/B'd retrieval with and without the questions field — this is how they justified shipping doc2query.
- The 98.7% claim comes from their own harness on their own question set — directionally credible (structure-first retrieval genuinely suits filings) but not independently audited; treat as internal benchmark, not marketing fact.
- **We have no equivalent harness** — our `--profile eval` indexes eval-relevant forms but nothing grades retrieval quality. This is the biggest process gap: we ship retrieval changes blind.

## 6. Config / operational design

- `config.json` + env overrides; per-call stateless LLM failover chain (ollama → openai-compatible → anthropic) with runtime backend switching (passphrase-gated MCP tools). Not needed on Zo — we route through `ZoClient`.
- Background indexing with `batch_id` polling (`check_indexing_status`) — same shape as our queue/status service.
- SEC fetcher: ~6.6 req/s with jitter, honest rate-limit errors surfaced to the agent with wait guidance (CLAUDE.md codifies etiquette). Ours has equivalent throttling.
- `tool_tracer.py`: per-tool call tracing for debugging agent sessions — nice-to-have.

## 7. TOP ATTRIBUTES WORTH PORTING (ranked by research-quality value / port effort+disruption)

1. **BM25F stage-1 scoring** (IDF + field weights + length normalization + phrase bonus + stemming) — direct quality lift on every search; self-contained inside `search.py`; no storage change; low risk. Effort: S-M.
2. **doc2query `questions` field** — add to the summary schema in `tree.py` (one extra field in the existing LLM call, near-zero marginal cost), index at weight 4 in the new BM25F scorer. Backward compatible with existing indexes (`.get("questions", [])`); existing corpus picks it up via the established re-extract-on-upgrade path. Effort: M.
3. **RRF fusion + query rewriting on the weak path** — recall lift exactly where our current search is weakest (vocabulary mismatch); reuses existing ZoClient; config-gated so trivially reversible. Effort: M.
4. **Retrieval eval harness with self-critique verifier** — small gold QA set over indexed filings (DBX/BOX to start), graded automatically; makes every future retrieval change measurable. Effort: M. Process value: highest of all — without it, items 1-3 can't be proven.
5. **Intent detection / structural promotion** — cheap heuristic bundled naturally with item 1. Effort: S.

## 8. Anti-patterns / NOT worth porting

- **MCP server surface + FastMCP transport plumbing** — Zo's native pattern is skills + CLI scripts; the MCP/OAuth/stdio machinery solves a Claude-Desktop problem we don't have.
- **LLM backend zoo** (Ollama/InferX/failover chains/passphrase-gated runtime switching) — ZoClient already solves auth+model routing on Zo; porting this would add config surface and drift risk.
- **Embeddings fallback** — requires a local Ollama embedding model we don't run; the doc2query+RRF combo covers the same vocabulary-gap failure mode vectorlessly, which is the whole point of the design.
- **Their generic HTML→markdown parser as a replacement** — our curated section extraction + R-file recovery is more evolved for 10-K/10-Q; keep ours (the reference would be a downgrade for curated forms).
- Free-text summaries (ours are schema'd; keep ours).
