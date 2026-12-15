# AVGO — Broadcom Inc. · Short Brief
**Short rank #4 of 6 — avoid; the thesis was internally inconsistent** · 2026-07-30 · Last 386.15 (13:46 ET) · Mkt cap $1.84T · the Principal, Elendil Labs

## Position context
$1.01B put notional (3,251,100 shares underlying) at 3/31. AVGO is −22% from its 6/3 high (495.00) but only −0.6% over the past month — **it barely participated in the July semi rout**, the clearest relative-strength signal in the entire short book. Today +4.3% on the covering flow.

## Why this short doesn't work (primary sources)
FQ2-26 results (reported 6/3/26; PR at investors.broadcom.com):
- **AI revenue $10.8B, roughly doubled YoY** — custom ASICs + networking are taking share of AI capex, not losing it
- The stock fell on the print (expectations, not results) and then *stopped falling* — July's relative strength vs SMH (−0.6% vs −20.2%) is the market saying AVGO is the structural winner of any shift away from merchant GPUs
- The internal inconsistency: Leo was short NVDA (merchant GPU) *and* AVGO (the custom-silicon alternative) *and* long the memory/power complex that serves both. If AI compute demand persists in any form, one of those semi shorts is wrong — AVGO's ASIC franchise is precisely what wins in a "hyperscalers optimize costs" world
- Valuation is the only bear leg: 62.3× trailing P/E, $1.84T cap. But VMware-inflated GAAP trailing earnings overstate the multiple; the market pays for the ASIC backlog
- Balance sheet: cash-machine profile, dividend growing — nothing forces anything

## Volume profile (1-yr, 50 bins — raw/AVGO_volume_profile_1y.json)
- POC **339.23**, value area **309.35–386.17**; HVN at 339.2 and **377.6**
- Current price sits exactly at VAH (386.17) on its HVN — this is *acceptance*, not extension; there is no squeeze premium to harvest here (1-mo move ≈ flat)
- No LVNs of note — the profile is dense and orderly; moves through it grind rather than cascade

## Trade plan (short — for completeness; recommendation is NO position)
| Item | Level | Basis |
|---|---|---|
| Entry (if forced) | **385.11–386.21** | plan_trade_levels limit-retrace |
| Stop | **416.74** | 2×ATR |
| T1 / T2 | **354.58 / 323.50** | 2×/4×ATR; SMA200 365.78 and 10d low 357.80 en route |
| R:R | 1.0 / 2.0 per exit engine — but the thesis leg is absent | |

ATR(14) 15.54 (4.0%). Mechanical R:R is fine; the problem is there is no *reason* — no squeeze premium (flat month), no funding stress (cash machine), no disruption story (it's the disruptor).

## Verdict
**Not a good short.** Of the six, AVGO has the strongest fundamental momentum (AI revenue doubling), the strongest relative strength through the rout, and no flow tailwind for shorts. If the view is "AI capex slows," express it through SMH (diversified) or ORCL (funding stress) — not through the name taking share. If anything, AVGO belongs on the *long* watchlist on a break back inside value (<377).

## Risks (if shorted anyway)
FQ3-26 report (early Sep) with another AI-revenue double; new hyperscaler ASIC win announcements; index flows ($1.84T mega-cap in every benchmark); Citadel covering.

## Sources
1. FQ2-26 PR: investors.broadcom.com/news-releases (6/3/26) · AI revenue $10.8B coverage: tech-insider.org, qz.com, cnbc.com/2026/06/03/broadcom-avgo-earnings-report-q2-2026.html
2. 10-Qs indexed in sec-rag-local: `AVGO_10-Q_20260609_000173016826000054_f375f849` (FQ2-26), `AVGO_10-Q_20260311_000173016826000016_291dfce5` (FQ1-26)
3. Put position: raw/SA_13F_Q1-2026_put_book.csv (EDGAR acc 0002045724-26-000008)
4. Prices/volume: raw/AVGO_daily_1y_20250730-20260729.csv + raw/intraday_snapshot_20260730.json · Profile: raw/AVGO_volume_profile_1y.json · Levels: raw/trade_levels_short_20260730.json

---
*the Principal · Co-Founder, Elendil Labs · Snapshot 2026-07-30 · Not investment advice; levels are scaffolding, edge is the thesis.*
