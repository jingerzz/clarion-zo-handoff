# Thesis: VST — Cash flows rose 26% while the stock fell 36%. The de-rating is real, but so is the ceiling on it.

---

## Metadata

```yaml
ticker: VST
company: Vistra Corp.
bucket: value
status: watchlist
opened: '2026-08-20'
last_reviewed: '2026-08-20'
health_score: 63  # Computed 2026-08-20 via ai_buffett_zo.theses.health directly (monitor skips watchlist theses). See Health Scoring section for per-component sourcing.
cost_basis:
shares: 0
portfolio_weight: 0
entry_price_at_open: 138.94
base_case_fair_value: 153.45
probability_weighted_fair_value: 155.08  # revised 2026-08-20 (see Notes — bull multiple band widened)
add_zone: 128
full_position: 108
trim_zone: 210
exit_trigger: thesis-based (kill conditions), not price
stop_loss: N/A
regime_at_open: ORANGE
hurdle_at_open: 9.70
valuation:
  bear:
    price: 97.34
    assumption: 2027E Ongoing Ops Adj EBITDA $6.5B at 8-9x. Power prices mean-revert, ERCOT load growth disappoints to ~3%, Cogentrix delayed or dilutive, retail margin keeps compressing, PJM collar persists, no new PPAs.
  base:
    price: 153.45
    assumption: 2027E Ongoing Ops Adj EBITDA $7.6B at 9.5-10x. Company delivers its own 2027 midpoint, Cogentrix closes ~EV-neutral, collar persists (no capacity upside), retail stabilizes, Meta ramps on schedule.
  bull:
    price: 227.27
    assumption: 2027E Ongoing Ops Adj EBITDA $8.6B at 11-12x. 2027 midpoint high ($7.8B) + Cogentrix $0.6-0.8B + Meta/AWS ramp, at least one new large-load PPA at disclosed economics, collar lapses for 2030/31, ERCOT load growth reaccelerates, IPP group re-rates. Multiple band widened from 10-11x on 2026-08-20 — VST itself traded at 12.6x forward on 2025-09-22 and peers sit at 14.8-15.0x, so the old cap was below this stock's own recent history. Stops short of 12.5x because that print was peak AI-power narrative.
```

---

**Verdict: Watchlist** — not Skip (the business is not broken, and I can prove it), not Add (the de-rating driver is still in force, there is no near-term cash-flow catalyst, and +11.6% expected return does not clear a 9.70% hurdle with adequate margin).

---

## Core Thesis

### What I Believe

**Vistra's stock fell 36% while its cash flows went up 26%. That is a de-rating, not a break — and the distinction is provable from the filings rather than asserted.** FY2025 Ongoing Operations Adjusted EBITDA was $5,912M against $5,656M in 2024, and FCFbG was $3,592M against $2,888M. H1 2026 Adjusted EBITDA is $3,261M versus $2,589M, +26% year over year, with Q2 alone +31%. The GAAP optics are frightening — diluted EPS collapsed from $7.00 to $2.18 — and they are almost entirely an accounting artifact: an unrealized mark-to-market swing on the hedge book from a $1,155M gain in 2024 to an $808M loss in 2025, a $1,963M move that on a tax-effected basis explains roughly 88% of the EPS decline. Vistra's own disclosure notes those losses arise when *forward power prices rise*, which benefits future periods. Any GAAP screen on this name shows a collapse that did not happen.

**What actually de-rated the stock is three things, and only one of them is fixable on a knowable schedule.** First, a sector-wide AI-power unwind: as of 2026-08-19, VST was −34.9% from its 252-day high, CEG −32.5%, NRG −35.6%, TLN −27.6%, against XLU −6.5% and SPY −1.1%. The entire IPP complex peaked in September–October 2025 and re-rated down together while the broad market rose. This is a group repricing of a narrative, not a Vistra-specific shock. Second, the PJM capacity price collar: Vistra's own 8-Ks show its cleared position going 10,314 MW at $329.17/MW-day (2026/27), 10,566 MW at $333.44 (2027/28), 10,924 MW at $325.00 (2028/29) — flat-to-down, not the escalation the bull case required, and the 2028/29 auction cleared at exactly $325.00 in all seven zones, which is what a binding cap looks like. Third, the market read the actual terms of the AI contracts and found them smaller and later than hoped: the AWS PPA was quantified *by Vistra* at only "approximately 8–10%" incremental FCFbG, beginning Q4 2027 and not reaching full capacity until 2032. The timing is the tell — the all-time high of $217.02 was set 2025-09-22, one week *before* the AWS announcement on 2025-09-29, and the stock has never traded there since. The peak was priced on expectation; disclosure disappointed.

