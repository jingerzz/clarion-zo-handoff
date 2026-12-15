# Aschenbrenner / Situational Awareness Short Book — 2026-07-30

Companion to `../longbook/` (the long-book research). Six briefs on the fund's short book: the five largest 13F put lines (SMH, NVDA, ORCL, AVGO, AMD) plus **Adobe — confirmed as a true short via CNBC/MLQ reporting** ("short positions in software companies such as Adobe moved sharply against it"); it never appears in the 13F because short equity positions aren't disclosed there. Excluded smaller put lines: ASML ($494M), INTC ($159M), GLW, INFY; MU/TSM puts were collars against calls, not directional shorts (see raw/SA_13F_Q1-2026_put_book.csv).

## The asymmetry vs the long side
The unwind flows point the opposite way here: Citadel bought the book (WSJ), so the **shorts are being covered — mechanical BUYING pressure** in the semis (today: AMD +13.6%, ORCL +7.7%, SMH +6.7%, AVGO +4.3%, NVDA +2.0%) while **ADBE −5.9%**, the only name moving in Leo's original direction now that his forced covering is done. Squeeze premium is being added to the semis and drained from ADBE.

## Verdicts (best short → worst)
| # | Ticker | Last | Verdict | One-liner |
|---|---|---|---|---|
| 1 | ORCL | 126.75 | **Thesis short — wait for the bounce** | Funding stress real ($55.7B capex, negative FCF, ~$40B raise flagged); short the covering rally into 140.5–149, stop 152.59, T1 114.5/112.3, T2 98.2 |
| 2 | ADBE | 247.77 | **Tactical squeeze-deflation short — active** | +27.6%/mo squeeze deflating; short 247.9–248.2 (add 253.4–258), stop 274.52, T1 229.5–221.5, T2 210.9–195. Thesis short is over (13.5× P/E, +13% rev, ARR +12.5%) |
| 3 | SMH | 538.24 | **Hedge only** | Natural hedge for the long-book dislocation positions; short 537–538.2 (add 565.8–574.2), stop 591.18, T1 503.6–484, T2 449.5–430.4 |
| 4 | AVGO | 386.15 | **Avoid** | AI revenue $10.8B doubled; −0.6%/mo through the rout = structural winner; internally inconsistent short |
| 5 | NVDA | 193.75 | **Avoid** | Sideways year did the de-rating (31.8× trailing, record $81.6B qtr, buyback); short only below 173.49 |
| 6 | AMD | 487.99 | **Do not short** | Thesis just refuted (CORZ 2.5GW capacity deal); earnings in days; 22% stop distance; failed breakdown = bullish structure |

## Contents
- `briefs/` — one .md per name: position context, primary-source fundamentals, volume-profile read, short-side entry/stop/targets, verdict, risks, catalysts, sources
- `raw/` — 1-yr daily OHLCV CSVs (through 7/29; 7/30 partial in intraday snapshot), 50-bin volume profiles, short-side trade levels JSON, full 11-line 13F put book CSV, `sources_manifest.md`

## Cross-book observations
1. **ORCL is where both books meet**: it is the long book's Warsh-tightening scenario expressed as a short — AI capex funded by leverage, with the funding window (the flagged ~$40B raise) as the catalyst.
2. **The put book was not a bear book, it was a relative-value book**: short GPU-complex semis vs long memory/power/hosting. The relative trade was directionally *right* in July (SMH −20% vs SNDK −57% is where it died — the long leg fell harder).
3. **Sequencing**: semi shorts into strength (Citadel covering gives better entries over days-weeks), ADBE short is live now, and nothing before the early-Aug AMD print in that name.

## Caveats
13F puts are 3/31/26-stale, show notional (not premium at risk), and omit true shorts; the fund's full software short list beyond ADBE is unreported. Unwind details are press-sourced ("people familiar"); Citadel's covering pace is unknowable. AMD Q2 (early Aug) and NVDA FQ2-27 (late Aug) postdate this snapshot.

— the Principal · Co-Founder, Elendil Labs
