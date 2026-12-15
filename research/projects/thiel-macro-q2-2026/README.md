# Thiel Macro Q2 2026 — 13F work-through (ex-AMZN)

**Date:** 2026-08-19 · **Regime:** ORANGE · **Hurdle:** 9.70% (rf 3.70% + 6.0% ORANGE premium)
**Analyst:** Clarion Analyst persona · **Requested by:** the operator

## What this is

Full technical + fundamental work-through of the six non-AMZN names in Thiel Macro LLC's
Q2 2026 13F, plus X-Energy. Screenshot premise verified against the source filing.

- `cross-sectional-notes.md` — technicals (20/50/200 DMA), valuation cross-section vs peers,
  dividend/EPS history, rate backdrop, 13F verification
- `briefs/fundamentals_*.md` — per-ticker SEC + fundamental analysis (7 files)
- `technicals.json` / `valuation.json` — raw computed data

## Premise verification

Thiel Macro LLC (CIK 0001562087), 13F-HR period 2026-06-30, filed 2026-08-14, **$418,666,506**.
Screenshot matches the filing exactly. Critically: Thiel Macro reported **zero** 13F holdings for
Q4 2025 and Q1 2026 (`tableEntryTotal=1`, `tableValueTotal=0`, no confidential treatment claimed).
**The entire book was built from scratch in Q2 2026.** Every position is new.

Caveat: 13F captures only long US-listed equities. Thiel Macro is a *macro* fund — futures,
options, swaps, foreign listings and all short exposure are invisible. "72% power and energy"
describes the 13F slice, not the fund. The filing is ~7 weeks stale.

## Verdicts

> **Superseded 2026-08-20 by `verification-log.md`.** Every brief was audited against the
> filings after SEC indexing completed. No verdict changed, but the **ranking did not
> survive** and **no name clears the hurdle**. Revised table below; the original ordering
> is preserved underneath for the record.

| Rank | Ticker | Verdict | PW expected return (verified) | Clears 9.70%? |
|---|---|---|---|---|
| 1 | DTE | Watchlist | **~+7.7%/yr** (was +4.5% — ranked last on inconsistent multiples) | No |
| 2 | VIST | Watchlist | **~+7%/yr** (was +11% — Equinor earn-out + Petronas deferred uncounted) | No |
| 2 | AEP | Watchlist | ~+7%/yr — buy zone **lower half** of $105-112 | No |
| 4 | VST | Watchlist | +6-8% — leverage-build bear leg was factually wrong | No |
| 5 | CMS | Watchlist | +6.6%, thinner margin (MPSC errata, $259M Campbell) | No |
| — | FE | **SKIP** | Holds on the securities class action, not the growth narrative | No |
| — | XE | Watchlist (zero allocation) | bimodal; lock-up already released **2026-09-01** | Not sizeable |

**No name is an outright Add.** On verified numbers the group clusters within ~1pp; the
dispersion in the original table was largely an artifact of inconsistent scenario
assumptions rather than anything in the filings.

<details>
<summary>Original 2026-08-19 ordering (superseded)</summary>

| Rank | Ticker | Verdict | PW expected return | Clears 9.70% hurdle? |
|---|---|---|---|---|
| 1 | VIST | Watchlist | ~+11%/yr (+17% / 18mo) | **Yes**, only one |
| 2 | VST | Watchlist | ~+8% | No |
| 3 | AEP | Watchlist | ~+7%/yr realistic base | No |
| 4 | CMS | Watchlist | ~+6.6% / 12mo | No |
| — | FE | **SKIP** | ~+7.4% | No — event calendar |
| — | DTE | Watchlist | ~+4.5%/yr | No — weakest |
| — | XE | Watchlist (zero allocation) | bimodal | Not sizeable |

</details>

## The binding constraint

All four regulated utilities yield **less than the 10-year Treasury (4.67%)** —
AEP 3.01%, CMS 3.21%, DTE 3.32%, FE 3.95%. Their entire case is EPS growth. Shiller CAPE is
42.06 (record 44.19, Dec 1999); the index-level expected-return framework reads MAXIMUM T-BILLS.
The 30-year at 5.21% is a live competitor to a 3.2%-yielding bond proxy.

## Highest-value findings

1. **VST's earnings "collapse" is an accounting artifact.** GAAP EPS $7.00 → $2.18 is almost
   entirely an **$808M unrealized MTM hedge loss** — which occurs when forward prices *rise*.
   Guidance reaffirmed or raised **seven straight quarters**; Q2 2026 Adj. EBITDA +31% YoY. The
   stock fell 35% while cash flows rose. That is a de-rating, not a broken thesis. The offsets:
   FERC extended the PJM capacity collar through 2029/30 (~$916M/yr, 12.7% of EBITDA, legally
   capped) and the 94%-hedged 2027 book forecloses a re-rate before ~2029.
2. **VIST's cheapness is overstated by two things.** FY2025 net income includes a **$490.5M
   non-cash bargain-purchase gain**; ex-item, net income is $229M and ROE is 11.1%, not 34.8%.
   And the 6.6x forward P/E is an **$85-Brent number** — management's own $65-Brent deck cuts
   2026 FCF from $0.8bn to $0.2bn, a 2.6% yield, *below T-bills*.
3. **FE's cheap multiple is deserved.** Operating EPS compounded **+0.4%/yr 2021–2024** against a
   standing 6–8% promise; GAAP EPS −7.0% CAGR. Management redefined the metric three times in
   18 months (Operating→Core restatement; mid-cycle LTIP metric swap + cap, June 2025; STIP
   earnings gate removed). Former CEO's criminal retrial begins ~2026-09-28 on a June 2026
   reindictment. Securities class action is a **probable but unreserved** loss, class recertified
   2026-04-30. Peer discount is now only 6–13%, down from 25–30%.
4. **CMS out-executed DTE at the same regulator in the same quarter** — 65% of its rate ask
   granted (Mar 2026) vs DTE's 42% (Feb 2026), identical 9.90% ROE. CMS's 6.45% ten-year EPS
   CAGR is verified from *reported* XBRL, not adjusted figures.
5. **XE has zero final investment decisions and zero firm reactor orders.** 90.3% of Q2 revenue is
   DOE cost-reimbursement at a **−59% gross margin**; the commercial line is $5.3M/qtr and Dow's
   contribution is *declining*. Centrica is explicitly non-binding; Amazon "is not obligated to
   purchase" while holding MFN pricing and ROFR *against* X-energy. ~230M shares unlock ~2026-10-20.

## Data-quality notes

- **AEP is genuinely absent from SEC's `company_tickers.json`**, which blocked indexing. Patched
  `clarion/sec/.cache/company_tickers.json` with CIK 0000004904, verified against the EDGAR
  submissions API. Fix is in place for future runs.
- **The Clarion SEC indexer did not complete for any of the 7 tickers.** ~127-item queue running
  at ~3–4 min per LLM call on local ollama `gemma4:26b`. All seven briefs fell back to direct
  EDGAR retrieval, which is the authoritative source anyway — no conclusion depends on the index.
  Worth a separate look at indexer throughput.
- yfinance data errors caught and corrected by the briefs: FE diluted EPS in `income_stmt` is
  wrong (~$0.44 vs a computed ~$1.77); XE enterprise value is understated ($4.09B vs $6.02B)
  because yfinance nets cash against a Class A-only cap on an Up-C structure; VIST beta of −0.46
  is not credible.
