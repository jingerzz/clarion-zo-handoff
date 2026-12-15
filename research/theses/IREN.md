# Thesis: IREN — Vertically integrated AI infrastructure compounder, NVIDIA-validated

---

## Metadata

```yaml
ticker: IREN
company: IREN Limited
bucket: systematic
status: active
opened: 2026-05-08
last_reviewed: 2026-09-17
health_score: 74
base_case_fair_value: 67
cost_basis: 44.06
shares: 8
portfolio_weight: 2.2
kill_conditions:
- id: 1
  trigger: NVIDIA terminates or materially reduces the $3.4B AI cloud contract
  severity: null
  monitor: '8-K filings, earnings call transcripts, NVIDIA statements. FY26 results (8/27): contract intact; NVIDIA Exemplar
    Cloud status achieved on GB300 NVL72; customer base broadened (new frontier AI lab + Cohere, Prometheus, Perplexity, Figure
    AI, Fal AI, Higgsfield AI)'
  last_checked: '2026-09-17'
  status: clear
- id: 2
  trigger: BTC price sustained below $50K for 60+ days (mining economics collapse, FCF turns deeply negative)
  severity: null
  monitor: 'Daily price (BTC ~$77K on 8/28). OBSOLESCENCE FLAG: mining will be fully decommissioned by end of Dec 2026 per
    FY26 call — retire/replace this KC once mining revenue reaches zero (mining was still 48.6% of Q4 FY26 revenue, so keep
    until then)'
  last_checked: '2026-09-17'
  status: clear
- id: 3
  trigger: Sweetwater power commissioning delayed >12 months from management-stated timeline
  severity: null
  monitor: 'Quarterly earnings commentary, 8-K project updates. FY26 results (8/27): no delay flagged — development "progressing"
    at Sweetwater alongside Kiowa/Bundey/Badajoz; Horizons 2-4 at Childress targeted Dec-2026 quarter; cumulative delivery
    targets 0.3GW (2026) / 0.8GW (2027) reiterated'
  last_checked: '2026-09-17'
  status: clear
- id: 4
  trigger: Cash falls below $500M without a committed capital raise in place
  severity: null
  monitor: 'Balance sheet each 10-K/10-Q. June 30, 2026: $5.9B unrestricted cash + $1.7B restricted; ~$14B incl. committed
    GPU financing + prepayments. WATCH: FY27 capex guided $25-30B — funding gap ~$8-16B to be covered by targeted additional
    GPU financing/prepayments; monitor terms of each raise'
  last_checked: '2026-09-17'
  status: clear
- id: 5
  trigger: GPU utilization at Sweetwater <40% for 2 consecutive quarters after ramp completion
  severity: null
  monitor: 'Earnings disclosures, management KPIs. Not yet testable — Sweetwater ramp not complete. Proxy signal healthy:
    2026 capacity largely sold out; $4B contracted ARR with $1B operating post Microsoft Horizon 1 acceptance'
  last_checked: '2026-09-17'
  status: clear
health_components:
- name: Valuation Safety
  weight: 25
  score: 80
  notes: margin +89% at $35.45 (8/28 close) vs base $67; prob-weighted $70 = +97%. Caveat — FY27 capex $25-30B implies further
    dilution/financing risk not fully in the base haircut
- name: Business Health
  weight: 20
  score: 65
  notes: 'FY26 results: AI Cloud revenue $70.5M in Q4 (2.1x QoQ, 51.4% of revenue — first quarter AI > mining); FY26 AI Cloud
    $128.8M (~8x YoY). Offsets: adj EBITDA fell $59.5M → $19.2M on opex ramp; GAAP net loss $(684)M on $(552.5)M non-cash
    mining impairments; Q1 FY27 cash SG&A guided +$40-50M QoQ. Cash $5.9B; debt $7.6B; deferred revenue $1.8B (prepayments)'
- name: Insider Alignment
  weight: 10
  score: 70
  notes: 'GOVERNANCE FLAG (2026-07-16): July-1 founder RSU grant — 19.3M RSUs to co-CEOs, ~5.4% dilution, ~$770M+, time-based
    not performance-hurdled (prior hurdle awards failed to vest). Independent chair defended in 7/9 DEFA14A. Offsets prior
    positives: NVIDIA warrants at $70 + $73.07 convert clustering. No new insider red flags in FY26 results.'
- name: Catalyst Proximity
  weight: 10
  score: 80
  notes: 'Dense 4-month catalyst window: Horizons 2-4 delivery to Microsoft (Dec quarter), $4B ARR targeted operational by
    Dec 31 2026, mining fully decommissioned by Dec 2026, FY27 capacity contracting (late-stage discussions), revenue recognition
    ramp lands March-2027 quarter'
- name: Thesis Integrity
  weight: 25
  score: 80
  notes: 'FY26 print materially validates the pivot: customer diversification achieved (frontier lab + 6 named non-hyperscaler
    signings), 3-yr contract pricing +125% since Nov (>$20M/MW, ~2yr payback), prepayments 45-55% of GPU capex (directly answers
    the dilution bear), $6.5B GPU financing raised in 3 months, data centers unencumbered. Open risk: $25-30B FY27 capex —
    scale of buildout now exceeds anything in the original thesis.'
- name: Risk Environment
  weight: 10
  score: 60
  notes: ORANGE regime, systematic bucket
valuation:
  bear:
    price: 28
    assumption: BTC sustained <$60K; Sweetwater GPU util <40% through FY2027; AI cloud ASP compression; dilution accelerates
  base:
    price: 67
    assumption: Haircut from $78 (2026-07-16) for July-1 founder RSU grant (~5.4% dilution) + execution overhang (no new contract
      in ~9 months). BTC $80K-$120K; Sweetwater reaches 65-70% GPU util by mid-2027; NVIDIA ramp in H2 FY2027; 0.9-1.0x NTM
      blended revenue
  bull:
    price: 140
    assumption: NVIDIA invests full $2.1B; 5GW ramp accelerates to FY2028; AI cloud becomes dominant segment; BTC >$120K;
      1.5x NTM revenue
position:
  max_pct: null
  target_pct: null
  add_zone: $40–55
  full_position: $35–45
  trim_zone: '> $100'
  exit_trigger: kill condition triggered
  stop_loss: null
  options_strategy: 'NVIDIA deal warrants at $70 and heavy options activity (~$173M premium traded May 7) suggest the market
    is already using options to express this. Consider: sell cash-secured puts at the $50-$55 strike (next 30-60 DTE) to synthetically
    build position at a discount while collecting premium during post-announcement volatility compression; LEAPS call spreads
    ($65/$90 for Dec 2027) to express the base/bull transition with defined risk, given valuation stretch at current levels.
    Avoid short puts below $45 until Sweetwater commissioning timeline is confirmed.'
```

