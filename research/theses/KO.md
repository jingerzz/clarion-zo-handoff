# Thesis: KO — Global beverage franchise trading above fair value; patient buyer thesis

---

## Metadata

```yaml
ticker: KO
company: The Coca-Cola Company
bucket: value
status: watchlist
opened: 2026-05-08
last_reviewed: 2026-05-18
health_score: 50
base_case_fair_value: 72.0
cost_basis: null
shares: 0
portfolio_weight: null
kill_conditions:
- id: 1
  trigger: IRS/Tax Court issues adverse final ruling AND management discloses incremental tax liability >$1B
  severity: null
  monitor: SEC 8-K filing (material announcement); clarion-sec-research 8-K index
  last_checked: '2026-05-18'
  status: clear
- id: 2
  trigger: Organic unit case volume growth (ex-FX, ex-acquisitions) negative for 2 consecutive quarters
  severity: null
  monitor: KO quarterly earnings press release; clarion-sec-research 10-Q
  last_checked: '2026-05-18'
  status: clear
- id: 3
  trigger: Stock price exceeds $90 (>25% above base case fair value) — valuation fully priced even in bull scenario
  severity: null
  monitor: Daily price via yfinance EquityStore
  last_checked: '2026-05-18'
  status: clear
health_components:
- name: Valuation Safety
  weight: 25
  score: 30
  notes: margin -12.4% at $80.93 vs base $72.00
- name: Business Health
  weight: 20
  score: 72
  notes: 35% OPM, 43% ROE, $14.6B OCF; volume flat in Latin America; IRS dispute adds risk
- name: Insider Alignment
  weight: 10
  score: 45
  notes: Quincey James Form 4 filed 2026-05-11; transaction type unconfirmed; no open-market purchase signal
- name: Catalyst Proximity
  weight: 10
  score: 28
  notes: No near-term catalyst identified; IRS resolution is a wildcard with no timeline
- name: Thesis Integrity
  weight: 25
  score: 60
  notes: Concentrate moat is real and durable; volume growth flat; priced for perfection at current levels
- name: Risk Environment
  weight: 10
  score: 60
  notes: ORANGE regime, value bucket
valuation:
  bear:
    price: 60
    assumption: Adverse IRS outcome (~$2B+ tax hit), flat organic volume, 20x P/E on $3.00 EPS
  base:
    price: 72
    assumption: IRS settled/neutral, 2-3% organic growth, 22x P/E on $3.27 forward EPS
  bull:
    price: 85
    assumption: IRS resolution positive, FX tailwind, rerating to 26x on $3.27 EPS
position:
  max_pct: 5
  target_pct: 3.5
  add_zone: Below $72 (at or below base case fair value)
  full_position: Below $68 (~20% margin of safety on base case)
  trim_zone: Above $82
  exit_trigger: $90+ (above bull fair value) or kill condition triggered
  stop_loss: null
  options_strategy: Consider cash-secured puts at the $70 or $72.50 strike (30-60 DTE) to get paid while waiting for the entry
    price. If assigned, effective cost basis = strike – premium = improved entry. Do not sell puts above $75 — that removes
    the margin of safety.
```

---

## Core Thesis

### What I Believe

Coca-Cola owns the most valuable beverage distribution network on earth, paired with a concentrate economics model that produces 35% operating margins with minimal capex. The market is not missing this — it is fully priced in at 25x trailing earnings. The thesis is not "KO is misunderstood." The thesis is: **KO is a franchise asset worth owning at the right price, and the right price is materially below current levels.**

The pending IRS tax dispute (3M-case transfer pricing precedent) introduces a non-trivial tail risk that the market may be underweighting. A materially adverse outcome could reset earnings by a meaningful amount and create a more attractive entry point. The proper posture is watchlist-ready: own the research, wait for either (a) a pullback below $72 or (b) IRS resolution that removes the overhang.

Volume growth is flat in key geographies — Latin America unit case volume was even in the most recent annual filing, with only modest growth in water/sports/coffee and juice adjacencies. This is not a business in crisis, but it is not a growth business at current multiples either.

### Why I Believe It (Evidence)

