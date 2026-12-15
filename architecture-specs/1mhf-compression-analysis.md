# Compression analysis — 1mhf (1 man hedge fund) proactive desk

**Date:** 2026-09-10 · **Prepared by:** Zo (analyze.compress run) · **Decision owner:** the Principal
**Sources:** `Documents/proactive-ls-desk-prd.md` (accepted, decisions resolved 2026-09-10) · `Documents/proactive-ls-desk-business-case.md` (accepted 2026-09-09) · workspace inspection of existing rails
**Mode:** compact form, lead-only analysis (no independent scout agents ran — disclosed per skill rule; proportionate for a fully-reversible, one-person, advisory-only target)

## 1. BLUF

**Provisional survivor:** one folder, one unified lifecycle ledger, one script, one automation, one private Zo Space page. The incumbent target (implied by the business case and PRD) carried two state files, two automations, two new skills, and three separately-scheduled loops; every one of those pairs compresses to one without losing a single acceptance check A1–A8.

**Strongest supported claim:** an idea and a recommendation are the same entity at different lifecycle stages, so the idea-pipeline file and the recommendation ledger should be one file — the pattern `clarion/upside/ledger.json` already proves in production.

**Status:** analysis complete; stop reason: remaining cuts are refuted, conformance-bound, or non-improving. Ready for `plan.spec`.

## 2. Boundary, oracle, and baseline

**Preserved guarantees (the oracle).** All PRD acceptance checks A1–A8; the resolved decisions of 2026-09-10 (folder `1mhf/`, 5:30am ET brief, private Zo Space surface, upside-ledger-pattern schema); standing constraints (BYOK models only, no new services/daemons, DEPLOYMENT-CHECKLIST binds where a thesis exists, append-only recommendations, silence is a valid brief). Consumers: the operator (sole reader), trade-ledger sync (fill source), Clarion corpus (read-only input).

**Comparison dimensions:** state stores, scheduled jobs, new artifacts to steward, failure surfaces, operator steps. Displaced complexity is counted — a cut that moves work into the schema or the Monday run is charged for it.

**Baseline (incumbent target):** idea-pipeline file + separate recommendation ledger (2 stores); daily-brief automation + Sunday-evening sourcing automation (2 jobs); a new X-scan skill + a desk doctrine skill (2 new skills); accountability loop as its own scheduled concern (3rd loop); delivery = brief file + SMS + private page.

## 3. Cut rounds and implication record

| # | Requirement questioned | Cut modeled | Disposition | Basis and implications |
| --- | --- | --- | --- | --- |
| R1 | Must ideas and recommendations live in two files? | Merge idea pipeline + rec ledger into one `1mhf/ledger.json` with lifecycle statuses (raw → researched → recommended → taken/passed/expired) | **SUPPORTED** | Same entity, different stage; two files force an identity handoff at promotion time. Precedent: upside ledger (one file, entries carrying status, verdict, 30/90-day returns) works in production. A2 preserved by making recommendation-stage fields immutable once written, with a per-entry history array. Displaced complexity: richer schema in one file — accepted |
| R2 | Must sourcing be its own Sunday-evening automation? | Delete the second automation; fold the sourcing sweep into the **Monday 5:30am run**, ahead of brief generation | **SUPPORTED**, deviation flagged | Both outage incidents (Jul 29–31, Aug 25–28) disabled jobs platform-wide — a second job adds failure surface, not resilience. Monday pre-market sourcing captures *all* weekend news including Sunday-evening developments the Sunday job would miss. Deviation: PRD said Sunday evening and the operator accepted it ("the rest sounds good"); inverse: restore the Sunday job if Monday runtime delays the 5:30am brief (witness: brief delivery timestamps) or if the operator wants a separate Sunday digest to read |
| R3 | Does X scanning need its own skill artifact? | No new X-scan skill; sourcing is a section of the single desk doctrine, calling the existing `x_search` tool against `1mhf/themes.md` at run time | **SUPPORTED** | The business case itself lists `x_search` under "Reused"; a skill wrapper would add an artifact with one caller. Themes file stays the operator-editable and canonical |
| R4 | Does the desk need screening machinery? | None built; the run reads the latest `clarion/watchlists/` output, and may invoke the existing clarion-value-screener when that file is stale (>4 weeks — it was 5 weeks stale at inspection) | **SUPPORTED** | "Take from Clarion what you like. Loosely coupled." — read-only reuse is the sanctioned boundary. Staleness-triggered refresh directly fixes the observed episodic-sourcing failure |
| R5 | Is accountability a separately scheduled loop? | Fold sync → fill-match → 30/90-day scoring into the daily run's deterministic preamble (script subcommands), before the LLM sees anything | **SUPPORTED** | A3's no-manual-marking and criterion 3's 100%-scored are timing-insensitive within a day; a separate scheduler buys nothing. The daily run becomes: script (state) → agent (judgment) → brief |
| R6 | Is the private Zo Space page required? | Questioned, kept in minimal form: one private page route + one API route reading `1mhf/` files live — the exact `/ledger` pattern | **KEEP — CONFORMANCE** | Resolved decision of 2026-09-10 (the operator requested it; Zo confirmed fit). Minimal form adds no service, no build, no new data path — the page renders what the files already say |
| R7 | Is the SMS headline required? | Questioned, kept | **KEEP — CONFORMANCE** | Accepted delivery decision; one line per brief on an existing channel |
| R8 | Zero-based challenger: no script, no schema — an automation prompt that reads and writes markdown | Rejected | **REFUTED** | A2/A3/A7 need deterministic timestamps, fill matching, and detectable liveness. In-workspace counterexample: the thesis monitor stamped `last_reviewed` without reading the filing (DECK, Q1 FY27) — LLM-only bookkeeping fails silently. Surviving principle: **deterministic state layer (script) under an LLM judgment layer (automation)**; the LLM never mutates the ledger directly |

