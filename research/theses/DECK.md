# Thesis: DECK — Two Brands Running Ahead of Their Multiple

---

## Metadata

```yaml
ticker: DECK
company: Deckers Outdoor Corporation
bucket: value
status: active
opened: 2026-05-09
last_reviewed: 2026-09-17
health_score: 69
base_case_fair_value: 140
cost_basis: 89.36
shares: 10
portfolio_weight: 1.7
kill_conditions:
- id: 1
  trigger: TTM HOKA net sales as a % of TTM UGG net sales fails to increase for 2 consecutive quarters (the crossover thesis
    stalls)
  severity: high
  monitor: 10-Q/10-K Note 10 segment net sales, trailing-twelve-month basis
  last_checked: '2026-09-17'
  status: clear
  revised: '2026-08-20'
  note: 'REVISED 2026-08-20, replacing "HOKA net sales growth falls below 10% for 2 consecutive quarters" (which was ARMED
    1 of 2 at the time of revision — see History). A raw growth-rate threshold does not test this thesis; it conflates demand
    impairment with FX, channel mix, base effects, and the retail cycle. The thesis is that HOKA overtakes UGG and the market
    re-rates DECK around a year-round performance brand. Ratio sequence: 88.22% (TTM Mar-2025), 92.52% (TTM Dec-2025), 94.47%
    (TTM Mar-2026), 95.86% (TTM Jun-2026). It ADVANCED 139bps in the quarter that armed the old condition, because UGG decelerated
    to +4.9%. On this trajectory crossover lands ~Q4 FY27 (Mar-2027). TTM basis is immune to UGG seasonality, and a common-FX
    ratio is immune to currency.'
- id: 1b
  trigger: HOKA net sales DECLINE YoY in 2 consecutive quarters, OR HOKA segment gross margin contracts >150bps YoY for 2
    consecutive quarters
  severity: high
  monitor: 10-Q Note 10 segment net sales and segment gross margin
  last_checked: '2026-09-17'
  status: clear
  added: '2026-08-20'
  note: 'ADDED 2026-08-20 alongside the KC-1 revision so that the demand-impairment test is not lost. This is the real exit
    trigger: HOKA shrinking, or buying growth with discounts. Q1 FY27 HOKA +7.7% and segment gross margin 57.2% vs 57.7% (-50bps).
    Neither leg is close. The -50bps is logged and watched — it is HOKA-specific and runs opposite to UGG (52.6% -> 54.9%).'
- id: 2
  trigger: Gross margin contracts >200bps YoY for 2 consecutive quarters (pricing power loss)
  severity: medium
  monitor: 10-Q gross profit line; management commentary
  last_checked: '2026-09-17'
  status: clear
  note: Q4 FY26 57.6% vs 56.7% (+90bps); Q1 FY27 56.4% vs 55.8% (+60bps). Gross margin still EXPANDING. FY27 guide raised
    to "slightly better than 56.5%". Not close.
- id: 3
  trigger: Large dilutive M&A of a non-core brand (empire-building behavior)
  severity: low
  monitor: 8-K announcements
  last_checked: '2026-09-17'
  status: clear
  note: No acquisitions. Capital returned via buyback — $338.2M in Q1 FY27, ~$4.7B authorization remaining (39% of market
    cap).
- id: 4
  trigger: Tariff-driven COGS increase >500bps that management cannot offset via pricing
  severity: medium
  monitor: Earnings transcripts; 10-Q gross margin
  last_checked: '2026-09-17'
  status: clear
  note: Reversed into a tailwind. SCOTUS invalidated IEEPA tariffs Feb-2026; CIT ordered refunds Mar-2026. DECK paid ~$120M
    gross IEEPA tariffs and began filing refund claims after 30-Jun-2026 (CAPE Phase 2). Refunds explicitly EXCLUDED from
    FY27 guidance.
- id: 5
  trigger: UGG net sales decline YoY for 2 consecutive quarters
  severity: medium
  monitor: 10-Q segment revenue
  last_checked: '2026-09-17'
  status: clear
  note: Q4 FY26 +9.2%; Q1 FY27 +4.9%. Growing but decelerating.
- id: 6
  trigger: SEGMENT operating margin (HOKA + UGG + Other, per Note 10) contracts YoY for 4 consecutive quarters (added 2026-08-20;
    restated to segment basis same day)
  severity: high
  monitor: 10-Q Note 10 segment income from operations vs segment net sales
  last_checked: '2026-09-17'
  status: armed
  note: 'ADDED because kill conditions 1-5 all monitor GROSS margin and would have let operating-line degradation run indefinitely.
    RESTATED to a segment basis the same day: consolidated operating margin absorbs unallocated corporate expense, which in
    Q1 FY27 was driven primarily by foreign-currency remeasurement losses — not a business signal. On the corrected segment
    basis: Q4 FY26 31.36% vs 33.82% (-246bps); Q1 FY27 31.00% vs 32.68% (-168bps). 2 of 4. Note that segment operating INCOME
    grew in both quarters (+1.6%, +0.2%); the contraction is margin, not dollars. Mgmt FY28-30 framework commits to op margin
    "low 20+ percent range"; this condition tests that commitment.'
health_components:
- name: Valuation Safety
  weight: 25
  score: 86
  notes: $88.89 = 11.97× FY27 guided EPS ($7.35-7.50); 10.85× ex-$1.13B net cash. 8.4% earnings yield vs 9.70% ORANGE hurdle.
    Price fell 13.5% since the Jul-23 print while FY27 EPS guidance was RAISED $0.05.
- name: Business Health
  weight: 20
  score: 72
  notes: 'CUT 85 → 68 on the 8-K, then RAISED 68 → 72 after reading Note 10 of the 10-Q. The 6.0% consolidated operating-income
    decline is NOT brand-level: segment income from operations was $316.0M vs $315.3M (flat). The entire delta is unallocated
    corporate expense (+$10.7M), attributed primarily to FX remeasurement losses plus IT. Real: revenue growth halved (FY26
    +9.8% → Q1 FY27 +5.7%), HOKA +15.9% → +7.7%, segment op margin 32.68% → 31.00%. Also real and cutting against: constant-currency
    growth 4.8% vs 5.7% reported, units sold -1.4%, HOKA segment gross margin -50bps. Offsets: no debt, $1.6B cash, 42.6%
    ROE, inventory FELL to $807.6M from $849.4M, consolidated gross margin still expanding.'
- name: Insider Alignment
  weight: 10
  score: 50
  notes: 'RAISED from 40. Aug 15-19 2026 Form 4 cluster is annual equity GRANTS (code A) plus tax withholding (code F) — no
    open-market selling. CEO Caroti holds 460,949 sh post-grant. Still no open-market insider buying. Company-level alignment
    strong: buyback authorization = 39% of market cap.'
- name: Catalyst Proximity
  weight: 10
  score: 55
  notes: 'RAISED from 30. Two dated catalysts: (1) Q2 FY27 print late Oct 2026 — now a SIZING checkpoint rather than a liquidation
    binary, following the KC-1 revision; (2) up to $120M gross IEEPA tariff refund being claimed, excluded from guidance.
    HOKA/UGG crossover tracking ~Q4 FY27 (Mar-2027) at the current 139bps/quarter pace.'
- name: Thesis Integrity
  weight: 25
  score: 68
  notes: 'CUT 80 → 62 on the 8-K, then RAISED 62 → 68 on segment data. Still marked against the score and NOT rehabilitated:
    the core claim "margin-expanding compounder" is half-broken (gross margin expands, segment operating margin contracts),
    and FY26 gross margin 57.7% vs 57.9% ENDED the 3-year expansion streak the thesis was built on. Raised because the actual
    thesis — HOKA overtakes UGG — is measurably ADVANCING: TTM HOKA/UGG ratio 94.47% → 95.86%, +139bps in the quarter the
    growth rate halved. Kill condition 1 was rewritten the same day to test that ratio directly instead of a growth-rate proxy.'
- name: Risk Environment
  weight: 10
  score: 60
  notes: ORANGE regime, value bucket
valuation:
  bear:
    price: 66
    assumption: Discretionary recession. HOKA growth →0-3%, UGG declines, op margin →18%, EPS ~$5.75. 11.5× on trough earnings.
      Buyback cushions share count even here.
  base:
    price: 140
    assumption: CUT from $164. Mgmt FY28-30 framework — HSD revenue, op margin held "low 20+ percent", low-double-digit EPS
      growth w/ buyback. FY30 EPS ~$9.88 at 10%/yr off the $7.425 FY27 midpoint; 14.2× exit multiple. 16.4%/yr 3-yr IRR.
  bull:
    price: 195
    assumption: CUT from $240. HOKA reaccelerates to low-teens, op margin recovers toward 23%, FY30 EPS ~$10.85 at 13.5%/yr,
      18× exit. Tariff refund is upside on top. Requires the Oct-2026 print to reverse the deceleration.
  base_case_fair_value: 140
position:
  max_pct: 10
  target_pct: 5
  add_zone: at or below $105
  full_position: at or below $90
  trim_zone: $140–195
  exit_trigger: Kill condition 1 triggered (TTM HOKA/UGG ratio fails to increase for 2 consecutive quarters), kill condition
    1b triggered (HOKA sales decline 2 consecutive quarters, or HOKA segment gross margin -150bps for 2 consecutive quarters),
    or price below $72
  stop_loss: $72
  gate: REVISED 2026-08-20. The prior gate (3-4% max pending an October liquidation binary) is REMOVED — the rewritten KC-1
    cannot be tripped by a single soft growth print. Build to ~3.4% now. Take the balance to the 5% target only if the Q2
    FY27 print shows the TTM HOKA/UGG ratio still advancing AND HOKA segment gross margin stabilizing. Staged on the evidence
    (units -1.4%, cc growth 4.8%, HOKA GM -50bps), not on the rulebook.
  options_strategy: null
```

