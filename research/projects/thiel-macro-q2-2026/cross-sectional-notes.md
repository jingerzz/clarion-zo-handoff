# Thiel Macro Q2 2026 — cross-sectional analysis (ex-AMZN)

Data as of 2026-08-19. Prices/multiples: yfinance. Holdings: SEC EDGAR 13F-HR.

## 1. Premise verification

Thiel Macro LLC (CIK 0001562087), 13F-HR for period 2026-06-30, filed 2026-08-14.
Total reported value **$418,666,506**. Screenshot matches the filing exactly.

| Ticker | Issuer | Wt % | Pos $M | Mark 6/30 | Price 8/19 | Chg since |
|---|---|---|---|---|---|---|
| AMZN | Amazon.com | 28.2 | 118.0 | 238.34 | (excluded) | — |
| VIST | Vista Energy SAB | 18.1 | 75.9 | 63.80 | 69.51 | **+8.9%** |
| VST | Vistra | 14.1 | 59.1 | 158.63 | 141.13 | **−11.0%** |
| AEP | American Electric Power | 10.1 | 42.2 | 136.81 | 126.09 | −7.8% |
| DTE | DTE Energy | 9.6 | 40.3 | 152.37 | 139.76 | −8.3% |
| FE | FirstEnergy | 9.5 | 39.9 | 47.54 | 47.10 | **−0.9%** |
| CMS | CMS Energy | 9.4 | 39.6 | 76.50 | 71.00 | −7.2% |
| XE | X-Energy | 0.9 | 3.7 | 18.36 | 19.49 | +6.2% |

**Key finding:** Thiel Macro reported **zero** 13F holdings for Q4 2025 (12/31) and Q1 2026 (3/31)
— `tableEntryTotal=1`, `tableValueTotal=0`, confidential treatment NOT claimed. The entire
$418.7M book was therefore built **from scratch during Q2 2026 (Apr–Jun)**. Every line item
is a NEW position. That is deliberate, concentrated, single-quarter positioning.

**Caveats on reading the 13F:**
- 13F captures only long US-listed equities. Thiel Macro is a *macro* fund — futures, options,
  swaps, foreign listings, credit, and all short exposure are invisible here. "72% power and
  energy" describes the 13F slice, not the fund.
- The filing is ~7 weeks stale (6/30 data, filed 8/14). Positions may already have changed.
- Marks are quarter-end closes, not the fund's actual cost basis.

## 2. Technicals (2026-08-19, 3y daily bars, yfinance)

| | VIST | VST | AEP | DTE | FE | CMS | XE |
|---|---|---|---|---|---|---|---|
| Price | 69.51 | 141.13 | 126.09 | 139.76 | 47.10 | 71.00 | 19.49 |
| vs 20DMA | +2.9% | −4.5% | −0.9% | −1.6% | −1.4% | −0.8% | +4.6% |
| vs 50DMA | +4.3% | −8.0% | −3.0% | −4.3% | −0.6% | −2.9% | +6.7% |
| vs 200DMA | **+13.1%** | **−11.8%** | +1.0% | −0.0% | +1.2% | **−2.3%** | n/a |
| MA stack | bullish | bearish | mixed | mixed | bullish | mixed | n/a |
| 50/200 cross | golden (171d) | **death (154d)** | golden | golden (117d) | **golden (18d)** | golden (123d) | n/a |
| 50DMA slope 20d | −3.8% | −0.6% | −0.1% | +0.1% | **+2.5%** | −0.3% | −16.3% |
| RSI(14) | 54.9 | 41.0 | 44.0 | 40.4 | 46.0 | 44.2 | 52.3 |
| ATR % | 4.21 | 4.39 | 1.93 | 1.91 | 1.87 | 1.90 | **10.18** |
| vs 52wk high | −12.3% | **−35.0%** | −8.4% | −9.5% | −7.4% | −9.8% | −45.8% |
| 252d return | **+66.7%** | −28.7% | +16.1% | +2.1% | +12.2% | +0.9% | n/a |
| RS vs SPY 60d | −11.3 | −13.1 | −5.5 | −5.1 | **+1.2** | −5.4 | −34.7 |
| RS vs SPY 252d | **+45.7** | **−49.7** | −4.9 | −18.9 | −8.8 | −20.1 | n/a |
| RS vs XLU 252d | +60.5 | −34.9 | **+9.9** | −4.1 | +6.0 | −5.4 | n/a |
| Bars available | 752 | 752 | 751 | 749 | 750 | 750 | **81** |

Technical read:
- **VIST** — only name in a clean uptrend with strong absolute and relative momentum. But the
  50DMA has rolled over (−3.8%) → consolidating after a big run, 12% off its high.
- **FE** — the inflection candidate. Freshest golden cross (18 days), only rising 50DMA
  (+2.5%), only positive 60d RS vs SPY, and the shallowest drawdown of the utilities.
- **AEP** — best 252d relative strength vs the utility sector (+9.9pp vs XLU).
- **DTE / CMS** — weak. CMS is the only utility below its 200DMA. Both have RSI ~40–44 and
  ~zero 252d return.
- **VST** — the broken chart. Death cross, −35% from high, −49.7pp vs SPY over a year.
- **XE** — 81 bars only, no 200DMA, 10.2% ATR. Not analyzable technically; it is a story stock.

`clarion-stock-signals` returned **no active entry signal on any of the 7** (long-only engine,
6 signals). Absence of signal is normal and reportable — it means none is at a high-quality
tactical entry point right now.

## 3. Valuation cross-section (yfinance)

