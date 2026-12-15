# Thesis: ONON — Premium Running Brand Growing 30% While the Market Anchors on FX-Noise Earnings

---

## Metadata

```yaml
ticker: ONON
company: On Holding AG
bucket: value
status: active
opened: 2026-05-14
last_reviewed: 2026-09-17
health_score: 76
base_case_fair_value: 48.2
catalyst_date: 2026-11-11
cost_basis: 31.45
shares: 5
portfolio_weight: 1.3
kill_conditions:
- id: 1
  trigger: Gross margin below 60% in any quarterly filing
  severity: null
  monitor: clarion-sec-research search "gross margin" --tickers ONON on next 20-F or 6-K
  last_checked: '2026-09-17'
  status: clear
- id: 2
  trigger: Constant-currency revenue growth below 15% for two consecutive quarters
  severity: null
  monitor: clarion-sec-research search "net sales" --tickers ONON on next quarterly 6-K; compute cc growth from earnings release
  last_checked: '2026-09-17'
  status: clear
- id: 3
  trigger: FY gross-margin guidance cut below 62% or withdrawn (tariff absorption failing)
  severity: null
  monitor: Guidance section of next 6-K / earnings release via clarion-sec-research search "gross margin" --tickers ONON
  last_checked: '2026-09-17'
  status: clear
- id: 4
  trigger: CEO Hoffmann reduces holdings by >20% outside of a 10b5-1 plan
  severity: null
  monitor: clarion-sec-research index ONON --form 4 then search "reporting owner" --tickers ONON
  last_checked: '2026-09-17'
  status: clear
health_components:
- name: Valuation Safety
  weight: 25
  score: 90
  notes: margin +42.3% at $27.80 vs base $48.20
- name: Business Health
  weight: 20
  score: 72
  notes: Constant-currency revenue growth +21.6% (Q2) and +24% (H1) demonstrates sustained momentum; gross margin expanded
    to record 65.4% (+3.9pts) while absorbing new Section 301 tariffs; operating profit +78% YoY; DTC mix +26% YoY is margin-accretive.
    Balance sheet fortress ($550M net cash, 2.98x current ratio) provides buffer. Tariff exposure (90% Vietnam footwear production)
    is a monitored risk, but current evidence shows absorption.
- name: Insider Alignment
  weight: 10
  score: 75
  notes: Co-founders Bernhard and Coppetti each bought 65,000 shares open-market on 2026-08-17 at 52-week lows—genuine conviction
    signal. CEO Hoffmann's April 2026 sale was small (0.3% of holdings) and pre-planned per 10b5-1. No dilutive compensation
    mentioned. Recent founder buying at depressed prices is strongly aligned, though buying event is recent rather than sustained
    pattern.
- name: Catalyst Proximity
  weight: 10
  score: 75
  notes: catalyst 2026-11-11 (69d away)
- name: Thesis Integrity
  weight: 25
  score: 72
  notes: Core operational claims (record margins, operating leverage, FX convergence working) are intact and strengthened
    by Q2 results. Evidence is current (Q2 6-K filed 2026-08-11, reviewed 2026-09-03). Kill conditions originally triggered
    on reported metrics sensitive to FX noise; user-authorized re-underwrite to cc-based metrics (cc growth >15% × 2qtrs,
    GM guidance ≥62%) is transparent and defensible. However, original kill precision was imperfect, suggesting thesis construction
    could have separated reported vs operational metrics earlier.
- name: Risk Environment
  weight: 10
  score: 60
  notes: ORANGE regime, value bucket
valuation:
  bear:
    price: 25.28
    assumption: 15% revenue CAGR, 14% op margin, FY2027 revenue $4.13B, FY2027 EPS $1.58, 16x terminal multiple
  base:
    price: 48.2
    assumption: 25% revenue CAGR, 17% op margin, FY2027 revenue $4.88B, FY2027 EPS $2.41, 20x terminal multiple
  bull:
    price: 63.58
    assumption: 30% revenue CAGR, 20% op margin, FY2027 revenue $5.27B, FY2027 EPS $2.89, 22x terminal multiple
position:
  max_pct: 3
  target_pct: 2.7
  add_zone: $26–28
  full_position: $25–26
  trim_zone: '> $48'
  exit_trigger: fundamental kill condition triggered
  stop_loss: null
  options_strategy: Not recommended at this stage. The stock is near 52-week lows and the thesis depends on earnings recovery,
    not premium capture. Covered calls would cap upside at the wrong price. Revisit if the stock reaches $50+ (Trim Zone).
```

