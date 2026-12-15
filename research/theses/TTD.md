# TTD — The Trade Desk, Inc.

---

## Metadata

```yaml
ticker: TTD
company: The Trade Desk, Inc.
bucket: value
status: active
opened: '2026-05-19'
cost_basis: 20.33
shares: 25
portfolio_weight: 5.0
valuation:
  bear:
    price: 12.00
    assumption: Revenue $2.8B, Op Margin 7%, FCF $300M, 8x FCF — margin compression in competitive programmatic market, deceleration below 10%
  base:
    price: 26.00
    assumption: Revenue $3.3B, Op Margin 12%, FCF $500M, 12x FCF — growth stabilizes at 10-12%, margins modestly recover
  bull:
    price: 40.00
    assumption: Revenue $3.8B, Op Margin 18%, FCF $700M, 16x FCF — CTV acceleration returns, UID2 adoption drives take-rate expansion
regime: ORANGE
hurdle: 9.6%
trim_zone: Above $35
add_zone: $18–24
full_position: $14–18
stop_loss: $10
exit_trigger: kill condition triggered
kill_conditions:
  - id: 1
    condition: Revenue growth falls below 5% for 2 consecutive quarters
    monitor: 10-Q filings
    status: ARMED 1/2 — Q2'26 +3.0% is quarter one; Q3 guided -12% YoY, formal trigger at Q3 print (~Nov 2026)
  - id: 2
    condition: Operating margin falls below 5% — platform economics broken
    monitor: Earnings releases, 10-Q
    status: NOT TRIGGERED — Q2'26 GAAP op margin 14.2% ($101.6M / $715M, 8-K 0001671933-26-000085 ex-99.1); vs 16.8% Q2'25. Compressing, threshold distant
  - id: 3
    condition: CTV share of revenue declines YoY — secular tailwind reversing
    monitor: Earnings calls, annual reports
    status: NOT TRIGGERED — Q2'26 call (8/6): CTV posted double-digit revenue growth vs +3.0% total revenue, so CTV share INCREASED YoY. Exact % not disclosed (company does not break out); qualitative but unambiguous
  - id: 4
    condition: CEO Jeff Green or insiders materially reduce holdings
    monitor: Form 4 filings (CIK 0001671933)
    status: NOT TRIGGERED — no Green sales through 8/7 (no Form 4s since 7/13, those were new-director Form 3/4s); departed CSO Jacobson sold 53,681 sh (~80% of stake) at $21.14 on 6/1 (exit-related, watch)
  - id: 5
    condition: Gross take-rate declines below 18% — pricing power eroding
    monitor: Earnings releases
    status: NOT TRIGGERED — Q2'26 call (8/6), Green on pricing: take rates "stable for ten years, moving up half the years and down the other half"; no dramatic change planned. No numeric quarterly disclosure; no evidence of <18%
last_updated: '2026-09-14'
review: EXIT recommendation OVERRIDDEN by the operator 2026-09-14 — hold through Q3 print (~Nov 2026). Override rationale — (1) midterms ad spend expected to help revenue / client spend recover; (2) green shoot in strategic business partnerships TTD has been signing, with strong reported segment growth, needs time to play out. KC1 remains ARMED 1/2; formal trigger at Q3 print is the next decision gate.
```

## History

