# Build spec — give the operator a desk that recommends before he asks (1mhf)

**Date:** 2026-09-10 · **Prepared by:** Zo (plan.spec run) · **Decision owner:** the Principal
**Status:** implementation-ready (all consequential decisions resolved; two delegated resolutions flagged for veto in §4)

## 1. User stories

- As the sole PM of a real-money book, I want a brief waiting at 5:30am ET with recommendations against my live positions, so idea flow no longer starts and stops with me.
- As a trader on two brokerages, I want every recommendation sized in % of book, so the same call is executable in TastyTrade or IBKR without the system seeing IBKR.
- As the desk's only auditor, I want every recommendation timestamped in a ledger before I see it and scored against my actual fills automatically, so the track record is honest without bookkeeping work from me.
- As a phone-first reader, I want the desk reachable at one URL with the same login as `/ledger`, so checking it takes seconds from MacBook or iPhone.

## 2. Desired outcomes

1. Weekday mornings produce a dated brief file, an SMS headline, and zero-or-more ledger-logged recommendations — with zero recommendations a valid, delivered result.
2. Fills placed in TastyTrade mark matching recommendations `taken` with no manual input; aged recommendations carry 30/90-day forward returns vs SPY.
3. A silent automation failure surfaces within 48 hours without the operator noticing it himself.
4. The desk reads Clarion (theses, regime, watchlists) but writes nothing outside `1mhf/`.

## 3. Target-state reference

Canonical: `Documents/1mhf-compression-analysis.md` §4 "Surviving target state" (2026-09-10), accepted by the operator ("keep going", 2026-09-10). This spec **preserves** that target and **elaborates** exactly the five items its §6 delegates to plan.spec: A7 mechanism, quality-bar home, wrong-data correction path, ledger schema detail, Monday-runtime witness. No target-state edit is required; §6 of that document sanctions these elaborations.

Upstream requirements: `Documents/proactive-ls-desk-prd.md` (2026-09-09, decisions resolved 2026-09-10) — acceptance checks A1–A8 govern.

## 4. Confirmed decisions

| Decision | Resolution | Evidence |
| --- | --- | --- |
| Folder and name | `1mhf/` at workspace root | the operator, S5 item 1 ("lets call the folder project 1mhf") |
| Brief time | Weekdays 5:30am ET | the operator, S5 item 2 |
| Web surface | The `/ledger` pattern: public page route + credential gate (see §5) | the operator, S5 item 3 ("use the zo ledger for inspiration since that has a simple user/login") |
| One ledger, one automation, one script | Per compression analysis cut rounds R1–R5 | the operator accepted the analysis ("keep going", 2026-09-10) |
| Quality bar + DEPLOYMENT-CHECKLIST binding | Delegated to Zo | the operator, S5 items 5–6 ("I trust your judgement") |
| **A7 mechanism** | Brief-age check added to the existing 7am ET health sweep automation | Forced by A7's own wording — "no alert is a no"; a passive page banner alerts nobody. Not a fork |
| **Wrong-data correction path** *(delegated resolution — veto welcome)* | New `corrected` lifecycle status: the erroneous recommendation is never edited or deleted; a correcting entry links to it and the next brief opens with the correction note | Under the S5 items 5–6 delegation; compression analysis §6.3 proposed exactly this as smallest resolution |
| **Automation model** *(delegated resolution — veto welcome)* | Claude Code BYOK Sonnet (`byok:0faee239-…`), the model every existing daily judgment automation uses; upgrade to Fable only if brief quality disappoints in the first two weeks | BYOK-only standing rule; dominant pattern across "Daily Clarion Portfolio Monitor", "TP Monitor", "Morning Monitor" |

Unresolved consequential decisions: **none.**

## 5. Current patterns and disposition