---

## Core Thesis

### What I Believe

On Holding AG is executing at an elite level in its core business — 30% revenue growth, gross margins expanding to 63.9%, operating profit nearly doubling — but reported earnings are depressed by foreign exchange losses from the strong CHF. The stock at $35.39 (forward P/E 16.15x, near 52-week lows) is pricing in execution failure while Q4 2025 results show the opposite. As the FX exposure is restructured (explicitly cited for Q1 2026) and DTC mix continues shifting favorably, reported earnings should converge with operating reality. The base case delivers an 11% CAGR and clears the 9.6% ORANGE regime hurdle; the bull case (sustained growth + full margin expansion) offers 20%+.

The market is anchoring on the FX-distorted net income line (-16%) rather than the signal: operating profit up 78%, gross margins at record highs, and a net-cash balance sheet. That is a mispricing worth owning at 3% portfolio weight per ORANGE regime constraints.

### Why I Believe It (Evidence)

1. **Operating profit nearly doubled while net income fell 16%** — FY2025 operating result CHF 377.0M (+78% vs CHF 211.6M in FY2024) while net income declined to CHF 203.7M from CHF 242.3M. The difference is almost entirely below the line: net financial result swung from +CHF 38.4M to -CHF 12.5M in Q4 alone (a CHF 50.9M swing). — ONON 20-F filed 2026-03-03 → filing-content/chunk17, chunk18

2. **Gross margin hit 63.9% in Q4 2025** — up from 62.1% in Q4 2024. Full year 62.8% vs 60.6%. This is pricing power and DTC mix shift working simultaneously. For context, Nike runs ~44-46%. — ONON 20-F filed 2026-03-03 → filing-content/chunk18

3. **FX restructuring underway** — The filing states: "we have started to restructure the foreign currency exposure as of Q1 2026 to reduce the impact of foreign exchange fluctuations." If effective, the single biggest headwind to reported earnings reverses. — ONON 20-F filed 2026-03-03 → filing-content/chunk20

4. **DTC channel growing faster than wholesale** — Q4 DTC net sales CHF 360.6M vs 296.2M (+21.7% YoY) and growing faster than wholesale. 38 owned retail stores in China across key cities. DTC captures full retail price and is margin-accretive. — ONON 20-F filed 2026-03-03 → filing-content/chunk15, chunk32

5. **Fortress balance sheet** — $1.09B cash, $541.9M debt = ~$550M net cash. Current ratio 2.98. No liquidity risk. This balance sheet is a competitive advantage in an uncertain tariff/consumer environment. — yfinance fundamentals as of 2026-05-14

6. **Insider selling is noise, not signal** — CEO Martin Hoffmann sold 4,150 Class A shares at $35.84 weighted average on April 27, 2026, but this was pursuant to a Rule 10b5-1 trading plan adopted May 30, 2025. Post-transaction holdings: 1,385,099 shares — a sale of 0.3% of holdings. — ONON Form 4 filed 2026-04-28 → form-4-insider-transaction-report

7. **Manufacturing concentration and tariff risk** — 90% of footwear produced in Vietnam, 10% in Indonesia; ~65% of apparel in Indonesia. Tariff exposure is flagged explicitly as a risk factor. — ONON 20-F filed 2026-03-03 → filing-content/chunk7, chunk12

### What's It Worth (Valuation)

**Primary method**: Forward P/E with scenario-based EPS growth and margin assumptions