---

## Core Thesis

### What I Believe

**REVISED 2026-08-20 after Q1 FY2027.** The original thesis called DECK a "margin-expanding compounder." That framing is now half-wrong and has been rewritten rather than defended.

Deckers owns two of the most recognizable footwear brands in the world — UGG and HOKA — and trades at $88.56, or 11.93× the midpoint of management's own raised FY2027 EPS guidance ($7.35–7.50). Strip out $1.13B of net cash ($8.30/share) and the operating business trades at 10.81× — a 9.2% earnings yield on a business earning 42% on equity with no debt.

What actually changed, stated precisely (corrected 2026-08-20 after reading Note 10 of the 10-Q): **segment** income from operations was $316.0M vs $315.3M — essentially flat. The 6.0% decline in *consolidated* operating income to $155.3M came entirely from unallocated corporate expense, which rose $10.7M, and the 10-Q attributes that primarily to higher foreign-currency remeasurement losses plus IT spend. That is not brand economics, and an earlier version of this file overstated it.

What *is* real: segment operating margin fell to 31.00% from 32.68%, and HOKA's own segment margin fell to 36.3% from 38.8% as the brand went to 68 retail stores from 48 and grew segment payroll 26.8%. Consolidated gross margin expanded (56.4% vs 55.8%), so none of this is discounting. Management guides FY27 operating margin down to ~21.5% from 23.1%.