| Mechanism | Where inspected | Disposition |
| --- | --- | --- |
| Fill source + cost basis | `clarion/scripts/trade-ledger.py` (subcommands `sync`, `positions`, `lots --json` → `lots.json` serving `/ledger`) | **Reuse** — `desk.py` shells out to `trade-ledger.py sync`, then reads `portfolio.duckdb` read-only for fills |
| Scored-signal ledger | `clarion/upside/ledger.json` + `Skills/clarion-upside-vet/scripts/vet.py` (`fwd_30d_pct`, `fwd_90d_excess_pct` vs SPY, `px_on_or_after` yfinance scoring) | **Extend** — same scoring fields and SPY-excess method; adds lifecycle statuses and immutability (new schema, new file, per PRD §5) |
| Credential gate | `/api/ledger` route: `X-Ledger-Auth` basic credential, `timingSafeEqual`, hardcoded `LEDGER_USERS`; `/ledger` page: sessionStorage token + login form. Note: `/ledger` is `public=True` — "private" here means credential-gated, not Zo-private | **Reuse** — same mechanism, same user/password pairs, so one login covers both pages |
| Live-file API | `/api/ledger` reads workspace JSON at request time (no build, no upload) | **Reuse** — `/api/1mhf` reads `1mhf/` files the same way |
| Daily judgment automation | "Daily Clarion Portfolio Monitor Update" (weekday RRULE, BYOK Sonnet, step-numbered instruction, script-first-then-judge shape) | **Reuse** — same shape for the desk automation |
| Alert-only monitor | "Run Clarion Zo Space Page Health Sweep" (daily 7am ET, SMS only on failure) | **Extend** — one added step: brief freshness (the A7 sentinel) |
| Conflict source | Thesis YAML frontmatter (add/trim zones), read pattern proven in `trade-ledger.py verify` | **Reuse** — read-only for A8 conflict surfacing |
| Deterministic-script-under-LLM | Compression analysis R8 (refuted zero-based challenger; thesis-monitor `last_reviewed` counterexample) | **Introduce** — the two-layer rule below is this build's one new pattern, recorded in the target-state doc (R8) |

## 6. Context

The desk exists because idea flow currently equals the operator's attention. The build is small on purpose; its trust model is not. Four named mechanisms carry it:

**The two-layer rule.** `desk.py` is the only writer of `ledger.json`. The LLM proposes; the script validates, stamps, and writes. A recommendation the script rejects (missing A1 fields) does not exist. This is the surviving principle of compression cut R8.

**The lifecycle ledger.** One entry per idea, one file: status `raw → researched → recommended → taken | passed | expired | corrected`. Fields written at the `recommended` transition are immutable afterward; later events append to the entry's `history[]`. Corrections follow the confirmed path in §4 — append, never amend.

**The fill match.** A recommendation is `taken` when a TastyTrade fill matches its ticker and direction inside its validity window (default 10 market days, per-recommendation override allowed); unmatched windows expire to `passed`. Matching runs in the deterministic preamble of every daily run — A3's no-manual-marking lives here.

**The freshness sentinel.** The 7am ET health sweep gains one check: on a weekday, if no `1mhf/briefs/` file is dated today, SMS the failure. Brief at 5:30, sentinel at 7:00 → a dead automation is surfaced the same morning, within A7's 48-hour bound; the seeded two-day disable test trips it twice.

## 7. The build

```
1mhf/
├── ledger.json          # lifecycle ledger — desk.py is the only writer
├── themes.md            # X-scan themes; the operator edits directly; seeded per PRD
├── inbox.md             # ad-hoc "look at this" drops; drained into ledger as raw ideas
├── briefs/YYYY-MM-DD.md # derived, disposable; written even on zero-rec days
├── scripts/desk.py      # deterministic layer
└── SKILL.md             # desk doctrine — evergreen owner of the quality bar
```

**`desk.py` subcommands** (run with `/usr/local/bin/python`):