| Scenario | Revenue CAGR | Op Margin | FY2027 Revenue | FY2027 EPS | Terminal Multiple | Fair Value | CAGR from $35.39 |
|----------|-------------|-----------|----------------|------------|-------------------|------------|-------------------|
| Bear | 15% | 14% | $4.13B | $1.58 | 16× | $25.28 | −10% |
| Base | 25% | 17% | $4.88B | $2.41 | 20× | $48.20 | +11% |
| Bull | 30% | 20% | $5.27B | $2.89 | 22× | $63.58 | +22% |

**Current price**: $35.39 as of 2026-05-14 (yfinance live)
**Margin of safety**: ~27% (base case $48.20 vs $35.39)
**Hurdle clearance**: Base case 11% CAGR clears 9.6% ORANGE hurdle. Bear case does not.

**Cross-check — FCF yield vs hurdle**:
- FCF (TTM) $311.6M → FCF yield 2.6% — well below 9.6% hurdle
- This is a growth-dependent thesis. The current FCF yield does not support the position without growth.
- Owner earnings (~OCF - maintenance capex) ~$350M → 3.0% yield

**Cross-check — analyst consensus**: 26 analysts, consensus Buy, mean target $53.89 (52% upside). Forward P/E 16.15×.

### Why Now (Catalyst / Patience Rationale)

The stock is down 42% from its 52-week high ($61.29) and trading near its 52-week low ($31.41) while the business just posted record operating performance. The forward P/E of 16.15× is the lowest ONON has traded at as a public company.

The near-term catalyst is the convergence of reported earnings with operating reality. If the FX restructure works (cited in the filing for Q1 2026), reported net income should snap back sharply — and the market will no longer be able to ignore the underlying business momentum.

Secondary catalysts: APAC revenue acceleration, apparel scaling, LightSpray production hitting targets at the Zurich facility. Each of these is a binary option with asymmetric upside.

---

## Kill Conditions

| # | Kill Condition | How to Monitor | Last Checked |
|---|---------------|----------------|--------------|
| 1 | Gross margin below 60% in any quarterly filing | `clarion-sec-research search "gross margin" --tickers ONON` on next 20-F or 6-K | 2026-09-03 |
| 2 | Constant-currency revenue growth below 15% for two consecutive quarters | `clarion-sec-research search "net sales" --tickers ONON` on next quarterly 6-K; compute cc growth from earnings release | 2026-09-03 |
| 3 | FY gross-margin guidance cut below 62% or withdrawn (tariff absorption failing) | Guidance section of next 6-K / earnings release | 2026-09-03 |
| 4 | CEO Hoffmann reduces holdings by >20% outside of a 10b5-1 plan | `clarion-sec-research index ONON --form 4` then `search "reporting owner" --tickers ONON` | 2026-09-03 |

**Hard rule**: Kill conditions are written when the thesis is fresh and conviction is high. They exist precisely for the moments when conviction wavers and you need an objective framework. Do not weaken kill conditions retroactively.

**Re-underwrite provenance (2026-09-03)**: Kills #2 and #3 above are rewritten versions of the originals ("reported revenue growth <15% × 2 qtrs" and "new/expanded Vietnam-Indonesia tariffs"), both of which TRIGGERED as written and produced an EXIT verdict that was surfaced to the operator. This is an explicit override-and-re-underwrite by user directive ("fundamental kills only"), not a silent weakening: the original triggers, the EXIT verdict, and the override are all preserved in History. Rationale — the reported-growth kill fired on FX noise while cc growth ran +21.6%, and the tariff kill fired on policy imposition while the fundamentals (record 65.4% GM, raised guide) showed full absorption. The rewritten kills track the same risks at the fundamental layer. The $30 price stop is removed; risk is now controlled by the 3% position cap.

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

---

## Position Management

### Sizing Rules
- **Max position size**: 3% of portfolio (ORANGE regime cap per ALLOCATION-POLICY.md; the operator directive 2026-09-03: keep under 3%)
- **Current size**: 5 shares @ $31.45 basis ≈ 1.3% of portfolio
- **Target size**: up to 10 shares ≈ 2.7% (5 held + up to 5 added on the ladder below)

