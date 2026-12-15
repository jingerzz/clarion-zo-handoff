# TTD-V2 — The Trade Desk, Inc. (Value Re-Underwrite)

---

## Metadata

```yaml
ticker: TTD
thesis_id: TTD-V2
company: The Trade Desk, Inc.
bucket: value
status: watchlist
opened: '2026-08-07'
cost_basis: null
shares: 0
portfolio_weight: 0.0
relationship: >
  Replacement-candidate thesis. Supersedes-if-confirmed the original growth thesis
  (clarion/theses/TTD.md, opened 2026-05-19, thesis break declared 2026-08-06).
  The V1 file and https://cis.zo.space/ttd are preserved unchanged as the record.
  Research trail: clarion/projects/ttd-reunderwrite/ and https://cis.zo.space/ttd-v2.
valuation:
  bear:
    price: 8.00
    assumption: >
      Path A — $650M is a waypoint. Decline persists −8-12% in FY27 → revenue $2.5-2.6B,
      adj EBITDA margin ~25%, normalized FCF ~$300M, 7-8x + net cash ~$1.06B
  base:
    price: 12.50
    assumption: >
      Path B — $650M is the floor. Revenue flattens ~$2.8B, adj EBITDA margin ~30%,
      normalized FCF ~$400-450M, 9-11x + net cash
  bull:
    price: 18.75
    assumption: >
      Path C — modest recovery. +5-8% growth resumes from 2H27 off the $2.8B base,
      normalized FCF ~$500M, 13-15x + net cash
base_case_fair_value: 12.50
regime: ORANGE
hurdle: 9.6%
entry_gates:
  - id: E
    gate: Evidence gate (all four required)
    conditions:
      - Q3'26 print revenue ex-political at/above the $650M guide (political CTV sized
        at $2.5-2.7B cycle-wide, AdImpact — strip before crediting a beat)
      - Q4'26 guide no worse than −5% YoY (vs Q4'25 $846.8M, i.e. ≥ ~$804M)
      - At least one hard confirmer — Jeff Green open-market BUY (Form 4), or a named
        major-agency JBP expansion announced after the Publicis/Omnicom fee audits
      - MACRO QUALIFIER (added 2026-08-07) — no active ad-contraction signal at test
        time, defined as either (a) META + GOOGL blended ad-revenue growth decelerating
        >5pts sequentially in their Q3 prints (~2 wks before TTD's), or (b) Publicis or
        Omnicom cutting FY organic-growth guidance. Rationale — Gate E implicitly assumes
        a stable ad macro; we are late-cycle (budget consolidation underway, ~50% 12-mo
        recession odds per Moody's Aug 2026). A macro contraction converts Path B to
        Path A regardless of TTD's Q3 optics, and TTD is the marginal budget line
    earliest: ~Nov 2026 (Q3 print)
  - id: P
    gate: Price gate (evidence not required)
    conditions:
      - Price $8.50-9.00 — at Path A's own fair value the A-vs-B question no longer
        needs resolving; price substitutes for evidence
    note: Entry still requires DEPLOYMENT-CHECKLIST pass and no tripwire active
add_zone: GATED — no price-only entry above $9.00; evidence-gated entry at market post-Q3 if Gate E clears
full_position: Gate P ($8.50-9.00) or Gate E confirmed
trim_zone: Above $18 (Path C fair value)
stop_loss: $7.00 (below Path A band — thesis wrong even on bear economics)
exit_trigger: any tripwire fires
sizing:
  policy: >
    Damage budget, not conviction: position size × bear-case drawdown ≤ ~1-2% of NLV.
    Total TTD exposure (V1 remnant + V2 combined) counts against these caps.
  starter: 2-3% of NLV at either gate
  max_gate_p: 5% — only at ≤$9.00 entry (drawdown to $7.00 stop ≈ −20%; 5% × −20% ≈ −1.0% NLV)
  max_gate_e: 4% — evidence entries print higher (~$13-16), widening the gap to the $8 bear
    (~−40-45%); same damage budget → smaller cap
  hard_cap: 5% absolute — never toward the 10% single-equity policy limit; turnaround with
    FY27-ramping catalysts and live Amazon pressure carries irreducible Path A risk until
    two clean quarters (set 2026-08-07)
  sector_note: META + GOOGL + TTD ≈ 12% ad-spend-correlated at current weights; full 5% TTD
    → ~14% vs 25% sector cap
kill_conditions:
  - id: 1
    condition: >
      LEADING — Any quarterly revenue guide below −5% YoY after Q3'26
      (Path A confirmed by management's own forecast)
    monitor: Earnings releases (guide vs prior-year actual, yfinance)
    status: NOT TRIGGERED — next test at Q3 print (~Nov 2026, Q4 guide)
  - id: 2
    condition: >
      LEADING — Customer retention reported below 95% in any quarter
      (would be the first breach in company history; the last intact pillar)
    monitor: Earnings releases / 10-Q
    status: NOT TRIGGERED — Q2'26 >95% (8-K 0001671933-26-000085 ex-99.1)
  - id: 3
    condition: >
      LEADING — AR growth (YoY) exceeds revenue growth (YoY) by >10pts for
      2 consecutive quarters (client payment stress / channel stuffing)
    monitor: 10-Q balance sheet (AR vs revenue, XBRL)
    status: NOT TRIGGERED — Q2'26 AR $3,201M ≈ −1.7% YoY vs revenue +3.0% (healthy gap)
  - id: 4
    condition: Jeff Green open-market SALE of any size (Form 4)
    monitor: Form 4 filings (CIK 0001671933)
    status: NOT TRIGGERED — no Green sales through 2026-08-07; bought $148M at $24.71
  - id: 5
    condition: Gross take-rate declines below 18% (carried from V1 — pricing power floor)
    monitor: Earnings calls / annual disclosure
    status: NOT TRIGGERED — Green 8/6 call, take rates "stable for ten years"
  - id: 6
    condition: >
      POST-ENTRY ONLY — TTD underperforms SPY by >25% over any rolling 60 trading
      days after position open (relative-strength floor; forces 48h review, not auto-exit)
    monitor: yfinance daily bars
    status: DORMANT — no position open
checkpoints:
  - date: '2026-08-31'
    item: Zuma (Kokai upgrade) launch reception — adoption, client commentary
  - date: '2026-10-15'
    item: Political CTV flow check (AdImpact tracking) — is the $2.5-2.7B wave landing?
  - date: '2026-10-30'
    item: META/GOOGL Q3 prints + Q4 ad-guidance language, and agency FY guides — the
      free leading indicator ~2 weeks ahead of TTD's print; feeds Gate E's macro qualifier
  - date: '2026-11-15'
    item: Q3 print — Gate E test; KC1 formally fires on V1 (pre-committed)
  - date: continuous
    item: Form 4 tape — Green open-market buy flips Gate E confirmer
  - date: '2027-02-28'
    item: Q4 print + Q1'27 guide — comp trajectory, new-CFO second guide credibility
last_updated: '2026-08-07'
review: Watchlist — no position. V1 EXIT decision (the existing 25 shares) due 2026-08-10 close, separate from this candidate.
```