Also questioned and kept: dated brief files (**PROTECTIVE** — A4's empty-brief evidence and the disposable-derived-artifact contract live there; the page renders them, cheaply).

## 4. Surviving target state (single branch — no frontier split was warranted)

```
1mhf/
├── ledger.json          # unified lifecycle ledger — canonical for what was advised
│                        #   idea fields mutable; recommendation fields immutable once
│                        #   written; per-entry history[]; 30/90-day scores appended
├── themes.md            # X-scan + sourcing themes; the operator edits directly; file is canonical
├── inbox.md             # ad-hoc "look at this" drops (chat or direct edit)
├── briefs/YYYY-MM-DD.md # derived, disposable; empty-brief days still write a file
├── scripts/desk.py      # deterministic layer: sync | match | score | status
└── SKILL.md             # the desk doctrine (sourcing, quality bar, sizing, conflicts)
```

- **One automation** (weekdays 5:30am ET, BYOK model): runs `desk.py` preamble → generates brief → writes file → SMS headline. Monday's run prepends the sourcing sweep (X scan via `x_search` × `themes.md`, watchlist read, inbox drain).
- **One page**: private `/1mhf` route + API route reading the folder live; shows last-brief age as its freshness banner.
- **Reused, not rebuilt:** trade-ledger.py (fills), yfinance (prices), regime check, value-screener output, x_search, thesis corpus (read-only; conflicts surfaced per A8).

**Score vs baseline:** stores 2→1 · automations 2→1 · new skills 2→1 · scheduled loops 3→1 run with a Monday mode · new services 0→0. Every acceptance check A1–A8 retains a credible mechanism; nothing was cut that carries a distinct consumer.

## 5. Minority report

The strongest dissent is against R2: a Sunday-evening sourcing run gives the operator a readable Sunday-night digest and a night of lead time before Monday's open, and its deletion deviates from an accepted PRD recommendation. It loses because the sourcing *output* still reaches the operator before Monday's open (inside the 5:30am brief, with strictly fresher inputs), and because the second automation's real price is a second silent-failure surface in the exact failure class his operating history documents. The add-back is one `create_automation` call away if the Monday-morning fold proves worse in practice.

Second dissent, R1: a physically separate append-only recommendation ledger is easier to audit than immutability rules inside a mixed-lifecycle file. Mitigation carried into the target: recommendation-stage immutability is enforced by the script (the only writer), not by convention.

## 6. Evidence gaps and downstream guidance for plan.spec

1. **A7 liveness mechanism** — the fold-everything-into-one-run design makes "the run didn't fire" the single failure to detect. Candidates: last-brief-age banner on `/1mhf` (passive), a line in an existing daily monitor (active). The spec must pick one and define the 48-hour witness.
2. **Quality-bar codification point** — delegated to Zo; hard minimum now (invalidation + data-as-of + %-of-book), tuned from taken/passed behavior at week 2. The spec should define where the bar text lives (`SKILL.md`) so the tuning has a home.
3. **Wrong-data correction path** — still nobody's decision (PRD gap). Smallest resolution: a `corrected` status in the lifecycle plus a correction note in the next brief; needs the operator's one-line assent.
4. **Ledger schema detail** — field-level design (validity windows for fill matching, benchmark stamps for scoring) is spec work; the upside ledger is the working reference.
5. **Monday runtime** — if sourcing + brief exceeds the pre-market window, the witness is the brief file's write timestamp; the restore path is R2's inverse.

*UNVERIFIABLE claims:* none material — all cuts rest on in-workspace precedent or resolved decisions; no cut depends on unmeasured performance.

---

*the Principal · Founder and President, Clarion Intelligence Systems*