**The reason this is a watchlist and not a buy is that the upside is structurally capped for about three more years, and the compounding engine that drove the last cycle is running out.** Roughly 86% of 2027 generation is already hedged (the filed granular table shows Texas gas 69% and East nuclear/coal 74%), which means Vistra cannot capture an AI-driven power-price spike in the P&L before roughly 2029 even if one arrives. The hedge book is simultaneously why the guidance keeps being met and why a re-rate cannot come from spot prices soon. Meanwhile the buyback that retired 30.9% of the shares between 2020 and 2025 has only $1.2B of authorization left and must be completed by YE2027. At $138.94 the probability-weighted fair value is $155.08 — about +11.6%. Against a 9.70% ORANGE hurdle and a 3.70% T-bill with no drawdown risk, on a 1.43-beta equity levered 2.79x that is trading below all three major moving averages, that is close but not enough. **It becomes enough at $128.**

### Why I Believe It (Evidence)

**Operating performance is improving, not deteriorating**

1. **The business grew through the drawdown.** Ongoing Operations Adjusted EBITDA: $5,656M (2024) → $5,912M (2025), with FY2026 guided to $6.8–7.6B and FY2027 indicated at $7.4–7.8B. H1 2026 delivered $3,261M vs $2,589M (+26%); Q2 2026 alone was $1,767M vs $1,349M (+31%). H1 2026 revenue $9,657M, operating income $2,052M, net income $1,334M against $59M in H1 2025. *Source: VST 10-Q filed 2026-08-10; 8-K Ex-99.1 earnings releases 2026-02-26 and 2026-08-07.*

2. **The nuclear fleet is running better, not worse.** Capacity factors are disclosed and improving — Texas nuclear 95.4% versus 93.3% prior. This matters because "hidden nuclear outage" was the most plausible alternative explanation for the de-rating, and the filings rule it out. Commercial availability held at or above 97% during extreme heat in both ERCOT and PJM. *Source: VST 10-Q filed 2026-08-10; Q2 2026 earnings release.* **Correction on the record:** an earlier Clarion draft asserted capacity factors were undisclosed. That was wrong — they are disclosed, and they cut in the company's favor.

3. **The balance sheet did not lever up — that claim was false and is struck.** An earlier draft of this analysis said total debt rose from $17.0B to $19.6B, +$2.55B in six months, and built a bear point on it. **Total borrowings actually fell approximately $192M in H1 2026.** The $2.55B figure was a long-term-debt-only view that missed a ~$1.8B short-term paydown and $925M of receivables financing. This was a term-out of maturities, not a leverage build. *Source: VST 10-Q filed 2026-08-10, borrowings note.* Correcting this removes what had been the second-strongest bear argument.

**The moat is narrow, real, and confined to about a fifth of the asset base**

4. **6,448 MW of nuclear is genuinely irreplaceable, and 59% of it is now contracted for 20 years.** Six units at four sites — Comanche Peak 1 and 2 (1,200 MW each, ERCOT, licensed to 2050/2053), Beaver Valley 1 and 2 (939/933 MW, PJM, to 2036/2047), Perry (1,268 MW, to 2046), and Davis-Besse (908 MW, to 2037). Signed against them: **AWS, 1,200 MW of Comanche Peak, 20 years with options for up to 20 more**, delivery beginning Q4 2027 and reaching full capacity by 2032; and **Meta, 2,609 MW of PJM nuclear**, comprising 2,176 MW operating (Perry plus Davis-Besse) and 433 MW of uprates still to be built, with operating delivery starting late 2026 and full by YE2027, uprate delivery running 2031 to 2034. That is **3,809 MW under 20-year contract** — real, filed, and barely present in the 2026 run-rate. *Source: 8-K filed 2025-09-29 Item 8.01; VST 10-K filed 2026-02-27, MD&A "PJM Nuclear Power Purchase Agreements and Uprates," Item 1.*

5. **But 82% of the fleet has no moat at all.** Of 43,641 MW: natural gas 26,989 MW (62%), coal 8,743 MW (20%), nuclear 6,448 MW (15%), renewables 1,274 MW (3%). The gas and coal assets are price-takers competing on variable cost into centrally-dispatched markets. And **4,578 MW of coal — 10.5% of the fleet — retires by mid-2028**, with Coleto Creek's 650 MW pulled *forward* to end-2026 in the most recent 10-Q. *Source: VST 10-K filed 2026-02-27, Item 1; VST 10-Q filed 2026-08-10.*

