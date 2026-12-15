# Vector A — Custom Silicon Substitution

**Workstream:** NVDA Deep Dive, Phase 3 · **Analyst:** Clarion Intelligence Systems
**Date:** 2026-09-03 · **NVDA:** $224.41, $5.42T mkt cap
**Question being tested:** Are hyperscaler in-house accelerators actually displacing NVIDIA purchases, and what observable disclosure would constitute an early-warning signal worth codifying into the NVDA thesis kill conditions?

**Source of the claim under test:** Jeffrey Emanuel, "The Short Case for Nvidia Stock" (2025-01-25), saved at `../sources/2025-01-25-emanuel-short-case-for-nvidia.md`. Emanuel's mechanism: customers don't need to *beat* NVIDIA, only to be "good enough" at breakeven margins against NVIDIA's ~75% gross margin. 19 months later NVDA revenue *accelerated* (FQ2-FY27 +106% YoY). This memo asks whether the mechanism is nonetheless building beneath the surface.

---

## 0. Source discipline note

The 2026 AI-infrastructure information environment is heavily polluted by AI-generated content farms that recycle and mangle numbers. This memo tiers its sources:

- **Tier 1 (load-bearing, primary):** SEC filings fetched directly from EDGAR, company IR blogs, earnings call transcripts, company press releases.
- **Tier 2 (corroborating, reputable trade/financial press):** CNBC, Reuters (via aggregators), Tom's Hardware, The Next Platform, The Information (secondhand), SemiAnalysis.
- **Tier 3 (directional only, flagged inline):** content farms and syndicators — `tech-insider.org`, `ainvest.com`, `hashrateindex.com`, `happyrock.cloud`, `buildmvpfast.com`, `siliconanalysts.com`. Used **only** where no better source exists, and always marked ⚠️.

No conclusion in this memo rests on a Tier 3 source alone. All NVDA financial and concentration data is Tier 1, extracted directly from EDGAR (CIK 1045810).

---

## 1. Current-state map per hyperscaler

### 1.1 Google — TPU (the only mature program, and now externalizing)

| Item | Reading | Source / date |
|---|---|---|
| Current generation | TPU v7 "Ironwood," GA 2026. 9,216 chips/superpod, 9.6 Tb/s ICI. 10x TPU v5p, >4x per-chip vs v6e Trillium, training **and** inference | Google Cloud blog, "Ironwood TPUs and new Axion-based VMs" |
| Next generation | TPU 8 in two SKUs — **8t** (training) and **8i** (inference). Superpod to 9,600 8t chips, 2PB shared memory | Google Cloud Next, 2026-04-22/24 |
| Supply chain | Broadcom remains high-perf core partner; **MediaTek added** for I/O + TSMC coordination on next-gen Ironwood, explicitly to reduce Broadcom dependence and cost | Jon Peddie Research, 2026 |
| Volume ambition | "Millions" of v7 TPUs planned for 2026 ⚠️ | Jon Peddie Research (Tier 2/3) |
| **External sales — the structural break** | Alphabet began **delivering TPU hardware into third-party customers' own data centers** — first time in TPU's 10-year history. Small revenue recognized in 2026, **vast majority in 2027**. TPU hardware agreements are inside the cloud backlog | Alphabet Q1 2026 earnings call (CFO Anat Ashkenazi), ~2026-04 |
| Anchor external customer | Anthropic: up to **1 million TPUs / >1 GW**; Broadcom disclosed a **$21B order** attributable to Anthropic | Anthropic (2025-10); Broadcom disclosure via trade press, 2026-08 |
| Expansion | Anthropic + Google + Broadcom, **multiple gigawatts** of next-gen TPU capacity coming online **starting 2027**, vast majority US-sited | anthropic.com, 2026-04-06 |
| Second external customer | **Meta** signed multi-year, multibillion deal to **rent** Google TPUs for training; separately in talks to **buy** TPUs for its own data centers from 2027 | The Information, 2026-02-26/27 |
| Financial context | Q2 2026 capex $44.9B; FY26 guidance raised to **$195–205B** (from $180–190B); Google Cloud revenue $24.8B +82%; cloud backlog **$514B**; cloud op margin 35.6%; **first-ever negative quarterly FCF, −$5.9B** | Alphabet Q2 2026 (2026-07-22/23), Reuters |

**Read:** Google is the only hyperscaler whose custom silicon has crossed from cost-avoidance into a *merchant revenue business*. The Meta and Anthropic deals mean TPU is now competing for the same dollars NVIDIA sells into, not merely displacing internal purchases. This is the single most structurally significant development in the vector — but note the revenue timing: **2027**, not 2026.

### 1.2 Amazon — Trainium (largest deployed custom fleet by unit count)

