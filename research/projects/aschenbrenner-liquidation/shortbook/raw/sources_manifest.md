# Sources Manifest — Aschenbrenner Short Book (2026-07-30)

Raw files in this folder, with origin and provenance. Retrieved 2026-07-30 ~17:46–17:55 UTC.

## Price / market data
| File | Content | Source |
|---|---|---|
| `{TICKER}_daily_1y_20250730-20260729.csv` | Daily OHLCV, split-adjusted, RTH, 251 bars | Robinhood MCP `get_equity_historicals` (interval=day, adjustment=split) |
| `intraday_snapshot_20260730.json` | Partial 7/30 session bar (~13:46 ET) | Robinhood MCP `get_equity_fundamentals` + `get_equity_quotes` |
| `{TICKER}_volume_profile_1y.json` | 50-bin volume-at-price from the 1-yr CSV (bar volume spread uniformly across H–L); POC, 70% VA, HVN/LVN | Computed 2026-07-30 (same method as long-book folder) |
| `trade_levels_short_20260730.json` | SHORT-side entry zones, stops (above), targets (below) | single-stock-strat-v2 `plan_trade_levels` (short, 30d, limit_retrace); data refreshed to 7/30 |

## Positioning
| File | Content | Source |
|---|---|---|
| `SA_13F_Q1-2026_put_book.csv` | All 11 put lines from the Q1-26 13F (values = notional market value of underlying at 3/31) | SEC EDGAR acc 0002045724-26-000008. CAVEAT: 13Fs disclose long option positions only — true short equity positions (e.g. the reported ADBE short) never appear; put "value" is underlying notional, not premium at risk. MU/TSM puts were paired with calls (collars), not directional shorts. |

## SEC filings (sec-rag-local doc_ids)
| Ticker | Key docs |
|---|---|
| ORCL | `ORCL_10-K_20260622_000119312526277521_57cfb812` (FY26 10-K, FYE 5/31/26) · `ORCL_8-K_20260610_...f4819d68` (FQ4 results 8-K) · full 10-Q/Form 4/DEF 14A set indexed |
| ADBE | `ADBE_10-Q_20260615_000079634326000112_6e98e73e` (FQ2-26, qtr ended 5/29/26) · `ADBE_10-K_20260115_...5c43c4c3` (FY25) · full set indexed |
| NVDA | `NVDA_10-K_20260225_000104581026000021_2031c0a6` (FY26, FYE 1/26) · `NVDA_8-K_20260520_...2ddb0e8a` (FQ1-27 results 8-K) |
| AMD | `AMD_10-K_20260204_000000248826000018_7b098897` (FY25) |
| AVGO | `AVGO_10-Q_20260609_000173016826000054_f375f849` (FQ2-26) + `AVGO_10-Q_20260311_000173016826000016_291dfce5` (FQ1-26) |
| SMH | ETF — no issuer filings; composition/AUM via Robinhood fundamentals |

## Press / results / coverage (fetched or searched 7/30/26)
- Short-book existence: CNBC 7/30 (Adobe short named) · mlq.ai/news/aschenbrenners-20b-ai-hedge-fund-liquidates-entire-public-equity-book-after-july-rout/ (only ADBE named among software shorts) · WSJ via StreetInsider (Citadel bought the bulk of the book)
- ORCL FQ4-26 (6/10/26): oracle.com/news/announcement/q4fy26-earnings-release-2026-06-10/ · capex $55.7B, cloud +47%, RPO $638B (+363%), negative FCF, ~$40B further debt/equity raise flagged (zerohedge.com, erp.today, howtheymake.money coverage)
- NVDA FQ1-27 (5/20/26): nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-first-quarter-fiscal-2027 · record $81.6B revenue, dividend raised, buyback (stocktitan.net)
- AVGO FQ2-26 (6/3/26): investors.broadcom.com PR · AI revenue $10.8B ~doubled YoY; stock fell on print (qz.com, cnbc.com)
- ADBE FQ2-26 (10-Q 6/15/26): revenue $6.62B +13% YoY, ARR $27.10B +12.5% — from indexed 10-Q · July rally drivers: HSBC upgrade to Buy, AI-monetization coverage (tikr.com, cnbc.com 7/29)
- AMD: Q2-26 earnings early Aug (catalyst); CORZ-AMD 2.5GW capacity deal 7/27-28 (see long-book folder)

## Known gaps
- The fund's true short book beyond ADBE is unreported; the put book is the observable proxy and is 3/31/26-stale.
- AVGO 10-Qs finished indexing post-save (doc_ids above); AVGO brief figures come from company PR + press, consistent with filing metadata.
- AMD FQ2-26 report (early Aug) and NVDA FQ2-27 (late Aug) postdate this snapshot.

## Accuracy-pass log (7/30, second pass)
- ORCL drawdown basis corrected: −66.9% high→52wk-low (345.72→114.50), −63.3% high→current; the two had been conflated.
- AMD brief CORZ-deal capacity aligned to the 10-Q-sourced figure (377MW critical IT; ~530MW as presented) matching the long-book correction.
- Deliberate divergence, for tie-out: `trade_levels_short_20260730.json` records the tool's recommended SMH stop (641.09, structure); the SMH brief recommends the tighter 591.18 ATR stop because the position is a hedge overlay, not a conviction short. All other brief levels tie to the JSON exactly (verified programmatically).
- Verified vs recomputed CSVs: all 1-month, today, and from-high percentages in all six briefs; put book 11 lines / $8.46B notional (ties to press "$8.5B"); 251 clean bars ×6, zero interpolated/bad rows; profile VAL≤POC≤VAH ×6; short-side level ordering T2<T1<entry<stop ×6.