---

## Core Thesis

### What I Believe

IREN is executing a credible pivot from Bitcoin miner to vertically integrated AI cloud infrastructure provider — and the market is still pricing it closer to a crypto play than a hyperscaler-feeder. The company owns its data centers outright (>80% US-based, renewable power), operates with low-cost power economics, and has now secured NVIDIA as both a $3.4B AI cloud customer and a potential $2.1B equity partner via warrants at $70/share. That combination is structurally different from spec-stage neo-clouds.

The insight the market is underweighting: IREN's owned-infrastructure model creates a cost moat that rental-model competitors (CoreWeave, Lambda) cannot easily replicate. When NVIDIA designs DSX AI factories around IREN's sites at 5GW scale, it is effectively certifying IREN's infrastructure stack and locking in long-duration demand at the same time. The warrant structure ($70 strike) also tells you what NVIDIA thinks this stock is worth over a 5-year horizon.

Q3 FY2026 was a deliberate miss — BTC price weakness hit mining revenue while AI cloud was still ramping. The underlying AI cloud business trend (H1 FY2026: +152% YoY total revenue) remains intact. The question is whether the AI cloud segment can scale fast enough at Sweetwater to offset mining volatility. The NVIDIA contract makes that question much easier to answer.

### Why I Believe It (Evidence)

**Moat & competitive position**
1. Owns proprietary data centers and electrical infrastructure; >80% US capacity; renewable energy underpins low power cost. Source: IREN 10-K filed 2025-08-28 → business/chunk0
   > *…data center ownership also allows our business to benefit from more sustainable cash flows and operational flexibility in comparison with operators that rely upon third-party hosting services or short-term land leases…*

2. AI Cloud Services launched 2024; GPU-based cloud compute sold to AI training and inference customers; model is direct ownership of servers. Source: IREN 10-K filed 2025-08-28 → business/chunk28
   > *…AI Cloud Services, launched in 2024, that generates revenue by providing access to cloud-based GPU computing to customers for AI training and inference…*

