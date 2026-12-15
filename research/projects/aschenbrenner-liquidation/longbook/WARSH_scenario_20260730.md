# Scenario Addendum — Underwriting the Book Against a Warsh Fed That Tightens
Prepared 2026-07-30 · Companion to README.md and the six briefs · the Principal, Elendil Labs

## Scenario definition
Kevin Warsh was confirmed as Fed Chair 5/13/26 and sworn in 5/22/26 — the June and July FOMC meetings were already his. The question: if his Fed eventually **raises rates** — and/or tightens through non-rate channels — do the rankings change?

fomc-intel state (as of 7/29 meeting): stated regime (statement-parsed) = Easing; but 50% of weighted evidence leans tightening ("Potential pivot → tightening," high conviction), inflation strongly tightening (Dallas Fed trimmed-mean PCE), and the deterministic market-pricing axis reads **tightening (net lean +0.4)**: 2y 4.31% (+47bp/90d), 2y−funds **+68bp** (hikes priced), curve +34bp. Quadrant: "rate-led tightening."

## What's priced vs. what isn't
The user's instinct is right: **the rate leg is substantially pre-priced.** A 2y trading 68bp above funds implies ~2–3 hikes already in the curve; these stocks just took a −38% to −57% drawdown partly on that repricing. A Warsh hike that merely validates the curve is not new information.

What is **not** priced sits in the non-rate toolkit, which maps to Warsh's long-stated doctrine (smaller Fed footprint, balance-sheet discipline, skepticism of Fed credit allocation):
1. **Balance-sheet / liquidity drain.** Net liquidity (WALCL−TGA−RRP) has been *building* — +$222B over 91 days per FRED — and that build is part of why a $24B fund's liquidation cleared in one negotiated block. Accelerated QT / runoff reversal is a direct multiple headwind for high-beta AI infra and would make the *next* forced seller's exit disorderly.
2. **Credit-channel pressure.** Macroprudential scrutiny of bank lending to private credit and of datacenter-secured structures would hit the neocloud financing chain — exactly the DDTL/securitized-HPC market CRWV pioneered and APLD depends on.
3. **Reaction-function uncertainty itself.** A chair willing to use unconventional tightening widens the distribution; that is a volatility tax on long-duration, financing-dependent equities regardless of the funds rate path.

## Per-name sensitivity to tightened financial conditions
| Ticker | Leverage / funding need | Self-funding? | Insulation | Verdict under tightening |
|---|---|---|---|---|
| SNDK | Zero debt, $3.7B cash, buyback | Yes — massively cash-generative (78% GM) | 10× fwd EPS already a de-rated multiple | **Biggest beneficiary of the lens shift** — its risk (NAND cycle) is supply-driven, not Fed-driven |
| BE | $2.67B cash, GAAP-profitable, positive OCF | Yes | Customers are FCF-rich hyperscalers, not levered neoclouds | Survives; the 75× fwd multiple is the one vulnerability |
| CORZ | $4.3B LT debt, negative book equity, converts | No — but near-term funded ($1.82B liquidity vs ~$1.0B commitments) | 15-yr take-or-pay with AMD credit support | Holds mid-rank; watch refinancing windows |
| IREN | Modest debt, historically equity-funded | Partially (profitable) | Owns its power/land; GPU financing is the growth lever | Dilution risk rises as the equity multiple compresses |
| CRWV | $31–35B FY26 capex funded in debt markets | No | IG rating (A− equiv, <6%), $99.4B contracted backlog | Most exposed to channel #2 — the debt market IS the business model |
| APLD | $5.0B secured debt above the equity | No | Take-or-pay leases, but tenant chain = CRWV credit | Most exposed overall: financing-dependent AND concentrated |

## Re-ranked under the Warsh-tightening scenario
| Rank | Base (dislocation) | Warsh-tightening | Move |
|---|---|---|---|
| 1 | CORZ | **BE** | ▲ balance sheet + self-funding win |
| 2 | BE | **SNDK** | ▲▲▲▲ from #6 — net cash, de-rated multiple, Fed-independent risk |
| 3 | IREN | **CORZ** | ▼ contracted revenue holds it up despite leverage |
| 4 | CRWV | **IREN** | ▼ dilution-funded growth in a compressed-multiple tape |
| 5 | APLD | **CRWV** | ▼ debt-market dependence is the direct target of non-rate tightening |
| 6 | SNDK | **APLD** | ▼ levered, secured, single-tenant-chained |

The honest summary: **the dislocation ranking and the tightening ranking are nearly inverses.** The forced-sale trade favors the names whose sellers were most non-fundamental (CORZ, BE); the tightening lens favors the names that never need to ask capital markets for permission (SNDK, BE). **BE is the only name near the top of both lists** — which is an argument for making it the core position and treating the rest as scenario-weighted satellites.

## Portfolio construction under the scenario
- Blend, don't switch: weight ~60/40 base/tightening unless the signals below fire — that lands BE #1 overall, CORZ and SNDK co-#2, IREN #4, CRWV #5, APLD #6
- Prefer tier-2 (retracement) entries everywhere; skip tier-1 starters in CRWV/APLD; cap CRWV+APLD combined at one position's worth of gross
- SNDK: the scenario upgrade does NOT override the earnings binary (FQ4 print early Aug, $30–33 EPS bar) — enter after the print or at the 1,020–1,120 shelf, not before
- Hedge the common factor, not each name: short 2y (or payer swaption proxy) against the book, or simply run lower gross into 9/16
- Time stops matter more under tightening: forced-seller bounces that fail within 30 sessions in a draining-liquidity tape don't get second chances

## Tells to watch (in order of information value)
1. **Net liquidity series (WALCL−TGA−RRP, FRED)** — the +$222B/91d build reversing is the non-rate tightening signal; fomc-intel `get_market_pricing_axis` tracks it
2. 2y−funds spread: >+90bp = market forcing the hike; collapsing toward 0 = scenario off
3. Next neocloud debt print (CRWV DDTL 5.0 or APLD notes): pricing vs. the <6% / A− benchmark is the live credit-channel verdict
4. 9/16 FOMC statement language on balance sheet + any Warsh speech on "Fed footprint" / private credit
5. fomc-intel stated-regime flip from Easing → the descriptor already warns "Potential pivot → tightening"

## Sources
- Warsh confirmation/swearing-in: cnbc.com/2026/05/13/kevin-warsh-wins-senate-confirmation-as-the-next-federal-reserve-chair.html · aljazeera.com/economy/2026/5/22/kevin-warsh-sworn-in-as-new-us-fed-chair · npr.org 5/13/26
- Regime/market pricing: fomc-intel MCP (`get_regime_read`, `get_market_pricing_axis`, `get_two_axis_state`, `get_fomc_calendar`), data as of 7/29/26; FRED primary series (DGS2, T10Y2Y, DGS2−DFF, WALCL−TGA−RRP)
- Balance-sheet/financing figures per name: see each brief's sources (10-K/10-Q citations in raw/sources_manifest.md)

---
*the Principal · Co-Founder, Elendil Labs · Snapshot 2026-07-30 · Scenario analysis, not investment advice.*
