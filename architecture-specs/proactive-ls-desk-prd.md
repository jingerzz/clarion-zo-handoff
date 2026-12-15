# PRD: Proactive Long/Short Desk — recommendation layer on existing rails

**Date:** 2026-09-09 · **Prepared by:** Zo (plan.prd run) · **Decision owner:** the Principal
**Upstream:** business case `Documents/proactive-ls-desk-business-case.md` (verdict: narrow, then proceed — accepted by the operator 2026-09-09, "Yes let’s keep going")

**Pitch.** the operator proposed an agent that proactively researches and sources trade ideas — from screens, from X, and from his own ad-hoc inputs — and makes trade and portfolio recommendations against his live book, with the operator keeping the final trade decision. This PRD specifies the narrow build the business case recommended: file-based idea pipeline, daily recommendation brief, and an append-only recommendation ledger that auto-scores itself against his actual fills.

## 1. Problem

the operator, sole operator of a real-money long/short book, initiates every research session himself; nothing in his system proactively brings him new ideas or flags actions on the existing book, so idea flow is limited by his own attention.

> "I want an agent proactively helping me do this versus right now it starts and stops with me."
> — the operator [conversation 2026-09-09, answers message, item 1]

Who has it: the operator in his trader seat, across a TastyTrade book (visible to the system) and an IBKR book (not visible).

## 2. Jobs to be done

| Job | Traced to |
| --- | --- |
| Receive proactively researched new ideas sourced from screens, X, and his own inputs | "an agent that can proactively research new ideas, source new ideas from screens and getting some ideas from me as I scan X" — the operator [answers, item 1] |
| Get trade and portfolio recommendations against the live book, not just raw ideas | "make trade and portfolio recommendations to me" — the operator [answers, item 1] |
| Keep the final trade decision | "then finally I decide to trade something" — the operator [answers, item 1] |
| Use one recommendation stream across both brokerage books, without exposing IBKR | "I would use this system for both portfolios.  It doesn’t need to see my IBKR portfolio though." — the operator [answers, item 2] |
| Both systematize his demonstrated edge and source new ideas beyond it | "I’d say both" — the operator [answers, item 3], answering whether the system should (a) extract and systematize his demonstrated edge or (b) treat his history as a baseline to beat |
| Stay a separate system from Clarion while reusing what's useful | "Take from Clarion what you like.  Loosely coupled." — the operator [answers, item 4]; earlier: "This is separate and distinct from the Clarion system" — the operator [initial message] |

No user-story or OKR documents exist for this work; jobs trace to discovery only.

## 3. Scope and non-goals

**Subject chosen.** The discovery carried one live thread — the proactive desk layer (business case Option 2). Threads not chosen: the full standalone platform (rejected in the business case on operating burden), the shadow paper book with published track record (deferred to the 90-day gate), and trade execution automation (never requested). None deserves its own PRD until the 90-day gate reads out.

**In scope.** Three loops on existing rails, no new services:

1. **Sourcing loop** (weekly + event-driven): refresh value screens, scan X against a watch-theme file, ingest the operator's ad-hoc "look at this" inputs; all land in an idea-pipeline file with status raw → researched → recommended → taken/passed/expired.
2. **Recommendation loop** (daily brief, market days): against live TastyTrade book + current regime, emit 0–N recommendations — new long/short ideas, adds, trims, exits, hedges — each with ticker, direction, sizing in % of book, rationale, and a falsifiable invalidation. Every recommendation is written to the append-only recommendation ledger before delivery. A brief with zero recommendations is a valid brief.
3. **Accountability loop** (automatic): trade-ledger sync matches actual fills to open recommendations (taken/passed detected without the operator marking anything); 30/90-day forward returns vs SPY scored per recommendation.

**Not in scope, and why.**

| Non-goal | Basis |
| --- | --- |
| Order execution | Ruled out by the operator: "then finally I decide to trade something" [answers, item 1] |
| IBKR account visibility or integration | Ruled out by the operator: "It doesn’t need to see my IBKR portfolio though." [answers, item 2] |
| Thesis authorship or kill-condition enforcement | Business case boundary (supplied): stays with clarion-thesis-write and clarion-thesis-monitor |
| New services or daemons | Business case, on verified operational history: automation outages Jul 29–31 and Aug 25–28; file-based state and automations survived where services failed quietly |
| Statistical backtesting of "the operator's edge" | Excluded by this PRD: 4 months of fills (115 transactions since 2026-05-13) supports qualitative style extraction only — my inference, stated in Assumptions |
| Public or client-facing track record page | Deferred in the business case (Option 3) to the 90-day gate |

## 4. Success criteria, written as an eval plan

**Success looks like** (90-day proving window from first delivered brief):