**Moat & competitive position**
1. The concentrate economics model — KO sells concentrate to bottlers, who bear the capex of production and distribution — is the structural source of KO's 35% operating margins. This asset-light model produces outsized returns on capital. Source: KO 10-K filed 2026-02-20 → business/chunk0 (reference to "finished product operations generate higher net operating revenues but lower gross profit margins than concentrate operations").
2. Unit case volume is management's primary demand metric, used "to evaluate the Company's performance because it measures demand for our products at the consumer level." Latin America unit case volume was flat (even) in the most recent fiscal year, with 1% growth in non-carbonated categories. This documents the breadth of the distribution network but also the maturity of core carbonated volume. Source: KO 10-K filed 2026-02-20 → risk_factors/chunk1, risk_factors/chunk2.

**Management & capital allocation**
3. KO has an active share repurchase program; buyback data is visible in the 10-K (shares purchased, average price paid, remaining authorization). However, the filing does not discuss the price discipline around repurchases — a gap in the evidence. Source: KO 10-K filed 2026-02-20 → business/chunk5.
4. CEO Quincey James filed a Form 4 on 2026-05-11 (period of report: 2026-05-07). Transaction type was not determinable from indexed sections — likely a routine award or disclosure, not an open-market purchase. Source: KO 4 filed 2026-05-11 → form-4-insider-transaction-report.

**Financial trends**
5. Operating cash flow (TTM) is $14.63B on a $341B market cap — a 4.3% OCF yield. This is the right numerator for a concentrate-model business; FCF reported by yfinance ($3.13B) likely reflects capex and working capital timing and should not be taken at face value for this business model. Source: yfinance quality snapshot (verify against filing).
6. Organic revenue growth is measured by KO in concentrate sales volume (unit case equivalents) adjusted for acquisitions/divestitures. This is the correct metric to track; headline revenue can be distorted by bottler consolidations and FX. Source: KO 10-K filed 2026-02-20 → risk_factors/chunk3.

**Risk factors**
7. **IRS transfer pricing dispute (primary risk):** The Company is contesting a Tax Court ruling and continues to evaluate implications for several open tax years. The 3M-case precedent on blocked-income regulation creates meaningful uncertainty. A materially adverse outcome could be a multi-billion dollar liability. Source: KO 10-K filed 2026-02-20 → risk_factors/chunk17.
8. Environmental concerns around plastic bottles and water scarcity could increase production costs and require product reformulation — a recurring headwind, not a tail risk. Source: KO 10-K filed 2026-02-20 → business/chunk2.

### What's It Worth (Valuation)

**Primary method**: Forward P/E on normalized earnings + dividend yield cross-check

| Scenario | Assumptions | Fair Value | Upside/Downside |
|----------|------------|------------|--------------------|
| Bear | Adverse IRS outcome (~$2B+ tax hit), flat organic volume, 20x P/E on $3.00 EPS | $60 | -24% |
| Base | IRS settled/neutral, 2-3% organic growth, 22x P/E on $3.27 forward EPS | $72 | -9% |
| Bull | IRS resolution positive, FX tailwind, rerating to 26x on $3.27 EPS | $85 | +8% |

**Current price**: $78.66 as of 2026-05-12
**Base case fair value**: $72.00
**Margin of safety**: -9% (current price is 9% above base case — no margin of safety at current levels)

**Hurdle check**: At $78.66, earnings yield (trailing) = 4.0%. Plus ~3% dividend + ~1-2% buyback – ~2% multiple compression risk = ~5-6% total return. This does **not** clear the ORANGE regime hurdle of 10.3%. This is a Watchlist / patience position.

### Why Now (Catalyst / Patience Rationale)

No near-term catalyst. The bull case depends on IRS resolution (timing unknown) or a broader market rotation into defensive names during regime deterioration. If the regime moves to RED or DANGER, KO becomes more attractive both as a defensive asset and at lower prices. Target entry zone: below $72 (base case) or below $68 (20% margin of safety on base case). Do not chase.

---

## Kill Conditions

| # | Kill Condition | How to Monitor | Last Checked |
|---|---------------|----------------|--------------| 
| 1 | IRS/Tax Court issues adverse final ruling AND management discloses incremental tax liability >$1B | SEC 8-K filing (material announcement); clarion-sec-research 8-K index | 2026-05-14 |
| 2 | Organic unit case volume growth (ex-FX, ex-acquisitions) negative for 2 consecutive quarters | KO quarterly earnings press release; clarion-sec-research 10-Q | 2026-05-14 |
| 3 | Stock price exceeds $90 (>25% above base case fair value) — valuation fully priced even in bull scenario | Daily price via yfinance EquityStore | 2026-05-14 |

