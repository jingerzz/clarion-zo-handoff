# The Day the Forced Seller Disappeared

### A high-flying AI hedge fund just sold its entire book to Citadel. We researched both sides of the wreckage in one day — with AI — and published all of it. Here's the story.

![Hero — The Situational Awareness Unwind](assets/hero-sa-unwind.png)

On Wednesday morning, July 30, the Wall Street Journal reported that Situational Awareness — the once-highflying AI-focused hedge fund — sold the bulk of its stock portfolio to Ken Griffin's Citadel after suffering deep losses.

I've spent most of my career around markets and technology, and I can tell you: a forced liquidation of a concentrated book is one of the few events where the price of a stock and the value of a business disconnect for reasons everyone can see. Someone *had* to sell. It didn't matter what the businesses were worth that week.

So we did what we built Elendil Labs to do. In one working day, we produced twelve institutional-grade research briefs — the fund's six core longs, its five largest put positions, and its one confirmed equity short — with cited fundamentals from SEC filings, volume-profile analysis, tiered entry zones, hard stops, and targets for every name. Then we published the whole thing as a free, live, interactive research site.

This post is the story of the blowup, our point of view on both sides of the trade, and exactly how one person plus an AI research stack did all of this before dinner.

---

**What actually happened**

The five weeks, front to back:

- **Late June.** The fund's core longs top out — Bloom Energy near $346, Sandisk above $2,350, IREN at $68. The semiconductor index prints its high on June 22.
- **July.** The AI-infrastructure complex rolls over. SMH falls 20% in a month. The fund's concentrated longs drop roughly 40–60% peak-to-trough. Its one working position: the Oracle puts.
- **July 28–29.** The tell. Prime brokers market the fund's blocks, and stocks get sold to multi-month lows *straight through good news* — Bloom's record beat-and-raise is ignored; Core Scientific hits a 3-month low one day after signing a potential $14B+ deal with AMD; CoreWeave prints a 52-week low.
- **July 30, pre-open.** The WSJ reports the sale to Citadel, sourced to people familiar with the matter.
- **July 30, the session.** With the forced seller gone, the longs bounce 21–29% in a single day.

![What five weeks of forced selling did to the long book](assets/chart-forced-selling-drawdowns.png)

For scale: the fund's March 31 13F showed about $3.9 billion of long equities and $8.5 billion of put notional across 42 lines. Its largest common-stock long was Bloom Energy. Its most illiquid was Core Scientific — 26 million shares, about two full days of average volume. That illiquidity is exactly why the exit hurt so much.

---

**The one insight that organizes everything**

Here's the part most of the coverage missed. Citadel didn't just buy the longs — it bought *the book*. Both sides. And what Citadel has to do next is different on each side:

- **The longs get distributed.** Citadel now owns six concentrated positions it likely doesn't want at full size. Expect measured selling into rallies — which caps the bounce near-term and rewards patient, tiered entries instead of chasing.
- **The shorts get covered.** Covering a short means *buying*. The inherited short book is mechanical buying pressure in the semiconductor names — which is why they squeezed hardest on Wednesday.

One chart tells the whole story. Green bars are the fund's longs. Red bars are its shorts. Every single one went up except Adobe — the fund's one confirmed equity short, and the only name still moving in the direction the fund originally bet:

![July 30 — the day the forced seller disappeared](assets/chart-one-day-two-directions.png)

When a fund blows up, its longs bounce and its shorts squeeze. Everyone knows that in the abstract. Seeing it in one day's tape, sorted and labeled, is what turns an anecdote into a trade plan.

---

**The long book: buying what a forced seller left behind**

We ranked the six longs by how clean the dislocation is — price falling *through* improving fundamentals, for reasons that had nothing to do with the business:

1. **Core Scientific (CORZ)** — Top pick. Marked down to a 3-month low one day after signing 15-year AMD leases covering ~530MW, worth a potential $14B+ and expandable to 2.5GW.
2. **Bloom Energy (BE)** — Best fundamentals in the bounce. The fund's biggest long got cut in half straight through a record beat-and-raise quarter.
3. **IREN** — Deepest cut, real demand at the lows. Down nearly 60% from its June high while announcing $2.8B of new AI contracts mid-slide.
4. **CoreWeave (CRWV)** — Buy smaller. A $99B revenue backlog and a 52-week low in the same week — but the model needs debt markets open.
5. **Applied Digital (APLD)** — Cheapest per contracted dollar, most financing-dependent.
6. **Sandisk (SNDK)** — Starter only. The best numbers in the group and the trade that actually blew up the fund — with an earnings binary days away.

For every name we published tiered entry zones, a hard invalidation stop, and two targets — all derived from a year of volume-by-price structure, not vibes. Here's Core Scientific's, so you can see where the levels actually come from:

![CORZ — one year of volume by price](assets/chart-corz-volume-profile.png)

The July 29 capitulation stopped almost exactly on the year's heaviest volume shelf. The market defended real support. That's not a coincidence; that's what forced selling into committed buyers looks like.

**The short book: mostly, don't**

The fund's five largest put lines plus its confirmed Adobe short. Our verdicts, best to worst:

