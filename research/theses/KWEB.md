# Thesis: KWEB — The Diversified Wrapper for the BABA + JD China Basket

---

## Metadata

```yaml
ticker: KWEB
company: KraneShares CSI China Internet ETF
type: etf
bucket: value
status: active
opened: 2026-07-08
last_reviewed: 2026-07-08
cost_basis: 25.43
shares: 5
current_price: 25.51
prev_close: 25.51
week52_low: 23.23
week52_high: 43.365
aum: 4.9B
distribution_yield: 0.0861
role: basket wrapper — diversified expression of the long-BABA + long-JD China big-tech view
linked_theses:
- BABA.md
- JD.md
note: |
  This is an ETF, not a single-name fundamental bet, so the 6-component thesis-health
  score does not apply. It is documented here to make the KWEB position's role explicit
  and to link it to the BABA and JD single-name research.
```

---

## What This Position Is

The KWEB position (**5 shares @ $26.01 blended cost, ~$25.51 now, ~-1.9% underwater** — built in three tranches: 2 sh @ $28.13 on 2026-05-20, +1 sh on 2026-05-28, +2 sh on 2026-06-25 into the China dip) is the **diversified wrapper** we use to express a combined **long-BABA + long-JD** China big-tech view without taking full single-name idiosyncratic / VIE risk on either name. Both single names are **also held directly** on top of the KWEB look-through: **BABA (2 shares @ $95.20, opened 2026-06-25)** and **JD (3 shares @ $24.88, opened 2026-06-25)**. So the China big-tech exposure is direct single-name + KWEB basket, sized jointly.

- **BABA.md** — the AI-cloud investment-cycle leg (paying up today for an 18-24mo normalization; **no** margin of safety at spot).
- **JD.md** — the margin-of-safety leg (~6.2x forward, ~$14.7B net cash, 3.8% dividend; base case +28%).

The two are complementary, not redundant, and are sized jointly so aggregate China big-tech exposure (direct + KWEB look-through) stays within risk tolerance.

---

## The Key Nuance: KWEB Is NOT Mostly BABA + JD

This is the most important thing to understand about using KWEB as the BABA+JD wrapper. **Together, BABA and JD are only ~11.6% of KWEB.** The ETF is a broad basket of ~40 China-internet names, and its single largest position (Tencent) is bigger than either BABA or JD individually.

**Top 10 holdings (yfinance funds_data, pulled 2026-07-08 — weights drift with rebalancing):**

| # | Holding | Ticker | Weight | Researched? |
|---|---------|--------|--------|-------------|
| 1 | Tencent Holdings | 0700.HK | 10.5% | ❌ no thesis |
| 2 | PDD Holdings (Pinduoduo) | PDD | 7.9% | ❌ no thesis |
| 3 | **Alibaba** | 9988.HK | **7.7%** | ✅ BABA.md |
| 4 | NetEase | 9999.HK | 7.0% | ❌ no thesis |
| 5 | Meituan | 3690.HK | 6.8% | ❌ no thesis |
| 6 | Baidu | 9888.HK | 4.2% | ❌ no thesis |
| 7 | Full Truck Alliance | YMM | 4.2% | ❌ no thesis |
| 8 | Kuaishou Technology | 1024.HK | 4.1% | ❌ no thesis |
| 9 | KE Holdings (Beike) | 2423.HK | 3.9% | ❌ no thesis |
| 10 | **JD.com** | 9618.HK | **3.9%** | ✅ JD.md |

**Implication:** owning KWEB "to get BABA + JD exposure" also buys ~88% of a portfolio we have **not** underwritten. The largest un-researched exposures are **Tencent (10.5%), PDD (7.9%), NetEase (7.0%), and Meituan (6.8%)** — each a bigger slice of KWEB than JD, and PDD/Meituan are direct competitive *counterweights* to our JD/BABA theses (PDD and Meituan are exactly who JD is fighting the subsidy war against). So KWEB partially hedges and partially dilutes the very thesis it is meant to express.

---

## Position Rationale (Why Hold the Wrapper At All)

1. **Diversifies single-name VIE / delisting / idiosyncratic risk** across ~40 China ADRs/H-shares rather than concentrating it in two Cayman holdcos.
2. **Liquid, cheap, one-ticket** China-internet beta — useful as a starter/placeholder while the single-name BABA entry (target < $105) is still pending.
3. **Distributions**: KWEB screens at an ~8.6% distribution yield (largely return-of-capital / options-overlay driven for this fund family — treat as distribution, not a fundamental dividend; verify against KraneShares' latest distribution notice before relying on it).

The cost: it is only an **approximate** expression of the BABA+JD thesis, and it imports large positions in names we have not researched — including direct competitors to our own theses.

---

## Basket-Level Monitoring (no single-name kill conditions)

| Check | Frequency | Source |
|-------|-----------|--------|
| Price vs cost ($26.01 blended) / 52W range ($23.23–$43.37) | Weekly | yfinance |
| Top-10 weight drift (esp. BABA+JD combined %) | Quarterly | yfinance funds_data / KraneShares fact sheet |
| Broad China-internet regulatory / HFCAA headlines | On event | web monitoring |
| Distribution notices (yield sustainability) | On distribution | KraneShares |

There is no hard stop; KWEB rides with the BABA/JD single-name theses. If **both** BABA and JD kill conditions were to fire, re-evaluate the wrapper.

---

## Open Question — Teed Up for Review

**Should we underwrite KWEB's other top holdings?** The four largest un-researched exposures — **Tencent (10.5%), PDD (7.9%), NetEase (7.0%), Meituan (6.8%)** — collectively dwarf our BABA+JD weight inside KWEB. Options:

- **(A) Do nothing** — accept KWEB as undifferentiated China-internet beta and rely on the BABA/JD single-name theses for our *active* view. Simplest; but means ~88% of the KWEB dollar is un-thesed.
- **(B) Add a Tencent thesis** — it's the single biggest KWEB weight and a genuinely different (gaming/social/fintech/cloud) franchise; the highest-value single addition.
- **(C) Full basket coverage** — thesis-write the top 5-6 (Tencent, PDD, NetEase, Meituan, Baidu) so the whole KWEB look-through is underwritten. Most thorough; most work.
- **(D) Reconsider the wrapper** — if the active view is specifically long-BABA + long-JD, a cleaner expression might be sizing the two directly rather than paying for 88% of exposure we don't want. Worth a portfolio-construction conversation.

**Recommendation:** (B) as the next concrete step — a Tencent thesis is the highest-leverage single addition — with (D) flagged as the strategic question for the user to weigh.

---

## History

| Date | Event | Detail |
|------|-------|--------|
| 2026-07-08 | DOCUMENTED | KWEB position (5 sh @ $26.01 blended cost, built in three tranches: 2 sh @ $28.13 on 2026-05-20, +1 sh on 2026-05-28, +2 sh on 2026-06-25) formally documented as the BABA+JD basket wrapper. Corrected an earlier note that mis-stated the position as 2 sh @ $28.13. Linked to BABA.md and JD.md. Surfaced that BABA+JD are only ~11.6% of KWEB and that Tencent/PDD/NetEase/Meituan are larger, un-researched exposures. Teed up whether to add single-name coverage (Tencent first). |
