---
title: "Running Local LLM Inference on a Sandboxed Cloud Server: A 2,500× Performance Tuning Case Study"
author: "the Principal · Founder and President, Clarion Intelligence Systems"
date: "July 31, 2026"
---

# Running Local LLM Inference on a Sandboxed Cloud Server

**A 2,500× performance tuning case study — from 0.1 tokens/sec to a production indexing pipeline**

*Clarion Intelligence Systems · July 2026*

---

## Executive Summary

We moved the bulk LLM workload of our SEC filing indexing pipeline off paid API models and onto **local inference** (Ollama on our own cloud server). Out of the box, the local model ran at **0.1 tokens/sec** — completely unusable. After systematic tuning and model selection, the same job that took **330.6 seconds** in the morning ran in **12.9 seconds** by the afternoon — a **25× end-to-end improvement**, and roughly **2,500×** faster than the naive first attempt at raw token throughput.

The total cost of the workload is now **zero** — no API fees, no subscription quota burn.

Three lessons drove the result:

1. **The sandbox is not your laptop.** Virtualized/sandboxed filesystems and CPU quotas break the default assumptions of inference engines. Two settings (`use_mmap`, thread count) accounted for a 250× swing.
2. **Model architecture beats model size.** A Mixture-of-Experts model with ~4B active parameters outperformed a dense 31B model by 4–5× at comparable quality for structured extraction.
3. **Hidden "thinking" is a silent tax.** Reasoning-capable models emit invisible chain-of-thought before structured output. Turning it off cut latency by 4.5× on schema-constrained calls.

---

## Background: Why We Went Local

Clarion's SEC research system indexes EDGAR filings (10-Ks, 10-Qs, 8-Ks, proxies, insider forms) into a searchable tree structure. Each filing requires many LLM calls to summarize sections.

On July 30, a backfill of ~3,500 filings ran against a metered cloud model (Claude Haiku via API subscription). It worked — but it consumed most of a weekly Claude Max subscription quota in one night. Bulk background indexing does not need frontier-model quality; it needs *good-enough structured extraction at zero marginal cost*.

The server itself is well provisioned: **57 usable CPU cores and 512 GB of RAM** (no GPU). That is more than enough to run a mid-size open-weight model on CPU — if configured correctly.

**New policy:** bulk/background LLM work runs locally; interactive, low-volume reasoning stays on paid frontier models.

## The Setup

- **Runtime:** Ollama v0.32.5, registered as a managed system service
- **Hardware:** cloud VM, 57-core CPU quota, 512 GB RAM, no GPU, running under the gVisor sandbox with a 9p network filesystem
- **Candidate models:**
  - `gemma4:31b` — dense, 31.3B parameters, 19 GB quantized
  - `gemma4:26b` — **Mixture-of-Experts**, ~26B total / ~4B active parameters
  - `gemma4:e2b` — small fallback model, 7.2 GB

## Starting Point: 0.1 Tokens Per Second

The first live call through the 31B model produced ~0.1 tok/s of output. At that rate, a single filing summary would take over an hour; the pipeline was effectively dead. Nothing was "broken" — CPU showed activity, the model loaded, output was correct. It was just catastrophically slow.

## Fix 1: Stop Memory-Mapping Model Weights (the 9p filesystem trap)