1. **The workflow no longer starts and stops with the operator** — the desk delivers ≥3 qualifying recommendations per week on average, unprompted. This is the measure because it directly reverses the stated pain of user-initiated-only research.
2. **Recommendations are worth acting on** — ≥30% of recommendations are matched to an actual fill, detected automatically from the trade ledger. Act-rate is the trust measure; the operator's reading time is the scarce resource the quality bar exists to protect.
3. **Every recommendation is scored** — 100% of recommendations aged 30+ days carry a computed 30-day forward return vs SPY, and a scorecard is producible on demand. Measurability, not sign, is the 90-day bar; the sign is what the following quarters judge.

**Acceptance checks.** Each is answered yes/no by a grader on the full population of the window's briefs and ledger entries — every delivered brief counts, including empty ones; a day the automation should have fired but didn't counts in A7's denominator. Samples are drawn randomly where noted.

| ID | Question | How it is answered |
| --- | --- | --- |
| A1 | Does every recommendation in a delivered brief carry ticker, direction, sizing in % of book, rationale, and a falsifiable invalidation? | Grader inspects 10 randomly sampled briefs; any recommendation missing any field is a no |
| A2 | Is every delivered recommendation present in the recommendation ledger with a created-at timestamp at or before its delivery time? | Script compares ledger entries against delivered briefs; a recommendation appearing in a brief but absent or later-stamped in the ledger is a no |
| A3 | When the operator places a fill matching an open recommendation (ticker + direction within its validity window), does the ledger mark it taken with no manual input? | Checked against the window's actual TastyTrade fills after each ledger sync; any matched fill requiring manual marking is a no |
| A4 | Does at least one delivered brief in the window contain zero recommendations while still reporting book and regime status? | Counted across all briefs. This is the wrong-reason control: a desk that pads ideas daily hits criterion 1 while destroying the trust in part one. If 90 straight market days each genuinely produced qualifying ideas, the grader must show the quality bar was applied to believe it |
| A5 | Does the window contain at least one exit, trim, or hedge recommendation on an existing position? | Counted from the ledger; an all-buys record is a no. Basis: all 13 realized-P/L symbols to date are positive — either winners are disciplined or losers are never cut, and both readings demand unprompted sell-side pressure |
| A6 | Does every recommendation carry %-of-book sizing usable against a book the system cannot see? | Grader inspects the A1 sample; a recommendation sized only in TastyTrade shares or dollars is a no |
| A7 | If the desk automation stops firing, is that surfaced within 48 hours through an existing monitor? | Seeded test: the automation is disabled for two market days in a controlled window; no alert is a no |
| A8 | When a desk recommendation conflicts with an active Clarion thesis (e.g., a trim inside a thesis add zone), does the brief state the conflict? | Grader inspects all conflicting cases in the window (identified by joining ledger recs against thesis add/trim zones); a silent conflict is a no |

**Not asked, and why.** Two gaps. First, what makes a recommendation "qualifying" — the quality bar — is nowhere defined concretely enough to grade; the sources establish that briefs must not become noise but never say what clears the bar. Smallest discovery: run the first two weeks, then codify the bar from the operator's taken/passed pattern (open decision 5). Second, what happens when a recommendation was issued on wrong data — nobody said who notices or what correction looks like. Until one exchange with the operator defines the correction path, it is a gap, not a criterion.

## 5. Decisions (resolved 2026-09-10)

All six open decisions were put to the operator on 2026-09-09 and resolved in his answers of 2026-09-10 (S5).

| Question | Resolution | Decided by |
| --- | --- | --- |
| Working name and folder? | **`1mhf/` at workspace root, project name "1mhf" (1 man hedge fund)** — "lets call the folder project 1mhf" [S5, item 1]. Outside `clarion/` per the separate-and-distinct boundary | the operator |
| Delivery channel and cadence? | **Daily pre-market brief at 5:30am ET** — "so that I will see it when I wake up" [S5, item 2]; rest accepted as recommended: dated brief file, one-line SMS headline, Sunday-evening sourcing run | the operator |
| Delivery surface on the web? | **Private Zo Space page**, modeled on the `/ledger` page's pattern (private route, Zo sign-in as the security layer, reachable quickly from MacBook or iPhone browser) — "do you think this should live as a private zo space page? I want it to be easy for me to find when I'm on my computer or on my phone" [S5, item 3]. Zo endorsed: yes, same mechanism as `/ledger` | the operator (proposed), Zo (confirmed fit) |
| Recommendation-ledger schema: extend `clarion/upside/ledger.json` or new? | **New ledger file in `1mhf/`** reusing the proven field pattern from the upside ledger (entry, verdict, 30/90-day forward returns) and matched against fills from the trade ledger. the operator confirmed the reference point [S5, item 4]; own-recommendations and external-signal tracking stay separate records | the operator (reference confirmed), Zo (schema) |
| What clears the quality bar for a "qualifying" recommendation? | **Delegated to Zo** [S5, item 5]: hard minimum now (falsifiable invalidation + data-as-of stamp + %-of-book sizing, per A1); tuned from the operator's taken/passed behavior after two weeks of live briefs | Zo, by delegation |
| Does `clarion/DEPLOYMENT-CHECKLIST.md` bind desk recommendations? | **Delegated to Zo** [S5, item 6]: binds where an active thesis exists (never recommend above the thesis add zone; conflicts surfaced per A8); no-thesis names carry the desk's own entry and invalidation levels | Zo, by delegation |