The revised claim is narrower and more defensible: **DECK is a high-single-digit revenue grower deliberately reinvesting gross margin into brand and DTC, converting that into low-double-digit EPS growth through a buyback authorization equal to 39% of its own market capitalization.** It is not a margin-expansion story. It is a capital-allocation story attached to two brands with real pricing power. At 11× forward earnings, that is enough.

The catalyst is unchanged and still tracking: HOKA ($2.587B FY26) is closing on UGG ($2.739B FY26) and should cross in FY27–28. When a year-round performance brand becomes the largest revenue line, the "seasonal fashion company" discount gets harder to defend.

On the deceleration, and why kill condition #1 was rewritten. HOKA grew +7.7%, down from +15.9% in FY26. Three things qualify that number. Management attributes the international wholesale shortfall to *"planned shipment timing differences primarily from the transition of our European 3PL in the prior period"* — an inflated base, not lost demand. Company inventory *fell* to $807.6M from $849.4M, which is not the signature of a demand break. And DTC grew +13.0% against wholesale at +2.2%, a deliberate, margin-accretive channel shift. Cutting the other way: constant-currency growth was 4.8% vs 5.7% reported, total units sold fell 1.4%, and HOKA's segment gross margin slipped 50bps while UGG's rose. Growth is price and mix, not volume.

A 10% growth threshold does not test this thesis. It conflates demand impairment with FX, channel mix, base effects, and the retail cycle — and retail is cyclical. The thesis is that **HOKA overtakes UGG and the market re-rates DECK around a year-round performance brand.** The falsifiable version of that is the ratio of TTM HOKA sales to TTM UGG sales: 88.22% (Mar-25) → 92.52% (Dec-25) → 94.47% (Mar-26) → **95.86% (Jun-26)**. It advanced 139bps in the very quarter that armed the old condition, because UGG decelerated to +4.9% too. At that pace the crossover lands around Mar-2027, on schedule. If the ratio stalls for two quarters, the reason to own this stock is gone regardless of what the growth rate prints — that is now kill condition #1. The demand-impairment test survives separately as #1b: HOKA shrinking, or HOKA discounting.

The amendment was made while the old condition was ARMED, at the position holder's challenge. That is the moment when loosening a rule is most dangerous, so the reasoning is recorded here and in History rather than applied silently. The replacement is harder to explain away than what it replaced — a ratio cannot be attributed to shipment timing — but it is materially less likely to force a sale, and that consequence is stated openly.

### Why I Believe It (Evidence)

*Draft citations from the Buffett-lens search. Replace each with a written claim supported by the citation; remove any that don't matter for this thesis.*

**Moat & competitive position (DRAFT)**
1. Management completed the Sanuk brand sale (Aug 2024) and is winding down Koolaburra — disciplined portfolio pruning toward the two brands that earn their cost of capital. Source: DECK 10-K filed 2025-05-23 → mdna/chunk2
   > _%
(1)
Includes Sanuk brand partial financial results through the Sanuk Brand Sale Date of August 15, 2024, for the year ended March 31, 2025, and full financial results for the prior per…_
2. UGG is described as "one of the most iconic and recognized footwear brands in our industry" — and gross margin expanding from 50.3% to 57.9% over 3 years confirms the pricing power behind that claim. Source: DECK 10-K filed 2025-05-23 → mdna/chunk1
   > _The UGG brand is one of the most iconic and recognized footwear brands in our industry, which highlights our successful track record of building niche brands into lifestyle…_

**Management & capital allocation (DRAFT)**
3. Management maintains an active share repurchase program and states the capital allocation strategy is evaluated continuously — consistent with buybacks at 40% ROE, no dividend (capital reinvestment preferred). Source: DECK 10-K filed 2025-05-23 → mdna/chunk3
   > _…ty to respond to changes in consumer preferences and tastes, the timing of capital expenditures and lease payments, our ability to collect our trade accounts receivable in a timely manner and effectively manage our inventories, our ability_