6. **The integrated retail book is the more durable moat, and it softened this year.** Roughly 5 million customers across 16 states plus DC under TXU Energy, Ambit, Dynegy, Homefield, Energy Harbor and others; retail margins expand when wholesale prices fall, which naturally offsets generation. That structural hedge is not quickly replicable. But Retail Adjusted EBITDA was **$841M in H1 2026 against $940M in H1 2025, −11%** — Q2 alone was fine at $773M vs $756M, so this is a Q1 effect, but the designated stabilizer wobbled and the filings do not explain why. Churn and customer-acquisition cost are not disclosed. *Source: VST 10-Q filed 2026-08-10.*

**Management is the strongest quadrant**

7. **They retired 30.9% of the shares and earned an investment-grade upgrade at the same time.** Share count went from 489.3M (2020) to 338.1M (2025) to 336.0M at 6/30/26; roughly $6.5B of repurchases since November 2021 alongside ~$1.5B of dividends. S&P upgraded to **BBB− from BB+ in December 2025**. Deleveraging and shrinking the float simultaneously is genuinely hard, and they did it. *Source: VST 10-K filed 2026-02-27; Q2 2026 earnings release.*

8. **Deal structuring shows discipline.** Cogentrix stock consideration is **fixed at 5.0 million shares valued at $185** — with VST at $138.94 the seller absorbs the decline, effectively cutting the purchase price by roughly $220M. They also bought nuclear (Energy Harbor) *before* the AI bid arrived, and closed Lotus's 2,600 MW in five months. *Source: VST 10-K filed 2026-02-27; 10-Q filed 2026-08-10.*

9. **Where the skepticism belongs: $6.6B of gas assets bought late in a power-price cycle**, debt-funded (Lotus ~$1.9B, Cogentrix ~$4.7B including ~$1.5B assumed debt), plus **$1.0B committed to KKR Helix C L.P. as a limited partner** alongside NVIDIA and the Kuwait Investment Authority. Be precise about the last one: that is a fund investment accounted for as an unconsolidated VIE under the equity method — **zero contracted MW, no PPA, no disclosed revenue.** It is capital *out*, not revenue *in*, and it should be valued at zero in any thesis. *Source: VST 10-Q filed 2026-08-10, Notes 7 and 16.*

**The ceiling is the reason this is not an Add**

10. **The PJM capacity collar caps the single largest upside lever, and the 2028/29 auction proved it binds.** All seven zones cleared at exactly $325.00/MW-day. PJM's own simulation puts the uncapped price at $554.72/MW-day; on Vistra's 10,924 MW cleared position that is **roughly $916M/yr of foregone capacity revenue, about 12.7% of the $7.2B 2026 EBITDA midpoint**. *Cleared MW and clearing prices are from Vistra's own 8-Ks (2025-07-23, 2025-12-17, 2026-07-14, each Item 8.01) and are authoritative. The $554.72 counterfactual is PJM/trade-press sourced — flagged, not filing-verified.* **Important correction:** an earlier draft stated FERC had *extended* the collar through 2029/30. It has not. The only primary source, the FY2025 10-K, says PJM *"would propose"* the 2028/29 and 2029/30 extension and that it *"is subject to FERC approval."* Nothing on record shows approval. The 2028/29 leg is empirically capped; 2029/30 is an open question and therefore a live bull-case catalyst.

11. **The hedge book forecloses a spot-driven re-rate until roughly 2029.** Approximately 100% of expected 2026 generation is hedged and **about 86% of 2027 on a volume-weighted basis** — the filed granular table shows Texas gas 69% and East nuclear/coal 74%. *(An earlier draft said 94% for 2027 and 72% for 2028; the 94% was imprecise and the 2028 figure appears in no filing. The corrected number weakens, but does not eliminate, the "cannot capture a spike" argument.)* This cuts both ways and bulls under-weight the second edge: heavy hedging is exactly why guidance keeps being met, and exactly why good news cannot reach the P&L quickly. *Source: VST 10-Q filed 2026-08-10; Q2 2026 earnings release dated 2026-08-03.*

12. **The per-share compounding engine is nearly spent.** Only **$1.2B of buyback authorization remains and must be completed no later than YE2027**, against ~$6.5B executed since November 2021. Share count moved only 338.1M → 336.0M in H1 2026. A large share of the 2021–2025 per-share story was a 31% float reduction that cannot repeat, while capex has grown 64% since 2023 ($1,676M → $2,752M). The dividend is $0.2290/quarter, about $0.92/yr, a 0.66% yield — trivial as an income source. *Source: Q2 2026 earnings release; VST 10-K filed 2026-02-27.*

