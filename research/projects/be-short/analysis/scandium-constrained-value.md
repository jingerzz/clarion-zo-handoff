# BE — How much growth survives a valid scandium constraint, and what's at risk

Date: 2026-08-20. Price $202.48. Diluted shares 323.3M → market cap **$65.5B**. Net debt $98M.
Model: `model/scandium_capacity_model.py`, `model/decompose.py`. Outputs saved alongside.

---

## The one-line answer

A valid scandium constraint does **not** stop Bloom from growing. It caps Bloom
somewhere between $4B and $17B of 2030 revenue against a stock priced for ~$19B+
delivered at a low discount rate. Only **12–20% of the share price is supported by
the business as it exists today**; the rest is a claim on gigawatts not yet built,
using a material the company will not quantify.

---

## 1. Model calibration

Anchored to consensus so the constraint — not the model — drives the result.

| | Model | Consensus | Δ |
|---|---|---|---|
| FY2026 revenue | $4.09B | $4.13B | −1.0% |
| FY2027 revenue | $6.98B | $6.77B | +3.1% |

Consensus FY2027 revenue of $6.77B implies **~1.84 GW shipped** — not 5 GW. The 5 GW
argument is about 2029–2032, not about the next two years. Worth stating plainly: the
scandium thesis cannot break the FY2027 number.

Key derived inputs (flagged as estimates, not disclosures):
- **ASP $3,250/kW** product-only. Derived from Q2 2026 product revenue $935.4M annualized
  ($3.74B) against a factory the FY2025 10-K says is ramping 1 GW → 2 GW.
- **Service $138M per GW of installed base per year**, from Q2 service annualized $276M.
- Mature operating margin 20% (Q2 2026 actual: 17.1%). Stack life 5 yrs. Reclaim 60%.

Supply path uses only sources the Crossroads report itself cites: Western base <20 t/yr;
Rio Tinto Canada 3→9 t; ScaVanger France 21 t from 2028 (EU-earmarked); Sunrise Syerston
60 t train targeted 2028 / full 2030 plus an unfunded 120 t study; "at best 120 t/yr in
2030" with defense taking ~⅓.

---

## 2. Revenue ceiling — the direct answer

2030 revenue and the CAGR from TTM $3.11B that it still permits:

| Intensity | Bear supply | Base supply | Bull supply |
|---|---|---|---|
| **30 t/GW** (Crossroads floor) | $4.0B · 6% | **$8.4B · 25%** | $18.8B · 49% |
| 20 t/GW | $6.0B · 16% | $12.6B · 36% | $18.8B · 49% |
| 15 t/GW | $8.1B · 24% | $16.9B · 46% | $18.8B · 49% |
| 10 t/GW | $12.4B · 36% | $18.8B · 49% | $18.8B · 49% |
| 5 t/GW | $18.8B · 49% | $18.8B · 49% | $18.8B · 49% |
| *no constraint* | *$18.8B · 49%* | *(factory-limited)* | |

**Take Crossroads entirely at its word on intensity and give it a base supply path and
Bloom still reaches ~$8.4B of revenue by 2030 — 2.7x TTM, a 25% CAGR.** The constraint
does not produce a collapsing business. It produces a business that grows into a ceiling
roughly half of what the stock needs.

Only the bear/30 corner — Crossroads' intensity *and* the most pessimistic supply path —
actually stops growth (6% CAGR).

---

## 3. The number that decides the whole argument

Below a threshold intensity, the factory is the binding constraint and scandium is
irrelevant. Above it, the mine binds.

| Supply scenario | Scandium is irrelevant below |
|---|---|
| Bear | **6.7 t/GW** |
| Base | **13.5 t/GW** |
| Bull | **30.5 t/GW** |

Crossroads' figure is 30 t/GW. So under a base supply path the entire dispute reduces to
one question: **is true purchased intensity above or below ~13.5 t/GW?** Crossroads needs
to be right within a factor of ~2.2. That is a much narrower margin of safety than the
report's "no reasonable estimate fixes the problem" implies — consistent with §2.1 of the
red team, now quantified.

---

## 4. Supported vs at risk

Value per share. The floor freezes shipments at today's ~1.1 GW/yr forever; the ceiling
gives Bloom the full 5–6 GW ramp with **zero** scandium problem.

| | WACC 8.0% | WACC 9.5% | WACC 11.0% |
|---|---|---|---|
| **No-growth floor** (1.1 GW/yr forever) | $40 (20%) | $31 (15%) | $25 (12%) |
| Base supply @ 30 t/GW | $88 (43%) | $65 (32%) | $51 (25%) |
| Base supply @ 20 t/GW | $132 (65%) | $98 (48%) | $77 (38%) |
| Base supply @ 15 t/GW | $169 (84%) | $126 (62%) | $99 (49%) |
| **Ceiling** (full ramp, no Sc issue) | $173 (85%) | $129 (64%) | $101 (50%) |
| Price | **$202.48** | | |