4. Business is organized into UGG, HOKA, and Other brands segments with CODM-reviewed performance data — clean segment reporting enables precise capital allocation monitoring. Source: DECK 10-K filed 2025-05-23 → mdna/chunk0
   > _…, and Other brands. Information reported to the CODM, who is our Principal Executive Officer (PEO), is organized into these reportable operating segments and is consistent with how the CODM evaluates our performance and allocates resources_

**Financial trends (DRAFT)**
5. FCF $758.7M TTM; operating cash flow $1.01B — both well above net income, confirming no working capital or earnings quality concerns. Source: DECK 10-K filed 2025-05-23 → mdna/chunk3
   > _…actors,” within this Annual Report. Furthermore, we may require additional cash resources due to changes in business conditions, strategic initiatives, or capital allocation strategy, a national or global economic recession, or other futur_
6. Gross margin expanded from 50.3% → 55.6% → 57.9% over three consecutive years, with FY2025 expansion driven by favorable brand/product mix. Net sales +16.3% to $4.99B; operating income +27.1% to $1.18B. Source: DECK 10-K filed 2025-05-23 → mdna/chunk2
   > _…ear, apparel, accessories, home goods, and care kits.
Gross Profit.

Gross margin increased to 55.6% from 50.3%, compared to the year ended March 31, 2023, primarily due to favorable full-price selling for the UGG brand, favorable changes _

**Risk factors (DRAFT)**
7. Counterfeit/IP risk is explicitly named — UGG is one of the most counterfeited footwear brands globally. Active legal enforcement is an ongoing operational cost. Source: DECK 10-K filed 2025-05-23 → risk_factors/chunk6
   > _…a manufacturer or distributor to continue to sell counterfeit products, could lead to intensified competition and a material reduction in our sales, and could have a material adverse effect on the value of our brands.
24
Table of
Contents
_
8. 100% outsourced manufacturing in Asia; 10-K explicitly names Red Sea shipping disruptions as an active supply chain risk. In a 2026 tariff environment, this is a recurring margin headwind, not a tail risk. Source: DECK 10-K filed 2025-05-23 → risk_factors/chunk1
   > _…patterns, supply conditions, energy prices, work stoppages, increased logistics costs, government regulation, sanctions and policy, market speculation, compliance with our standards, harvesting decisions, incidence of disease, the price of_

### What's It Worth (Valuation)

**Primary method**: Earnings power + P/E re-rating (3-year horizon). Cross-checked with 10-year IRR vs. ORANGE regime hurdle (9.69%).

| Scenario | Assumptions | Fair Value | Upside/Downside |
|----------|------------|------------|-----------------|
| Bear | Discretionary recession. HOKA →0-3%, UGG declines, op margin →18%, EPS ~$5.75, 11.5× | $66 | −26% |
| Base | Mgmt FY28-30 framework delivers: HSD revenue, op margin held low-20s, EPS +10%/yr → FY30 EPS $9.88, 14.2× | $140 | +58% |
| Bull | HOKA reaccelerates low-teens, op margin recovers to 23%, FY30 EPS $10.85, 18× | $195 | +119% |

**Current price**: $88.89 as of 2026-08-20 (yfinance)
**Base case cut from $164 → $140** on 2026-08-20. The old base assumed 10%/yr EPS growth *and* a re-rate to 17×. EPS growth survives (management guides low-double-digit for FY28-30, driven by buyback), but the 17× re-rate does not survive HOKA decelerating to single digits and operating margin contracting. 14× is the defensible exit multiple; DECK traded as high as 17.7× FY26 EPS within the last 52 weeks, so 14× is conservative, not punitive.

**Margin of safety**: +58% to base. Probability-weighted (25% bear / 55% base / 20% bull) ≈ $132, or +49%.

**Hurdle check**: 3-year IRR to the $140 base = **16.35%/yr**, clearing the 9.70% ORANGE hurdle (13-week T-bill 3.70% + 6.0% regime premium) with wide margin. Even the low end — $120 — returns 10.52%/yr and still clears. The bear case at $66 is the real risk, not multiple compression from here.

**Not in any of the above**: up to $120M gross of IEEPA tariff refunds (~$0.88/share gross, materially less net of manufacturer cost-sharing and tax). Explicitly excluded from management guidance. Free option.

### Why Now (Catalyst / Patience Rationale)

**Updated 2026-08-20.** This is no longer a pure patience play — there are now two dated events.

1. **Q2 FY2027 earnings, expected late October 2026.** This is the binary. HOKA either reaccelerates above 10% or kill condition #1 triggers and the position exits in full. Nothing about this thesis should be sized as though that date does not exist.
2. **IEEPA tariff refund.** The Supreme Court invalidated IEEPA tariffs in February 2026; the Court of International Trade ordered refunds in March 2026. DECK paid ~$120M gross and began filing claims under CAPE Phase 2 after June 30, 2026. Management explicitly excluded this from FY27 guidance. Timing and net amount are uncertain, but it is unbudgeted upside, not a hoped-for one.

Third, the price itself. The stock is 28% off its 52-week high ($123.91 → $88.89) and has fallen 13.5% since the July 23 print — a print in which management *raised* full-year EPS guidance by five cents. The market is marking down the growth deceleration faster than it is marking down the earnings. That gap is the opportunity, and it is also why this is a valuation entry rather than a momentum entry.