## History

| Date | Event |
|------|-------|
| 2026-08-07 | SCAFFOLDED — Watchlist. Pre-market $12.74 (prev close $13.38), regime ORANGE, hurdle 9.6%. Underwritten from the ttd-reunderwrite workstream: Path A/B/C valuation from 10-Q 0001671933-26-000086 XBRL, Amazon DSP pressure corroborated, political CTV sized, management reload assessed (Gavin verification closed 8/7). Verdict: market prices Path B fully at ~$12.74; no variant perception on A-vs-C resolvable before the Q3 print → entry gated on evidence (Gate E, ~Nov) or price (Gate P, $8.50-9.00). Six tripwires registered, all leading or structural — none lagging-only. |
| 2026-08-07 | AD-CYCLE OVERLAY from cluster analysis (META/GOOGL ads exposure review). Gate E hardened with a MACRO QUALIFIER (4th condition: no walled-garden ad deceleration >5pts seq. or agency guide cut at test time — Gate E assumed stable macro; late-cycle evidence says contraction converts B→A regardless of Q3 optics). New 10/30 checkpoint: META/GOOGL Q3 prints as the free 2-week leading indicator. Path A floor stress logged: distressed comps (CRTO ~4x) imply ~$6 worst case; $7 stop sits above it and is load-bearing. SSP anomaly (MGNI/PUBM near highs) noted as mildly constructive — demand-side war, not open-internet death. |

---

## The Question

Is TTD at ~$12-13 underwritable as a **value** position on declining-to-stabilizing revenue
economics? This is not a defense of the V1 growth thesis — that thesis is dead on
management's own numbers (+11.8% → +3.0% → guided −12.1%). The value question is whether
$650M is a floor (Path B), a waypoint down (Path A), or the base for recovery (Path C).

## Why Watchlist and not Add

At $12.74 the market prices Path B fully — stabilization with zero recovery credit.
Downside to Path A ≈ −35%, upside to Path C ≈ +50%: roughly symmetric, so the entry edge
must come from evidence about A-vs-C probabilities. **Nothing on the evidence tracker can
distinguish A from B before the Q3 print (~Nov).** Zuma is a product signal, not a revenue
signal; insider activity is sentiment; JBP % of revenue is not disclosed (soft evidence
only). A conviction Add ahead of the differentiating evidence would be hope with a
valuation attached. Hence the two-gate structure: wait for the evidence (Gate E) or wait
for a price where the evidence doesn't matter (Gate P).

## Evidence ledger (from clarion/projects/ttd-reunderwrite/)

**Closed:**
- **FY guide settled** — TTD guides one quarter only; implied FY26 $2.80-2.85B = −1.5% to
  −3.4%, first annual decline in company history; H2 exit velocity ~−11%.