3. Business model is explicitly diversifying away from pure Bitcoin mining into HPC and AI services to generate more stable, recurring revenue. Source: IREN 10-K filed 2025-08-28 → business/chunk1
   > *…diversifying our revenue sources into HPC and AI services, which includes the provision of AI Cloud Services and potentially Colocation Services…*

**NVIDIA partnership (post-Q3, May 2026)**
4. NVIDIA committed to deploy up to 5 gigawatts of DSX-aligned AI infrastructure across IREN's global data center pipeline — $3.4B AI cloud contract plus warrants for up to 30M shares at $70. Source: NVIDIA Newsroom 2026-05-07, IREN 8-K filed 2026-05-08
   > *…NVIDIA and IREN intend to support deployment of up to 5 gigawatts of NVIDIA DSX-aligned AI infrastructure across IREN's global data center pipeline over time…*

**Financial trajectory**
5. H1 FY2026 total revenue: $425.0M, +152% YoY; dual-segment reporting (AI Cloud Services + Bitcoin Mining) adopted Q2 FY2026. Source: iren-brief.json (derived from 10-Q filed 2026-01-30)

6. Q3 FY2026 revenue: $144.8M (down sequentially from $184.7M in Q2 — driven by lower BTC price, not AI cloud deterioration). Adjusted EBITDA: $59.5M. Cash: $2.6B. Source: IREN 8-K/10-Q filed 2026-05-08

7. GPU fleet ~99,900 units installed or on order (H200, B200, B300, GB300) as of Dec 2025; 46 EH/s hashrate; zero BTC on balance sheet (daily liquidation). Source: IREN 10-Q filed 2026-01-30

**Capital structure risks**
8. ATM Sales Agreement in place; Prepaid Forward Transactions for dilution management; B. Riley committed equity facility. Dilution is structural — manage with position sizing. Source: IREN 10-K filed 2025-08-28 → business/chunk23
   > *…We are party to an At Market Sales Agreement ("Sales Agreement") with B. Riley Securities, Cantor Fitzgerald, Compass Point Research and Trading, Canaccord…*

### What's It Worth (Valuation)

**Primary method**: Revenue multiple (blended AI cloud + mining), anchored to comparable infrastructure builds

| Scenario | Assumptions | Fair Value | Upside/Downside |
|----------|-------------|------------|-----------------|
| Bear | BTC sustained <$60K; Sweetwater GPU util <40% through FY2027; AI cloud ASP compression; dilution accelerates | $28 | -54% |
| Base | BTC $80K-$120K; Sweetwater 65-70% GPU util by mid-2027; NVIDIA ramp H2 FY2027; 0.9-1.0x NTM blended revenue. **Haircut $78 → $67 (2026-07-16) for founder RSU dilution (~5.4%) + execution overhang** | $67 | +93% vs $34.68 |
| Bull | NVIDIA invests full $2.1B; 5GW ramp accelerates to FY2028; AI cloud becomes dominant segment; BTC >$120K; 1.5x NTM revenue | $140 | +130% |

**Probability weights**: Bear 20% · Base 55% · Bull 25%
**Prob-weighted price target**: $70 (haircut from $82, 2026-07-16 — dilution + execution overhang)
**Current price**: $34.68 (2026-07-16)
**Margin of safety**: Base case +93%; prob-weighted +102% (vs ~-19% to bear $28)

### Why Now (Catalyst / Patience Rationale)

The NVIDIA deal is the re-rating event. Prior to May 7, the market was still assigning meaningful probability to "IREN fails to find durable AI cloud customers beyond Microsoft." NVIDIA's $3.4B contract and $70 warrant strike prices that: (a) eliminates customer-concentration tail risk, (b) signals infrastructure quality certification, and (c) provides a 5-year optionality-implied price floor near $70. The Q3 miss creates near-term noise and a better entry than the post-announcement pop would suggest. Sweetwater power commissioning is the next operational milestone to watch — timeline updates in Q4 FY2026 earnings will be the next meaningful data point.

---

## Kill Conditions