### Entry/Exit Levels (re-underwritten 2026-09-03 @ $27.80)
- **Add zone**: $26–28 (52-week-low zone; fwd P/E ~13×)
- **Full position at**: $25–26 (bear-case fair value $25.28 / 2024 shelf low $25.78 confluence; 10 shares total)
- **Trim zone**: Above $48 (base-case fair value $48.20)
- **Take profit**: Above $63 (bull case achieved; re-evaluate)
- **Stop loss**: None — removed 2026-09-03 per "fundamental kills only" directive. Exit is driven by the four fundamental kill conditions; downside is bounded by the 3% size cap, not a price stop.

### Technical levels (tactical, 2026-09-03 — clarion-stock-signals + bar analysis)
- No active engine signal (long-only engine; RSI 28.5, below all SMAs — downtrend intact, adds are counter-trend by design)
- Support under price: $27.56 (52-wk low, 09-02) → $25.78 (2024 shelf low) → $25.28 (bear-case FV) → $24.56 (lower Bollinger) → $23.41 (Oct-2023 low)
- Overhead supply: $34–38 carries the year's heaviest volume (~470M shares) — first real resistance
- ATR14 $0.97 (~3.5%/day); 10 consecutive sessions of lower lows on moderate volume — orderly bleed, no capitulation flush yet

### Options Strategy (if applicable)

Not recommended at this stage. The stock is near 52-week lows and the thesis depends on earnings recovery, not premium capture. Covered calls would cap upside at the wrong price. Revisit if the stock reaches $50+ (Trim Zone).

---

## Monitoring Schedule

| Check | Frequency | Tool/Source | Last Run |
|-------|-----------|-------------|----------|
| Price vs levels | Daily | yfinance via EquityStore | 2026-05-14 |
| Kill conditions | Weekly | `clarion-sec-research search`, web monitoring | 2026-05-14 |
| Filing changes | On filing | `clarion-sec-research index` + `search` | 2026-05-14 |
| Insider activity | Monthly | `clarion-sec-research index ONON --form 4` | 2026-05-14 |
| Health score update | Monthly | `clarion-thesis-monitor` | |
| Thesis review | Quarterly | Re-read thesis, update evidence | |

---

## History

| Date | Event | Detail |
|------|-------|--------|
| 2026-05-14 | OPENED | Initial thesis written. Price $35.39. Forward P/E 16.15×. Verdict: ADD — cautious sizing. ORANGE regime, 9.6% hurdle. |
| 2026-08-11 | FILLED | 5 shares @ $31.45 (~1.3% of NLV). Status draft → active. Recorded 2026-09-03 during ledger reconciliation — position had been held since Aug 11 with thesis still marked draft. |
| 2026-09-03 | REVIEWED | Full refresh vs Q2 2026 6-K (filed 2026-08-11). Price $27.80 — BELOW $30 stop-loss. Kill #2 TRIGGERED as written: reported net sales growth Q1 +14.5%, Q2 +13.5% (two consecutive quarters <15%); constant-currency was +26.5%/+21.6%. Kill #3 TRIGGERED as written: July 2026 Section 301 tariffs (IEEPA tariffs struck down 2026-02-20; CHF 27.9M refund received by 08-11, recognized Q3). Kills #1/#4 clear: GM 65.4% record; no Hoffmann sales — co-founders Bernhard + Coppetti each BOUGHT 65,000 shares 2026-08-17 (open-market, code P). Verdict: EXIT per written discipline (2 kills + stop breach), 48-hour review window; override path = exit-and-re-underwrite with cc-based kill conditions, not retroactive weakening. Decision to the operator. |
| 2026-09-03 | ACTION CHANGED | INITIAL → EXIT (2 kill condition(s) triggered — EXIT overrides the 20/100 score-derived action (EXIT).) |
| 2026-09-03 | USER OVERRIDE | the operator elects to HOLD despite EXIT verdict. Rationale: growth intact on constant-currency basis (Q2 +21.6%, H1 +24.0% cc) and co-founders Bernhard + Coppetti each bought 65,000 shares open-market 2026-08-17. Kill conditions #2/#3 remain TRIGGERED as written — not weakened. Override scope: "hold a little longer" — re-underwrite with cc-based kill conditions still pending. Action: EXIT → HOLD (user override). |
| 2026-09-03 | RE-UNDERWRITTEN | Green light from the operator: fundamental kills only, position capped <3%. Kill #2 rewritten reported→constant-currency growth (<15% cc × 2 qtrs; cc Q1 +26.5% / Q2 +21.6% → CLEAR). Kill #3 rewritten tariff-imposition→GM-guidance (<62% or withdrawn; guide raised to ≥65% → CLEAR). $30 price stop REMOVED — risk controlled by 3% size cap. Levels reset at $27.80: add zone $26–28, full 10 sh at $25–26, trim >$48. YAML/prose contradiction ($30–35 vs $36–50) resolved — both now agree. Add ladder for up to 5 more shares issued per DEPLOYMENT-CHECKLIST. |
| 2026-09-03 | ACTION CHANGED | EXIT → ADD (Overall 76/100 → ADD) |