Two things fall out, and the second is the more important one.

**(a) Only 12–20% of the price is supported by what exists.** The installed base, the
service annuity, and continued shipments at today's run-rate are worth $25–40/share.
**80–88% of the market cap is unbuilt gigawatts.**

**(b) The price is not supported even with unlimited scandium.** At a generous 8% WACC
the full ramp is worth $173 — still 15% below the last price. Decomposed at 9.5%:

| | |
|---|---|
| Price | $202 |
| Full ramp, no scandium problem | $129 |
| → **$74 (36% of price) is overpayment independent of scandium** | |
| Base supply @ 30 t/GW | $65 |
| → **$64 (31% of price) is the scandium haircut on top** | |

The scandium argument is the *second* largest problem with the stock at $202.48. The
larger one is that the price already requires a flawless 5 GW build discounted at a rate
no 3.83-beta, 131%-realized-vol equity deserves.

Robust to ASP: at $3,750/kW (+15% vs base) the unconstrained ceiling is $146 — still 28%
below the price.

---

## 5. Reverse DCF — what the price actually demands

Sustained new-build GW/yr required to justify $202.48 at 20% mature operating margin:

| WACC | Required build |
|---|---|
| 8% | 5.77 GW/yr |
| 9% | 6.95 GW/yr |
| 10% | 8.12 GW/yr |
| 11% | 9.30 GW/yr |

Bloom's stated ambition is 5 GW-class. Its **filed** capacity statement is 1 GW → 2 GW by
end-2026. At 8% WACC the price requires slightly *more* than the full stated ambition,
forever.

**Bull stress test** — give the bulls the entire 5–6 GW ramp and no scandium problem.
What else has to be true for $202.48 to be fair?

- Hold WACC at 8%: required mature operating margin **23.4%** (Q2 2026 actual 17.1%)
- Hold margin at 20%: required WACC **7.33%**
- Hold both: required sustained build **5.77 GW/yr**

All three legs have to break the right way simultaneously. There is no cushion anywhere
in the structure.

---

## 6. Two corrections to my own red team

**§2.3 — stockpiling.** I argued a cheap input with known geopolitical risk is exactly
what a competent buyer stockpiles, and that this makes the November catalyst unbounded in
timing. The cost half holds: scandium is 0.2–1.4% of product revenue, and multi-year cover
would hide financially inside Q2's $758.2M of inventory. **The availability half does not.**
Three years of cover for a 5 GW/yr build is 75–450 t depending on intensity. Cumulative
*non-Chinese* output for 2026–28 is 31 t (bear), 52 t (base), 150 t (bull). At every
intensity in the sweep, a stockpile large enough to matter exceeds three years of Western
production — so it can only have been bought from China. Stockpiling is not a rebuttal to
the thesis; a large stockpile would be evidence *for* it.

**§2.2 — reclaim.** I called the omission of stack reclaim material. It is real but
second-order. 2030 buildable GW under base supply:

| Intensity | 0% reclaim | 30% | 60% | 90% |
|---|---|---|---|---|
| 30 t/GW | 1.74 | 1.92 | 2.18 | 2.53 |
| 20 t/GW | 2.66 | 2.94 | 3.32 | 3.81 |
| 15 t/GW | 3.54 | 3.96 | 4.47 | 5.00 |
| 10 t/GW | 5.00 | 5.00 | 5.00 | 5.00 |

At 30 t/GW, going from no reclaim to near-perfect reclaim buys ~0.8 GW/yr — under a
quarter of the gap to 5 GW. Below 10 t/GW it is irrelevant because the factory binds
first. Worth mentioning; not worth building a rebuttal on.

---

## 7. What this means for the trade

The short case does not need scandium to run out, and it does not need Bloom to stop
growing. It needs the market to stop paying $202 for a business whose *best realistic
case* is worth $129–173 and whose supply-constrained case is worth $51–99.

Conditions that would move value materially:
- **Intensity disclosure below ~13.5 t/GW** → scandium haircut goes to roughly zero and
  only the ~36% overpayment remains. This is the single highest-information disclosure.
- **A specified non-Chinese offtake** with tons/yr, $/kg and first-delivery date → shifts
  the supply path toward bull, worth $30–60/share depending on intensity.
- **Nov 10, 2026** extraterritorial layer landing with a yttrium-style volume collapse →
  moves base toward bear, worth −$30/share at 20 t/GW and −$32 at 30 t/GW.

Note the asymmetry in the sizing: the discount-rate/overpayment leg (~$74) is larger than
any single scandium outcome, and it does not depend on winning the intensity argument.

*Caveat: ASP, service-per-GW, installed base (2.0 GW) and mature margin are derived
estimates, not disclosures. Supply-path scenarios are constructed from the report's cited
sources, not independently verified against USGS. Conclusions are robust to ASP ±15%;
they are not robust to the mature-margin assumption, which is the model's softest input
after intensity.*
