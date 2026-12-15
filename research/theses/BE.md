# Thesis: BE — Short: $65.5B of market cap on a revenue line the company is buying with its own stock

---

## Metadata

```yaml
ticker: BE
company: Bloom Energy Corporation
bucket: short
status: watchlist
opened: '2026-05-17'
rewritten: '2026-08-20'
last_reviewed: '2026-08-20'
health_score: 56
cost_basis:
  shares: 0
  price: null
  date: null
base_case_fair_value: 129.0
kill_conditions:
- id: 1
  trigger: Two consecutive quarters with related-party revenue below 10% of total AND
    contract assets flat-to-down sequentially — the revenue-quality spine of the thesis
    is falsified
  severity: null
  monitor: Quarterly 10-Q Note 11 (Related Party) + balance sheet contract assets,
    via clarion-sec-research
  last_checked: '2026-08-20'
  status: clear
- id: 2
  trigger: Customer Consideration Asset stops growing and amortizes down with no new
    equity issued to customers — paying for revenue with stock was a one-off, not a
    model
  severity: null
  monitor: Quarterly 10-Q Note 3 (Revenue Recognition); APIC roll-forward
  last_checked: '2026-08-20'
  status: clear
- id: 3
  trigger: Bloom discloses purchased scandium intensity below ~13.5 t/GW, OR announces
    a non-Chinese offtake specifying tons/yr, price/kg and first-delivery date — the
    supply tail-risk leg is dead
  severity: null
  monitor: 8-K, 10-Q, earnings calls; Crossroads/Hunterbrook follow-ups
  last_checked: '2026-08-20'
  status: clear
- id: 4
  trigger: Price closes above $320 — the July 2026 high is reclaimed and the sequence
    of lower highs is broken; stop-loss
  severity: null
  monitor: yfinance daily via clarion-thesis-monitor
  last_checked: '2026-08-20'
  status: clear
- id: 5
  trigger: Sustained operating margin at or above 20% for two quarters with revenue
    annualizing above $8B — the ramp is real and the base case must move up
  severity: null
  monitor: Quarterly 10-Q via clarion-sec-research
  last_checked: '2026-08-20'
  status: clear
- id: 6
  trigger: Regime shifts GREEN with SPY at new highs — macro tailwind for shorts gone
  severity: null
  monitor: clarion-regime-check
  last_checked: '2026-08-20'
  status: clear
health_components:
- name: Valuation Safety
  weight: 25
  score: 20
  notes: margin -36.3% at $202.48 vs base $129 (long-convention scoring; the gap IS
    the short). Bear case $65 implies -68%.
- name: Business Health
  weight: 20
  score: 70
  notes: 'Q2 2026 revenue $1,065.4M +165% YoY, operating margin 17.1% vs -0.9% a year
    prior, net income $196.3M. Genuinely inflected — this is the risk to the short.
    Marked down from PLTR-style 95 because revenue quality is impaired: ~50% of Q1
    was related-party, $311M of stock went to a customer''s customer, contract assets
    +78% in six months.'
- name: Insider Alignment
  weight: 10
  score: 25
  notes: $15.6M of verified open-market insider sales in August 2026 alone (Form 4
    code S) across two directors and two officers at $205.58-$250.00. Insiders hold
    5.64%. Diluted 323.3M vs basic 287.3M = 12.5% overhang.
- name: Catalyst Proximity
  weight: 10
  score: 75
  notes: Nov 10 2026 suspended 0.1% extraterritorial export-control layer resumes;
    Q3 print tests related-party and contract-asset trends; Nevins lead-plaintiff deadline
    2026-09-28.
- name: Thesis Integrity
  weight: 25
  score: 80
  notes: Spine is certified, quantified and requires no contested inference. Scandium
    is carried as optional tail risk, not load-bearing. Weakness is timing, not evidence.
- name: Risk Environment
  weight: 10
  score: 65
  notes: ORANGE regime — short bucket permitted. Beta 3.83, realized vol 131%, ATR
    10.3% of price. Sizing must be defined-risk.
valuation:
  bear:
    price: 65
    assumption: Scandium binds — base supply path at 30 t/GW caps the build at ~2.2
      GW in 2030 ($8.4B revenue), 20% mature operating margin, 9.5% WACC
  base:
    price: 129
    assumption: Full 5-6 GW ramp achieved with ZERO scandium constraint, 20% mature
      operating margin, 9.5% WACC. Requires winning no contested argument.
  bull:
    price: 173
    assumption: Same full ramp discounted at 8% WACC — the most generous defensible
      rate. Still 15% below the current price.
position:
  max_pct: 3
  target_pct: 1.9
  add_zone: $240-280 (short into strength), OR a confirmed close below $186 (200DMA).
    No entry between $186 and $240.
  full_position: Above $280
  trim_zone: Below $130 (cover into weakness)
  exit_trigger: $129 base reached, or any kill condition
  stop_loss: $320 close (July 2026 high reclaimed)
  notes: 'No position. Max loss cap $315 (3% of NLV $10,505.63). CONSTRAINT ON RECORD:
    at 2026-08-20 chain pricing no defined-risk options structure fits the $315 cap
    — the cheapest coherent spread costs $1,438. The only compliant expression today
    is 1 share short (1.93% of NLV).'
  entry: null
  target: 129
```

