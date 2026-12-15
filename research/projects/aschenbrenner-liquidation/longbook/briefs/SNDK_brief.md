# SNDK — Sandisk Corp. · Long Brief
**Rank #6 of 6** · Prepared 2026-07-30 · Last 1,259.49 (12:11 ET) · Mkt cap $187.6B · the Principal, Elendil Labs

## Event context
Situational Awareness held 1,140,119 SNDK shares ($724.4M) plus $388.8M of calls at 3/31 — **$1.11B, his largest long by dollar value** — and the memory-supercycle thesis behind it (with SK Hynix, held offshore) is what blew the fund up. SNDK fell −57.6% from its 6/22 intraday high (2,354.39 → 998.19 intraday 7/29; −56.5% close-to-close, 2,335 on 6/25 → 1,015.89), a ~$200B market-cap round trip in five weeks, then bounced +24.0% on 7/30 as Citadel absorbed the fund's book (WSJ). It ranks last here **not on fundamentals — the numbers are the best in the group — but because owning it is re-underwriting the exact trade that just failed**, days before its own earnings print.

## Fundamentals (primary sources)
FQ3 2026 (quarter ended 4/3/26; IR PR 4/30; 10-Q filed 5/1/26):
- Revenue **$5.95B, +97% QoQ, +251% YoY**; gross margin **78.4%** (+27.5pp QoQ)
- **GAAP net income $3.615B — diluted EPS $23.03** (non-GAAP $23.41)
- Segments: **Datacenter $1.467B (+645% YoY)**, Edge $3.663B (+295%), Consumer $820M (+44%)
- Balance sheet: cash **$3.735B**, **zero debt** (all LT debt repaid), equity $13.78B; buyback authorized
- **FQ4-26 guidance (given 4/30): revenue $7.75–8.25B, non-GAAP EPS $30.00–33.00, GM 78.9–80.9%**
- Five "New Business Model" long-term agreements signed (3 in FQ3, 2 more in FQ4-to-date) — take-or-pay-style pricing stability
- CEO Goeckeler: "a fundamental inflection point… deliberate shift in our mix toward the highest-value end markets, led by Datacenter"
- Reported backlog ~$42B (press coverage, 7/2026); Spun off from Western Digital 2/21/25
- Arithmetic: guided FQ4 EPS midpoint ($31.50) annualized ≈ $126 → **~10× forward earnings at 1,259**. The market is pricing NAND ASPs as peak-cycle, not plateau

## Volume profile (1-yr daily, 50 bins — see raw/SNDK_volume_profile_1y.json)
- Profile spans the full 40→2,354 advance. Relevant upper structure: **HVN 942.67** (top of value area — VAH), **LVN 1,174** (current price zone = thin), HVN 1,405 above
- **Current price sits in a low-volume air pocket**: 1,050–1,350 has little acceptance; price will move fast through it in either direction
- 7/29 low (998.19) landed on the 942–1,000 HVN shelf — the same "defend the shelf" behavior as BE at 157
- Below 940: value area extends to 618 (POC) — that's the risk if the cycle thesis actually breaks

## Trade plan (starter size only — see risks)
| Item | Level | Basis |
|---|---|---|
| Entry — tier 1 (light starter) | **1,243–1,266** | plan_trade_levels limit-retrace zone — in the air pocket; treat as a trade, not a position |
| Entry — tier 2 (preferred) | **1,020–1,120** | Gap zone above the 998 low / 942–1,000 HVN shelf; only fills on retracement |
| Stop (hard) | **870.31** | 2×ATR (wider than the 902 structure stop); below the 942 VAH shelf → cycle-break confirmation |
| T1 | **1,535–1,639** | SMA20 1,535 → 2×ATR 1,638.95 — trim hard, trail 1.5×ATR |
| T2 | **2,023** | 4×ATR; below the 2,052 20d swing high |
| Risk : Reward | ~1 : 2.0 to T2 from tier-1 (per exit engine); better from tier-2 | recommended stop |
| Time stop | 30 trading days | validated exit engine |

ATR(14) **192 points (15.2% of price)** — highest volatility in the group. Size at a fraction of normal risk.

## Risks
- **This is the broken crowded trade.** July's −55% happened on *rising* earnings expectations — it is a multiple/durability repricing. Buying the dip is a bet the memory cycle plateaus rather than rolls; SK Hynix/Samsung supply decisions, not Sandisk execution, decide that
- **FQ4-26 earnings imminent (early August)**: the $30–33 EPS bar is enormous; even a beat can sell off if FY27 NAND pricing commentary softens. Entering full size before the print is gambling on a binary
- Cyclical memory: 78% gross margins are historically unsustainable in NAND; NBM agreements are untested through a downcycle
- Momentum structure broken: price below SMA20 (1,535) and SMA50 (1,711); SMA200 (837) is far below — the technical floor and the fundamental story don't meet until the 940–1,000 shelf
- Citadel distribution overhang applies here too

## Catalysts
FQ4-26 earnings + FY27 guide (early Aug — the decisive event); NAND contract-pricing datapoints (TrendForce et al.); NBM agreement additions; buyback execution at these levels.

## Sources
1. FQ3-26 results PR: sandisk.com/company/newsroom/press-releases/2026/2026-04-30-sandisk-reports-fiscal-third-quarter-2026-financial-results · investor.sandisk.com (fetched 7/30/26)
2. FQ3-26 earnings call transcript: fool.com/earnings/call-transcripts/2026/04/30/sandisk-sndk-q3-2026-earnings-transcript/ · investing.com · alphastreet
3. FQ3-26 10-Q — SEC EDGAR acc 0001628280-26-029401 (filed 5/1/26); indexed as `SNDK_10-Q_20260501_000162828026029401_067280d6` (sec-rag-local; MD&A node 0025); also 10-K 8/21/25 + two earlier 10-Qs indexed
4. Backlog/valuation coverage: finance.yahoo.com "SanDisk's $42 Billion Backlog Is Real…" · ts2.tech "-55% July rout erases nearly $200 billion"
5. 13F position: raw/SA_13F_Q1-2026_holdings.csv (EDGAR acc 0002045724-26-000008)
6. Prices/volume: raw/SNDK_daily_1y_20250730-20260729.csv + raw/intraday_snapshot_20260730.json (Robinhood)
7. Volume profile: raw/SNDK_volume_profile_1y.json · Trade levels: raw/trade_levels_20260730.json (single-stock-strat-v2)
8. Event: CNBC 7/30 · stocktwits (SNDK named among loss drivers) · WSJ via StreetInsider (Citadel)

---
*the Principal · Co-Founder, Elendil Labs · Snapshot 2026-07-30 · Not investment advice; levels are scaffolding, edge is the thesis.*
