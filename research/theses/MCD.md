# Thesis: MCD — Widest moat in food service at the bottom of its decade valuation band; traffic is the tripwire

---

## Metadata

```yaml
ticker: MCD
company: McDonald's Corporation
bucket: value
status: active
opened: 2026-09-01
last_reviewed: 2026-09-17
health_score: 64
base_case_fair_value: 308.0
cost_basis: 244.12
shares: 4
portfolio_weight: 8.9
kill_conditions:
- id: 1
  trigger: US comparable guest counts negative for 4 consecutive quarters (clock started Q1 2026 — two quarters already negative
    per Q2 2026 10-Q; Q3 2026 print ~early Nov and Q4 print ~early Feb 2027 decide)
  severity: null
  monitor: 10-Q/10-K comparable sales commentary via clarion-sec-research; quarterly earnings 8-K
  last_checked: '2026-09-17'
  status: watch
- id: 2
  trigger: FY2026 operating margin below 44% (management guides mid-to-high 40% range; a print below 44% means the franchised-margin
    engine is cracking)
  severity: null
  monitor: FY2026 10-K / Q4 earnings 8-K, operating margin line
  last_checked: '2026-09-17'
  status: clear
- id: 3
  trigger: No dividend increase declared in any rolling 4-quarter window (breaks the 50-consecutive-year raise streak — a
    capital-allocation regime change)
  severity: null
  monitor: 8-K dividend declarations; yfinance dividendRate vs prior year
  last_checked: '2026-09-17'
  status: clear
- id: 4
  trigger: FY2026 constant-currency Systemwide sales growth below +2% (unit expansion alone should contribute ~2.5%; below
    +2% means comps are negative enough to swamp the unit engine)
  severity: null
  monitor: FY2026 10-K Systemwide sales table, constant-currency column
  last_checked: '2026-09-17'
  status: clear
health_components:
- name: Valuation Safety
  weight: 25
  score: 60
  notes: margin +15.2% at $261.10 vs base $308.00
- name: Business Health
  weight: 20
  score: 70
  notes: FY2025 revenue +4% with operating margin at 46.1% (up from 45.2%) and 84% FCF conversion reflect a healthy franchise
    engine. However, US comparable guest counts turned negative in Q1–Q2 2026, and global comps decelerated sharply to +1.3%
    vs +3.1% prior year. ROIC declining (25.2%→20.3%) due to capex ramp signals near-term margin pressure despite strong leverage
    profile (BBB+/Baa1).
- name: Insider Alignment
  weight: 10
  score: 62
  notes: 'No open-market insider purchases and 2025 STIP/PRSU payouts below target (76.4%/82.2%) reflect performance-based
    comp tied to missed expectations. Strong offset: 50-year dividend streak and $2B buyback program demonstrate capital-return
    alignment. Leadership change (new US president) addresses execution concerns but is too fresh to signal conviction.'
- name: Catalyst Proximity
  weight: 10
  score: 45
  notes: Q3 print ~Nov 2026 is the traffic read; new US president (Anderson) execution; NEXT strategy rollout
- name: Thesis Integrity
  weight: 25
  score: 72
  notes: 'Core moat claims (95% franchised model, real-estate ownership, 90% franchised margin dollars) remain intact and
    well-evidenced from current filings. Kill conditions are sharp and binary (4 consecutive negative US traffic quarters,
    margin <44%, dividend skip, sales <+2% constant-currency). However, two of four quarters in condition #1 already triggered;
    evidence is current (within 1 month) but thesis is under real stress pending Q3/Q4 2026 prints.'
- name: Risk Environment
  weight: 10
  score: 60
  notes: ORANGE regime, value bucket
valuation:
  bear:
    price: 225
    assumption: Traffic never inflects; comps stuck ~1%; EPS stalls ~$12.50; de-rates to 18x (recession-grade multiple for
      a staple)
  base:
    price: 308
    assumption: 22x on 2027E EPS $13.98 (31-analyst consensus); comps recover toward 2.5-3% as NEXT strategy + value scores
      land; ~4.5% unit growth compounds the royalty base
  bull:
    price: 360
    assumption: US traffic inflects positive; loyalty scale (250M target) drives share gains; re-rates to ~25x on ~$14.40
      EPS
position:
  max_pct: 5
  target_pct: 2.5
  add_zone: Below $265 (starter size only)
  full_position: Below $240 (18.6x 2026E, ~3.1% dividend yield)
  trim_zone: Above $330 (25.5x 2026E — back to premium band)
  exit_trigger: $360+ (bull fair value) or kill condition triggered
  stop_loss: null
  options_strategy: N/A — one contract (100 shares ≈ $26K notional) exceeds the entire book. Shares only at current NLV.
```