---

## Core Thesis

### What I Believe

Bloom Energy's business genuinely inflected. Q2 2026 revenue was $1,065.4M, up 165% year over year; operating margin went from −0.9% to 17.1% in four quarters; net income was $196.3M. Any short thesis that ignores that is not worth reading, and the two published short reports on this name both ignore it.

The short is not that Bloom is a bad business. It is that **$65.5B of diluted market cap sits on a revenue line the company is partially buying with its own stock, selling to entities it co-owns, and booking ahead of billing** — and that even if all of that is fine and the full five-gigawatt buildout happens exactly as management describes, the arithmetic still does not reach the current price.

Three facts from the Q2 2026 10-Q carry the thesis, all certified, all quantified, none requiring a contested inference. Bloom recorded $311.0M to Additional Paid-in Capital as share-based consideration payable to *a customer's customer* under the Oracle arrangement, capitalizing $306.5M as an asset that was $0 in December and that amortizes **as a reduction of revenue** — roughly $289M of scheduled future revenue reduction already on the books. Related-party revenue was $376.1M for the six months, of which only $2.8M landed in Q2 — meaning ~$373M hit Q1, about **half that quarter's revenue**, sold to Brookfield JVs in which Bloom holds equity-method stakes. And contract assets grew 78% in six months, from $241.2M to $428.3M, consuming $187.7M of operating cash.

The valuation work then closes it. A DCF calibrated to consensus within 3% says the full 5–6 GW ramp with **no supply constraint whatsoever** is worth $129 at a 9.5% discount rate and $173 at a generous 8%. The reverse DCF says $202.48 requires a sustained 5.77 GW/yr at 8%, rising to 9.30 GW/yr at 11% — against a filed capacity statement of 1 GW going to 2 GW. Freeze shipments at today's run-rate forever and the business is worth $25–40. **Only 12–20% of the share price is supported by what exists; the rest is unbuilt gigawatts.**

Scandium is real tail risk and it is deliberately *not* load-bearing here. Crossroads Capital's documentary work verified 7-for-7 against primary filings, including the deleted "70% of rare earth metals" disclosure. But their 30 t/GW intensity figure is their own patent-derived inference, and my model says the entire dispute collapses to whether true intensity sits above or below ~13.5 t/GW under a base supply path. That is a coin I cannot call. The thesis does not need it.

### Why I Believe It (Evidence)

**The revenue is partly purchased with equity**

1. **$311.0M of stock paid to a customer's customer.** Q2 2026 10-Q, Note 3, verbatim: "During the second quarter of 2026 we recorded an incremental **$311.0 million to Additional Paid-in Capital**, with corresponding debits to current and long-term **Customer Consideration Asset of $91.0 million and $215.5 million**… Customer Consideration Asset represents upfront **share-based consideration payable to a customer's customer** and is amortized as a reduction of revenue as the underlying Energy Server systems sold under the **Oracle arrangement** are delivered. As of June 30, 2026, **$17.9 million** has been recognized on a cumulative basis as a reduction…" The asset was $0 at December 31, 2025. Roughly $289M of future revenue reduction is already contracted and disclosed. Source: BE 10-Q filed 2026-07-28 (0001628280-26-050247) → Note 3.
2. **The May 2026 version of this thesis flagged $15.9M of share-based customer consideration as a yellow flag.** Six months later it is 20x that. The direction of travel is the evidence.

