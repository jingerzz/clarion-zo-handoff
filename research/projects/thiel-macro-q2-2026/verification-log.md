# Verification pass — briefs audited against SEC filings

**Date:** 2026-08-20 · **Method:** one adversarial agent per ticker, instructed to find errors
**Trigger:** the 2026-08-19 briefs were written while the SEC index was incomplete. This pass
re-checks every load-bearing claim against the filings now that indexing has run.

Labels: **CONFIRMED** · **CONTRADICTED** · **IMPRECISE** (directionally right, figure wrong or
mis-scoped) · **NOT_IN_FILINGS** (absent from SEC documents; press/IR-sourced).

---

## Corpus caveats discovered during the pass

Three indexing defects were found. Two are fixed (PR #79), one is filed (issue #80).

1. **AEP was never indexed** — absent from SEC's `company_tickers.json`; all 22 queue entries
   failed on one root cause. Fixed durably via a read-time override layer.
2. **Every 10-Q held only a ~250-byte risk-factors stub** — the extractor applied 10-K item
   numbering (MD&A = Item 7) to quarterly filings, where MD&A is Item 2. Quarterly MD&A was
   silently absent index-wide. Fixed; AEP MD&A went 0 → 496,822 chars.
3. **Not fixed (issue #80):** 10-K MD&A is lost when Item 7 is an incorporation-by-reference
   (AEP, VST, FE); and 8-K `Ex-99.1` earnings releases are never indexed, so **no non-GAAP
   guidance is verifiable from the index for any ticker**.

Because of (2) and (3), verifiers read the retained raw filing HTML directly. That is the
authoritative source, so conclusions are filing-grounded — but the *index* is not yet the
system of record it is meant to be.

---

## VST — Vistra

Verdict **unchanged** (Watchlist). Expected return revised **+8% → +6-8%**; still fails the 9.70% hurdle.

| Claim | Verdict | Correction |
|---|---|---|
| Debt rose $17.0B → $19.6B, +$2.55B in 6 months | **CONTRADICTED** | Total borrowings **fell ~$192M**. The $2.55B is a long-term-debt-only view missing an $1.8B short-term paydown and $925M of AR financing. This was a **term-out, not a leverage build** — bear point #2 and ranked cause #4 both rest on it and should be struck. |
| FERC extended the PJM collar through 2029/30 | **CONTRADICTED as characterized** | The only primary source (FY2025 10-K) says PJM *"would propose"* the 2028/29 and 2029/30 extension and that it *"is subject to FERC approval."* Nothing records approval. The brief appears to conflate the July 14 auction result with a FERC order. The 2028/29 leg **is** empirically capped — all seven zones cleared at exactly $325.00. |
| 94% hedged for 2027 | **IMPRECISE** | SEC-filed granular table shows **Texas gas 69%**, East nuclear/coal 74% — ≈**86%** volume-weighted. The 2028 "72%" appears in no filing. Weakens the "structurally cannot capture a spike" argument. |
| EPS decline "almost entirely" the $808M MTM loss | **IMPRECISE** | 2024 was a **$1,155M gain**, so the real swing is **$1,963M**. $808M alone is 47% of the decline. Conclusion right, quantum wrong by half — the tax-effected swing explains ~88%. |
| Coleto Creek 650 MW retires by end-2027 | **CONTRADICTED (stale)** | Q2-26 10-Q pulled it forward to **end-2026**. Affects the 2027 bridge. |
| EV $69.05B / net debt $19.16B / 2.66x | **IMPRECISE** | Omits $300M AR financing + $613M forward repurchase. Net debt ≈$20.07B; 2026E leverage **2.79x**. Cuts fair value ~$2.70/sh. |
| Nuclear capacity factors "not disclosed" (stated gap) | **CONTRADICTED** | They are disclosed and **improving** (Texas 95.4% vs 93.3%). Independently supports the brief's own "no operational deterioration" finding. |
| Guidance reaffirmed 7 straight quarters | **NOT_IN_FILINGS** | 8-K Ex-99.1 never indexed. This is Kill Condition #1 and rests on no primary source. |

---

## FE — FirstEnergy

Verdict **unchanged (SKIP)** — but it survives on the legal/governance record, not on the
earnings-manipulation narrative, two pillars of which do not hold.

| Claim | Verdict | Correction |
|---|---|---|
| Ohio: +$34M granted of a $190M ask | **CONTRADICTED (stale)** | After the Feb 2026 entry on rehearing the outcome is a **net decrease of ~$5M**. Kill condition #1's baseline is factually wrong. |
| NJ: JCP&L agreed not to file before Jan 1 2030 | **CONTRADICTED** | Q2-26 10-Q: *"JCP&L expects to file a base rate case in **August 2026**."* Off by ~3.5 years — the 2H26 regulatory pile-up is four states, not three. |
| Net debt/EBITDA 6.85x and rising | **IMPRECISE** | 2025 includes $627M of one-timers (Ohio settlement $275M, impairment $352M). Adjusted ≈**5.89x**, and it **fell** YoY. Repeated 5× in the brief as the "levered bond proxy" number. |
| Ex-CEO criminal retrial ~2026-09-28 | **NOT_IN_FILINGS** | Zero occurrences of the retrial, mistrial, or reindictment in the FY2025 10-K **or** the Q2-26 10-Q filed *after* all three events. Cited to a 10-K that predates them. Appears in the verdict sentence, summary, Risk 2 and Bear 2. |
| Metric redefined 3× in 18 months | **IMPRECISE** | One 2025 change with two mechanical consequences. The LTIP modification **capped** payout at 100%, and the affected cycle paid **81% of target** — a below-target outcome, which does not support "changed the number to hit it." |
| Securities class action probable, unreserved, class recertified 2026-04-30 | **CONFIRMED** verbatim | The brief's strongest claim. Sufficient on its own for SKIP. |
| *Omission* | — | **Maryland RELIEF Act (signed 2026-05-12)** eliminates certain utility earnings incentives and may reduce authorized returns. Adverse, dated, and absent from the brief. |

---

## XE — X-Energy

Verdict **unchanged** (Watchlist, zero allocation). The trading calendar changes materially.

| Claim | Verdict | Correction |
|---|---|---|
| ~230M share unlock ~2026-10-20 | **CONTRADICTED** | 8-K filed **2026-06-04** states the restricted period ends **September 1, 2026** — the company already exercised early release because Oct 20 falls in a blackout. Both 10-Qs repeat it. The supply event is far sooner than the brief's re-entry rule assumes. Size is also internally inconsistent (§1 says ~355M, §4/9/10 say ~230M); the filing-derived figure is **~355M**. |
| Burn $160.6M in Q2, +46% q/q, runway 2.2-3.0 yrs | **IMPRECISE** | Omits **$52.3M** of government capex reimbursement sitting in investing. Net burn Q2 **$137.1M**; runway **3.5 yrs** flat-rate. But q/q acceleration is **+68%**, worse than stated. |
| Dow's contribution is declining | **CONFIRMED as to Dow; IMPRECISE as framed** | Dow services did shrink, but **total commercial revenue grew 25.6% y/y** and Dow's ARDP cost-share rose. Only one line shrank. |
| Zero FIDs; Amazon MFN + ROFR with no purchase obligation; Centrica non-binding; EV $6.02B | **CONFIRMED** verbatim | The Up-C EV arithmetic checks exactly (406.4M shares × $19.49 − $1.90B). |
| *Omission* | — | *"Dow may terminate its MPDA and CCA with us **at any time for convenience** without regard for our performance."* Makes even the engineering-services line cancellable at will. |

---

## CMS vs DTE — the head-to-head collapses

These two briefs were ranked #4 and last largely on a rate-case comparison. Both audits,
run independently, converge on the same conclusion: **the ordering is not supported.**

### CMS — corrections

| Claim | Verdict | Correction |
|---|---|---|
| Mar 2026 order: $277M authorized on a $423M ask (65%) | **CONTRADICTED (figures)** | An **April 2026 MPSC errata** corrects this: requested **$328M**, authorized **$217M**. The *ratio* survives (66.2%); both dollar figures do not. |
| "DTE requested 36% more revenue and received **less** than CMS" | **CONTRADICTED** | Post-errata CMS received **$217M**; DTE received **$242M**. DTE received **more**. The brief's rhetorical clincher inverts. |
| Prior orders: 54% and 64% grant rates | **IMPRECISE** | Applying the brief's own revised-ask methodology consistently gives **63.5%** and **72.6%** — so the March 2026 order is **unremarkable**, not evidence of superior regulatory execution. |
| Campbell $42M pending is "immaterial to EPS" | **IMPRECISE — materially** | The filing discloses **$259M cumulative net unrecovered impact** through 6/30/26. This **already breaches the brief's own $150M watch trigger**, unnoticed. |
| 6.45% 10-yr EPS CAGR; 6.0x net debt/EBITDA | **CONFIRMED** | Independently recomputed from XBRL: **6.446%** and **6.016x**. Robust to base-year choice. |
| *Omission* | — | **$1.0B of 3.125% convertible notes** (Nov 2025, due 2031) enter diluted EPS if-converted. The dilution analysis is the brief's second bear pillar and never mentions them. |

### DTE — corrections

| Claim | Verdict | Correction |
|---|---|---|
| 42% grant rate ranks DTE below CMS's 65% | **CONTRADICTED as a ranking input** | DTE sought an **85bp** ROE step-up vs CMS's **35bp**; both denied. Stripping the ROE increment gives roughly **56% vs 72%**. DTE's rates were also effective **2026-03-05** vs CMS's May 2026, so DTE captures *more* 2026 revenue in absolute dollars. |
| DTE is the weakest of the four | **CONTRADICTED** | **The ranking is an artifact of inconsistent exit multiples.** DTE is assigned 14.0/17.0/19.0x off 18.25x (−23%/−7%/+4%); CMS gets 16.0/18.0/19.5x off 18.4x (−13%/−2%/+6%) — same regulator, same 9.90% ROE, similar betas, and DTE is the *cheaper* stock with the *higher* yield. Holding DTE's EPS path fixed and applying **CMS's own multiple treatment: DTE returns +7.7%/yr vs CMS's +6.6%.** The ordering reverses. |
| Earned vs authorized ROE | — | Favors **DTE**: DTE Electric **−12bp** (9.78% vs 9.90%) against Consumers **−45bp**. The CMS brief calls −45bp "good"; the DTE brief calls −12bp merely "the one bright spot." DTE converted a stingier order into a *smaller* regulatory lag. |
| Q2-26 Electric −$48M shows "the regulated core is deteriorating" | **IMPRECISE (cherry-picked)** | **1H26 Electric is +$47M GAAP / +$23M operating.** The 1H shortfall is Energy Trading (−$42M MTM) and Corporate interest (−$36M) — not the utility. |
| Equity $500-600M/yr "through 2030"; ~9.6% dilution | **NOT_IN_FILINGS** | Filings commit only through **2028**. The 2029-30 extension exists on an un-indexed slide and is what turns ~5.7% dilution into the headline 9.6%. Load-bearing for Bear #1. |
| Oracle 1.4 GW / Google 1.0 GW | **IMPRECISE (attribution)** | MW, dates and capex all confirm, but **neither counterparty is named in any SEC filing** ("Oracle" appears zero times). Presented as filing facts; they are press/IR. |
| Financing squeeze | **CONFIRMED — if anything understated** | **$2.46B net new debt in 1H26** including a **6.20% junior subordinated** issue; covenant ratio 0.65 → 0.67 over three quarters. This is the legitimate reason to prefer CMS on balance-sheet quality. |

**Net:** on a like-for-like basis DTE ≈ **+7.7%/yr** and CMS ≈ **+6.6%/yr**, reversing the
published order. Neither clears the 9.70% hurdle, so no action changes — but the two names
must not be compared as currently written.

---

## Cross-cutting observations

- **No verdict changed.** Every ticker's action recommendation survives verification. The
  errors are in supporting arguments and relative ranking, not in conclusions.
- **Two "cheap/expensive" arguments inverted on inspection** (VST leverage, CMS-vs-DTE),
  both because a derived figure was used without re-deriving it from the filing.
- **Three load-bearing claims are not in SEC filings at all** — FE's retrial date, DTE's
  2029-30 equity plan and stay-out, VST's guidance-reaffirm history. All are press or
  IR-deck sourced while cited or implied as filings. This is the single most repeatable
  failure mode in the set.
- **Every stated "index unavailable" evidence gap is now stale in wording** but was right in
  substance: the index still cannot reach 10-Q narrative or 8-K exhibits (issue #80).

---

## AEP — American Electric Power

Verdict **unchanged** (Watchlist; buy zone $105-112 = 17x 2026E). The two most load-bearing
facts survived verbatim. Net of corrections the case is **slightly worse**, not better.

| Claim | Verdict | Correction |
|---|---|---|
| 2025 GAAP EPS flattered by a $499M / $0.93 FERC NOLC reversal | **CONFIRMED** verbatim | 10-K MD&A and 10-Q Note 4 both state it. Ex-item GAAP EPS $5.77 and the 3.9% 2021-25 CAGR stand. |
| H1-26 operating EPS +1.0%, requiring +13.4% in H2 | **CONFIRMED (arithmetic) / IMPRECISE (framing)** | Exact ($3.01 vs $2.98; $6.40 − $3.01 = $3.39 vs H2-25 $2.99). But the flat H1 is partly the **June 2025 transmission NCI sale**, which depresses only the H1 comp and does not repeat in H2 — the required acceleration is ~2pp less demanding. |
| Ohio delivered a net rate **decrease** of $59M | **CONFIRMED (number) / IMPRECISE (interpretation)** | The −$59M is dominated by an **$82M ADIT regulatory-liability amortization over 18 months** — earnings-neutral and temporary. The recurring outcome is **+$11M @ 9.84%**. The scorecard understates the recurring award by ~$82M. This is the weakest link in the regulatory bear leg. |
| Oklahoma $73M on a $299M ask; Kentucky $22M below its own settlement + $47M veg-mgmt reclass; Texas $23M UTM disallowance | **CONFIRMED** verbatim | All three exact from 10-Q Note 4, including the large-load-tariff carve-out left open at hearing. Also confirmed: $31M Pirkey disallowance, and $232M WV ENEC still undecided. |
| $78B capital plan (raised from $72B); 69 GW signed through 2030 | **CONFIRMED** | 69 GW appears **only in the 8-K EX-99.1 press release**, never in the 10-K/10-Q. The escalation cadence 28 → 56 → 69 GW is confirmed, supporting the brief's skeptical read. |
| ~45M unsettled forwards = 8.2% of shares, ~$5.0B | **CONFIRMED** | 10-Q Note 12: 45M shares / $5,034M against 544.4M outstanding. One tranche struck at **$96.00**, ~24% below market. |
| Allowed ROEs 9.25-9.86% | **CONFIRMED** | Every jurisdiction matches the 10-K table. |
| FFO/debt 14.0% vs a 13% downgrade threshold | **NOT_IN_FILINGS** | No FFO figure, rating, or threshold anywhere in the 10-K or 10-Q — only a qualitative risk factor. **Kill condition #2 is unverifiable from SEC filings** and must be cross-checked before sizing. |
| *Omission — cuts against AEP* | — | The brief said operating-EPS growth was "only verifiable for 2024→2025." It is not: the two 10-Ks it already cites give 2022 ($2,605.2M) and 2023 ($2,724.5M). Derived operating EPS: **2023 +3.3%, 2024 +6.8%, 2025 +6.2% — AEP missed the 7-9% band in three consecutive years, a ~5.4% three-year CAGR.** This materially weakens the "growth algorithm holds" premise the 19.7x multiple depends on. |
| *Omission — kill-condition sizing* | — | The FERC NOLC matter also carries a **recurring** revenue requirement of $308M cumulative 2021-25 (~$49M/yr run-rate). A D.C. Circuit reversal would hit run-rate revenue **on top of** the $499M booked gain. |

**Net:** two findings soften the regulatory bear leg; one larger finding (three consecutive
years below the growth band) hardens the valuation objection. Buy zone stands, with the
confirmed growth record arguing for the **lower half** of $105-112.

---

## VIST — Vista Energy

Verdict **unchanged** (Watchlist) — but the **#1 ranking does not survive**. Every skeptical
claim in the brief checked out verbatim; the problem is two liabilities the brief never counted.

| Claim | Verdict | Correction |
|---|---|---|
| FY2025 includes a $490.5M non-cash bargain-purchase gain; ex-item NI ~$229M | **CONFIRMED** | 20-F Note 32: gain of **490,530**; consideration 1,406,441 vs net assets at FV 1,896,971. The company itself says the gain "has a **non-recurring impact**." The gain is effectively **non-taxable**, so 719.1 − 490.5 = 228.5 checks. |
| Ex-gain ROE 11.1% (vs headline 34.8%) | **IMPRECISE** | 11.06% divides an **ex-gain numerator by a with-gain denominator**. Strip the gain from equity too → **12.6%**. On the company's own Adjusted Net Income ($339.8M) → **16.4%**. The brief picked the harshest of three defensible figures and never mentions the company publishes an adjusted net income. Conclusion (nowhere near 34.8%) stands; the point estimate does not. |
| *Omission — the gain is softer than "non-cash"* | — | **59% of the gain ($288.1M) is a Q3-2025 upward remeasurement of a provisional purchase-price allocation**, valued on management's own DCF using its own "future oil prices and discount rates." The brief cites the gain as evidence of capital-allocation **skill**. It is a model output management revised in its own favour mid-year, and should come out of the MANAGEMENT quadrant. |
| $85-Brent vs $65-Brent deck: 2026 FCF $0.8bn → $0.2bn | **CONFIRMED — and it is a filed 6-K exhibit**, not just an IR deck | 6-K 2026-05-11 Appendix A. Every guidance figure ties. Note the numbers live in a **JPEG**, invisible to text extraction — which is why the index could never have surfaced this. |
| The $65 deck is a clean price sensitivity | **IMPRECISE (mis-scoped)** | It is the **older, smaller, pre-Equinor** asset base (140 Mboe/d, $1.6bn capex) vs 158 Mboe/d and $1.8bn now — price and scope move together. Re-scaling gives ≈$0.25bn FCF, so the conclusion survives, but by luck rather than logic. |
| Production, 1P reserves 588.1 MMboe, 60.5% PUD, no 2P/3P disclosed | **CONFIRMED** | Q2-26 production 156,061 boe/d, 87% oil. Mexico reserves written to zero. |
| Reserve replacement 627% total / 291% organic | **IMPRECISE (overstated)** | Drops a −5.1 "Other" adjustment and the −9.6 Mexico write-off the brief describes in its own prose. Fully loaded: **592% / 256%**. |
| Argentine FX controls intact; no dividend policy; export duties; RIGI | **CONFIRMED verbatim** | Including *"a comprehensive liberalization of the foreign exchange regime has not yet occurred"* and *"Our Board of Directors is not currently considering the adoption of a dividend policy."* The July-2027 RIGI window **is** in the 20-F (the brief listed it as web-sourced). Vista's own RIGI application appears in **no** SEC filing — it is only "assessing." |
| Adj. EBITDA FY2023 = 964, margin 82% | **CONTRADICTED** | The 20-F reconciliation gives **870.7** and a **69%** margin — the brief is 10.7% high and its margin is 13pp off, using the *old* definition. It also contradicts the brief's own "margin steady at 60-67%" line. No valuation impact, but a sourcing failure in the headline table. |

### The two omissions that break the ranking

1. **Equinor earn-out — absent from the brief entirely.** Contingent consideration in five
   annual installments, priced at prior-year average Brent **minus $65/bbl**, capped at
   **$15/bbl at or above $80**, **inclusive of tax gross-up**. At the disclosed acquired
   WI production this is roughly **$60-115M/yr for five years (~$0.3-0.6bn undiscounted)** —
   and it bites **precisely in the base and bull cases**, approaching zero only in the bear
   case where Brent sits below $65. It appears in neither the headline price, net debt, the
   FCF bridge, nor the scenario table.
2. **The $300M Petronas deferred payment is not in net debt** — it sits in non-current trade
   and other payables ($292.2M at YE2025, from nil).

**Effect:** capitalising both (~$0.5-0.8bn ≈ **$4.5-7/share**) drags probability-weighted
value from ~$81 to roughly **$76-77 — about +10% over 18 months, ≈ +7%/yr, below the 9.70%
hurdle.** That sizing is the verifier's computation from the filing's stated formula, not a
company disclosure, so treat it as an estimate — but the direction is unambiguous.

Two further tests point the same way: **EV / standardized measure = 1.63x** ($10,741M vs a
YE2025 after-tax PV-10 of $6,607M), the more rigorous E&P cheapness test, which the brief
never ran; and trailing **ex-gain P/E is 22-33x**, not 9.1x.

---

## Bottom line after verification

**No name clears the 9.70% hurdle.** VIST was the only one that did, and it does not once the
Equinor earn-out and Petronas deferred payment are counted. Revised expected returns:

| Ticker | Published | Verified | Clears 9.70%? |
|---|---|---|---|
| DTE | +4.5% | **~+7.7%** (normalized to CMS's multiple treatment) | No |
| VIST | +11% | **~+7%** (after earn-out + deferred payment) | No |
| AEP | ~+7% | **~+7%** (buy zone lower half) | No |
| VST | +8% | **+6-8%** | No |
| FE | +7.4% | SKIP on legal/governance | No |
| CMS | +6.6% | **+6.6%**, thinner margin | No |
| XE | bimodal | unchanged; lock-up already released **2026-09-01** | Not sizeable |

The published ordering (VIST > VST > AEP > CMS > FE > DTE > XE) does not survive. On verified
numbers the four regulated utilities and VST cluster within ~1pp of each other, and the
dispersion in the original table was largely an artifact of inconsistent scenario assumptions
rather than anything in the filings.

