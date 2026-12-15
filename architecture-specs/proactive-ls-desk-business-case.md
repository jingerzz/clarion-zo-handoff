# Business case — Proactive Long/Short Desk Agent

**Date:** 2026-09-09 · **Prepared by:** Zo (plan.value run) · **Decision owner:** the Principal

## Decision

- **Decision required:** Whether to build a proactive trading agent that sources ideas (screens, X/social, the operator's inputs), makes trade and portfolio recommendations, and turns today's start-stop ad-hoc chat workflow into a continuous loop where the agent brings ideas and the operator decides.
- **Owner and audience:** the Principal, sole operator. No other stakeholders.
- **Recommended disposition:** **Narrow, then proceed.** Reject the full standalone-platform build. Build the narrow version: a proactive desk layer on existing rails, with a recommendation ledger as its accountability spine.
- **Timing:** No external deadline. Timely because the pain is live (workflow "starts and stops with me") and the substrate (ledger, theses, automations) is mature enough to support it.

## Outcome and beneficiaries

- **Outcome sought:** the operator receives a steady, quality-filtered stream of researched trade ideas and portfolio actions without initiating each session; every recommendation is logged and scored against forward returns so the system earns or loses trust on evidence.
- **Primary beneficiary:** the operator as trader (both TastyTrade and IBKR books). Secondary: Clarion Intelligence Systems LLC — a tracked recommendation record is demonstrable client-facing infrastructure.
- **Current problem:** All research is user-initiated. Ideas surface in ad-hoc chats, some become theses, some become trades, and nothing systematically brings new ideas or flags book issues unprompted. The thesis monitor is reactive (health of what exists), not generative.
- **Success condition:** After 90 days: ≥3 recommendations/week delivered, ≥30% acted on (fill matched in ledger), and tracked recommendation alpha vs SPY is measurable (sign not guaranteed — measurability is the success bar at 90 days).
- **Stop condition:** the operator stops reading the briefs (2+ weeks unread/unacted), or 6-month tracked alpha is clearly negative with no fixable pattern.

## Product boundary

- **Owns:** Idea sourcing (screens, X scan, the operator's ad-hoc inputs), recommendation generation with sizing, the recommendation ledger (proposal → decision → outcome), proactive delivery cadence.
- **Does not own:** Order execution (the operator places all trades). IBKR visibility (advisory only — sizing expressed in %-of-book terms, not shares). Thesis authorship (stays with Clarion thesis-write). Kill-condition enforcement (stays with thesis monitor).
- **Reused:** trade-ledger.py (fill detection closes the recommendation loop automatically), yfinance stack, regime check, value screener, x_search tool, automation scheduler, thesis corpus as read-only input.
- **New surfaces:** desk state folder (idea pipeline + recommendation ledger), an X/social scan skill, a desk SKILL.md (the agent's operating doctrine), 1–2 automations, a delivery format.

## Evidence

**VERIFIED** (inspected 2026-09-09):
- Ledger: 115 transactions 2026-05-13→2026-09-09, 27 open positions incl. 3 shorts (PLTR, CVNA, DRAM), realized P/L +$248.60 (`clarion/scripts/trade-ledger.py realized/positions`).
- All 13 symbols with realized P/L are positive — zero realized losses in 4 months.
- Thesis corpus: 44 files (27 active, 15 watchlist, 1 draft, 1 watch) in `clarion/theses/`.
- 6+ traded names have no thesis (VXX, GLDM, SPCX, SLV, AAPL, SKHY) — the book already runs ahead of the written record.
- Latest value screen is 2026-08-06 — 5 weeks stale. Sourcing is episodic, not continuous.
- Proactive infrastructure works: 11 automations run today; `clarion/upside/ledger.json` already tracks external signals with 30/90-day forward returns — the accountability pattern exists and has a working precedent.
- Operational history warns against new daemons: automation outages (Jul 29–31, Aug 25–28), SEC indexer silent-empty-extraction class. File-based state + automations survived; services failed quietly.

**SUPPLIED** (the operator, 2026-09-09):
- Same TastyTrade account; IBKR advisory-only, not visible. Both systematize demonstrated edge and source new ideas. Loosely coupled to Clarion — read its outputs freely, remain a separate system.

**INFERRED:**
- Zero realized losses either means disciplined winner-taking or unrealized losers not being cut — either way, a proactive agent must surface exit/reduce candidates unprompted, not only new buys. (Verifiable once unrealized P/L is joined to the ledger view.)
- 4 months of history supports style/pattern extraction (what you buy, how you size, when you trim), not statistical backtesting. Claims about "your edge" stay qualitative until ~12 months of recommendation-ledger data exists.

**Gaps:** No X-sourcing pipeline exists (tool exists, no skill). No tracking of Zo's own past recommendations (upside ledger tracks external signals only) — the historical chat record can seed patterns but not a clean track record.

## Options

### Option 1 — Full standalone L/S platform
New repo, own signal engines, social-scanning service, shadow paper book, own risk framework.
- **Benefits:** Maximum independence from Clarion; closest to "fund infrastructure" demo.
- **Costs/risks:** Weeks of build; new services to babysit (the operational history above says this is the failure mode); duplicates Clarion's screens/regime/theses before proving anyone wants the duplication. One-person shop pays the full stewardship bill.
- **Reversibility:** Poor — sunk infrastructure.
- **Verdict basis:** Fails the operating-burden constraint before it fails anything else.

### Option 2 — Proactive desk layer on existing rails (recommended)
File-based state, skills + automations, no new services. Three loops:
1. **Sourcing loop** (weekly + event-driven): refresh screens, scan X for the operator's watch themes, ingest the operator's ad-hoc "look at this" inputs into an idea pipeline file with status (raw → researched → recommended → taken/passed/expired).
2. **Recommendation loop** (daily brief): against live book + regime, emit 0–N recommendations — new ideas, adds, trims, exits, hedges — each with ticker, direction, sizing (% of book), rationale, and entry/invalidations. Logged to a recommendation ledger before delivery. Silence is a valid output; no forced daily ideas.
3. **Accountability loop** (automatic): ledger sync matches fills to recommendations (taken/passed detected from actual trades); 30/90-day forward returns scored per recommendation — measuring both agent alpha and the operator's filter alpha, mirroring the proven upside-ledger pattern.
- **Benefits:** Directly attacks the stated pain; every piece reuses proven infrastructure; produces the track record that Option 1 and any client story would need anyway.
- **Costs:** Days of build. Recurring: LLM cost per automation run (BYOK per standing rule) and the operator's reading time — the scarce resource, which the design must respect with a hard quality bar.
- **Risks/failure modes:** Brief becomes noise → unread (mitigation: no-forced-ideas rule, quality bar, stop condition). Automation-outage class silently stops the loop (mitigation: heartbeat line in existing daily monitor). Recommendation quality unproven — that is the point of the ledger.
- **Reversibility:** High — delete two automations and a folder.
- **Proof approach:** 90-day live run scored by the ledger itself.
- **Effort basis:** All hard components have working precedents in-workspace (upside ledger, automations, screens, x_search).

### Option 3 — Shadow paper book with published track record
Option 2 plus a formal paper portfolio and public/client-facing track record page.
- **Verdict:** Right idea, wrong sequence. Needs Option 2's ledger data first. Revisit at the 90-day gate.

### Option 4 — Defer / do nothing
Keep ad-hoc chats. Credible on cost (zero) but leaves the stated pain untouched and generates no evidence. Loses because Option 2's reversibility makes "try the narrow version" strictly better than "wait".

## Architecture and trust (Option 2)

- **Source-to-outcome chain:** screens/X/the operator input → idea pipeline file → research (existing skills) → recommendation ledger entry → delivery (brief) → fill detection via trade-ledger sync → forward-return scoring.
- **Canonical vs derived:** TastyTrade fills are canonical for positions; the recommendation ledger is canonical for what was advised (append-only, never retro-edited); briefs are derived and disposable.
- **Freshness:** every brief stamps its data-as-of times; yfinance for all quantitative claims per standing rule.
- **Clarion coupling:** read-only imports of theses/regime/screens. The desk may disagree with a thesis; disagreement is surfaced, not resolved silently.

## Operating burden

- **Cost unit:** LLM tokens per automation run (Claude Code BYOK, per standing rule — never Zo credits) + the operator's reading minutes per brief.
- **Human stewardship:** the operator reads briefs and marks nothing — fills are auto-detected. Periodic: reviewing the ledger scorecard monthly.
- **Infrastructure:** none new. No services, no daemons. Two automations + files.
- **Upgrade/exit:** delete automations, archive folder. Ledger data remains valuable even if the desk is killed.

## Decision gate

- **Decision readiness:** Ready. Evidence is current and first-hand; options are materially distinct; constraints (one-person, burden-averse, BYOK-only) are verified against operating history.
- **Implementation readiness:** Not yet — requires a PRD (plan.prd) resolving: working name/folder, delivery channel (SMS vs email vs chat), brief cadence and quality bar, idea-pipeline schema, recommendation-ledger schema (extend upside ledger format vs new), X-scan scope (which themes/handles), and how IBKR-side recommendations are phrased without book visibility.
- **Evidence that would change the recommendation:** If the 90-day run shows briefs unread or tracked alpha clearly negative → stop (the stop condition is part of the proposal). If the operator's client work starts demanding the fund-infrastructure demo → revisit Option 3 earlier.
- **Authority:** This memo proposes; it does not fund. Implementation planning requires the operator's explicit go on Option 2, then plan.prd → analyze.compress → plan.spec → execute.

— *the Principal · Founder and President, Clarion Intelligence Systems*
