# Thesis: TLT — long duration on Fed tightening (re-underwritten 2026-10-10; original May thesis closed)

---

## Metadata

```yaml
ticker: TLT
company: iShares 20+ Year Treasury Bond ETF
bucket: value
status: active
opened: 2026-05-18
re_underwritten: 2026-10-10
entered: 2026-07-16
last_reviewed: 2026-10-10
review_by: 2027-10-10
health_score: null
cost_basis: 81.41
shares: 11
portfolio_weight: 8.1
base_case_fair_value: 93.0
kill_conditions:
- id: 1
  trigger: TLT closes below $70.00 — exit the next session. Hard price stop (~6.25% implied 30-year yield)
  severity: hard
  monitor: Daily (yfinance)
  last_checked: '2026-10-10'
  status: clear — $77.98 close 2026-10-09
- id: 2
  trigger: 30-year Treasury yield at or above 6.00% at three consecutive quarter-ends — slow-grind test, higher-for-longer has won
  severity: hard
  monitor: Quarter-end closes (^TYX via yfinance)
  last_checked: '2026-10-10'
  status: clear — 0 of 3 (Sep 30 quarter-end 5.64%)
- id: 3
  trigger: The Fed hikes again and the 2s/30s curve steepens over the following month instead of flattening — the market is not buying the tightening-slows-growth case
  severity: hard
  monitor: Per FOMC meeting + 30 sessions after (^TYX vs 2-year)
  last_checked: '2026-10-10'
  status: clear — armed from next hike
- id: 4
  trigger: Breakeven inflation (10-year) above 3.0% for 2 weeks — inflation expectations unanchoring
  severity: review
  monitor: Weekly (T10YIE via FRED)
  last_checked: '2026-10-10'
  status: not checked since re-underwrite
valuation:
  bear:
    price: 70.0
    assumption: 30-year to ~6.25%. Tightening fails to slow growth; term premium keeps expanding. Hard stop.
  base:
    price: 93.0
    assumption: 30-year falls to ~4.50% over 12 months as tighter financial conditions slow the economy.
  bull:
    price: 110.0
    assumption: 30-year falls toward 3.00% on a recession or deflationary shock.
position:
  max_pct: 10
  max_shares: 13
  target_pct: 10
  add_zone: 75.00-77.00
  add_rule: at most 2 more shares, only between $77 and $75, and only while total stays at or under 10% of NLV
  full_position: 13 shares
  trim_zone: null
  exit_trigger: kill_condition 1, 2 or 3
  stop_loss: daily close below $70.00
  options_strategy: null
health_components: []
```

---

## Current Thesis (re-underwritten 2026-10-10)

**The bet:** the Fed restarted hiking on 2026-09-16. Tighter policy tightens financial conditions, a tighter economy slows, and a slower economy pulls long-end yields down over the next 6 to 12 months. Short rates can rise while long rates fall. Supporting view: the real yield on long Treasuries over CPI is wide, and the 10- and 30-year have limited room to go much higher from here.

This is a new thesis. The May thesis below treated a hiking Fed as the exit signal; this one treats it as the reason to own duration. The May thesis is closed and its triggered kill conditions stay on record unchanged.

**Levels (TLT $77.98, 30-year 5.60% on 2026-10-09; empirical sensitivity ~15% per 100bp since May):**

| TLT | Implied 30-yr | Role |
|---|---:|---|
| $77.00 | ~5.66% | top of add zone |
| $75.00 | ~5.85% | bottom of add zone |
| ~$73 | ~6.00% | yield line for KC2 |
| $70.00 | ~6.25% | hard price stop (KC1) |

**Size:** up to 10% of NLV (13 shares at ~$10.6k NLV). Reclassified from the YOLO bucket (3% single-position cap) to the Value bucket alongside T-bills, under the 10% single-position limit. the operator approved 10% on 2026-10-10. Loss at the $70 stop with 13 shares (2 added at ~$76): ~$137, ~1.3% of NLV.

**Horizon:** full review by 2027-10-10, the end of the 6-12 month window.

### Kill Conditions (2026-10-10)

| # | Condition | Type | Status (2026-10-10) |
|---|---|---|---|
| 1 | TLT closes below $70.00; exit next session | Hard | CLEAR — $77.98 |
| 2 | 30-year at or above 6.00% at three consecutive quarter-ends | Hard | CLEAR — 0 of 3 (Sep 30: 5.64%) |
| 3 | Fed hikes again and 2s/30s steepens over the following month | Hard | CLEAR — armed from next hike |
| 4 | 10-year breakeven above 3.0% for 2 weeks | Review flag | Not yet checked |

