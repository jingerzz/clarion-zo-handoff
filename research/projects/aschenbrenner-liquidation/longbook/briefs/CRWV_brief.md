# CRWV — CoreWeave, Inc. · Long Brief
**Rank #4 of 6** · Prepared 2026-07-30 · Last 75.41 (12:11 ET) · Mkt cap $41.3B · the Principal, Elendil Labs

## Event context
Situational Awareness held 7,177,919 CRWV shares ($556.1M) plus $140.6M of calls at 3/31 (~0.27 days ADV). CRWV set its **52-week low (60.55) on 7/29** during the forced unwind — down 51% from the October 2025 high (153.20) and 56% from its May high — then bounced +24.0% on 7/30 after Citadel took the fund's book (WSJ). This was already the most out-of-favor name in the group before the liquidation; sentiment, not backlog, has driven the decline.

## Fundamentals (primary sources)
Q1 2026 (10-Q filed 5/8/26; company-hosted FactSet call transcript, 5/7/26):
- Revenue **$2.078B, +112% YoY, +32% QoQ**; adjusted EBITDA **$1.2B (56% margin)**; net loss $740M (vs $315M LY)
- Operating cash flow **$2.98B** in the quarter (10-Q cash flow statement)
- **Revenue backlog $99.4B**, +~50% QoQ, ~4× YoY — CFO Nitin Agrawal: "36% expected to be recognized in the next 24 months and 75% in the next four years"
- **FY26 guide: revenue $12–13B**; adj. operating income $900M–1.1B; **2026 exit ARR $18–19B; 2027 ARR target >$30B with >75% already contracted**
- Customers: "the world's four preeminent AI model developers… 9 of the 10 AI leaders outside China" (CEO Intrator); **Meta $21B agreement (April)**; Anthropic added; Jane Street $6B expansion; 10 customers ≥$1B committed
- Power: **>1GW active** (Q1 milestone), **>3.5GW contracted**; ~50 data centers; 2026 target >1.7GW active
- Financing: >$20B raised YTD at Q1 + >$10B post-Q1; **DDTL 4.0 $8.5B at <6% cost, first investment-grade-rated (A− equivalent) HPC-infrastructure-backed facility**; FY26 capex $31–35B
- Risk factors (10-Q Item 1A): NVIDIA GPU supply reliance, limited supplier base, third-party data-center/power dependence, **revenue concentrated in a small number of customers**
- Note: CRWV's all-stock acquisition of CORZ was voted down (Oct 2025) — capacity now leased from third parties incl. Applied Digital (150MW+ additions)

## Volume profile (1-yr daily, 50 bins — see raw/CRWV_volume_profile_1y.json)
- POC **80.01**, value area **72.59–115.21**, HVN at 80.0 and **94.8** (≈ SMA50 94.36 — strong confluence)
- No meaningful LVN below current price: 60–75 is all traversal from the July decline; the 7/29 low (60.55) is the only structure beneath
- Current 75.4 sits just above VAL 72.59 — same read as IREN: re-acceptance into the value area targets POC 80 first, then the 94–95 shelf

## Trade plan
| Item | Level | Basis |
|---|---|---|
| Entry — tier 1 (starter) | **74.22–75.50** | plan_trade_levels limit-retrace zone; VAL re-entry |
| Entry — tier 2 (core add) | **67.60–72.60** | 7/30 gap open (67.60) ↔ VAL (72.59) |
| Stop (hard) | **57.09** | Structure: 0.5×ATR below 60.55 capitulation/52-wk low — below it the name is in price discovery with no support memory |
| T1 | **88.72** | 2×ATR; past POC 80 — trim, trail 1.5×ATR |
| T2 | **94.4–102.6** | HVN 94.8 / SMA50 94.36 / SMA200 95.19 cluster, then 4×ATR 102.58 |
| Stretch | 138.25 | 60d swing high — only if backlog conversion re-rates the story (R:R 3.6) |
| Risk : Reward | ~1 : 1.5 to T2 from tier-1; ~1 : 2.5 from tier-2 midpoint (70.10) | recommended stop |
| Time stop | 30 trading days | validated exit engine |

ATR(14) 6.93 (9.2% of price).

## Risks
- **Leverage and capex intensity**: $31–35B FY26 capex against $12–13B revenue; the model needs functioning debt markets — the July risk-off is exactly the environment that stresses it
- Customer concentration (10-Q Item 1A) — offset partially by Meta/OpenAI-class counterparties, but a single renegotiation moves the backlog number
- Backlog ≠ revenue: recognition timing (36% in 24 months) leaves long-tail duration risk if AI compute pricing deflates
- NVIDIA supply/pricing dependence; component inflation passed to clients only prospectively
- Fed evidence leaning tightening into 9/16 is a direct multiple headwind for levered growth

## Catalysts
Q2 2026 earnings (~mid-Aug): backlog progression past $99.4B, capex guide discipline; new $1B+ customer announcements; debt-market prints (next DDTL pricing = market's live verdict on the model); 1.7GW active-power progress.

## Sources
1. Q1-26 10-Q — SEC EDGAR acc 0001769628-26-000222 (filed 5/8/26); indexed as `CRWV_10-Q_20260508_000176962826000222_d151e0c8` (sec-rag-local; cash-flow node 0008, risk factors node 0014, MD&A node 0009). Full CRWV filing set indexed incl. 10-K 3/2/26, 8-Ks, DEF 14A
2. Q1-26 earnings call — corrected FactSet transcript hosted by company IR: s205.q4cdn.com/133937190/files/doc_financials/2026/q1/CoreWeave-Inc-CRWV-US-Q1-2026-Earnings-Call-7-May-2026-5_00-PM-ET.pdf (fetched 7/30/26; backlog, guidance, Meta, DDTL 4.0 quotes)
3. CORZ acquisition vote-down: datacenterdynamics.com/en/news/coreweave-core-scientific-deal-ended/
4. APLD lease expansion: ir.applieddigital.com/news-events/press-releases/detail/128/
5. 13F position: raw/SA_13F_Q1-2026_holdings.csv (EDGAR acc 0002045724-26-000008)
6. Prices/volume: raw/CRWV_daily_1y_20250730-20260729.csv + raw/intraday_snapshot_20260730.json (Robinhood)
7. Volume profile: raw/CRWV_volume_profile_1y.json · Trade levels: raw/trade_levels_20260730.json (single-stock-strat-v2)
8. Event: CNBC 7/30 · WSJ via StreetInsider (Citadel) · IR: investors.coreweave.com

---
*the Principal · Co-Founder, Elendil Labs · Snapshot 2026-07-30 · Not investment advice; levels are scaffolding, edge is the thesis.*
