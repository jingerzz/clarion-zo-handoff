# 03. Porting to Zo Cloud

Written from the Zo Cloud docs (https://www.zo.computer/docs, index at `/docs/llms.txt`) as read on 2026-12-11. **Nothing here has been deployed.** Statements marked *verify* are assumptions the docs did not settle.

## Why move

On Zo Computer every scheduled run is an LLM chat session whose only job is to execute a script. Three times (July, August, December 2026) the platform silently stopped those sessions and the ledger went stale for days with no alert. Zo Cloud schedules can invoke a Function directly, with no model in the path, and publish `schedule.missed` and `schedule.delayed` events.

## Resource mapping

| Today (Zo Computer) | Zo Cloud |
|---|---|
| Python scripts on a persistent disk | A managed **Machine** (persistent disk, stops when idle, wakes on call), or **Functions** |
| Automations (LLM sessions on an rrule) | **Schedules** (iCalendar `RRULE` + IANA timezone) → `zo.events.schedule.due@v1` → **subscription** → **Function** |
| Secrets as environment variables | **Connections** created with `values`; delivered to machines via `credentials`, to Functions via `credential_slots` / `context.credentials` |
| JSON files read by the API route | Files on the machine, or **Knowledge** files, or **Postgres** rows |
| Zo Space page + Hono API route | **Website** (`<slug>-<workspace>.zo.site`) with routes to an HTTP **Function**, a machine port, or a Knowledge folder |
| Gmail integration sends the report | No built-in equivalent found in the docs. Needs a mail connection (*verify* the connection catalog) |
| Silent failure | Subscribe to `schedule.missed` / `schedule.delayed`; see the Failure triage and Automatic cutoff patterns |

Relevant limits from the docs: Functions run Python 3.12 or Node 22, up to 29 minutes, source archive up to 100 MiB with dependency files at the archive root. HTTP routes cap request and response at 1 MiB and 60 seconds (the full ledger payload is about 136 KB). `zo.machine.exec` allows 120 seconds per call. Knowledge text files up to 4 MiB per create call. Website routes default to `authenticated` (Zo sign-in); `"access": "public"` opens them.

## Recommended design: one small machine, thin Functions around it

This keeps the proven code and file layout intact, which is the lowest-risk way to get an identical ledger.

**Machine "ledger-worker"** (smallest configuration, `idle_stop_enabled: true`, `auto_wake: true`)

- Image: a Python 3.12 base. Install `code/requirements.txt`.
- Lay out the disk as:
  ```
  /srv/ledger/pipeline/      ← code/pipeline/*
  /srv/ledger/data/portfolio ← data/portfolio/*
  /srv/ledger/data/sp500/data.duckdb
  ```
  with `CLARION_DATA_ROOT=/srv/ledger/data` and `SP500_DB=/srv/ledger/data/sp500/data.duckdb` in the machine's plain `environment`.
- TastyTrade secrets: one connection with `values` `TASTYTRADE_CLIENT_SECRET` and `TASTYTRADE_REFRESH_TOKEN`, granted to the machine and mapped in `credentials` to those same variable names.
- Take a machine snapshot after seeding. The dated broker snapshots are irreplaceable; also copy `data/portfolio/` to Knowledge on each run as a backup.

**Function "ledger-run"** (Python, `invoke` entrypoint, no secrets of its own)

Input `{job: "snapshot" | "report" | "sp500"}`. Calls `zo.machine.exec` through `context.zo`:

- `snapshot`: `python fetch.py && python load.py && python trade-ledger.py verify`. A normal run takes well under 120 seconds; if it ever does not, start it with `nohup` and poll, as the Machines guide describes.
- `report`: `python daily-report.py --check` (exit 3 means the snapshot is over 8 hours old: run `snapshot` first), then `python daily-report.py`, then send `daily-report.html`.
- `sp500`: `python update_indices.py`. Optional; see below.

Fail the run (raise) on a non-zero exit, on any ledger-versus-broker difference in `verify`, or when `latest.json` is not newer than the run start. A failed run is then visible in logs and to a failure subscriber.

**Schedules** (timezone `America/New_York`, `FREQ=WEEKLY;BYDAY=MO,TU,WE,TH,FR`), each with a subscription to `ledger-run` and its `data` naming the job:

| Time | Job |
|---|---|
| 10:00 | snapshot (intraday) |
| 17:00 | snapshot (close) |
| 17:45 | report |
| 18:00 | sp500 (optional) |

Add subscriptions on `schedule.missed` and `schedule.delayed` for the two snapshot schedules, routed to whatever alerts the owner.

**Website "ledger"**, two public routes:

- `/api/ledger` → HTTP Function that reproduces `code/web/api-ledger.ts`. Node 22 is the natural target since the route is already TypeScript on the Fetch API; replace the three `readFileSync` calls with reads of the machine files (or of Knowledge copies, so a page view does not wake the machine). Passwords from a connection bound to credential slots.
- `/` → the built page. `ledger.page.tsx` is a single React component with no dependencies beyond `react`; build it to static HTML/JS with Vite and serve it from a Knowledge folder route, or from the same Function.

Both routes must be `"access": "public"`. The page's own username/password gate is the access control for position detail, and it must keep working for people who have no Zo account.

*Verify:* whether a Website forwards custom request headers such as `x-ledger-auth` to a Function (the docs say cookies are forwarded and Zo auth cookies are reserved). If `Authorization` passes through untouched, either header works; the route accepts both.

*Verify:* outbound internet from machines and Functions to `api.tastyworks.com` / `api.tastytrade.com` and Yahoo Finance.

### Serving without waking the machine

For fast page loads, have the `snapshot` job finish by copying `lots.json`, `stats.json` and the latest snapshot into a Knowledge folder (three small text files, far under the 4 MiB limit). The API Function then reads Knowledge only. This is the "Live review page" pattern in the docs.

## Alternative: fully serverless

Move state into Postgres (transactions, snapshots as JSONB, derived JSON) and run the pipeline inside Functions. It removes the machine but means rewriting every file read and the DuckDB queries in `trade-ledger.py`. Do this later, if at all, and only after the machine-based port passes the acceptance tests. The DuckDB file is under 3 MB, so a middle path also works: a Function that downloads the DuckDB file from Knowledge, runs the unchanged scripts in its temp directory, and uploads the results. *Verify* that Functions have a writable temp directory.

## Things to drop or simplify in the port

- `api-portfolio-benchmark.ts` and the page's call to it (see `docs/01`).
- The local S&P feed (`code/sp500-feed/`, `data/sp500/`). It is only a fallback for dates yfinance lacks, which has mattered once. Keeping the seeded DuckDB file without updating it is acceptable; updating it nightly is optional.
- The thesis-file columns in `verify`.

## Daily email

`daily-report.py` writes a complete HTML body and prints `SUBJECT: ...`. Today it is sent through a Gmail integration from, and to, the owner's Elendil Labs address. On Zo Cloud pick one: a Gmail API or SMTP credential in a connection used by the `report` job, or a transactional mail API. Send the HTML exactly as generated. A past failure sent a file path as the body instead of the file contents; assert the body length before sending.

## Open decisions for the owner

1. Hostname: the default `ledger-<workspace>.zo.site` or a custom domain, and whether https://cis.zo.space/ledger should then redirect.
2. Whether to keep the same two logins and passwords or issue new ones.
3. Which mail route to use for the daily report, and the recipient address.
4. Cutover: run both systems in parallel for a week and compare `stats.json` daily, then pause the five Zo Computer automations. Both can safely pull from TastyTrade at once; the sync is read-only and idempotent.

## Suggested build order

1. Create the machine, install dependencies, seed code and data, run acceptance test 1 (offline reproduction).
2. Add the TastyTrade connection, run `fetch.py` once by hand, run acceptance tests 2 and 3.
3. Deploy `ledger-run`, invoke each job by hand.
4. Deploy the API Function and Website, run acceptance tests 4 to 6.
5. Create schedules and missed/delayed alerts. Watch two full trading days.
6. Wire the email. Then cut over.