**Hard rule**: Kill conditions are written when the thesis is fresh and conviction is high. They exist precisely for the moments when conviction wavers and you need an objective framework. Do not weaken kill conditions retroactively.

---

## Health Scoring

| Component | Weight | Current Score | Notes |
|-----------|--------|---------------|-------|
| Valuation Safety | 25% | 30 | margin -12.0% at $80.64 vs base $72.00 |
| Business Health | 20% | 72 | 35% OPM, 43% ROE, $14.6B OCF; volume flat in Latin America; IRS dispute adds risk |
| Insider Alignment | 10% | 45 | Quincey James Form 4 filed 2026-05-11; transaction type unconfirmed; no open-market purchase signal |
| Catalyst Proximity | 10% | 28 | No near-term catalyst identified; IRS resolution is a wildcard with no timeline |
| Thesis Integrity | 25% | 60 | Concentrate moat is real and durable; volume growth flat; priced for perfection at current levels |
| Risk Environment | 10% | 60 | ORANGE regime, value bucket |
| **Overall** | **100%** | **50** | |

### Score → Action Mapping

| Score Range | Action | Description |
|-------------|--------|-------------|
| 0-39 | **EXIT** | Thesis is broken. Close position. |
| 40-54 | **REDUCE** | Thesis weakening. Trim to minimum. |
| 55-74 | **HOLD** | Thesis intact. Maintain position. |
| 75-100 | **ADD** | Thesis strong. Add on dips to fair value. |

**Current action: REDUCE** — Position is above base case fair value and does not clear the ORANGE regime hurdle. If shares held, trim to minimum allocation. Do not add at current price.

---

## Position Management

### Sizing Rules
- **Max position size**: 5% of portfolio (value bucket, single-name cap per ALLOCATION-POLICY.md)
- **Current size**: 0% (no shares held)
- **Target size**: 3-4% once price enters the add zone

### Entry/Exit Levels
- **Add zone**: Below $72 (at or below base case fair value)
- **Full position at**: Below $68 (~20% margin of safety on base case)
- **Trim zone**: Above $82
- **Exit at**: $90+ (above bull fair value) or kill condition triggered
- **Stop loss**: N/A — thesis-based exit only

### Options Strategy (if applicable)

Consider cash-secured puts at the $70 or $72.50 strike (30-60 DTE) to get paid while waiting for the entry price. If assigned, effective cost basis = strike – premium = improved entry. Do not sell puts above $75 — that removes the margin of safety.

---

## Monitoring Schedule

| Check | Frequency | Tool/Source | Last Run |
|-------|-----------|-------------|----------|
| Price vs levels | Daily | yfinance via EquityStore | 2026-05-12 |
| Kill conditions | Weekly | IRS news + 10-Q filings | 2026-05-12 |
| Filing changes | On filing | clarion-sec-research (8-K, 10-Q) | 2026-05-12 |
| Insider activity | Quarterly | clarion-sec-research (Form 4) | 2026-05-12 |
| Health score update | Monthly | clarion-thesis-monitor | 2026-05-12 |
| Thesis review | Quarterly | Re-read thesis, update evidence | 2026-05-12 |

---

## History