| # | Kill Condition | How to Monitor | Last Checked |
|---|---------------|----------------|--------------|
| 1 | NVIDIA terminates or materially reduces the $3.4B AI cloud contract | 8-K filings, earnings call transcripts, NVIDIA statements — FY26: intact, Exemplar Cloud status achieved | 2026-08-28 |
| 2 | BTC price sustained below $50K for 60+ days (mining economics collapse, FCF turns deeply negative) | Daily price (BTC ~$77K). Retire once mining fully decommissioned (planned Dec 2026) | 2026-08-28 |
| 3 | Sweetwater power commissioning delayed >12 months from management-stated timeline | Quarterly earnings commentary, 8-K project updates — FY26: no delay flagged, development progressing | 2026-08-28 |
| 4 | Cash falls below $500M without a committed capital raise in place | Balance sheet each 10-K/10-Q — June 30: $5.9B cash. Watch FY27 $25-30B capex funding gap | 2026-08-28 |
| 5 | GPU utilization at Sweetwater <40% for 2 consecutive quarters after ramp completion | Earnings disclosures, management KPIs — not yet testable (ramp incomplete) | 2026-08-28 |

**Hard rule**: Kill conditions are written when the thesis is fresh and conviction is high. They exist precisely for the moments when conviction wavers and you need an objective framework. Do not weaken kill conditions retroactively.

---

## Bear Case (Steelman) — added 2026-08-28

Short interest ~27% of float. The credible public short theses, ranked, with the FY26-print scorecard against each. Full research pass: 2026-08-05 session (sources: Northwise, MarketMusings, electroneconomics, JPMorgan Underweight note, Otto Analytics, Culper 2024).

| # | Short thesis | Core claim | FY26 print says |
|---|-------------|-----------|-----------------|
| 1 | GPU depreciation > contract economics | Economic life ~3yrs vs 4-6yr accounting life; H100 hourly pricing collapsed ~$5-6 → ~$1; a 2026-economics MW can lose money at EBIT after real depreciation | **Unresolved — the live bear.** Contracted pricing rising (+125% 3-yr since Nov, >$20M/MW) cuts against spot-price collapse, but these are new-build Blackwell contracts; the refresh-cycle test arrives FY28+. Watch depreciation schedule changes in 10-K |
| 2 | Dilution mechanics (~$8B equity per GW) | ~$40-50B all-in per GW; at 80% debt that's ~$8B equity/GW ≈ 50% dilution per GW unless prepayments rise from ~20% to 30-40% | **Directly rebutted on terms**: prepayments now 45-55% of GPU capex; GPU financings fund 90-96%; $6.5B raised in 3 months; data centers unencumbered. **But** FY27 capex $25-30B vs ~$14B secured — the gap keeps this thesis alive at the *scale* level even as unit economics improved |
| 3 | ARR realization gap | Contracted ARR is a marketing exit-rate; GAAP revenue lags enormously ($33.6M/qtr vs $3.1B ARR at Q3) | **Converging but open**: Q4 AI Cloud $70.5M (2.1× QoQ) vs $1B operating ARR. Management's own test: >$4B operational by Dec 31, recognized revenue ramps March qtr. That quarter is the verdict |
| 4 | Concentration + circularity | ~85% of ARR = Microsoft + NVIDIA; NVIDIA capital recirculates into GPU purchases (JPM Underweight) | **Weakened**: new frontier-AI-lab contract + Cohere, Prometheus, Perplexity, Figure AI, Fal AI, Higgsfield AI; deliberate diversification strategy stated on call |
| 5 | Hyperscaler insourcing / TAM compression | As hyperscalers become compute sellers, neocloud TAM shrinks (July 29 selloff catalyst) | **Untested** — demand-side macro claim; 2026 capacity sold out and 2027 in late-stage talks says not yet visible in IREN's book |
| 6 | Execution slippage | GPU delivery/ramp misses (Horizon slips, Prince George); ERCOT batch-study overhang on Sweetwater | **Mostly cleared for FY26**: Horizon 1 delivered and accepted; H2-4 targeted Dec qtr (within window); no Sweetwater delay flagged. Recurs every delivery quarter |
| 7 | Culper 2024 fraud-adjacent claims | "Prius at Monaco GP" — no real HPC capability | **Falsified by events** (Microsoft acceptance, NVIDIA Exemplar Cloud status, liquid-cooled Childress). Only the soft parts aged well: dilution appetite, promotional guidance |

**Synthesis**: the short book is no longer alleging fake assets — it is alleging that the economics don't clear the cost of capital after real depreciation (#1) and that the buildout requires punitive capital (#2). Our base case already haircuts for dilution, but implicitly assumes contracted pricing survives the first hardware refresh. The March-2027 quarter (revenue recognition ramp) and the FY27 funding prints are the two events that will decide #1-#3.

---

## Health Scoring

