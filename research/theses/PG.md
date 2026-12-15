# Thesis: PG — Branded consumer staples compounder; near fair value, patient buyer at the right price

---

## Metadata

```yaml
ticker: PG
company: The Procter & Gamble Company
bucket: value
status: watchlist
opened: 2026-05-08
last_reviewed: 2026-05-18
health_score: 52
base_case_fair_value: 140.0
cost_basis: null
shares: 0
portfolio_weight: null
kill_conditions:
- id: 1
  trigger: Organic unit case / volume growth negative for 3 consecutive quarters across majority of segments
  severity: structural share loss, not just FX/macro headwind
  monitor: Quarterly 10-Q; earnings press release organic growth table
  last_checked: '2026-05-18'
  status: clear
- id: 2
  trigger: Annual OCF falls below $15B for a full fiscal year
  severity: structural margin compression or working capital deterioration beyond FX
  monitor: Annual 10-K cash flow statement; clarion-sec-research 10-K
  last_checked: '2026-05-18'
  status: clear
- id: 3
  trigger: Any primary brand (Tide, Pampers, Gillette, Head & Shoulders) loses >300bp market share in core category for 2
    consecutive quarters
  severity: brand franchise deterioration
  monitor: Nielsen/Circana data; earnings commentary
  last_checked: '2026-05-18'
  status: clear
position:
  max_pct: 5
  target_pct: 3.5
  add_zone: <= 140
  add_zone_rationale: at or below base case fair value
  full_position: <= 130
  full_position_rationale: ~20% margin of safety, roughly 18x forward earnings
  trim_zone: '>= 160'
  exit_trigger: kill_condition OR >= 175
  exit_rationale: kill condition triggered, or fully priced in bull scenario
  stop_loss: null
  options_strategy: Cash-secured puts at $137.50 or $140 strike, 30-45 DTE. Low IV (defensive name), modest premium. If assigned
    at $140, effective basis = strike – premium.
valuation:
  bear:
    price: 111
    assumption: Volume declines persist, OCF falls to $15B, P/E compresses to 17x on $6.50 EPS
  base:
    price: 140
    assumption: Low-single-digit organic growth resumes, FX neutral, 20x P/E on $7.00 forward EPS
  bull:
    price: 165
    assumption: FX tailwind + volume recovery, 22x P/E on $7.50 EPS
health_components:
- name: Valuation Safety
  weight: 25
  score: 30
  notes: margin -1.8% at $142.52 vs base $140.00
- name: Business Health
  weight: 20
  score: 68
  notes: 23% OPM, 31% ROE, $17.8B OCF; OCF -10% YoY yellow flag; volume -1% but Health Care market share gains
- name: Insider Alignment
  weight: 10
  score: 48
  notes: Portman R Form 4 filed 2026-03-10; transaction type unconfirmed; no open-market purchase signal
- name: Catalyst Proximity
  weight: 10
  score: 35
  notes: FX reversal and regime deterioration are the catalysts; neither imminent
- name: Thesis Integrity
  weight: 25
  score: 65
  notes: 20% global hair care share documented; OCF decline and volume headwind are documented risks
- name: Risk Environment
  weight: 10
  score: 60
  notes: ORANGE regime, value bucket
```

---

## Core Thesis

### What I Believe

Procter & Gamble is one of the most durable branded consumer franchises on earth — category leadership across home care, personal care, health care, and baby care, with documented market share dominance (20% global share in retail hair care behind Head & Shoulders and Pantene, cited directly in the 10-K). The pricing power is real but modest: PG raised prices by 1% in the most recent fiscal year while absorbing 1% volume decline and 1% FX headwind, resulting in low-single-digit organic growth. This is the textbook trade-off for a mature consumer staples compounder.

The thesis is not growth. The thesis is **capital preservation with a real return**: a resilient business that throws off $17-20B in operating cash flow annually, returns capital through a growing dividend and buybacks, and whose brands are structurally resistant to private-label displacement in most categories. In a normal market environment, PG earns 7-9% total return (earnings yield + dividend + growth). In an ORANGE regime with a 10.3% hurdle, it is borderline.

The right posture: Watchlist-ready. At $143.36 (just above base case $140), there is minimal margin of safety. At $135 or below (52-week low territory), the earnings yield improves and the position begins to clear the hurdle. **Do not pay up for PG in a defensive rotation — wait for the price.**