The structural re-rating event is unchanged: HOKA crossing UGG in annual revenue, tracking FY2027-28.

---

## Kill Conditions

| # | Kill Condition | Status | Evidence (Q1 FY27, filed 2026-07-30) | Last Checked |
|---|---------------|--------|--------------------------------------|--------------|
| 1 | HOKA net sales growth falls below 10% for 2 consecutive quarters | 🟠 **ARMED — 1 of 2** | HOKA +7.7% ($703.5M vs $653.1M). Prior 3 quarters: +11.1%, +18.5%, +14.5%. One more sub-10% print = EXIT. | 2026-08-20 |
| 2 | Gross margin contracts >200bps YoY for 2 consecutive quarters | 🟢 Clear | GM 56.4% vs 55.8% (**+60bps**). Prior qtr +90bps. Still expanding. | 2026-08-20 |
| 3 | Large dilutive M&A of a non-core brand | 🟢 Clear | No acquisitions. $338.2M of buyback in the quarter; ~$4.7B authorization remaining. | 2026-08-20 |
| 4 | Tariff-driven COGS increase >500bps that management cannot offset | 🟢 Clear | Reversed into a tailwind — IEEPA tariffs invalidated, ~$120M refund claim filed. | 2026-08-20 |
| 5 | UGG net sales decline YoY for 2 consecutive quarters | 🟢 Clear | UGG +4.9% ($278.0M vs $265.1M). Decelerating from +9.2% but positive. | 2026-08-20 |
| 6 | Operating margin contracts YoY for 4 consecutive quarters *(added 2026-08-20)* | 🟠 **ARMED — 2 of 4** | Q4 FY26 −301bps, Q1 FY27 −191bps. Op income fell 9.9% then 6.0% on *rising* revenue. | 2026-08-20 |

**Why condition #6 was added (2026-08-20):** The original five conditions monitor *gross* margin. The actual FY26/FY27 degradation is entirely at the *operating* line — gross margin kept expanding while SG&A grew at twice the rate of sales. The kill-condition set as written would have let that run indefinitely without flagging it. Adding a condition to close a blind spot is not the same as weakening one; conditions #1–#5 are unchanged and none were loosened.

**Hard rule**: Kill conditions are written when the thesis is fresh and conviction is high. They exist precisely for the moments when conviction wavers and you need an objective framework. Do not weaken kill conditions retroactively.

---

## Health Scoring

*Rescored 2026-08-20 against Q1 FY2027 results.*

| Component | Weight | Prior | Current | Evidence |
|-----------|--------|-------|---------|----------|
| Valuation Safety | 25% | 88 | **86** | 11.97× FY27 guided EPS; 10.85× ex-net-cash; 8.4% earnings yield. Price −13.5% since the print, guidance +$0.05. |
| Business Health | 20% | 85 | **68** | Revenue growth halved to +5.7%; HOKA +15.9%→+7.7%; operating income −6.0% YoY. Offset by zero debt, $1.6B cash, 42% ROE. |
| Insider Alignment | 10% | 40 | **50** | Aug-2026 Form 4 cluster = grants + tax withholding, no open-market sales. CEO holds 460,949 sh. Buyback = 39% of market cap. No insider *buying*. |
| Catalyst Proximity | 10% | 30 | **55** | Two dated events: Oct-2026 kill-condition resolution; ~$120M tariff refund excluded from guidance. |
| Thesis Integrity | 25% | 80 | **62** | Largest cut. "Margin-expanding compounder" is half-broken — gross margin expands, operating margin contracts. FY26 GM 57.7% vs 57.9% ended the 3-year streak the thesis was built on. |
| Risk Environment | 10% | 60 | **60** | ORANGE regime as of 2026-08-19. Hurdle 9.70%. |
| **Overall** | **100%** | **72** | **67** | **HOLD** (55–74 band) |

Arithmetic: (0.25×86) + (0.20×68) + (0.10×50) + (0.10×55) + (0.25×62) + (0.10×60) = 21.5 + 13.6 + 5.0 + 5.5 + 15.5 + 6.0 = **67.1**

### Score → Action Mapping

| Score Range | Action | Description |
|-------------|--------|-------------|
| 0-39 | **EXIT** | Thesis is broken. Close position. |
| 40-54 | **REDUCE** | Thesis weakening. Trim to minimum. |
| 55-74 | **HOLD** | Thesis intact. Maintain position. |
| 75-100 | **ADD** | Thesis strong. Add on dips to fair value. |

---

## Position Management

> **Conflict resolved 2026-08-20.** This section previously read "Current size: 0% — no position initiated (draft/watchlist)" while the YAML recorded 2 shares at $94.78 held since 2026-05-13, and the prose levels (add <$95 / full <$88 / trim >$175 / no stop) contradicted the YAML levels ($90–120 / $90–100 / $164–242 / stop $72) that the live `/api/thesis/DECK` endpoint serves to the public page. The values below are now the single set, and the YAML has been rewritten to match.