| Component | Weight | Current Score | Notes |
|-----------|--------|---------------|-------|
| Valuation Safety | 25% | 80 | margin +89% at $35.45 (8/28) vs base $67; prob-weighted $70 = +97%. Caveat: FY27 capex $25-30B implies financing/dilution risk not fully in the haircut |
| Business Health | 20% | 65 | Q4 AI Cloud $70.5M (2.1× QoQ, 51.4% of revenue — first AI > mining quarter); FY26 AI Cloud $128.8M (~8× YoY). Offsets: adj EBITDA $59.5M → $19.2M; GAAP loss $(684)M on $(552.5)M non-cash impairments; Q1 SG&A +$40-50M guided |
| Insider Alignment | 10% | 70 | July-1 founder RSU governance flag stands (19.3M RSUs, ~5.4% dilution, time-based). No new insider red flags in FY26 results |
| Catalyst Proximity | 10% | 80 | Dense window: Horizons 2-4 (Dec qtr), $4B ARR operational by Dec 31, mining decommissioned Dec 2026, FY27 contracting, revenue recognition ramp in March qtr |
| Thesis Integrity | 25% | 80 | FY26 validates demand side: diversification (frontier lab + 6 named signings), pricing +125%, prepayments 45-55% of GPU capex. Open risk: $25-30B FY27 capex scale |
| Risk Environment | 10% | 75 | GREEN regime (2026-08-28), systematic bucket |
| **Overall** | **100%** | **75** | |

### Score → Action Mapping

| Score Range | Action | Description |
|-------------|--------|-------------|
| 0-39 | **EXIT** | Thesis is broken. Close position. |
| 40-54 | **REDUCE** | Thesis weakening. Trim to minimum. |
| 55-74 | **HOLD** | Thesis intact. Maintain position. |
| 75-100 | **ADD** | Thesis strong. Add on dips to fair value. |

**Current action: HOLD, ladder stands** (2026-08-28) — 75/100 sits exactly at the ADD boundary, and price $35.45 is inside the full-position zone ($35-45). Discipline check: the 7/16 add-outright trigger required a *clean* Q4 — this print was operationally strong but not clean (EBITDA compression, $25-30B capex shock, −12.5% market verdict). Per plan, accumulate via the standing GTC down-ladder ($33×2 / $31×2 / $29×2 / $27×2 — first rung 7% below spot) rather than adding outright. Any outright add requires DEPLOYMENT-CHECKLIST.md and user sign-off.

---

## Position Management

### Sizing Rules
- **Max position size**: Per ALLOCATION-POLICY.md limits for systematic bucket
- **Current size**: TBD
- **Target size**: TBD

### Entry/Exit Levels
- **Add zone**: Below $55 (current price $53.13 — IN THE ZONE; await May 14 settle before acting)
- **Full position at**: $45-$55
- **Trim zone**: Above $90 (approaching bull case; re-evaluate thesis freshness)
- **Exit at**: Kill condition trigger OR >$120 with thesis review
- **Stop loss**: N/A — thesis-based exit only

### Options Strategy

NVIDIA deal warrants at $70 and heavy options activity (~$173M premium traded May 7) suggest the market is already using options to express this. Consider:
- **Sell cash-secured puts** at the $50-$55 strike (next 30-60 DTE) to synthetically build position at a discount while collecting premium during post-announcement volatility compression.
- **LEAPS call spreads** ($65/$90 for Dec 2027) to express the base/bull transition with defined risk, given valuation stretch at current levels.
- Avoid short puts below $45 until Sweetwater commissioning timeline is confirmed.

---

## Monitoring Schedule

| Check | Frequency | Tool/Source | Last Run |
|-------|-----------|-------------|----------|
| Price vs levels | Daily | web_search / yfinance | 2026-05-08 |
| Kill conditions | Weekly | varies per condition | 2026-05-08 |
| NVIDIA deal updates | On filing / news | clarion-sec-research 8-K; web_search | 2026-05-08 |
| Sweetwater timeline | Quarterly earnings | clarion-sec-research 10-Q | 2026-05-08 |
| Insider activity (Form 4) | Weekly | clarion-sec-research; web_search | 2026-05-08 |
| Health score update | Monthly | clarion-thesis-monitor | — |
| Thesis review | Quarterly | Re-read thesis; update evidence | — |

---

## History