---

## Original Thesis (2026-05-18) — CLOSED 2026-10-10

Closed when hard stops #2 (2026-09-16), #1 (2026-09-25) and #5 (2026-10-05) triggered. Kept verbatim as the record. Final kill-condition state:

```yaml
kill_conditions:
- id: 1
  trigger: 30-year Treasury yield closes above 5.50% — regime shift higher in rates, duration thesis invalidated
  severity: null
  monitor: Daily (^TYX via yfinance)
  last_checked: '2026-10-10'
  status: TRIGGERED 2026-09-25 — ^TYX closed 5.504%; above 5.50% every close since (5.600% on 2026-10-09)
- id: 2
  trigger: Fed signals additional rate hikes (not holds) via FOMC statement, dot plot, or Chair press conference — policy tightening restarts, long duration is wrong
  severity: null
  monitor: FOMC meetings / minutes
  last_checked: '2026-10-10'
  status: TRIGGERED 2026-09-16 — FOMC hiked 25bp to 3.75-4.00% (unanimous); 16 of 18 SEP dots show at least one more 2026 hike
- id: 3
  trigger: Breakeven inflation expectations (10-year) rise above 3.0% and hold for 2 weeks — inflation expectations unanchoring, duration premium expands
  severity: null
  monitor: Daily (T10YIE via FRED)
  last_checked: '2026-05-18'
  status: clear
- id: 4
  trigger: Regime shifts to GREEN — SPY AND TLT both rising, the contrarian window closes, thesis is no longer fighting the tape
  severity: null
  monitor: Daily (clarion-regime-check)
  last_checked: '2026-05-18'
  status: info — ORANGE regime, TLT stress is the entry signal
- id: 5
  trigger: TLT drawdown exceeds -8% from entry — risk management stop, duration bet is wrong
  severity: null
  monitor: Daily (yfinance)
  last_checked: '2026-10-10'
  status: TRIGGERED 2026-10-05 — close $77.11 below $77.16 (-8% from $83.865 entry); 2026-10-09 close $77.98
- id: 6
  trigger: Credit spreads (HYG-IG spread) narrow below 250bps — risk appetite surges, no flight-to-quality bid for duration
  severity: null
  monitor: Weekly
  last_checked: '2026-05-18'
  status: clear
```


### What I Believe

**The core bet, in one sentence: technology is structurally deflationary, and the long end of the Treasury curve at 5.15% is pricing in a world that will look wrong in 6-12 months.**

What we believe, point by point:

**1. AI is ultimately deflationary.** Large language models, automation agents, and inference-at-scale will replace cognitive labor the way robotics replaced physical labor. The result: productivity gains that suppress unit labor costs, widen margins without price increases, and create a disinflationary current running underneath the economy. This does not require a recession — it requires deployment at scale, which is already underway.

**Caveat we acknowledge:** the near-term AI capex cycle is enormous — data centers, GPUs, energy infrastructure. That spending is inflationary *right now*. For this thesis to work on a 6-12 month horizon, the deflationary signal needs to start showing in productivity data before the capex tailwind fades. The timing is uncertain. If AI capex continues accelerating without visible productivity gains, the deflationary argument stays theoretical.

**2. Past technology cycles were deflationary.** The internet buildout of the 1990s and the software/cloud cycle of the 2010s both suppressed inflation despite strong economic growth. Unit labor costs fell, corporate margins expanded, and the neutral rate drifted lower. The current AI cycle is following the same pattern — massive upfront investment, followed by a productivity dividend.

**Caveat we acknowledge:** the 1990s productivity boom ended with CAPE at 44 and a crash. We are at CAPE 41.66 today. The parallel is structurally accurate but the end state was painful. The lesson: a deflationary technology cycle does not mean a risk-free market. It means rates can fall — and equities can fall faster.

**3. Long-term yields should move back toward 3% over the cycle.** A 200bps decline from 5.15% to ~3% is not a 6-month forecast — it is a cycle-level target. At 16-year duration, a decline of that magnitude produces a ~32% return on TLT ($83.69 → ~$110). But this is the **bull case**, not the base case.

