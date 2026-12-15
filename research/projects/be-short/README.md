# BE — Bloom Energy Short Idea

Event-driven research project. Opened 2026-08-20.

**Status:** Research only. No position. Not a deployment recommendation.

## Question

Crossroads Capital published a short thesis on Bloom Energy arguing the company's
scandium supply chain cannot support the gigawatt buildout capitalized in the stock,
and that management has refused to answer the arithmetic. Is the thesis right, and
is it tradeable?

## Contents

| Path | What |
|---|---|
| `report/crossroads-BE-earnings-recap-2026-08-05.pdf` | Source report (10pp, Aug 5 2026 follow-up to their original) |
| `report/crossroads-BE-earnings-recap.txt` | Extracted text |
| `analysis/redteam-crossroads.md` | Claim-by-claim verification against SEC filings + what the report misses |
| `analysis/scandium-constrained-value.md` | Revenue ceiling under the constraint; supported-vs-at-risk decomposition |
| `analysis/technicals.md` | Price structure, vol, options, short mechanics |
| `model/scandium_capacity_model.py` | Supply × intensity → buildable GW → revenue → DCF. Calibrated to consensus within 3% |
| `model/decompose.py` | Binding-threshold solve, reverse DCF, scandium-vs-overpayment split, stockpile arithmetic |
| `data/` | Filing text, price/fundamental pulls |

## Headline findings

1. **Every documentary claim in the report verifies verbatim** against the filings —
   including the one that matters most: the "70% of rare earth metals" figure present
   in the Q3 2025 10-Q was deleted from the FY2025 10-K while the surrounding sentence
   was kept intact.
2. **"Scandium" appears zero times** in the FY2024 10-K, FY2025 10-K, Q3 2025 10-Q, and
   Q2 2026 10-Q. Every operative supply claim lives in a *furnished* 8-K and a blog post.
3. **The report's own key number (30 t/GW) is an unsourced inference** from patents, with
   no sensitivity analysis. It demands of Bloom a standard it does not meet itself.
4. **The report ignores the fundamental inflection entirely** — Q2 2026 operating margin
   went 17.1% vs −0.9% a year prior. A short thesis has to engage with that. It doesn't.
5. **The better short evidence is in the Q2 10-Q, not the scandium file**: $311.0M of stock
   paid to a customer's customer (Oracle), ~$306.5M of it capitalized and not yet through
   the P&L; related-party revenue of $376.1M in H1 2026 (~50% of Q1 revenue) to Brookfield
   JVs Bloom co-owns; contract assets +78% in six months.
6. **The trade is worse than the thesis.** Daily ATR is 11.5% of price, realized vol 131%,
   beta 3.83, ATM IV 84–96%. Puts already price a large decline.
7. **A valid scandium constraint caps growth; it does not stop it.** Taking Crossroads'
   30 t/GW at face value with a base supply path still leaves ~$8.4B of 2030 revenue —
   2.7x TTM, a 25% CAGR. The constraint matters because of the ceiling, not a collapse.
8. **Only 12–20% of the share price is supported by the business as it exists.** Freezing
   shipments at today's ~1.1 GW/yr is worth $25–40/share. The other 80–88% is unbuilt
   gigawatts.
9. **The price fails even with unlimited scandium.** At a generous 8% WACC the full 5–6 GW
   ramp is worth $173 vs $202.48. At 9.5%, ~$74/share (36%) is overpayment independent of
   scandium and ~$64 (31%) is the scandium haircut on top. Scandium is the *second* biggest
   problem with the stock.
10. **The whole dispute reduces to one threshold.** Under base supply, scandium is
    irrelevant below ~13.5 t/GW and binding above it. Crossroads says 30. They need to be
    right within ~2.2x — a much narrower margin than "no reasonable estimate fixes it."

## Related

- `clarion/theses/BE.md` — existing Skip thesis dated 2026-05-17. **Materially stale**;
  its base case assumed 6% operating margins against 17.1% actual. Needs rewrite before use.
