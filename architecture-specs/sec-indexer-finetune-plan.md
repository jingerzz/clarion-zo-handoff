---
type: project
project: clarion-systems
created: 2026-09-03
last_updated: 2026-09-03
status: planning
---

# SEC Indexer Fine-Tune Plan (small open model, cloud-trained)

Goal: train a ≤4B open model specialized on the indexer's one narrow task —
SEC section/chunk text → structured JSON summary (`one_sentence_summary`,
`key_points`, `themes`, `severity`, `tickers_or_entities`, `retrieval_questions`)
plus the chunk→section synthesis variant. Deploy the result two ways:
GGUF → local Ollama (free daily indexing) and provider serverless LoRA
(fast cheap backfills). Prompts live in `secrag/tree.py`
(SUMMARY/SYNTHESIS templates); routing in `zo_client.py`.

## Honest speed framing (brainstorm conclusion)

On this CPU box the current `gemma4:26b` MoE is already ~3.8B **active**
params, and prompt processing dominates (long inputs, ~300-token outputs).
Measured: 26b MoE ~220 prompt tok/s vs e2b ~128. A dense 4B fine-tune may
NOT beat the 26b MoE locally on wall-clock. The real wins:
1. **Quality at small size** — distilled from a strong teacher, should beat
   26b-with-prompt on this exact schema task.
2. **Cloud burst speed** — same fine-tuned weights on serverless GPU turns a
   multi-day backfill into hours for tens of dollars.
3. Optional local speed IF a small model's CPU prompt throughput measures
   well — benchmark before assuming (Step 0).

## Model candidates (updated 2026-09-03 after deeper Qwen sweep)

Deployment targets: Zo box (376GB RAM, 57-CPU gVisor, Ollama 0.32.5) and
MacBook Pro M4 48GB (MLX). Qwen ecosystem has the deepest community
fine-tune tooling (Unsloth day-0, MLX/mlx-tune, base models released).

**Fine-tune targets (small, cheap to train):**
1. **Qwen3.5-4B** (Mar 2026, Apache 2.0, 262K ctx, native multimodal, base
   weights available) — top pick. Unsloth bf16 LoRA = 10GB VRAM (free Colab
   T4 works); MLX LoRA trains ON the M4 (≈25GB peak, mlx_lm.lora / mlx-tune).
2. **Qwen3.5-2B** (same family) — speed-extreme candidate; 5GB VRAM LoRA;
   if it passes the eval gate, CPU inference is the fastest option on Zo.
3. **Qwen3.5-9B** (same family) — quality ceiling in-family; 22GB LoRA
   (still M4-trainable); dense 9B CPU speed on Zo needs the Step-0 benchmark.

**No-training speed option (run stock, compare against tuned 4B):**
- **Qwen3.6-35B-A3B** (Apr–Jun 2026, Apache 2.0, 35B total / 3B active MoE,
  262K ctx, hybrid Gated DeltaNet attention, thinking + non-thinking) —
  same active-param speed class as current gemma4:26b MoE but far stronger
  (SWE-bench Verified 73.4). Fits easily in 376GB RAM (~20GB Q4). MLX 4-bit
  ≈19.5GB → also runs on the M4. Caveat: new hybrid arch — verify Ollama
  0.32.5+ / llama.cpp support before counting on it. MoE fine-tune is
  possible (Unsloth 74GB VRAM; mlx-tune lists 3.5-35B-A3B stable) but
  costlier — stock-first.
- **Qwen3.8-27B** (Aug 14, 2026, Apache 2.0, dense 27B VLM, 262K ctx, MTP
  head for speculative decoding, AA Intelligence Index 52 — strongest local
  model at time of writing) — Mac-side quality/judge model (~17GB Q4 on M4);
  dense 27B is too slow for bulk CPU indexing on Zo (cf. gemma4:31b, 4-5×).

Dropped: Gemma 4 E4B, Phi-4-mini (weaker community fine-tune mileage than
Qwen; keep gemma4:26b as the incumbent baseline to beat).

Qwen 4 is rumored for Sep 2026 — check before committing training spend.

