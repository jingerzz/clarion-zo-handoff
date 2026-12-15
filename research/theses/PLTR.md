# Thesis: PLTR — Valuation short: the market pays 51x forward sales for deceleration it has already scheduled

---

## Metadata

```yaml
ticker: PLTR
company: Palantir Technologies Inc.
bucket: short
status: active
opened: 2026-08-12
last_reviewed: 2026-09-17
health_score: 59
cost_basis:
  shares: 1
  price: 184.86
  date: '2026-08-27'
base_case_fair_value: 105.0
kill_conditions:
- id: 1
  trigger: Growth re-acceleration — two consecutive quarters where YoY revenue growth exceeds the prior quarter's YoY rate
    (deceleration thesis falsified)
  severity: null
  monitor: quarterly 10-Q/8-K via clarion-sec-research; yfinance quarterly revenue
  last_checked: '2026-09-17'
  status: clear
- id: 2
  trigger: Price closes above $210 — decisively above the 52-week high ($207.52); stop-loss
  severity: null
  monitor: yfinance daily via clarion-thesis-monitor
  last_checked: '2026-09-17'
  status: clear
- id: 3
  trigger: NTM P/S falls below 20x — earnings growth normalized the valuation without the price target being hit; short thesis
    played out
  severity: null
  monitor: yfinance price + consensus NTM revenue, monthly
  last_checked: '2026-09-17'
  status: clear
- id: 4
  trigger: Regime shifts GREEN with SPY at new highs — macro tailwind for shorts gone
  severity: null
  monitor: clarion-regime-check
  last_checked: '2026-09-17'
  status: clear
health_components:
- name: Valuation Safety
  weight: 25
  score: 20
  notes: margin -38.7% at $171.28 vs base $105.00 (price far above fair value — that is the short)
- name: Business Health
  weight: 20
  score: 95
  notes: Q2 FY26 revenue +93%, US commercial +149%, NDR 157%, 47% GAAP op margin — best-executing large cap in the market;
    this is the risk to the short
- name: Insider Alignment
  weight: 10
  score: 30
  notes: Karp sold 397,744 Class A 2026-05-20; Dir. Moore $2.1M 2026-07-15; insiders hold only 3.5%
- name: Catalyst Proximity
  weight: 10
  score: 70
  notes: Multiple compression already dominated for 7 months (Dec 2025–Jul 2026, -29% YTD despite beats); consensus embeds
    FY27 decel to ~49%
- name: Thesis Integrity
  weight: 25
  score: 75
  notes: Empirically supported (compression despite flawless execution) but Q2 blowout +40%/week showed squeeze risk; sizing
    must stay defined-risk
- name: Risk Environment
  weight: 10
  score: 65
  notes: ORANGE regime, short bucket
valuation:
  bear:
    price: 70
    assumption: FY27 growth fades to 35-40% ($10.5-11B), re-rate to 12-15x fwd sales (Jefferies $70)
  base:
    price: 105
    assumption: Consensus FY27 revenue $12.17B at 20x EV/S ≈ $243B EV + $9.2B net cash ≈ $105/share
  bull:
    price: 245
    assumption: Growth holds 60%+, market keeps paying 45-50x fwd sales; ATH $207.52 breaks and runs
position:
  max_pct: 3
  target_pct: 1.6
  add_zone: $185-200 (short into strength; no entry below $185)
  full_position: Above $200
  trim_zone: Below $120 (cover into weakness)
  exit_trigger: Base case $105 reached, or any kill condition
  stop_loss: $210 (close above)
  notes: Filled 2026-08-27 — short 1 share @ $184.86 (~1.6% NLV), inside the $185-200 entry band. 3% single-short cap respected.
  entry: 184.86
  target: 105
```

---

## Core Thesis

### What I Believe