1. **Oracle (ORCL)** — The one thesis short still alive: massive AI capex funded by leverage, negative free cash flow, a flagged ~$40B raise. Short the covering rally, not the low.
2. **Adobe (ADBE)** — Tactical short, active now: a 27%-in-a-month squeeze deflating now that the forced buyer is done. The *thesis* short is over — at 13.5× earnings with growing revenue, the cheap-software-disruption bet has already paid.
3. **SMH** — Hedge instrument only, not an alpha short.
4. **Broadcom (AVGO)** — Avoid. AI revenue doubled and the stock barely fell in the rout. The short was internally inconsistent.
5. **Nvidia (NVDA)** — Avoid. A flat year quietly de-rated the multiple while earnings grew.
6. **AMD** — Do not short. The thesis was just refuted by the Core Scientific deal, earnings are days away, and the failed breakdown is bullish structure.

Notice that half our short-book verdicts are "don't." Honest *avoid* calls are half the value of a short book — anyone can generate ideas; the discipline is in declining them.

---

**What we don't know (and neither does anyone else)**

I want to be direct about the limits here, because most event research isn't.

The sale itself is sourced to "people familiar with the matter" — terms, size, and composition are unreported. The 13F is a March 31 snapshot, stale by construction. And critically: **Citadel's next move is unknowable.** They could distribute fast, distribute slowly, hedge the book, or simply keep it — they bought a discounted portfolio from a distressed seller, which is their franchise, and they may well be right to hold it. If they hedge the longs by shorting the index, our "mechanical buying in the semis" read weakens materially.

That's why every one of our briefs carries a hard invalidation level. A close below the July 29 low in any of these names says the unwind isn't finished — and in that name, we stand aside. We're publishing our best point of view with the limited information that's public. That's all anyone doing this honestly can claim.

---

**How one person did this in a day**

This is the part I care most about, because it's the actual reason Elendil Labs exists.

This analysis was assembled by an AI research workflow drawing on a set of purpose-built tools connected through the Model Context Protocol (MCP):

![How the research was produced](assets/chart-methodology-stack.png)

- A **SEC filings research engine** downloaded 10-Ks, 10-Qs, and 8-Ks directly from EDGAR, indexed them for full-text retrieval, and returned cited passages — so figures like Core Scientific's AMD lease terms, CoreWeave's cash flows, and Oracle's debt stack come from the filings themselves, each traceable to a document ID and accession number.
- A **live brokerage market-data connection** supplied real-time quotes, a year of split-adjusted daily price history, and company fundamentals for every name — the raw material for the volume-profile work.
- A **quantitative single-stock strategy engine** refreshed each ticker's bar data to the current session, computed the technical picture (moving averages, ATR, RSI, swing structure), and generated the entry zones, stops, and targets using a validated exit framework. Those levels are scaffolding from price structure; the directional thesis comes from the analysis, not the tool.
- A **Federal Reserve intelligence system** contributed the macro overlay: the regime read on Fed policy, the market-pricing axis built from primary FRED series, and the FOMC calendar that frames the September risk.
- **Web search and retrieval** verified the event reporting — WSJ, CNBC, company press releases, earnings transcripts — in real time.

Every claim in the briefs ties back to one of these sources through the raw data files and a sources manifest. When I was doing this work by hand earlier in my career, twelve briefs of this depth was a week of work for a research team. This was one person, one day — and most of that day was judgment, not data gathering.

Then we shipped it. The full research corpus lives on a public, interactive site: live prices refresh against our static July 30 levels, so every trade idea shows its current status honestly — in the entry zone, above it, or stopped out. No screenshots of stale tables.

![The live research site](assets/site-screenshot-hub.png)

**Explore it here → [cis.zo.space/situational-awareness](https://cis.zo.space/situational-awareness)**

---

**If you run money and this made you think**

Everything above — the filings engine, the market data pipes, the levels engine, the Fed overlay, the publishing layer — is infrastructure we build for investment firms, family offices, and serious operators. If you want this capability inside your own shop, with your own process encoded into it, that's exactly what Elendil Labs does. And if you'd like the full research corpus behind these briefs (the complete per-name briefs, raw price data, volume profiles, and the 13F work), reach out through the site — we share it with firms that ask.

**[elendillabs.com](https://elendillabs.com)** · **[the Principal on LinkedIn](<OPERATOR_LINKEDIN>)**

Subscribe to follow along — we publish what we build and what we learn.

---

*Disclosures: At publication (July 30, 2026), the author is long IREN, SK hynix, and Adobe, among other holdings in the public Elendil portfolio at [cis.zo.space](https://cis.zo.space). SK hynix is the other half of the memory trade discussed in the Sandisk brief — we are talking our book there. The Adobe long is held under a separate, longer-horizon framework than the tactical short idea described here; both views are disclosed so you can weigh them. This is research and education, not investment advice or a solicitation. Short selling carries unlimited risk. Levels were computed intraday on July 30, 2026 and are not updated as markets move. The event reporting is sourced to press accounts of people familiar with the matter and is unconfirmed by the parties. Positions may change without notice. Do your own work.*

*the Principal · Co-Founder & Managing Director, Elendil Labs · Founder and President, Clarion Intelligence Systems*