- **Balance sheet clean** (10-Q 0001671933-26-000086) — AR $3,201M flat YoY, no client
  payment-stretching; TTD pays suppliers in advance (float works against them, not for
  them); H1 FCF ex-WC ~$292M, owner earnings after SBC ~$73M (thin — SBC ~$440M/yr ≈ 8%
  of market cap); buybacks throttled to $78M in Q2 vs $1.38B FY25 pace.
- **Amazon DSP pressure real and corroborated** — fee-stance softening (eMarketer/Digiday),
  Advertiser Perceptions 46% vs 38% most-used DSP, Publicis avoid-memo + Publicis/Omnicom
  fee audits, expert channel checks showing share loss incl. Europe/CPG. Competitive +
  macro, not macro alone. Counter: pharma win-back at +114%, record March JBP signings.
- **Political CTV sized** — $2.5-2.7B this cycle (+128% vs 2022), lands Sept-Oct. Bearish
  read (guiding −12% into the wave) governs underwriting; bullish read (semi-mechanical
  inflows excluded from a no-improvement guide) raises P(Q3 optics beat).
- **Management reload assessed** — credible: Olmstead (2x public CFO), Argyilan (Roundel/
  Albertsons/Uber — highest fit), Kundra (COO, flags noted), Lamprecht (7 yrs Amazon BD),
  Rinaldi (Hershey), **Gavin (CMO, verified 8/7: Zendesk CCO + interim CMO, Google Cloud
  narrative strategy, ~decade at Expedia Group as CCO/SVP Global Comms; effective 6/15,
  reports to Green — credible B2B tech comms/brand operator, not ads-native; the reload's
  ads-native depth comes from Argyilan and board member Penry Price)**. Board: Vollero
  (Reddit CFO), Haddad, Price (LinkedIn ads, comp chair). Context: partly forced (Kayyal
  dismissed, Nasdaq notice 3/25). All impact ramps 2027+.

**Open (= the checkpoint calendar in YAML):** Zuma reception, political-flow check,
Q3 print / Gate E test, insider tape, Q4 guide trajectory.

## Ad-cycle context (added 2026-08-07)

Where the ad market sits, and what it does to the paths:

- **Cycle position: late-cycle consolidation, not contraction.** Total ad spend still
  growing mid-single digits; Q2'26 walled gardens accelerated (GOOGL ads +14%, META +27%,
  AMZN +26%) while the middle tier cracked (TTD +3%, APP miss) and CPG/auto budgets
  tightened. Classic flight-to-measurability. Implication: part of TTD's decline is
  cyclical consolidation (reverses with the cycle → supports Path C), part is permanent
  share loss (Amazon evidence → Path A). Both are real; the mix is the November question.
- **What the market prices:** mid-tier adtech already carries a private recession
  (TTD 8.1x fwd, SNAP 6.8x, PINS 9.8x, CRTO 3.8x — 30-70% off highs); the walled gardens
  price zero downturn (GOOGL 24x, AMZN 26x, consensus still modeling double-digit 2027
  ad growth). Nobody prices an actual 2027 ad contraction, which Wall Street's own macro
  view puts near coin-flip odds (Moody's ~49% 12-mo recession probability, Aug 2026).
- **Path A floor stress:** the distressed-adtech cohort trades 4-10x forward earnings;
  Path A's 7-8x FCF multiple is mid-range of that cohort, not a floor. At CRTO-style
  ~4-5x, Path A's $7.50-8.50 becomes ~$6. The $7.00 stop sits above that stress point —
  it will fire before the worst-case multiple is reached. Sizing (damage budget) already
  assumes the stop works; no change needed, but the stop is load-bearing.
- **SSP anomaly (mildly constructive):** supply-side platforms MGNI and PUBM trade near
  52-week highs while the demand side burns — the market is pricing a demand-side share
  war, not the death of the open internet. TTD's problem is TTD's seat, not its arena.
- **Leading indicators to watch before spend data turns:** CMO surveys, agency
  organic-growth guides, and walled-garden guidance language — all crack before reported
  ad spend does. Wired into Gate E's macro qualifier and the 2026-10-30 checkpoint.

## Regime compatibility check

ORANGE (2026-08-06 read: SPY 20d +2.2%, TLT 20d −2.3%). Watchlist status is
regime-compatible — no capital at risk. Both entry gates already assume ORANGE-or-better:
Gate P's $8.50-9.00 embeds a full bear-path margin of safety, and Gate E requires
fundamental confirmation, not momentum. If regime is RED/DANGER when a gate clears, entry
defers per SYSTEM-CONTEXT regime rules. Any actual order runs DEPLOYMENT-CHECKLIST.md
fresh — no inheritance from V1 zones.

## Relationship to the V1 position

The existing 25 shares @ $20.33 belong to the V1 thesis and its EXIT recommendation
(decision due 2026-08-10 close). This candidate does not rescue them: V2 opening at
Watchlist means the position holds only if the operator formally overrides V1's EXIT. Clean
sequence: V1 closes with an EXIT (or CONVERTED) History entry; V2 competes for capital
from scratch through its gates. No silent rollover.
