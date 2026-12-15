# Red Team — Crossroads Capital short report on Bloom Energy

Source: *"These Are Not the Numbers You're Looking For,"* Crossroads Capital LLC, 2026-08-05.
Verification date: 2026-08-20. Price at verification: $202.48.

Method: every documentary claim in the report was checked against the primary filing on
EDGAR, pulled directly (not via the local index). Five filings retrieved and searched in
full text.

---

## Part 1 — Claims that VERIFY

Crossroads' documentary work is accurate. This is not a report that misquotes filings.

### 1.1 The July 9, 2026 Form 8-K, Item 7.01 — VERBATIM ✓

Retrieved `0001628280-26-047734`. The quoted scandium passage matches word for word, is
exactly four sentences plus a fifth pointing to the blog, and is signed by Shawn Soderberg,
Chief Legal Officer.

### 1.2 The legal-posture asymmetry inside that 8-K — CONFIRMED ✓

The same document, same signatory, three sentences apart:

| Allegation | Language used | Supporting reference |
|---|---|---|
| Accounting / financial results | "**categorically rejects**… claims are **false and misleading**" | "the disclosures in our most recent Forms **10-K and 10-Q filed with the SEC**" |
| Scandium oxide | "we **reject the conclusions**" | "our **blog post** … on our website" |

The distinction is real and it is not accidental drafting. Rejecting a *conclusion* is
compatible with accepting every premise beneath it. Crossroads' reading is correct.

### 1.3 The deleted "70%" — CONFIRMED, and this is the strongest evidence in the report ✓

**Q3 2025 10-Q** (`0001628280-25-046844`), verbatim:

> "Our supply chain is not dependent on China. However, China as a country supplies multiple
> components including **70% of rare earth metals** used in electronic and electromechanical
> components that are part of our tier 2 and tier 3 sub-assembly suppliers."

**FY2025 10-K** (`0001628280-26-006516`), filed 2026-02-09, same construction:

> "Our supply chain is not dependent on China. However, China as a country supplies multiple
> components including **rare earth metals and compounds** used in electronic and
> electromechanical components that are part of our tier 2 and tier 3 sub-assembly suppliers."

The sentence survived. The number did not. Crossroads wrote: *"The 10-K that followed kept
the construction and deleted the number."* That is exactly what happened. A quantified
disclosure was replaced with an unquantified one in the annual report, in the same paragraph,
under CEO SOX certification.

### 1.4 "Scandium" appears in zero certified filings — CONFIRMED ✓

Full-text search, occurrence counts:

| Filing | "scandium" |
|---|---|
| FY2024 10-K | 0 |
| FY2025 10-K | 0 |
| Q3 2025 10-Q | 0 |
| Q2 2026 10-Q (filed 2026-07-28) | 0 |

The material the entire bull case's delivery schedule depends on is named in no document any
Bloom officer has certified — including the 10-Q filed *after* two short reports made it the
central question. "Sufficient supply," "clear visibility to 25 GW," and the unqualified "not
dependent on China" exist only in a furnished 8-K, a blog post, and a call transcript.

### 1.5 The supplier carve-out — CONFIRMED ✓

FY2025 10-K, verbatim:

> "We generally have multiple sources of supply for our raw materials and services **except in
> cases where we have specialized technology and material property requirements**."

Crossroads' fork holds: either scandium powder falls inside that exception — in which case the
CEO's blanket "multiple qualified suppliers across multiple countries for every critical
input" omitted the one input he was asked about — or it does not, in which case the exception
covers nothing.

### 1.6 Hedged and absolute claims in the same 10-K — CONFIRMED ✓

- Supply-chain overview: "While our supply chain **does not have significant exposure** to China…"
- Tariff discussion: "Our supply chain **is not dependent** on China."

Two different standards, one document.

### 1.7 The securities litigation — CONFIRMED ✓