**Half a quarter's revenue went to a counterparty Bloom co-owns**

3. **Related-party revenue $376.1M for H1 2026 vs $29.9M in the prior-year half; Q2 standalone only $2.8M.** By difference ~$373.3M landed in Q1 2026 against Q1 revenue of $751.1M — **~49.7% of the quarter**, sold to Brookfield-affiliated Fund JVs in which Bloom holds equity-method investments, alongside "Deferred profit in transactions with unconsolidated affiliates" of $19.6M. Selling half a quarter's output to a vehicle you co-own is the single largest open question about whether the margin inflection is economically real. Source: BE 10-Q filed 2026-07-28 → Note 11 (Related Party Transactions).

**Revenue is being booked well ahead of billing**

4. **Contract assets +78% in six months** — current $178.9M → $365.5M (+104%), non-current $62.3M → $62.8M, total $241.2M → $428.3M — consuming **$187.7M of operating cash**. H1 free cash flow of $222.2M is flattered by $102.3M of stock compensation and does not reflect the $311M equity grant at all. Source: BE 10-Q filed 2026-07-28 → condensed balance sheet + cash flow statement.

**Concentration and dilution**

5. **US revenue went from 59% of total in Q2 2025 to 90% in Q2 2026**, with three customers driving 36%/34%/17% of accounts receivable — the third being the related party. The business is now a levered bet on the US AI datacenter buildout specifically. Source: BE 10-Q filed 2026-07-28 → Concentration of Risk.
6. **Diluted share count 323.3M vs basic 287.3M** — a ~12.5% overhang from converts and options. Market cap on the diluted count is **$65.5B**, not the $59.6B screens show.

**Insiders are selling into it**

7. **$15.6M of verified open-market insider sales in August 2026 alone.** Form 4s, all transaction code **S** (sale), disposed: Immelt (Director) 30,000 @ $238.91 on 8/17; Chambers (Director) 15,000 @ $250.00 on 8/13 and 15,000 @ $205.58 on 8/3; Joshi (Chief Commercial Officer) 4,677 @ $241.75 on 8/14; Chitoori (COO) 2,053 @ $241.64 on 8/14. Insiders hold 5.64%. Source: SEC Form 4 accessions 0001193125-26-355898, -355897, -355894, -352899, -333129.

**The valuation does not reach, even on the bull path**

8. **Reverse DCF.** $202.48 requires a sustained build of 5.77 GW/yr at 8% WACC, 6.95 at 9%, 8.12 at 10%, 9.30 at 11%. The FY2025 10-K's filed capacity statement is: "We plan to double our factory capacity from 1 gigawatt to 2 gigawatts by the end of 2026." Source: BE 10-K filed 2026-02-09 → risk_factors.
9. **Give the bulls everything and it still fails.** Full 5–6 GW ramp, no scandium constraint: $173 at 8% WACC, $129 at 9.5%, $101 at 11%. To justify $202.48 on the full ramp at 8% you need a mature operating margin of **23.4%** (Q2 actual 17.1%) or a discount rate of **7.33%** on a stock with beta 3.83 and 131% realized volatility.
10. **Consensus needs less volume than the bull narrative implies.** FY2027 consensus revenue of $6.77B implies ~1.84 GW shipped, not 5 GW. The scandium argument cannot break the next two years' numbers — which is precisely why the accounting spine, not the supply story, is what a short should be underwritten on.

**Scandium — carried as tail risk, not as the case**

