# SMH — VanEck Semiconductor ETF · Short Brief
**Short rank #3 of 6 — hedge instrument, not an alpha short** · 2026-07-30 · Last 538.24 (13:46 ET) · Fund AUM ~$66.7B · the Principal, Elendil Labs

## Position context
The largest line in the entire put book: **$2.04B notional** (5,327,900 shares underlying) at 3/31 — Leo's index-level bet against the AI-semiconductor complex. It finally worked in July: SMH is **−20.2% in the past month** (671.83 high 6/22 → 503.63 low 7/29), before today's +6.7% squeeze to 538.24 as the puts unwind.

## The case (such as it is)
- SMH is 25 US-listed semi names, market-cap weighted — NVDA/AVGO/TSM dominate. A short here is a macro statement about AI capex, not company analysis
- Trailing P/E ~42 for the basket; the July decline has already taken it below its value-area midpoint
- Under the Warsh-tightening scenario (see long-book WARSH addendum), an SMH short is the natural **hedge leg** against the dislocation longs (BE/CORZ/IREN/APLD are all levered to the same AI-datacenter capex cycle): it hedges the common factor without shorting any single name's idiosyncratic catalyst
- As a standalone alpha short it is weak: you are short the best balance sheets in the complex (NVDA net cash, AVGO cash machine) at an already-corrected price

## Volume profile (1-yr, 50 bins — raw/SMH_volume_profile_1y.json)
- POC **393.06** (deep below — the pre-rally base), VAH **526.55**; HVN at 565.8 above
- **LVN band 448–519** directly below current price: acceptance is thin between here and the SMA200 (449.52) — if 503.63 breaks, the traverse to ~450 is fast
- Current 538 is just above VAH 526.55 — the squeeze has carried it back to the top of value; rejection here is the short trigger, acceptance above 565.8 HVN the invalidation

## Trade plan (short / hedge overlay)
| Item | Level | Basis |
|---|---|---|
| Entry — tier 1 | **537.00–538.20** | plan_trade_levels limit-retrace; VAH rejection zone |
| Entry — tier 2 | **565.80–574.20** | HVN 565.8 / SMA20 (574.19) on a fuller squeeze |
| Stop (hard) | **591.18** | 2×ATR (tool's ATR stop; tighter than the 641 structure stop — appropriate for a hedge, not a conviction short) |
| T1 | **503.60–484.00** | 7/29 low retest → 2×ATR (484.02) — cover half |
| T2 | **449.50–430.40** | SMA200 (449.52) at the bottom of the LVN band → 4×ATR (430.44) |
| R:R | ~1.0 to T1 / ~2.0 to T2 from tier-1 vs the 591 stop | ATR stop |
| Time stop | 30 trading days | validated exit engine |

ATR(14) 26.79 (5.0%). Sizing note: as a hedge, size to the long book's semi-beta, not to this trade's own R:R.

## Risks to the short
- **You are shorting the index the Citadel covering flow is buying** — the put book transfer means mechanical upward pressure near-term (today's +6.7%)
- NVDA earnings (late Aug) is an index-level event: a beat gaps SMH through any stop
- The July decline already delivered a full ATR-multiple move; mean-reversion risk is elevated
- Dividend/borrow costs are trivial for SMH but roll timing matters if expressed in puts as he did — theta killed his position for months before July paid

## Catalysts
NVDA FQ2-27 (late Aug); AMD Q2 (early Aug); 9/16 FOMC (the macro leg); memory/NAND pricing datapoints (feeds the complex); Citadel distribution completion.

## Sources
1. Put position: raw/SA_13F_Q1-2026_put_book.csv (EDGAR acc 0002045724-26-000008 — largest line in the filing)
2. ETF profile/AUM/P-E: Robinhood fundamentals snapshot 7/30 (25-name cap-weighted US semi index)
3. Prices/volume: raw/SMH_daily_1y_20250730-20260729.csv + raw/intraday_snapshot_20260730.json · Profile: raw/SMH_volume_profile_1y.json · Levels: raw/trade_levels_short_20260730.json
4. Event: CNBC 7/30 · WSJ via StreetInsider (Citadel) · Warsh scenario: ../../longbook/WARSH_scenario_20260730.md

---
*the Principal · Co-Founder, Elendil Labs · Snapshot 2026-07-30 · Not investment advice; levels are scaffolding, edge is the thesis.*