*Nevins v. Bloom Energy Corporation*, No. 26-cv-07944 (N.D. Cal.). Class period
2025-02-27 through 2026-07-08 — i.e. the FY2024 10-K filing date through the Hunterbrook
publication date, exactly as the report states. Lead plaintiff deadline 2026-09-28. Core
allegation is that Bloom sourced scandium through intermediaries who obtained it from China.

**Scorecard on documentary claims: 7 of 7 verified.** No misquotes found.

---

## Part 2 — Where the report is WEAK

Verified sourcing is not the same as a sound argument. Five real problems.

### 2.1 The load-bearing number is their own estimate, with no sensitivity analysis

30 t/GW of purchased scandium oxide carries the entire supply argument. It is derived from
Bloom's published patents. Patents disclose claimed ranges and embodiments, frequently far
broader than — and sometimes different from — what is commercially shipped. Inferring the
purchased-oxide intensity of a shipped commercial product from patent language is a genuinely
uncertain step.

The report never shows the intensity at which its own thesis fails. Running that:

| Build rate | Available non-Chinese supply | Max intensity thesis survives |
|---|---|---|
| 5 GW/yr | ~16 t/yr (world 80t × 20% non-Chinese, today) | 3.2 t/GW |
| 5 GW/yr | <20 t/yr (Western today) | 4.0 t/GW |
| 5 GW/yr | ~80 t/yr (2030 Western 120t less ~⅓ defense) | 16.0 t/GW |
| 4 GW/yr | ~80 t/yr (2030) | 20.0 t/GW |

Two things fall out, and they cut in opposite directions:

- **Their 2030 argument needs 30 t/GW to be right within about 2x.** If true intensity is
  ~15 t/GW, the 2030 Western supply case roughly closes for 5 GW. The report asserts *"no
  reasonable estimate fixes the scandium problem"* — but at 2030 that is only true for
  intensities above ~16 t/GW, which is precisely the contested number. The claim is stated
  as robust and is not.
- **Their 2027–2029 argument is far stronger and they underplay it.** Against <20 t/yr of
  Western supply today, *any* intensity above ~4–5 t/GW breaks a 4–5 GW build. Even an
  intensity 6x below their estimate fails in the near window. The mining-timeline point
  (3–4 years funding-to-production, projects unfunded, first trains 2028–2030) is the
  unarguable part of the report, and it is buried on page 8 behind the intensity fight.

They picked the weaker ground to fight on.

### 2.2 Recycling and reclaim are not addressed at all

Scandium in a solid-oxide stack is a dopant in the ceramic electrolyte. It is not consumed in
operation. Bloom has a large installed base and a stack-replacement cycle. Reclaim from
end-of-life stacks is a plausible partial supply source over a 2029–2030 horizon and the
report does not mention it once. It models purchased tonnage as pure virgin demand in
perpetuity. That is a material omission in a supply-balance argument.

### 2.3 Their own "sprinkle of salt" mockery cuts against them

The report ridicules Bloom's COO for describing per-cell scandium as "a sprinkle of salt." But
if scandium is a small share of BOM cost, then **stockpiling several years of it is cheap** —
and pre-buying is exactly what a competent procurement team does after watching yttrium go
from $8/kg to $270/kg. Bloom said "inventory ahead of the ramp." Crossroads correctly notes
that came with no size and no duration. But inventory did rise to $758.2M from $643.3M over
six months, and the report offers no estimate of how many quarters of cover Bloom might hold.
Cheap input + known geopolitical risk + $2.67B of cash is a stockpile setup. Absent a
tonnage estimate, the November cutoff catalyst is unbounded in timing.

### 2.4 The "80% of world supply is Chinese" figure is unsourced

USGS is cited for the ~90% Japan-routing figure and for Rio Tinto's ~3 tons. The 80%
concentration figure — which does as much work as anything in the report — appears three
times, each qualified only as "by our analysis." A report whose central demand is *show
your numbers* should source its own headline concentration figure.

### 2.5 "Furnished vs. filed" is oversold, and they concede it

They spend a page on Item 7.01 sitting outside Section 18, then acknowledge in the same
paragraph that Rule 10b-5 reaches furnished 8-Ks, blog posts, and earnings calls alike. Once
conceded, the point is close to decorative. It stays in because it sounds damning.