| Ticker | Fwd P/E | EV/EBITDA | P/B | Div yld | Payout | ROE | D/E | Beta |
|---|---|---|---|---|---|---|---|---|
| VIST | **6.6** | **5.2** | 2.31 | — | — | **29.8%** | 107 | — |
| VST | 13.6 | 10.5 | 15.79 | 0.65% | 15.3% | 43.0% | **373** | 1.43 |
| AEP | 18.4 | 13.6 | 2.14 | 3.01% | 65.5% | 10.1% | 161 | 0.51 |
| DTE | 16.7 | **15.8** | 2.39 | 3.32% | 72.6% | 11.0% | 229 | 0.40 |
| FE | **16.0** | **10.7** | 2.11 | **3.94%** | **96.3%** | 9.5% | 201 | 0.45 |
| CMS | 17.1 | 14.0 | 2.33 | 3.21% | 66.9% | 9.2% | 186 | 0.34 |
| XE | neg | neg | neg | — | — | −219% | 1 | — |

Regulated-utility peers for reference — EV/EBITDA: ED 10.9, DUK 11.5, SO 12.8, **AEP 13.6**,
CMS 14.0, XEL 14.5, WEC 15.0, **DTE 15.8**. **FE at 10.7 is the cheapest regulated name in the
set.** E&P peers — EOG 5.6, FANG 6.5 vs **VIST 5.2**: Vista is cheaper than US shale despite
far higher growth. That gap is the Argentina discount.

## 4. Reported fundamentals (yfinance income statement, FY)

Diluted EPS:
- **VIST**: 2.75 → 4.00 → 4.63 → 6.71 (FY22→FY25) = **+34.6%/yr**. Revenue $1,188M → $2,474M.
  Net income $270M → $719M. Op margin 33.5% FY25.
- **VST**: −3.15 → 3.82 → 7.26 → **2.18**. Operating income fell $4,081M → $2,134M in FY25 on
  roughly flat revenue ($17.2B → $17.7B). **A −64% GAAP earnings collapse in FY2025** — the
  single most likely driver of the de-rating. Needs decomposition into mark-to-market
  derivative losses vs. real operating deterioration (subagent task).
- **AEP**: 4.49 → 4.24 → 5.58 → 6.66 = +14.0%/yr
- **DTE**: 5.52 → 6.76 → 6.77 → 7.03 = +8.4%/yr
- **CMS**: 2.84 → 2.98 → 3.32 → 3.46 = +6.8%/yr
- **FE**: 0.18 → 0.48 → 0.42 → 0.44 — **these yfinance values look wrong** ($1,020M net income
  / ~576M shares ≈ $1.77, not $0.44). Do not use; defer to SEC XBRL.
- **XE**: revenue $84.0M (FY24) → $94.3M (FY25); operating loss −$123.5M → **−$216.9M** (widening).

4y dividend CAGR (2021→2025): VST 10.7%, AEP 5.7%, DTE 5.7%, CMS 5.7%, **FE 3.1%** (weakest —
consistent with post-2020 balance-sheet repair). VIST and XE pay none.

## 5. Rates and the hurdle

- 13-week T-bill **3.70%** · 5y 4.37% · 10y **4.67%** · 30y **5.21%**
- Shiller CAPE **42.06** (mean 17.40; record 44.19 in Dec 1999)
- Regime: **ORANGE** (SPY +3.0% 20d, TLT −0.9% 20d, breadth broad, SPY −1.05% off 252d high)
- Clarion hurdle = rf 3.70% + ORANGE premium 6.0% = **9.70%**
- Index-level expected-return verdict: **MAXIMUM T-BILLS** (CAPE 42 implies ≈ −1% 10y return)

**This is the binding constraint on the utilities.** All four yield *less* than the 10-year
Treasury (AEP 3.01%, CMS 3.21%, DTE 3.32%, FE 3.94% vs 4.67%). Their total-return math is
therefore dividend + EPS growth:
- AEP: 3.01 + ~7 = ~10.0% → clears 9.70% narrowly
- CMS: 3.21 + ~7 = ~10.2% → clears narrowly
- DTE: 3.32 + ~7 = ~10.3% → clears narrowly, but on the most expensive EV/EBITDA (15.8)
- FE: 3.94 + ~6.5 = ~10.4% → clears, on the cheapest multiple but weakest dividend growth
All four are within ~1pp of the hurdle — none has a wide margin of safety. A 30-year at 5.21%
is a live competitor to a 3.2% yielding bond proxy.

VIST at a 6.6 forward P/E carries a ~15% earnings yield — the only name in the group with a
wide margin over the hurdle, if Argentine country risk is tolerable.

## 6. Open questions for the fundamental agents

1. VST — decompose the FY25 earnings collapse; how much is non-cash MTM vs. real?
2. VIST — Argentina FX/repatriation/export-tax exposure; Vaca Muerta egress capacity.
3. FE — is the HB6 governance overhang actually remediated? Is the 96% payout ratio real
   or a GAAP artifact?
4. AEP/DTE/CMS — datacenter load *contracted* vs. *announced*; equity issuance dilution.
5. XE — cash runway, fully diluted share count, and which customer deals are binding.

## 7. Process note

Local SEC filing index (`clarion-sec-research`, ollama gemma4:26b) was enqueued for all 7
tickers. AEP initially failed — it is genuinely absent from SEC's `company_tickers.json`;
patched the cache with CIK 0000004904 verified against the EDGAR submissions API.
Indexer throughput measured at ~1 LLM call per 3–4 minutes against a 127-item queue, so the
local index will not be ready within this session. Fundamental agents were therefore
instructed to read filings directly from EDGAR as the primary path.
