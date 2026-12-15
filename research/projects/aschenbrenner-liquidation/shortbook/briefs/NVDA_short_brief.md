# NVDA — NVIDIA Corp. · Short Brief
**Short rank #5 of 6 — avoid; the de-rating already happened sideways** · 2026-07-30 · Last 193.75 (13:46 ET) · Mkt cap $4.77T · the Principal, Elendil Labs

## Position context
$1.57B put notional (8,992,300 shares underlying) at 3/31 — the second-largest line in the put book. The instructive fact: **NVDA went nowhere for a year** (52-wk range 164.07–236.54; now 193.75, −18% from the high, −2.5% over the rout month). His puts died of theta, not of being directionally wrong or right. Today +2.0%, the smallest squeeze in the book — because there was the least forced positioning to unwind.

## Why this short doesn't work (primary sources)
FQ1-27 results (reported 5/20/26; 8-K `NVDA_8-K_20260520_..._2ddb0e8a`; PR at nvidianews.nvidia.com):
- **Record revenue $81.6B** in the quarter; dividend raised; buyback expanded
- FY26 10-K (doc `NVDA_10-K_20260225_..._2031c0a6`) on file for concentration/risk detail
- The multiple has quietly de-rated to **31.8× trailing** — for context, that is a market-plus multiple for the most profitable hardware franchise in history. A year of flat price against growing earnings did the bears' work without paying them
- The bear case (custom ASIC substitution, hyperscaler capex digestion, China) is real but *slow* — it shows up as multiple compression over quarters, not as a 4×ATR downside event
- At 31.8× and sideways-for-a-year, NVDA is neither the crowded long it was in 2024–25 nor a broken story: it is dead-money-with-a-buyback, which is the worst possible profile for a short (negative carry, catalyst risk every 90 days)

## Volume profile (1-yr, 50 bins — raw/NVDA_volume_profile_1y.json)
- POC **182.19**, value area tight: **173.49–199.58**; HVNs 176.4/182.2; **LVNs above at 217–229** (the abandoned May run)
- A year of two-sided trade has built a dense balance area — price is mid-value at 193.75, sitting a hair above its SMA200 (193.00). Nothing to harvest in either direction
- The only asymmetric structure: below VAL 173.49 there is little acceptance down to the 164–165 lows

## Trade plan (short — for completeness; recommendation is NO position)
| Item | Level | Basis |
|---|---|---|
| Entry (if forced) | **193.80–194.00** | plan_trade_levels limit-retrace |
| Stop | **218.24** | 0.5×ATR above blowoff high 214.39 (structure) |
| T1 / T2 | **178.48 / 163.06** | 2×/4×ATR; VAL 173.49 and 52-wk low 164.07 en route |
| R:R | 0.63 / 1.27 per exit engine — poor | |

ATR(14) 7.71 (4.0%) — lowest volatility in the book; a short here is a slow bleed either way.

## Verdict
**Not a good short.** The market already executed the bear's multiple-compression thesis without a price decline. Shorting a 31.8× cash monster with a buyback, inside a one-year balance area, into an earnings print (late Aug) is negative-expectancy positioning. If the AI-capex-slowdown view is right, ORCL (funding stress) and SMH (index beta) capture it with better asymmetry. NVDA only becomes interesting as a short below **173.49** (value-area breakdown) — let price prove it first.

## Risks (if shorted anyway)
FQ2-27 earnings late Aug (an $80B+ print with raised guide gaps the stock); buyback support; any easing headline (NVDA is the index's rate-duration proxy); Citadel covering residue.

## Sources
1. FQ1-27 results 8-K: `NVDA_8-K_20260520_000104581026000051_2ddb0e8a` (sec-rag-local) · PR: nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-first-quarter-fiscal-2027 · $81.6B/dividend/buyback: stocktitan.net, intellectia.ai
2. FY26 10-K: `NVDA_10-K_20260225_000104581026000021_2031c0a6` (sec-rag-local)
3. Put position: raw/SA_13F_Q1-2026_put_book.csv (EDGAR acc 0002045724-26-000008)
4. Prices/volume: raw/NVDA_daily_1y_20250730-20260729.csv + raw/intraday_snapshot_20260730.json · Profile: raw/NVDA_volume_profile_1y.json · Levels: raw/trade_levels_short_20260730.json

---
*the Principal · Co-Founder, Elendil Labs · Snapshot 2026-07-30 · Not investment advice; levels are scaffolding, edge is the thesis.*