---

## Notes

**2026-05-14** — The 20-F (filed 2026-03-03) covers FY2025 ended Dec 31, 2025. ONON is a Swiss foreign private issuer, so it files 20-F annually rather than 10-K. Next filing to watch: Q1 2026 results (expected as 6-K or earnings release) — this will show whether the FX restructure is working and whether gross margins sustained above 63%.

**2026-05-14** — The main bear case risk is a tariff shock on Vietnam/Indonesia manufacturing. 90% of footwear is produced in Vietnam. This is a binary tail risk that the filing explicitly flags. Monitor trade policy developments closely.

**2026-05-14** — The stock has a beta of 2.09 — roughly twice the market's volatility. Expect 20-40% drawdowns in a broad risk-off event. Position sizing (3% max) accounts for this.

**2026-09-03** — Refresh pass (Q2 2026 6-K, filed 2026-08-11, read raw from EDGAR — indexed 20-F extraction is empty pending reindex). The operational thesis is *more* true, the written thesis is killed anyway:
- Q2 net sales CHF 850.3M, +13.5% reported / **+21.6% cc**; H1 +14.0% / +24.0% cc. Growth gap is entirely FX + deliberate wholesale discipline (wholesale +4.8%, DTC +26.0%; DTC now 45.7% of sales).
- **Gross margin 65.4%** (up 3.9pts, record) *while absorbing US tariffs and excluding any tariff refunds*. FY26 GM guide raised to ≥65%. Adj EBITDA margin 19.8%.
- **The FX-convergence catalyst fired**: net financial result Q2 +6.3 vs −140.1 prior year; net income margin 12.3%; adjusted diluted EPS CHF 0.35 vs (0.09). This was the thesis's central claim and it happened — yet the stock fell to 52-wk lows anyway, because reported *top-line* deceleration (13.5%) became the market's new anchor. Right thesis, wrong kill-condition metric.
- Tariffs: IEEPA tariffs invalidated by Supreme Court 2026-02-20 (CHF 55.6M paid; 27.9M refund received by 08-11, Q3 recognition), but **new Section 301 tariffs imposed July 2026**. Kill #3 triggers on the letter; margin evidence says absorbed so far.
- Insiders: co-founders Olivier Bernhard and Caspar Coppetti each bought **65,000 shares open-market on 2026-08-17** (post-Q2-selloff). New CFO Frank Sluis (first quarter). No Hoffmann sales.
- Valuation at $27.80: fwd P/E 13.4×, consensus target $44.52. Bear case ($25.28) nearly marked.
- File contradiction found: YAML `full_position: $30–35` vs prose "Full position at $36–50". YAML governs the monitor; contradiction left visible here for the re-underwrite to fix.