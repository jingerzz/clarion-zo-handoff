# Thesis: CVNA — Short: the profit is manufactured off to the side — related-party income, unnamed loan buyers, and a tax release dressed as record earnings

---

## Metadata

```yaml
ticker: CVNA
company: Carvana Co.
bucket: short
status: active
opened: 2026-09-03
last_reviewed: 2026-09-17
health_score: 19
cost_basis:
  shares: 1
  price: 74.79
  date: '2026-09-02'
  direction: short
base_case_fair_value: 38.0
kill_conditions:
- id: 1
  trigger: 'Counterparty falsification: the three fixed-pool loan purchasers are credibly identified as genuinely unrelated
    (filing disclosure, litigation record, or verified reporting) AND securities-litigation discovery closes with no related-party
    finding'
  severity: null
  monitor: 10-K/10-Q Note 6 + Note on receivables each quarter; In re Carvana docket (D. Ariz. CV-22-2126-PHX-MTL); UCC/ABS
    research
  last_checked: '2026-09-17'
  status: clear
- id: 2
  trigger: Price closes above $98 — decisively above the 52-week high ($97.38); stop-loss
  severity: null
  monitor: yfinance daily via clarion-thesis-monitor
  last_checked: '2026-09-17'
  status: clear
- id: 3
  trigger: 'Quality inflection: two consecutive quarters with total GPU growing ≥+3% YoY AND "other sales and revenues" growing
    no faster than retail units'
  severity: null
  monitor: quarterly 10-Q KPI table + income statement face via clarion-sec-research
  last_checked: '2026-09-17'
  status: clear
- id: 4
  trigger: 'Time-stop: by the FY2027 10-K filing (~2028-02), none of: restatement, material weakness, SEC/AG enforcement on
    lending or related-party disclosure, or adverse related-party finding in litigation — exit regardless of price'
  severity: null
  monitor: 8-K Items 4.01/4.02, 10-K Item 9A, Note 16 litigation updates
  last_checked: '2026-09-17'
  status: clear
health_components:
- name: Valuation Safety
  weight: 25
  score: 15
  notes: margin -95.2% at $74.16 vs base $38.00
- name: Business Health
  weight: 20
  score: 38
  notes: GPU declining −4.0% in H1 2026 on +38.8% unit growth (Q2 −5.5%); 69.2% of adjusted EBITDA from gain-on-sale and related-party
    income, not core business. Pre-tax loss $890M belies 'record' net income ($1.895B driven by $2.785B tax-benefit release);
    unit economics deteriorating despite unit volume expansion.
- name: Insider Alignment
  weight: 10
  score: 25
  notes: Garcia family controls >50% voting power and extracts 85% of tax benefits via $1.6B TRA; convicted felon (Garcia
    II) on board; audit committee staffed with former DriveTime directors. No insider buying or buybacks; capital flows transfer
    value to insiders rather than public shareholders.
- name: Catalyst Proximity
  weight: 10
  score: 0
  notes: ''
- name: Thesis Integrity
  weight: 25
  score: 74
  notes: 'Core claims well-supported by current filings (FY2025 10-K filed 2026-02-18, H1 2026 10-Q filed 2026-07-29); kill
    conditions are specific, measurable, and binary; valuation framework transparent across three scenarios. Risk: prior short
    campaigns lost, market prices CVNA 95% above base case ($74.16 vs $38), creating execution uncertainty despite thesis
    coherence.'
- name: Risk Environment
  weight: 10
  score: 65
  notes: ORANGE regime, short bucket
- name: Overall
  weight: 100
  score: 0
  notes: ''
valuation:
  bear:
    price: 15
    assumption: 'GOTHAM/HINDENBURG TRUE (short best case): strip $347M related-party income + $406M fixed-pool gain share
      from $2,237M adj EBITDA → $1.48B normalized; 12-17x EV/EBITDA (dealer comps + residual growth); less $3.1B net debt
      + $2.3B TRA. Range $11-18'
  base:
    price: 38
    assumption: 'PARTIALLY TRUE: income props real but low-quality; FY2026E adj EBITDA ~$2.9B less $0.5B quality haircut →
      $2.4B at 18-22x EV/EBITDA (de-rate from 39x current); less net debt + TRA. Range $34-43'
  bull:
    price: 95
    assumption: 'FALSE (risk to the short): disclosures accurate, Ally $8B expansion validates demand; FY2027E adj EBITDA
      $3.8-4.2B at 25-30x. Range $81-109'
position:
  max_pct: 3
  target_pct: 0.7
  add_zone: $85-98 (short into strength only; no adds below $85)
  full_position: Above $90
  trim_zone: Below $50 (cover into weakness)
  exit_trigger: Base case $38 reached, or any kill condition
  stop_loss: $98 (close above)
  notes: Max loss cap 3% of NLV ($315). 1 share short @ $74.79 = ~0.7% NLV; at $98 stop the open risk is ~$23/share. Room
    for 1 more share only if shorted at $85+.
  entry: 74.79
  target: 38
```

