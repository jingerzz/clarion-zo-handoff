# SPY/TLT Tactical System — Example Daily Outputs (Signal Days)

**Companion to:** *SPY/TLT Strategy — Product & Technical Specification* (sent 2026-09-15)
**Prepared:** 2026-09-15 · Clarion Intelligence Systems
**Source:** ColorStrategy V5 engine (`investment-research/packages/engines/regime`), regenerated verbatim from the production SPY/TLT CSVs. Every number below is engine output, not illustration.

> **Namespace warning (always attached to this system's output):** the colors below (Blue/Green/Red/Orange) belong to the ColorStrategy V5 *day-trading* system. They are **NOT** Clarion investing-horizon regime colors. Advisory overlay only — never feeds thesis verdicts or portfolio sizing.

---

## 0. The daily artifact on a NO-SIGNAL day (most days)

This is what the daily read looks like when nothing fires — the baseline shape. Roughly three-quarters of trading days look like this: hold the permanent 1.0x SPY base, do nothing.

```
Date: 2026-09-14
Color: Blue
SPY move: -3.41 (-0.45%)
TLT move: +0.06 (+0.07%)
Target exposure: 1.00x
Action: Hold base SPY at 1.0x
Reason: No signal. Holding base 1x. [Blue, corr=0.41, greed=0.9]
```

The bracketed tail is the state readout: today's color, 20-day SPY/TLT correlation, and the running 5-day greed score (trim threshold = 6.0).

---

## 1. Tier 1 — maximum conviction: `T1_BOTH_STRONG_BLUE` (Oct 2025)

The flagship setup: SPY down >1% while TLT is up >1% on the same day — an acute risk-off shock the strategy treats as a high-quality mean-reversion entry. 2.0x for 3 trading days. This example is the 2025-10-10 shock day (SPY −2.70%, TLT +1.61%).

**Day 1 — signal fires (entry):**

```
Date: 2025-10-10
Color: Blue
SPY move: -18.14 (-2.70%)   close 653.02
TLT move: +1.44 (+1.61%)   close 90.62
Target exposure: 2.00x
Signal: T1_BOTH_STRONG_BLUE | Tier 1 | OPEN
Action: Increase exposure to 2.00x as soon as possible. Futures traders: size up near today's close or in the evening session to capture the overnight move the backtest assumes.
Reason: Signal: T1_BOTH_STRONG_BLUE (Tier 1). Boosting to 2.00x for 3 day(s). [SPY -2.70%, TLT +1.61%, corr=-0.68, vol_ratio=2.04]

Both-Strong Blue (Tier 1)
Trigger: SPY down >1% and TLT up >1% on the same day.
What it means: Acute risk-off shock: equities are sold while long Treasuries are bought aggressively.
Action confidence framing: In the strategy's 2016-2026 backtest regime, this is treated as a high-quality mean-reversion setup.
Why 2.00x / 3 trading day(s): This strategy classifies it as maximum conviction, so target is 2.0x for 3 days.
Risk check: If stress is persistent, rebounds can fail; leverage amplifies that drawdown.
Execution timing: NEAR TODAY'S CLOSE. The backtest attributes the full next-day close-to-close return to this signal. Execute near 4:00 PM ET or in the evening futures session to capture the overnight move. Waiting until 9:30 AM means missing the overnight portion of the return the backtest assumes you earn.
```

**Day 2 — hold (the bounce arrives):** SPY +1.53% the next session — this is the overnight+next-day move the backtest attributes to the signal.

```
Date: 2025-10-13
Color: Orange
SPY move: +10.02 (+1.53%)   close 663.04
TLT move: -0.05 (-0.06%)   close 90.57
Target exposure: 2.00x
Signal: T1_BOTH_STRONG_BLUE | Tier 1 | HOLD
Action: Maintain SPY at 2.00x — no action needed
Reason: Holding boost T1_BOTH_STRONG_BLUE — 2 day(s) remaining.

Both-Strong Blue (Tier 1)
Trigger: SPY down >1% and TLT up >1% on the same day.
What it means: Acute risk-off shock: equities are sold while long Treasuries are bought aggressively.
Action confidence framing: In the strategy's 2016-2026 backtest regime, this is treated as a high-quality mean-reversion setup.
Why 2.00x / 2 trading day(s): This strategy classifies it as maximum conviction, so target is 2.0x for 3 days.
Risk check: If stress is persistent, rebounds can fail; leverage amplifies that drawdown.
Execution timing: NO ACTION NEEDED. Position is already sized; hold through the next session.
```

**Day 4 — timed exit (hold limit reached):**

```
Date: 2025-10-15
Color: Orange
SPY move: +2.94 (+0.44%)   close 665.17
TLT move: -0.20 (-0.22%)   close 90.66
Target exposure: 1.00x
Signal: T1_BOTH_STRONG_BLUE | Tier 1 | CLOSE
Action: Reduce exposure to 1.0x base NOW. Close extra ES/MES contracts as soon as possible — do not hold boosted exposure overnight.
Reason: Hold limit reached for T1_BOTH_STRONG_BLUE. Closing boost.

Both-Strong Blue (Tier 1)
Trigger: SPY down >1% and TLT up >1% on the same day.
What it means: Acute risk-off shock: equities are sold while long Treasuries are bought aggressively.
Action confidence framing: In the strategy's 2016-2026 backtest regime, this is treated as a high-quality mean-reversion setup.
Why 1.00x / until streak condition breaks: This strategy classifies it as maximum conviction, so target is 2.0x for 3 days.
Risk check: If stress is persistent, rebounds can fail; leverage amplifies that drawdown.
Execution timing: AS SOON AS POSSIBLE. The boost has ended — reduce exposure near today's close or in the evening session. Holding boosted exposure overnight adds risk the backtest does not capture.
```

**Episode P&L context:** entry near the 2025-10-10 close at SPY 653.02, exit near the 2025-10-15 close at 665.17 — +1.86% on the underlying over 3 sessions, carried at 2.0x by the boosted sleeve.

---

## 2. The most recent live signal: `T2_WEAK_RED_EXHAUSTION` (last week)

Fired in production five days ago — this is exactly what the daily automation surfaced. Three shallow Red days in a row (none worse than −1%) reads as weakening downside impulse; the strategy takes 1.5x for a single day to capture a relief bounce.

**2026-09-10 — signal fires:**

```
Date: 2026-09-10
Color: Red
SPY move: -4.57 (-0.60%)   close 757.83
TLT move: -0.95 (-1.16%)   close 80.78
Target exposure: 1.50x
Signal: T2_WEAK_RED_EXHAUSTION | Tier 2 | OPEN
Action: Increase exposure to 1.50x as soon as possible. Futures traders: size up near today's close or in the evening session to capture the overnight move the backtest assumes.
Reason: Signal: T2_WEAK_RED_EXHAUSTION (Tier 2). Boosting to 1.50x for 1 day(s). [SPY -0.60%, TLT -1.16%, corr=0.47, vol_ratio=1.16]

Weak Red Exhaustion (Tier 2)
Trigger: At least 3 Red days in a row, none with SPY drop >1%.
What it means: Persistent but shallow selling can indicate weakening downside impulse.
Action confidence framing: This is weaker than capitulation signals, so hold and size are restrained.
Why 1.50x / 1 trading day(s): 1.5x for 1 day, aiming to capture a near-term relief bounce.
Risk check: Shallow selling can still transition into stronger declines.
Execution timing: NEAR TODAY'S CLOSE. The backtest attributes the full next-day close-to-close return to this signal. Execute near 4:00 PM ET or in the evening futures session to capture the overnight move. Waiting until 9:30 AM means missing the overnight portion of the return the backtest assumes you earn.
```

**2026-09-11 — next day, the bounce prints and the boost closes:** SPY +0.85% — captured at 1.5x, then straight back to base.

```
Date: 2026-09-11
Color: Green
SPY move: +6.46 (+0.85%)   close 764.29
TLT move: +0.09 (+0.11%)   close 80.87
Target exposure: 1.00x
Signal: T2_WEAK_RED_EXHAUSTION | Tier 2 | CLOSE
Action: Reduce exposure to 1.0x base NOW. Close extra ES/MES contracts as soon as possible — do not hold boosted exposure overnight.
Reason: Hold limit reached for T2_WEAK_RED_EXHAUSTION. Closing boost.

Weak Red Exhaustion (Tier 2)
Trigger: At least 3 Red days in a row, none with SPY drop >1%.
What it means: Persistent but shallow selling can indicate weakening downside impulse.
Action confidence framing: This is weaker than capitulation signals, so hold and size are restrained.
Why 1.00x / until streak condition breaks: 1.5x for 1 day, aiming to capture a near-term relief bounce.
Risk check: Shallow selling can still transition into stronger declines.
Execution timing: AS SOON AS POSSIBLE. The boost has ended — reduce exposure near today's close or in the evening session. Holding boosted exposure overnight adds risk the backtest does not capture.
```

---

## 3. Tier 2 — continuation logic: `T2_GREEN_MOMENTUM` with a streak-break exit (Jan 2026)

Not all signals are panic-reversal. Green Momentum is continuation: 3+ orderly risk-on days opens a boost that rides *while the streak lasts* (up to 15 days). Note the different exit reason — not a timer, a **streak break**.

**2026-01-23 — signal fires:**

```
Date: 2026-01-23
Color: Green
SPY move: +0.25 (+0.04%)   close 689.23
TLT move: +0.24 (+0.27%)   close 87.93
Target exposure: 2.00x
Signal: T2_GREEN_MOMENTUM | Tier 2 | OPEN
Action: Increase exposure to 2.00x as soon as possible. Futures traders: size up near today's close or in the evening session to capture the overnight move the backtest assumes.
Reason: Signal: T2_GREEN_MOMENTUM (Tier 2). Boosting to 2.00x for while Green streak continues. [SPY +0.04%, TLT +0.27%, corr=0.65, vol_ratio=0.85]

Green Momentum (Tier 2)
Trigger: At least 3 Green days in a row, latest day not strong.
What it means: Broad, orderly risk-on behavior may continue.
Action confidence framing: This is continuation logic rather than panic-reversal logic.
Why 2.00x / 15 trading day(s): Base is 1.5x; can move to 2.0x when SPY is above both 50d and 200d SMA.
Risk check: Momentum can reverse abruptly after extended runs.
Execution timing: NEAR TODAY'S CLOSE. The backtest attributes the full next-day close-to-close return to this signal. Execute near 4:00 PM ET or in the evening futures session to capture the overnight move. Waiting until 9:30 AM means missing the overnight portion of the return the backtest assumes you earn.
```

**2026-01-26 — holding, 14 days of runway left:**

```
Date: 2026-01-26
Color: Green
SPY move: +3.50 (+0.51%)   close 692.73
TLT move: +0.42 (+0.48%)   close 88.35
Target exposure: 2.00x
Signal: T2_GREEN_MOMENTUM | Tier 2 | HOLD
Action: Maintain SPY at 2.00x — no action needed
Reason: Holding boost T2_GREEN_MOMENTUM — 14 day(s) remaining.

Green Momentum (Tier 2)
Trigger: At least 3 Green days in a row, latest day not strong.
What it means: Broad, orderly risk-on behavior may continue.
Action confidence framing: This is continuation logic rather than panic-reversal logic.
Why 2.00x / 14 trading day(s): Base is 1.5x; can move to 2.0x when SPY is above both 50d and 200d SMA.
Risk check: Momentum can reverse abruptly after extended runs.
Execution timing: NO ACTION NEEDED. Position is already sized; hold through the next session.
```

**2026-01-27 — streak breaks, immediate exit:** the day printed Orange instead of Green, so the boost closes regardless of remaining runway.

```
Date: 2026-01-27
Color: Orange
SPY move: +2.76 (+0.40%)   close 695.49
TLT move: -0.55 (-0.62%)   close 87.8
Target exposure: 1.00x
Signal: T2_GREEN_MOMENTUM | Tier 2 | CLOSE
Action: Reduce exposure to 1.0x base NOW. Close extra ES/MES contracts as soon as possible — do not hold boosted exposure overnight.
Reason: Streak break: expected Green, got Orange. Closing boost.

Green Momentum (Tier 2)
Trigger: At least 3 Green days in a row, latest day not strong.
What it means: Broad, orderly risk-on behavior may continue.
Action confidence framing: This is continuation logic rather than panic-reversal logic.
Why 1.00x / until streak condition breaks: Base is 1.5x; can move to 2.0x when SPY is above both 50d and 200d SMA.
Risk check: Momentum can reverse abruptly after extended runs.
Execution timing: AS SOON AS POSSIBLE. The boost has ended — reduce exposure near today's close or in the evening session. Holding boosted exposure overnight adds risk the backtest does not capture.
```

---

## 4. The defensive override: DANGER sit-out (Feb 2025)

The state machine can also order **zero** exposure — overriding even the permanent 1.0x base. Four consecutive Blue days (equities persistently sold, bonds bid) reads as sustained stress, not a dip to buy. Note this fired **while a Tier 1 boost was open** (2025-02-24 was a HOLD day at 2.0x) — danger preempts everything.

**2025-02-25 — danger trips, everything is flattened:**

```
Date: 2025-02-25
Color: Blue
SPY move: -2.97 (-0.50%)   close 594.24
TLT move: +1.55 (+1.72%)   close 91.42
Target exposure: 0.00x
Signal: - | - | CLOSE
Action: URGENT: Flatten all exposure to 0.0x NOW. Futures traders: close ES/MES positions immediately — do not wait until next RTH open.
Reason: DANGER: 4 consecutive Blue days. Selling everything. Sitting out 2 days.
```

**2025-02-26 — still flat, counting down:**

```
Date: 2025-02-26
Color: Green
SPY move: +0.30 (+0.05%)   close 594.54
TLT move: +0.54 (+0.59%)   close 91.96
Target exposure: 0.00x
Signal: - | - | NONE
Action: URGENT: Flatten all exposure to 0.0x NOW. Futures traders: close ES/MES positions immediately — do not wait until next RTH open.
Reason: Danger active — flat for 1 more day(s).
```

---

## 5. The greed trim: taking profit into a face-ripper (Mar 2020)

The other risk-management exit. 2020-03-24 was SPY **+9.06%** — the biggest up-day of the COVID crash. A Tier 1 boost was open; the 5-day greed score hit 9.3 (threshold 6.0), so the system trimmed the boost into strength rather than staying levered into euphoria.

**2020-03-24 — greed trim closes the boost:**

```
Date: 2020-03-24
Color: Orange
SPY move: +20.20 (+9.06%)   close 243.15
TLT move: -3.09 (-1.86%)   close 162.91
Target exposure: 1.00x
Signal: T1_BOTH_STRONG_BLUE | Tier 1 | CLOSE
Action: Reduce exposure to 1.0x base NOW. Close extra ES/MES contracts as soon as possible — do not hold boosted exposure overnight.
Reason: Greed trim: 5d greed score = 9.3 (threshold 6.0). Closing boost.

Both-Strong Blue (Tier 1)
Trigger: SPY down >1% and TLT up >1% on the same day.
What it means: Acute risk-off shock: equities are sold while long Treasuries are bought aggressively.
Action confidence framing: In the strategy's 2016-2026 backtest regime, this is treated as a high-quality mean-reversion setup.
Why 1.00x / until streak condition breaks: This strategy classifies it as maximum conviction, so target is 2.0x for 3 days.
Risk check: If stress is persistent, rebounds can fail; leverage amplifies that drawdown.
Execution timing: AS SOON AS POSSIBLE. The boost has ended — reduce exposure near today's close or in the evening session. Holding boosted exposure overnight adds risk the backtest does not capture.
```

---

## Reading notes for the receiving agent

- **Field glossary.** `Target exposure` is the day-trading sleeve's target (1.0x base; 1.25x/1.5x/2.0x boosted; 0.0x danger). `Signal` is the named setup; `Tier` its conviction class (1 = strongest). Boost lifecycle states: `OPEN` (size up today), `HOLD n` (n days remaining), `CLOSE` (return to base today).
- **Exit taxonomy — three distinct exit reasons appear above:** hold-limit timer (examples 1, 2), streak break (example 3), greed trim (example 5). Danger (example 4) is not an exit but an override to 0.0x that preempts open boosts.
- **Execution-timing contract.** Every OPEN/CLOSE carries the same instruction: act near today's 4:00 PM ET close or in the evening futures session. The backtest attributes the full next-day close-to-close return to the signal; entering at the next morning's open forfeits the overnight portion.
- **Frequency calibration.** Signals are rare by design — 78 signal-day rows (incl. HOLD days) out of 322 trading days since 2025-06-01, clustered into 26 open→close episodes. Danger days are rarer still (138 in the full 2002–2026 history; 23 greed trims).
- **Provenance.** Generated 2026-09-15 from `advisor.py history` over the production CSVs (SPY from 1993, TLT from 2002). Validation status: limited live validation — backtest-derived signals; assumptions documented in the repo's STRATEGY.md. Historical/observational evidence, not investment advice.

---
the Principal · Founder and President, Clarion Intelligence Systems