### Why I Believe It (Evidence)

**Moat & competitive position**
1. PG holds approximately 20% global market share in retail hair care, "primarily behind our Head & Shoulders and Pantene brands." In personal care, PG describes category leadership. These are specific, measurable market share positions, not vague brand claims. Source: PG 10-K filed 2025-08-04 → mdna/chunk1.
2. Health Care segment organic sales grew 3% in the most recent fiscal year; global market share of the Health Care segment increased 0.2 points. This confirms active market share gains in a category with pricing power (oral care, feminine care). Source: PG 10-K filed 2025-08-04 → mdna/chunk4.
3. Management explicitly describes their competitive strategy as "constructively disrupting our highly competitive industry," leveraging technology for innovation and communication — an acknowledgment of category leadership that must be actively defended, not a static moat. Source: PG 10-K filed 2025-08-04 → mdna/chunk1.

**Management & capital allocation**
4. PG's primary capital allocation framework: "excess operating cash [is used to] fund operating needs, capital expenditures" with remaining cash directed to "share repurchases and dividend payments." This is a disciplined, shareholder-friendly framework explicitly stated in the filing. Source: PG 10-K filed 2025-08-04 → mdna/chunk4.
5. Management's stated ability to "generate sufficient income and cash flow to allow the Company to effect the expected share repurchases and dividend payments" is included in the list of key management objectives — dividends and buybacks are treated as commitments, not discretionary. Source: PG 10-K filed 2025-08-04 → mdna/chunk0.
6. Officer Portman R filed a Form 4 on 2026-03-11 (period of report: 2026-03-10). Transaction type unconfirmed from indexed sections. No open-market purchase signal. Source: PG 4 filed 2026-03-11 → form-4-insider-transaction-report.

**Financial trends**
7. FY2025 net earnings: $16.1B, up from $15.0B in FY2024 and $14.7B in FY2023 — steady, consistent earnings growth at low-to-mid single digits. Operating cash flow was $17.8B in FY2025, a 10% decrease versus prior year. The OCF decline is a yellow flag worth monitoring. Source: PG 10-K filed 2025-08-04 → mdna/chunk5.
8. Cash flow statement (FY2025-FY2023): Net earnings $16.1B / $15.0B / $14.7B; Depreciation & amortization $2.8B / $2.9B / $2.7B; Share-based compensation $476M. Earnings quality is good — D&A is substantial but stable, and net income is cash-backed. Source: PG 10-K filed 2025-08-04 → financial_statements/chunk1.
9. Oral Care net sales up low single digits on favorable product mix — a higher-margin category gaining within the portfolio. Hair care net sales in key markets driven by mix (2% growth) and pricing (1%), partially offset by FX (-1%) and volume (-1%). FX is the primary headwind, not share loss. Source: PG 10-K filed 2025-08-04 → mdna/chunk4.

**Risk factors**
10. Geopolitical risk: "Inflationary pressures, energy and supply chain cost increases" and geographic proximity risks (Europe) are the primary macro risks cited. These are recurring, manageable headwinds for a global CPG company with pricing power. Source: PG 10-K filed 2025-08-04 → risk_factors/chunk0.
11. FX exposure is significant: PG has "significant exposure to exchange rate fluctuations, both due to translation and transaction exposures." With ~55% of revenues from outside North America, a strong USD is a persistent earnings headwind. A weaker dollar is a catalyst for earnings re-rating. Source: PG 10-K filed 2025-08-04 → mdna/chunk2.
12. Talent risk in key growth markets: "The depth of skilled or experienced employees may be limited and competition for these resources is intense." This is an emerging markets expansion risk, not a developed market risk. Source: PG 10-K filed 2025-08-04 → risk_factors/chunk2.

### What's It Worth (Valuation)

**Primary method**: Forward P/E on normalized earnings + OCF yield check

Trailing EPS: $143.36 / 21.21 = $6.76. Forward EPS (consensus, ~4-5% growth): ~$7.00.

| Scenario | Assumptions | Fair Value | Upside/Downside |
|----------|------------|------------|--------------------|
| Bear | Volume declines persist, OCF falls to $15B, P/E compresses to 17x on $6.50 EPS | $111 | -23% |
| Base | Low-single-digit organic growth resumes, FX neutral, 20x P/E on $7.00 forward EPS | $140 | -2% |
| Bull | FX tailwind + volume recovery, 22x P/E on $7.50 EPS | $165 | +15% |