Our **base case** is more measured: 30-year yield falls to 4.50% as the Fed cuts 50-75bps over the next 12 months and inflation data softens, implying TLT at ~$93 (roughly +11% from current levels plus coupon). The 3% target is what we get if a recession or deflationary shock arrives. We do not need that outcome to make a good trade — but if we get it, the return is exceptional.

**4. If inflation proves sticky and the Fed turns hawkish, the thesis is wrong.** This is the central kill condition. A Fed that restarts hiking — not holding, not cutting — breaks the core assumption that rates have peaked. Monitor FOMC statements, dot plots, and Chair press conferences. If the word "hike" re-enters the vocabulary in a serious way, we exit.

**5. We need a stop loss to protect the portfolio.** This is a YOLO-bucket position — 1-2% of NLV, max 3%. The hard stop is an -8% drawdown from entry: at $83.69, that means exiting below $77. This aligns with the bear case valuation ($73-77 at 5.75% yield). Being wrong on this trade costs less than a nice dinner. Being right pays for many nice dinners.

**Summary:** we are buying duration at the point of maximum pessimism — 30-year yields at multi-year highs, TLT near its 52-week low, ORANGE regime showing bond stress, and the consensus believing "higher for longer." The structural case (technology is deflationary, rates revert) is strong. The tactical timing (when does the capex inflation subside?) is uncertain. The position size protects against the uncertainty. The kill conditions protect against being stubborn.

The core bet: the 30-year Treasury yield at 5.15% is near the top of the rate cycle. Over a 6+ month horizon, rates decline as the economy slows, the Fed holds or cuts, and duration earns its coupon plus price appreciation. This is a contrarian bet against a market that has priced in "higher for longer" and against a regime (ORANGE) that shows bonds under sustained stress.

Key framing from the current data (2026-05-18):
- TLT at $83.69, down -3.9% over the last 20 sessions, near the 52-week low of $83.30
- 30-year yield: 5.15% — multi-year highs
- CAPE at 41.66: equities are expensive by any historical measure. The equity risk premium is negative. Duration at 5%+ is a real alternative.
- T-bills at 3.59%: the "safe" floor. TLT's yield (4.57% trailing, ~4.8% forward) offers ~120bps over T-bills, but with ~16 years of duration risk.

### Why Now

1. **TLT is at or near its 52-week low of $83.30.** The market has already priced in "higher for longer." The bad news is in the price.

2. **The 30-year at 5.15% is at multi-year highs.** Duration hasn't offered this kind of yield in nearly two decades. The entry point is historically attractive even if the timing isn't perfect.

3. **CAPE 41.66 → equity expected returns are negative.** The relative value of duration vs. equities hasn't been this favorable since the dot-com peak.

4. **6+ month time horizon gives the trade room to work.** This is not a tactical rate call. It's a strategic bet that rates decline from multi-year highs as restrictive policy eventually bites.

### Kill Conditions

| # | Condition | Frequency | Source | Status (2026-05-18) |
|---|---|---|---|---|
| 1 | 30-year Treasury yield closes above 5.50% | Daily | ^TYX via yfinance | CLEAR — at 5.15% |
| 2 | Fed signals additional rate hikes via FOMC statement, dot plot, or Chair press conference | Per FOMC meeting | FOMC / minutes | CLEAR — on hold |
| 3 | Breakeven inflation (10-year) rises above 3.0% for 2 weeks | Daily | T10YIE via FRED | CLEAR — [needs check] |
| 4 | Regime shifts to GREEN (SPY and TLT both rising) | Daily | clarion-regime-check | INFO — ORANGE, TLT stress is the entry signal |
| 5 | TLT drawdown exceeds -8% from entry | Daily | yfinance | CLEAR — not entered |
| 6 | Credit spreads (HYG-IG) narrow below 250bps | Weekly | Market data | CLEAR — [needs check] |

Kill conditions 1, 2, and 5 are hard stops. Conditions 3, 4, and 6 are thesis-weakening flags that require review.

### Monitoring and Research Cadence

| Item | Frequency | Source | Purpose |
|---|---|---|---|
| Price vs entry & levels | Daily | yfinance | Kill condition 5 (drawdown) |
| 30-year yield (^TYX) | Daily | yfinance | Kill condition 1 |
| Regime color | Daily | clarion-regime-check | Kill condition 4 |
| FOMC statements / dot plot | Per meeting | Fed website | Kill condition 2 |
| Breakeven inflation (T10YIE) | Weekly | FRED | Kill condition 3 |
| Credit spreads | Weekly | Market data | Kill condition 6 |
| Thesis review | Monthly | Re-read, update evidence | Is the rate-cycle call still valid? |