| Date | Event | Detail |
|------|-------|--------|
| 2026-05-08 | OPENED | Initial thesis written. NVIDIA partnership announced May 7. Stock ~$61. No position yet. |
| 2026-05-08 | ACTION CHANGED | INITIAL → HOLD (Overall 61/100 → HOLD; thesis confirmed, near-term valuation stretched post-pop) |
| 2026-05-11 | CAPITAL EVENT | IREN announces $2B convertible notes offering (later upsized). Stock sells off from $61 → $55. |
| 2026-05-12 | CAPITAL EVENT | Notes priced at $2.6B, 1.00% coupon, conversion price $73.07, capped call cap $110.30. Upsized from $2B (oversubscribed). Settles May 14. Post-close cash ~$5B. Score updated 60 → 65. Price $53.13. Action remains HOLD; price is at add trigger ($55) — await settle before acting. |
| 2026-06-26 | BLUE refresh. NVIDIA DSX Air deploy validation (6/1, 50k Blackwell Ultra); $3.65B IG GPU financing closed; AI rev +839% YoY. Capital concern resolved. Overall 74 -> HOLD. | |
| 2026-07-01 | COMP EVENT | Founder RSU grant: each co-CEO (Dan & Will Roberts) received 9,651,525 RSUs — 19.3M combined, ~5.4% dilution, ~$770M+ at grant. 8-K + S-8 + 7 Form 4s. 4-yr vest, 2-yr post-vest lock to FY2033, no further grants to FY2031, but time-based (not performance-hurdled). Independent chair defended it in 7/9 DEFA14A. Governance flag; proximate trigger of the last leg down. |
| 2026-07-09 | STREET | JPMorgan added IREN to top short ideas; Meta flagged "excess cloud capacity" (customer→competitor risk). Short interest ~19.7%; 9-day losing streak, most-oversold RSI in >1yr. Underlying critique: no major new contract in ~9 months = execution-proof gap. |
| 2026-07-16 | REVIEW / ADD PLAN | Deep re-analysis at $34.68. No kill condition triggered → not a cut. Base haircut $82→$67 (prob-wtd $70) for dilution + overhang. Laddered GTC buy limits set by user: $33×2, $31×2, $29×2, $27×2. If all fill: +8 sh → 13 total ≈ 3.9% NLV, avg add ~$30. Add-outright alt trigger: clean Q4 FY2026 (Sweetwater on-time + first NVIDIA revenue recognition, ~Aug). Action: HOLD, accumulate only on down-ladder. |
| 2026-08-28 | EARNINGS / REVIEW | FY26 results (8-K + 10-K filed 8/27). Q4: revenue $137.2M, AI Cloud $70.5M (51.4% — first quarter AI > mining), GAAP net loss $(684)M incl. $(552.5)M non-cash mining impairments, adj EBITDA $19.2M. $4B contracted ARR / $1B operating; new frontier-AI-lab contract; pricing >$20M/MW; prepayments 45-55% of GPU capex; FY27 capex guided $25-30B. Stock -12.5% to $35.45 next day (89M shares). All 5 kill conditions checked — clear. Health 73→75. Action: HOLD, ladder stands (first rung $33). Bear Case section added. |
| 2026-09-17 | ACTION CHANGED | ADD → HOLD (Overall 74/100 → HOLD) |

---

## Notes

**2026-05-08** — IREN Q3 FY2026 (Mar 2026): revenue $144.8M vs $216.6M estimate; adj EBITDA $59.5M vs $125M estimate. Miss driven by lower BTC average price, not AI cloud deterioration. Day-of announcement, NVIDIA and IREN announced: (1) 5GW DSX infrastructure deployment commitment, (2) $3.4B AI cloud contract, (3) NVIDIA warrants — 30M shares at $70 strike, 5 years. Stock surged up to 23% to ~$73 intraday; pulled back. H.C. Wainwright raised PT to $85 from $80, maintaining Buy. Compass Point reiterated Buy. Market cap ~$18B. The NVIDIA warrants at $70 are the most important signal — they set a 5-year options-implied floor well above current price. Q3 segment breakdown: BTC mining $111.2M, AI cloud $33.6M.