13. **Management's own tone on demand deteriorated.** On the Q2 2026 call they characterized 2026 wholesale prices as soft, cut ERCOT load-growth expectations to 4–6% from 5–6%, and **backed a pause on Texas data-center development** pending an ERCOT interconnection-queue audit. A company endorsing a pause on the demand driver that justifies its multiple is a meaningful signal. *Source: Utility Dive coverage of the Q2 2026 call — press-sourced, not filing-verified. Flagged for cross-check against the transcript.*

14. **Concentration risk is disclosed and large.** One counterparty accounts for **36% ($236M) of net credit exposure in the wholesale segment.** *Source: VST 10-Q filed 2026-08-10.*

### What It's Worth (Valuation)

**Primary method**: EV/EBITDA on 2027E Ongoing Operations Adjusted EBITDA. GAAP earnings are uninformative for this name — trailing P/E of ~23.8x is mark-to-market noise. ROE (47.7% in 2024, 18.5% in 2025) and P/B (15.8x) are artifacts of buybacks having shrunk book equity to $5.1B and **should not be used**.

**Enterprise value at $138.94:** market cap $46.68B (335.96M shares per the 10-Q at 6/30/26) + net debt $20.07B + preferred $2.476B = **EV $69.22B**.

> *Net debt of $20.07B corrects an earlier $19.16B figure that omitted $300M of receivables financing and a $613M forward repurchase obligation. The correction raises 2026E leverage from 2.66x to **2.79x** and cuts fair value by roughly $2.70/share across all scenarios.*

| Scenario | 2027E EBITDA | Multiple | Fair Value | vs $138.94 | Weight |
|----------|-------------|----------|-----------|-----------|--------|
| Bear | $6.5B | 8–9x | $87.67–$107.02 (mid **$97.34**) | −29.9% | 30% |
| Base | $7.6B | 9.5–10x | $147.80–$159.11 (mid **$153.45**) | +10.4% | 45% |
| Bull | $8.6B | 11–12x | $194.83–$259.71 (mid **$227.27**) | +63.6% | 25% |

**Probability-weighted fair value: $155.08 — +11.6% versus spot.**

#### The re-rating channel — why the multiple matters more than the EBITDA

This model values the equity off 2027E EBITDA, which means it captures a new PPA badly. **A large-load PPA signed in 2026 would deliver power in 2029–2032 and contribute approximately nothing to 2027 EBITDA.** Its entire near-term effect runs through the *multiple*, not the cash flow — and the multiple is where the leverage is.

One turn of EV/EBITDA on $7.6B is **$22.62/share — 16.3% of today's price.** So the sensitivity that matters is this one, holding EBITDA fixed at the base case and moving only the multiple:

| EV/EBITDA on 2027E $7.6B | Implied price | vs $138.94 | Reference point |
|---|---|---|---|
| 9.6x | $150.06 | +8.0% | roughly where it trades today |
| 11x | $181.73 | +30.8% | the old bull-case ceiling |
| **12.6x** | **$217.92** | **+56.8%** | **where VST itself traded on 2025-09-22** |
| 14.8x | $267.69 | +92.7% | NRG today |
| 15.0x | $272.22 | +95.9% | CEG today |

**A pure multiple re-rate to VST's own September-2025 level, with zero incremental EBITDA, is worth about +57%.** That is more than the old bull case allowed *even though the old bull case also assumed $1B of extra EBITDA*. The original 10–11x bull ceiling was therefore not conservative — it was wrong, because it sat below where this very stock traded eleven months ago and roughly 4 turns below its closest peers.

**The counterweight, and it is a serious one:** VST has already run this experiment. The AWS PPA was announced 2025-09-29 and the stock did **not** re-rate — the all-time high was set a week *earlier*, and it has never recovered. A signed PPA is not automatically a positive catalyst. What was missing then, and what would have to be different now, is **disclosed economics.** The market de-rated on the terms it could see ("8–10% incremental FCFbG, starting Q4 2027, full by 2032"), not on the absence of a deal. That is why the trigger in this thesis is specifically "at *disclosed* economics" rather than simply "a new PPA."

So the honest framing is a genuine two-sided announcement event with an asymmetric setup: expectations are now low (36% off the high, cheapest in group, no PPA pricing ever disclosed), so good disclosed terms have far more room to work than they did at $217. But a repeat of September 2025 — a deal announced with economics that disappoint — is equally available, and the bear case already assumes no new PPAs at all.