**MLX trap (2026)**: merged Qwen3.5 LoRA → mlx_lm.convert has a known
divergence bug (mlx-lm #1058). Train in MLX directly or keep the adapter
separate on Mac; do the GGUF export from the HF-format merge for Ollama.

## Status 2026-09-03 — 0.8B-first pilot RUNNING on Zo box

the operator's call: train Qwen3.5-0.8B ON the Zo box first, see how good tiny gets.
Haiku teacher data approved. Project dir: `/home/workspace/qwen-sec-finetune/`
(scripts/ = benchmark-baseline, harvest-training-data, teacher-generate,
train-lora, train-microbench; results/ + data/).

- **CPU LoRA training measured**: 60 tok/s (bf16, 40 threads, 6.4M trainable).
  ⇒ pilot 600 ex × ~2k tok × 2 epochs ≈ 2.4M tok ≈ 11h — overnight-feasible.
- **Harvest reality**: only 103 clean legacy teacher pairs (not ~9k). 2,153
  teacher-tree chunks have EMPTY summaries (May-Jul env bug) and 1,206 more
  are old-prompt era (everything in one_sentence_summary, key_points empty).
- **NEW PRODUCTION BUG FOUND**: `/zo/ask` does NOT enforce `output_format`
  for byok Anthropic models — Haiku returns freestyle JSON (extra keys,
  missing one_sentence_summary/key_points/themes) because the production
  SECTION_PROMPT says "match the schema" without showing it. Constrained
  decoding only exists on the Ollama path. This explains the 1,206 malformed
  legacy summaries AND affects any current byok structured call
  (llm_scores.py). → file repo issue; teacher-generate.py works around it
  with an explicit schema suffix (teacher-side only, stored prompts stay
  production-exact).
- Teacher pilot: 600 chunk examples, max 10k chars, Haiku conc 3 — running.
- Baseline bench running: gemma4:26b ≈ 207-248 t/s prompt, 5-20 t/s gen,
  12/12 schema-valid so far; qwen3.5:0.8b + 4b queued (both pulled).

## Data prep (the corpus is already most of the work)

On disk: 2,051 tree.json.gz under `clarion/sec/` (~626MB). Sample of 400:
~75% `raw-no-llm` (verbatim text, no summaries — perfect fresh inputs),
summaries that exist are from Haiku (`byok:b6ef…`), `ollama:gemma4:26b`,
`zo:openai/gpt-5.4-mini`. ~1,800 summaries per 400 trees ⇒ ~9k corpus-wide.

1. **Harvest** existing Haiku + gpt-5.4-mini summary pairs (input text is in
   the tree next to summary_data) → free training examples. Exclude
   gemma4:26b self-labels unless judge-approved.
2. **Generate** new teacher labels over raw-no-llm trees: stratified sample
   across form types (10-K/10-Q/8-K/20-F/DEF 14A/S-1), tickers, section
   labels, text lengths. Teacher = Haiku (bulk) + Sonnet/Opus (hard cases:
   high-severity 8-Ks, synthesis calls). Use the EXACT production prompt
   templates as inputs.
3. Include both tasks: leaf summaries AND synthesis (chunk summaries →
   section summary), roughly production ratio (sample: 1200 chunks / 997 sections).
4. **Validate**: pydantic schema check, dedup, severity distribution sanity,
   entity spot-checks. Split held-out by TICKER (no leakage). ~500-example
   eval set.
5. Target ~12-20k examples total (~150-250M training tokens at ~10k avg input).

⚠️ Teacher generation on BYOK Haiku burns Claude Max weekly quota (2026-07-30
incident). Options: (a) slow-drip overnight within quota, (b) pay-as-you-go
Anthropic API key just for this (~$150-250), (c) harvest-only first cycle.

## Provider shortlist

| Path | Fit | Cost (this job) |
|---|---|---|
| **Together AI** fine-tuning | Easiest managed; LoRA $0.48/M train tokens ≤16B; serverless inference after; checkpoint download | ~$75-250 train |
| **Fireworks** | Same class, $0.50/M | similar |
| **DIY: Unsloth on RunPod/Lambda A100** | Guaranteed model choice + direct GGUF export; most control | ~$25-60 (10-25 GPU-hrs) |
| OpenPipe | Full managed distillation loop | premium, ~2× inference |
| Predibase | LoRA fleet mgmt | $50-500/job |

Verify before committing: does the managed provider support the chosen base
(Qwen3.5-4B/2B/9B) AND allow weight/adapter download for GGUF export?
If not → DIY path (Unsloth handles the whole Qwen3.5 family). New zero-cost
option: MLX LoRA on the M4 48GB itself — 4B trains overnight on-device.

## Eval gate (before swapping config)

- Schema validity rate (must be ~100% with constrained decoding anyway)
- LLM-judge (Opus) pairwise vs current gemma4:26b outputs on held-out set:
  factual grounding, key_points coverage, severity calibration,
  retrieval_questions usefulness
- End-to-end: index 3-5 known filings, run real thesis queries via search.py,
  compare hit quality
- Local CPU benchmark: prompt+eval tok/s on this box (gVisor settings apply:
  mmap off, 40 threads, batch 1024)

## Budget (first full cycle)

| Item | Lean | Managed |
|---|---|---|
| Teacher data | $0 (harvest + quota drip) | ~$250 (API) |
| Training | ~$25-60 (DIY GPU) | ~$75-250 (Together, 2 epochs) |
| Eval | ~$0-20 | ~$20-50 |
| Backfill inference (optional, cloud) | $0 (local) | ~$20-80 |
| **Total** | **~$50-150** | **~$350-650** |

Iterations 2+ (more data / new base): mostly just training cost again.

## Sequencing

0. Benchmark candidate bases (stock, un-tuned) on-box for CPU throughput +
   baseline quality — kills or confirms the "local speedup" hope early.
1. Build dataset builder script (harvest + stratified sample + teacher gen).
2. Small pilot: 2-3k examples, DIY LoRA on one base, quick judge eval.
3. Full run on winner, dual-deploy (Ollama + serverless), eval gate.
4. Flip `indexing_model` in `clarion/config.json`, keep 26b as fallback;
   reindex per the stale-extraction procedure.

## Open decisions (the operator)

- Teacher budget: quota-drip vs ~$250 API key
- Managed (Together) vs DIY (Unsloth+RunPod) for training
- Whether cloud-burst backfill (paid, fast) is acceptable vs local-only

## v0 eval results (2026-09-05)

Head-to-head, 30 held-out chunks, blind Haiku judge, production Ollama path:

| model | schema ok | median wall s | judged wins | mean score |
|---|---|---|---|---|
| qwen3.5-sec:0.8b-v0 | 26/30 | 19.4 | 4 | 5.67 |
| gemma4:26b | 30/30 | 28.2 | 22 | 7.79 |

- Speed win confirmed (~1.5x end-to-end) but quality gate FAILED: judge cited
  hallucinated entities, factual errors (e.g. board independence), severity
  miscalibration. Disqualifying for an evidence index at v0 size/data.
- The 4 dropped chunks were over-generation: 54-58s runs that hit the 2048-token
  output cap mid-JSON (factual, on-topic content, just too verbose to finish).
  NOT input-length driven — largest successful chunk (19k chars) beat every failure.
- Verdict: do NOT flip indexing_model. Next: (a) eval stock qwen3.6-35b-a3b on same
  harness (zero training cost), (b) optional v1 = 3-5k examples trained on Mac.

## Stock-vs-tuned 0.8B + mitigation tests (2026-09-05)

Did the fine-tune improve anything over stock? Decisively yes — same 30 chunks,
same blind judge:

| model | schema ok | median wall s | judged wins | mean score |
|---|---|---|---|---|
| qwen3.5:0.8b stock | 24/30 | 12.2 | 3 | 3.55 |
| qwen3.5-sec:0.8b-v0 | 26/30 | 19.4 | 17 | 6.50 |

- Tuned wins on coverage/completeness/severity calibration (stock often covers
  ~20-30% of a chunk; tuned ~80-90%). Training signal is real: +2.95 mean score
  from just 442 examples.
- Faithfulness is the weak axis for BOTH: judge found fabrications in stock AND
  tuned outputs (tuned fabricated litigation claims on PLTR, peer-group details
  on DTE; both lost those chunks to stock's thinner-but-faithful output). So
  hallucination is a 0.8B capability floor, not tuning-induced. v1 should target
  2B for faithfulness headroom + teacher examples emphasizing terse, grounded output.
- Stock drops MORE chunks than tuned (6 vs 4) — tuning slightly improved drops.
- Mitigation test on the 4 tuned-model failures: 0/8 recovered. retry 0/4 (at
  temperature=0 a retry is deterministic — same runaway every time; a stochastic
  retry would need temp>0, untested). cap4096 0/4 — all four generated the full
  4096 tokens (~135-141s) and still never closed the JSON. These chunks trigger
  unbounded generation under constrained decoding, deterministically. NOTE: the
  earlier "reran a failed prompt, succeeded in 14s" observation did NOT use
  production-exact settings and should be discounted. Production fix options:
  (a) gemma4:26b fallback on failure (~13% of calls, keeps blended speed win),
  (b) v1 training-side terseness (capped-length teacher outputs), (c) temp>0
  retry — untested. Runtime caps alone do NOT fix it.