**2026-05-11-12** — **IREN prices $2.6B convertible senior notes (1.00% coupon, due 2033).** Announced May 11, priced and upsized May 12; settles May 14. Key terms: conversion price $73.07/share (32.5% premium to $55.15 close May 11); capped call cap $110.30 (100% premium — no net dilution below $110.30); ~$174.5M of proceeds fund capped calls; ~$2.4B net free proceeds for NVIDIA ramp and working capital. Overallotment option: additional $400M. Post-close cash position ~$5B. Stock sold off from $61 → $53 on the announcement (typical convert overhang + capped call hedging). This selloff is mechanical, not thesis-driven. The $73.07 conversion price clusters with NVIDIA's $70 warrant strike and is just below the $78 base case — institutional buyers are implicitly agreeing with the valuation framework. Bernstein prior PT cut (Apr 27): $125 → $100, explicitly not an AI concern — driven by BTC mining scale-back and dilution. Kill condition #4 (cash < $500M) definitively cleared. Convert overhang should clear post-May 14 settlement.

**Watch for Q4 FY2026 earnings**: Sweetwater commissioning update and first full quarter with NVIDIA contract revenue recognition will be the next critical data points.

**2026-08-28 — FY26 results review (8-K + 10-K filed 2026-08-27; call 8/27 5pm ET — Roberts/Lewis/Draper).**
Source: IREN 8-K filed 2026-08-27 → Ex-99.1 "IREN Reports FY26 Results"; 10-K filed 2026-08-27 (audited); FY26 earnings call.

*Q4 FY26 (June quarter):* Revenue $137.2M (Q3: $144.8M — deliberate decline as mining hardware decommissioned ahead of GPU installs). AI Cloud $70.5M (2.1× QoQ from $33.6M; 51.4% of revenue — AI surpassed mining for the first time); mining $66.7M. GAAP net loss $(684.0)M — $(450.4)M impairments + $(102.1)M FV writedown on mining hardware held for sale = $(552.5)M non-cash (81% of the loss). Adj EBITDA $19.2M (Q3: $59.5M) on employee-cost and platform-investment ramp. *FY26:* Revenue $707.0M (FY25: $501.0M); AI Cloud $128.8M (~8× YoY from $16.4M); net loss $(702.6)M; adj EBITDA $245.7M; FY26 impairments $(638.8)M total. Street reaction split by basis: beat Zacks consensus (rev $120.9M, EPS −$0.50 vs −$0.41 actual adj) but missed higher forecasts; GAAP EPS $(2.04). Stock closed 8/28 at $35.45, −12.5% on 89M shares.

*Balance sheet (June 30):* Cash $5,895.6M + restricted $1,724.0M; total assets $15.8B; debt $7.6B; deferred revenue $1.84B (customer prepayments — cash already in the door); equity $4.19B.

*The forward story (call):* $4B contracted ARR for 2026 capacity, $1B operating (post Microsoft Horizon 1 acceptance, NVIDIA Exemplar Cloud status on GB300 NVL72); Lewis: exited Q4 at $0.5B ARR, >$4B expected operational by end of December quarter, with recognized revenue ramping in the March-2027 quarter. New multi-year contract with an unnamed "leading frontier AI lab"; other signings: Cohere, Prometheus, Perplexity, Figure AI, Fal AI, Higgsfield AI. 3-yr contract pricing +125% since Nov (5-yr +70%); recent 3-yr deals >$20M/MW (IT) ≈ 2-yr payback; active discussions ~$25M/MW. Prepayments on recent contracts 45-55% of GPU capex. GPU financing: $3.6B IG at 6.0% (Microsoft, funds 96% of capex w/ prepayments) + new $2.8B non-IG incl. $2.4B Blue Owl/PIMCO-advised at 9.0% fixed (Mackenzie, 90% of capex). $6.5B GPU financing raised in 3 months; data center portfolio unencumbered. Horizons 2-4 targeted Dec quarter. Delivery targets: 0.3GW (2026) / 0.8GW (2027) cumulative. Mining decommissioned by end of Dec 2026. **FY27 capex guided $25-30B** against ~$14B (cash + committed financing + prepayments) with ~$8B additional GPU financing/prepayments targeted — the funding gap is the single biggest open risk. Q1 FY27 cash SG&A +$40-50M QoQ.

*Read vs thesis:* The print validates the pivot's demand side (diversification, pricing power, prepayment terms) and directly rebuts the dilution bear's central assumption (prepayments were ~20%, bears demanded 30-40% — actuals are 45-55%). What it does not yet prove: GAAP revenue conversion ($1B operating ARR vs $70.5M/qtr recognized — the ARR-gap bear survives until the March quarter) and funding $25-30B capex without punitive dilution. Add-outright trigger from 7/16 ("clean Q4") judged **partially met** — Sweetwater on-time and AI-revenue inflection yes, but EBITDA compression + capex shock = not clean. Ladder stands.
---