| Multiple | Basis | Value |
|---|---|---|
| EV/EBITDA — 2026 guidance midpoint ($7.2B) | forward | **9.6x** |
| EV/EBITDA — 2027 midpoint ($7.6B) | forward | **9.1x** |
| FCFbG yield on equity — 2026 midpoint ($4.325B) | forward | **9.3%** |
| Net debt / 2026E EBITDA | | **2.79x** |
| Dividend yield | | 0.66% |

**Peer check (yfinance, 2026-08-19, EV/EBITDA ttm):** VST 10.5x vs **CEG 15.0x, NRG 14.8x, TLN 42.2x.** VST is decisively the cheapest in its group. Part of that discount is deserved — CEG is a purer nuclear story, while 20% of VST's fleet is coal retiring by mid-2028 and 62% is merchant gas.

**Equity versus T-bills:** a 9.3% FCFbG yield against a ~3.70% risk-free rate is a ~560bp spread. That is a genuine spread, but it is levered 2.79x and carries a 1.43 beta — it is not a 560bp *risk-adjusted* premium, and the ORANGE hurdle of **9.70%** (3.70% rf + 6.0% regime premium) is the bar it actually has to clear.

**Margin of safety at $138.94: +11.6% over two years is roughly 5.6%/yr against a 9.70% hurdle — short by about 410bp annualized.** That is the entire case for waiting. Note the gap narrowed, but did not close, when the bull multiple was corrected.

### Why Now (Catalyst / Patience Rationale)

**There is no catalyst, and that is the finding — not a gap in the work.**

The three things that would re-rate this stock are all dated 2029 or later, or are outside the company's control. The hedge book blocks spot-price upside until roughly 2029. The PJM collar binds through at least 2028/29, and the next Base Residual Auction (December 2026) is also collared. The AWS contract does not begin delivering until Q4 2027 and does not reach full capacity until 2032; Meta's uprate tranche runs to 2034. The buyback, which supplied much of the per-share compounding, ends by YE2027 with $1.2B left.

So patience is the correct posture, and it has a specific price. **At $128 the probability-weighted $155.08 returns 10.1%/yr over a two-year hold, which clears the ORANGE hurdle.** A two-year horizon remains the right default for the *cash-flow* path, because the hedge book genuinely blocks it. The re-rating channel described in the valuation section could move far faster than two years — but it is an announcement event of uncertain timing and uncertain sign, which is what the 25% bull weight is for. Do not shorten the horizon to justify a higher entry.

The tape agrees with waiting. VST closed at **$138.94 on 2026-08-20**, below the 20DMA ($146.39), the 50DMA ($153.37), and the 200DMA ($159.79), with the 50 below the 200 (death cross), 36.0% below the 52-week high of $217.02 and only 3.3% above the 52-week low of $134.52. `clarion-stock-signals` returned no active entry signal. Buying a 1.43-beta name in a confirmed downtrend, in an ORANGE regime, at a 270bp *negative* spread to the hurdle, is the specific mistake this framework exists to prevent.

**What would make me buy is in the trigger list below, and the first line of it is simply price.**

---

## What Changes My Mind (triggers to move to Add)

1. **Price at or below $128.** This is the primary trigger and it requires nothing new to be true — only that the probability-weighted $155.08 clears 9.70%/yr over two years. Gap from today: −7.9%. The stock is 3.3% above its 52-week low, so this is not a remote scenario.
2. **FERC declines to extend the PJM collar to 2029/30, or the collar lapses for 2030/31.** This is the single largest re-rating lever, worth roughly $916M/yr of capped revenue. It is currently only a PJM *proposal* subject to FERC approval — which means it is genuinely undecided, not settled against Vistra. Monitor the FERC docket.
3. **A new large-load PPA signed at disclosed economics.** Total contracted capacity above 3,809 MW *with pricing terms in the filing* would resolve the largest evidence gap in this thesis at the same time as it adds cash flow.
4. **2027 guidance raised above the $7.4–7.8B band**, which would put the bull case's $8.6B within reach on the company's own numbers rather than my estimate.
5. **Retail Adjusted EBITDA re-accelerates** to year-over-year growth for two consecutive quarters, restoring the stabilizer that softened 11% in H1 2026.

---

## Kill Conditions