Palantir at $171 is priced for something no large software company has ever delivered: indefinite hyper-growth at a $412B market cap. The stock trades at 147x trailing earnings, 67x trailing sales, ~51x FY26 guided sales, and 154x EV/EBITDA — the most expensive large-cap valuation in the market — while **consensus itself already schedules the deceleration**: FY26 revenue +83% ($8.19B) fading to +49% ($12.17B) in FY27. This is not a fraud short or a business-quality short. The business is exceptional. It is a valuation short: the multiple assumes the deceleration won't happen, while the company's own guidance math says it will.

The empirical anchor is that this compression already ran once, recently, and against flawless execution. From December 2025 (forward P/E above 240) to mid-July 2026, PLTR fell roughly 29% YTD **while beating and raising every single quarter** — eleven consecutive quarters of accelerating revenue growth couldn't outrun the multiple. Multiple compression dominated execution for seven months. The Q2 blowout (Aug 3) and the +40%-in-a-week squeeze reversed that move and reset the entry; it did not repeal the arithmetic. At ~2.5B fully diluted shares (dilution ~3.9%/yr), even the bull consensus FY27 EPS of $2.31 puts the stock at 74x earnings two years out.

The short works if growth follows the path consensus already projects and the multiple re-rates toward what other elite software franchises command (Microsoft ~11x sales, CrowdStrike ~20x). It does not require the business to stumble — only for the market to price the deceleration it has already scheduled.

### Why I Believe It (Evidence)

**Valuation vs. embedded deceleration**

1. **Consensus embeds the decel; the multiple ignores it.** FY26 consensus revenue $8.19B (+83%) fading to FY27 $12.17B (+49%), against a $412B market cap — ~51x FY26 and ~34x FY27 sales. Trailing P/E 146.4, forward P/E 74.0, EV/EBITDA 154.5 (yfinance, 2026-08-12). No large cap has sustained these multiples through a growth downshift.
2. **The compression already happened once.** Dec 2025 forward P/E >240 → stock -29% YTD by mid-July 2026 despite beat-and-raise quarters (stock -7.8% over the trailing year even after the Q2 squeeze). Execution was perfect; the multiple compressed anyway.
3. **Remaining deal value is large but finite against the cap.** Total remaining deal value was $11.2B as of Dec 31, 2025 — $6.8B commercial, $4.4B government. The entire contracted book is ~2.7% of the market cap. Source: PLTR 10-Q filed 2026-05-05 → mdna/chunk0.

**Business quality (works against the short — stated honestly)**

4. **Q2 FY2026 was a blowout.** Revenue $1.94B +93% YoY; US commercial +149% to $764M; US government +90% to $809M; NDR 157% (+700bps sequential); TCV booked $3.37B +49%; FY26 guide raised from $7.65B to $8.15-8.16B; adjusted FCF guide $4.5-4.7B. Eleven straight quarters of accelerating growth. Source: PLTR 8-K filed 2026-08-03 (Q2 earnings release); PLTR 10-Q filed 2026-08-04.
5. **The moat is real.** Customer acquisition targets "large-scale, hard-to-execute opportunities at large government and commercial institutions" with high installation costs creating switching friction. Source: PLTR 10-K filed 2026-02-17 → business/chunk1. GAAP operating margin 47%, profit margin 49%, $9.4B cash against $0.2B debt.

**Management, alignment, and supply of stock**

6. **Insiders are sellers at scale.** CEO Karp sold 397,744 Class A shares on 2026-05-20; Director Moore sold $2.1M on 2026-07-15 with ~48K more planned. Insiders hold only 3.49% of the float. The buyback authorization is $1.0B — 0.24% of the market cap — and existed while share count grew from 2.227B to 2.403B in 24 months (+7.9%). Source: PLTR 10-K filed 2026-02-17 → mdna/chunk20 (Share Repurchase Program); Form 4 filings.
7. **SBC is the engine of dilution.** Stock-based compensation runs ~$265M/quarter, excluded from all "adjusted" metrics, with performance RSUs granted against internal goals. Source: PLTR 10-K filed 2026-02-17 → financial_statements/chunk6.