- `sync` — `trade-ledger.py sync`, then fill-match open recommendations (the fill match), expire lapsed windows
- `score` — compute missing 30/90-day forward returns vs SPY for aged `recommended+` entries (vet.py's method)
- `idea --json` — append a `raw` idea (source: `x-scan | screen | inbox | book-review | operator`)
- `recommend --json` — validate A1 fields (ticker, direction, `sizing_pct_book`, rationale, falsifiable invalidation, `data_as_of`), stamp `created_at`, write; reject otherwise
- `correct --id --json` — the correction path
- `status` — machine-readable digest for the automation and `/api/1mhf`: open recs, matches, scores, conflicts vs thesis zones (A8 join), last-brief age

**Ledger entry fields** (superset of the upside ledger's): `id`, `ticker`, `direction` (`long|short|exit|trim|hedge`), `status`, `source`, `created_at`, `recommended_at`, `price_at_rec`, `spy_at_rec`, `sizing_pct_book`, `rationale`, `invalidation`, `data_as_of`, `validity_days`, `thesis_conflict`, `fill` (matched fill ref), `fwd_30d_pct`, `fwd_30d_excess_pct`, `fwd_90d_pct`, `fwd_90d_excess_pct`, `history[]`.

**The automation** (one, weekdays 5:30am ET, BYOK Sonnet, replacing nothing):
1. Deterministic preamble: `desk.py sync && desk.py score && desk.py status`
2. Monday only, first: sourcing sweep — `x_search` per `themes.md` theme, read latest `clarion/watchlists/` (invoke clarion-value-screener first if >4 weeks stale — it is 5 weeks stale today), drain `inbox.md`; log ideas via `desk.py idea`
3. Judgment: against `status` output + regime + book, draft 0–N recommendations meeting the quality bar in `SKILL.md`; submit each via `desk.py recommend` (rejects are dropped or repaired, never forced)
4. Write `briefs/YYYY-MM-DD.md` — book and regime status always; recommendations, conflicts (A8), and any correction note as warranted; zero-rec days say so plainly (A4)
5. SMS one line via `send_sms_to_user`: date, rec count or "no recs", top item

**The page pair:** `/1mhf` (page, `/ledger`'s login + layout idiom, freshness banner from last-brief age) + `/api/1mhf` (API, credential gate, serves `desk.py status` digest + latest brief markdown + ledger scorecard). Validate per `clarion/ZO-SPACE-VERIFY.md` before delivery.

**The sweep edit:** one step appended to the 7am health-sweep instruction (the freshness sentinel).

**Build order** (each node independently verifiable): ① `desk.py` + schema + seeded `themes.md`/`inbox.md`/`SKILL.md`, with a synthetic-fill match test → ② page pair → ③ automation + sweep edit → ④ A7 seeded-disable test scheduled for a controlled window in week 2.

## 8. Acceptance criteria

*Functional*
- A1–A6, A8 mechanisms exist and are demonstrable on day 1: a dry-run brief produces ledger entries passing A1/A2; a synthetic fill flips a test recommendation to `taken` (A3); a zero-rec dry run still writes a brief (A4); `status` surfaces a manufactured thesis-zone conflict (A8).
- `desk.py recommend` rejects an entry missing any A1 field, with a non-zero exit.
- `/1mhf` renders the latest brief and scorecard behind the credential gate; wrong password → 401, no data.
- Monday-mode sourcing logs ≥1 idea per non-empty source on its first live run.

*Non-functional*
- The LLM never writes `ledger.json`, `themes.md` edits belong to the operator, and nothing outside `1mhf/` is mutated by the desk (Clarion coupling stays read-only).
- Recommendation-stage fields are immutable post-write; corrections append.
- The brief file's write timestamp is the Monday-runtime witness: if it slips past ~6:30am ET, restore the separate Sunday sourcing run per compression analysis R2's inverse.
- No new services, daemons, or repos; `zo:*` models never appear in the automation.

## 9. Scope / out of scope

**In scope:** everything in §7. **Out of scope** (per PRD §3): order execution, IBKR visibility, thesis authorship or kill-condition enforcement, backtesting, public track-record page (90-day gate), options/derivatives recommendations, tax logic.

## 10. Documentation impact

- `AGENTS.md` project layout + routing table: add `1mhf/` and its SKILL.md pointer (same change that lands the build).
- `1mhf/SKILL.md`: evergreen owner of the desk doctrine — quality bar (hard minimum now; tuned from taken/passed behavior at week 2), sizing conventions, DEPLOYMENT-CHECKLIST binding (binds where an active thesis exists; desk's own levels otherwise), correction path.
- Auto-memory: one note pointing at this spec and the two delegated resolutions.
- No Clarion doc changes — the boundary is read-only by design.

---

*the Principal · Founder and President, Clarion Intelligence Systems*