## 6. Evidence appendix

**Sources.**

- **S1** — Zo chat conversation, 2026-09-09, participant the Principal: an initial message framing the ask, a numbered answers message (items 1–4) responding to four scoping questions, and a go-ahead ("Yes let’s keep going"). The conversation has no timestamps; locators are message + item.
- **S2** — `Documents/proactive-ls-desk-business-case.md`, 2026-09-09, prepared by Zo (plan.value), disposition accepted by the operator in S1's go-ahead. Supplied decision document, not discovery.
- **S3** — Trade ledger inspection, 2026-09-09: `clarion/scripts/trade-ledger.py` — 115 transactions 2026-05-13 → 2026-09-09, 27 open positions including 3 shorts (PLTR, CVNA, DRAM), realized P/L +$248.60 across 13 symbols, all positive.
- **S4** — Thesis corpus inspection, 2026-09-09: 44 files in `clarion/theses/` (27 active, 15 watchlist, 1 draft, 1 watch); 6+ traded names have no thesis (VXX, GLDM, SPCX, SLV, AAPL, SKHY); latest value screen dated 2026-08-06.
- **S5** — Zo chat conversation, 2026-09-10, participant the Principal: numbered answers (items 1–6) resolving the six open decisions of section 5, including the project name "1mhf", the 5:30am ET brief time, and the private Zo Space delivery surface.

**Strategy sources.** None exist. No OKR or user-story documents were supplied and no `.elendil/prd.json` binding is present; this PRD is written from discovery alone.

**Quotes.** All the operator quotes in this document are from S1 and are verbatim, including item numbering: "I think what I’m actually looking for is an agent that can proactively research new ideas, source new ideas from screens and getting some ideas from me as I scan X and make trade and portfolio recommendations to me, think about all the ad hoc Zo chat sessions we have on various tickers and then finally I decide to trade something.  I want an agent proactively helping me do this versus right now it starts and stops with me." [item 1]; "Same account for now.  I also have an IBKR account that I trade with so I would use this system for both portfolios.  It doesn’t need to see my IBKR portfolio though." [item 2]; "I’d say both" [item 3]; "Take from Clarion what you like.  Loosely coupled." [item 4].

**Not discussed.** A monthly LLM-spend cap for the desk's automation runs (the BYOK-only rule is a standing constraint; a dollar cap is not). Options or derivatives recommendations. Tax treatment (wash sales, short-term gains) in recommendations. Position limits or maximum concentration for desk-originated recommendations. Failure behavior when yfinance or X data is unavailable at brief time. The mechanics of handing ad-hoc chat ideas into the pipeline. Regulatory or compliance posture if the track record later becomes client-facing. How a recommendation issued on wrong data is noticed and corrected. Nothing in this PRD covers these topics.

**Ceiling.** This document reflects S1–S4 as of 2026-09-09. It is not a commitment that anyone has agreed to build it.

## 7. Assumptions

1. **"Both portfolios" means portable sizing, not IBKR integration.** Rests on [answers, item 2]. If wrong — if the operator wants IBKR-specific recommendations — IBKR positions would have to be supplied somehow, and A6 changes.
2. **"I’d say both" [item 3] means: extract style qualitatively now, measure new ideas via the ledger later.** If wrong, the pattern-extraction phase's scope changes materially.
3. **Silence is a valid output.** The no-forced-ideas rule comes from the business case design, which the operator accepted wholesale; he never separately confirmed it. If wrong — if he wants ideas every day — A4 inverts from a control into a defect.
4. **The chat/thesis corpus is seed material for style, not a track record.** No historical log of Zo's own recommendations exists (the upside ledger tracks external signals only). Claims about desk performance start at day 1 of the recommendation ledger.
5. **Advisory only, permanently in this scope.** Every trade is placed by the operator [item 1]. If wrong, this PRD does not cover execution and a new one is needed.
6. **The 90-day window and the business case's stop conditions carry over as accepted** (briefs unread 2+ weeks, or clearly negative 6-month alpha with no fixable pattern → stop). Rests on the go-ahead accepting S2's terms.

---

*the Principal · Founder and President, Clarion Intelligence Systems*