11. Crossroads' documentary claims verified 7-for-7 against primary filings, including: the "70% of rare earth metals" figure present in the Q3 2025 10-Q and deleted from the FY2025 10-K while the surrounding sentence survived intact; "scandium" appearing **zero times** in the FY2024 10-K, FY2025 10-K, Q3 2025 10-Q and the Q2 2026 10-Q filed *after* both short reports; and the July 9 2026 8-K's asymmetry — accounting allegations "categorically rejected… false and misleading" with a pointer to certified filings, scandium merely "we reject the conclusions" with a pointer to a blog post. Full verification: `clarion/projects/be-short/analysis/redteam-crossroads.md`.
12. **But the intensity number is contested and decisive.** Under a base supply path, scandium is irrelevant below ~13.5 t/GW and binding above it. Crossroads asserts 30 t/GW derived from patents, with no sensitivity analysis. They need to be right within ~2.2x. A stockpile defense fails at every intensity in the sweep — three years of cover for a 5 GW build is 75–450 t against cumulative non-Chinese 2026–28 output of 31–150 t — but that only means a large stockpile would have to be Chinese-sourced, which is unfalsifiable from outside.

### What's It Worth (Valuation)

**Primary method**: DCF over 2026–2032 on a supply × intensity constrained build path, calibrated to consensus (model FY2026 $4.09B vs consensus $4.13B; FY2027 $6.98B vs $6.77B). Terminal at 3% growth. Full model: `clarion/projects/be-short/model/scandium_capacity_model.py`.