| Item | Reading | Source / date |
|---|---|---|
| Project Rainier | ~500,000 Trainium2 chips at October 2025 activation; scaled past **1 million by end 2025**. $11B campus, 7 buildings; +23 buildings planned to **>2.2 GW** | AWS News Blog 2025-11-03; SiliconANGLE 2025-10-29 |
| Trainium3 | AWS's **first 3nm** chip, co-developed with Anthropic, deploying at New Carlisle. >5x output tokens/MW vs Trainium2. EC2 UltraClusters 3.0 scale to **1M Trainium chips**, 10x prior gen | AWS re:Invent 2025; Amazon corporate |
| Anthropic commitment | **>$100B over 10 years** on AWS; up to **5 GW** Trainium capacity; ~**1 GW of Trainium2/3 online by end 2026**. Amazon invests $5B now + up to $20B milestone-gated (on top of $8B prior) | Amazon/Anthropic, 2026-04-20 |
| OpenAI commitment | **2 GW** of Trainium capacity via AWS, **beginning 2027** | Amazon corporate, 2026 |
| Disclosed scale | Jassy, Q2 2026 call: *"Our Chips revenue run rate is now over **$25 billion**"* (Trainium + Graviton combined) | Amazon Q2 2026 earnings call, 2026-07-30 |
| Trainium4 | Announced Dec 2025 for late-2026/early-2027. 3x FP8, 6x FP4, 4x memory bandwidth vs Trainium3. **Supports NVIDIA NVLink Fusion — enabling hybrid Trainium + NVIDIA clusters** | Tom's Hardware, 2026-05 |
| Financial context | Q2 2026 capex **$53.1B**; FY26 guidance raised ~$200B → **~$220B** (attributed to memory prices); AWS +37% YoY (fastest in 18 quarters); backlog **$496B** | Amazon Q2 2026, 2026-07-30 |

**Read:** Amazon has the largest deployed custom-silicon fleet by units and the deepest customer lock-in (Anthropic). The **$25B chips run-rate is the only hard, management-stated custom-silicon revenue figure any hyperscaler discloses** — and it bundles Graviton CPUs, so the Trainium-only number is smaller. Note the Trainium4 NVLink Fusion support: Amazon is designing for *coexistence* with NVIDIA, not replacement.

### 1.3 Microsoft — Maia (announcement-to-deployment gap is the story)

| Item | Reading | Source / date |
|---|---|---|
| Maia 200 | Announced **2026-01-26**. TSMC 3nm, 140B+ transistors, 216GB HBM3e @ 7TB/s, 272MB SRAM, >10 PFLOPS FP4 / >5 PFLOPS FP8, 750W TDP. Inference-focused, two-tier Ethernet scale-up | Microsoft official blog, 2026-01-26 |
| Schedule slip | Roughly **two years behind original roadmap**; attributed to late design changes, simulation instability, chip-team attrition ⚠️ | datagravity.dev (Tier 3), corroborated directionally by IHL Group |
| Deployment reality | Mass production Jan 2026, but **confined to two US data centers as of August 2026** (US Central/Des Moines; US West 3/Phoenix next). **Not generally available to Azure customers.** Has not served an external frontier model at production scale | Tech Times, 2026-08-11 ⚠️ (Tier 3, but consistent across multiple independent reports) |
| NVIDIA dependence | **~70% of Azure AI workloads still running on NVIDIA** as of late 2025. Committed Maia capacity wait times **18–24 months vs 2–3 months for Google TPU** | hashrateindex ⚠️ (Tier 3 — directional only, but the wait-time contrast is a useful maturity signal) |
| Maia 300 | Third attempt; reportedly seeking ~300K TSMC units; September 2026 reveal expected. Marvell is engineering partner | Tech Times, 2026-08-11 ⚠️ |
| Financial context | FY26Q4 (rep. 2026-07-29) quarterly capex **$41.0B**; full-FY cash capex $115.95B (+80%); CY2026 capex restated to **~$175B** (from ~$190B, financing→operating lease reclassification — *not* a spending cut); commercial RPO **$678B**. Nadella: GPUs sitting idle in inventory for lack of **power**, not demand | Microsoft FY26Q4, 2026-07-29 |

**Read:** Maia is the clearest falsification of the "hyperscalers will just build their own" thesis in its naive form. Microsoft — the best-capitalized software company on earth, with the most valuable AI workload in the world — has been trying for three generations and still runs the overwhelming majority of Azure AI on NVIDIA. Custom silicon is *hard*, and the constraint that actually binds Microsoft right now is **electricity, not chip choice**.

### 1.4 Meta — MTIA (broadest inference deployment, explicit "complement not replace")