---

## Core Thesis

### What I Believe

Carvana at $74.16 ($82.2B market cap on 1.108B fully diluted shares) is priced as a hyper-growth compounding machine — 39x EV/adjusted EBITDA — while an outsized share of its reported profitability is manufactured adjacent to the car business rather than in it. Per the operator's directive (2026-09-03), this thesis **adopts the Gotham City Research / Hindenburg findings as true or at least partially true** on the operative claim: **related-party entities inflate Carvana's gross profit and overall profitability.** The filings themselves carry most of the case: metal margin (actually selling cars) is only **47.2% of GPU**; gain on loan sales ($1.2B) plus DriveTime-sourced income ($347M) equals **69.2% of FY2025 adjusted EBITDA**; and the fastest-growing loan channel — $0 → $1.5B → $4.2B in two years — sells to **three purchasers Carvana refuses to name**, which Hindenburg alleges include a Cerberus vehicle linked to sitting director Dan Quayle.

One honest re-specification, per the evidence: the original "fleet-maintenance cost absorption" mechanism is **refuted on magnitude** by Note 6 — related-party COGS is $14M against $16,130M (0.087%), the IRC leases cost $2M on pass-through terms, and CVNA is a net *seller* of reconditioning services to DriveTime. The related-party game runs through the **income line**, not the cost line: DriveTime pays Carvana **$338M of 100%-gross-margin VSC commissions (+75% YoY against +43% unit growth, terms undisclosed)** while bearing the warranty claims obligation — Hindenburg's "~58% more warranty income per sale" mechanism, structurally confirmed in the Master Dealer Agreement. Meanwhile **FY2025 GAAP "record net income" of $1,895M sits on a pre-tax LOSS of $890M** — the entire profit is a $2,785M valuation-allowance release, 85% of whose realized value is contractually owed to the Garcia family via the TRA ($1.6B liability created in one year). GPU is already compressing (−4.0% in H1 2026 on +38.8% units). When the market prices the income mix for what it is, the multiple de-rates.

### Why I Believe It (Evidence)

All citations verified in `clarion/projects/three-name-review-2026-09/cvna-findings.md` (primary-source evidence file, 2026-09-03).

**The related-party income engine (adopted findings, filing-confirmed)**