---

## Core Thesis

### What I Believe

McDonald's is the widest-moat business in food service — a 95%-franchised royalty stream on $139.4 billion of Systemwide sales, backed by real estate the company actually owns (56% of the land, 80% of the buildings in consolidated markets) — and it is trading at the bottom of its decade valuation band because US guest counts have gone negative. The market is pricing a structural traffic problem. The filings describe a cyclical one: a pinched low-income consumer, with the check still growing, international comps positive nearly everywhere, and the unit-growth engine accelerating (2,300 openings in 2025, ~2,600 planned for 2026, 50,000 restaurants targeted by 2028).

The insight is that MCD's earnings algorithm does not require heroic comps. Net unit growth alone contributes ~2.5% to Systemwide sales; franchised margins are 90% of restaurant margin dollars and grow with the royalty base, not with company-store economics. If comps merely stabilize at 2-3%, the model compounds high-single-digit EPS growth with a 2.8% dividend on top. At 18.7x forward earnings — against 23-26x for most of the past decade — you are not paying for the recovery.

This is a starter position, not a table-pound. Traffic is genuinely weak, comps decelerated through H1 2026, and the company just changed both its US president and its entire strategy branding (Accelerating the Arches → NEXT). The kill conditions carry the discipline: four consecutive quarters of negative US traffic, a margin break below 44%, a skipped dividend raise, or Systemwide sales growth failing to clear +2% constant-currency — any of these and the thesis is wrong.

### Why I Believe It (Evidence)

**Moat & competitive position**
1. The business is a franchise royalty machine, not a restaurant operator: 95% of 45,356 restaurants are franchised, and the model is explicitly "designed to generate stable and predictable revenue... largely a function of franchisee sales." Source: MCD 10-K filed 2026-02-24 → revenues discussion.
2. Franchised margins were $13.9B of the $15.4B in total restaurant margins (90%) in FY2025, and franchised revenue grew 5% while company-operated sales fell 1% — the royalty stream grows even when company stores struggle. Source: MCD 10-K filed 2026-02-24 → restaurant margins.
3. Scale advantages are physical and hard to replicate: ~29,000 drive-thrus globally ("the most drive thru locations worldwide"), delivery from ~41,000 restaurants across ~100 markets, loyalty programs in 70 markets targeting 250M 90-day active users by end-2027. Source: MCD 10-K filed 2026-02-24 → strategic direction.
4. The company owns approximately 56% of the land and 80% of the buildings for restaurants in consolidated markets — a real-asset foundation under the brand moat. Source: MCD 10-K filed 2026-02-24 → capital expenditures.
5. Brand standards are the moat's enforcement mechanism: adherence to "McDonald's Global Brand Standards... is of fundamental importance to overall performance and to protecting the McDonald's brand." Source: MCD 10-Q filed 2025-11-05 → mdna/chunk0.

