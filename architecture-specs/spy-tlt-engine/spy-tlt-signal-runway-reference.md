# SPY/TLT Tactical System — Signal Runway Reference

**ColorStrategy V5 · Clarion Intelligence Systems**
Prepared 2026-09-15 · Companion to the Product & Technical Spec and the Tactical Output Examples documents.

Every number below is read directly from the production engine (`packages/engines/regime/src/regime/strategy.py`, `SIGNALS` table and `_apply_breadth_modifier`) and verified against a full-history run of that engine over the production CSVs (2002-07-29 → 2026-09-14, 6,070 trading days, 653 boost episodes, RSP breadth enabled — the production configuration).

---

## 1. What "runway" means

When a signal fires at the close, the engine stamps a **hold clock** (`hold_days`) on the boost. Exposure applies at the **next open**. The runway is the *maximum scheduled* number of boosted sessions — not a promise. Three things can end a boost, checked in this priority order each day:

1. **Greed trim** — 5-day greed score ≥ 6.0 closes any boost immediately.
2. **Streak break** — for streak-tethered signals only: the first day that isn't the expected color closes the boost.
3. **Timer expiry** — the stamped clock runs out.

A **danger event** (4 consecutive Blue days in bull regime, 3 in bear) overrides everything: it kills any open boost *and* the 1.0x base, going fully flat for the sit-out (2 days bull / 3 days bear).

## 2. The two runway families

**Fixed-clock signals (7 of 9).** The stamped number is the intended hold. The boost runs the full clock unless greed or danger cuts it short. Clocks are 1 or 3 days (extendable to 4 — see §4).

**Streak-tethered signals (2 of 9).** `T2_GREEN_MOMENTUM` (15 days) and `T3_ORANGE_GRIND` (10 days). Here the big number is a **safety ceiling, not an expectation** — the operative exit is the streak break. The boost lives exactly as long as the color streak that spawned it, and the clock exists only to force an exit if a streak ran absurdly long.

The empirical record makes the point sharply: **in 24 years, neither ceiling has ever been reached.** All 38 Green-momentum episodes exited on streak break (max 3 boosted days, median 1). All 81 Orange-grind episodes exited on streak break or greed (max 3, median 1). The 15-day figure in the examples email was the stamped ceiling on the 2026-01-23 episode — which then exited on day 3, the moment the Green streak broke.

## 3. Runway by signal

| Signal | Tier | Target | Entry condition | Designed runway | Exit that actually ends it (653 episodes) |
|---|---|---|---|---|---|
| `T1_BOTH_STRONG_BLUE` | 1 | 2.0x | Blue day, SPY < −1% and TLT > +1% | **3 days** (4 if breadth confirms) | n=102: 85 timer, 11 greed, 6 danger · median 3, max 4 |
| `T1_STRONG_HIVOL_RED` | 1 | 2.0x | Strong Red day (SPY < −1%) on volume > 1.5× 20-day avg | **3 days** (4 if breadth confirms) | n=41: 37 timer, 4 greed · median 3, max 4 |
| `T1_STRONG_RED_STREAK` | 1 | 2.0x | 3+ consecutive Red days, ≥2 of them strong | **1 day** | n=4: 4 timer · always exactly 1 |
| `T2_STRONG_BLUE_NEGCORR` | 2 | 1.5x | Strong Blue day with 20-day SPY/TLT correlation < −0.3 | **3 days** | n=75: 66 timer, 5 danger, 4 greed · median 3 |
| `T2_WEAK_RED_EXHAUSTION` | 2 | 1.5x | 3+ consecutive Red days, none strong | **1 day** | n=16: 16 timer · always exactly 1 |
| `T2_GREEN_MOMENTUM` | 2 | 1.5x (2.0x in bull trend or broad breadth) | 3+ Green streak, latest day not strong | **≤15 days, streak-tethered** | n=38: 38 streak break · median 1, max 3 — **timer never reached** |
| `T2_SPY_DOWN_STREAK` | 2 | 1.5x (2.0x if equal-weight held up) | SPY down 4+ consecutive days | **1 day** | n=48: 45 timer, 3 danger |
| `T3_WEAK_BLUE_NEGCORR` | 3 | 1.25x (1.5x if breadth confirms) | Weak Blue day with correlation < −0.3 | **3 days** | n=248: 230 timer, 18 danger · the workhorse signal |
| `T3_ORANGE_GRIND` | 3 | 1.25x | 3+ Orange streak (suppressed if breadth < −1.0pp) | **≤10 days, streak-tethered** | n=81: 76 streak break, 5 greed · median 1, max 3 — **timer never reached** |

Counting convention: runway counts boosted *sessions*. A 3-day clock means the boost is live for the three sessions following the signal close (OPEN day exposure applies next open; the clock decrements on each subsequent evaluation).

## 4. Breadth can stretch or shrink runway

The RSP breadth overlay (`_apply_breadth_modifier`) adjusts a detected signal before it opens:

- **Extends** the two 3-day Tier 1 clocks to **4 days** when 5-day breadth (RSP-minus-SPY return) > +0.5pp — the crash-reversal signals get an extra session when the broad market confirms. This fired on 28 of 143 Tier 1 opens since 2002; 25 of the 28 ran the full 4 days.
- **Upgrades sizing** (not runway) on `T2_GREEN_MOMENTUM` (→2.0x when breadth > +1.0pp), `T2_SPY_DOWN_STREAK` (→2.0x), and `T3_WEAK_BLUE_NEGCORR` (→1.5x).
- **Suppresses** `T3_ORANGE_GRIND` entirely when 5-day breadth < −1.0pp (narrow rally — don't chase).

## 5. States that bound runway from outside

- **Greed trim** — 5-day cumulative up-move magnitude ≥ 6.0 points closes any boost that day. 24 of 653 episodes ended this way (e.g. the 2020-03-24 example: greed 9.3 closed a Tier 1 boost into a +9% SPY day).
- **Danger sit-out** — 4 consecutive Blue days (bull) / 3 (bear) → everything flat, including the base, for 2 days (bull) / 3 (bear). Ended 32 episodes early.
- **Suppression** — after a strong up day (Green/Orange, SPY > +1%), no *new* boost may open the next day. It never shortens an existing boost; it only delays the next one.

## 6. How to read a firing in the daily artifact

`boost_hold_days` on an `OPEN` row is the stamped runway (3, 4, 1, 15, or 10). On `HOLD` rows it counts down. The `reason` string states the contract explicitly: fixed-clock signals say "for N day(s)"; streak-tethered signals say "while Green/Orange streak continues" — the honest phrasing of a ceiling-plus-tether.

Practical calibration for an agent consuming these outputs: median boosted hold across all 653 episodes is short — 1 to 3 sessions. Long stamped runways on the streak signals should be read as "until the streak breaks," which historically means 1–3 sessions, not two or three weeks.

---

*Provenance: signal table verbatim from `strategy.py` (SIGNALS, lines 117–184; breadth modifiers lines 389–445); episode statistics from a breadth-on `run_strategy_rows` pass over `data/market/equities/{SPY,TLT,RSP}-history.csv`, 2002-07-29 → 2026-09-14. One note vs. the examples email: the full-history CSV attached there was generated breadth-off, so its Tier 1 opens all show 3-day stamps; the three quoted example episodes are identical under both configs.*

*the Principal · Founder and President, Clarion Intelligence Systems*