### 2.6 Tone-to-new-evidence ratio

"Cringe," "slop," "gaslighting," "cosplaying Jedis," "makes you gag." This is a follow-up
piece, and the genuinely new evidence in it is narrow: the delta between the CEO's spoken
language on the July 28 call and the 8-K's written language. That delta is real and well
observed. But it is perhaps a page of content in a ten-page document. The remainder is
restatement and rhetoric. Read it as a position being defended, not a case being built.

---

## Part 3 — What the report MISSES

This is the important section. Crossroads is fighting on scandium, which is
near-term unfalsifiable and depends on a contested private number. The Q2 2026 10-Q —
filed July 28, available to them — contains harder evidence that requires no inference.

### 3.1 Bloom paid $311.0 million in stock to a customer's customer

Q2 2026 10-Q, Note 3 (Revenue Recognition), verbatim:

> "During the second quarter of 2026 we recorded an incremental **$311.0 million to Additional
> Paid-in Capital**, with corresponding debits to current and long-term **Customer
> Consideration Asset of $91.0 million and $215.5 million**, respectively, and revenue
> reduction of $5.0 million and $1.9 million for the three and six months ended June 30, 2026…
> Customer Consideration Asset represents upfront **share-based consideration payable to a
> customer's customer** and is amortized as a reduction of revenue as the underlying Energy
> Server systems sold under the **Oracle arrangement** are delivered. As of June 30, 2026,
> **$17.9 million** has been recognized on a cumulative basis as a reduction…"

What this means:

- Bloom issued ~$311M of equity to secure the Oracle business. That is ~0.5% of the current
  market cap, paid to win a customer.
- $306.5M of it sits on the balance sheet as an asset. It was $0 at December 31, 2025.
- It amortizes **against revenue** as systems ship. Only $17.9M has run through so far.
- Therefore roughly **$289M of contracted future revenue reduction** is already booked and
  scheduled, disclosed, and certified. No scandium estimate required.

The May thesis in `clarion/theses/BE.md` flagged $15.9M of share-based customer consideration
as a yellow flag. Six months later it is 20x that.

### 3.2 Half of Q1 2026 revenue went to related parties

Q2 2026 10-Q: related-party revenue was **$376.1 million for the six months** ended June 30,
2026, versus $29.9M in the prior-year six months. Q2 standalone was only **$2.8 million**.

By difference, **~$373.3M landed in Q1 2026** — against Q1 revenue of $751.1M. That is
**~49.7% of Q1 revenue** recognized on sales to Brookfield-affiliated JVs in which Bloom holds
equity-method investments, alongside "Deferred profit in transactions with unconsolidated
affiliates" of $19.6M.

Selling half a quarter's output to a vehicle you co-own is the single most important open
question about whether the margin inflection is economically real. Crossroads does not raise it.

### 3.3 Unbilled receivables grew far faster than revenue

| | Jun 30 2026 | Dec 31 2025 | Change |
|---|---|---|---|
| Contract assets, current | $365.5M | $178.9M | +104% |
| Contract assets, non-current | $62.8M | $62.3M | +1% |
| **Total** | **$428.3M** | **$241.2M** | **+78%** |

Contract assets consumed **$187.7M of operating cash** in H1 2026. H1 free cash flow of
$222.2M is flattered by $102.3M of stock comp and does not reflect the $311M equity grant at all.

### 3.4 Concentration went from diversified to single-market

US revenue: **59% of total in Q2 2025 → 90% in Q2 2026.** Three customers drive credit risk,
one of them the related party. The business is now a levered bet on the US AI datacenter
buildout specifically.

### 3.5 Dilution

Diluted share count 323.3M vs basic 287.3M — a ~12.5% overhang from converts and options.
Market cap on the diluted count is **$65.5B**, not the $59.6B screens show.

---

## Part 4 — The fundamental case the report declines to make

The report says essentially nothing about the P&L. That is a real hole, because the numbers
moved hard.