---

## History

| Date | Event | Detail |
|------|-------|--------|
| 2026-05-18 | OPENED | Thesis scaffolded. TLT at $83.69, 30-year at 5.15%, ORANGE regime. Filed under educated YOLO. No position yet — thesis core complete. Base case: 30-year yield to 4.50%, TLT to $93. Bull case: yield to 3.00%, TLT to $110. Ready for status: active promotion and entry sizing. |
| 2026-07-16 | ENTERED | Bought 1 share. Cost basis $83.865, confirmed via TastyTrade position (avg open price, account <TASTYTRADE_ACCOUNT>). Status promoted draft → active. Entry level essentially unchanged from scaffold ($83.69) two months prior; 30-year actually lower at 5.12% (was 5.15%). Position weight ~0.8% of NLV (~$10,055 last known) — starter tranche, below the 1–2% target. Kill conditions all clear: KC1 30-yr 5.12% < 5.50%, KC5 0% drawdown. Room to add toward target on weakness. |
| 2026-10-10 | KILL CONDITIONS TRIGGERED | Hard stops #2 (Fed hike, 2026-09-16), #1 (30-yr close 5.504% on 2026-09-25) and #5 (close $77.11 on 2026-10-05) all fired. Adds continued after #2 and #1: 2026-09-28 @ $78.605, 2026-09-29 @ $77.91, 2026-09-30 after hours @ $77.35 (booked 2026-10-01). Position 11 shares, avg $81.41, ~8.1% of NLV vs 3% max_pct. Size cap was first exceeded in late July. Under its own rules this thesis is closed. |
| 2026-10-10 | RE-UNDERWRITTEN (pending) | the operator holds on a different case: "FOMC started raising rates again, shifting from an easing regime. I believe this will tighten financial conditions, which will be a driver of lower long-end yields in the next 6-12 months." Also cited: real yield of long Treasuries over CPI, and a view that 10- and 30-year rates cannot go much higher. Note this is the inverse of kill condition #2 above, so it is a new thesis, not a continuation. New kill conditions, size limit and horizon are NOT yet written. Recorded in the 2026 letter Q3 close-out. |
| 2026-10-10 | RE-UNDERWRITTEN | New thesis written with the operator: tightening Fed slows growth, long yields fall over 6-12 months. Kill conditions: TLT close < $70.00 (hard stop, set by the operator, who was prepared to buy through $75); 30-year >= 6.00% at three consecutive quarter-ends (the operator); Fed hike followed by 2s/30s steepening. Size cap 10% of NLV (the operator, 2026-10-10), bucket moved YOLO -> Value. Add zone $75-77, max 2 more shares. Review by 2027-10-10. The original 5.50% / Fed-hike / -8% conditions are not edited; they stay triggered on the closed May thesis. |

---

## Notes

2026-05-18: This is not an equity thesis. TLT is a bond ETF — the evidence framework is macro, not SEC-filing-based. The standard 4-gate pre-flight (indexed 10-K, Analyst eval) does not apply. The thesis is scaffolded manually with macro data.

Current regime context: ORANGE — SPY +4.2% 20d, TLT -3.9% 20d. Narrow breadth (RSP -8.2% vs SPY 60d). Expected-return framework: MAXIMUM T-BILLS (CAPE 41.66 → equity implied -1.0% vs T-bills at 3.59%). A TLT long in this environment is explicitly contrarian — it bets against the regime, against the bond stress, and against the "higher for longer" consensus.

The educated part of this YOLO: 30-year at 5.15% is historically restrictive, equities are extremely expensive (CAPE 41.66), and the Fed is on hold, not hiking. The risk/reward on duration at these levels is more favorable than it has been in years.

The YOLO part: buying duration in ORANGE regime with TLT -3.9% over 20 sessions is catching a falling knife. The bear case ($73-77) means another -8-13% of pain. This is a bet that the rate cycle has peaked — and rate cycles always peak, we just don't know exactly when.

Suggested size: 1-2% of portfolio (max $100-200 at current NLV of ~$10,055). Enough to matter, small enough that being wrong doesn't change anything. This is the YOLO-bucket discipline.