| # | Kill Condition | How to Monitor | Last Checked |
|---|---------------|----------------|--------------|
| 1 | **Guidance breaks.** Vistra cuts, or fails to reaffirm, Ongoing Operations Adjusted EBITDA guidance — specifically if the FY2026 range falls below **$6.8B** or the FY2027 range is set below **$7.4B**. This is the load-bearing assumption of the entire thesis; a reaffirm-or-raise record is the only reason this is not a Skip. | **Read the 8-K Item 2.02 Ex-99.1 earnings release directly from EDGAR.** The Clarion index does *not* capture Ex-99.1 exhibits (open issue #80), so no non-GAAP guidance is index-verifiable for this ticker. Next check: Q3 2026 release, ~Nov 2026. | 2026-08-20 |
| 2 | **Leverage breaches 3.5x, or the credit rating falls.** Net debt — *inclusive of receivables financing and forward repurchase obligations* — divided by trailing-twelve-month Ongoing Ops Adjusted EBITDA exceeds **3.5x** (currently **2.79x** on 2026E), **or** S&P downgrades below BBB−. Cogentrix closing (~$2.3B cash plus ~$1.5B assumed debt) is the mechanism by which this would trip. | Each 10-Q balance sheet plus rating-agency actions. Use the full net-debt definition — the narrower long-term-debt-only view understates it by ~$0.9B. | 2026-08-20 |
| 3 | **Contracted AI volume stalls or reverses.** Total signed datacenter/large-load PPA capacity fails to exceed **3,809 MW** by the FY2027 10-K (i.e. no new PPA in ~18 months), **or** either the AWS or Meta PPA is amended, delayed beyond its stated schedule, or terminated. A hyperscaler walking is the fastest route from de-rated to broken. | 10-K/10-Q MD&A "Noteworthy Developments"; 8-K Items 1.01 and 8.01. | 2026-08-20 |

**Hard rule**: Kill conditions are written when the thesis is fresh and conviction is high. They exist precisely for the moments when conviction wavers and you need an objective framework. Do not weaken kill conditions retroactively.

**Note on Kill Condition #1's evidence quality:** the "seven consecutive quarters of reaffirm-or-raise" record that makes this a Watchlist rather than a Skip rests entirely on 8-K Ex-99.1 press releases, which are **not present in any indexed filing**. It is IR-sourced and read directly from EDGAR. Treat it as verified-by-hand, not verified-by-system, until issue #80 is closed.

---

## Health Scoring

`clarion-thesis-monitor` skips `watchlist` theses, so this initial score was computed by calling the framework's own scoring functions directly (`ai_buffett_zo.theses.health`). Two components are deterministic and system-computed; four are analyst judgment and are labelled as such. Re-run the monitor to overwrite this on promotion to `active`.

| Component | Weight | Current Score | Source | Notes |
|-----------|--------|---------------|--------|-------|
| Valuation Safety | 25% | 60 | **system** | `score_valuation_safety(+10.44%)` — base case $153.45 vs spot $138.94. Note this uses the *base* case, which is unchanged by the 2026-08-20 bull revision; the probability-weighted +11.6% over two years (~5.6%/yr) is the number that fails the hurdle. |
| Business Health | 20% | 75 | judgment | H1 2026 Adj EBITDA +26% YoY, nuclear capacity factors improving, borrowings flat, S&P upgrade to BBB−. Offset by retail −11% H1, capex +64% since 2023, 10.5% of fleet retiring by mid-2028. |
| Insider Alignment | 10% | 55 | **not assessed** | Neutral default. Form 4 review not yet run — this is a data gap, not a finding. |
| Catalyst Proximity | 10% | 30 | judgment | No `catalyst_date` set because there genuinely isn't one. Hedge book blocks spot upside to ~2029; AWS delivery starts Q4 2027; buyback ends YE2027. This is the weakest dimension and it is the thesis's central point. |
| Thesis Integrity | 25% | 75 | judgment | Intact and adversarially verified — five corrections applied, four of which favor the company. Held below 85 because Kill Condition #1 rests on a non-indexed source and PPA pricing is undisclosed. |
| Risk Environment | 10% | 60 | **system** | `score_risk_environment('value', 'orange')`. Does not capture the 1.43 beta or 2.79x leverage, which are additionally adverse. |
| **Overall** | **100%** | **63** | | Maps to the HOLD band — which for a zero-position watchlist name means the thesis is intact and no action is due. It is not a buy signal. |

### Score → Action Mapping

| Score Range | Action | Description |
|-------------|--------|-------------|
| 0-39 | **EXIT** | Thesis is broken. Close position. |
| 40-54 | **REDUCE** | Thesis weakening. Trim to minimum. |
| 55-74 | **HOLD** | Thesis intact. Maintain position. |
| 75-100 | **ADD** | Thesis strong. Add on dips to fair value. |

---

## Position Management

### Sizing Rules
- **Max position size**: 4% of portfolio. Policy permits 10% for a single equity (`ALLOCATION-POLICY.md`), but a 1.43-beta merchant-power name levered 2.79x with 82% of its fleet in commodity assets does not earn a full-size slot. Cap it well below the policy maximum.
- **Starter size**: 2% of portfolio, entered only inside the add zone.
- **Current size**: 0% — watchlist, no position.
- **Sector note**: VST counts against the 25% single-sector long cap alongside any other utility or IPP exposure. Check aggregate power/utility weight before entry.

### Entry/Exit Levels
- **Add zone**: **Below $128.** Derivation: probability-weighted fair value $155.08 discounted at the 9.70% ORANGE hurdle over a two-year hold implies a maximum entry of $128.86. Raised from $122 on 2026-08-20 when the bull multiple band was corrected from 10-11x to 11-12x. Do not loosen further on the re-rating argument: using a 1.5-year horizon would push this to $135 and using a 12.5x bull ceiling to $130, and both changes lean on a multiple last seen at peak AI-power enthusiasm.
- **Full position at**: **$108 or below.** At $108 the bear-case mid of $97.34 is only −9.9% while the base case is +42%, which is the first price where the downside is genuinely survivable at full size.
- **Trim zone**: **Above $210.** Roughly 11.7x 2027E EBITDA, approaching the revised bull-case mid of $227.27. Raised from $185 on 2026-08-20 — at $185 the stock would trade near 11.1x, still below both its own September-2025 multiple and the peer set, so trimming there would have cut a winner early.
- **Exit at**: Thesis-based. Any triggered kill condition → exit within 48 hours per the hard rule. There is no price-based exit.
- **Stop loss**: N/A. This is a thesis-based position, not a technical one. If entered and the position falls 25% from cost with no kill condition triggered, that mandates a full re-underwrite — not an automatic exit.

### Options Strategy (if applicable)

Not applicable at watchlist status. If the position is ever opened, note that VST's elevated implied volatility and the 36% drawdown make cash-secured put selling in the $115–125 strike range a structurally sensible way to get paid while waiting for the add zone — but that is a separate decision requiring its own sizing analysis against the YOLO/options notional limits (5% of portfolio), and it should not be treated as pre-approved by this thesis.

---

## Monitoring Schedule

| Check | Frequency | Tool/Source | Last Run |
|-------|-----------|-------------|----------|
| Price vs $128 add-zone trigger | Daily | yfinance via `clarion-watchlist-update` | 2026-08-20 |
| Kill conditions | Quarterly (on earnings) + on 8-K | EDGAR direct — see KC table | 2026-08-20 |
| FERC PJM collar docket (2029/30 extension) | Monthly | FERC docket / PJM filings | — |
| Filing changes | On filing | `clarion-sec-research` | 2026-08-20 |
| Insider activity | Monthly | Form 4 via `clarion-sec-research` | — |
| Technical entry signal | Weekly | `clarion-stock-signals` | 2026-08-20 |
| Thesis review | Quarterly | Re-read thesis, update evidence | 2026-08-20 |

---

## History

| Date | Event | Detail |
|------|-------|--------|
| 2026-08-20 | OPENED | Watchlist thesis written at $138.94. Verdict Watchlist — business intact, cash flows +26% YoY, but the probability-weighted return fails the 9.70% ORANGE hurdle. Add zone set at $128 (revised same day from $122). Sourced from the Thiel Macro Q2 2026 13F review (`clarion/projects/thiel-macro-q2-2026/`), where VST ranked #2 of seven names. No position taken. |

---

## Notes

**2026-08-20 — On the provenance of this thesis and its corrections.**
This thesis is built on the Thiel Macro Q2 2026 13F project, where VST was one of seven names analyzed. The original fundamental brief (`clarion/projects/thiel-macro-q2-2026/briefs/fundamentals_VST.md`) was then put through an adversarial verification pass, logged at `clarion/projects/thiel-macro-q2-2026/verification-log.md`. **VST was the only name in that project where adversarial review made the case *better*.** Five findings from that pass are carried into this document and materially change it:

- Debt did **not** rise $2.55B; total borrowings **fell ~$192M**. The original bear point is struck.
- Nuclear capacity factors **are** disclosed and are **improving** (Texas 95.4% vs 93.3%). The original brief wrongly listed this as an evidence gap.
- FERC has **not** approved the PJM collar extension to 2029/30 — PJM "would propose" it, "subject to FERC approval." The original brief described it as done. This converts a settled negative into a live catalyst.
- 2027 hedging is **~86%**, not 94%. Weakens (does not eliminate) the "cannot capture a spike" argument.
- Net debt is **$20.07B**, not $19.16B, once receivables financing and the forward repurchase are included. Leverage is **2.79x**, not 2.66x. Fair value cut ~$2.70/share.

**2026-08-20 (same day, later) — Bull multiple corrected; add zone raised $122 → $128.**
the operator pushed back on whether a new large-load PPA was actually priced into the probability-weighted fair value. It was, but only at 25% weight — and inspecting *how* it was priced exposed a real modeling error. Because this thesis values the equity off 2027E EBITDA, and any PPA signed now delivers power in 2029–2032, a new contract contributes ~nothing to the modeled EBITDA. Its whole near-term effect runs through the multiple. And the bull case capped the multiple at 11x — **below the 12.6x forward multiple VST itself carried on 2025-09-22, and roughly four turns below CEG (15.0x) and NRG (14.8x) today.** A pure re-rate to its own September-2025 multiple, with zero incremental EBITDA, is worth about +57%; the old bull case assumed $1B of *extra* EBITDA and still landed lower than that.

Changes made: bull multiple band 10–11x → **11–12x** (stopping short of 12.5x, because the 12.6x print was peak AI-power enthusiasm and should not anchor a base-rate assumption); bull fair value $201.67 → **$227.27**; probability-weighted $148.68 → **$155.08**; add zone $122 → **$128**; trim zone $185 → **$210**. Bear and base cases are untouched, so `base_case_fair_value` and the health score are unchanged.

**What did not change, and why the verdict held:** the expected return is still short of the hurdle (+11.6% over two years ≈ 5.6%/yr vs 9.70%), and the empirical counter-evidence against a PPA-driven re-rate is strong and specific — **VST has already run this experiment.** The AWS PPA was announced 2025-09-29 and the stock did not re-rate; the high was set a week earlier and was never revisited. The market de-rated on the *terms it could see*, not on the absence of a deal. That is why this thesis's trigger says "at **disclosed** economics." Resist the temptation to loosen the entry further on the re-rating argument: a 1.5-year horizon would justify $135 and a 12.5x bull ceiling would justify $130, and both lean on the same euphoria-era multiple.

**2026-08-20 — Evidence gaps that remain open.** These are the things I cannot verify from primary sources, listed so that future reviews do not mistake absence for confirmation:

1. **PPA pricing is entirely undisclosed.** Neither the AWS (1,200 MW) nor the Meta (2,609 MW) contract price, floor, escalator, or take-or-pay structure appears in any filing. The only quantification anywhere is AWS's "~8–10% incremental FCFbG." **The economics of the central bull-case asset are unverifiable.** This is the largest single gap in the thesis.
2. **Retail churn and customer-acquisition cost are not disclosed**, so the quality of the ~5M customer base cannot be assessed. The H1 2026 retail EBITDA decline of 11% is unexplained in the filings.
3. **The $554.72/MW-day uncapped PJM price** underpinning the $916M/yr estimate is PJM/trade-press sourced. Vistra's cleared MW and clearing prices are from its own 8-Ks and are authoritative; the counterfactual is not. Cross-verify against the FERC docket before sizing on that number.
4. **The ERCOT load-growth revision (4–6% from 5–6%) and the Texas data-center pause stance** come from Utility Dive's Q2 2026 call coverage, not a filing. Verify against the transcript.
5. **Cogentrix standalone EBITDA is not disclosed.** The ~$4.7B consideration for 5,500 MW implies ~$855/kW, but without target EBITDA the acquisition multiple cannot be computed. The bull case's $0.6–0.8B Cogentrix contribution is my estimate, not a company figure.
6. **8-K Ex-99.1 earnings releases are not in the Clarion index** (open issue #80). All guidance history in this thesis was read by hand from EDGAR. See the Kill Condition #1 note.

**2026-08-20 — On the 13F that surfaced this name.** Thiel Macro reported **zero** 13F holdings in both Q4 2025 and Q1 2026; the entire $418.7M book was built from scratch in Q2 2026, with VST at a 14.1% weight. That is deliberate, concentrated positioning. But a 13F shows only long US-listed equities as of 2026-06-30, filed in mid-August — futures, options, swaps and every short are invisible, and VST fell 13.0% in the month before this thesis was written. **Do not treat the 13F as live confirmation of anything.** It was a sourcing signal, not evidence.