| Scenario | Assumptions | Fair Value | vs $202.48 |
|----------|------------|------------|------------|
| Bear (short's best case) | Scandium binds: base supply @ 30 t/GW caps the build at ~2.2 GW in 2030 ($8.4B revenue, still a 25% CAGR), 20% mature OPM, 9.5% WACC | **$65** | −68% |
| Base | Full 5–6 GW ramp, **zero** scandium constraint, 20% mature OPM, 9.5% WACC — requires winning no contested argument | **$129** | −36% |
| Bull (risk to the short) | Same full ramp at 8% WACC, the most generous defensible rate | **$173** | −15% |
| *No-growth floor* | *Freeze shipments at today's ~1.1 GW/yr forever* | *$25–40* | *−80 to −88%* |

**Current price**: $202.48 as of 2026-08-20 (yfinance). Diluted market cap $65.5B, EV $65.6B, net debt $98M.
**Margin (base case vs price)**: −36.3%. At a 20 t/GW intensity under base supply the fair value is $98 (−52%).

The structural point: **the bull case is 15% below the last price.** This is not a thesis that needs the bear case to work.

Robustness: conclusions hold to ASP ±15% (at $3,750/kW the unconstrained ceiling is $146, still 28% below spot). The softest inputs are the 20% mature operating margin and the derived $3,250/kW ASP — neither is disclosed.

### Why Now (Catalyst / Patience Rationale)

Three dated catalysts inside five months. **2026-09-28** is the Nevins lead-plaintiff deadline (*Nevins v. Bloom Energy Corporation*, No. 26-cv-07944, N.D. Cal., class period 2025-02-27 to 2026-07-08). **Nov 10, 2026** is when China's suspended 0.1% extraterritorial export-control layer resumes on top of the April 2025 scandium licensing regime — the yttrium precedent saw US imports fall ~95% and spot run from under $8/kg to as much as $270/kg. And the **Q3 print** directly tests the two conditions that matter most: whether related-party revenue reappears at scale and whether contract assets outgrow revenue a second consecutive quarter.

The patience argument is stronger than the catalyst argument. The stock re-rates on *doubt* about the 5 GW path, not on a shortage actually arriving — and every quarter that books revenue against a growing consideration asset and a growing contract-asset balance makes the quality of the inflection easier to question. Meanwhile the price already sits below the bull-case DCF, so time is on the short's side without needing an event.

---

## Kill Conditions

| # | Kill Condition | How to Monitor | Last Checked |
|---|---------------|----------------|--------------|
| 1 | Two consecutive quarters: related-party revenue <10% of total AND contract assets flat-to-down | 10-Q Note 11 + balance sheet, clarion-sec-research | 2026-08-20 |
| 2 | Customer Consideration Asset stops growing and amortizes down with no new customer equity issued | 10-Q Note 3; APIC roll-forward | 2026-08-20 |
| 3 | Purchased scandium intensity disclosed below ~13.5 t/GW, OR a non-Chinese offtake specifying tons/yr + $/kg + first-delivery date | 8-K, 10-Q, earnings calls | 2026-08-20 |
| 4 | Price closes above $320 (July 2026 high reclaimed, lower-high sequence broken) — stop-loss | yfinance daily via clarion-thesis-monitor | 2026-08-20 |
| 5 | Operating margin ≥20% for two quarters with revenue annualizing >$8B | 10-Q via clarion-sec-research | 2026-08-20 |
| 6 | Regime shifts GREEN with SPY at new highs | clarion-regime-check | 2026-08-20 |

**Hard rule**: Kill conditions are written when the thesis is fresh and conviction is high. They exist precisely for the moments when conviction wavers and you need an objective framework. Do not weaken kill conditions retroactively.

Note on #3 and #5: either one removes a distinct leg. #3 kills the tail-risk leg only and the accounting/valuation case survives. #5 kills the valuation case and the thesis should be closed regardless of scandium.

---

## Health Scoring

| Component | Weight | Current Score | Notes |
|-----------|--------|---------------|-------|
| Valuation Safety | 25% | 20 | Margin −36.3% at $202.48 vs base $129 (long-convention scoring; the gap IS the short) |
| Business Health | 20% | 70 | Q2 revenue +165%, OPM 17.1%, NI $196.3M — the risk to the short; marked down for revenue quality |
| Insider Alignment | 10% | 25 | $15.6M of Form 4 code-S sales in Aug 2026; insiders 5.64%; 12.5% diluted overhang |
| Catalyst Proximity | 10% | 75 | Nov 10 export controls; Q3 print; 2026-09-28 lead-plaintiff deadline |
| Thesis Integrity | 25% | 80 | Spine certified and quantified; scandium optional; weakness is timing not evidence |
| Risk Environment | 10% | 65 | ORANGE — short bucket permitted; beta 3.83, ATR 10.3% |
| **Overall** | **100%** | **56** | HOLD band — valid thesis, entry discipline governs |

### Score → Action Mapping

| Score Range | Action | Description |
|-------------|--------|-------------|
| 0-39 | **EXIT** | Thesis is broken. Close position. |
| 40-54 | **REDUCE** | Thesis weakening. Trim to minimum. |
| 55-74 | **HOLD** | Thesis intact. Maintain position. |
| 75-100 | **ADD** | Thesis strong. Add on dips to fair value. |

*Short-book convention (per SOXX/DRAM/PLTR): components are scored long-style — a low Valuation Safety score and a high Business Health score are what a live valuation short looks like. Read the Overall as thesis health, not long attractiveness.*

---

## Position Management

### Sizing Rules
- **Max position size**: 3% of NLV max loss ($315 on NLV $10,505.63) — single-short cap
- **Current size**: 0% — no position
- **Target size**: 1 share short (~1.93% of NLV), or a defined-risk put spread with max loss ≤ $315

### Entry/Exit Levels

Two entry paths. Nothing between them.

- **Path A — short into strength**: $240–280. Above $240 price is back at SMA50 ($242.89) and SMA100 ($242.39) after a mean-reversion rally into resistance.
- **Path B — trend break**: a confirmed close below **$186** (200DMA $186.28, clustered just under the August low of $191.00). Opens the July low at $157.33.
- **No-entry zone**: $186–240. The current price of $202.48 sits inside it.
- **Full position at**: above $280
- **Trim zone**: below $130 (cover into weakness)
- **Exit at**: $129 (base case reached) or any kill condition
- **Stop loss**: close above $320 (July 2026 high)

Structure as of 2026-08-20: lower highs $351.28 (Jun) → $320.00 (Jul) → $253.31 (Aug), against a higher low $157.33 (Jul) → $191.00 (Aug). That is a coil, not a breakdown. Price is below SMA20 ($211.05), SMA50, and SMA100, but **+8.7% above a rising 200DMA** (slope +5.9%) — only 0.8 ATRs of cushion. RSI 42.9 neutral. The MACD histogram is a decaying bullish impulse (+5.69 → +5.40 → +5.15 → +3.32 → +1.91 → +0.72 over six sessions) heading toward a bearish re-cross. `clarion-stock-signals` returns **no active signal**.

### Options Strategy (if applicable)

**Recorded constraint (2026-08-20): no options structure currently satisfies the $315 max-loss cap.** The cheapest coherent defined-risk expression is a Nov20 185/150 put debit spread at $1,438 (13.7% of NLV). The minimum viable unit is 4–5x the sizing cap. The only compliant expression today is 1 share short.

If the cap is deliberately raised, the instrument selection is settled:

- **Prefer put debit spreads over bear call spreads.** Skew is inverted at every expiry — 25-delta calls bid over 25-delta puts by 2 points (Oct) widening to 8 points (Jun 2027), consistent with 20.4M shares short at 1.2 days-to-cover. Puts are the structurally cheap side. Bear call spreads price at R:R 0.19–0.25 with 16–39% of NLV at risk per contract, and slippage runs 22–37% of the credit received versus 7–13% on the put spreads.
- **Do not sell premium here for its own sake.** ATM IV is 87% (Oct), 96% (Nov), 93% (Jan) against realized vol of 88.3% (10d), 132.4% (20d), 122.4% (60d), 113.7% (252d). Implied sits *below* realized on every lookback beyond two weeks. There is no variance risk premium in BE to harvest; the high IV is compensation for the ATR, not edge.
- **Never naked short calls.** BE gapped +23.5% on 2026-07-30 and +24.1% on 2026-04-29. A +1SD move by Nov 20 is ~$328.
- **Covered calls are structurally impossible** at this account size: 100 shares = $20,248 = 193% of NLV.
- Roll or close at 21 DTE; never add to a losing spread.

---

## Monitoring Schedule

| Check | Frequency | Tool/Source | Last Run |
|-------|-----------|-------------|----------|
| Price vs levels | Daily | yfinance via EquityStore | 2026-08-20 |
| Kill conditions | Weekly | varies per condition | 2026-08-20 |
| Filing changes | On filing | clarion-sec-research | 2026-08-20 |
| Insider activity | Weekly | Form 4 via EDGAR | 2026-08-20 |
| Health score update | Monthly | clarion-thesis-monitor | |
| Thesis review | Quarterly | Re-read thesis, update evidence | |

---

## History

| Date | Event | Detail |
|------|-------|--------|
| 2026-05-17 | OPENED | Verdict Skip, value bucket, watchlist. Base case $9.89 on $5B revenue at 6% operating margin. |
| 2026-08-20 | REWRITTEN | Converted to **short** bucket. Prior base case was stale by ~13x — it modeled 6% operating margins against 17.1% actual and $5B revenue against a $6.77B FY2027 consensus. New spine is the Oracle Customer Consideration Asset, related-party revenue, and the contract-asset build; scandium demoted to tail risk. Ladder $65 / $129 / $173. Short-side levels defined. Status remains **watchlist** — price $202.48 sits inside the $186–240 no-entry zone. |

---

## Notes

**2026-08-20** — Rewritten off the event-driven project in `clarion/projects/be-short/` (Crossroads Capital red team, scandium-constrained DCF, technicals, options structure work). Three things worth carrying forward:

1. **The prior version of this file was dangerously stale and public.** It carried a $9.89 base case against a $202.48 stock and had `add_zone`, `full_position`, `trim_zone`, `exit_trigger` and `stop_loss` all null. It blocked the DEPLOYMENT-CHECKLIST §0 cross-reference outright. The zo.space page at https://cis.zo.space/BE still needs to be rebuilt from the Skip template to a short-book page — **it is public and still shows the old valuation.**

2. **The strongest form of this thesis needs no contested inference.** The Oracle equity grant, the ~50% related-party quarter and the contract-asset build are certified and quantified. Scandium is a coin-flip on a private number (above or below ~13.5 t/GW) and is deliberately carried as a tail catalyst only. If Bloom discloses intensity tomorrow and it is 8 t/GW, kill condition #3 fires and the thesis survives intact.

3. **The account cannot currently express this trade in options.** That is recorded above rather than worked around. The honest position is watchlist with a defined entry, not a forced structure.

Open items: rebuild https://cis.zo.space/BE as a short-book page; update `clarion/homepage-theses.json` (BE currently registered from the Skip era); confirm whether Chambers' 2026-05-28 55,000-share disposition at ~$297.69 was also code S (yfinance-sourced, not yet verified against the Form 4).

---

*Clarion Intelligence Systems LLC — Research only, not investment advice.*