| Item | Reading | Source / date |
|---|---|---|
| Deployed today | **"Hundreds of thousands of MTIA chips"** already deployed across Meta's apps for **inference on organic content and ads** | Meta technical blog, ~2026-03 |
| Roadmap | Four new chips on a **~6-month cadence**: MTIA **300** in production (ranking/recommendation training); **400** in lab testing; **450** and **500** targeted at inference, mass deployment **early 2027** and **later 2027**. 300→500: HBM bandwidth +4.5x, compute FLOPs +25x | Meta technical blog / Tom's Hardware, 2026-03-12 |
| Portability | Software stack runs natively on **PyTorch, vLLM, Triton**, with `torch.compile`/`torch.export` — production models deploy on GPU **and** MTIA **without MTIA-specific rewrites** | Meta technical blog, 2026-03 |
| Modularity | 400/450/500 share chassis, rack and network infrastructure — new generations drop into the existing physical footprint | Meta technical blog, 2026-03 |
| "Iris" | MTIA v3/v4 "Iris" — mass production **September 2026**, stated aim to **double** Meta's compute capacity | Reuters via TNW, 2026-07-09 |
| Broadcom deal | Partnership extended **through 2029**; initial deployment **>1 GW** of MTIA on **2nm** | Announced 2026-04-15 |
| Simultaneous merchant buying | 6 GW of **AMD** Instinct (Helios racks, shipments from H2 2026); a reported ~$100B/5yr AMD agreement; a separate **NVIDIA** agreement for millions of Blackwell and Rubin GPUs; **plus** renting Google TPUs | Multiple, 2026-02/2026-04 |
| Financial context | Q2 2026 capex **$31.1B** (+83% YoY); FY26 guidance raised to **$125–145B**; EPS $6.18 missed by ~14%; quarterly FCF just **$0.78B**; stock −10% on 2026-07-30 | Meta Q2 2026, 2026-07-29 |

**Read:** Meta's own framing is explicitly **additive**: MTIA for high-volume internal inference (ranking, recommendation, ads, content moderation); NVIDIA for frontier training; AMD and Google TPU as supply-diversification hedges. The `torch.compile` portability is the genuinely dangerous detail for NVIDIA — it means the CUDA switching cost, at least for Meta's own production models, has already been engineered away. **That is a CUDA-moat datapoint, not a volume datapoint** (see Vector B).

### 1.5 OpenAI — "Jalapeño" / Titan (real, named, and still a 2027 story)

| Item | Reading | Source / date |
|---|---|---|
| Origin | Broadcom collaboration announced **2025-10-13**: **10 GW** of OpenAI-designed accelerators, racks deploying H2 2026 → complete end 2029. Term sheet signed; no disclosed definitive agreement | openai.com, 2025-10-13 |
| Unveiled | **"Jalapeño"** (codename Titan) revealed **2026-06-24**. Hock Tan: **~50% better cost efficiency** than standard AI GPUs, performance "on par with NVIDIA's." Engineering prototypes in OpenAI labs running real ML workloads incl. GPT-5.3-Codex-Spark at production frequency/power | OpenAI/Broadcom joint announcement, 2026-06-24; Reuters |
| Schedule | Internal push for Q2 2026 rollout **slipped to Q3 2026 at earliest**. Initial volume production/large-scale deployment targeted **end of 2026**, scaling through 2029. Broadcom committed **1.3 GW of Jalapeño capacity for 2027** | The Information via Tom's Hardware; Broadcom June 2026 earnings call |
| Countervailing | NVIDIA finalized a **$30B direct investment** into OpenAI (Feb 2026, part of a $110B round), securing deployment of **10 GW** of NVIDIA systems — 3 GW inference + 2 GW training on Vera Rubin | VentureBeat, 2026 |
| Also | OpenAI committed **2 GW of AWS Trainium** from 2027 | Amazon corporate, 2026 |
| Financing vehicle | Broadcom **AI XPV Platform** (2026-06-09) with Apollo and Blackstone as anchors — >**20 GW** of XPU capacity through 2028, initial **$35B** tranche, funding Anthropic and OpenAI buildouts | Broadcom, 2026-06-09 |

**Read:** OpenAI is simultaneously the largest *new* custom-silicon program and one of NVIDIA's largest customers — the latter partly because NVIDIA paid $30B for the privilege. Jalapeño is real silicon with credible economics, but **material volume is a 2027 event**, and OpenAI's aggregate compute ambition (33 GW disclosed) is large enough that Jalapeño's 1.3 GW in 2027 is additive capacity, not a swap.

---

## 2. Additive vs. substitutive — the verdict

### 2.1 The two measurement frames disagree, and that is the whole answer

| Frame | 2024 | 2025 | 2026 | Direction |
|---|---|---|---|---|
| **NVDA share of AI accelerator *revenue*** ⚠️ | ~87% | ~81% | ~75%E | Eroding ~4pp/yr |
| **ASIC share of AI server *shipments*** | — | — | **27.8%** (highest since 2023) | Custom ASIC units +44.6% YoY vs merchant GPU +16.1% |
| **NVDA absolute Data Center revenue** | $115.2B (FY25) | $193.7B (FY26) | ~$330–390B run-rate | +68%, then +117% YoY in FQ2-FY27 |
| **Big-4 hyperscaler capex** | ~$230B | ~$410B | **~$725–745B** | +77–79% |

Sources: Counterpoint via Tom's Hardware 2026-05 (unit share); Silicon Analysts ⚠️ Tier 3 (revenue share — *directional only*); NVDA 10-K/10-Q (Tier 1); FT analysis of company guidance (capex).

Unit share and revenue share diverge because an NVIDIA rack sells at ~75% gross margin and a custom ASIC is transferred internally at roughly cost. **Custom silicon can take a third of the units while taking well under a fifth of the dollars.** Any analysis that quotes one number without the other is misleading.

### 2.2 The best available hard quantification: the Custom Silicon Ratio

The cleanest apples-to-apples measure available uses only audited, quarterly, public numbers — no third-party estimate required:

> **CSR = Broadcom AI semiconductor revenue ÷ NVIDIA Data Center revenue**

Broadcom designs the XPUs for Google, Meta, OpenAI, Anthropic, Apple and one other (six confirmed customers as of Q1 FY26) and holds ~70%+ of the custom AI accelerator design-services market; Marvell holds ~20–25% (AWS Trainium, Microsoft Maia). Broadcom's AI line includes AI networking, but so does NVIDIA's Data Center line — the comparison is roughly like-for-like at the "AI datacenter silicon" level.

| Period | Broadcom AI semi rev | NVDA Data Center rev | **CSR** |
|---|---|---|---|
| FY2024 / NVDA FY25 (~CY24) | $12.2B | $115.2B | **10.6%** |
| FY2025 / NVDA FY26 (~CY25) | ~$20B | $193.7B | **10.3%** |
| AVGO Q2-FY26 (May '26) / NVDA FQ1-FY27 (Apr '26) | $10.8B | $75.2B | **14.4%** |
| AVGO Q3-FY26 guide (Aug '26) / NVDA FQ2-FY27 (Jul '26) | ~$16.0B | $89.0B | **18.0%** |
| FY2026 guide / NVDA CY26E | ~$56B | ~$328–390B | **14–17%** |
| FY2027 target / NVDA CY27E | >$100B | ? | **17–22%** |

**The CSR was flat at ~10% through 2024–2025 and inflected sharply in 2026, roughly +4pp in a single quarter (14.4% → 18.0%).** That is the substitution mechanism becoming visible in public data for the first time. It is also, importantly, still *small*.

Latest comparable YoY growth: **Broadcom AI semiconductor +143%** (Q2-FY26) vs **NVIDIA Data Center +117%** (FQ2-FY27). Custom silicon is outgrowing NVIDIA by ~26 percentage points — real, but nowhere near the 3–5x differential that rapid displacement would require.

### 2.3 The arithmetic that settles the question

NVDA revenue growth ≈ (1 + TAM growth) × (1 + relative share change) − 1.

At the observed relative share erosion of **−7.4%/yr** (81% → 75%), the TAM growth rate at which NVDA revenue goes **flat** is:

> **+8.0%**

Actual 2026 big-4 capex growth: **+79%**. NVIDIA has roughly **71 percentage points of margin of safety** on this variable.

**This is where Emanuel's essay fails — and it fails on arithmetic, not on mechanism.** The mechanism he described is correct and is now measurably operating: custom silicon delivers 30–50% lower TCO at scale, Hock Tan claims ~50% better cost efficiency for Jalapeño, and the hyperscalers are all building. What Emanuel got wrong was the *denominator*. He needed share loss to matter at a moment when TAM growth was decelerating. Instead TAM growth accelerated to ~79%, which drowns a 7%/yr relative share loss by an order of magnitude.

**The danger to NVIDIA is therefore not gradual share erosion. It is the conjunction: TAM growth decelerating *and* share erosion accelerating in the same window.** A kill condition that watches only one of these will fire late or fire falsely. This directly shapes the amendment in §4.

### 2.4 The surprise in the filings: NVDA's disclosed concentration *fell*

Extracted directly from EDGAR (CIK 1045810). "Direct customers" are OEMs/ODMs/system integrators/CSPs — the hyperscalers themselves appear largely as *indirect* customers, which NVIDIA does not quantify. This is an imperfect but the only auditable proxy.