| Date | Event |
|------|-------|
| 2026-05-19 | OPENED — Active. $22.27. The 75% drawdown from $91 to $22 creates a valuation case (10.3x fwd P/E), bu
| 2026-06-26 | BLUE refresh (manual - monitor cannot parse non-frontmatter format). Price $18.18 (six-year low). CRO Mortensen exited after 7mo; Hightouch/UID2 identity push; travel media network launched. Held 25 @ $20.33; -10.8% unrealized. Format gap flagged. |
| 2026-08-06 | Q2 2026 EARNINGS — THESIS BREAK. Rev $715M +3% YoY, missed own "at least $750M" guidance floor by $35M. Q3 guide ≥$650M = first-ever YoY revenue DECLINE (-12% vs Q3'25 $739M). Adj EBITDA $241M/34% vs $271M/39%. Stock -22% AH to $13.75. Base case ("growth stabilizes 10-12%") invalidated; FY26 tracking ~$2.8B = bear case revenue. Baillie Gifford exited entire 22.3M-share stake (13G/A 7/31). CFO Olmstead (eff 7/9), CSO Jacobson out, board 5→7. No formal kill conditions in YAML — gap. Stop $10 not hit. Verdict: EXIT recommended on thesis break, 48h review. |
| 2026-08-07 | RE-UNDERWRITE WORKSTREAM OPENED → clarion/projects/ttd-reunderwrite/ (separate value-thesis candidate at ~$12-13; this file and /ttd page preserved unchanged as the growth-thesis record). Decision window extended by the operator for deeper analysis; target decision 2026-08-10 close. |
| 2026-08-07 | KC3 + KC5 CLOSED OUT from 8/6 earnings call (run pulled forward from 9:30 agent). KC3 NOT TRIGGERED: CTV grew double-digit vs +3.0% total → share increased YoY. KC5 NOT TRIGGERED: Green — take rates "stable for ten years," no dramatic change planned. KC4 re-verified: no Form 4s since 7/13. Final scoreboard: 0/5 triggered, KC1 ARMED 1/2. 10-Q filed 8/6 (0001671933-26-000086). Pre-market 8/7: $12.59 (-28.8% vs $17.67 close). EXIT recommendation unchanged; decision due 2026-08-08. |
| 2026-08-07 | TTD-V2 SCAFFOLDED → clarion/theses/TTD-V2.md (Watchlist; replacement candidate with entry gates + leading tripwires). This file's EXIT decision on the 25 shares remains separate, due 2026-08-10 close. V2 does not rescue this position — no silent rollover. |
| 2026-09-14 | **USER OVERRIDE — EXIT recommendation overridden, position HELD.** the operator's recorded rationale: (1) betting that midterms ad spend helps TTD revenue / client spend recover; (2) green shoot around the strategic business partnerships TTD has been signing, which are reporting strong segment growth — give it time to play out. Price at override: $14.72 (25 sh @ $20.33 cost, -27.6%). PM position stands: neither this thesis ($26 base, invalidated) nor TTD-V2 ($12.50 base) supports the price; override is on record per process. Next gate: Q3 print (~Nov 2026) — KC1 ARMED 1/2 formally triggers on a second sub-5% growth quarter, and a triggered kill condition is binary and cannot be overridden. |
---

## Q2 2026 Earnings Update — 2026-08-06

**Action recommended: EXIT (thesis break — base case invalidated). No kill condition formally triggered; KC1 armed 1/2 with the second quarter guided by management. Decision due 2026-08-08.**

### Results (TTD 8-K filed 2026-08-06, accession 0001671933-26-000085, ex-99.1)

| Metric | Q2 2026 | Q2 2025 | Note |
|---|---|---|---|
| Revenue | $715M | $694M | **+3.0% YoY** — missed own "at least $750M" guidance floor by $35M (~5%) |
| GAAP op income | $101.6M (14.2%) | $116.8M (16.8%) | KC2 threshold (5%) distant |
| Net income | $64.4M (9%) | $90.1M (13%) | Diluted EPS $0.14 vs $0.18 |
| Adj EBITDA | $241M (34%) | $271M (39%) | |
| Non-GAAP net income | $158M ($0.34) | $203M ($0.41) | |
| H1 revenue | $1,404M | $1,310M | +7% |
| Cash | $1,123M (Jun 30) | $658M (Dec 31) | Debt ~$424M (yfinance); H1 buybacks ~$188M financing outflow, Q2 buybacks ~$78M, $269M authorization left |
| Retention | >95% | >95% | Only intact pillar |

**Q3 2026 guidance: revenue "at least $650 million," adjusted EBITDA ~$160M.** Vs Q3 2025 actual $739.4M (yfinance quarterly), that is **-12.1% YoY — the first guided revenue decline in company history**. Adj EBITDA guide implies ~24.6% margin vs 39% two quarters ago. CEO Green: "This quarter did not meet the standard we set for ourselves."

Market reaction: closed $17.67 (-6.8%), after-hours $13.58-$13.75 (**-22 to -23%**), below the prior 52w low $16.70.

### Why this is a thesis break

- Base case ($26) required "growth stabilizes at 10-12%." Trajectory: +11.8% (Q1) → +3.0% (Q2) → guided -12.1% (Q3).
- Bear case ($12) assumed revenue $2.8B. FY26 now tracks ~$2.8B (Q1 $689M + Q2 $715M + Q3 ~$650M + Q4 ~$745M if -12% persists). **Bear revenue is the operating plan; bear margin (7%) is not yet — GAAP op margin 14.2% H1-exit.**
- Guidance credibility broken: the $750M floor was set in May and missed by ~5% twelve weeks later.
- Ownership: Baillie Gifford exited its entire 22.3M-share stake (SCHEDULE 13G/A filed 2026-07-31, accession 0002100121-26-000983).
- Management churn (8-Ks): CSO Jacobson resigned as officer eff. 5/18 (8-K 2026-05-29) and sold 53,681 sh (~80% of stake) at $21.14 on 6/1 (Form 4 0002008907-26-000010); new CFO Nate Olmstead eff. 7/9 (8-K 2026-06-01), replacing an interim; board expanded 5→7 with two new outside directors on audit (8-Ks 2026-06-09, 2026-07-13); new CBDO Lamprecht 7/17.

### Paths considered 2026-08-06

- **Conviction add: rejected.** $13.75 is below the $14–18 full-position zone, but the zones were derived from the dead base case. Any add requires a full Analyst re-underwrite on declining-revenue economics. Stale zones do not authorize buys (DEPLOYMENT-CHECKLIST).
- **Hold: recovery math.** Reclaiming $20.33 basis = +48% from $13.75. On bear-as-base economics fair value is ~$12–16. Earliest inflection evidence: Q4 print (~Feb 2027) under new CFO; comps ease H2 2027. Realistic 18–24+ months, conditional on stabilization no data yet supports. Dead money vs 9.6% hurdle in ORANGE.
- **Exit: recommended.** 25 sh @ $20.33 = $508 basis, ~$344 at $13.75 (≈ -$165, ~3.3% of NLV). Equity vs T-bills: SGOV ~4% while TTD proves whether $650M is floor or waypoint.

### Open items (to complete this update)

1. ~~KC3 (CTV share of revenue YoY)~~ — CLOSED 2026-08-07, NOT TRIGGERED (call: CTV double-digit growth vs +3.0% total → share up YoY).
2. ~~KC5 (take-rate <18%)~~ — CLOSED 2026-08-07, NOT TRIGGERED (call: take rates stable for a decade, no dramatic change planned).
3. Index 8-K 0001671933-26-000085 + 10-Q 0001671933-26-000086 (filed 8/6) into the SEC corpus (sec-indexer, local Ollama).
4. Decision entry (EXIT / override-with-re-underwrite) due 2026-08-08; update History and /ttd page after decision.

### Q2 call color (8/6, 5:00 PM ET — for the decision)

- Green attributed the miss to macro on CPG + auto (~25% of business; cited P&G/GM/Ford calls) **plus** self-acknowledged execution missteps; affected brands shifting to cheap media / Programmatic Guaranteed, bypassing real-time decisioning.
- "Please don't walk away from this thinking that's affecting everyone. It's actually just a couple of them" — weakness concentrated in a few large CPG/auto clients; majority of top-100 accounts growing double digits.
- Counter-evidence to broad decay: JBPs 217 clients +38% YoY (revenue under JBPs growing 6x overall rate); EMEA + APAC each ~+30% YTD; China +100%; audio fastest-growing channel (~7% of revenue).
- New CFO Olmstead on the -12% Q3 guide: "data-driven... no meaningful improvement assumed... The goal is to be credible." Visibility "somewhat more limited than it has been in recent history." Read: floor-setting under a new CFO, but explicitly NOT sandbagged per management.
- Product catalysts: Zuma (Kokai upgrade) launches late Aug; measurement framework in alpha; Audience Unlimited open beta (25%+ cost reductions in early campaign).
- Cash & short-term investments ~$1.5B; $269M buyback authorization remaining.

---

## Second-Pass Eval — 2026-05-19

**Note:** TTD thesis was opened today (2026-05-19), so this is a same-day analyst cross-check rather than a true second pass. Included in the active-9 sweep because TTD's index was the only one already at full PR #19 scope (42 filings, indexed at original write-up). Reaffirmation, not re-derivation.

**Prior thesis state:** status=**watchlist** · bucket=value · valuation=Bear $12 / Base $26 / Bull $40 · regime hurdle=9.6%
**Current price (yfinance):** $22.27 · 52w range $19.74–$91.45 (**−75.7% drawdown from 52w high**) · upside to Base $26 ≈ 16.7%, to Bull $40 ≈ 79.6%, downside to Bear $12 ≈ −46.1%
**Regime:** ORANGE (caution)

**Second-pass verdict:** Watchlist
**Change vs prior:** REAFFIRMED (status correctly captures the asymmetry — Base is close, but Bear-case downside is uncomfortably large given the drawdown velocity)

### Moat
The indexed sections didn't surface TTD's actual moat (CTV ad serving leadership, walled-garden neutrality, UID2 ecosystem) — only generic platform-economics chunks ("TTD 10-K filed 2026-02-27 → mdna/chunk2,3") and risk-side advertising-spend sensitivity ("TTD 10-K filed 2026-02-27 → business/chunk8"). The moat narrative in the thesis YAML (CTV + UID2) is real but not validated from this snippet pull. Targeted search on "Connected TV" or "Unified ID" would be more productive.

### Management
Active share repurchase program disclosed with detail: "Issuer Purchases of Equity Securities" table for Q4 2025 and Q4 2024 ("TTD 10-K filed 2026-02-27 → business/chunk14" and "2025-02-21 → business/chunk14"). Shelf registration on Form S-3 in place. **Cash dropped from $1,369M (Dec 31 2024) → $658M (Dec 31 2025)** — a −$711M decline ("TTD 10-K filed 2026-02-27 → mdna/chunk3" vs "2025-02-21 → mdna/chunk3"). If this is buyback-driven, management was buying through the drawdown — useful for the thesis. If it's operational, that's a different story. The TTD-filer Form 4 accessions (0001671933 series) plus the DEF 14A (0000102909-26-002423) are now indexed for governance-side review.

### Financials
Working capital $2.0B (Dec 31 2025) vs $2.46B (Dec 31 2024) = $463M decline YoY. FCF $569.1M TTM on OCF $1.09B = 52% conversion — declining FCF quality (TTD historically converts 70–80%). Operating margin compressed to 9.68% (yfinance TTM); profit margin 14.57% (interest income on the $658M cash + investments pulling it higher than op margin, consistent with rate environment). Forward P/E 9.78 vs the 9.6% regime hurdle is at the knife's edge — and Forward P/E that low implies the consensus expects an earnings recovery, which the bear case rejects (margin compression scenario).

### Risks
Advertising demand cyclicality is the recurring risk, named directly: "conditions beyond our control could harm the overall demand for advertising and the economic health of agencies and advertisers" ("TTD 10-Q filed 2025-11-06 → risk_factors/chunk1"). The 10-Q from 2026-05-07 adds: "we have developed and introduced new market-leading products, offerings and incremental efforts to impr…" ("TTD 10-Q filed 2026-05-07 → risk_factors/chunk6") — fragmentary, but suggests management is acknowledging the competitive challenge with product response. The 78% drawdown from $91.45 → $22.27 is the market's verdict on something the filings don't yet quantify — likely customer concentration or programmatic share loss to walled gardens.

### New evidence (since first write-up)
TTD was indexed at full scope at original write-up — no new evidence since today. This eval is a cross-check, not a re-derivation. Notable accessions to mine on future passes:
- 10-Q 2026-05-07 (0001671933-26-000057) — most recent quarter
- 10-K 2026-02-27 (0001671933-25-000125) — FY25 full annual
- DEF 14A 0000102909-26-002423 — proxy/comp
- ~15 Form 4 filings from filer CIK 0001671933 — insider transactions through the drawdown (high-signal)

### Recommendation
**Watchlist** is correct. The setup is asymmetrically attractive at Bear → Base ($12 → $26 = 117% upside if base reached from bear) but the current price ($22.27) puts you closer to base than bear — risk/reward favors waiting. **Action items:** (1) read 2026-05-07 10-Q for revenue trajectory and CTV mix commentary; (2) pull Form 4 filings to read insider behavior through the drawdown — if officers were net buyers during the $91 → $22 fall, that's the most diagnostic signal; (3) if price retraces to Bear case ($12) the conversation becomes Add. Equity vs. T-bills: at $22.27, neither case is decisive — hold optionality, don't initiate.
