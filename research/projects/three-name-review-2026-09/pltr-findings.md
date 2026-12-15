# PLTR — Moat Pressure-Test: Evidence File

**Prepared:** 2026-09-03 · **Project:** three-name-review-2026-09 · **Status:** EVIDENCE ONLY — no verdict rendered
**Position context:** SHORT 1 sh PLTR @ $184.86 (opened 2026-08-27); live ~$169.46 on 2026-09-03.
**Question under test (the operator's stronger claim):** *PLTR's moat itself is weak* — per Michael Burry's work and rising competition from Anthropic, OpenAI, and AI-native firms.

> **Scope note.** This file gathers and cites evidence. It deliberately does **not** adjudicate the moat question. Where evidence cuts against the hypothesis it is included with equal weight — that is the point of a pressure test. Section 5 lists everything unverified or conflicting.

---

## 1. The Michael Burry / Scion corpus on PLTR

### 1.1 Primary source: Scion Asset Management 13F filings (SEC EDGAR, CIK 0001649339)

Retrieved directly from EDGAR 2026-09-03 via `data.sec.gov/submissions/CIK0001649339.json` and the filing archive.

**The complete Scion filing history ends on 2025-11-03.** Full list of the most recent filings:

| Filing date | Form | Period | Accession |
|---|---|---|---|
| **2025-11-03** | **13F-HR** | **2025-09-30** | **0001649339-25-000007** ← *last filing of any kind* |
| 2025-08-29 | N-PX | 2025-06-30 | 0001879202-25-000049 |
| 2025-08-14 | 13F-HR | 2025-06-30 | 0001879202-25-000038 |
| 2025-05-15 | 13F-HR | 2025-03-31 | 0001879202-25-000025 |
| 2025-02-14 | 13F-HR | 2024-12-31 | 0001879202-25-000012 |

**No 13F has been filed for Q4 2025 (due ~2026-02-17), Q1 2026 (due ~2026-05-15), or Q2 2026 (due ~2026-08-14).** Three consecutive reporting periods with no filing.

Source: https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001649339&type=13F&dateb=&owner=include&count=40

### 1.2 The Q3 2025 13F — exact contents

Filing: Scion Asset Management, LLC, Form 13F-HR, period **09-30-2025**, signed **11-03-2025**.
Cover page (`primary_doc.xml`): report type "13F HOLDINGS REPORT"; `isAmendment` = false; `tableEntryTotal` = 8; `tableValueTotal` = **$1,381,198,076**; other included managers: Michael J. Burry, Scion Asset Partners LP, Scion Capital Group LLC.
Documents: https://www.sec.gov/Archives/edgar/data/1649339/000164933925000007/primary_doc.xml · https://www.sec.gov/Archives/edgar/data/1649339/000164933925000007/infotable.xml

**Complete holdings table (all 8 positions — nothing omitted):**

| Issuer | Class | CUSIP | Value (USD) | Shares/Prn | Put/Call |
|---|---|---|---:|---:|---|
| **PALANTIR TECHNOLOGIES INC** | **CL A** | **69608A108** | **912,100,000** | **5,000,000** | **Put** |
| NVIDIA CORPORATION | COM | 67066G104 | 186,580,000 | 1,000,000 | Put |
| PFIZER INC | COM | 717081103 | 152,880,000 | 6,000,000 | Call |
| HALLIBURTON CO | COM | 406216101 | 61,500,000 | 2,500,000 | Call |
| MOLINA HEALTHCARE INC | COM | 60855R100 | 23,920,000 | 125,000 | — |
| LULULEMON ATHLETICA INC | COM | 550021109 | 17,793,000 | 100,000 | — |
| BRUKER CORP | 6.375 PREF SER A | 116794207 | 13,137,181 | 48,334 | — |
| SLM CORP | COM | 78442P106 | 13,287,895 | 480,054 | — |
| | | | **1,381,198,076** | | |

**Derived facts (arithmetic, verifiable):**
- PLTR puts = **66.0%** of the reported $1.381B table value ($912.1M / $1,381.2M).
- Implied per-share mark: $912,100,000 ÷ 5,000,000 = **$182.42** — PLTR's 2025-09-30 closing price. NVDA: $186,580,000 ÷ 1,000,000 = **$186.58**, NVDA's 2025-09-30 close. This confirms the values are **notional value of the underlying shares marked at quarter-end close**, not option market value.
- Contracts: 5,000,000 shares ÷ 100 = **50,000 put contracts** (standard 100-share multiplier).

### 1.3 ⚠️ The notional caveat — this is the single most-abused number in the coverage

Form 13F Item 6 instructs managers to report, for options, the **value of the underlying securities**, not the option's market value or the premium paid. The headline "$912 million bet against Palantir" is therefore **not** the amount Burry had at risk.

- What is knowable: he had puts referencing 5,000,000 PLTR shares as of 2025-09-30.
- What is **not** knowable from the 13F: strike prices, expiration dates, premium paid, whether the puts were outright or one leg of a spread/collar, whether they hedged a long position elsewhere, and whether they were still held on 2025-11-03 when the filing was signed (13F reports a point-in-time snapshot 34 days stale at filing).
- Actual capital at risk is the premium. For deep-OTM short-dated puts that could be a low-single-digit percentage of notional; for near-the-money LEAPs, materially more. **The 13F cannot distinguish these.** Any inference about conviction sizing from the $912M figure is unsupported.

**Burry himself corrected the record, and the correction is decisive.** X, 2025-11-13 01:20 GMT (https://x.com/michaeljburry/status/1988778952299802818):

> "So, I bought 50,000 of these things for $1.84.
> Each of those things is 100 doodads.
> **So I spent $9,200,000,**
> **Not $912,000,000.** @CNBC @WSJ @FT
> Each of those doodads let me sell $PLTR at $50 in 2027.
> That was done last month.
> On to much better things Nov 25th."

**The premium at risk was $9.2M, not $912M — a factor of 99×.** The arithmetic is self-consistent and confirms the position was PLTR-only: 50,000 × $1.84 × 100 = $9,200,000 exactly. True notional at the $50 strike is 50,000 × 100 × $50 = **$250M**, not $912M — the 13F figure is contracts × 100 × *spot*, not strike. **Sherwood News formally issued a correction** on 2025-11-13: *"An earlier version of this article incorrectly characterized the value of the underlying shares as the total 'bet size' — this has been corrected."* (https://sherwood.news/markets/michael-burry-big-short-discloses-1-1-billion-options-bet-against-nvidia-palantir-puts)

Also material: Bloomberg and FA-Mag noted it was unclear whether the positions were outright or legs of spreads. **Scion's Q1 2025 13F had carried an explicit disclaimer that puts "may serve to hedge long positions which are not eligible to be reported"; the Q3 2025 filing did not include that language** (https://www.fa-mag.com/news/burry-reveals-nvidia-and-palantir-puts-after-bubble-warning-84721.html). The $1.84 premium is consistent with outright long puts but does not exclude an unreported sold leg.

**Practical consequence:** the "$912M Burry bet against Palantir" framing — still circulating in 2026 coverage — is wrong by two orders of magnitude and was publicly repudiated by Burry within ten days. Any argument that leans on the *size* of the position as evidence of conviction is leaning on a number the author himself disowned.

### 1.4 Scion deregistered — primary source

**SEC Investment Adviser Public Disclosure (IAPD) record, retrieved 2026-09-03:**
`https://api.adviserinfo.sec.gov/search/firm/167772`

- Firm: SCION ASSET MANAGEMENT, LLC · SEC # **801-113529** · Firm ID 167772
- `"iaScope": "INACTIVE"`
- `"registrationStatus": [{"secJurisdiction": "SEC", "status": "Terminated", "effectiveDate": "11/10/2025"}]`
- `"orgScopeStatusFlags": {"isSECRegistered": "N", "isStateRegistered": "N", "isERARegistered": "N"}`
- Last ADV filing date: 03/28/2025.

**Scion's SEC investment-adviser registration was TERMINATED effective 2025-11-10 — seven days after the Q3 2025 13F was filed.**

**Consequence that matters most for this thesis:** the 2025-09-30 snapshot is the **last *regulatory* visibility that exists** into Scion's book. There is no Q4 2025, Q1 2026, or Q2 2026 13F, and there will not be one.

**Important qualification — the visibility did not end, it changed character.** Burry did not go silent; he moved disclosure from mandatory filings to a **paid Substack** (see §1.5). Everything known about his PLTR position after 2025-09-30 is **self-reported, unaudited, unverifiable against any filing, and disclosed at his sole discretion and timing.** That is a categorically weaker evidence class than a 13F — no penalty of perjury, no completeness requirement, no independent check on whether a disclosed position is the whole position or a leg of something larger. It should be weighted accordingly, but it is not nothing: he has been specific about strikes and expiries.

His own stated reason for the switch, from the Substack launch post (~2025-11-23):

> "Without comment or clarity from me, news media has **wildly misinterpreted many of my mandatory SEC filings**—even causing havoc in markets as well as angry debates that I never intended. **That is all over.** Cassandra, as Warren Buffett called me during his testimony to Congress about the [Great Financial Crisis], is unchained. I am not retired."

Reported reason for the wind-down, from a 2025-10-27 investor letter seen by Reuters:

> "**My estimation of value in securities is not now, and has not been for some time, in sync with the markets.**"

He said he would liquidate the funds and return capital "but for a small audit/tax holdback" by year-end. Scion's last Form ADV (March 2025) reported ~$155M AUM across four accounts. (https://www.reuters.com/sustainability/sustainable-finance-reporting/michael-burry-big-short-fame-deregisters-scion-asset-management-2025-11-13)

*(Technical note: 13F obligations attach to holding >$100M in §13(f) securities and are formally independent of adviser registration. The absence of subsequent 13Fs is consistent with returning outside capital / converting to a family-office structure — it does not follow automatically from deregistration.)*

*(Technical note: 13F obligations attach to holding >$100M in §13(f) securities and are formally independent of adviser registration. The absence of subsequent 13Fs implies Scion fell below that threshold — consistent with returning outside capital / converting to a family-office structure — rather than following automatically from deregistration.)*

### 1.5 Web/media corpus on Burry & PLTR

#### 1.5.1 Where the corpus lives

**"Cassandra Unchained"** — https://michaeljburry.substack.com — launched **2025-11-23**, two days ahead of the "Nov 25th" he had been teasing on X. Pricing $39/mo or $379/yr at launch (later $49/$439). Subscribers: ~120k in week one → 300k+ by July 2026 → ~325–328k free plus ~10k paid by Aug/Sept 2026.

**Archive size: 102 posts, 2025-11-23 through 2026-08-29. Only 8 are free; 94 are paywalled.** All Substack quotations below are therefore either from the free preview block Substack serves publicly, or reproduced by a named outlet (CNBC, Business Insider, The Times, Benzinga, IBTimes, Seeking Alpha, TheStreet). **Nothing behind the paywall was independently verified.** This is a hard limit on this section and it is load-bearing — see §5.

Burry's own description of the structure (Substack Note, 2026-06-17): *"There are three main sections… 1, Posts - paid only. 2. Notes - anyone, but content is often paywalled. 3. Chat - paid only."*

#### 1.5.2 Chronology of Burry's PLTR-relevant output

| Date | Event | Source |
|---|---|---|
| 2025-10-27 | Investor letter announcing Scion wind-down (reported 2025-11-13) | Reuters |
| ~2025-10-30 | Returns to X after ~2-yr hiatus: *"Sometimes, we see bubbles. Sometimes, there is something to do about it. Sometimes, the only winning move is not to play."* | [BI](https://www.businessinsider.com/big-short-michael-burry-bubble-warning-x-account-scion-crash-2025-10) |
| **2025-11-03** | **Scion files Q3 2025 13F** (PLTR + NVDA puts). Same day as PLTR Q3 earnings. Evening: *"These aren't the charts you are looking for. You can go about your business."* | [Benzinga](https://benzinga.com/markets/tech/25/11/48609597/michael-burry-is-super-bearish-on-palantir-with-5-million-puts) |
| 2025-11-04 | Bloomberg breaks it; **PLTR falls ~9–10% despite a beat-and-raise.** Karp responds on CNBC (§1.5.5). Burry declines to comment to CNBC. | [Bloomberg](https://www.bloomberg.com/news/articles/2025-11-04/burry-discloses-puts-on-nvidia-and-palantir-after-bubble-warning) |
| 2025-11-04/05 | *"Fake news! I am not 5'6"* — photo beside Christian Bale; widely (and **wrongly**, see §1.6-J) read as signalling he had closed | [Yahoo](https://finance.yahoo.com/news/big-short-investor-michael-burry-213943586.html) |
| 2025-11-10 | Replies to Karp: *"Doesn't surprise me one bit that Alex Karp and his 'ontology' @PalantirTech cannot crack a simple 13F."* | [X](https://x.com/michaeljburry/status/1987685417890799877) |
| 2025-11-10 | **Depreciation thesis post** — $176B, ORCL +26.9%, META +20.8%. **PLTR not mentioned.** | [X](https://x.com/michaeljburry/status/1987918650104283372) |
| **2025-11-10** | **Scion SEC adviser registration terminated** (verified independently in §1.4) | IAPD |
| **2025-11-13** | **Premium correction: "$9,200,000, Not $912,000,000"** (§1.3) | [X](https://x.com/michaeljburry/status/1988778952299802818) |
| **2025-11-23** | **Cassandra Unchained launches** | Substack |
| 2025-11-26 | "Unicorns and Cockroaches" (Depreciation, Part 2). Discloses: *"**I continue to own puts on Palantir and Nvidia**, both of which will be discussed at another time."* | [Substack](https://michaeljburry.substack.com/p/unicorns-and-cockroaches-blessed) |
| **2025-12-01** | **"Foundations: The Tragic Algebra of Stock-Based Compensation"** — names PLTR alongside Tesla and Amazon | [Substack](https://michaeljburry.substack.com/p/foundations-the-tragic-algebra-of) · [CNBC](https://www.cnbc.com/2025/12/02/burry-tesla-valuation.html) |
| 2026-02-10 | Teases a PLTR head-and-shoulders top on X; flags support ~$83, "landing area" ~$54 | Stocktwits |
| **2026-02-12** | **"Palantir's New Clothes: Foundry, AIP, & the Failure of Reason"** — ~10,000 words. Base case ~$46/sh; range $21–$146. **PLTR −6.2% that day.** | [Substack](https://michaeljburry.substack.com/p/palantirs-new-clothes-foundry-aip) · [BI](https://www.businessinsider.com/big-short-michael-burry-palantir-stock-price-outlook-2026-2) |
| 2026-02 (mid) | **"Palantir's moat is just obstruction of data transfer"** (NYPD data-portability dispute) | [Benzinga](https://www.benzinga.com/markets/tech/26/02/50660704/palantirs-moat-is-just-obstruction-of-data-transfer-michael-burry-says) |
| **2026-02-19** | **"Palantir: An Accounting"** — AR grew faster than revenue in 9 of last 12 quarters; "nefarious tricks"; Karp's ~$17M jet bill | [Substack](https://michaeljburry.substack.com/p/palantir-an-accounting) |
| 2026-04-07 | "AP SBC: The Tragic Algebra Recurrence" — NASDAQ-100 SBC study. **PLTR-specific content not obtainable** | Substack |
| **2026-04-08/09** | **"Anthropic is eating $PLTR Palantir's lunch."** — posted then **DELETED**. PLTR closes **−7.3% at $130.49** on Apr 9 | [Benzinga](https://www.benzinga.com/trading-ideas/movers/26/04/51711659/anthropic-is-eating-palantirs-lunch-michael-burry) |
| **2026-04-10** | Trading Post: *"I now own the June 17 2027 Strike Price 50 Puts and the December 19, 2026 Strike Price 100 Puts. I am not selling these today."* | [CNBC](https://www.cnbc.com/2026/04/10/michael-burry-says-hes-still-betting-against-palantir-after-trump-post-boosts-stock.html) |
| 2026-05-10 | Quotes a WSJ story that Palantir "is at risk of being replaced… by AI" — *"Credit, where credit is due."* | [X](https://x.com/michaeljburry/status/2053287329192628687) |
| 2026-05-22 | "Heretic's Guide Part III: Tracepalooza & the Bezzle" — ticker list includes $PLTR | Substack |
| **2026-06-02/03** | **"It is a sand castle, supported for now by the AI applications narrative."** ~16× his estimate of intrinsic value. **PLTR −5.2% Jun 2.** | [IBTimes](https://www.ibtimes.co.uk/michael-burry-criticises-palantir-ai-financial-practices-1800528) |
| **~2026-06-26/27** | **Covers roughly HALF the PLTR short near $107**; adds long-dated Dec-2028 calls; rotates into JD.com, Adobe, Fiserv | TheStreet / Stocktwits |
| **2026-08-10/11** | **Re-establishes: March 2027 puts, strikes low-to-mid $100s** (stock ~$170–175), citing lower IV. Reiterates "sand castle"; intrinsic value **"under $1"** long run; cites **~69× sales**, the **tripling of non-cancellable infrastructure purchase agreements during 2026**, and an SBC accounting gap | [Seeking Alpha](https://seekingalpha.com/news/4630458-michael-burry-makes-bearish-trade-on-palantir-with-put-buys) · [TheStreet](https://www.thestreet.com/investing/stocks/pltr-palantir-stock-michael-burry-says-surging-ai-giant-is-worth-under-1-long-term-despite-strong-q2-2026-earnings) |
| 2026-08-29 | Most recent Substack post (Build-A-Bear). **No new PLTR disclosure since Aug 11.** | Substack |

#### 1.5.3 Self-reported position history — and what it is worth

| When | Disclosed state | Evidence class |
|---|---|---|
| Sept 2025 (13F) | 50,000 puts, **$50 strike, 2027 expiry**, $9.2M premium at $1.84. "That was done last month" (established ~Oct 2025) | **Regulatory filing** |
| 2025-11-26 | "I continue to own puts on Palantir and Nvidia" | Self-reported |
| 2026-04-10 | **June 17 2027 $50 puts + Dec 19 2026 $100 puts.** "I am not selling these today." Rolled repeatedly since autumn 2025 | Self-reported |
| ~2026-06-26/27 | **Covered ~half near $107**; added long-dated **Dec 2028 calls** | Self-reported (secondary) |
| **2026-08-10/11** | **Re-established: March 2027 puts, strikes low-to-mid $100s** | Self-reported |
| **Latest known (2026-09-03)** | Long PLTR puts (Mar 2027, ~$100–120 strikes), residual short, plus long-dated 2028 calls. **No disclosure since 2026-08-11.** | — |

**Two points a reader should not miss.** First, **he took roughly half off at ~$107 in late June** — i.e. he monetised the position and did not ride it. Second, his *tradeable* strikes are $100–$120, roughly 30–40% below the current $169.46 — **not** the "$1" or "$46" numbers the headlines carry. His book is also two-sided: he holds PLTR 2028 calls alongside the puts, and in Aug 2026 bought NVDA calls calling NVDA *"wildly undervalued… low price-to-earnings ratio for a big grower that currently commands monopoly rents"* — while framing it as a hedge ("I am not playing for gains here").

#### 1.5.4 Verbatim — the PLTR-specific arguments

**"Palantir's New Clothes," 2026-02-12** (free preview on the page):

> *(epigraph)* "You think it is helpful having a fluorescent green praying mantis coming into their offices telling them about German philosophy? Do you think that's helpful? I can tell you it's not helpful."

> "**Palantir does not replace complex, embedded systems like SAP or Oracle. It sits on top of them**, integrating existing software into a cohesive operating environment... This custom centralized filing and retrieval system for the whole enterprise is what Palantir calls its 'ontology.'"

Via Business Insider (2026-02-12):

> "**So Palantir was like a shark, to grow it needed to just keep swimming**, adding as many deals as it could."

> "**If Palantir were following the accounting standards of Accenture or Deloitte, gross margins would collapse. The SaaS/software charade would be obvious. The stock would also likely have a price to sales multiple magnitude lower.**"

> "Such B/S speaks to egregious stock based compensation paired to remarkably few dollars of revenue. But it really is an expectations ratio. And if it is the highest in history, so are expectations for Palantir." *(his "B/S ratio" = billionaires-to-sales)*

> "**I believe Palantir's recent winning streak will not endure.**"

Also in that post: fair value ~**$46 base, $21–$146 range**, explicitly "not necessarily price targets"; >$450M into SPACs during the pandemic; ~$3.8B cumulative pre-IPO losses; Karp awarded >$1B in stock options ahead of the IPO; an alleged **20/80 comp split** between top management and everyone else (sourced to an unnamed ex-FDE — **Burry stated he could not verify it**); R&D possibly inflated by travel, cloud hosting and SBC; gross margins possibly overstated because FDE costs are split "atypically" across R&D and S&M. **Positioning stated in the post: not currently shorting the stock, but holding puts.**

Via The Times (2026-02-12):

> "**Emperor Palantir has no clothes**" — valuation (then ~$300bn) to fall **by more than two thirds**.
> Palantir's AI platform relies on third-party language models that are "**systematically unreliable**," citing a Stanford paper on LLM reasoning failures.
> Medium-term threat: **AI makes the integration work customers pay Palantir for cheap enough to do in-house.**
> International commercial growth **+2%** last year vs **+137%** in the US → evidence PLTR is "**more like a consulting firm than a software as a service… firm, because its growth depends on having engineers and relationships on the ground.**"

**On the moat, February 2026** (Benzinga) — the single most on-point quote in the entire corpus for the operator's question:

> Headline claim: **Palantir's moat is just "obstruction of data transfer."** Grounded in the NYPD dispute — after years of use, NYPD alleged Palantir would not provide data in an easily migratable format, and could not access analytical "tags" its own investigators had generated.
> Burry, verbatim: "**The NYPD developed its own replacement for what Palantir does. No aspersions to the men in blue, but if the NYPD can do it on a government budget….**"

And (via Asianet, on "Palantir: An Accounting"):

> "**Palantir's moat has been its high-quality workers, a strategy that isn't sustainable as the company grows in scale.**" *(paraphrase attributed to Burry, not a direct quote — flagged)*

**"Palantir: An Accounting," 2026-02-19** (free preview on the page):

> "Palantir's accounts receivable (AR) is first up. The traditional metric for AR is Days Sales Outstanding (DSO)... **In 9 of the last 12 quarters, AR grew faster than revenue – a persistent pattern generally attached to nefarious tricks such as channel stuffing, aggressive revenue recognition, or extended payment terms used as sales concessions. For real subscription businesses, AR growth should track revenue growth closely. When AR is volatile or outgrows revenue, it means the company is booking sales faster than it is collecting cash.**"

**On competition, 2026-04-08/09 — the deleted post:**

> "**Anthropic is eating $PLTR Palantir's lunch.** That massive boost from $9B to $30B ARR at Anthropic is because Anthropic offers the easier, cheaper, intuitive solution for businesses."
> "PLTR can have government, which is low margin and small. Anthropic went from $9B to $30B in months, it took $PLTR 20 years to get to $5 Billion. **Anthropic is taking 73% of all new enterprise spending per Ramp.**"

**Deletion confirmed** by TradingKey ("a post (then hastily deleted it) on X") and Dealroom/Wedbush ("in a now-deleted post"). A dedicated X search of @michaeljburry found **no surviving post** with this phrasing.

**"Sand castle," 2026-06-02/03:**

> "**It is a sand castle, supported for now by the AI applications narrative.**"
> On the broader AI complex: "Now you are engaging in accounting tricks to hide expenses, to protect earnings. You will be tortuously adjusting your earnings in new and sinister ways." / "It is consuming all your cash flow, you are borrowing, you are financing in ways you never have, apparently because it is so urgent, because it scales? But if it scales, when does it end?"

#### 1.5.5 Palantir's response

**Alex Karp, CNBC "Squawk Box," 2025-11-04** (https://www.cnbc.com/2025/11/04/karp-big-short-burry-palantir-nvidia.html):

> "As far as I can tell, the two companies he's shorting are the ones making all the money, which is super weird — like the idea that chips and ontology is what you want to short is **batshit crazy**." *(CNBC renders it "bats--- crazy"; BI and The Times render it in full)*

> "With the shorts it's very complex… honestly I think what's going on here is **market manipulation**. We delivered the best results anyone's ever seen. **It's not even clear he's not doing this to get out of his position.** I mean these people, they claim to be ethical, but they are actually **shorting one of the great businesses of the world**."

> "It's not even clear he's shorting us. It's probably just, 'How do I get my position out and not look like a fool?'"

> "I do think this behavior is **egregious** and I'm going to be **dancing around when it's proven wrong**."

Per BI, Karp said it was "super triggering" when short sellers "pick on" Palantir, which is doing "noble work," and that their efforts drive his team to work harder and "make them poorer."

**Notably: this is the ONLY on-the-record company response found.** Palantir did not respond to Business Insider's requests for comment on at least three subsequent occasions (Nov 2025, the "Unicorns" post, and the Feb 2026 thesis). No on-the-record statement was located from CFO David Glazer, CTO Shyam Sankar, or Palantir IR. Karp's Q2 2026 shareholder letter does not name Burry.



### 1.6 What Burry actually argued vs. what is attributed to him

> **⚠️ HEADLINE CORRECTION TO THE BRIEF.** The task framing anticipated that Burry's PLTR case would prove to be "purely valuation/accounting, not moat," and asked whether "Burry says Palantir's moat is weak" is something he ever actually said. **He did say it — directly, repeatedly, and in more than one form.** The hypothesis does not survive contact with the record. This is the most consequential finding in §1.

#### 1.6.1 What Burry ACTUALLY argued about Palantir

His case is **four-legged**, not one-legged:

| # | Leg | Representative claim | Status |
|---|---|---|---|
| 1 | **Valuation** | ~69× sales; ~16× his estimate of intrinsic value; base case $46/sh (Feb 2026), "well under $50" (Apr), "under $1" long run (Aug) | Opinion; his own numbers are mutually inconsistent (§1.6.2-E) |
| 2 | **Accounting** | AR growing faster than revenue in 9 of last 12 quarters; SBC gap; gross margins flattered by FDE cost allocation across R&D/S&M; non-cancellable infrastructure commitments tripled in 2026 | **Two legs verified against filings — see §1.7.3** |
| 3 | **Business-model classification** | PLTR is a **consulting firm presented as SaaS**; under Accenture/Deloitte accounting "gross margins would collapse"; international commercial +2% vs US +137% proves growth depends on boots-on-the-ground engineers | Testable; partially supported |
| 4 | **MOAT** | Moat is "obstruction of data transfer" (vendor lock-in via data non-portability); moat "has been its high-quality workers, a strategy that isn't sustainable… as scale grows"; AI will commoditize the integration work; "Anthropic is eating Palantir's lunch" | **This is a moat attack. It is the leg the operator is testing.** |

**The moat leg is the weakest-sourced of the four**, which matters. Note its provenance:
- "Obstruction of data transfer" — reported by **Benzinga**, one outlet, summarising a paywalled post. The one **direct quote** is narrower than the headline: *"The NYPD developed its own replacement for what Palantir does… if the NYPD can do it on a government budget…."* That is an existence proof of one replacement, not a general theory of the moat.
- "High-quality workers… not sustainable at scale" — a **paraphrase** in Asianet, not a direct quote.
- "Anthropic is eating Palantir's lunch" — **he deleted it** (§1.6.2-F).

So: he made a moat argument, but the strongest-sounding versions of it are single-sourced, paraphrased, or retracted. **A rigorous short thesis cannot lean on the headline versions; it can lean on the NYPD quote and the in-house-build argument, which are his own words.**

#### 1.6.2 Attributed but NOT supported — the noise list

**A. "Burry bet $912 million against Palantir."** — **FALSE by ~99×.** Premium was $9.2M. He tagged @CNBC @WSJ @FT to correct it; Sherwood News formally corrected. Still circulating in Aug 2026 coverage. See §1.3.

**B. "Burry's depreciation / useful-life thesis applies to Palantir."** — **NOT SUPPORTED.** See §1.8. His enumerations name ORCL, META, MSFT, AMZN, GOOG, NVDA, CAT, Baidu — **never PLTR**. A dedicated multi-source sweep found no instance of him applying the useful-life argument to Palantir, and several sources affirmatively note PLTR is not a hyperscaler and has minimal capex. **Investing.com's 2026-02-12 story explicitly and incorrectly said Burry's Palantir newsletter "appear[ed] to have focused on issues like data center depreciation"** — the actual post is about AR/DSO, gross-margin construction, SBC, and moat. This is a live, propagating misattribution.

**C. "Burry says Palantir is going to $1 / down 99%."** — **Needs heavy qualification.** He did say intrinsic value is "under $1 in the long run" (Aug 2026). But (i) his tradeable strikes are $100–120, ~30–40% below spot, not $1; (ii) his own stated fair-value work in Feb 2026 was **$46 base, $21–$146 range**, explicitly "not necessarily price targets"; (iii) in Apr 2026 the number was "well under $50/share." Read "$1" as a rhetorical terminal-value statement, not a forecast. Headlines collapsing it into a price target are misreporting.

**D. "Quite the contrary: the very reason Palantir is doing so much better than any software company is that it is the rare company actually helping its clients achieve value from AI in its mission-critical systems."** — **This is NOT a Palantir statement.** It is **DA Davidson**, sell-side, defending the stock on 2026-02-12. It is being recirculated as if it were Palantir's rebuttal. ([Investing.com](https://www.investing.com/news/stock-market-news/palantir-stock-drops-after-michael-burry-criticizes-ai-investment-cycle-da-davidson-defends-co-93CH-4503686))

**E. "Burry has a consistent price target on PLTR."** — He does not. $46 base (Feb) → "well under $50" (Apr) → ~16× intrinsic value implying ~$6.70 at a $107 price (Jun) → "under $1" (Aug). These cannot all be estimates of the same quantity. Treat the *direction* as his view and the *level* as rhetoric.

**F. "Burry says Anthropic is displacing Palantir."** — **He said it, then deleted it.** The post was removed from X within a short window (deletion confirmed by TradingKey and Dealroom/Wedbush coverage). It nonetheless moved the stock **−7.3% on 2026-04-09** and is quoted as a live position months later. Also note its factual content is shaky: the "$9B → $30B ARR in months" figure and the "73% of all new enterprise spending per Ramp" figure are both contested (see §2.6). **Treat as: verifiably made, verifiably retracted, quoted downstream as if extant.**

**G. "Palantir pays management 80% of comp."** — Burry sourced the 20/80 split to an **unnamed former forward-deployed engineer** and **himself stated he could not verify it independently.** Repeated downstream without that caveat. Same for the "no compounding sales" claim, also from an unnamed ex-staffer.

**H. "Burry quit / went dark in March 2026."** — The "Lights Out for Cassandra Unchained" post (2026-03-22) was read by Benzinga as fitting his "historic pattern of retreating." **He continued publishing near-daily through 2026-08-29.** The inference was wrong.

**I. "Burry is a permabear on AI."** — **Contradicted by his own book.** Aug 2026: bought NVDA calls, "Nvidia is wildly undervalued… low P/E for a big grower that currently commands monopoly rents." He also holds PLTR 2028 calls alongside the puts. Two-sided.

**J. "Burry closed his Palantir short in November 2025."** — **Debunked by his own words.** Business Insider (2025-11-10) inferred a close from the "I am not 5'6"" joke. On 2025-11-26 he wrote "**I continue to own puts on Palantir and Nvidia.**"

#### 1.6.3 What this means for using Burry as thesis support

The honest summary: **Burry is a real, sustained, four-legged bear on Palantir who has explicitly attacked the moat — and simultaneously the single least reliable citation available on the subject**, because (a) 94 of 102 posts are paywalled so almost everything reaches us through secondary paraphrase, (b) his most quotable moat claim was deleted, (c) his valuation numbers are internally inconsistent by two orders of magnitude, (d) he took half the position off at $107, and (e) his disclosure moved from sworn filings to a paid newsletter he controls.

**Recommended posture: use his testable claims, not his conclusions.** Three of his claims are checkable against Palantir's filings, and §1.7.3 checks them. Two of the three verify. That is worth far more to a thesis than the "$912M" or "$1" headlines.


### 1.7 Testing Burry's SBC argument against PLTR's actual filings

Because the SBC critique is the part of Burry's work most often pointed at Palantir, here are PLTR's own numbers, from the filings, so the argument can be evaluated on evidence rather than vibe.

#### 1.7.1 The expense line

**PLTR 10-K FY2025 (filed 2026-02-17), Note — Equity Incentive Plans:**

> "Total stock-based compensation expense was as follows (in thousands): Years Ended December 31, 2025 2024 2023 — Cost of revenue $64,555 $69,065 $35,995; Sales and marketing 248,732 239,121 160,645; Research and development 136,839 165,065 98,064; General and administrative 233,907 218,387 181,199; **Total stock-based compensation expense $684,033 $691,638 $475,903**"

> "**There were no options granted during the years ended December 31, 2025, 2024, and 2023.**"

> "As of December 31, 2025, the total unrecognized stock-based compensation expense related to options and SARs outstanding was $406.0 million and $144.6 million, respectively... As of December 31, 2025, the total unrecognized stock-based compensation expense related to the RSUs outstanding was $914.9 million"

**PLTR 10-Q Q2 2026 (filed 2026-08-04), MD&A:**

> "**Total stock-based compensation expense $265,209 $159,971 $105,238 66% $466,801 $315,310 $151,491 48%** — Stock-based compensation expenses increased by $105 million, or 66%, and $151 million, or 48%, for the three and six months ended June 30, 2026 compared to the same periods in 2025, respectively. The increase was driven by expense from new grants awarded since June 30, 2025, including restr[icted stock units]..."

**What this shows — cuts both ways, note carefully:**

| Metric | FY2023 | FY2024 | FY2025 | Q2 2026 |
|---|---:|---:|---:|---:|
| SBC expense | $475.9M | $691.6M | $684.0M (**−1% YoY**) | $265.2M (**+66% YoY**) |
| Revenue | $2.23B | $2.87B | $4.50B | $1.94B |
| SBC as % of revenue | 21.3% | 24.1% | **15.2%** | **13.7%** |
| Options granted | none | none | none | — |

- *Against* the SBC-inflation framing: SBC **fell 1%** in FY2025 while revenue grew 56%; SBC/revenue has roughly halved from 24.1% to ~13.7%. **No stock options have been granted since at least 2023** — the vehicles are RSUs and SARs, both of which are expensed at grant-date fair value under ASC 718. The classic "options are a hidden, unexpensed cost" critique does not map onto PLTR's grant structure as filed.
- *For* the concern: SBC re-accelerated hard in 2026 (+66% YoY in Q2), and ~$1.47B of unrecognized SBC overhang sits on the balance sheet as of 12/31/2025. Grant-date fair value of SARs granted jumped from $4.08/sh (2024) to $22.43/sh (2025) — a direct function of the higher stock price.

**Dilution check (10-Q Q2 2026, EPS note), the outcome the SBC argument ultimately cares about:**

> "Weighted-average shares used in computing earnings per share: Basic 2,399,820 2,365,196 2,396,861 2,356,983; Effect of dilutive shares 168,874 197,716 172,965 200,928; **Diluted 2,568,694 2,562,912 2,569,826 2,557,911**"

Diluted weighted-average shares rose from **2,562.9M (Q2 2025) to 2,568.7M (Q2 2026) — +0.23% YoY**. Basic +1.5%. Whatever the SBC expense line does, **realized dilution over the last year is de minimis.**

#### 1.7.2 The overhang

**The forward overhang is a different story — and this is the strongest evidence supporting a Burry-style dilution concern at PLTR.** DEF 14A filed 2026-04-24 (accession 0001321655-26-000019), "Equity Compensation Plan Information," as of 12/31/2025:

| Plan | Shares underlying outstanding awards | WA exercise price | Shares available for FUTURE issuance |
|---|---:|---:|---:|
| Amended 2010 Equity Incentive Plan | 53,982,312 | $4.82 | — |
| 2020 Equity Incentive Plan | 29,603,999 | $129.96 | **504,569,530** |
| **2020 Executive Equity Incentive Plan** *(not approved by security holders)* | **121,770,000** | **$11.38** | — |
| **TOTAL** | **205,356,311** | | **504,569,530** |

- **Total potential overhang = 709.9M shares ≈ 29.6% of the 2,399.8M basic shares outstanding.**
- **504.6M shares (21% of shares outstanding) remain available for future issuance**, and the 2020 Plan carries an **evergreen** provision (DEF 14A footnote 3, verbatim):

  > "Our 2020 Plan provides that **the number of shares available for issuance under the 2020 Plan will be increased on the first day of each fiscal year** beginning on January 1, 2022, in an amount equal to the least of (i) 250,000,000 shares, (ii) **five percent of the outstanding shares of our common stock** on the last day of the immediately preceding fiscal year or (iii) a lesser amount determined by the administrator of our 2020 Plan."

  i.e. the authorization can grow by up to **5% of shares outstanding per year, automatically, without a shareholder vote.**
- The Executive Equity Plan was "adopted **without stockholder approval** prior to our direct listing," with 165,900,000 Class B shares originally reserved (DEF 14A footnote 4).
- The 121.77M-share Executive Equity Incentive Plan was **not approved by shareholders** and carries a weighted-average exercise price of **$11.38**. Per the proxy: "options to purchase **119,625,000** shares of our Class B common stock (granted to Messrs. **Karp, Cohen, and Sankar**) and RSUs covering 2,145,000 shares... were outstanding under the Executive Equity Plan." At $169.46 that is roughly **$18.9B of in-the-money value to three founders** under a plan shareholders never voted on.
- Reconciliation: the 168.9M "effect of dilutive shares" already in Q2 2026 diluted EPS is consistent with the 205.4M outstanding awards under the treasury-stock method. **The realized-dilution-is-tiny observation and the overhang-is-large observation are both true and not in conflict** — the founder options are already largely in the diluted count; the unissued 504.6M authorization is the forward risk that is not.

**Net read for §1.7:** the specific claim "Palantir hides costs via unexpensed stock options" is **false on the filings** (no options granted 2023-2025; RSUs/SARs expensed at grant-date fair value; SBC/revenue halved). The adjacent claim "Palantir's equity-compensation structure is founder-favourable and carries a large authorized-but-unissued overhang" is **well supported**. These should not be conflated, and much of the commentary does.

#### 1.7.3 Burry's three TESTABLE claims, checked against Palantir's filings

This is the most useful thing in this file. Three of Burry's PLTR claims are falsifiable against EDGAR. Clarion checked all three on 2026-09-03.

---

**CLAIM 1 — "The tripling of non-cancellable infrastructure purchase agreements during 2026." (Aug 2026)**
**→ ✅ VERIFIED. Understated, if anything.**

10-K FY2025, Item 7, "Material Cash Requirements," as of 12/31/2025 (in thousands):

> "Noncancelable purchase commitments (1) **$1,758,951** | $132,682 | $515,169 | $411,100 | $700,000"
> "(1) Noncancelable purchase commitments **primarily relate to purchase commitments for third-party cloud hosting services** and represents only contracts which are enforceable and legally binding."

10-Q Q2 2026, **Note 7 — Commitments and Contingencies:**

> "The Company has purchase commitments with various third parties primarily for cloud hosting services. **In March 2026, the Company amended one of its third-party cloud services agreements. Under the amended agreement, the Company has committed to spend at least $5.6 billion, with annual minimum commitments of $268 million to $979 million, over ten contract years through February 29, 2036**, among other things. Any and all previous payment obligations related to such third-party cloud hosting services agreement were terminated concurrently with the signing of this amendment."

**$5.6B ÷ $1.759B = 3.18×.** Burry said "tripling." It tripled, in a single March 2026 amendment.

**Why this matters more than Burry made of it.** This is a **ten-year, non-cancelable, minimum-spend obligation running to 2036** against a company guiding to $8.15B of FY2026 revenue. It converts a chunk of Palantir's cost base from variable to fixed. Note the shape: annual minimums ramp from $268M to $979M, i.e. **back-loaded** — the commitment assumes Palantir keeps growing into it. If growth stalls, the minimums do not. This is genuine operating leverage risk in a business whose bull case rests on 85%+ gross margins, and it is the single most substantive item Burry has raised that is fully corroborated by primary sources. It is also **exactly the kind of obligation that does not appear in RDV, RPO, or any headline metric.**

Context in the other direction: Q2 2026 cost of revenue rose on "an increase of $89 million in third-party cloud hosting services" and gross margin still *expanded* to 85% from 81%. Palantir is currently outgrowing the commitment comfortably.

---

**CLAIM 2 — "In 9 of the last 12 quarters, AR grew faster than revenue." (Feb 2026)**
**→ ✅ DIRECTIONALLY VERIFIED at the annual level. Quarterly sequence not reconstructed.**

From the balance sheets (10-K FY2025; 10-Q Q2 2026):

| As of | AR, net | Revenue (TTM) | DSO (days) |
|---|---:|---:|---:|
| 12/31/2024 | $575.0M | $2,866M | **73.2** |
| 12/31/2025 | $1,042.1M | $4,499M | **84.5** |
| 6/30/2026 | $1,485.2M | $6,180M | **87.7** |

- **FY2025: AR +81.2% vs revenue +56%.** AR grew materially faster. Confirmed.
- **DSO deteriorated from 73 → 85 → 88 days** over 18 months. That is a real, monotonic decline in collection quality and it is exactly what Burry described.
- Cash-flow statement corroborates the drag: change in AR was **−$450.4M** (FY2025) and **−$433.8M** (H1 2026 alone).

**The counter, which is strong and must be stated.** The AR build is not starving the business: H1 2026 **cash from operations was $2,115.3M — 59% of revenue** — and contract liabilities *grew* $256.5M in the same period (a customer-prepayment build, the opposite signature of channel stuffing). Palantir holds $9.2B in cash and securities. Rising DSO in a business growing 93% with lengthening enterprise contracts is an ambiguous signal; Burry reads it as aggressive revenue recognition, but a benign reading — larger deals, larger customers, longer government payment cycles — fits the same data. **The fact is verified; the interpretation is not.**

---

**CLAIM 3 — "A large accounting gap related to stock-based compensation" / PLTR dilutes shareholders. (Dec 2025, Aug 2026)**
**→ ⚠️ SPLIT VERDICT — see §1.7.1 and §1.7.2 above.**

- **Fails** on the classic form: no options granted 2023–2025; RSUs/SARs expensed at grant-date fair value; SBC **−1%** in FY2025 while revenue +56%; SBC/revenue halved to ~13.7%; realized diluted-share growth **+0.23% YoY**.
- **Verifies** on the structural form: **29.6% total equity overhang**, 504.6M shares authorized-but-unissued with a **5%-of-shares-outstanding annual evergreen requiring no shareholder vote**, and 121.77M founder options at a $11.38 weighted-average strike under a plan **adopted without stockholder approval** — worth ~$18.9B in-the-money at $169.46. SBC also **re-accelerated +66% YoY in Q2 2026**.

Burry's Feb 2026 framing — "egregious stock based compensation paired to remarkably few dollars of revenue" — was arguably fair in 2023 (SBC 21.3% of revenue) and is **not fair on FY2025 numbers** (15.2%, falling). His Aug 2026 framing of an "accounting gap" is closer to the overhang/evergreen point, which does hold.

---

#### 1.7.4 Scorecard

| Burry claim | Verifiable? | Verdict |
|---|---|---|
| Non-cancellable infra commitments tripled in 2026 | Yes | **✅ TRUE — $1.76B → $5.6B (3.18×)** |
| AR outgrowing revenue / DSO deteriorating | Yes | **✅ TRUE on the facts; interpretation contested** |
| SBC understates cost via options | Yes | **❌ FALSE — no options granted since ≤2023** |
| Large equity overhang / founder-favourable structure | Yes | **✅ TRUE — 29.6% overhang, 5% evergreen, non-approved plan** |
| Depreciation/useful-life fraud applies to PLTR | Yes | **❌ NOT APPLICABLE — no owned compute (§1.8)** |
| $912M bet | Yes | **❌ FALSE — $9.2M premium, corrected by Burry** |
| Moat is "obstruction of data transfer" | No | Opinion; one supporting case (NYPD) |
| Intrinsic value <$1 / $46 / <$50 | No | Opinion; internally inconsistent |

**Two of Burry's substantive accounting claims verify cleanly against Palantir's own filings. Two do not. His most-quoted claims — the $912M and the depreciation thesis — are the two that are flatly wrong.** That inversion is the single most useful thing to carry out of Section 1.

---

### 1.8 Does the "understating depreciation" argument touch PLTR?

Burry's AI-capex thesis concerns hyperscalers extending the assumed useful lives of GPUs/servers, thereby understating depreciation and overstating earnings. **Structurally, this argument cannot transmit to Palantir directly**, and this is worth stating plainly because commentary frequently blurs the two:

- Palantir is a **consumer**, not an owner, of AI compute. Per the 10-K, cost of revenue includes "third-party cloud hosting services" — an operating expense, not a capitalized asset with an elective useful life.
- 10-Q Q2 2026: the largest driver of cost-of-revenue growth was "**an increase of $89 million in third-party cloud hosting services**" — expensed as incurred.
- PLTR has no material GPU fleet whose depreciation schedule could be stretched. There is no equivalent lever.
- The *indirect* channel — if hyperscaler AI capex is over-earning and corrects, AI-adjacent multiples compress and enterprise AI budgets shrink — is a **sentiment/beta argument**, not an accounting argument about PLTR, and should be labelled as such.

**Confirmed by the corpus.** Burry's depreciation thesis is contained in: the X post of 2025-11-10 ($176B understated 2026–2028; ORCL +26.9%, META +20.8%); the 2025-11-26 Substack post "Unicorns and Cockroaches," subtitled *"Part 2 of The Heretic's Guide to AI's Stars — The Depreciation Problem"*; and later refinements (Mag-7 average earnings overstatement ~24% over 2026–2028; ORCL up to 62%, AMZN 31%, META 30%, MSFT 16%). His own enumeration of targets, verbatim from X:

> "A question I have for **$ORCL, $GOOG, $META, $MSFT, $AMZN, $NVDA, $CAT**, and all the rest, 'When does the spending for AI data center buildout actually end?'"

And the argument itself (X, 2025-11-19):

> "The idea of a useful life for depreciation being longer because chips from more than 3-4 years ago are fully booked confuses physical utilization with value creation. Just because something is used does not mean it is profitable. GAAP refers to economic benefits."

**$PLTR appears in none of these enumerations.** A dedicated multi-source sweep found no instance of Burry applying the useful-life argument to Palantir, and several sources affirmatively note Palantir is not a hyperscaler.

The **only** artifact linking PLTR to the AI-accounting complex is the ticker list on the 2026-05-22 "Heretic's Guide Part III" post — "$NVDA $MSFT $META $NOW $WDAY **$PLTR** $AMZN $APO $MET $ORCL" — attached to a piece about **demand distortion, offshore financing and compression**, not depreciation.

**The nearest genuinely Palantir-specific capital-commitment critique is the August 2026 non-cancellable-infrastructure point — and that is an off-balance-sheet obligations argument, not a depreciation-schedule argument.** It arrived ~9 months after the hyperscaler thesis and is verified in §1.7.3. Do not conflate the two: one is wrong about PLTR, the other is right.



---

## 2. Competition evidence — the moat-attack case

> **Reliability legend used throughout this section:** 🟢 primary / tier-1 source · 🟡 credible trade press · 🔴 low-quality aggregator or single-source — **treat as unverified**.

> **⚠️ FRAMING FINDING — read before the tables.** The largest competitive development of 2026 was **not** foundation labs taking Palantir's business. It was the **Anthropic–Pentagon rupture**, which ran the threat *backwards*: Anthropic went from Palantir's model supplier inside classified environments (Nov 2024) to a designated DoD **"supply chain risk"** (Feb 2026), removed from GSA schedules, ordered stripped out of Palantir's own Maven system, excluded from the Pentagon's eight-vendor IL6/IL7 roster (May 2026) — and then **won in federal court on 2026-08-27**. Over the same period Palantir posted the fastest growth in its history. **Both things are true at once**, and sources conflict irreconcilably on what it means.

### 2.1 Anthropic — supplier, landlord, partner, and competitor simultaneously

#### The partnership, and its inversion

| Date | Item | Value | Source | Tag |
|---|---|---|---|---|
| 2024-11-07 | **Anthropic + Palantir + AWS**: Claude 3/3.5 deployed **inside Palantir AIP** on AWS, accredited to **DoD IL6 (Secret)**. Palantir: "first industry partner to bring Claude into classified environments" | undisclosed | [TechCrunch](https://techcrunch.com/2024/11/07/anthropic-teams-up-with-palantir-and-aws-to-sell-its-ai-to-defense-customers/) 🟢 | **SUPPLIER** — Anthropic sells *through* Palantir |
| 2025-06 | **Claude Gov models** for US national security; "already deployed at high levels… in classified environments" | n/a | [Anthropic](https://www.anthropic.com/news/claude-gov-models-for-u-s-national-security-customers) 🟢 | ADJACENT (model layer) |
| 2025-07-09 | **LLNL** expands Claude for Enterprise to **~10,000 staff** lab-wide | undisclosed | [Anthropic](https://www.anthropic.com/news/lawrence-livermore-national-laboratory-expands-claude-for-enterprise-to-empower-scientists-and) 🟢 | ADJACENT — no Palantir seat-based analog |
| 2025-07-14 | **DoD CDAO awards $200M ceiling each** to Anthropic, Google, OpenAI, xAI for agentic AI (up to $800M total) | $200M ceiling ea. | [DefenseScoop](https://defensescoop.com/2025/07/14/pentagon-ai-contracts-musk-xai-google-openai-anthropic-cdao/) 🟢 | ADJACENT→COMPETING — model access sold **direct**, not via PLTR |
| 2025-07 | **Claude for Financial Services** — connectors to FactSet, PitchBook, S&P Capital IQ, Morningstar, **Databricks, Snowflake**; SI partners Accenture, Deloitte, KPMG | n/a | [Anthropic](https://www.anthropic.com/news/claude-for-financial-services) 🟢 | **PARTIALLY DISPLACING** — direct overlap with Foundry FS use cases |
| **2025-08-12** | **GSA OneGov: Claude for $1 per agency**, all three branches, **1-year term**. Claude for Government (FedRAMP High) + Claude for Enterprise, via Carahsoft. Promo ends **2026-09-30** | $1/agency | [GSA](https://www.gsa.gov/about-gsa/newsroom/news-releases/gsa-strikes-onegov-deal-with-anthropic-08122025) 🟢 | **DISPLACING** at seat/assistant layer; ADJACENT to ontology work |
| 2025-08 | **Ask Sage files GAO protest** against the $1 OneGov awards (OpenAI/Anthropic/Google) | n/a | [Federal News Network](https://federalnewsnetwork.com/contractsawards/2025/08/gsas-1-awards-for-ai-tools-come-under-protest/) 🟡 | context |
| 2025-10-20 | **Claude for Life Sciences** — Benchling, PubMed, 10x Genomics. Sanofi named | n/a | [CNBC](https://www.cnbc.com/2025/10/20/anthropic-claude-life-sciences-research-ai.html) 🟢 | ADJACENT→COMPETING |
| ~2025-26 | **Palantir FedStart**: Anthropic joins Palantir's FedRAMP/IL5 hosting program. **Claude for Government runs under the Palantir Federal Cloud Service (PFCS-SS) FedRAMP High authorization** | n/a | [Anthropic Help Center](https://support.claude.com/en/articles/14503590-get-started-with-claude-for-government) 🟢 | **RELATIONSHIP INVERTED** — Palantir is Anthropic's *compliance landlord* |

#### The rupture and the reversal

| Date | Item | Source | Tag |
|---|---|---|---|
| 2026-02-17 | Semafor: the Palantir partnership is at the *heart* of the Anthropic–Pentagon rift. Palantir described as typically "10–20% of a given customized app" | [Semafor](https://www.semafor.com/article/02/17/2026/palantir-partnership-is-at-heart-of-anthropic-pentagon-rift) 🟡 | context |
| **2026-02-27 → 03-04** | **Trump directive + Hegseth designate Anthropic a "supply chain risk to national security"** under 10 U.S.C. §3252. Agencies ordered to cease use; **defense contractors barred from commercial activity with Anthropic**. GSA removes Anthropic from USAi.gov and MAS, terminating the OneGov deal | [GSA](https://www.gsa.gov/about-gsa/newsroom/news-releases/gsa-stands-with-president-trump-on-national-security-ai-directive-02272026) 🟢 | **REVERSE-DISPLACEMENT — helps Palantir** |
| 2026-03-02 | **State Dept switches StateChat to OpenAI GPT-4.1**; Treasury and HHS order staff off Anthropic | [Reuters](https://www.reuters.com/business/us-treasury-ending-all-use-anthropic-products-says-bessent-2026-03-02/) 🟢 | OpenAI displaces **Anthropic**, not Palantir |
| **2026-03** | **Pentagon orders Palantir to strip Claude out of Maven Smart System.** Karp (Mar 12): Palantir still using Claude; will add other LLMs over time | [CNBC](https://www.cnbc.com/2026/03/12/karp-palantir-anthropic-claude-pentagon-blacklist.html) 🟢 | **Demonstrates Palantir = platform, Claude = swappable component** |
| **2026-05-01** | **DoD clears 8 firms for IL6/IL7 classified networks via GenAI.mil: AWS, Google, Microsoft, NVIDIA, OpenAI, Oracle, Reflection AI, SpaceX. Anthropic excluded.** Approval time cut ~18mo → <3mo | [Defense One](https://www.defenseone.com/business/2026/05/ai-pentagon-classified-networks/413268/) 🟢 | **CRITICAL — model layer disintermediated from Palantir at IL6/IL7** |
| **2026-08-27** | **Judge Rita F. Lin (N.D. Cal., 26-cv-01996-RFL) vacates the designation.** 59-page ruling: violated §3252, arbitrary and capricious, First Amendment retaliation, Fifth Amendment due-process failure. Administrative record was a **four-page memo**; the backdoor-access claim was found nonexistent. Microsoft filed an amicus **supporting Anthropic**. Appeal expected | [Court order PDF](https://www.eff.org/files/2026/09/01/anthropic_v_dow_summary_judgment_order_1.pdf) 🟢 · [CNN](https://www.cnn.com/2026/08/27/tech/anthropic-pentagon-supply-chain-risk-unlawful-hnk) 🟢 | Reversal of the reversal |

**The Maven episode is the cleanest natural experiment in this entire file.** A government ordered the model swapped out of Palantir's flagship platform. **The platform stayed; the model was replaced.** Palantir remained prime throughout, was never a party to the litigation, and Anthropic was the party excluded from IL6/IL7. If the substitution thesis were correct, this is where it should have shown up. It did not.

#### FedRAMP / IL status — what is actually verified

| Environment | Level | Status |
|---|---|---|
| Claude via **Amazon Bedrock, AWS GovCloud** | **FedRAMP High + DoD IL4/IL5** | Authorized 🟢 |
| Claude via **AWS Secret Region** | **IL6** | Available per Anthropic 🟢 |
| Claude via **Google Vertex (Assured Workloads)** | FedRAMP High + IL2 | Authorized; IL4/5 on roadmap 🟢 |
| **Claude for Government (C4G) standalone app** | **FedRAMP High** | Authorized **under Palantir's PFCS-SS boundary** 🟢 |
| **Claude for Enterprise** (standard) | not FedRAMP High | "Not suitable for high-security Gov/DoD use" 🟢 |
| **DoD GenAI.mil IL6/IL7 roster** | **excluded** as of 2026-05-01 | No re-admission reported 🟢 |

**Key nuance that cuts against the substitution thesis:** Anthropic never obtained its own independent FedRAMP High ATO for C4G — **it rides on Palantir's boundary.** That is a dependency on Palantir, not a displacement of it.

#### Anthropic revenue — ⚠️ SOURCES CONFLICT BADLY, USE WITH CARE

| Date | Figure | Quality |
|---|---|---|
| End 2024 | ~$1B ARR | 🟡 |
| End 2025 | ~$9B run-rate | 🟡 |
| Feb 2026 | Claude Code **$2.5B+** annualized; >50% enterprise | 🟡 |
| May 2026 | $47B run-rate (Series H PR) | 🟡 |
| Q2 2026 | >$11.5B revenue, ~14× Y/Y; first operating profit ~$559M | 🔴 |
| End Jul 2026 | **$65B annualized run-rate** | 🟡 (Reuters/Bloomberg via secondaries) |

Mix ~70–85% enterprise/API. **Three caveats that matter:** (1) these are **gross billings run-rates**, not audited revenue, and cloud-reseller revenue is booked **gross**, inflating the top line versus net-reporting peers; (2) essentially every figure reaches this file through aggregators citing Reuters/Bloomberg/FT — **the primary pieces were not accessible**; (3) reported confidential S-1, $965B Series H post-money and "$2T IPO valuation" are all 🔴 — **do not cite.**

**Directly relevant to §1.6-F:** Burry's deleted claim cited "$9B to $30B ARR… in months." The $30B figure is 🔴 and sits between two better-sourced datapoints ($9B end-2025, $47B May 2026). It may be roughly right, but he cited it as fact in a market-moving post.

#### The genuinely displacing item

| Date | Item | Value | Tag |
|---|---|---|---|
| **2026-05** | **"Ode with Anthropic"** — $1.5B JV with Blackstone, Hellman & Friedman, Goldman Sachs, plus General Atlantic, Apollo, GIC, Leonard Green, Sequoia. Built on the **Fractional AI** acquisition. ~100 engineers. Targets **mid-market**: community banks ($10–100B assets), regional health systems, mid-sized manufacturers. Claude-first, not Claude-exclusive | $1.5B | **DIRECTLY DISPLACING the FDE/deployment business model — but in a segment Palantir underserves** |

### 2.2 OpenAI

| Date | Item | Value | Source | Tag |
|---|---|---|---|---|
| 2025-01 | **ChatGPT Gov** launched | n/a | 🟡 | ADJACENT |
| **2025-06-16** | **OpenAI for Government** launches with **DoD CDAO OTA, $200M ceiling** (HQ08832590012) | ⚠️ **$200M is a CEILING. HigherGov shows only ~$2.0M obligated** ($1,999,998); end date extended 6/15/26 → 6/15/27 | [OpenAI](https://openai.com/global-affairs/introducing-openai-for-government/) 🟢 · [HigherGov](https://www.highergov.com/contract/HQ08832590012/) 🟢 | ADJACENT — **the headline number is ~100× the money actually obligated** |
| 2025-08 | **GSA OneGov: ChatGPT Enterprise $1/agency for 1 year**. Expires 2026-09-30 | $1/agency | [MeriTalk](https://www.meritalk.com/articles/gsa-onegov-inks-1-deal-for-anthropic-claude-genai-services/) 🟡 | **DISPLACING** at seat layer |
| 2025-10 | **AgentKit** (Agent Builder, Connector Registry, ChatKit, Evals) — no platform surcharge | n/a | 🟡 | **DISPLACING** agent-orchestration layer |
| Q4'24→Q1'26 | **OpenAI forward-deployed-engineering org ~tripled.** Founded start-2025 under Colin Jarvis, 2 engineers → 10+ across 8 cities → hundreds | n/a | 🟡/🔴 | **DIRECTLY DISPLACING the FDE model** |
| **2026-02** | **OpenAI Frontier** — enterprise agent platform / "intelligence layer" over data warehouses, CRM, ticketing. Agent identities, permissions, observability. **Explicitly designed to run rival models (Google, Microsoft, Anthropic).** Early adopters: **HP, Intuit, Oracle, State Farm, Thermo Fisher, Uber**; pilots with BBVA, Cisco, T-Mobile | undisclosed | [OpenAI](https://openai.com/index/introducing-openai-frontier/) 🟢 | **DIRECTLY DISPLACING — the closest thing to an AIP/Ontology competitor from a lab** |
| **2026-05** | **OpenAI Deployment Company ("DeployCo")** — majority OpenAI-owned. **⚠️ $4B vs $10B, sources conflict.** Acquires **Tomoro** (~150 FDEs) and **Northslope — a Palantir Vanguard Elite partner** | $4B or $10B | [the-decoder](https://the-decoder.com/openais-deployco-subsidiary-adopts-palantirs-playbook-building-a-moat-from-workflows-no-lab-can-simulate/) 🟡 | **DIRECTLY DISPLACING — acquiring a Palantir channel partner is the sharpest single data point in this file** |
| 2026-05-01 | OpenAI in the **IL6/IL7 eight** via Azure Government | undisclosed | 🟢 | **DISPLACING** Palantir's classified-conduit role |

**OpenAI enterprise scale — sources cannot be reconciled.** One 🔴 source: ~$5B enterprise ARR mid-2026 (~25% of ~$20B total). Another 🔴: enterprise ~40% of revenue at ~$2B/month (~$25B annualized) as of Feb 2026. **These cannot both be right.** Do not cite either without verification.

**No named case was found of OpenAI displacing Palantir at a specific account.** The closest evidence is structural: hiring FDEs at scale and acquiring a Palantir channel partner.

### 2.3 Hyperscaler / platform substitutes

| Date | Item | Source | Tag |
|---|---|---|---|
| **2025-08-21** | **GSA + Google "Gemini for Government": $0.47 per agency**, 12 months through 2026-09-30. Gemini models, Agentspace, NotebookLM, enterprise search, no-code agent builder. FedRAMP High components | [GSA](https://www.gsa.gov/about-gsa/newsroom/news-releases/gsa-google-announce-gemini-onegov-agreement-08212025) 🟢 | **DISPLACING** at seat layer; ADJACENT to ontology |
| 2025-10-13 | **AWS Bedrock AgentCore GA** — Runtime, Identity, Gateway, Registry. Framework- and model-agnostic | [AWS](https://aws.amazon.com/blogs/aws/introducing-amazon-bedrock-agentcore-securely-deploy-and-operate-ai-agents-at-any-scale/) 🟢 | ADJACENT→DISPLACING at infra layer |
| 2025-11 | **Microsoft Agent 365** (control plane, Entra Agent ID) + **Foundry IQ** | 🟢 | **DISPLACING** governance/orchestration |
| **2026-02** | **Microsoft "Agent Factory"** white paper — unified commercial model across Copilot Studio, Foundry, GitHub Copilot, Fabric. **Work IQ / Fabric IQ / Foundry IQ.** **Fabric IQ is an explicit ontology/semantic-layer play** | [MS white paper](https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/bade/documents/products-and-services/en-us/ai/The-Microsoft-Agent-Factory-white-paper-Feb-2026.pdf) 🟢 | **DIRECTLY DISPLACING — the most credible ontology-layer competitor identified anywhere in this file** |
| 2026-06 | Foundry Toolboxes, Skills, Web IQ, hosted agents, Teams/Copilot publishing **GA** | 🟢 | |
| 2026-05-01 | AWS, Google, Microsoft, Oracle, NVIDIA all cleared for **IL6/IL7** | 🟢 | **DISPLACING** Palantir's classified-hosting intermediary role |

#### Databricks / Snowflake

| Metric | Databricks | Snowflake |
|---|---|---|
| Scale | **>$7B ARR**, ~80% Y/Y (Aug 2026) 🟡 | FY2026 product revenue **$4.47B** (+29%); Q1 FY27 $1.334B (+34%) 🟢 |
| Valuation | ~$190B (Aug 2026, $5B round) 🟡 | ~$114B 🟡 |
| Retention | NRR >140% | NRR ~125–126% |
| Customers | 20,000+; 60%+ of Fortune 500 | ~13,300; 733+ at >$1M |

**No Databricks or Snowflake marketing names Palantir as a displacement target.** What exists is **buyer-side pricing leverage**: procurement-advice sources report Foundry pricing varied **2–3× for comparable mid-size deployments purely on negotiation posture**, and that having a costed Databricks/Snowflake alternative on the table materially reduces Foundry price (one 🔴 source claims renewal fluctuations of 200–300%). Foundry list points cited: ~£66,000 per server core/year. **⚠️ All Foundry pricing figures come from consultancy blogs, not Palantir.**

**Tag: ADJACENT on capability, DISPLACING on price.** Multiple independent analyses — including Palantir-friendly ones — frame Foundry as the *operations layer on top of* a Databricks/Snowflake data estate, not a replacement for it.

### 2.4 AI-native challengers and FDE-style firms

*(the operator's own firm **Elendil Labs** competes in this category — AI implementation consulting. Noted per instruction; not researched. Its existence is his anecdotal ground truth that the category is real and contested.)*

| Firm | Funding | Valuation | Revenue | Note |
|---|---|---|---|---|
| **Distyl AI** | $175M Series B, 2025-09-22 (Lightspeed + Khosla) | **$1.8B** | ~8× growth tracking 2025 | **Founded by ex-Palantir engineers.** OpenAI partner. Explicit thesis: AI-native delivery replaces the traditional services model, priced on outcomes 🟡 |
| **Sierra** (Bret Taylor) | **$950M** (Tiger Global + GV) | ~**$15.8B** | **>$150M ARR** | **40% of Fortune 50.** Named **OpenAI Frontier partner** 🔴 on figures |
| **Cognition** (Devin) | ~$1B in progress | ~$47B 🔴 | Devin $492M → >$900M annualized 🔴 | Coding agents, not FDE |
| **Glean** | $150M Series F | $7.2B 🔴 | ~$300M ARR, +89% Y/Y 🔴 | Permissions-aware knowledge graph + agents. Key risk: Microsoft Copilot bundling |

⚠️ Cognition's $47B, Sierra's $15.8B and Glean's $7.2B all arrive via low-quality aggregators citing Bloomberg. One source referenced "SpaceX's $60 billion acquisition of Cursor" — **almost certainly false; discard.**

#### Defense-tech — where head-to-head competition is real

| Date | Item | Value | Source | Tag |
|---|---|---|---|---|
| 2025-07-21 | Army awards **Anduril $99.6M OTA** to lead NGC2 prototype. **Palantir is a subcontractor**, with Govini, Striveworks, Microsoft | $99.6M | [DefenseScoop](https://defensescoop.com/2025/07/21/anduril-army-next-generation-command-and-control-award/) 🟢 | **Role inversion — Anduril prime, Palantir sub** |
| 2026 | **Anduril 10-year Army enterprise agreement, $20B ceiling** (Lattice) — **2× Palantir's $10B** | $20B ceiling | 🟡 — ⚠️ **could NOT confirm from SAM.gov/FPDS** | **DISPLACING** at enterprise-agreement level |
| 2026-06 | Army picks **Anduril to lead NGC2 common data layer baseline**. Stack = **Lattice + Palantir Foundry** + Raft | undisclosed | [Breaking Defense](https://breakingdefense.com/2026/06/army-picks-anduril-to-lead-next-gen-c2-common-data-layer-baseline/) 🟢 | Palantir **retained but subordinated** |
| 2026 | **NATO eAirC2**: three parallel 9-month contracts to **Anduril, Palantir, Athea SAS**. One winner after evaluation | undisclosed | 🟡 | **HEAD-TO-HEAD** |
| **2026-09-01** | **Army TITAN production: Palantir $127M (prime)**, Anduril $65M. 8 systems / 18 months | $192M | [DefenseScoop](https://defensescoop.com/2026/09/01/army-titan-platform-production-awards-palantir-anduril/) 🟢 | **Palantir WINS** |
| 2025-06→12 | **Scale AI / Meta fallout**: Meta $14.3B for 49%; Google/OpenAI/xAI paused work; ~200 FTE + 500 contractors laid off. Pivoted to government; later won a **$500M CDAO contract** | $500M 🔴 | 🟡 | ADJACENT |
| 2021→2024 | **Vannevar Labs**: revenue $3.5M → **$80M**; DIU production award ~$99M. ⚠️ AFRL StratFi shows a **partial termination for convenience, Apr 2026** | $80M rev | [HigherGov](https://www.highergov.com/contract/FA860425CB008/) 🟢 | ADJACENT |
| — | **Govini** (NGC2 teammate), **Ask Sage** (Army Enterprise LLM Workspace; filed the GAO protest), **Primer AI** (~$237M raised), **Rebellion Defense** (status ambiguous — **UNVERIFIED**), **BigBear.ai** (Q2'26 revenue ~$36.7M — not a threat) | | 🟡/🔴 | ADJACENT |

⚠️ **The Anduril $20B is the most consequential number in this section and it is unconfirmed.** One FPDS-derived analysis puts Anduril's actual lifetime obligations at ~$2.7B with a largest single ceiling of $363M — i.e. **$20B is announced intent, not money on the books. The identical caveat applies to Palantir's $10B Army ceiling.** Ceilings are not revenue.

#### Boutique AI-implementation consultancies — category confirmed, sizing soft

AI consulting (AI as primary scope) **~$14.07B in 2026 → ~$116.63B by 2035, ~26.5% CAGR** 🔴. Rate bands: independents $150–350/hr; boutiques $200–600/hr; Big Four $400–800/hr; MBB $1,000+/hr 🔴. Named firms: Distyl AI, Tribe AI, **Fractional AI (acquired by Anthropic/Ode)**, **Tomoro + Northslope (acquired by OpenAI)**, Caylent, Slalom, Turing.

**The datum that cuts both ways:** ~48% of enterprise AI projects reach production and **>80% fail to deliver promised business value** 🔴. That is simultaneously the bear case for the challengers and the bull case for Palantir's high-touch model.

#### Big SIs

**Accenture** (🟢 from its own 360° Value Report): FY2025 revenue $69.67B (+7%); **Advanced AI revenue $2.7B**, **$5.9B new AI bookings**; ~$11.5B cumulative AI bookings since 2023 across ~11,000 projects; **77,000 AI/data professionals**. **Deloitte**: FY2025 revenue $70.5B; **global alliance with Anthropic** 🔴. **McKinsey/QuantumBlack**: ~40% of projects AI-related; no revenue disclosed 🔴.

**Tag: ADJACENT but converging.** The SIs are simultaneously *partners* of Anthropic and OpenAI (named in both labs' vertical launches) and competitors for the implementation budget Palantir's FDEs capture.

### 2.5 Counter-evidence — Palantir's own numbers

*(Q2 2026 detail and the acceleration table are in §4.6 from primary filings. This adds the metrics Palantir reports outside the 10-Q.)*

| Quarter | Revenue | Y/Y | US Comm | Y/Y | Rule of 40 | **NDR** | Customers |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q1 2025 | $883.9M | +39% | $255M | +71% | 83% | n/d | +39% |
| Q2 2025 | $1.004B | +48% | $306M | +93% | — | n/d | +43% |
| Q3 2025 | $1.181B | +63% | $397M | +121% | 114% | n/d | 911 (+45%) |
| Q4 2025 | $1.407B | +70% | $507M | +137% | — | ~139%* | +34% |
| Q1 2026 | $1.633B | +85% | — | +133% | 145% | **150%** | 1,007 (+31%) |
| **Q2 2026** | **$1.935B** | **+93%** | **$764M** | **+149%** | **155%** | **157%** | **1,049 (+24%)** |

\*derived from Q1'26's "+1,100 bps" — not a reported figure.

**Net dollar retention rose 139% → 150% → 157% across three quarters.** Additional Q2 2026 metrics from the [Business Update deck](https://investors.palantir.com/files/Palantir%20-%20Q2%202026%20Business%20Update.pdf) 🟢: **total RDV $13.1B, +83% Y/Y**; RPO $4.9B (+103%); TTM US Commercial TCV $5.964B (+117%); **12th consecutive quarter of Rule of 40 expansion**; AIP Boot Camps cited at ~75% conversion.

**Guidance ratchet through 2026** — the single cleanest refutation of a deceleration thesis:

| Guidance set at | FY2026 revenue guide | Implied Y/Y |
|---|---|---|
| Q4'25 report (Feb 2026) | $7.182–7.198B | +61% |
| Q1'26 report (May 2026) | $7.650–7.662B | +71% |
| **Q2'26 report (Aug 2026)** | **$8.150–8.158B** | **+82%** |

**Expansion vs. new logos:** revenue +93% Y/Y against customers +24% Y/Y. **Growth is overwhelmingly expansion inside existing accounts**, corroborating the 10-Q's "$428M of the $437M government increase came from existing customers" (§4.6).

⚠️ **Disclosure gaps analysts flag:** Palantir does not break out US Commercial revenue by new vs. existing customer, active-user penetration, production workflow counts, ROI distribution, or **contract-length mix** — the last making revenue durability hard to model if AI spend softens.

#### Named wins and expansions, 2025–2026

| Date | Item | Value | Source |
|---|---|---|---|
| 2025-05-23 | **Maven Smart System ceiling raised** $480M → **~$1.3B through 2029** | $1.3B | [DefenseScoop](https://defensescoop.com/2025/05/23/dod-palantir-maven-smart-system-contract-increase/) 🟢 |
| 2025-05-28 | **Fannie Mae** AI Crime Detection Unit — fraud found in ~10 seconds in a boot camp on real loan files | undisclosed | [Fannie Mae](https://www.fanniemae.com/newsroom/fannie-mae-news/fannie-mae-launches-ai-fraud-detection-technology-partnership-palantir) 🟢 | 
| **2025-07-31** | **US Army Enterprise Agreement, up to $10B / 10 yrs**, consolidating **75 contracts**. First of its kind | $10B ceiling | [SAM.gov](https://sam.gov/workspace/contract/opp/75d217c184194d83a0c0ec868c182c73/view) 🟢 |
| 2025-12 | Army extends **Vantage** 4 years, $400.7M (ceiling ~$618.9M) | $400.7M | 🟡 |
| **2026-03/04** | **Maven designated a Program of Record.** **20,000+ active users, 150+ data sources; 1,000 targets processed in 24 hrs** during Operation Epic Fury | — | [DefenseScoop](https://defensescoop.com/2026/04/03/palantir-maven-feinberg-directive/) 🟢 |
| 2026-05-28 | DoD FY27 budget seeks **>$1.5B to expand MSS** across the Joint Force | >$1.5B | [DefenseScoop](https://defensescoop.com/2026/05/28/dod-fy27-budget-cjadc2-maven-smart-system-palantir/) 🟢 |
| **2026-06-29** | **Palantir + NVIDIA Sovereign AI OS** — Nemotron open-weight models on Blackwell Ultra inside AIP/Ontology/Foundry/Apollo, air-gapped. **Customers own the trained weights.** Follows NSPM-11 directing the national-security enterprise toward open-source AI and away from vendor lock-in | undisclosed | [NVIDIA](https://blogs.nvidia.com/blog/palantir-secure-ai-us-agencies-nemotron-open-models/) 🟢 |
| 2026-08-13 | **Feinberg "Funding Palantir" memo**: up to **$243.9M through Mar 2027**. Names Maven, Gotham, service EAs, **Warp Speed**, **ShipOS**. Criticised for lack of program detail | $243.9M | [DefenseScoop](https://defensescoop.com/2026/08/13/feinberg-funding-palantir-memo-pentagon-bond-program/) 🟢 |
| 2026-09-01 | **Army TITAN production, Palantir $127M prime** | $127M | 🟢 |

⚠️ A widely-circulated Q1 2026 deal list (DHS $1B, Airbus ~$1B, HD Hyundai, Stellantis, Bain, GE Aerospace, LG CNS) comes from **a Palantir fan newsletter** 🔴. **Verify individually before citing.** Separately: **no evidence of any Palantir–Nebius relationship was found** — treat that premise as unsubstantiated.

**Palantir's counter-move, in Karp's own strategic framing (Jul 2026):** the moat is moving **beyond owning a model to owning the orchestration layer**. Palantir's **Evolve** routes workloads across models by cost/performance/security; as open-weight models close the gap, value accrues to governance, security, interoperability and switchability. He explicitly names OpenAI, Anthropic and NVIDIA Nemotron as **interchangeable inputs**. ([Benzinga](https://www.benzinga.com/markets/tech/26/07/60266003/palantir-thinks-ais-competitive-moat-is-moving-beyond-openai-and-anthropic) 🟡). This is the same claim the 10-K makes architecturally (§4.2) and the Maven episode empirically supports.

### 2.6 Churn and replacement — the bear side, and what is actually confirmed

#### Confirmed losses

| Date | Item | Outcome | Source |
|---|---|---|---|
| 2025 | **UK MHCLG replaces Foundry** for Homes for Ukraine with an **in-house UK-built platform**. Palantir gave 6 months free, then ~£10m in contracts; NAO flagged this as the driver. MHCLG claims "millions" saved annually | **REPLACED — in-house won** | [BBC](https://www.bbc.com/news/articles/c2l2j1lxdk5o) 🟢 |
| **2026-03-26** | **NYC Health + Hospitals will not renew**; moving in-house. Scope was revenue-cycle optimization only | **NOT RENEWED** | [Guardian](https://www.theguardian.com/technology/2026/mar/26/new-york-hospitals-palantir-ai) 🟢 |
| 2026-06-16 | **France DGSI** replaces Palantir tools with domestic **ChapsVision** | **REPLACED — domestic vendor** | Bloomberg via 🟡 |
| 2026 | **Spain** halts future Palantir procurements; **Germany** moving away on digital-sovereignty grounds | Procurement freeze | [POLITICO EU](https://www.politico.eu/newsletter/forecast/europe-looks-to-kick-its-palantir-habit/) 🟡 |
| 2026 | **Met Police**: Mayor Khan / MOPAC **blocks a £50m deal** — value-for-money not demonstrated, ethics concerns | **BLOCKED** | [BBC](https://www.bbc.com/news/articles/c75ylvzyy6xo) 🟢 |
| 2026 | **Greater Manchester ICB** declines FDP; claims its in-house ADSP **already exceeds FDP capability by several years** | In-house preferred | [WIRED](https://www.wired.com/story/the-single-english-county-saying-no-to-palantir/) 🟢 |

#### NHS Federated Data Platform — the largest single at-risk contract

Signed Nov 2023, ~**£330m** (up to £480m with extensions). **Break clause: February/spring 2027.** ~£210m already spent.
- **NHS England retracted its proof of impact** — revised methodology admits the 110,000-extra-operations and 15%-discharge-delay claims are **not proven causal** 🟡
- **Two** parliamentary committees have urged triggering the break clause; Health & Social Care asked DHSC for a replacement-readiness plan by **March 2027**
- ~200 trusts signed up; roughly half live; **only ~a quarter report tangible benefits** 🔴
- NHS gains **no IP**; ~10% of contract detail withheld; BMA opposed; 47,000+ patients demanded withdrawal
- **Counter:** former NHS data chief Tom Bartlett — replacing FDP in nine months is "very unrealistic"; **no credible British alternative is ready**; a home-grown substitute possibly not until 2030. Ministers have **not committed** to the break clause, and on **2026-09-02 NHS England refused a formal review**
- Sources: [Computer Weekly](https://www.computerweekly.com/news/366645814/MPs-call-on-NHS-to-scrap-Palantir-and-its-Federated-Data-Platform) 🟡 · [Guardian](https://www.theguardian.com/technology/2026/apr/16/labour-and-lib-dem-mps-demand-shameful-palantir-nhs-contract-be-scrapped) 🟢

#### ⚠️ THE PATTERN — the most important observation in Section 2

**Every confirmed Palantir loss is (a) public sector, (b) driven by politics, sovereignty or ethics rather than a competitor winning a technical bake-off, and (c) in a narrow-scope deployment** (refugee housing, revenue-cycle optimization, single-agency tooling).

**Zero confirmed cases were found of a large commercial customer replacing Palantir with a foundation-model stack, an in-house LLM build, or Databricks/Snowflake.** This was searched for directly and hard.

That absence is genuine evidence, but it must be read with its limits: commercial churn is not disclosed, and at 157% NDR any churn that exists is being masked by expansion. **The honest statement is: the moat-erosion thesis has not yet produced a single named commercial casualty — which is either because it is wrong, or because it is early.** Note that Burry's own strongest moat example (NYPD) and the confirmed losses above are all in the same category: government, narrow scope, politically motivated.

### 2.7 The bear case as argued by analysts in 2026

| Source | Argument |
|---|---|
| **HSBC** — the most on-point downgrade | **Buy → Hold; PT $205 → $151.** Explicit thesis: **Palantir's moat — embedding engineers inside customers — is no longer unique.** OpenAI and Anthropic now deploy FDEs and enterprise tooling; agentic frameworks and **MCP servers lower entry barriers**. Notes "**some of Anthropic's recent revenue growth may partially come at Palantir's expense.**" ⚠️ reached only via a 🔴 relay — **the primary HSBC note should be obtained before this is cited** |
| **Jefferies "AI Risk Basket"** | Platform commoditization, fee pressure, lower switching costs. Palantir named at low-to-moderate risk 🟡 |
| **Two-tier moat thesis** | Government/Gotham moat **wide and durable (10–15yr lock-in)**; commercial moat **real but eroding on a 3–5 year horizon** 🔴 |
| **Convergence thesis** | **Microsoft Fabric IQ** expanding ontology capability; RDF/OWL standards enable portability. Switching costs wide but not durable — **risk lands on new customer acquisition, not existing deployments.** Watch the US commercial growth rate 🔴 |
| **Valuation-only bear** | Bear $105 vs bull $270. Stock fell **48% peak-to-trough** in the trailing year; June 2026 close $107.27. **Explicitly concedes: 157% NDR means the debate is valuation, not product viability — "software works and customers renew"** 🔴 |
| **Renewal-pricing risk** | First major AIP renewals occurring 2025–2026. **Renewal pricing data will be the tell** 🔴 |

**Bull rebuttals:** Baird — as models commoditize and become interchangeable, the Ontology layer becomes *more* valuable, not less 🔴. Computer Weekly (hostile framing, bullish conclusion) — individual components are commodity, but **no competitor matches Palantir's full stack**: ingestion + semantic modeling + rules + security + operational apps + multi-cloud; migration risk remains substantial 🟡.

**Cross-cutting conflict worth flagging:** enterprise AI vendor-share data is a mess. Ramp/Cledara-derived data says Anthropic took ~70–73% of head-to-head first-time enterprise wins; other reporting says OpenAI regained ground by July (Anthropic ~44% vs OpenAI ~40%); a third says enterprises **switch providers rapidly on each model release**. All 🔴/🟡. **That last finding is the one most relevant to Palantir**: if model-layer relationships are *not* sticky, that is evidence for the orchestration-moat thesis, not against it — and it also undercuts the Ramp figure Burry cited in his deleted post.


---

## 3. Today's move (2026-09-02 / 09-03)

**Verdict on the question asked: SECTOR-specific, not market-wide and not primarily name-specific.** PLTR fell −5.81% on 2026-09-02 on a day when the S&P 500 and Nasdaq both closed **up**. It was not a broad selloff — it was a rotation out of high-multiple enterprise software into semis/AI hardware, in which PLTR was only the 5th-worst S&P performer.

### 3.1 The tape, 2026-09-02

| Ticker | 9/1 close | 9/2 close | % chg |
|---|---:|---:|---:|
| **PLTR** | 179.92 | **169.46** | **−5.81%** |
| SPY | 761.78 | 765.16 | **+0.44%** |
| QQQ | 707.64 | 709.24 | **+0.23%** |
| **IGV (software ETF)** | 106.18 | 103.42 | **−2.60%** |
| ITA (defense ETF) | — | — | ≈−0.7% (intraday) |
| NVDA | 217.44 | 224.41 | +3.21% |
| ORCL | 141.32 | 145.75 | +3.13% |
| APP | 311.74 | 319.05 | +2.34% |
| GOOGL | 335.02 | 337.12 | +0.63% |
| MSFT | 501.02 | 496.82 | −0.84% |
| AVGO | 369.68 | 367.24 | −0.66% |
| AMD | 459.61 | 457.06 | −0.55% |
| CRWV | 81.85 | 80.93 | −1.12% |
| NOW | 142.90 | 136.72 | −4.32% |
| SNOW | 319.80 | 305.84 | −4.37% |
| CRWD | 215.07 | 203.42 | −5.42% |
| DDOG | 223.84 | 209.23 | −6.53% |
| **PANW** | 362.09 | 328.48 | **−9.28%** |
| **MDB** | 434.21 | 375.40 | **−13.55%** |

PLTR open $176.99 (gapped down −1.6%), range $165.71–$177.55, volume ≈39.6M vs ≈41M 20-day average. Software (IGV −2.6%) massively underperformed defense (ITA ≈−0.7%) and semis (NVDA +3.2%) — **and PLTR traded with the software basket, not the defense basket, on a day it won a defense contract.** That single fact is the cleanest read on what the market currently thinks PLTR is.

Prior session 9/1: PLTR −3.47% vs QQQ −1.27%, SPY −0.69% (that day *was* broad risk-off: US–Iran escalation, Brent >$91). **Two-day drawdown 8/31 close $186.38 → 9/2 $169.46 = −9.08%.**

### 3.2 Candidate catalysts, dated

| Date | Item | Read |
|---|---|---|
| 2026-09-02 | **Google launches "Fairwind Program" + Gemini 3.8 Flash Cyber**, a limited-access cyber-defense program aimed explicitly at government agencies, national cyber authorities and critical-infrastructure operators — Palantir's core market | **Strongest name-specific candidate.** Directly moat-relevant; see §2 |
| 2026-09-02 | Enterprise-software de-rating / rotation into semis. PANW beat on both lines and still fell 9.3% on margin compression; read across the whole group | **Dominant term.** Explains PANW/MDB/DDOG, which Google news cannot |
| 2026-09-01/02 | Bond rout: 10Y UST ≈4.8% (highest since late 2023), 30Y ≈5.3%, JGB 10Y 3% (first since 1996), gilts 5.27% | Long-duration multiple compression; PLTR is the most duration-sensitive cohort |
| Aug 2026 | PLTR ≈+50% in August; ~154× trailing P/E, ~50× forward sales | Profit-taking after a parabolic run |
| 2026-09-01/02 | **US Army TITAN production award** (8 systems: 4 Advanced + 4 Basic). Reported at $127M by one outlet; **Palantir disclosed no dollar value** | Positive news that *failed to hold* — notable |
| 2026-08-20 | **Karp sold 492,348 Class A shares (~$86.06M, avg ~$174.79)** under a Rule 10b5-1 plan — *verified from EDGAR Form 4* (below); Director Alexander Moore ~16,000 sh (~$2.8M) Aug 17; CAO Buckley 3,305 sh Aug 20-21. Forms 4 filed **Aug 24** | Background, **not** a Sep 2 catalyst |
| ~2026-08-31 | ARK/Cathie Wood trimmed ~$26M | Background |

Sources: Google — https://blog.google/innovation-and-ai/technology/safety-security/fairwind-program · https://venturebeat.com/security/googles-gemini-3-8-flash-is-built-for-agents-while-its-cyber-twin-hunts-vulnerabilities · attribution of the selloff to Fairwind: https://m.investing.com/news/stock-market-news/palantir-stock-tumbles-as-google-encroaches-on-defense-ai-market-4886537 · sector framing: https://247wallst.com/investing/2026/09/02/palantir-falls-7-despite-army-titan-production-award-salesforce-slips · https://www.barrons.com/articles/palantir-stock-technology-software-a0c98d84 (paywalled) · rates: https://www.fxstreet.com/analysis/oil-and-bonds-front-and-centre-202609020705 · TITAN: https://tradersunion.com/news/stocks/show/3191854-palantir-slides-below-180

### 3.3 Ruled out

- **No PLTR-specific downgrade or price-target cut** dated Sep 1–3. Most recent action found is Baird **reiterating** Outperform/$200 on Aug 31. August analyst flow was uniformly *upward*: UBS→$220, Citi $245, Mizuho $215, Truist $223, Piper $230.
- **No 8-K, no short-seller report, no lockup expiry, no index change, no executive departure** in the window. (An online claim that PLTR was announced as joining the S&P 500 on Sept 23 is false — PLTR has been in the index since Sept 2024. Discard.)

**Karp insider sale — verified from the primary filing.** Form 4, accession 0001823951-26-000009, filed 2026-08-24 (https://www.sec.gov/Archives/edgar/data/1321655/000182395126000009/wk-form4_1787616121.xml). Footnote F1:

> "The Reporting Person acquired rights to **975,000 shares of Class B Common Stock upon incremental vesting of previously granted restricted stock units ('RSUs') on August 20, 2026**, converted 402,348 shares of the Class B Common Sto[ck]..."

Transactions all dated 2026-08-20: conversions of 402,348 + 90,000 = **492,348** Class B→Class A, followed by sales of exactly 492,348 shares in tranches at $172.65 / $173.78–173.85 / $174.73–174.85 / $175.42–175.48 / $176.30–176.31. Sum verified to the share. The CAO's Form 4 (0001705189-26-000015) shows Jeffrey Buckley selling 3,305 shares Aug 20–21, footnoted as "an automatic sale of shares to cover required tax withholding obligations in connection with the vesting of restricted stock units." Both under Rule 10b5-1 plans. **Sales occurred 13 days before the 9/2 drop and were disclosed 9 days before it — not a catalyst, but relevant to §1.7: 975,000 shares vested to the CEO alone in a single August day.**

**Primary-source confirmation (EDGAR, retrieved 2026-09-03).** Palantir's complete filing record for the window contains **no 8-K** — the most recent 8-K is 2026-08-03 (Q2 earnings). The only PLTR filing dated 2026-09-01 is a **Form 144** (accession 0001950047-26-008932) by officer Lauren Stat: a proposed 10b5-1 sale with `aggregateMarketValue` of **$250,121.96**. That is immaterial and can be discarded as a catalyst. This independently corroborates the "no company-specific disclosure" reading and rules out a disclosure-driven explanation on primary evidence rather than news search.

### 3.4 Two-week context

The drawdown is from a very recent local high, not a slide. PLTR chopped $171–180 through Aug 25, ripped Aug 26–27 (+3.0%, +4.8%), peaked at a **$186.38 close on 8/31**, then −3.47% and −5.81%. The August backdrop was overwhelmingly bullish on fundamentals (Q2 revenue +93%, US commercial +149%, Rule of 40 = 155, FY26 guide raised). **The bear case in August was purely valuation** — which is exactly what the existing Clarion thesis says, and is a point in that thesis's favour even as §4.6 undercuts its deceleration premise.

**Conflict to note:** Barron's and 24/7 Wall St both report there was *no* meaningful company-specific news; Investing.com attributes the move directly to Google Fairwind. Both dated Sep 2. Best reconciliation: the sector move is the dominant term, and Fairwind is why PLTR sat in the worse half of the software group rather than the better half.

---

## 4. Moat analysis raw material — PLTR's own filings

Sources: **10-K FY2025**, filed 2026-02-17, accession 0001321655-26-000011 (https://www.sec.gov/Archives/edgar/data/1321655/000132165526000011/pltr-20251231.htm); **10-Q Q2 2026**, filed 2026-08-04, accession 0001321655-26-000041 (https://www.sec.gov/Archives/edgar/data/1321655/000132165526000041/pltr-20260630.htm); **8-K/EX-99.1 Q2 2026 press release**, filed 2026-08-03, accession 0001321655-26-000039.

### 4.1 How Palantir describes its competition — verbatim

**10-K FY2025, Item 1 (Business) — "Competition":**

> "**We are fundamentally competing with the internal software development efforts of our potential customers.** Organizations frequently attempt to build their own data platforms before turning to buy ours. In trying to build something on their own, they generally rely on a patchwork of custom solutions, outside consultants, IT services companies, packaged enterprise and open source software, and significant internal IT resources. In addition, **our competitors include large enterprise software companies, government contractors, and system integrators.** We also face competition from emerging companies as well as established companies that have entered, and may continue to enter, this market. The principal competitive factors in the markets in which we operate include: • platform capabilities and product functionality; • data security and privacy; • ease and speed of adoption, use, and deployment; • product innovation; • pricing and cost structures; • customer experience, including support; and • brand awareness and reputation."

> "While we believe we generally compete favorably with our competitors, as well as with software developed by customers internally, based on these competitive factors, some of our competitors have greater name recognition, longer operating histories, and larger customer bases; larger sales and marketing budgets and resources...; substantially greater financial, technical, and other resources..."

**Named competitor *types*, exhaustively, as Palantir states them:** (1) customers' own internal software development efforts — listed **first and as the fundamental competitor**; (2) large enterprise software companies; (3) government contractors; (4) system integrators; (5) emerging companies; (6) established companies newly entering the market.

**Note for the moat thesis:** Palantir does **not** name any specific competitor anywhere in the 10-K. Verified by exhaustive string search of the full FY2025 10-K text (Clarion, 2026-09-03):

| Name | Occurrences in FY2025 10-K | Context |
|---|---:|---|
| Anthropic | **0** | — |
| OpenAI | **0** | — |
| Google | **0** | — |
| Databricks / Snowflake / Oracle / NVIDIA | **0** each | — |
| Anduril / Booz [Allen] / Accenture | **0** each | — |
| Microsoft | 4 | **Supplier only** — "We rely on the technology, infrastructure, and software applications... of certain third parties, such as AWS and Microsoft Azure, in order to host or operate... key technology platform features" |
| Amazon | 1 | **Supplier only** — "We depend on computing infrastructure operated by Amazon Web Services ('AWS'), Microsoft, and other third parties" |

The only large tech companies Palantir names in its 10-K appear as **infrastructure dependencies and risk factors, not as competitors.** The "in-house build" framing is the one Palantir itself treats as primary — which is precisely the channel through which an enterprise adopting a cheap, capable foundation model would attack. Note this is a boilerplate-drafting convention as much as a substantive statement; most software 10-Ks avoid naming competitors. It is evidence of what Palantir is willing to say on the record, not proof of what it believes.

**10-K FY2025, Item 1A (Risk Factors) — "We face intense competition in our markets, and we may lack sufficient financial or other resources to maintain or improve our competitive position":**

> "The markets for our platforms are very competitive, and we expect such competition to continue or increase in the future. A significant number of companies are developing products that currently, or in the future may, compete with some or all aspects of our proprietary platforms. **We may not be successful in convincing the management teams of our potential customers to deploy our platforms in lieu of existing software solutions or in-house software development projects often favored by internal IT departments or other competitive products and services.**"

> "In addition, some of our larger competitors have substantially broader and more diverse product and service offerings and may be able to leverage their relationships with distribution partners and customers based on other products or incorporate functionality into existing products to gain business in a manner that discourages customers from purchasing our platforms, **including by selling at zero or negative margins, product bundling, or offering closed technology platforms.** Potential customers may also prefer to purchase from their existing provider rather than a new provider regardless of platform performance or features."

> "In addition, **new, innovative start-up companies and larger companies that are making significant investments in research and development may introduce products that have greater performance or functionality, are easier to implement or use, incorporate technological advances that we have not yet developed, or implemented or may invent similar or superior platforms and technologies that compete with our platforms, such as platforms, products, or services that incorporate AI.**"

*(That last clause is the closest Palantir comes in its own filings to conceding the exact risk the operator is testing. It is generic risk-factor boilerplate, but it is in the document.)*

**10-K FY2025, Item 1A — public-sector competition:**

> "**We are experiencing increased competition** while, at the same time, many of our customers are facing budget pressures, cutting costs, identifying more affordable solutions, **performing certain work internally rather than hiring contractors**, and reducing product development cycles."

> "• increased competition from larger competitors, such as defense contractors, system integrators, or large software and service companies that traditionally target large enterprises..."

> "A substantial portion of our business is awarded through competitive bidding. Even if we are successful in obtaining an award, we may encounter bid protests from unsuccessful bidders... governments and agencies increasingly have relied on competitive contract award types, including IDIQ and other multi-award contracts, which have the potential to create pricing pressure and to increase our costs."

### 4.2 Switching costs / stickiness — how Palantir frames its own barriers

**10-K FY2025, Item 1 — "Customer Acquisition":**

> "Our customer acquisition strategy generally targets large-scale, hard-to-execute opportunities at large government and commercial institutions. **The high installation costs, high failure risks, complexity of data environments, and the long sales cycles associated with these opportunities raise the barriers to entry for competition. The larger, more complex, and more technologically demanding the problem, the more likely we are to succeed.**"

**10-K FY2025, Item 7 (MD&A) — contract duration:**

> "As of December 31, 2025, we expect to generate revenue from contracts closed during each of the three months and year ended December 31, 2025 for **an additional four years, on a dollar-weighted average contract duration basis.**"

**Structural note — the Ontology as the claimed moat, and the model-agnosticism that complicates the competitive read.** 10-K Item 1:

> "AIP is our generative artificial intelligence ('AI') platform, which **provides secure connectivity to third-party-provided large language models ('LLMs')**, a development toolchain for building AI-powered agents and automations, an array of AI-enabled end user applications, a broad evaluations framework for governing AI workflows in production, and more."

> "AIP... provides **unified access to open-source, self-hosted, and commercially available LLMs** that can transform structured and unstructured data into LLM-understandable objects and can turn organizations' actions and processes into tools for humans and LLM-driven agents... **with wide-spectrum security and audit controls, which allow for granular control over model usage** and integrated human review checkpoints throughout the workflows."

> "The Ontology has continuously evolved over time, **serving as the heart of our platforms** by activating data and analytics inside operations, enabling real-time connectivity between data, analytics, and operational teams, as well as AI."

**Why this matters to the moat question:** Palantir's own architectural description positions foundation-model providers as **interchangeable suppliers plugged into AIP**, with the Ontology (the customer-specific semantic/permission model of their operations) as the durable layer. If that description is accurate, Anthropic and OpenAI are inputs whose commoditization *helps* Palantir's margins. If it is marketing, they are substitutes. **This is the single analytic fork on which the entire moat question turns** and the filings alone cannot settle it — it is an empirical question about customer behavior, addressed in §2.

### 4.3 Government contract termination-for-convenience — verbatim

**10-K FY2025, Item 1A — "Many of our customer contracts may be terminated by the customer at any time for convenience...":**

> "**Many of our contracts, including our government contracts, contain termination for convenience provisions.** Customers that terminate such contracts may also be entitled to a pro rata refund of the amount of the customer deposit for the period of time remaining in the contract term after the applicable termination notice period expires. Government contracts often contain provisions and are subject to laws and regulations that provide government customers with additional rights and remedies not typically found in commercial contracts. These rights and remedies allow government customers, among other things, to:
> • **terminate existing contracts for convenience with short notice;**
> • reduce orders under or otherwise modify contracts;
> • for contracts subject to the Truth in Negotiations Act, reduce the contract price or cost...;
> • ...(i) demand a refund, make a forward price adjustment, or terminate a contract for default if a contractor provided inaccurate or incomplete data during the contract negotiation process...;
> • **cancel multi-year contracts and related orders if funds for contract performance for any subsequent year become unavailable;**
> • decline to exercise an option to renew a multi-year contract or issue task orders in connection with indefinite delivery/indefinite quantity ('IDIQ') contracts;
> • **claim rights in solutions, systems, or technology produced by us, appropriate such work-product for their continued use without continuing to contract for our services, and disclose such work-product to third parties, including other government agencies and our competitors, which could harm our competitive position;**
> • prohibit future procurement awards with a particular agency due to a finding of organizational conflicts of interest..."

*The bolded government-rights clause is the most moat-relevant sentence in the entire 10-K: the US government reserves the right to take Palantir's work product, keep using it without paying, and hand it to Palantir's competitors.*

**10-K FY2025, Note 3 (Contract Liabilities and RPO):**

> "The Company's arrangements with its customers often have terms that span over multiple years. However, **the Company allows many of its customers to terminate contracts for convenience prior to the end of the stated term with less than twelve months' notice.**"

**10-K FY2025, Note 2 (Revenue Recognition):**

> "Many of the Company's arrangements include terms that allow the customer to terminate the contract for convenience and receive a pro-rata refund of the amount of the customer deposit for the period of time remaining in the contract term after the applicable termination notice period expires. In these arrangements, **the Company concluded there are no enforceable rights and obligations after such notice period** and therefore the consideration received or due from the customer that is subject to termination for convenience is recorded as customer deposits."

### 4.4 Revenue concentration

**10-K FY2025, Item 1A:**

> "**Our top three customers together accounted for 16% and 17% of our revenue for the years ended December 31, 2025 and 2024, respectively.** Our top three customers by revenue for the year ended December 31, 2025, have been with us for an average of **ten years** as of December 31, 2025. Certain of our customers, including customers that represent a significant portion of our business, have in the past reduced, and others may choose in the future to reduce, their spend with us..."

**10-K FY2025, Item 1 and Item 7 — top-twenty customers:**

> "The average revenue for our **top twenty customers** during the trailing twelve months ended December 31, 2025 was **$93.9 million**, and is up from 2024, when the average revenue from our top twenty customers during the trailing twelve months ended December 31, 2024 was **$64.6 million**, demonstrating our expanding relationships with existing customers." *(Item 7 restates the growth rate: "**which grew 45%**".)*

**10-Q Q2 2026, MD&A — updated:**

> "Our average revenue for the **top twenty customers** during the trailing twelve months ended June 30, 2026 was **$124 million, which grew 67%** from an average of $75 million in revenue from the top twenty customers during the trailing twelve months ended June 30, 2025, demonstrating our expanding relationships with existing customers."

**Concentration math (derived):** top-20 × $93.9M avg = **$1.878B ≈ 41.7%** of FY2025 revenue of $4.50B. Palantir does **not** disclose a "top 20 as % of revenue" figure directly — only the average and the top-three percentage. The 41.7% is Clarion's arithmetic on disclosed inputs, not a company-reported number. *(TTM-through-Q2-2026: 20 × $124M = $2.48B on TTM revenue of ~$6.18B ≈ 40.1%.)*

**Customer counts:** 954 at 12/31/2025 (from 711 at 12/31/2024) — 10-K Item 7. **1,049 at 6/30/2026 vs 849 at 6/30/2025** — 10-Q Q2 2026 MD&A. Note Palantir's definition inflates counts: "each such division, unit, or subsidiary agency that enters into a separate contract with us and is invoiced as a separate entity is treated as a separate customer."

### 4.5 Remaining deal value (RDV) and remaining performance obligations (RPO) — with definitions

These are **different numbers measuring different things** and are routinely conflated in coverage. Both definitions verbatim:

**RDV — 10-K FY2025, Item 7 (MD&A), "Total Remaining Deal Value":**

> "Total remaining deal value is the total remaining value, as of the end of the reporting period, of contracts that have been entered into with, or awarded by, our customers. **Total remaining deal value presumes the exercise of all contract options available to our customers and no termination of contracts.** However, many of our contracts are subject to termination provisions, including for convenience, and there can be no guarantee that contracts are not terminated or that contract options will be exercised. Further, total remaining deal value may exclude all or some portion of the value of certain commercial contracts as a result of our ongoing assessments of customers' financial condition..."

> "As of December 31, 2025, the total remaining deal value of the contracts, as defined above, was **$11.2 billion, up 105%** from December 31, 2024, when our total remaining deal value of such contracts was $5.4 billion. Of our total remaining deal value, as of December 31, 2025, the total remaining deal value of the contracts that we entered into with **commercial** customers... was **$6.8 billion, up 117%**... the total remaining deal value of the contracts that we had been awarded by **government** agencies... was **$4.4 billion, up 90%**... When calculating the total remaining deal value of government contracts, **we do not include government contracts known as IDIQ contracts, totaling $12.3 billion, as of December 31, 2025, that we have also been awarded, but where the funding of such contracts has not yet been determined or guaranteed.**"

**RPO — 10-K FY2025, Note 3:**

> "**Revenue allocated to remaining performance obligations represents noncancelable contracted revenue that has not yet been recognized**, which includes deferred revenue and, in certain instances, amounts that will be invoiced. The Company has elected the practical expedient allowing the Company to not disclose remaining performance obligations for contracts with original terms of twelve months or less. **Cancelable contracted revenue, which includes customer deposits, is not considered a remaining performance obligation.** The Company's remaining performance obligations were **$4.1 billion as of December 31, 2025**, of which the Company expects to recognize approximately 38% as revenue over the next 12 months, 36% as revenue over the subsequent 13 to 36 months..."

**RPO — 10-Q Q2 2026, Note 3:**

> "The Company's remaining performance obligations were **$4.9 billion as of June 30, 2026**, of which the Company expects to recognize approximately 43% as revenue over the next 12 months, 36% as revenue over the subsequent 13 to 36 months, and the remainder thereafter."

**The gap is the analytically important part.** At 12/31/2025: RDV $11.2B vs RPO $4.1B. **$7.1B — 63% of headline RDV — is cancelable and/or unexercised-option value that does not meet the ASC 606 definition of a performance obligation.** Add the $12.3B of unfunded IDIQ awards that Palantir excludes from RDV entirely and the bull-case "$23.5B backlog" framing is ~17% ASC-606-noncancelable. For a moat argument, this cuts directly: contractual lock-in as measured by the accounting standard is roughly **0.66× TTM revenue**, not multiple years.

**Contract liabilities:** $812.3M at 12/31/2025 (from $566.4M); **$1.1 billion at 6/30/2026** (10-Q Note 3).

### 4.6 Counter-evidence from the filings — customers are deepening, sharply

This is the strongest evidence *against* the weak-moat hypothesis and it comes from audited/reviewed filings, not IR spin.

**10-Q Q2 2026, MD&A — Revenue:**

> "Revenue: **Government $990,032 $552,983 $437,049 79%**... **Commercial 945,432 450,714 494,718 110%**... **Total revenue $1,935,464 $1,003,697 $931,767 93%**"

> "Revenue from government customers increased by $437 million, or 79%, for the three months ended June 30, 2026... **Of the increase, $428 million was from government customers existing as of December 31, 2025.**"

> "Revenue from U.S. commercial customers was $1.4 billion for the six months ended June 30, 2026 compared to $0.6 billion for the same period in 2025, **a 142% increase**." *(Q2 standalone: "a 149% increase.")*

> "Generally, **increases in revenue from our existing customers are related to increased adoption of our products and services within their organizations.**"

**$428M of the $437M government revenue increase — 98% — came from customers Palantir already had.** That is expansion inside the installed base, which is the observable signature of high switching costs. (H1: $795M of $808M, 98%.)

**8-K EX-99.1, Q2 2026 press release, 2026-08-03** (https://www.sec.gov/Archives/edgar/data/1321655/000132165526000039/a2026q2ex991pressrelease.htm):

> "Palantir Reports Q2 2026 U.S. Comm Revenue Growth of 149% Y/Y and Revenue Growth of 93% Y/Y; **Raises FY 2026 Revenue Guidance to 82% Y/Y Growth** and U.S. Comm Revenue Guidance to 134% Y/Y, Crushing Consensus Expectations"

| Q2 2026 metric | Value |
|---|---|
| Total revenue | $1.935B, **+93% Y/Y**, +19% Q/Q |
| U.S. revenue | $1.573B, **+115% Y/Y**, +23% Q/Q |
| U.S. commercial revenue | $764M, **+149% Y/Y**, +28% Q/Q |
| U.S. government revenue | $809M, **+90% Y/Y**, +18% Q/Q |
| Deals ≥$1M / ≥$5M / ≥$10M | 220 / 98 / 73 |
| Closed TCV | $3.373B, +49% Y/Y |
| U.S. commercial TCV | **$2.132B, +153% Y/Y** (record) |
| U.S. commercial RDV | **$6.238B, +124% Y/Y**, +27% Q/Q |
| GAAP income from operations | $912M (47% margin) |
| Adjusted income from operations | $1.194B (62% margin) |
| **Rule of 40** | **155%** |
| GAAP net income | $1.062B (55% margin) |
| Adjusted FCF | $1.220B (63% margin) |
| Cash + ST Treasuries | $9.2B |
| **FY2026 guidance (raised)** | **$8.150–8.158B revenue (+82%)**; U.S. comm >$3.424B (+134%); adj. income from ops $4.889–4.897B; adj. FCF $4.5–4.7B |

**Karp's stated answer to the foundation-model-competition thesis, verbatim** (same press release) — this is Palantir's own moat argument and should be engaged with directly:

> "**Demand for AI sovereignty has now been unleashed. And Palantir is the only company that has demonstrated it can transform tokens into actual economic value. Our customers trust us to provide them with maximal control over their operations, data, and decisions. Their competitive advantage should never become the training data for future models.** This quarter was otherworldly: our U.S. commercial revenue grew 149% year-over-year, our overall revenue grew 93% year-over-year, and our Rule of 40 score climbed to 155%. The sovereign AI revolution makes us very optimistic about the future."

**⚠️ Flag for the thesis owner — this is material and adverse to the existing short.** The standing PLTR thesis is a valuation short predicated on *"multiple compresses as growth decelerates per consensus."* The filed evidence shows growth **accelerating**, not decelerating:

| Period | Revenue | Y/Y growth | Source |
|---|---:|---:|---|
| FY2023 | $2.22B | *(FY2022 not in this filing — growth not computed)* | derived from 10-K FY2025 geographic table: US $1,378.2M = 62% of total |
| FY2024 | $2.87B | +29% | 10-K FY2025 |
| FY2025 | $4.50B | **+56%** | 10-K FY2025 Item 7 |
| Q1 2026 | $1.633B | **+85%** | derived: H1'26 $3.568B − Q2'26 $1.935B; vs Q1'25 $0.884B |
| Q2 2026 | $1.935B | **+93%** | 10-Q Q2 2026 |
| FY2026 guide | $8.150–8.158B | **+82%** | 8-K EX-99.1, 2026-08-03 |

Growth accelerated *sequentially* from +85% to +93% between Q1 and Q2 2026. The deceleration premise underlying the position is **not currently supported by the company's reported numbers**. A valuation short can still work on multiple compression alone — but the mechanism named in the thesis is presently running the wrong way. This is an evidence finding, not a recommendation.

**Cross-check of the position's stated valuation inputs (Clarion arithmetic on filed figures):**
TTM revenue through 6/30/2026 = FY2025 $4.500B − H1'25 $1.888B + H1'26 $3.568B = **$6.180B**. Basic WAS 2,399.8M × $169.46 = **$406.7B** — matches the ~$407B market cap in the thesis, confirming it is computed on basic/outstanding rather than diluted shares. P/S = 406.7 / 6.180 = **65.8×**, matching the stated ~66. On diluted shares (2,568.7M) market cap would be $435.2B and P/S 70.4×. Forward on FY2026 guidance midpoint $8.154B: **49.9× sales**; against guided adjusted income from operations of $4.893B, EV/adj-op-income ≈ **81×** (net of $9.2B cash). The thesis's valuation inputs check out; only its *growth-deceleration* premise is contradicted by the filings.

**Strategic Commercial Contracts caveat (both filings)** — the one place the filings show weakness:

> "The total value of Strategic Commercial Contracts... was $326 million, with no remaining contractual options, as of June 30, 2026... **some of our early-stage Investee customers filed for bankruptcy or terminated their contracts with us**, and the remaining value of the commercial contracts with such customers that is not expected to be recognized as revenue has been excluded from the total value of Strategic Commercial Contracts above."

Round-trip/vendor-financing style revenue exists but is small: $326M cumulative-plus-remaining against $8.15B guided FY2026 revenue.

---

## 5. Reliability notes

### 5.1 Confidence tiering of this file

| Tier | What it covers | Confidence |
|---|---|---|
| **A — primary, machine-retrieved** | Scion 13F contents and filing history; IAPD registration termination; all PLTR 10-K / 10-Q / 8-K / DEF 14A / Form 4 / Form 144 quotes and figures in §1.4, §1.7, §3.3, §4 | Very high. Retrieved directly from `sec.gov` / `adviserinfo.sec.gov` on 2026-09-03 and parsed from source XML/HTML. Reproducible. |
| **B — derived arithmetic on primary data** | Notional-per-share back-outs; top-20 % of revenue; SBC/revenue ratios; overhang %; valuation cross-check; Q1 2026 revenue | High, but these are **Clarion calculations, not company-reported figures** — labelled as such at each point of use. |
| **C — secondary reporting, named tier-1 outlet** | §1.5 quotes relayed by CNBC/BI/Reuters/Bloomberg/The Times; §2 items tagged 🟢/🟡; §3.1–3.2 | Medium-high for the *fact* of a statement; the underlying Substack text was not independently read. |
| **D — aggregator / single-source (🔴)** | Anthropic and OpenAI revenue figures; Anduril's $20B ceiling; Cognition/Sierra/Glean valuations; the HSBC note; the Q1 2026 Palantir deal list; Foundry pricing | **Low. Do not cite externally without primary verification.** Each is flagged inline. |

**Section 1's paywall limit is structural and must not be papered over.** 94 of the 102 Cassandra Unchained posts are paid-only. Every Burry quotation in §1.5 is either from a public free-preview block or relayed by a named outlet. **No paywalled Substack text was independently verified.** Where a claim is a third-party *paraphrase* rather than a quotation — notably "Palantir's moat has been its high-quality workers" — it is labelled as such at point of use.

### 5.2 Known conflicts and unverifiable items

- **Position basis discrepancy.** The thesis records the short opened at **$184.86 on 2026-08-27**, but PLTR's official 8/27 close was **$185.93**; the local peak close was $186.38 on 8/31. $184.86 is most likely an intraday fill and not an error, but the P&L reference point should be confirmed against the broker record rather than assumed.
- **Scion's current PLTR position is unknowable.** This is the single most important reliability caveat in the file. The last data point is 2025-09-30. Registration terminated 2025-11-10; no 13F since. Any source stating Burry "still holds" or "has closed" the PLTR puts after Q3 2025 is asserting something outside the public record. Treat all such claims as unsourced regardless of outlet.
- **The $912M figure is notional, not capital at risk.** Strike, expiry, premium, and spread structure are all undisclosed. No inference about conviction sizing is supportable from the 13F. See §1.3.
- **13F snapshot staleness.** The Q3 2025 13F reports positions as of 2025-09-30 but was signed 2025-11-03. The puts may already have been closed before the filing that publicised them.
- **PLTR's "customer" count is definitionally inflated** — each separately-contracting sub-agency counts as a customer. Customer-count growth is not a clean proxy for logo growth.
- **RDV vs RPO conflation is endemic in coverage.** Only RPO ($4.9B at 6/30/26) is ASC-606 noncancelable. RDV ($11.2B at 12/31/25) assumes full option exercise and zero termination; the $12.3B IDIQ figure is unfunded and excluded from RDV entirely. Do not sum them.
- **Volume for 2026-09-02 is second-source** (~39.6M, Yahoo quote page). The Robinhood daily bar returned interpolated/zero volume and its hourly bars summed to an implausible ~8.3M. Directionally elevated vs late-August, roughly in line with the 20-day average.
- **Catalyst attribution for 9/2 is genuinely contested.** Barron's and 24/7 Wall St report no meaningful company-specific news; Investing.com attributes the drop to Google's Fairwind launch. Both dated 9/2. The cross-sectional evidence (PANW −9.3%, MDB −13.6%, DDOG −6.5% on the same tape) favours the sector explanation as the dominant term.
- **Paywalled sources** — MarketWatch and Barron's pieces on the 9/2 move were accessible headline/lede only (401). Their framing is reported but their full argument was not read.
- **No PLTR analyst downgrade found** for Sep 1–3 2026. This is an *absence of evidence* from search, not a proven negative, though it is corroborated by the fact that all August analyst actions found were upward revisions.
- **FY2022 revenue is not in the FY2025 10-K**, so FY2023 growth is not computed here rather than sourced from memory.

#### 5.2b Items specifically requiring primary verification before external use

| Item | Why it matters | Status |
|---|---|---|
| **HSBC downgrade note** (Buy→Hold, $205→$151, explicit moat-erosion thesis) | This is the **single most on-point third-party statement of the operator's hypothesis** and it reached this file only through a 🔴 relay | **Obtain the primary note.** High priority |
| **Anduril $20B Army enterprise agreement ceiling** | Would be 2× Palantir's $10B and the strongest defense-displacement datum | Not confirmable via SAM.gov/FPDS. One FPDS analysis puts Anduril's lifetime obligations at ~$2.7B |
| **Anthropic / OpenAI revenue run-rates** | Underpin the "labs are taking the budget" argument, and Burry's deleted post | All are **gross-billings run-rates** from aggregators citing Reuters/Bloomberg. Primaries not accessible |
| **OpenAI DeployCo size** | $4B vs $10B — sources conflict outright | Unresolved |
| **Q1 2026 Palantir deal list** (DHS $1B, Airbus ~$1B, HD Hyundai) | Bull-side evidence | From a **Palantir fan newsletter**. Verify individually |
| **Palantir–Nebius relationship** | Named in the research brief | **No evidence found. Premise appears unsupported** |
| **"SpaceX acquired Cursor for $60B"** | Appeared in one aggregator | **Almost certainly false. Discard** |
| **NSA use of Anthropic "Mythos" on classified systems** | Would complicate the IL6/IL7 exclusion narrative | Secondary only |

#### 5.2c Contradictions the file does not resolve

1. **The two OpenAI enterprise-revenue estimates (~$5B ARR vs ~$25B annualized) cannot both be true.** Neither should be used.
2. **Enterprise AI vendor share is genuinely contested** — Ramp-derived data (Anthropic ~70–73% of head-to-head wins) versus reporting that OpenAI regained ground by July 2026, versus evidence that enterprises switch providers on each model release. The third finding, if true, undercuts *both* share claims and cuts in Palantir's favour.
3. **Burry's own valuation numbers span two orders of magnitude** ($46 → "<$50" → ~16× intrinsic value → "under $1") within six months. There is no way to reconcile these as estimates of one quantity.
4. **The Anthropic–Pentagon episode has no settled outcome.** The designation was vacated 2026-08-27; an appeal is expected; a second suit is pending in D.C.; Anthropic has not been readmitted to the IL6/IL7 roster. Any thesis leaning on it is leaning on an unresolved situation.
5. **Ceilings versus obligations.** Palantir's $10B Army EA, Anduril's $20B, OpenAI's $200M CDAO OTA (~$2.0M actually obligated), Anthropic's $200M — **these are all ceilings.** Headline contract values in this space routinely overstate money on the books by 1–2 orders of magnitude. Do not treat any of them as revenue.

### 5.3 Analytic cautions for whoever writes the verdict

1. **The brief's premise about Burry was wrong, and the correction runs *toward* the operator's thesis, not away from it.** The task anticipated Burry's case would be "purely valuation, not moat." **He attacked the moat explicitly** — "obstruction of data transfer," the NYPD replacement, "Anthropic is eating Palantir's lunch." But the strongest-sounding versions are single-sourced, paraphrased, or (in the Anthropic case) **deleted by him**. Use §1.7.3's verified claims, not the headlines.
2. **Two of Burry's testable claims verify cleanly against Palantir's filings; his two most-quoted claims are flatly wrong.** Verified: non-cancellable infrastructure commitments tripled ($1.76B → $5.6B, March 2026) and AR/DSO deterioration (73 → 88 days). Wrong: the "$912M bet" (actually $9.2M, corrected by him) and the depreciation thesis (no transmission channel to PLTR). **That inversion is the single most useful thing in Section 1** — the market has priced the noise and largely ignored the signal.
3. **The $5.6B ten-year cloud commitment is the most underrated fact in this file.** It appears in no headline metric — not RDV, not RPO, not backlog. It converts variable cost to fixed, ramps from $268M to $979M annually through 2036, and assumes Palantir keeps growing into it. It is the one item that would hurt materially in a growth stall, and almost nobody is discussing it.
4. **The strongest disconfirming evidence for the weak-moat hypothesis is §4.6 and §2.5**, and it is primary-source: **98% of government revenue growth came from existing customers**; NDR rose 139% → 150% → 157%; revenue +93% against customer count +24%; top-20 average revenue +67%. These are the observable signature of high switching costs, not low ones.
5. **The strongest confirming evidence is also in the filings, not the news**: the 63% of RDV that is cancelable (§4.5), the government's contractual right to appropriate Palantir's work product and hand it to competitors (§4.3), Palantir's own statement that its fundamental competitor is customers' **in-house build** (§4.1), and the 29.6% equity overhang with a 5%/yr evergreen (§1.7.2).
6. **The Maven episode (§2.1) is the cleanest natural experiment available.** A government ordered the model ripped out of Palantir's flagship platform. **The platform stayed; the model was swapped.** If the substitution thesis were right, that is where it should have shown. It did not. Weigh this against the fact that it is one case.
7. **Section 2.6's pattern is decisive for how the moat question should be framed.** Every confirmed Palantir loss is public-sector, politically/sovereignty-driven, and narrow-scope. **Zero named commercial customers were found replacing Palantir with a foundation-model stack or in-house LLM build** — searched for directly and hard. That is either because the thesis is wrong, or because it is early. It is not because nobody looked.
8. **A weak-moat thesis and a valuation-short thesis are different claims with different kill conditions.** The current position is the latter. §4.6 shows the growth-deceleration mechanism written into that thesis is currently running **backwards** (FY25 +56% → Q1'26 +85% → Q2'26 +93%; guidance raised three times from +61% to +82%). That is a live issue for the position independent of how the moat question resolves, and it should probably be addressed first.
9. **The central unresolved empirical question** is stated in §4.2: are Anthropic/OpenAI *suppliers plugged into AIP* — in which case their commoditization is margin-accretive to Palantir — or *substitutes for the Ontology layer*? Palantir's filings assert the former; Karp's "Evolve" framing and the NVIDIA Nemotron deal operationalise it; the Maven episode supports it. The credible counter is **Microsoft Fabric IQ** (§2.3), which is an explicit ontology-layer play from a company with distribution Palantir cannot match, and **HSBC's** argument that MCP servers and agentic frameworks lower the barrier to the FDE model.
10. **Two things to watch that would actually settle this**, neither of which has happened yet: (a) **AIP renewal pricing** — the first major renewals are occurring 2025-2026 and are the cleanest test of switching costs; (b) the **NHS FDP break clause in Feb/spring 2027** — the largest single at-risk contract, with two parliamentary committees pushing to trigger it and no ready British alternative.