| Period | Direct customers >10% of revenue | Top-N sum |
|---|---|---|
| FY2024 (Jan '24) | 13% | **13%** |
| FY2025 (Jan '25) | 12%, 11%, 11% | **34%** |
| FQ1-FY26 (Apr '25) | 16%, 14% | **30%** |
| FQ2-FY26 (Jul '25) | 23%, 16% | **39%** |
| FQ3-FY26 (Oct '25) | 22%, 15%, 13%, 11% | **61%** ← peak |
| FY2026 (Jan '26) | 22%, 14% | **36%** |
| FQ1-FY27 (Apr '26) | 21%, 17%, 16% | **54%** |
| **FQ2-FY27 (Jul '26)** | **16% — one customer only** | **16%** ← trough |
| H1-FY27 | 16%, 15%, 13% | **44%** |

**The brief's structural hypothesis — "rising Big-4 concentration + rising internal-silicon capability = structural fragility" — is not supported by the filings.** Concentration *peaked* at FQ3-FY26 (61% across four customers) and has fallen sharply since. In FQ2-FY27, **only a single direct customer exceeded 10% of revenue**, the lowest disclosed concentration in eight quarters.

Corroborating signals of broadening, same 10-Q:
- **Accounts receivable concentration broadened across more names:** five direct customers at 22/14/13/11/10% of AR at 2026-07-26, versus three at 25/18/13% at 2026-01-25.
- **Non-US revenue jumped** to 38% of revenue in FQ2-FY27 (from 30% in FQ2-FY26) — consistent with sovereign and international buyers entering.
- NVIDIA now names **"AI model makers"** as a distinct direct-customer category in the FQ2-FY27 10-Q, a category absent from the FY25 10-K.

**Interpretation.** NVIDIA's revenue base is diversifying away from the Big-4 hyperscalers toward neoclouds, sovereign buyers, AI labs purchasing directly, and enterprise. This structurally *dilutes* custom-silicon substitution risk — the customers building their own chips are becoming a smaller fraction of NVIDIA's revenue. **But it substitutes a different fragility: credit quality.** The FQ2-FY27 10-Q newly discloses that NVIDIA is *"provid[ing] longer payment terms ranging from 90 days up to one year to assist customers with large data center builds"* for investment-grade customers, and accounts receivable rose **$24.6B in H1-FY27** on *"extended payment terms on large multi-quarter agreements."* AR of $63.1B against quarterly revenue of $96.2B is ~60 days — elevated and rising. NVIDIA is increasingly vendor-financing its own demand. That belongs in a separate vector, but it is the risk that custom-silicon diversification has *created*.

### 2.5 Verdict

> **ADDITIVE at the level of NVIDIA's revenue and earnings through at least FY2028. SUBSTITUTIVE and accelerating at the level of marginal unit share and incremental capex allocation. The substitution is real, is measurable for the first time in 2026 (CSR 10% → ~18%), and is currently invisible in NVIDIA's P&L only because the pie is growing roughly ten times faster than NVIDIA's share is eroding.**

**Confidence levels, stated explicitly:**

| Claim | Confidence | Basis |
|---|---|---|
| Additive through FY2027 (NVDA revenue grows despite share loss) | **HIGH** | Tier 1 filings + management guidance; $279B supply commitments; +71pp arithmetic margin of safety |
| Custom silicon is genuinely taking unit share, and the rate is accelerating | **HIGH** | Broadcom audited revenue, Counterpoint unit data, CSR inflection — three independent measures agree |
| NVDA revenue share erodes ~4–7pp/yr through 2027 | **MODERATE** | Best available estimate is Tier 3 (Silicon Analysts); direction corroborated, magnitude not independently verified |
| Google TPU external sales become a material NVIDIA revenue competitor | **MODERATE** | Alphabet Tier 1 confirmed the mechanism and the backlog inclusion, but revenue is 2027-weighted and unquantified |
| Terminal share post-2028 | **LOW** | Depends on unresolved variables: power availability, CUDA abstraction (Vector B), whether ASIC roadmaps sustain a 6-month cadence |
| The brief's "rising Big-4 concentration" premise | **REJECTED** | Tier 1 filing data shows the opposite; concentration peaked FQ3-FY26 and fell to an 8-quarter low in FQ2-FY27 |

**Three findings that cut *against* the substitution thesis and deserve weight:**
1. **Microsoft is the control experiment.** Three Maia generations, ~2 years late, two data centers, no GA, ~70% of Azure AI still on NVIDIA. The best-resourced possible challenger has not managed it.
2. **Trainium4 supports NVIDIA NVLink Fusion.** Amazon is engineering for hybrid Trainium+NVIDIA clusters — designing for coexistence, not replacement.
3. **The binding constraint is power, not silicon.** Nadella: GPUs sitting idle in inventory for lack of electricity. Microsoft's ~$80B Azure backlog is power-constrained. Alphabet is "supply-constrained" and leaning on third-party capacity. In a power-constrained world, hyperscalers buy *every* accelerator they can energize — which is structurally additive.

---

## 3. Leading-indicator table

Eight observables, ordered by signal quality. Each is public, recurring, and has a stated danger threshold.

| # | Indicator | Source & cadence | Current reading (2026-09-03) | Danger threshold for NVDA |
|---|---|---|---|---|
| **1** | **Custom Silicon Ratio** — Broadcom AI semiconductor revenue ÷ NVIDIA Data Center revenue | AVGO 10-Q + earnings call; NVDA 10-Q. Quarterly, AVGO reports ~3 wks after NVDA | **~18%** (AVGO Q3-FY26 guide $16B / NVDA FQ2-FY27 DC $89.0B). Trend: 10.6% → 10.3% → 14.4% → 18.0% | **CSR >30% for 2 consecutive quarters**, or a single-quarter jump of **>6pp**. At 30% the custom channel is large enough that NVIDIA's pricing power is contestable |
| **2** | **Growth differential** — AVGO AI semi YoY growth minus NVDA Data Center YoY growth | Same as #1. Quarterly | **+26pp** (AVGO +143% vs NVDA DC +117%) | **>+60pp for 2 consecutive quarters.** Isolates share shift from cycle: a capex downturn slows both; divergence is substitution |
| **3** | **NVDA disclosed direct-customer concentration** (sum of all direct customers >10% of revenue) | NVDA 10-Q/10-K, "Concentration of Revenue." Quarterly | **16%** in FQ2-FY27 (one customer). 8-quarter range 16–61%. Peak was FQ3-FY26 | **Rising back above 55% while NVDA DC growth decelerates below 30% YoY.** Re-concentration into a shrinking hyperscaler base is the fragile state; today's low reading is the *safe* one |
| **4** | **Alphabet external TPU revenue recognition** | Alphabet 10-Q/10-K + earnings call; cloud backlog composition. Quarterly | Deliveries into customer DCs began 2026; **"small percent" of revenue in 2026, majority in 2027**; inside the $514B cloud backlog, unquantified | **Alphabet separately quantifying TPU hardware revenue at >$10B annualized**, or disclosing TPU hardware as a named revenue line. Disclosure granularity itself is the signal — companies break out what has become material |
| **5** | **Amazon "chips revenue run rate"** | Amazon earnings call (Jassy has now stated it twice). Quarterly | **>$25B run-rate** (Q2 2026), includes Graviton CPUs | **>$60B run-rate**, or Amazon breaking out Trainium separately from Graviton. Also watch: any statement that Trainium share of *AWS internal* AI capacity exceeds 50% |
| **6** | **Microsoft Maia general availability** | Microsoft Azure product announcements; MSFT 10-K segment commentary. Event-driven | **Not GA.** Two US data centers, internal only as of Aug 2026; ~70% of Azure AI still NVIDIA; Maia capacity wait 18–24 months | **Maia reaching Azure GA with a published price/performance advantage, AND a named external frontier-model customer.** Microsoft is the control experiment — if *Microsoft* succeeds, the "custom silicon is too hard" defense collapses |
| **7** | **NVDA supply & capacity commitments** (forward demand proxy) | NVDA 10-Q, Note 10 Commitments. Quarterly | **$279B** (was $119B prior quarter, +134% QoQ). Total commitments $366B | **Any sequential *decline*.** NVIDIA only commits this capital against visible demand; a down-tick would be management's own admission that forward orders are softening — the earliest internal signal available |
| **8** | **Hyperscaler useful-life assumptions on servers** | GOOG/AMZN/MSFT/META 10-K Note 1 (Significant Accounting Policies). Annual, Jan–Apr filings | **Diverging.** AMZN shortened a subset 6→5 yrs (eff. Jan 2025); META extended to 5.5 yrs (same month, +$2.9B 2025 profit); MSFT and GOOG at 6 yrs since 2022–23 | **A second hyperscaler shortening** to ≤5 yrs. Signals the fleet is being refreshed faster than depreciated — which pressures capex ROI, compresses the pie, and is a *cycle* warning that would compound with share loss |

**Notes on indicator design.** #1 and #2 are the workhorses: both use audited quarterly numbers, require no third-party estimate, and are available within weeks of each NVDA print. #3 inverts the brief's premise — the danger state is re-concentration *combined with* deceleration, not concentration alone. #7 is the only indicator sourced from NVIDIA's own forward commitments rather than backward results, and is therefore the earliest-firing of the eight.

---

## 4. Proposed kill-condition amendment

**Status: PROPOSED ONLY.** `clarion/theses/NVDA.md` has not been edited. Existing kill conditions #1–#3 are unchanged; per the thesis's hard rule, none are weakened.

### Rationale

Existing KC #1 (hyperscaler capex declines QoQ for 2 consecutive calls) tests **TAM contraction**. Existing KC #3 (GM <65% for 2 quarters) tests **pricing pressure**. Neither tests **share loss inside a growing market** — which §2.3 shows is precisely the state in which custom-silicon substitution becomes lethal. A share-loss condition must be two-legged, because a single-legged version fails in both directions: an NVDA-only deceleration trigger would fire on any cycle wobble (false positive), and a custom-silicon-only growth trigger would fire today (also a false positive — custom silicon is growing fast *and* NVIDIA is growing faster in absolute dollars).

### Proposed KC #4 — Custom silicon displacement confirmed

```yaml
- id: 4
  trigger: >-
    Custom silicon takes share in a decelerating market — BOTH legs true in the
    SAME quarter, for 2 consecutive quarters:
    (a) NVDA Data Center revenue grows less than 25% YoY; AND
    (b) Broadcom AI semiconductor revenue grows more than 60% YoY.
    Two legs are required by design: a pure AI-capex downturn slows both
    NVIDIA and the custom-ASIC channel together, and would be caught by
    kill condition #1. Divergence between the two is what isolates
    substitution from cycle.
  severity: null
  monitor: >-
    NVDA 10-Q Data Center segment revenue (SEC EDGAR CIK 1045810);
    AVGO 10-Q AI semiconductor revenue plus earnings-call disclosure
    (CIK 1730168). Quarterly, evaluated ~3 weeks after each NVDA print
    when AVGO reports. Track the Custom Silicon Ratio (AVGO AI revenue
    / NVDA Data Center revenue) alongside; baseline 2026-09-03 = ~18%,
    up from ~10% across 2024-2025.
  last_checked: '2026-09-03'
  status: clear
```

**Current reading against the trigger:** Leg (a) NVDA Data Center +117% YoY — far above the 25% floor, **not met**. Leg (b) Broadcom AI semiconductor +143% YoY — above the 60% threshold, **met**. One of two legs. **Status: clear.**

### Optional companion KC #5 — Concentration re-tightening under deceleration

Propose only if the operator wants the customer-mix dimension explicitly monitored. It encodes the corrected version of the brief's original hypothesis: concentration is dangerous *when paired with* deceleration, not on its own.

```yaml
- id: 5
  trigger: >-
    NVDA's disclosed direct-customer concentration (sum of all direct
    customers individually representing 10% or more of quarterly revenue)
    rises above 55% while Data Center revenue growth is below 30% YoY,
    for 2 consecutive quarters. Tests the fragile state: dependence on a
    shrinking number of buyers who each possess a maturing in-house
    silicon alternative.
  severity: null
  monitor: >-
    NVDA 10-Q, "Concentration of Revenue" section of MD&A and the
    segment note (SEC EDGAR CIK 1045810). Quarterly. Baseline series:
    FY25 34%, FQ2-FY26 39%, FQ3-FY26 61% (peak), FY26 36%,
    FQ1-FY27 54%, FQ2-FY27 16% (8-quarter low).
  last_checked: '2026-09-03'
  status: clear
```

**Current reading:** concentration 16%, DC growth +117%. Neither leg met. **Status: clear**, and moving away from the trigger.

---

## 5. Sources

**Tier 1 — primary (SEC EDGAR, fetched directly with User-Agent "Clarion Research <OPERATOR_EMAIL>")**

| Filing | Accession | Filed | Period | Used for |
|---|---|---|---|---|
| NVDA 10-Q | 0001045810-26-000075 | 2026-08-26 | 2026-07-26 | FQ2-FY27 concentration, AR concentration, $279B supply commitments, payment terms, DC revenue |
| NVDA 10-Q | 0001045810-26-000052 | 2026-05-20 | 2026-04-26 | FQ1-FY27 concentration, $119B prior-quarter commitments |
| NVDA 10-K | 0001045810-26-000021 | 2026-02-25 | 2026-01-25 | FY26 concentration, DC revenue $193.7B, GM 71.1% |
| NVDA 10-Q | 0001045810-25-000230 | 2025-11-19 | 2025-10-26 | FQ3-FY26 concentration (61% peak) |
| NVDA 10-Q | 0001045810-25-000209 | 2025-08-27 | 2025-07-27 | FQ2-FY26 concentration |
| NVDA 10-K | 0001045810-25-000023 | 2025-02-26 | 2025-01-26 | FY25/FY24 concentration, DC revenue $115.2B |

**Tier 1 — company primary sources**

- Google Cloud blog, "Ironwood TPUs and new Axion-based VMs for your AI workloads" — TPU v7 specs, 9,216-chip superpod
- Alphabet Q1 2026 earnings call transcript (CFO Anat Ashkenazi) — external TPU hardware delivery, $462B backlog, 2027 revenue weighting
- Alphabet Q2 2026 results, 2026-07-22 — $44.9B capex, $195–205B FY guidance, $514B backlog, −$5.9B FCF
- anthropic.com, "Anthropic expands partnership with Google and Broadcom for multiple gigawatts of next-generation compute," 2026-04-06
- aboutamazon.com, "Amazon and Anthropic expand strategic collaboration," 2026-04-20 — >$100B/10yr, 5 GW Trainium
- AWS News Blog, "AWS Weekly Roundup: Project Rainier online," 2025-11-03 — ~500K Trainium2, >1M by end 2025
- Amazon Q2 2026 earnings call (CEO Andy Jassy), 2026-07-30 — ">$25 billion" chips revenue run rate; $53.1B capex
- Microsoft official blog, "Maia 200: The AI accelerator built for inference," 2026-01-26
- Microsoft FY26Q4 results, 2026-07-29 — $41.0B quarterly capex, $115.95B FY, $678B commercial RPO
- Meta technical blog / MTIA disclosure, ~2026-03 — MTIA 300/400/450/500 roadmap, "hundreds of thousands" deployed, PyTorch/vLLM/Triton portability
- Meta Q2 2026 results, 2026-07-29 — $31.1B capex, $125–145B FY guidance
- openai.com, "OpenAI and Broadcom announce strategic collaboration to deploy 10 gigawatts of OpenAI-designed AI accelerators," 2025-10-13
- OpenAI/Broadcom "Jalapeño" announcement, 2026-06-24
- Broadcom Q2 FY2026 results and earnings call, 2026-06-03 — $22.187B revenue, **$10.8B AI semiconductor (+143% YoY)**, Q3 guide ~$29.4B with ~$16B AI
- Broadcom Q1 FY2026 — $8.4B AI semiconductor (+106% YoY), $73B backlog, ">$100B AI revenue in 2027" line of sight
- Broadcom AI XPV Platform announcement, 2026-06-09 — Apollo/Blackstone anchors, >20 GW through 2028, $35B initial tranche

**Tier 2 — reputable trade and financial press**

- Tom's Hardware, "The custom AI ASIC state of play," 2026-05 — NVDA ~70% AI chip share; **ASIC-based AI server shipments 27.8% of market in 2026; custom ASIC +44.6% YoY vs merchant GPU +16.1%**; Trainium4 NVLink Fusion support
- Tom's Hardware, "Meta reveals four new MTIA chips built for AI inference," 2026-03-12
- Tom's Hardware, "OpenAI... custom chip developed with Broadcom reportedly slips to Q3 2026" (citing The Information)
- CNBC, "Broadcom (AVGO) earnings report Q2 2026," 2026-06-03
- CNBC, "Nvidia GPUs, Google TPUs, AWS Trainium: Comparing the top AI chips," 2025-11-21
- The Information via Benzinga/RootData/CoinCentral, 2026-02-26/27 — **Meta signs multibillion multi-year deal to rent Google TPUs; in talks to buy for own data centers from 2027**
- Reuters via TNW, "Meta to put its own AI chip into production in September," 2026-07-09
- Reuters via MarketScale, 2026-07-23 — Alphabet's first-ever quarterly cash burn
- SiliconANGLE, "AWS opens $11B Project Rainier data center campus built for Anthropic," 2025-10-29
- Counterpoint Research, "AI Server Compute ASIC Shipments to Triple by 2027" — ASIC shipments cross 15M in 2028, surpassing DC GPU shipments; Google ~52% ASIC share by 2027
- Deloitte TMT Predictions 2026, "Why AI's next phase will likely demand more computational power, not less" — **inference ~2/3 of compute in 2026, up from 1/3 in 2023 and 1/2 in 2025; inference-optimized chip market >$50B in 2026; majority of computation still on $200B+ of cutting-edge chips**
- Gartner via Introl — 55% of AI-optimized IaaS spend on inference in 2026, >65% by 2029
- Goldman Sachs, "The Assumptions Shaping the Scale of the AI Build-Out" — $765B AI capex 2026 → $1.6T 2031; **notes training/inference mix affects *timing* of ROI, not the *magnitude* of infrastructure spend** (this is the correct read on §4 of the brief)
- FT analysis via inkl/Technology Innovation, 2026-08 — big-4 capex $725–745B in 2026, up from ~$410B in 2025
- CNBC via ground.news — Evercore and BofA place 2027 hyperscaler capex above $1T
- 247wallst, "NVIDIA (NVDA) Q2 2027 Earnings," 2026-08 — FQ2-FY27 detail, FQ3 guide $108B ±2%
- 247wallst, "Will Amazon or Alphabet Better Digest AI Capex This Quarter?" 2026-08-31 — Q2 capex, backlog, cloud margin comparison
- RealInvestmentAdvice, "Nvidia Revenue Growth Doubles," 2026-08 — Kress: top-5 hyperscaler capex $800B (2026) → $1.3T (2027); NVDA chip commitments $119B → $279B
- Computerworld, "CES 2026: AI compute sees a shift from training to inference," 2026-01
- WSJ, "The Accounting Uproar Over How Fast an AI Chip Depreciates," 2026
- deepquarry / Silicon Analysts / footnotebrief — useful-life policy history: AMZN 6→5 yrs eff. Jan 2025; META →5.5 yrs Jan 2025 (+$2.9B); MSFT/GOOG at 6 yrs since 2022–23; Burry's $176B 2026–28 understatement estimate

**Tier 3 — directional only, flagged ⚠️ at every point of use**

- siliconanalysts.com — NVDA revenue share 87% (2024) → 81% (2025) → 75% (2026E). *The only available time series for revenue share; used for direction and order of magnitude only, never as a trigger input.*
- hashrateindex.com — Azure ~70% NVIDIA; Maia capacity wait 18–24 months vs TPU 2–3 months; Broadcom 70%+ / Marvell 20–25% of custom ASIC design services
- techtimes.com, 2026-08-11 — Maia 200 confined to two data centers as of Aug 2026; Maia 300 ~300K TSMC units
- datagravity.dev — Maia ~2 years behind roadmap
- Jon Peddie Research — MediaTek added to next-gen Ironwood; "millions" of v7 TPUs in 2026
- tech-insider.org, happyrock.cloud, buildmvpfast.com, ainvest.com — **not relied upon for any load-bearing number.** Several contained internally inconsistent figures (e.g. one reported Broadcom quarterly revenue of $159.6B). Noted here so a future analyst does not re-ingest them as sources.

---

## Appendix — open threads for other vectors

1. **CUDA abstraction (Vector B).** Meta's MTIA stack runs production models on GPU and MTIA via `torch.compile`/`torch.export` with *no MTIA-specific rewrites*. If that generalizes, the CUDA switching cost — the load-bearing element of the NVDA thesis's stated moat — is being engineered away independently of unit share. This is the most important thread this memo surfaced that it does not itself resolve.
2. **Vendor financing / receivables quality.** AR $63.1B (~60 days) and rising; +$24.6B in H1-FY27 on explicitly extended payment terms; $25B of equity investments and $105B SB Energy lease guarantee. NVIDIA is increasingly financing its own demand. Deserves its own vector.
3. **Power as the true binding constraint.** Nadella's idle GPUs, Microsoft's power-constrained ~$80B backlog, Alphabet "supply-constrained." If power (not silicon) is the ceiling, both merchant and custom accelerators are demand-rationed, which is structurally additive — and it means the capex kill condition (#1) may be measuring the wrong thing.
4. **Thesis maintenance.** `NVDA.md` metadata still carries `base_case_fair_value: 175.0` and a valuation table built on FY2027E EPS ~$7.00. FQ2-FY27 delivered $96.2B quarterly revenue with FY2028 guided to ~70% growth (~$700B implied). The base case is materially stale and should be rebuilt in Phase 2 before any of these kill conditions are evaluated against a price target.