1. **69.2% of adjusted EBITDA is gain-on-sale + related-party income.** Gain on loan sales $1,200M (Note 7) + related-party other revenue $347M (income statement face) = $1,547M against $2,237M FY2025 adjusted EBITDA. Gotham's own table said 66.9%, its headline 75%; our independent 10-K calculation lands between at 69.2%. — CVNA 10-K FY2025 filed 2026-02-18, Notes 6/7 + income statement
2. **DriveTime VSC commissions: $338M, 100% margin, +75% YoY vs +43% units, terms undisclosed.** "DriveTime is obligated by and subsequently administers the VSCs"; CVNA books commission plus a discretionary "excess reserves" true-up from the related party recognized in revenue. Series: $176M (2022) → $138M → $193M → $338M (2025); H1 2026 $224M (+48% vs +38.8% units). This is 8.1% of total GPU at $567/unit. — 10-K Note 6, Master Dealer Agreement
3. **The three unnamed fixed-pool purchasers.** $12B of committed capacity; volume $0 (2023) → $1.5B (2024) → $4.2B (2025) — the fastest-growing, least transparent channel, described only as "independent, third-party purchasers." Hindenburg (Jan 2025): lien filings suggest a Cerberus-affiliated trust; Dan Quayle (Cerberus Chairman of Global Investments) remains a CVNA director per the 2026 proxy. Gotham (Jan 2026) converges from the other side: Bridgecrest services "third parties" at 0.117%/yr vs Ally at 2.903% — a ~25x differential consistent with in-kind compensation for overpaying on loans. Both allegations attack the same unnamed counterparties. Unverifiable from public filings — which is itself the point: **28.6% of GPU rests on gains whose counterparties cannot be independently confirmed as unrelated.** — 10-K Note on receivables; findings §2E, Mechanisms 5/12
4. **The TRA: $1.6B to the Garcias, created in FY2025.** TRA liability $82M → $2.3B in one year; $1.7B to related parties, $1.6B specifically to Garcia entities; 85% of realized tax savings contractually committed to the controlling family, 15% to public shareholders. Neither short report mentions it — it is the largest related-party value transfer in company history. — 10-K Notes 6/14; DEF 14A filed 2026-03-25
5. **Earnings quality: pre-tax loss, "record" net income.** FY2025: operating income $1,881M, pre-tax **loss $890M** (after $505M interest + $2,250M TRA remeasurement in other expense), net income $1,895M via the $2,785M tax benefit. Trailing P/E 38.2 is measuring a one-time tax event. — 10-K income statement
6. **GPU is stated before $644/unit of real cost.** Logistics $162M + market occupancy $68M + limited-warranty claims $154M = $384M sits in SG&A below the gross-profit line — 9.2% of the $7,026 GPU. Structurally confirms Hindenburg's "$390M dumped into SG&A" claim (magnitude ≈ exact); the peer-basis comparison (CarMax/AutoNation) remains open. — 10-K MD&A + Note 16; findings Mechanism 10
7. **GPU is now compressing while units boom.** H1 2026: units +38.8%, total GPU $6,901 vs $7,190 (−4.0%); Q2 −5.5%. The scale-economics narrative is not showing up in the unit economics. — Q2 2026 10-Q filed 2026-07-29
8. **Governance stack.** Garcia Parties: >50% voting power (controlled company), 10 votes/share Class B; Garcia II is a convicted felon (1990 bank fraud, per Hindenburg, undisputed); audit committee includes two former DriveTime board members; the FY2025 risk factor concedes related-party arrangements "cannot be assumed to have been negotiated at arm's length"; Item 1A still says DriveTime "has also in the past… purchase[d] or [sold]… automotive finance receivables from or to us," unreconciled with Note 6's "sold no finance receivables to DriveTime… 2017 through 2025." — DEF 14A; 10-K Item 1A vs Note 6

**What is honestly AGAINST this short (stated in full)**

