# ZO-SPACE-VERIFY.md — Pre-Delivery Verification

**Purpose**: Before telling the operator a Zo Space page is done, run these checks. No exceptions.

> Rewritten 2026-08-20 (second pass, same day). The first pass added Check 0 after the
> DECK blank-tab bug. Working the leftover failure list then surfaced something worse:
> **`/rddt` was completely dead on the public site** and had been filed under
> "unknown severity". See "Why this file exists".

---

## The protocol

### Check 0 — Static validation (free, run it constantly)

```bash
python3 /home/workspace/Skills/clarion-thesis-write/scripts/validate-page.py --ticker TICKER
```

Milliseconds, no browser, exit 0/1. Proves:

- the tab machinery (`tabs`, `tab`, `setTab`, `tabStyle`) is actually **declared**
- every tab panel is reachable, and every panel has a tab that selects it
- the default tab renders **and** is re-selectable
- required sections for the page type are present
- the nav brand links home

Page type — `addhold` / `skip` / `etf` / `watchlist` / `macro` / `other` — is auto-detected.
Pass `--verdict` only to override.

### Check 1 — Render validation (before delivery, and after any tab-bar edit)

```bash
python3 /home/workspace/Skills/clarion-thesis-write/scripts/validate-page.py --ticker TICKER --render
```

Loads the page in a real browser, asserts it does not hit the error boundary, clicks
every tab, and measures the content unique to each panel. **This is the only check that
can catch a page that parses fine and is dead at runtime.**

### Check 2 — Look at it

```bash
agent-browser open http://localhost:3099/TICKER
sleep 3
agent-browser screenshot /tmp/page.png --full-page
```

Then `read_file` the screenshot. A screenshot proves layout, spacing, and overflow.
It proves nothing about the other tabs — that is Check 1's job.

### Check 3 — Data is live and links resolve

- Prices/metrics match yfinance, not a stale constant. Check `priceAsOf`.
- `curl -s -H "Accept: application/json" http://localhost:3099/api/thesis/TICKER` returns
  the fields the page reads, and they match the thesis file YAML.
- `get_space_errors` is clean for this route.
- Homepage registry updated: `curl .../api/theses-list | grep TICKER`.

### Sweep everything

```bash
validate-page.py --all                        # static, ~1s for all 52 routes
validate-page.py --all --render               # + browser, 3-5 min
validate-page.py --all --render --quiet-if-clean   # cron mode: silent unless broken
```

`--all` covers **every** route, not just thesis pages. Non-thesis routes (`/letter`,
`/ledger`, `/glossary`, `/welcome`, `/sp500`, `/talk`, the SA pages, `_home`) are exempt
from the section/brand/tab contracts but still get the declaration and error-boundary
checks. Excluding a route from the sweep outright is how a page dies unnoticed — that is
the entire reason this file exists, so do not "tidy" routes back out of it.

### Testing the checker itself

```bash
Skills/clarion-thesis-write/tests/selftest.sh
```

Three fixtures — a dead page, a blank-tab page, and a known-good page — assert the
checker still catches both production bug classes without failing a healthy page.
**Run it after any edit to `validate-page.py`.** A checker nobody tests is a checker
that silently rots, which is what happened when two workspace rules pointed at a
`validate-page.py` that did not exist.

Automation **"Clarion Zo Space Page Health Sweep"** runs both daily at 7am ET and only
SMSes on exit 1. That automation is the answer to "how long was RDDT dead?" — the honest
answer was *nobody knew*, because nothing checked pages that were not being edited.

---

## Reading the output

`[FAIL]` always means **the page is broken**. Fix before delivering.
`[WARN]` means the page works but a panel is sparse (< 200 chars of its own content).
Warnings do not affect the exit code and must not be treated as breakage.

This separation is deliberate. SYF's Valuation panel renders 27 characters
(`BEAR $58 BASE $92 BULL $118`) — thin, but genuinely rendered. Failing it would train
everyone to skim the output, and a skimmed checker is indistinguishable from no checker.

---

## Why this file exists

**DECK, 2026-08-20 — the blank tab.** The page derived tab ids from labels at click time
while the render guards still used the template's literal ids:

```tsx
const [tab, setTab] = useState("thesis");                 // default id
const tabs = ["Core Thesis", "SEC Evidence", ...];
onClick={() => setTab(t.toLowerCase().replace(/ /g,""))}  // emits "corethesis"
{tab==="thesis" && ( ... )}                               // guard expects "thesis"
```

On load `"thesis"` matched its guard, so the panel painted and the screenshot looked
perfect. Clicking Core Thesis set `"corethesis"`, matched nothing, and the panel went
blank. **A human clicking one tab found what the screenshot could not.**

Generalisable lesson: *a check that only exercises the default state cannot catch a
defect in a non-default state.*

**RDDT, 2026-08-20 — the dead page.** The component referenced `tabs`, `setTab` and
`tabStyle` and declared none of them. React threw `tabs is not defined` and rendered an
error boundary. Every visitor to `https://cis.zo.space/rddt` saw "Something went wrong."

The failure that matters is not the missing declarations — it is that the first version
of this checker reported RDDT as *"tab shape unrecognized — verify by hand"*, one line
in a list of eleven failures of which **ten were false positives**. Buried in noise, it
was filed under cosmetic and left alone.

Generalisable lesson: *a checker that cries wolf does not merely get ignored — it
actively camouflages the one real defect.* Calibration is a correctness requirement,
not polish.

The ten false positives, all since fixed in the checker:

| Reported | Reality |
|---|---|
| ADBE, BABA, COIN, JD, NFLX, meta, TCEHY — "nav brand not an anchor" | All correctly linked. The regex `<a[^>]*href="..."[^>]*>\s*BRAND` broke on `>` inside `onMouseEnter={e => ...}`, on a `‹ ` prefix, and on a nested `<span>`. Now walks back from the brand text to its enclosing tag. |
| SYF — "no matching useState declaration" | Numeric-index tabs (`useState(0)`, `tab === 0`). Now recognized as shape D. |
| TEAM — "missing Core Thesis / Position Mgmt / Screener" | A watchlist page saying "Why I'm Watching". Now an accepted alias. |
| TCEHY — "missing SEC Evidence" | Hong Kong filer; carries "HKEX Evidence". Now an accepted alias. |
| TLT — "missing SEC Evidence, Screener" | Macro instrument; no 10-K and no company screener. Now its own page type. |
| dram — "footer renders literal `·`" | Renders `·` correctly. Was never true. |

---

## Preventing the bug rather than catching it

Both canonical templates already do the safe thing and should not be "tidied":

- `zo-space-page-template.tsx` iterates explicit ids and maps to labels at render.
- `zo-space-page-template-skip.tsx` uses `[id, label]` tuples.

Broken pages drifted off the templates via hand-edits that migrated the tab bar without
migrating the guards. **When editing a tab bar, change the ids and the guards in the same
edit, then run Check 0.**

## Tooling note: do not trust `agent-browser snapshot` for post-click state

`snapshot` serves a cached accessibility tree that does not reliably reflect state after
a click. During this work it reported four identical panels on a page whose tabs were in
fact working correctly, and nearly produced a false bug report. `agent-browser eval`
reads the live DOM. The `--render` layer uses `eval` only, for that reason.

## Known state (2026-08-20, after the sweep)

- Static + render sweep: **52/52 routes clean**, one WARN (SYF thin panels).
- Checker self-test: **3/3 passing.**
- `/rddt` restored — was serving an error boundary to every visitor; the missing
  `tabs` / `setTab` / `tabStyle` declarations were rebuilt from the surviving panel
  guards, and all four tabs verified switching on the public site.
- Exempt from section/brand/tab contracts (still declaration- and render-checked):
  `_home`, `elendil-preview`, `glossary`, `ledger`, `letter`, `sa-:ticker`, `sg`,
  `situational-awareness`, `situational-awareness-methodology`, `sp500`, `talk`,
  `ttd-v2`, `welcome`.

### Open items for the operator

- **`ttd-v2`** is a publicly reachable draft duplicate of `/ttd`. Keep or delete?
- **SYF** panels are genuinely sparse — Valuation renders 27 characters
  (`BEAR $58 BASE $92 BULL $118`), Position Mgmt 155, Screener 173. Compare DECK's
  Valuation at 1526. Renders correctly; the content is just thin.