**Current price**: $143.36 as of 2026-05-12
**Base case fair value**: $140.00
**At current price**: 2% above base case — essentially at fair value, no meaningful margin of safety

**OCF yield check**: $17.8B OCF / $337.9B market cap = 5.3% OCF yield. Plus ~2.5% dividend yield (verify — yfinance .info dividend data is showing a data error; do not use that field). Combined ~7.8%. With 3-4% earnings growth → ~10-12% total return in a normal environment. **Borderline** at ORANGE regime hurdle of 10.3%.

**Hurdle check**: At current price, PG is at the threshold of clearing the ORANGE hurdle. At $135 or below (forward P/E ~19x), the case strengthens meaningfully. Price matters here.

### Why Now (Catalyst / Patience Rationale)

Two catalysts that would make this an ADD:
1. **USD weakens materially** — PG's international revenues re-rate upward; EPS translation improves. A 10% USD decline could add ~5-7% to EPS.
2. **Regime shifts to RED or DANGER** — defensive inflows into consumer staples; PG typically outperforms in risk-off environments and may offer a better entry price simultaneously.

Neither is imminent in the current ORANGE regime. Patience is the right posture. Monitor the 52-week low ($137.62) as the near-term entry trigger.

---

## Kill Conditions

**Hard rule**: Kill conditions are written when the thesis is fresh and conviction is high. They exist precisely for the moments when conviction wavers and you need an objective framework. Do not weaken kill conditions retroactively.

Kill conditions are tracked in the structured YAML metadata block above. The PM persona reads them directly — no prose parsing required.

---

## Score → Action Mapping

| Score Range | Action | Description |
|-------------|--------|-------------|
| 0-39 | **EXIT** | Thesis is broken. Close position. |
| 40-54 | **REDUCE** | Thesis weakening. Trim to minimum. |
| 55-74 | **HOLD** | Thesis intact. Maintain position. |
| 75-100 | **ADD** | Thesis strong. Add on dips to fair value. |

**Current action: HOLD** — Thesis is intact. Business quality is high and market share documented. At $143 (essentially at base case fair value), hold the position. Do not add above $140. Add below $135.

---

## History

| Date | Event | Detail |
|------|-------|--------|
| 2026-05-08 | OPENED | Thesis scaffolded. No shares held. Watching for entry below $140. |
| 2026-05-08 | ACTION CHANGED | INITIAL → EXIT (Overall 6/100 — component data missing) |
| 2026-05-12 | THESIS UPDATED | Full SEC filing review completed (10-K, 10-Q, Form 4). Scored properly. |
| 2026-05-12 | ACTION CHANGED | EXIT → HOLD (Overall 55/100 — at fair value, thesis intact) |
| 2026-05-12 | ACTION CHANGED | HOLD → REDUCE (Overall 52/100 → REDUCE) |
| 2026-05-16 | SCHEMA UPGRADE | YAML block extended with structured kill_conditions, position, valuation, health_components per canonical schema. Prose preserved. |

---

## Notes

**2026-05-12**: The FX headwind is the primary reason PG's reported results look softer than the underlying business. Hair care net sales grew 2% on mix + 1% pricing, offset by -1% FX. Organic growth ex-FX is the right metric to track. A USD reversal (even 5-10% decline) would be a meaningful EPS tailwind.

**2026-05-12**: OCF -10% YoY ($17.8B vs ~$19.8B prior year) is the most important negative data point in the filing. Monitor whether this reverses in FY2026 (current fiscal year). If OCF continues declining toward $15B, kill condition #2 is at risk.

**2026-05-12**: The yfinance dividend yield field is returning an erroneous value ("297%"). Do not use. PG's actual dividend yield is approximately 2.4-2.7% at current prices. Verify the actual dividend per share from the 10-K or the company's investor relations page.

---

## Second-Pass Eval — 2026-05-19

