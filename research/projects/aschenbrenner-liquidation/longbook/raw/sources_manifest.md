# Sources Manifest — Aschenbrenner Liquidation Longs (2026-07-30)

All raw files in this folder, with origin and retrieval provenance. Retrieved 2026-07-30 ~16:11–16:45 UTC unless noted.

## Price / market data
| File | Content | Source |
|---|---|---|
| `{TICKER}_daily_1y_20250730-20260729.csv` | Daily OHLCV, split-adjusted, RTH, 251 bars (2025-07-30 → 2026-07-29) | Robinhood MCP `get_equity_historicals` (interval=day, adjustment=split) |
| `intraday_snapshot_20260730.json` | Partial 7/30 session bar (O/H/L/last/volume, ~12:41 ET) | Robinhood MCP `get_equity_fundamentals` + `get_equity_quotes` |
| `{TICKER}_volume_profile_1y.json` | 50-bin volume-at-price profile computed from the 1-yr daily CSV (bar volume spread uniformly across bar H–L); POC, 70% value area (VAH/VAL), HVN/LVN nodes | Computed 2026-07-30; method noted here, inputs = the CSVs above |
| `trade_levels_20260730.json` | Entry limit zones, structure/ATR stops, ATR + structure targets per name | single-stock-strat-v2 MCP `plan_trade_levels` (long, 30d horizon, limit_retrace), data refreshed to 7/30 via `refresh_data` (tastytrade+yfinance) |

## Positioning
| File | Content | Source |
|---|---|---|
| `SA_13F_Q1-2026_holdings.csv` | Full 42-line information table, Situational Awareness LP 13F-HR, period 2026-03-31 | SEC EDGAR, accession 0002045724-26-000008, infotable `salp13fq1xml.xml` — https://www.sec.gov/Archives/edgar/data/2045724/000204572426000008/ |

## SEC filings (indexed in sec-rag-local for full-text retrieval; cite by doc_id)
| Ticker | doc_id | Filing |
|---|---|---|
| BE | `BE_10-K_20260209_000162828026006516_50f07ebc` | FY2025 10-K (filed 2/9/26) |
| SNDK | `SNDK_10-Q_20260501_000162828026029401_067280d6` | FQ3-26 10-Q (filed 5/1/26); also 10-K 8/21/25, 10-Qs 11/7/25 & 1/30/26 |
| CRWV | `CRWV_10-Q_20260508_000176962826000222_d151e0c8` | Q1-26 10-Q (filed 5/8/26); also 10-K 3/2/26 + 8-Ks, Form 4s, DEF 14A |
| IREN | `IREN_10-Q_20260508_000187884826000026_8255ac15` | FQ3-26 10-Q (filed 5/8/26); also FQ2 & FQ1 10-Qs |
| CORZ | `CORZ_10-Q_20260728_000183934126000014_c94064d6` | Q2-26 10-Q (filed 7/28/26, incl. AMD lease subsequent event); also Q1-26 10-Q, FY25 10-K |
| APLD | `APLD_10-K_20260729_000114487926000048_948a9fcd` | FY2026 10-K (filed 7/29/26); also FQ2/FQ3 10-Qs |

## Press releases / transcripts / news (fetched 7/30/26)
- BE Q2-26 results: BusinessWire PR https://www.businesswire.com/news/home/20260728460825/en/ · summary https://www.stocktitan.net/news/BE/bloom-energy-reports-record-second-quarter-2026-financial-results-ldr8nkxk210v.html · transcript: Seeking Alpha https://seekingalpha.com/article/4926584 / Investing.com
- SNDK FQ3-26 results: Sandisk IR https://www.sandisk.com/company/newsroom/press-releases/2026/2026-04-30-sandisk-reports-fiscal-third-quarter-2026-financial-results · transcript: Motley Fool https://www.fool.com/earnings/call-transcripts/2026/04/30/sandisk-sndk-q3-2026-earnings-transcript/
- CRWV Q1-26 call: company-hosted FactSet corrected transcript (primary) https://s205.q4cdn.com/133937190/files/doc_financials/2026/q1/CoreWeave-Inc-CRWV-US-Q1-2026-Earnings-Call-7-May-2026-5_00-PM-ET.pdf
- IREN $2.8B contracts + ARR>$4B: IR PR 7/20/26 https://iren.gcs-web.com/news-releases/news-release-details/iren-signs-28bn-new-customer-contracts-leading-ai-developers · FQ3 transcript: Motley Fool 5/8/26
- CORZ Q2-26 results: https://www.stocktitan.net/news/CORZ/core-scientific-announces-second-quarter-2026-hjh3n8rv455q.html · AMD deal: CoinDesk 7/28 https://www.coindesk.com/business/2026/07/28/core-scientific-lands-amd-ai-deal-as-bitcoin-mining-operation-winds-down · CRWV acquisition vote-down: DCD https://www.datacenterdynamics.com/en/news/coreweave-core-scientific-deal-ended/
- APLD FY26 results: IR PR https://ir.applieddigital.com/news-events/press-releases/detail/159/ · +150MW CRWV lease https://ir.applieddigital.com/news-events/press-releases/detail/128/
- Event coverage: CNBC 7/30 https://www.cnbc.com/2026/07/30/leopold-aschenbrenners-hedge-fund-is-facing-steep-ai-losses.html · WSJ Citadel purchase via https://www.streetinsider.com/Hedge+Funds/Citadel+Buys+Bulk+Of+Situational+Awareness+Portfolio+-+WSJ/26841503.html · Bloomberg https://www.bloomberg.com/news/articles/2026-07-30/citadel-snaps-up-ai-stocks-from-situational-awareness-amid-rout
- Macro: fomc-intel MCP regime read / market-pricing axis / two-axis state, data as of 7/29/26 FOMC.

## Known gaps
- APLD FY26 10-K finished indexing post-save (doc_id `APLD_10-K_20260729_000114487926000048_948a9fcd`, plus FQ2/FQ3 10-Qs `...3fddb9ce`, `...6fdbfd78`); brief figures were sourced from the company IR press release and are consistent with the filing metadata.
- SNDK FQ4-26 report was not yet released as of 7/30; guidance figures are management's (4/30/26 call).
- 13F positions are 3/31/26 marks — the book likely changed before the July unwind; block prices in the Citadel transaction are not public.