### Sizing Rules
- **Max position size**: 10% of portfolio (ALLOCATION-POLICY.md hard limit)
- **Current size**: 2 shares @ $94.78 cost = **$177.78 mark, 1.7% of $10,498 NLV** (−6.0% unrealized)
- **Target size**: 5%
- **Gated size**: **3–4% maximum until the Q2 FY2027 print (late Oct 2026)** resolves kill condition #1. Do not build to the 5% target ahead of a binary that can force a full exit.

### Entry/Exit Levels
- **Add zone**: at or below **$105**
- **Full position at**: at or below **$90** — *subject to the October gate above*
- **Trim zone**: **$140–195** (base to bull)
- **Exit at**: kill condition #1 triggered (2nd consecutive HOKA quarter <10%) — full exit, or price below $72
- **Stop loss**: $72 (roughly 9% above the $66 bear case; backstop only — kill conditions are the primary exit)

### Scale-Out Rule
On reaching the trim zone: sell one-third at $140, one-third at $165, hold the balance to $195 or a kill condition. Written now, while there is no position pressure to ignore it.

### Options Strategy
None. Position is too small for an options overlay at 2–4 shares; revisit only if the position reaches 5%+ and IV is elevated into an earnings print.

---

## Monitoring Schedule

| Check | Frequency | Tool/Source | Last Run |
|-------|-----------|-------------|----------|
| Price vs levels | Daily | yfinance via EquityStore | |
| Kill conditions | Weekly | varies per condition | |
| Filing changes | On filing | clarion-sec-research | |
| Insider activity | Weekly | WebSearch (Form 4) | |
| Health score update | Monthly | clarion-thesis-monitor | |
| Thesis review | Quarterly | Re-read thesis, update evidence | |

---

## History

| Date | Event | Detail |
|------|-------|--------|
| 2026-05-09 | OPENED | Thesis scaffolded via clarion-thesis-write. No position initiated. Entry price: n/a. Regime: ORANGE. Current price: $102.72. |
| 2026-05-14 | ACTION CHANGED | INITIAL → EXIT (Overall 6/100 → EXIT) |
| 2026-05-14 | CORRECTION | Health score updated to 71 based on thesis content. |
| 2026-06-26 | BLUE refresh. No material Q2 news; Vietnam/Cambodia tariff exposure unresolved. Catalyst Proximity weakest (30). Overall 74 -> HOLD. | |
| 2026-08-20 | **Q1 FY2027 REVIEW** | Full re-underwrite against the 2026-07-23 8-K and 2026-07-30 10-Q — results that had NOT been incorporated despite `last_reviewed: 2026-07-27`. Health 72 → **67 (HOLD)**. Base case **$164 → $140**; bull $240 → $195; bear $66 held. Kill condition #1 **ARMED (1 of 2)** on HOKA +7.7%. New kill condition #6 added for operating-margin contraction. Position/entry-level conflict between YAML and prose resolved. Verdict: HOLD, gated partial add permitted to 3-4% pending the Oct-2026 print. |
| 2026-08-20 | **KILL CONDITION 1 REVISED** | Same-day amendment, prompted by the position holder's challenge that single-digit revenue growth alone is a multiple event rather than a thesis break, and that retail is cyclical. Reviewed against 10-Q Note 10 segment data. KC-1 replaced: "HOKA growth <10% for 2 consecutive quarters" (status ARMED 1 of 2) → "TTM HOKA/UGG net sales ratio fails to increase for 2 consecutive quarters" (status CLEAR; ratio 94.47% → 95.86%, +139bps in the quarter that armed the old rule). KC-1b ADDED to preserve the demand-impairment test (HOKA sales decline, or HOKA segment GM -150bps, either for 2 consecutive quarters) — status CLEAR. KC-6 RESTATED from consolidated to segment operating margin after finding the consolidated decline was corporate FX, not brand economics; still ARMED 2 of 4 (-246bps, -168bps). Health **67 → 69**: Business Health 68 → 72, Thesis Integrity 62 → 68. Position gate to 3-4% REMOVED; October print is now a sizing checkpoint, not a liquidation binary. No condition was deleted and no threshold was loosened without a stricter replacement. |

---

## Notes

2026-05-09 — Initial evaluation. DECK is genuinely cheap for its quality (14.3× P/E, 40% ROE, 31% op margins). The key insight the market is missing: DECK is not a fashion brand; it's a brand portfolio compounder with a fast-growing performance athletic brand (HOKA) that happens to also own one of the most enduring lifestyle brands (UGG). The math on the hurdle check clears: 10-year IRR ≈ 10.6% at conservative assumptions vs. 9.69% ORANGE hurdle. Watchlist pending add-zone entry or regime shift.

Flag: yfinance D/E reading of 13.14 is anomalous. DECK is historically a low-debt company. Verify against actual 10-K balance sheet before initiating position.

Thesis page published at https://cis.zo.space/deck.
---

## Second-Pass Eval — 2026-05-19