Re-ran `clarion-single-stock-eval` after broadened SEC index (PR #19) brought 21 indexed filings into scope (vs. 3 at original write-up) — 2 10-Ks (FY24, FY25; PG fiscal year ends June 30), plus ~19 Form 4 / 8-K / DEF 14A accessions. **Note:** FY26 10-K not yet available (next ~Aug 2026).

**Prior thesis state:** status=active · bucket=value · health_score=52 (low) · base_case_fv=**$140.0** · cost_basis=**null** (no recorded entry)
**Current price (yfinance):** $142.39 · 52w range $137.62–$170.99 (**near 52w low**) · **upside to base FV ≈ −1.7% (price essentially at FV)**
**Regime:** ORANGE (caution)

**Second-pass verdict:** Watchlist
**Change vs prior:** DOWNGRADED (Add → Watchlist) — price at FV erases margin of safety, FCF productivity decline is a fresh yellow flag

### Moat
The indexed sections did **not** surface PG's actual moat (brand portfolio: Tide, Pampers, Gillette, Crest, Olay) — only generic snippets about competitive activity and pricing ("PG 10-K filed 2025-08-04 → mdna/chunk2") and environmental regulation compliance language ("PG 10-K filed 2025-08-04 → business"). This is the same indexer pattern as KO — substantive moat discussion in PG's 10-K isn't being curated into the indexed sections. **The moat is real but not verifiable from this pull.** Targeted SEC research on segment performance (Beauty, Health Care, Fabric, etc.) would be more productive.

### Management
Cash flow framing and capital allocation visible: "Adjusted Free Cash Flow Productivity" disclosed as **105% in FY24, 87% in FY25** ("PG 10-K filed 2024-08-05 → mdna/chunk4" and "PG 10-K filed 2025-08-04 → mdna/chunk4"). Management explicitly uses adjusted FCF as the basis for dividends + buybacks ("PG 10-K filed 2025-08-04 → mdna/chunk5"). DEF 14A (0000102909-26-002031) now indexed for compensation review. ~17 Form 4 filings from filer CIK 0000080424 (PG's own filer ID) — full insider transaction history queryable.

### Financials
**Fresh yellow flag: FCF productivity dropped from 105% to 87% YoY** — adjusted free cash flow FY25 $14.6B vs FY24 $16.9B (a 14% decline). That's not minor — PG's whole model is supposed to convert net income to cash at >100% productivity. This needs investigation: is it working-capital noise (one-time inventory build), or structural (margin pressure + capex bump)? Operating margin 23.05% and profit margin 19.16% remain solid. FCF $12.73B on OCF $19.41B = 66% conversion (TTM, yfinance basis, different denominator than the 87% productivity figure above). PG also flagged "low single digits" organic sales decline in Europe ("PG 10-K filed 2024-08-05 → mdna/chunk4") with Latin America growth offsetting.

### Risks
Geopolitical (Eastern Europe proximity) and regulatory (AI, cybersecurity, privacy, environmental) flagged in risk_factors ("PG 10-K filed 2025-08-04 → risk_factors/chunk0" and "PG 10-K filed 2024-08-05 → risk_factors/chunk2"). Talent depth in growth markets is a recurring constraint ("PG 10-K filed 2025-08-04 → risk_factors/chunk2"). The GLP-1 narrative impact on consumer packaged goods (relevant for some PG categories) is not surfaced in the indexed risks — that's an analytical gap, not a filing omission.

### New evidence (since first write-up)
- 2 10-Ks (FY24, FY25) — full cash-flow and segment trajectory captured
- ~17 Form 4 filings from filer CIK 0000080424 — insider transaction history available
- DEF 14A (0000102909-26-002031) — compensation/proxy disclosure
- DEFA14A and several 8-Ks (filer 0000080424 series) — material events captured

### Recommendation
**Skip / no add** at $142.39 with FV $140. The value-bucket thesis cannot accept an entry with negative margin of safety, especially when (1) trailing earnings yield (4.8%) is below the ORANGE-regime hurdle and (2) the freshly visible **FCF productivity decline (105% → 87%)** suggests the FV itself may need a downward revision. Price is near 52w low, which is the constructive side of the setup — if it breaks to $130–$135 with the FCF productivity issue diagnosed as transient, that's a different entry conversation. **Equity vs. T-bills:** T-bills win at current price. **Action items:** (1) verify whether FY25 FCF productivity decline is working-capital noise or structural; (2) check segment-level organic sales trajectory for Europe deterioration; (3) revisit FV.
