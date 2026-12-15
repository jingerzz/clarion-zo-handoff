# ORCL — Oracle Corp. · Short Brief
**Short rank #1 of 6 — thesis intact, entry discipline required** · 2026-07-30 · Last 126.75 (13:46 ET) · Mkt cap $364.9B · the Principal, Elendil Labs

## Position context
Largest single-name short expression in the 13F put book: $1.07B notional (7,293,000 shares underlying) at 3/31. This was the fund's best trade — ORCL collapsed **−66.9% from its 9/10/25 high (345.72) to the 52-week low of 114.50 set 7/28** (−20.3% in the past month alone), and even after today's squeeze sits −63.3% from that high. Today it is squeezing +7.7% as the short book transfers to Citadel and covering flows hit.

## The short thesis — and why it is still live (primary sources)
FQ4/FY26 results (reported 6/10/26; FY26 10-K filed 6/22/26, doc `ORCL_10-K_20260622_..._57cfb812`):
- Record revenue, cloud revenue +47%, **RPO $638B (+363% YoY)** — the demand is not the problem
- **FY26 capex $55.7B**; **free cash flow negative**; management flagged **~$40B of additional debt/equity raising** ahead — the funding model is the problem
- Board/leadership transition (CEO Michael Sicilia) adds execution uncertainty at maximum capex intensity
- This is the purest public-market expression of "AI capex funded by leverage" — precisely the exposure a tightening Warsh Fed stresses (see long-book WARSH addendum: credit-channel pressure is the *unpriced* tightening tool). ORCL is where the long-book scenario and the short book meet: it is the short leg of the same macro trade
- Counterpoint: 21.3× trailing P/E after −63%, 1.6% dividend yield, $638B of contracted backlog — the easy money has been made; from here the short is a *funding-stress* bet, not a valuation bet

## Volume profile (1-yr, 50 bins — raw/ORCL_volume_profile_1y.json)
- POC **153.81**, value area **121.44–218.55**, HVN ladder 121.4 / 144.6 / 153.8 / 186.2
- Price sits at the *bottom* of the value area (VAL 121.44) — shorting here presses into the year's densest support shelf
- The 144.6–153.8 HVN band is the natural squeeze magnet — and it brackets the 20d swing high (149.07) and the structure stop (152.59)

## Trade plan (short)
| Item | Level | Basis |
|---|---|---|
| Entry — tier 1 (light) | **126.11–126.68** | plan_trade_levels limit-retrace; pressing the VAL — light size only |
| Entry — tier 2 (preferred) | **140.50–149.00** | squeeze into ATR-stop shelf (140.48) → 20d swing high (149.07) / 144.6 HVN — short the covering rally, not the low |
| Stop (hard) | **152.59** | 0.5×ATR above 20d swing high; also above the 153.8 POC → acceptance back inside value = thesis pause |
| T1 | **114.50–112.32** | 52-wk low retest → 2×ATR — cover 1/3, trail 1.5×ATR |
| T2 | **98.24** | 4×ATR; price discovery below the 121.4 HVN has no support memory |
| R:R | ~0.5 to T1 / ~1.1 to T2 from tier-1; **~5.9 to T2 from tier-2 midpoint (144.75, risk 7.84 vs reward 46.51)** | recommended stop |
| Time stop | 30 trading days | validated exit engine |

ATR(14) 7.04 (5.6%). The tool's own numbers say it: at current price the R:R is mediocre; the trade only works from the covering rally.

## Risks to the short
- **Citadel covering flow**: they now hold the short book and can cover $1B+ of ORCL patiently — that is sustained buying pressure (today's +7.7%)
- $638B RPO converting faster than expected, or a hyperscaler-style funding partner de-risking the capex
- At 21× with negative sentiment ubiquitous, the short is no longer contrarian; a debt raise that *prices well* is a squeeze catalyst
- Dividend + buyback capacity if capex is cut — the bear case dies the day management blinks on capex

## Catalysts
The flagged ~$40B raise (terms = the whole game); FQ1-27 results (Sep); RPO conversion rate; any OCI customer concentration news; 9/16 FOMC (funding-cost channel).

## Sources
1. FY26 10-K: SEC EDGAR acc 0001193125-26-277521 (filed 6/22/26), doc `ORCL_10-K_20260622_000119312526277521_57cfb812` · FQ4 8-K: `ORCL_8-K_20260610_000119312526265848_f4819d68`
2. FQ4-26 PR: oracle.com/news/announcement/q4fy26-earnings-release-2026-06-10/ · capex/FCF/raise coverage: zerohedge.com ("another $40BN debt/equity capital raise coming"), erp.today ($638B backlog funding test), howtheymake.money (negative FCF), tradingkey.com ($55.7B capex)
3. Put position: raw/SA_13F_Q1-2026_put_book.csv (EDGAR acc 0002045724-26-000008)
4. Prices/volume: raw/ORCL_daily_1y_20250730-20260729.csv + raw/intraday_snapshot_20260730.json · Profile: raw/ORCL_volume_profile_1y.json · Levels: raw/trade_levels_short_20260730.json
5. Event: CNBC 7/30 · WSJ via StreetInsider (Citadel)

---
*the Principal · Co-Founder, Elendil Labs · Snapshot 2026-07-30 · Not investment advice; levels are scaffolding, edge is the thesis.*