| Date | Event | Detail |
|------|-------|--------|
| 2026-05-08 | OPENED | Thesis scaffolded. No shares held. Watching for entry below $72. |
| 2026-05-08 | ACTION CHANGED | INITIAL → EXIT (Overall 6/100 — component data missing) |
| 2026-05-12 | THESIS UPDATED | Full SEC filing review completed (10-K, 10-Q, Form 4). Scored properly. |
| 2026-05-12 | ACTION CHANGED | EXIT → REDUCE (Overall 51/100 — above base case fair value, doesn't clear ORANGE hurdle) |

---

## Notes

**2026-05-12**: The yfinance FCF figure ($3.13B) looks wrong relative to OCF ($14.6B). Likely a capex or working capital timing artifact. Do not use the FCF figure from yfinance for this business — use OCF as the primary cash generation metric for a concentrate-model company. Verify against the 10-K cash flow statement.

**2026-05-12**: The dividend yield shown in yfinance as "270%" is a data error. PG's and KO's dividend yields are ~3% — the yfinance .info field is returning an incorrect value. Do not use that field.
---

## Second-Pass Eval — 2026-05-19

Re-ran `clarion-single-stock-eval` after broadened SEC index (PR #19) brought 87 indexed filings into scope (vs. 3 at original write-up) — 2 10-Ks (FY24, FY25) plus ~85 Form 4 / 8-K / DEF 14A / Schedule 13G accessions. **KO's filing volume is the second-highest among the active 9 (after HOOD).**

**Prior thesis state:** status=active · bucket=value · health_score=50 (low) · base_case_fv=**$72.0** · cost_basis=**null** (no recorded entry)
**Current price (yfinance):** $81.20 · 52w range $65.35–$82.66 (near 52w high) · **upside to base FV ≈ −11.3% (price is ABOVE FV)**
**Regime:** ORANGE (caution)

**Second-pass verdict:** Skip
**Change vs prior:** DOWNGRADED (price now 12.8% above base FV; value-bucket thesis cannot accept this entry)

### Moat
KO's actual moat — global distribution network, syrup-formula IP, brand portfolio — is not surfaced in this snippet pull. The indexed `business` sections returned generic chunks: legacy Aqua-Chem litigation ("KO 10-K filed 2026-02-20 → business/chunk4") and plastic-bottle environmental concerns ("KO 10-K filed 2026-02-20 → business/chunk2"). This is a similar pattern to IBM — the substantive moat discussion in KO's 10-K may be in sections the indexer didn't curate cleanly. **Data gap, not investment gap.** KO's moat is real and well-known outside the indexed sections (Buffett's 7%+ position in BRK validates that); but for the Analyst lens, the indexed evidence is thin.

### Management
Buyback discipline visible: Rule 10b-18 repurchase schedule disclosed standardly ("KO 10-K filed 2026-02-20 → business/chunk5") with average price paid per share — exactly the disclosure Buffett-style investors want. No new red flags. The DEF 14A (0000102909-26-000981) and many DEFA14A filings are now indexed for compensation/proxy review. 60+ Form 4 filings from filer CIK 0000021344 — extensive insider-transaction history queryable for any post-Senior-Mgr-Change pattern.

### Financials
Quality table reflects the iconic KO profile: operating margin 35.05%, profit margin 27.80%, ROE 43.37%. Concentrate vs. finished-product mix flagged in MD&A — "concentrate operations generate lower net operating revenues but higher gross profit margins than finished product operations" (paraphrased from KO 10-K filed 2026-02-20 → mdna/chunk0). **One quality concern:** FCF $3.12B on OCF $14.63B = 21% conversion — that's unusually low for KO (historical FCF/OCF runs 75–85%). This is either a yfinance reporting artifact, a recent capex spike, or working-capital noise. Worth verifying directly from the 10-K cash-flow statement before sizing decisions.

### Risks
Indexed risk_factors chunks pulled mostly accounting/derivative chunks ("KO 10-K filed 2026-02-20 → risk_factors/chunk14" — derivative carrying values; supply-chain-finance program — "KO 10-K filed 2026-02-20 → risk_factors/chunk5"). The substantive KO-specific risks (GLP-1 demand impact on sugar beverages, US obesity policy, EM currency exposure) are not surfaced in this pull. Another data-quality artifact.

### New evidence (since first write-up)
- 2 10-Ks (FY24, FY25) — base evidence captured but substantive sections under-indexed (see moat/risk gaps above)
- ~60 Form 4 filings (CIK 0000021344, KO's own filer ID) — extensive insider-transaction history; useful for sentiment read
- 15+ 8-Ks (0001950047 filer) — material events between 10-Ks
- DEF 14A (0000102909-26-000981) and many DEFA14A proxy soliciting materials — compensation and governance disclosures

### Recommendation
**Skip / no add.** The Analyst lens has to call this Skip: at $81.20 vs $72 base FV, the position is 12.8% above fair value with a 4.0% trailing earnings yield against a ~8.5–10% ORANGE hurdle. No margin of safety. The thesis is marked `active` with `cost_basis: null` — confirm whether this is held or watchlist-only. **If unheld:** wait for a meaningful pullback (toward $72 or below) before initiating. **If held:** route to Portfolio Manager for REDUCE / HOLD call based on cost basis. Equity vs. T-bills: T-bills win at this entry. **Action item:** verify the FCF/OCF anomaly from the FY25 10-K cash flow statement directly — if FCF conversion is materially below trend, the base FV needs a downward revision; if it's a reporting artifact, no change.