9. **The cost-absorption version is dead on arithmetic.** Related-party COGS $14M / 0.087% of COGS; IRC leases $2M pass-through; reconditioned-car purchases from DriveTime wound down to ~zero, priced at wholesale *plus* a fee; net related-party flow is **+$340M toward CVNA**. There is no path from Note 6 to material GPU inflation via costs. — 10-K Note 6; findings §3 Mechanisms 1/2/8/11
10. **Gotham's testable predictions all failed.** 10-K filed early, no restatement (no Item 4.02), no auditor resignation (no Item 4.01) — Grant Thornton signed clean opinions including ICFR, no material weakness. Gotham's timing/escalation model was wrong; only its disclosure critique landed (CVNA added "or any of its affiliates" to the no-sales denial and the clean-up-call disclosure *after* the reports — Gotham moved the filings). — findings §1G/§2F
11. **Ally re-upped $4B → $6B → $8B (Jul 2026), post-allegations.** A regulated, arm's-length counterparty expanding exposure is real third-party validation. Hindenburg's Ally-withdrawal catalyst was falsified. FY2025 Ally volume $4.7B. — Q2 2026 10-Q
12. **Both prior short campaigns lost.** Hindenburg published at $44B market cap (Jan 2025) — now $82B; Gotham's report-day plunge (−14.2%) retraced; sell side is constructive (mean target $82.98, consensus buy); short interest already 12.2% of float. The squeeze/controlled-float risk is live: Garcias control voting; float can be squeezed.

### What's It Worth (Valuation)

**Primary method**: EV/adjusted-EBITDA re-rating across the three assumption cases the operator specified, on 1.108B fully diluted shares (Class A 720M + LLC units at 5:4 — market cap must always be computed on the diluted count), net debt $3.1B, TRA $2.3B treated as debt-like.