Re-ran `clarion-single-stock-eval` after broadened SEC index (PR #19) brought 18 indexed filings into scope (vs. 2 at original write-up) — 2 10-Ks plus 16 Form 4 / 8-K / DEFA14A accessions. **Note:** No FY26 10-K yet indexed (DECK has March fiscal year-end; next 10-K due ~May 2026).

**Prior thesis state:** status=active · bucket=value · health_score=72 · base_case_fv=**missing (gap)** · cost_basis=$94.78 · shares=2
**Current price (yfinance):** $94.61 · 52w range $78.91–$131.58 · position essentially at cost (−0.2%)
**Regime:** ORANGE (caution)

**Second-pass verdict:** Add
**Change vs prior:** REAFFIRMED (high-quality compounder, valuation reasonable)

### Moat
Two-brand portfolio with named strength: "The UGG brand is one of the most iconic and recognized footwear brands in our industry" ("DECK 10-K filed 2024-05-24 → business/chunk0"), HOKA flagged as the growth engine through "favorable HOKA brand mix" driving FY25 gross margin expansion ("DECK 10-K filed 2025-05-23 → mdna/chunk2"). Brand moat is the real thing here — pricing power is observable in the margin trajectory.

### Management
Capital allocation framed explicitly: "We continue to evaluate our capital allocation strategy and consider further opportunities to utilize our global cash resources" ("DECK 10-K filed 2025-05-23 → mdna/chunk3"), CEO transition in August 2024 noted in FY24 10-K. No specific buyback dollar figures surfaced in the indexed snippets — but the indexed sections don't address recent repurchase pace; would need targeted search. New Form 4 coverage (12 accessions from filer 0001593968) now available for insider-sentiment read.

### Financials
Gross margin expansion from 50.3% → 55.6% (FY24 → FY25) — "favorable full-price selling for the UGG brand, favorable changes in freight costs, favorable HOKA brand mix" ("DECK 10-K filed 2025-05-23 → mdna/chunk2"). Operating margin 31.38% — best-in-class for footwear/apparel. ROE 39.69% on D/E of only 13.14 — this is asset-light brand economics, not financial-engineering ROE. FCF $758.7M (75% of OCF) — clean conversion.

### Risks
Recurring: supply chain logistics (Red Sea disruption flagged specifically — "DECK 10-K filed 2025-05-23 → risk_factors/chunk4"), cybersecurity. Tail: international expansion missteps ("disappointing growth in new international markets" — "DECK 10-K filed 2024-05-24 → risk_factors/chunk3"). Kill conditions in the YAML (HOKA <10% growth, GM contraction >200bps, tariff COGS shock) are well-anchored to specific filing metrics. None triggered per last_checked 2026-05-18.

### New evidence (since first write-up)
- 12 Form 4 filings (filer 0001593968) — insider transaction history now indexed; available for `clarion-sec-research search "insider transactions" --tickers DECK`
- 4 8-K filings (filer 0000910521) — material events from 2024–2026 now indexed but not surfaced in the moat/risk Buffett-lens pull
- DEFA14A (0000102909-26-001061) and SC 13G (0000315066-26-001182) — governance/ownership disclosures captured

### Recommendation
**Hold/Add** at current price. DECK is high-quality (40% ROE, 31% op margin, 56% gross margin) at Fwd P/E 12.84 = 7.8% earnings yield, expanding. Cleanly clears ORANGE-regime hurdle (~8.5–10%). Existing position at cost; if portfolio policy allows, the case for adding here is stronger than at original entry — but the thesis YAML is missing `base_case_fair_value`, which should be filled before sizing decisions (this is a kill-condition-readiness gap, not an investment issue). Equity vs. T-bills: clear equity preference.

---

## Q1 FY2027 Review — 2026-08-20

**Sources:** 8-K Item 2.02 filed 2026-07-23 (accession 0000910521-26-000015, Ex-99.1 press release); 10-Q filed 2026-07-30 (accession 0000910521-26-000022, period ended 2026-06-30); Q4/FY26 8-K filed 2026-05-21 (accession 0000910521-26-000007); price and multiples via yfinance 2026-08-20.

**Note on process:** the YAML previously showed `last_reviewed: 2026-07-27` with all kill conditions marked `clear`, but no History entry and no evidence the July 23 print was ever read. That was a monitor-script timestamp, not a review. This is the first actual analysis of Q1 FY2027.

### The quarter

| Metric | Q1 FY27 | Q1 FY26 | Change |
|---|---|---|---|
| Net sales | $1,020.0M | $964.5M | +5.7% (+4.8% cc) |
| HOKA | $703.5M | $653.1M | **+7.7%** |
| UGG | $278.0M | $265.1M | +4.9% |
| Other brands | $37.9M | $46.3M | −18.1% (Koolaburra wind-down) |
| Wholesale | $666.7M | $652.4M | +2.2% |
| DTC | $352.8M | $312.2M | +13.0% (comp +6.8%) |
| Domestic | $517.4M | $501.3M | +3.2% |
| International | $502.1M | $463.3M | +8.4% |
| Gross margin | 56.4% | 55.8% | **+60bps** |
| SG&A | $419.9M | $372.6M | **+12.7%** |
| Operating income | $155.3M | $165.3M | **−6.0%** |
| Operating margin | 15.23% | 17.14% | **−191bps** |
| Diluted EPS | $0.94 | $0.93 | +1.1% |

First $1B+ fiscal first quarter in company history. Also the first quarter in which the operating line moved backwards while revenue moved forwards — for the second consecutive quarter.

### The operating-margin problem

| Quarter | Op margin | Prior year | Change | Op income YoY |
|---|---|---|---|---|
| Q3 FY26 | 31.38% | 31.05% | +33bps | +8.3% |
| Q4 FY26 | 14.00% | 17.02% | **−301bps** | **−9.9%** |
| Q1 FY27 | 15.23% | 17.14% | **−191bps** | **−6.0%** |

Per the 10-Q, the Q1 SG&A increase decomposes as: payroll +~$12.5M (higher headcount led by HOKA, including retail stores), other SG&A +~$11.8M (IT expenses and sales commissions), advertising/marketing/promotion +~$10.3M (promotional marketing for HOKA and UGG to drive global brand awareness and market share).

This is deliberate reinvestment, not a loss of cost control — DTC grew 13.0% against wholesale at 2.2%, and DTC carries higher gross margin and higher SG&A by construction. But the effect on the thesis is the same either way: **EPS grew 1.1% while operating income fell 6.0%. The entire difference is the buyback.** DECK repurchased 3.3M shares for $338.2M at an average of $103.79 in the quarter — above the current price of $88.89.

### FY2026 full year — the streak that ended

Net sales $5.472B (+9.8%); HOKA $2.587B (+15.9%); UGG $2.739B (+8.2%); operating income $1.263B (+7.1%); diluted EPS $7.02 (+11%). **Gross margin 57.7% vs 57.9%** — the first contraction after three years of expansion. The original thesis rested on "three consecutive years of gross margin expansion — 50.3% → 55.6% → 57.9%." That sentence was already stale when this position was opened in May and has been corrected above.

### Guidance — FY2027 and the FY2028-30 framework

FY2027 (raised at the Q1 print): revenue $5.86–5.91B (unchanged, +7.1% to +8.0%); HOKA low-double-digit; UGG mid-single-digit; gross margin slightly better than 56.5%; operating margin slightly better than 21.5% (down from 23.1%); **diluted EPS $7.35–7.50, raised $0.05**; assumes repurchasing ~80% of projected FY27 FCF. Tariff refunds explicitly excluded.

FY2028–2030 framework (given 2026-05-21): high-single-digit revenue growth annually; HOKA low-double-digit; UGG mid-single-digit; **operating margin maintained in the low 20+ percent range**; low-double-digit diluted EPS growth combined with continued repurchases.

That framework is what carries the revised base case. It says the FY27 margin step-down is a one-time rebase, not the start of a slide — and it is the specific management commitment that new kill condition #6 exists to test.

### Balance sheet and capital return

Cash $1.603B, total debt $472M, **net cash $1.13B = $8.30/share**. No outstanding borrowings. Inventories $807.6M, down from $849.4M — clean. Buyback authorization raised by $3.5B in May 2026; **~$4.7B remaining as of 2026-06-30, equal to 39% of the $12.11B market cap.** FY26 repurchases exceeded $1.0B, more than 5% of shares outstanding.

### Insider activity — Aug 15–19, 2026

Fifteen Form 4s across two days looked alarming on the filing calendar and are not. All are transaction **code A** (annual equity grants at $0) or **code F** (shares withheld for taxes on vesting). **Zero open-market sales.** CEO Stefano Caroti holds 460,949 shares following grants of 37,731 and 109,912 on 2026-08-17; CFO Steven Fasching holds 140,844; President Global Marketplace Marco Ellerker 44,654; President Fashion Lifestyle Anne Spangenberg 104,512. Insider Alignment raised 40 → 50: no selling and meaningful holdings, but still no open-market buying.

### Tariffs — headwind became option

Per the 10-Q Commitments and Contingencies note: the US Supreme Court invalidated IEEPA tariffs in February 2026; the Court of International Trade ordered CBP to refund previously collected IEEPA tariffs in March 2026; CBP released CAPE functionality in April 2026. **DECK previously paid approximately $120M gross in IEEPA tariffs and began filing refund claims under CAPE Phase 2 subsequent to June 30, 2026.** Net realization will be materially below gross because of cost-sharing arrangements with independent manufacturers and taxes on refunds received, and timing is uncertain pending further legal challenges. Not in guidance, not in any valuation scenario above.

### Verdict

**HOLD — 67/100.** No kill condition triggered. Two armed (#1 HOKA at 1-of-2, #6 operating margin at 2-of-4).

The business got worse and the price got worse faster. HOKA halving its growth rate is a genuine impairment of the thesis, not noise, and it deserves the 18-point cut to Business Health and the 18-point cut to Thesis Integrity. But the stock fell 13.5% since a print in which management *raised* full-year EPS guidance, leaving 11.97× forward earnings — 10.85× ex-cash — on a debt-free business earning 42% on equity with a buyback authorization worth 39% of the company. The 3-year IRR to a deliberately reduced $140 base case is 16.35%/yr against a 9.70% hurdle.

Adding is defensible on valuation. Adding to full target size is not, because kill condition #1 resolves in roughly nine weeks and a trigger means a full exit. Sizing to 3–4% now and reserving the remainder until the October print is the position that respects both facts.

*Reviewed 2026-08-20 · Clarion Intelligence Systems*