By default, llama.cpp (Ollama's engine) **memory-maps** model weights from disk — the OS pages in weights on demand. On a normal machine this is a fine default.

On this server, the filesystem is **9p** (a network filesystem protocol) running under the **gVisor** sandbox. Every page fault on the mmap'd weights traverses the sandbox's filesystem layer — millions of tiny, expensive round-trips during inference.

**Fix:** `use_mmap: false` — load the full weights into anonymous RAM once at model load. With 512 GB of RAM, holding a 19 GB model in memory is trivial.

This single flag took the model from unusable to merely slow.

## Fix 2: Use Fewer Threads Than You Have Cores (the CPU quota trap)

The box advertises 64 cores, but the container's cgroup quota is exactly **57.0 CPUs** (the platform reserves 7). llama.cpp synchronizes all threads at per-layer barriers — and when the thread count is at or near the enforced quota, the scheduler starves individual threads, every barrier stalls, and throughput collapses.

A thread sweep on the 31B model (prompt / eval tokens per second):

| Threads | Prompt tok/s | Eval tok/s |
|---:|---:|---:|
| 8 | 12.6 | 2.3 |
| 16 | 23.5 | 3.2 |
| 24 | 32.2 | 2.7 |
| 32 | 40.5 | 4.0 |
| **40** | **48.5** | **3.3** |
| 48 | 42.7 | 2.3 |
| 57 (full quota) | 19.1 | **0.1** |

The counterintuitive result: **using every available core is the single worst configuration** — 40 threads is ~30× faster at generation than 57. The sweet spot leaves ~30% of the quota as scheduling headroom.

We also raised `num_batch` from 512 to 1024 for a further ~5% prompt-processing gain.

## Fix 3: Pick the Right Architecture — MoE Over Dense

With the runtime tuned, the dense 31B model still only generated ~4 tok/s — full filings took minutes. Instead of stepping down to the small 7 GB model (with a real quality cost), we tried **`gemma4:26b`, a Mixture-of-Experts model**: ~26B total parameters but only **~4B active per token**.

MoE models route each token through a small subset of expert subnetworks, so compute per token resembles a 4B model while retaining much of a large model's knowledge. On CPU — where compute is the bottleneck — this is a near-ideal trade.

| Model | Architecture | Prompt tok/s | Eval tok/s |
|---|---|---:|---:|
| gemma4:31b | dense 31B | ~48 | ~4 |
| **gemma4:26b** | **MoE, ~4B active** | **~220** | **~16** |
| gemma4:e2b | small dense | ~128 | ~25 |

The MoE model was **4–5× faster than the dense model** at comparable extraction quality — and faster at prompt processing than the model one quarter its size.

## Fix 4: Turn Off Hidden "Thinking" for Structured Output

The final surprise: identical structured-summary calls on the tuned 26B model took 157 seconds sometimes, 13 seconds others. The cause: gemma4 models are *thinking-capable* — before emitting the requested JSON, the model generates 2,000–3,000 characters of **hidden chain-of-thought reasoning** that is discarded but still costs full generation time.

For schema-constrained extraction ("summarize this section into this exact JSON shape"), the reasoning adds little. Setting `think: false` on the API call:

| Configuration | Same structured call |
|---|---:|
| 26B with thinking (default) | 58.2 s |
| 26B thinking off | **12.9 s** |

A **4.5× improvement** from one flag — kept off by default, re-enabled per-call for quality-critical work.

## Results: Morning vs. Afternoon

Like-for-like benchmark — the same Coca-Cola 10-Q, indexed end-to-end through the real production pipeline:

| Stage | Configuration | Tree-build time |
|---|---|---:|
| Morning (first working run) | 31B dense, untuned defaults, thinking on | 330.6 s |
| Midday | 26B MoE, tuned runtime, thinking on | 156.9 s |
| **Afternoon (final)** | **26B MoE, tuned runtime, thinking off** | **12.9 s** |

**25× faster end-to-end** — and against the initial 0.1 tok/s state, the effective improvement is on the order of thousands. A multi-thousand-filing backfill went from "multi-week, or pay for API" to **feasible overnight, free**.

Structured output uses Ollama's constrained decoding (the JSON schema is enforced at the decoder level), so the local path actually gives a *stronger* format guarantee than the cloud API did.

## The Final Configuration

| Setting | Value | Why |
|---|---|---|
| Model (bulk indexing) | `gemma4:26b` (MoE) | best speed/quality on CPU |
| Fallback | `gemma4:e2b` | small, fast |
| `use_mmap` | `false` | avoid 9p/gVisor page-fault storm |
| `num_thread` | `40` | ~70% of the 57-CPU quota; full quota collapses |
| `num_batch` | `1024` | ~5% prompt gain |
| `think` | `false` | 4.5× faster structured calls |
| Interactive/reasoning work | frontier API models | low volume; quality matters |

## Takeaways for Anyone Running Local Inference in a Container

1. **Benchmark on the actual target box.** Defaults tuned for bare-metal laptops can be 100–1000× off in a sandboxed VM.
2. **Check your real CPU quota** (`cpu.cfs_quota_us`), not the advertised core count — and leave headroom. More threads is often slower.
3. **If the filesystem is networked or virtualized, disable mmap** and load weights into RAM.
4. **Prefer MoE architectures on CPU.** Active-parameter count, not total size, drives per-token cost.
5. **Disable thinking/reasoning modes for structured extraction.** You pay full price for tokens you never see.
6. **Route by workload economics:** bulk + repetitive → local and free; interactive + judgment-heavy → frontier API.

---

*the Principal · Founder and President, Clarion Intelligence Systems*