**Contract fragility beneath the growth**

8. **Customers can leave for convenience.** "If one or more of our customers terminate their contracts with us, whether for convenience, for default… or for other reasons specified in our contracts" — government contracts in particular carry termination-for-convenience clauses, and government was still 51% of Q2 revenue. Source: PLTR 10-Q filed 2025-11-04 → risk_factors/chunk1.
9. **The company's own risk language is unequivocal**: "Investing in our Class A common stock involves a high degree of risk." Repeated verbatim in every filing including the most recent. Source: PLTR 10-Q filed 2026-08-04 → risk_factors/chunk0.

**Street corroboration (context, not evidence)**

10. Jefferies $70 (Underperform, "heroic durability" required), RBC $90 (Underperform), Morningstar FV $153 with Very High Uncertainty — even the *generous* independent FV sits 12% below market. Mean target $191.68 vs Morgan Stanley bull case $382: the dispersion itself is the tell.

### What's It Worth (Valuation)

**Primary method**: Forward EV/Sales re-rating against the consensus growth path, cross-checked with forward P/E.

| Scenario | Assumptions | Fair Value | Upside/Downside |
|----------|------------|------------|-----------------|
| Bear (short's best case) | FY27 growth fades to 35-40% ($10.5-11B revenue); re-rates to 12-15x forward sales as decel is priced | $70 | -59% |
| Base | Consensus FY27 revenue $12.17B holds; 20x EV/S (elite-software ceiling) ≈ $243B EV + $9.2B net cash, ~2.5B diluted shares | $105 | -39% |
| Bull (risk to the short) | Growth holds 60%+; market keeps paying 45-50x forward sales; ATH breaks | $245 | +43% |

**Current price**: $171.28 as of 2026-08-12
**Margin (base case vs price)**: -38.7% — the price sits 63% above base-case fair value. For the short: ~39% to target against ~22% to the $210 stop, R/R ≈ 1.8:1 at current price, improving to ≈ 2.7:1 on entry at $185-200.

### Why Now (Catalyst / Patience Rationale)

The catalyst is arithmetic, not an event: every quarter that lands on the consensus path mechanically shrinks the growth rate the multiple must justify (FY26 +83% → FY27 +49% → FY28 ~35%). The seven-month tape from December 2025 to July 2026 proved compression can dominate even perfect execution. The Q2 squeeze (+40% in a week, ~$3B of short losses) reset the price 30% higher without changing the math — that is what makes this an *entry window into strength*, not a chase. Short interest is only 3.2% of float, so the squeeze fuel is largely spent. Discipline: no entry below $185; the trade is shorting euphoria, not momentum.

---

## Kill Conditions

| # | Kill Condition | How to Monitor | Last Checked |
|---|---------------|----------------|--------------|
| 1 | Growth re-acceleration: two consecutive quarters where YoY revenue growth exceeds the prior quarter's YoY rate | Quarterly 10-Q/8-K via clarion-sec-research; yfinance | 2026-08-12 |
| 2 | Price closes above $210 (decisively above 52-wk high $207.52) — stop-loss | yfinance daily via clarion-thesis-monitor | 2026-08-12 |
| 3 | NTM P/S < 20x — growth normalized the valuation; thesis played out | yfinance + consensus NTM revenue, monthly | 2026-08-12 |
| 4 | Regime shifts GREEN with SPY at new highs — macro tailwind for shorts gone | clarion-regime-check | 2026-08-12 |

**Hard rule**: Kill conditions are written when the thesis is fresh and conviction is high. They exist precisely for the moments when conviction wavers and you need an objective framework. Do not weaken kill conditions retroactively.

---

## Health Scoring

| Component | Weight | Current Score | Notes |
|-----------|--------|---------------|-------|
| Valuation Safety | 25% | 20 | Margin -38.7% at $171.28 vs base $105 (long-convention scoring; the gap IS the short) |
| Business Health | 20% | 95 | +93% revenue, NDR 157%, 47% GAAP OPM — the risk to the short |
| Insider Alignment | 10% | 30 | Karp 397K sale May, Moore July; 3.5% insider hold; token buyback vs 3.9%/yr dilution |
| Catalyst Proximity | 10% | 70 | Decel already scheduled by consensus; compression precedent Dec–Jul |
| Thesis Integrity | 25% | 75 | Coherent, empirically anchored; Q2 squeeze proves timing risk |
| Risk Environment | 10% | 65 | ORANGE — short bucket permitted |
| **Overall** | **100%** | **59** | HOLD band — valid thesis, entry discipline governs |

### Score → Action Mapping

| Score Range | Action | Description |
|-------------|--------|-------------|
| 0-39 | **EXIT** | Thesis is broken. Close position. |
| 40-54 | **REDUCE** | Thesis weakening. Trim to minimum. |
| 55-74 | **HOLD** | Thesis intact. Maintain position. |
| 75-100 | **ADD** | Thesis strong. Add on dips to fair value. |

*Short-book convention (per SOXX/DRAM): components are scored long-style — a low Valuation Safety score and a high Business Health score are what a live valuation short looks like. Read the Overall as thesis health, not long attractiveness.*

---

## Position Management

### Sizing Rules
- **Max position size**: 3% of NLV max loss ($315 on NLV $10,509.79) — single-short cap
- **Current size**: 0% — no position
- **Target size**: ~1.6% (1 share short) or defined-risk put spread with max loss ≤ $315

### Entry/Exit Levels
- **Add zone**: $185-200 (short into strength — no entry below $185)
- **Full position at**: above $200
- **Trim zone**: below $120 (cover into weakness)
- **Exit at**: $105 (base case reached) or kill condition
- **Stop loss**: $210 close

### Options Strategy (if applicable)

Preferred expression given squeeze risk: defined-risk bear put spread, 60-120 DTE, short-side strike near base-case waypoints ($140-150), long strike sized so net debit ≤ $315. Avoid naked short stock beyond 1 share — Q2 proved a +40%/week squeeze is live risk. Roll or close at 21 DTE; never add to a losing spread.

---

## Monitoring Schedule

| Check | Frequency | Tool/Source | Last Run |
|-------|-----------|-------------|----------|
| Price vs levels | Daily | yfinance via EquityStore | 2026-08-12 |
| Kill conditions | Weekly | varies per condition | 2026-08-12 |
| Filing changes | On filing | clarion-sec-research | 2026-08-12 |
| Insider activity | Weekly | Form 4 via clarion-sec-research | 2026-08-12 |
| Health score update | Monthly | clarion-thesis-monitor | |
| Thesis review | Quarterly | Re-read thesis, update evidence | |

---

## History

| Date | Event | Detail |
|------|-------|--------|
| 2026-08-12 | OPENED | Thesis written at $171.28. Verdict SHORT (watchlist — no position). Entry discipline: short into strength $185-200 only; 1 share or ≤$315 defined-risk spread. Base target $105, stop $210. |
| 2026-08-27 | FILLED | Short opened: 1 share @ $184.86 — inside the $185-200 entry band per thesis discipline. Status watchlist → active. Stop $210 (kill condition #2), base target $105. Recorded 2026-09-03 during ledger reconciliation. |
| 2026-09-03 | REVIEWED | Moat pressure-test vs Burry corpus + competition evidence (pltr-findings.md, three-name-review project). Price $169.46 (+8.3% on the short). All 4 kill conditions clear — regime ORANGE (kill #4 needs GREEN + SPY highs); growth still accelerating (Q2'26 +93%), so kill #1's two-quarter clock starts with the Q3'26 print (~Nov). Verdict: thesis REMAINS a valuation short — the moat-erosion argument is not yet strong enough to carry it (zero named commercial replacements; Maven swapped the model, kept the platform; NDR 157%). New bear evidence adopted from filings: $5.6B non-cancelable 10-yr cloud minimums (Mar 2026 amendment, to 2036), 29.6% equity overhang + 5%/yr evergreen, DSO 73→88 days. Warning honestly logged: the deceleration premise is running backwards — FY26 guidance raised 3x (+61%→+82%). |
| 2026-09-15 | REVIEWED — evidence pack (PM) | Cover-vs-hold evidence build at the operator's direction; price $173.31 (+6.2% on the short). **Verdict: HOLD through the Nov print, stop $210 hard.** (1) Deceleration engine: YoY growth accelerated 4 straight qtrs (62.8%→70.0%→84.7%→92.8%) but sequential RPO growth collapsed post-Q4 (+58%→+9.8%→+8.9%; RPO $4.9B, Q2 10-Q) — bookings corroborate the consensus decel schedule (Q3 +84%, Q4 +75%, FY27 +49%). (2) Base rates (5-name >40x P/S cohort, SEC XBRL): post-multiple-peak median 12m return −51%, median maxDD −83%, while next-12m revenue grew +46–170% — compression beats execution, confirmed. PLTR is 13 months past its own multiple peak (134.8x 2025-08-12 → 72.4x) with price only −7% — the outlier so far. $105 target = full compression to ~20x FY27 sales (SNOW/DDOG landed at 21–22x TTM). (3) Squeeze/carry: SI 65.1M sh (3.0% float, 1.44 DTC), falling — low crowding, cheap carry. (4) Insiders: $125.5M sold since 6/1 (Karp $86.1M, Sankar $29.5M), zero buys, all 10b5-1. (5) KC1 drafting defect flagged: literal wording is already true on trailing data — operative reading (per 9/3 review) is the two-quarter clock starting at the Q3'26 print; **needs Architect re-spec before Nov**. Pre-print checklist: cover if Q3 YoY ≥ 92.8% (re-acceleration confirmed) or stop $210; hold if decel begins on schedule (≤ ~84%). Cover triggers reaffirmed: NTM P/S < 20x · target $105 · stop $210. |

---

## Notes

**2026-09-03 — Moat review (the operator's challenge: "the moat is not strong… prove me wrong").** Full evidence file: `clarion/projects/three-name-review-2026-09/pltr-findings.md`. The honest verdict is *split*:

*Where the operator is partially proven wrong (the moat is holding today, on every measurable):* Zero named commercial customers have replaced Palantir with a foundation-model stack or in-house build — searched directly and hard. Every confirmed loss (UK MHCLG, NYC H+H, France DGSI, Met Police, Greater Manchester) is public-sector, politically driven, narrow-scope. The Maven episode is the cleanest natural experiment: the Pentagon ordered Claude ripped out of Palantir's flagship — the model was swapped, the platform stayed, Palantir remained prime. NDR rose 139%→150%→157%; $428M of the $437M Q2'26 government revenue increase came from pre-existing customers (10-Q); revenue +93% vs customer count +24% = expansion, not logo-chasing. Anthropic's Claude for Government literally rides on Palantir's FedRAMP boundary — a dependency, not a displacement.

*Where the operator's instinct is supported (the attack vector is real, on a 3–5 year fuse):* OpenAI's DeployCo acquired Northslope — a Palantir Vanguard Elite channel partner — and tripled its FDE org; Anthropic's $1.5B "Ode" JV (Blackstone/H&F/Goldman) sells FDE-style deployment into the mid-market; Microsoft Fabric IQ is an explicit ontology-layer play (the most credible platform competitor found); HSBC's downgrade thesis is precisely the operator's ("embedding engineers is no longer unique" — primary note unverified); Anduril now primes NGC2 with Palantir subordinated. The boutique AI-implementation category (where Elendil Labs competes) is confirmed real and growing ~26%/yr. Two-tier read: government moat durable (10-15yr), commercial moat contestable — but the erosion has produced no named casualty yet, so it cannot yet carry a thesis.

*On Burry:* he DID attack the moat directly ("obstruction of data transfer"; "Anthropic is eating $PLTR's lunch" — which he deleted after it moved the stock −7.3%), but the moat leg is his weakest-sourced. Use his verified claims, not his headlines: ✅ non-cancelable infra commitments tripled $1.76B→**$5.6B** in one March 2026 amendment (10-yr minimums $268M→$979M/yr to Feb 2036 — fixed cost against a growth-stall, invisible in RDV/RPO); ✅ DSO deteriorated 73→85→88 days (fact verified, interpretation contested — H1'26 OCF was 59% of revenue); ✅ 29.6% equity overhang with a 5%/yr no-vote evergreen and 121.8M founder options at $11.38 strike (~$18.9B ITM) under a plan never approved by shareholders. ❌ FALSE: the "$912M bet" (premium was $9.2M — Burry corrected it himself); ❌ the depreciation thesis names ORCL/META/MSFT/AMZN/GOOG/NVDA — never PLTR (no owned compute). Scion deregistered as an adviser effective 2025-11-10 — no 13Fs since; he covered ~half the put position at ~$107 in June 2026; his fair-value numbers are internally inconsistent ($46 → "well under $50" → "under $1").

*Net:* the short stays founded on VALUATION (the original spec) — do not re-found it on moat erosion. New filing-level bear ammunition adopted: the $5.6B cloud minimums, 63% of RDV cancelable (RDV $13.1B vs RPO $4.9B), government appropriation rights over work product, and the dilution overhang. Honest warning: the deceleration premise is running backwards — FY26 guide raised three times (+61%→+71%→+82%), 12 straight quarters of Rule-of-40 expansion. Kill #1's two-consecutive-quarter clock effectively starts at the Q3'26 print (~early Nov). The Sep 2 −5.8% move was sector rotation (IGV −2.6%, PANW −9.3%, MDB −13.6% while SPY rose), not name-specific — no 8-K.

**2026-08-12** — Thesis published in the week after the Q2 blowout squeeze (+40% in 7 days, ~$3B short losses marked). This is deliberately a *watchlist* short: price ($171.28) is below the add zone ($185-200). The discipline that matters most here is refusing to short weakness after a squeeze exhausts — wait for strength. Prior footprint: 2026-05-27 value screen ranked PLTR #34 (composite 58.6 at $136.60); no thesis, no page, no index before today. SEC index now covers 10-K FY2025, three 10-Qs (Nov-25, May-26, Aug-26), Q2 8-K; DEF 14A + Form 4s still indexing on local Ollama.

**2026-09-15 — Cover-vs-hold evidence pack (Portfolio Manager, at the operator's direction).** Five workstreams run to strengthen the body of evidence for covering vs holding. Position: short 1 sh @ $184.86, price $173.31, +6.2% unrealized.

*1. Deceleration confirmation (indexed 10-Qs — the thesis engine).* Quarterly revenue: Q2'25 $1,003.7M → Q3'25 $1,181.1M → Q4'25 $1,406.8M → Q1'26 $1,632.6M → Q2'26 $1,935.5M. YoY growth by quarter: +62.8% → +70.0% → +84.7% → +92.8% — four consecutive quarters of *acceleration*. The forward-looking counterweight is in the bookings: sequential RPO growth collapsed after the Q4'25 step-up — $2.6B (9/30/25) → $4.1B (12/31/25, +58%) → $4.5B (3/31/26, +9.8%) → $4.9B (6/30/26, +8.9%) (all from indexed 10-Qs/10-K). RPO at ~$4.9B against TTM revenue of $6.16B growing 93% means contracted forward coverage is thinning; ~9%/qtr RPO growth is consistent with the consensus deceleration schedule (Q3'26 +84%, Q4'26 +75%, FY27 +49%), not with continued acceleration. Caveats logged: RPO excludes cancelable government book and <12mo contracts; contract liabilities rose 37% H1 ($0.8B→$1.1B); Q2 TCV booked $3.37B +49% (8-K) sits between the two signals.

*2. Multiple-compression base rates (cohort study: SNOW, ZM, NET, DDOG, U — quarterly revenue + shares from SEC XBRL companyfacts, prices yfinance; script + CSV: clarion/projects/three-name-review-2026-09/pltr-compression-{study.py,results.csv}).* Every name that crossed 40x TTM P/S in 2020–21: median forward 12m return from the *multiple peak* was **−51%** (SNOW −5%, ZM −51%, NET −78%, DDOG −66%, U −16%); median max drawdown from peak **−83%**; and in the 12 months after the peak their TTM revenue grew +46% to +170% — execution did not save any of them. That is direct empirical support for "compression beats execution." The counter-finding, stated honestly: from *first crossing* 40x, the median name ran **+109% higher** over the next 12m (ZM +195%, NET +165%) — being early on this class of short has historically been fatal; only the stop protects against it. PLTR's own multiple peaked 2025-08-12 at 134.8x TTM P/S and now sits at 72.4x: 13 months of −46% multiple compression fully offset by execution (price −7% over the window). PLTR is so far the outlier vs the cohort — the largest-cap, best-executing member of the class. The $105 base target arithmetically requires ~20x FY27 consensus sales; cohort terminal multiples: SNOW 22.1x, DDOG 21.5x, ZM 5.6x, U 9.7x, NET 48.8x. Full compression to cohort-median territory is the base case's implicit assumption.

*3. Squeeze / carry risk.* Short interest 65.1M shares (3.0% of float), *down* from 68.1M prior month; days-to-cover 1.44 (yfinance/NASDAQ bi-monthly). Low crowding: the +40%-in-a-week post-Q2 move was momentum/repricing, not short-covering mechanics, and there is little squeeze fuel from the short base itself. Carry is ~free (no dividend, GC borrow on a mega-cap). Stop $210 is +21% from spot — inside the cohort's observed post-peak rally range, so the stop must remain hard.

*4. Insider behavior (Form 4s parsed from EDGAR, 17 filings since 2026-06-01).* Karp 492,348 sh / $86.1M (10b5-1); Sankar (CTO) 220,000 sh / $29.5M across 3 filings; Moore 48,000 sh / $7.1M; Stat $1.3M; Buckley $0.8M. **Total ~$125.5M sold, zero open-market buys.** One-way 10b5-1 distribution 13 months past the multiple peak — independent support for holding.

*5. Rates / regime.* ORANGE regime (2026-09-15) — short bucket permitted; KC4 mechanical via clarion-regime-check. At 74.5x forward earnings the position is effectively short a duration asset; the principal adverse scenario is a rates-down multiple-expansion tape. No new data required — KC4 covers the regime leg.

**Verdict: HOLD.** The leading indicators (RPO deceleration, one-way insider distribution, 13-months-past-peak multiple) support holding through the Nov Q3 print. The acceleration tape and thin short interest argue for respecting — not tightening — the $210 stop. **Actions:** (a) Thesis Architect must re-spec KC1 before the Nov print — as literally drafted ("two consecutive quarters where YoY growth exceeds the prior quarter's rate") it was already true at open; the operative reading (9/3 review) is the two-quarter clock starting at Q3'26. Recommended re-draft: "KC1 triggers if Q3'26 YoY growth ≥ Q2'26's 92.8% and Q4'26 repeats the acceleration — i.e., the scheduled deceleration fails to begin." (b) Pre-print checklist: cover on Q3 YoY ≥ 92.8%; hold on ≤ ~84% (decel on schedule); stop $210 hard regardless. (c) Cover triggers reaffirmed: NTM P/S < 20x (thesis played out), base target $105, stop $210.