**Management & capital allocation**
6. Capital allocation philosophy is explicit and ordered: "(i) invest in opportunities to grow the business and drive strong returns... (ii) prioritize our dividend and (iii) repurchase shares with remaining free cash flow over time." Source: MCD 10-K filed 2026-02-24 → strategic direction (reaffirmed under NEXT, MCD 10-Q filed 2026-08-07 → mdna).
7. Fifty consecutive years of dividend increases; the Q4 2025 raise of 5% brings the annual rate to $7.44. FY2025 returned $7.1B to shareholders ($5.1B dividends + $2.0B buybacks). Source: MCD 10-K filed 2026-02-24 → share repurchases and dividends.
8. Pay-for-performance is real, not cosmetic: 2025 STIP paid out at 76.4% and PRSUs vested at 82.2% (EPS growth and relative TSR below target), with the proxy stating plainly that 2025 "did not meet our expectations." Source: MCD DEF 14A filed 2026-04-07 → compensation discussion.
9. Management is responding to US weakness with leadership change, not denial: Joe Erlinger (President, McDonald's USA) departed August 4, 2026, replaced by Skye Anderson, a 26-year company veteran and former COO of McDonald's USA. Source: MCD 8-K filed 2026-08-04 (period 2026-08-03) → Item 5.02.

**Financial trends**
10. FY2025: revenues $26,885M (+4%), operating income $12,393M (+6%), operating margin 46.1% (up from 45.2%), diluted EPS $11.95 (+5%), operating cash flow $10.6B (+12%), free cash flow $7.2B at an 84% conversion rate. Source: MCD 10-K filed 2026-02-24 → 2025 financial performance.
11. Growth is decelerating in 2026: global comps +1.3% in Q2 (vs +3.1% FY2025); US comps +0.8% "primarily driven by positive check growth... partly offset by negative comparable guest counts"; China and France comps negative. Source: MCD 10-Q filed 2026-08-07 → mdna. This is the thesis's central tension — priced in at 18.7x forward, but real.
12. ROIC is declining by design: 25.2% (2023) → 21.8% (2024) → 20.3% (2025) as capex ramps 21% to $3.4B, guided to $3.7-3.9B in 2026 plus $300-500M more in 2027 for unit growth. The bet is that new-unit returns justify the compression. Source: MCD 10-K filed 2026-02-24 → financial position; outlook.
13. Balance sheet is leveraged but termed out: $40.0B debt, 97% fixed-rate at a 4.0% weighted average, rated BBB+/Baa1, cash-from-operations covering 26% of total debt annually. Source: MCD 10-K filed 2026-02-24 → financing and market risk.

**Risk factors**
14. The 10-K names GLP-1 weight-loss drugs as a live consumer-behavior risk: "health, environmental and other scientific studies and practices (such as changes to dietary guidelines or use of weight-loss medications)... may... alter consumer behavior in ways that affect the IEO segment." Source: MCD 10-K filed 2026-02-24 → risk factors (strategy and brand).
15. Geopolitical exposure is explicit: governmental actions and hostilities "may have a broader impact on... anti-American sentiment, consumer demand and the ability of us and our franchisees to operate in certain geographic areas." Source: MCD 10-K filed 2026-02-24 → risk factors (operations).
16. The franchise model concentrates dependency: "revenues we realize from franchised restaurants are largely dependent on the ability of our franchisees to grow their sales... If franchisee sales trends worsen... our financial results could be negatively affected, which may be material." Source: MCD 10-K filed 2026-02-24 → risk factors (operations).

### What's It Worth (Valuation)

**Primary method**: P/E multiples on consensus forward EPS, cross-checked against the decade band and dividend yield history.

| Scenario | Assumptions | Fair Value | Upside/Downside |
|----------|------------|------------|-----------------|
| Bear | Traffic never inflects, comps ~1%, EPS stalls ~$12.50, 18x recession-grade multiple | $225 | −13.8% |
| Base | 22x × 2027E EPS $13.98 (consensus, 33 analysts); comps recover to 2.5-3%; ~4.5% unit growth | $308 | +18.0% |
| Bull | Traffic inflects, loyalty share gains, 25x × ~$14.40 | $360 | +37.9% |

**Current price**: $261.08 as of 2026-09-01 (near 52-week low of $259.85; −22.5% from all-time high)
**Margin of safety**: +18.0% to base case, plus a 2.82% dividend yield (vs 2.24% five-year average — MCD rarely yields this much)
**Hurdle check**: GREEN regime hurdle = 3.77% (^IRX) + 4.0% = 7.77%. Base case ≈ +18% price + ~4% cumulative dividends over ~18 months ≈ 13-14%/yr — clears the hurdle ~1.7x. Versus T-bills at 3.77%: the equity case wins in base and bull, loses only in bear.

### Why Now (Catalyst / Patience Rationale)

The stock sits at its 52-week low with the forward multiple at the bottom of its decade band — entry price does the heavy lifting. Three dated catalysts: (1) the Q3 2026 print (~early November) gives the first read on whether US traffic responds to the summer value pushes and the new US leadership; (2) the NEXT strategy's first full-quarter execution under Skye Anderson; (3) the Q4 dividend declaration (~October), which should extend the streak to a 51st year and confirm the capital-return cadence. If none of these move the stock, patience is paid at 2.8% while the unit engine adds ~2.5% to the royalty base annually. Kill condition #1 has a hard clock: the Q4 2026 print (~Feb 2027) decides whether the traffic thesis survives.

---

## Kill Conditions

| # | Kill Condition | How to Monitor | Last Checked |
|---|---------------|----------------|--------------|
| 1 | US comparable guest counts negative for 4 consecutive quarters (Q1+Q2 2026 already negative — Q3 and Q4 2026 prints decide) | clarion-sec-research 10-Q/10-K comps commentary; earnings 8-K | 2026-09-01 |
| 2 | FY2026 operating margin < 44% (guidance is mid-to-high 40s) | FY2026 10-K / Q4 earnings 8-K | 2026-09-01 |
| 3 | No dividend increase declared in any rolling 4-quarter window (50-year streak break) | 8-K dividend declarations; yfinance dividendRate | 2026-09-01 |
| 4 | FY2026 constant-currency Systemwide sales growth < +2% (unit engine swamped by negative comps) | FY2026 10-K Systemwide sales table | 2026-09-01 |

**Hard rule**: Kill conditions are written when the thesis is fresh and conviction is high. They exist precisely for the moments when conviction wavers and you need an objective framework. Do not weaken kill conditions retroactively.

---

## Health Scoring

| Component | Weight | Current Score | Notes |
|-----------|--------|---------------|-------|
| Valuation Safety | 25% | 78 | +18% margin to base; bottom of decade multiple band; yield 2.82% vs 2.24% 5y avg |
| Business Health | 20% | 68 | 46.1% op margin, ROIC 20.3%, 84% FCF conversion — against negative US traffic |
| Insider Alignment | 10% | 50 | Routine Form 4s only; no open-market buys; no red flags |
| Catalyst Proximity | 10% | 45 | Q3 print ~Nov; new US president; Q4 dividend declaration |
| Thesis Integrity | 25% | 72 | Moat intact; unit engine working; traffic is the open question |
| Risk Environment | 10% | 85 | GREEN regime; beta 0.42; value bucket |
| **Overall** | **100%** | **69** | HOLD band — consistent with starter-size entry, add lower |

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
- **Max position size**: 5% of portfolio (ALLOCATION-POLICY single-equity limit)
- **Current size**: 0% (no position yet)
- **Target size**: 2.5% starter (1 share ≈ $261 on ~$10.5K NLV), scale to 5% only at full-position price

### Entry/Exit Levels
- **Add zone**: Below $265 (starter size only)
- **Full position at**: $240 or below (18.6x 2026E EPS, ~3.1% dividend yield)
- **Trim zone**: Above $330 (25.5x 2026E — premium band restored)
- **Exit at**: $360+ (bull fair value) or kill condition triggered
- **Stop loss**: N/A — thesis-based exit only

### Options Strategy (if applicable)

N/A. One MCD contract controls ~$26K notional — 2.5x the entire book. Shares only at current NLV.

---

## Monitoring Schedule

| Check | Frequency | Tool/Source | Last Run |
|-------|-----------|-------------|----------|
| Price vs levels | Daily | yfinance via EquityStore | 2026-09-01 |
| Kill conditions | Weekly | varies per condition | 2026-09-01 |
| Filing changes | On filing | clarion-sec-research | 2026-09-01 |
| Insider activity | Weekly | WebSearch (Form 4) | 2026-09-01 |
| Health score update | Monthly | clarion-thesis-monitor | |
| Thesis review | Quarterly | Re-read thesis, update evidence | 2026-09-01 |

---

## History

| Date | Event | Detail |
|------|-------|--------|
| 2026-09-01 | OPENED | Thesis written after full SEC + Buffett-lens eval. Verdict: Add (starter). Price $261.08, near 52w low. GREEN regime, hurdle 7.77%. No position yet — starter of 1 share recommended within add zone (<$265). |
| 2026-09-01 | FILLED | Starter filled: 1 share @ $261.39 (~2.5% of NLV $10,567). Within add zone (<$265), deployment-checklist compliant. Full position adds only below $240. |
| 2026-09-21 | FILLED | +1 share @ $247.52 (2 shares). Above the $240 full-position line while the thesis allowed starter size only — not checklist-compliant. Recorded 2026-10-10 from the TastyTrade ledger (order 508008312). |
| 2026-09-25 | FILLED | +1 share @ $236.62 (3 shares). Price inside the full-position zone (<$240), but position ~6.6% of NLV, over the 5% max_pct. Recorded 2026-10-10 (order 509474509). |
| 2026-10-07 | FILLED | +1 share @ $230.95 (4 shares, avg cost $244.12). Inside the price zone; position ~8.9% of NLV ($940.92 at $235.23 vs NLV $10,630.54 on 2026-10-09), ~1.8x the 5% max_pct. Recorded 2026-10-10 (order 512693080). Size breach disclosed in the 2026 letter Q3 close-out; no trim rule decided yet. |

---

## Notes

2026-09-01 — Strategy transition noted: Q2 2026 10-Q introduces "NEXT Strategy" (Menu/Consumer/Restaurant/People > NEXT) replacing "Accelerating the Arches"; same capital-allocation philosophy retained verbatim. 50K-unit target language moved from "end of 2027" (FY2025 10-K) to "in 2028" (Q2 2026 10-Q) — a quiet slip worth remembering when management touts development pace. Indexer note: MCD's 10-K narrative sections (business/risk_factors/MD&A) hit issue #80 (incorporation-by-reference layout) — narrative evidence above was read directly from the raw filing HTML on disk, not the section index. 10-Qs indexed clean.