| $M | Q2 2025 | Q3 2025 | Q4 2025 | Q1 2026 | Q2 2026 |
|---|---|---|---|---|---|
| Revenue | 401.2 | 519.0 | 777.7 | 751.1 | **1,065.4** |
| Gross profit | 107.1 | 151.7 | 239.9 | 225.5 | **355.6** |
| Operating income | −3.5 | 7.8 | 87.5 | 72.2 | **182.2** |
| Operating margin | −0.9% | 1.5% | 11.3% | 9.6% | **17.1%** |
| Net income | −42.6 | −23.1 | 1.1 | 70.7 | **196.3** |
| Diluted EPS | −0.18 | −0.10 | 0.00 | 0.23 | **0.62** |
| Free cash flow | −220.4 | 7.4 | 395.1 | 47.4 | **174.8** |

Revenue +165.5% YoY. Operating margin from negative to 17.1% in four quarters. This is what
operating leverage looks like when it arrives, and any short thesis has to explain why it
reverses. Crossroads' answer is implicitly "because the scandium runs out in 2028." That may
be right. But it is a bet on a supply constraint biting *before* the multiple compresses on
its own, and the report never frames it that way.

**Where the valuation actually stands** (diluted, $202.48):

| Metric | Value |
|---|---|
| Market cap (diluted) | $65.5B |
| Enterprise value | $65.6B |
| EV / TTM revenue | 21.1x |
| EV / TTM EBIT | 188x |
| P/E TTM | 267x |
| P/B | 36.8x |
| Consensus forward P/E | 41.4x |

The forward multiple is the tell. Consensus forward EPS of $4.885 implies ~$1.58B of net
income — **6.4x** the $245M TTM. To get there:

| Assumed net margin | Required revenue | vs TTM $3.11B |
|---|---|---|
| 20% | $7.9B | +154% |
| 15% | $10.5B | +238% |
| 12% | $13.2B | +323% |

Even the most generous margin assumption requires revenue to roughly 2.5x. That is the
gigawatt buildout, and the gigawatt buildout is what needs the scandium. **This is the real
link between the two arguments, and the report never draws it.** You do not need scandium to
run out. You need the *market to doubt* the 5 GW path — and the stock re-rates on the doubt,
not the shortage.

---

## Part 5 — Verdict on the report

**Credible on the record, incomplete as an investment case.**

- As a piece of documentary forensics: strong. 7 of 7 filing claims verified verbatim. The
  deleted "70%" is genuinely damaging and the 8-K asymmetry is a real signal about what
  counsel was willing to certify.
- As a supply-chain model: unproven in its central number, silent on recycling, and stronger
  in the 2027–2029 window than in the 2030 window it spends most of its time on.
- As a short thesis: it leaves its best evidence on the table. The Oracle equity grant,
  the ~50% related-party quarter, and the contract-asset build are certified, quantified,
  and require no contested inference. A short book should be underwritten on those, with
  scandium as the tail-risk catalyst rather than the core.

**What would make me more bearish:** a Q3 print where related-party revenue is again a large
share of the total; further growth in the customer consideration asset (more customers paid in
stock); contract assets outgrowing revenue a second consecutive quarter.

**What would break the short:** Bloom discloses purchased scandium tonnage and inventory
cover, or announces a specified non-Chinese offtake with tons/yr, price/kg, and first-delivery
date; or Q3 shows 17%+ operating margin with related-party revenue near zero and contract
assets flat. Any of those removes the core of both the Crossroads case and mine.

---

*Sources: SEC EDGAR primary documents — 8-K 0001628280-26-047734 (2026-07-09); 10-Q
0001628280-26-050247 (2026-07-28, period 2026-06-30); 10-K 0001628280-26-006516 (2026-02-09,
period 2025-12-31); 10-Q 0001628280-25-046844 (2025-10-28, period 2025-09-30); 10-K
0001628280-25-008747 (2025-02-27, period 2024-12-31). Market data via yfinance 2026-08-20.*