## Second-Pass Eval — 2026-05-19

Re-ran `clarion-single-stock-eval` after broadened SEC index (PR #19) brought 12 indexed filings into scope (vs. 3 at original write-up) — 1 10-K (FY25, year-end June 30 2025), 1 10-Q (Sep 2025 quarter, filed May 2026), plus ~10 Form 4 / 6-K accessions.

**Prior thesis state:** status=active · bucket=systematic · health_score=73 · base_case_fv=$82.0 · cost_basis=$55.49
**Current price (yfinance):** $50.46 · 52w range $8.27–$76.87 (extreme volatility, 9× range) · upside to base FV ≈ 62.5% · position −9.1% unrealized
**Regime:** ORANGE (caution)

**Second-pass verdict:** Add
**Change vs prior:** REAFFIRMED (systematic-bucket thesis on BTC-mining → AI compute pivot remains intact; revenue inflection real)

### Moat
IREN's moat is power-contract + data-center scale in Childress, TX, with the BTC-mining-to-AI-compute pivot as the upside option. The indexed sections candidly flag counterparty risk on power delivery: "counterparties may be unable to deliver the required amount of power for various technical, economic or political reasons" ("IREN 10-K filed 2025-08-28 → business/chunk9"). Hashrate competition is acknowledged as systemic risk ("foreign governments may decide to subsidize or in some other way support certain large-scale Bitcoin mining projects, thus adding hashrate" — "IREN 10-K filed 2025-08-28 → business/chunk12"). This is a "moat is the buildout, not the brand" thesis — defensible if execution holds.

### Management
**Dual-class equity / founder control flagged:** "our Co-Founders and Co-Chief Executive Officers have substantial control over our business, and their interests may differ from our interests or those of our other shareholders" ("IREN 10-K filed 2025-08-28 → business/chunk23"). No dividend, none expected ("we do not currently anticipate paying any dividends in the foreseeable future" — "IREN 10-K filed 2025-08-28 → business/chunk24"). Founder concentration is a recurring governance flag — not disqualifying for a systematic-bucket position but should be sized accordingly.

### Financials
**Strong revenue inflection but heavy capex burn.** Bitcoin mining revenue FY25 $484.6M vs FY24 $184.1M ("IREN 10-K filed 2025-08-28 → risk_factors/chunk1") = **2.6× growth YoY**, and FY24 $184.1M vs FY23 $75.5M = 2.4× the year prior. Capital structure: FY24 financing activities raised $782.6M (convertible notes + equity) — funding the buildout. FCF TTM **−$2.31B** vs OCF +$392.5M — capex is ~3× OCF. Operating margin −64.47% (yfinance) reflects depreciation + BTC asset writedown noise. Complex convertible-note derivative bifurcation under IFRS/GAAP (snippet from financial_statements/chunk6) — note for diligence but not a flag.

### Risks
BTC price volatility and mining difficulty are existential ("changing political and geopolitical conditions, including changing international trade policies" — "IREN 10-K filed 2025-08-28 → risk_factors/chunk0"). Capex commitments locked-in regardless of BTC price = operating leverage in both directions. AI-compute pivot success is the upside lever and the unknown. The 10-Q for Sep 2025 quarter (filed 2026-05-08) is now indexed — pulls in latest revenue trend.

### New evidence (since first write-up)
- 10-Q (Sep 2025 quarter, accession 0001140361-26-021285) — most recent quarterly, now indexed for AI-compute revenue commentary check
- 10-K FY25 (0001878848-25-000063) — full BTC mining revenue trajectory captured
- 6 Form 4 accessions (0001878848 filer series) — insider transactions (likely Co-CEOs and other officers); useful for monitoring whether founders are selling into strength
- 4 8-K-ish 6-K filings (0001140361 series) — material events captured

### Recommendation
**Add** at current price for systematic-bucket sizing. Position is −9.1% unrealized which is within normal volatility for a name with 9× annual range. The 2.6× revenue growth and AI-pivot optionality are the bull case; founder-control + capex burn are the recurring risks. Equity vs. T-bills: in systematic bucket, this is a high-variance call where T-bills lose vs. successful execution but win decisively vs. BTC price collapse + AI pivot failure. Existing position sizing is the right answer; do not chase. **Next step:** read the Sep 2025 10-Q for explicit AI-compute revenue breakout — that's the most diagnostic data point for the pivot.