| Scenario | Assumption state | Normalized adj EBITDA | Multiple | Fair value range | Point | vs $74.16 |
|----------|-----------------|----------------------|----------|------------------|-------|-----------|
| Bear (short's best) | Findings TRUE — strip $347M RP income + $406M fixed-pool gain share ($4.2B/$12.4B × $1.2B) → $1.48B; related-party props are subsidy | $1.48B | 12–17× | $11–18 | **$15** | −80% |
| Base | PARTIALLY TRUE — FY2026E ~$2.9B less $0.5B quality haircut (excess VSC growth + slice of unverifiable fixed-pool gains) | $2.4B | 18–22× | $34–43 | **$38** | −49% |
| Bull (risk to short) | FALSE — disclosures accurate, growth compounds, FY2027E $3.8–4.2B | $3.8–4.2B | 25–30× | $81–109 | **$95** | +28% |

**Current price**: $74.16 (yfinance 2026-09-03). Current EV/adj EBITDA: 39.1×.
**Probability-weighted** (15% true / 55% partial / 30% false): **$51.65 → −30% expected**.
**R/R at current price**: 36 points to base target vs 24 to the $98 stop ≈ **1.5:1**; at an $85–98 add-zone entry ≈ 2.5:1+.
**Cross-check**: consensus mean target $82.98 (n=20, "buy") — the base case requires believing something the sell side doesn't; that IS the trade. Analyst low $60 sits above even the top of the true-case range, showing how unpriced the adverse scenario is.

### Why Now (Catalyst / Patience Rationale)

Four clocks are running. (1) **The SEC subpoena — open.** In June 2025 Carvana received an SEC subpoena it believes "primarily relates to" the Hindenburg allegations, after voluntarily contacting the SEC; disclosed in Legal Proceedings since the Q2 2025 10-Q and unchanged through the Q2 2026 10-Q ("fully cooperating"; "cannot predict the outcome"). Subpoenas issue only in formal investigations. (2) **Discovery with dates**: the surviving securities-fraud class action (*In re Carvana*, D. Ariz. CV-22-2126) — whose amended complaint alleges a "sham pass-through sales arrangement with DriveTime" — has class certification pending (motion filed 2026-04-06, undecided), fact discovery closing **2026-10-02**, dispositive motions due **2027-02-25**; DriveTime, Bridgecrest, and Verde are actively opposing production of related-party documents, and on 2026-08-31 the special master's privilege rulings were adopted over Carvana's objections. Accrual: a token $10M. (3) **Disclosure escalation**: the FY2025 10-K quietly added "**lending practices**" to the state-AG inquiry scope; each 10-Q now carries a legally-exposed denial ("no finance receivables to DriveTime **or any of its affiliates**") that discovery can test — and CFO Jenkins' on-call denial (Feb 18, 2026: "100% inaccurate… we do not sell loans to related parties") answered only half the analyst's question, leaving the *origination/lienholder* half unaddressed. (4) **Arithmetic**: GPU already compressing (−4% H1) while the multiple assumes acceleration; the FY2025 tax-release EPS comp makes FY2026 GAAP optics mechanically ugly (no second $2.8B benefit to release). Patience note: every prior short campaign died on timing — hence defined risk, small size, and a time-stop kill condition rather than conviction-scaling.

---

## Kill Conditions

| # | Kill Condition | How to Monitor | Last Checked |
|---|---------------|----------------|--------------|
| 1 | Fixed-pool purchasers credibly verified unrelated AND litigation discovery closes clean on related parties | Note 6 / receivables note quarterly; D. Ariz. docket; UCC/ABS research | 2026-09-03 |
| 2 | Close above $98 (decisively above 52-wk high $97.38) — stop | yfinance daily via clarion-thesis-monitor | 2026-09-03 |
| 3 | Two consecutive quarters: GPU ≥+3% YoY AND other revenue growing ≤ unit growth | Quarterly 10-Q KPI + income statement | 2026-09-03 |
| 4 | Time-stop: nothing adverse (restatement / MW / enforcement / litigation finding) by FY2027 10-K (~2028-02) | 8-K 4.01/4.02, Item 9A, Note 16 | 2026-09-03 |

**Hard rule**: Kill conditions are written when the thesis is fresh and conviction is high. They exist precisely for the moments when conviction wavers and you need an objective framework. Do not weaken kill conditions retroactively.

---

## Health Scoring

| Component | Weight | Current Score | Notes |
|-----------|--------|---------------|-------|
| Valuation Safety | 25% | 0 | _Set by clarion-thesis-monitor on first run_ |
| Business Health | 20% | 0 | |
| Insider Alignment | 10% | 0 | |
| Catalyst Proximity | 10% | 0 | |
| Thesis Integrity | 25% | 0 | |
| Risk Environment | 10% | 0 | |
| **Overall** | **100%** | **0** | |

### Score → Action Mapping

| Score Range | Action | Description |
|-------------|--------|-------------|
| 0-39 | **EXIT** | Thesis is broken. Close position. |
| 40-54 | **REDUCE** | Thesis weakening. Trim to minimum. |
| 55-74 | **HOLD** | Thesis intact. Maintain position. |
| 75-100 | **ADD** | Thesis strong. Add on dips to fair value. |

*Short-book convention (per PLTR/SOXX/DRAM): components scored long-style — low Valuation Safety + high Business Health is what a live short looks like. Read Overall as thesis health, not long attractiveness.*

---

## Position Management

### Sizing Rules
- **Max position size**: 3% of NLV max loss (~$315 on NLV ~$10,567) — single-short cap
- **Current size**: 1 share short @ $74.79 (~0.7% NLV); open risk to $98 stop ≈ $23
- **Target size**: hold 1 share; a second share only on strength at $85+, keeping total stop-loss risk ≤ $315

### Entry/Exit Levels
- **Add zone**: $85–98 (short into strength only — no adds below $85)
- **Full position at**: above $90
- **Trim zone**: below $50 (cover into weakness)
- **Exit at**: $38 (base case) or any kill condition
- **Stop loss**: $98 close

### Options Strategy (if applicable)

Preferred defined-risk expression if adding: bear put spread 90–120 DTE, short strike near $55–60, net debit ≤ remaining risk budget. 12.2% short interest + Garcia-controlled float = real squeeze mechanics; never size this like a normal short. Roll or close at 21 DTE.

---

## Monitoring Schedule

| Check | Frequency | Tool/Source | Last Run |
|-------|-----------|-------------|----------|
| Price vs levels | Daily | yfinance via EquityStore | 2026-09-03 |
| Kill conditions | Weekly | per-condition monitors above | 2026-09-03 |
| Filing changes (Note 6 language, receivables note) | On filing | clarion-sec-research | 2026-09-03 |
| Litigation docket | Monthly | D. Ariz. CV-22-2126 | 2026-09-03 |
| Health score update | Monthly | clarion-thesis-monitor | |
| Thesis review | Quarterly | Re-read thesis + findings file | |

---

## History

| Date | Event | Detail |
|------|-------|--------|
| 2026-09-02 | FILLED | Short opened: 1 share @ $74.79 (pre-thesis; formalized next day). |
| 2026-09-03 | OPENED | Thesis written at $74.16 after full evidence pass (Gotham #1 70-pp primary PDF, Hindenburg live report, FY2025 10-K, two 2026 10-Qs, DEF 14A — see cvna-findings.md). Verdict SHORT. Base target $38, stop $98. Per the operator's directive the thesis adopts the short-seller findings as true-or-partially-true on related-party profit inflation; mechanism honestly re-specified from cost-absorption (refuted, 0.087% of COGS) to income-side dependency (69.2% of adj EBITDA). |
| 2026-09-03 | ACTION CHANGED | INITIAL → EXIT (Overall 19/100 → EXIT) |

---

## Notes

**2026-09-03** — Framing provenance, for the record: the *cost-absorption* hypothesis is Hindenburg's (Jan 2025, "dumping unreported costs of extended warranties onto related-party DriveTime"), not Gotham's. Gotham (Jan+Feb 2026) alleges the reverse flow — DriveTime/Bridgecrest subsidizing CVNA's income via manufactured gain-on-sale and a 0.117% vs 2.903% servicing-fee differential. the operator's directive framed it as "inflate the gross profit margins and overall profitability" — which is exactly what the *income-side* mechanism does, so the directive survives the re-specification intact.

**2026-09-03** — Calibration discipline: Gotham's three testable predictions (delayed 10-K, restatement, auditor resignation) all failed within 7 months, and both prior short campaigns lost money. What survived: the disclosure critique (CVNA legally hardened its denials post-reports), the unnamed-purchaser opacity, the VSC commission growth, and the GPU compression. This thesis is sized and killed accordingly — small, defined-risk, time-stopped.

**2026-09-03 (second pass, from cvna-short-catalog.md)** — The wider bear-research catalog landed after the first draft and strengthens the record: (1) **SEC subpoena June 2025, formal and open** — vindicates Hindenburg's "undisclosed SEC investigation" claim that the first findings pass couldn't confirm; kill condition #4's enforcement clock is live, not hypothetical. (2) **Kerrisdale published three times** (Jun 2023 "$0", Feb 2024 "$16", and the 2024-02-27 letter to Grant Thornton cc: SEC + audit committee) — the related-party-servicing/legal-isolation and SG&A-reclass arguments predate Hindenburg by 10 months; Grant Thornton's own audit opinion flags finance-receivable "legal isolation criteria" as a **critical audit matter**. S&P: Carvana is the only auto issuer it knows that doesn't service its own securitized loans. (3) Chanos is short and posting on exactly our mechanism ("Do affiliated entities ultimately purchase loans originated by $CVNA?", 2026-02-19). (4) Spruce Point 2019 alleged tied loan buyers linked to **Mark Walter/Guggenheim** — note Walter's CVAN Holdings stake is now fully pledged under margin loans/forwards (disclosed 13G/A), a live technical unwind risk. (5) Sell side: zero analysts endorsed the related-party thesis; only BofA downgraded in 2026. The crowd on our side is short sellers and a court docket, not the Street — that is what makes the entry price available.

**2026-09-03** — Highest-value open research (from findings §5): (1) identify the three fixed-pool purchasers via UCC/ABS filings — the Hindenburg-Gotham convergence point; (2) restate CVNA/CarMax/AutoNation GPU on a common cost basis (no private data needed); (3) pull the live litigation docket; (4) parse the FOIA'd DriveTime/GoFi annual reports to rebuild the servicing-fee table. Items 1-2 would materially move the true/partial probability split (currently 15/55/30).