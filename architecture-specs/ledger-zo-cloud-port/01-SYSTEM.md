# 01. The system as it runs today

## Data flow

```
TastyTrade API ──► fetch.py ──► portfolio/YYYY-MM-DD.json  (+ .md summary, latest.json symlink)
                      │
                      └─► trade-ledger.py sync        ──► portfolio.duckdb : transactions
                          trade-ledger.py lots --json ──► portfolio/lots.json
                                   │
                                   └─► ledger-stats.py ──► portfolio/stats.json
                                            ▲
yfinance (^SP500TR, ^GSPC, ^IRX) ───────────┘   (fallback for ^GSPC closes: data/sp500 DuckDB)

load.py ──► portfolio.duckdb : portfolio_daily, position_daily   (audit history, not read by the page)

lots.json + latest.json + stats.json ──► GET /api/ledger ──► /ledger page
latest.json + lots.json + stats.json ──► daily-report.py ──► daily-report.html ──► email
```

One `fetch.py` run does the whole top half: it writes the snapshot, calls `trade-ledger.py sync` (last 7 days of transactions, idempotent by transaction id), then `trade-ledger.py lots --json`, which rewrites `lots.json` and triggers `ledger-stats.py`.

## Pipeline scripts (`code/pipeline/`)

All six must sit in the same directory. They locate each other with `Path(__file__).resolve().parent`.

| Script | Network | Reads | Writes |
|---|---|---|---|
| `fetch.py` | TastyTrade, yfinance | env secrets | `portfolio/{date}.json`, `{date}.md`, `latest.json`; then calls the ledger |
| `trade-ledger.py sync` | TastyTrade | env secrets | `transactions` table |
| `trade-ledger.py lots --json` | none | `transactions` table | `lots.json`; then runs `ledger-stats.py` |
| `trade-ledger.py verify` | none | ledger, `latest.json`, thesis files | stdout reconciliation table |
| `trade-ledger.py wash / realized / positions / csv` | none | ledger | stdout, `transactions.csv` |
| `ledger-stats.py` | yfinance | all snapshots, `lots.json` | `stats.json` |
| `load.py` | none | latest snapshot | `portfolio_daily`, `position_daily` tables |
| `query.py` | none | DuckDB | stdout |
| `daily-report.py` | none | `latest.json`, `lots.json`, `stats.json` | `daily-report.html`, prints `SUBJECT:` line |

Configuration by environment variable:

- `CLARION_DATA_ROOT`: parent of the `portfolio/` directory. Default `/home/workspace/clarion`.
- `SP500_DB`: path to the fallback S&P 500 DuckDB. Default `/home/workspace/historical-index-api/data/sp500/data.duckdb`.
- `CLARION_LEDGER_INCEPTION`: earliest date for a full transaction backfill. Default `2026-05-01`.
- `TASTYTRADE_CLIENT_SECRET`, `TASTYTRADE_REFRESH_TOKEN`.

Hardcoded constants worth knowing (in `ledger-stats.py`): `INCEPTION = "2026-05-15"` (first snapshot, performance start), `NON_EQUITY = {SGOV: tbills, TLT: treasuries, GLDM: metals, SLV: metals}`. The API route repeats the same category map; keep the two in sync.

Runtime today: Python 3.12.1 with the versions in `code/requirements.txt`. The date in `fetch.py` and `load.py` file names is the Eastern Time date, not UTC.

`trade-ledger.py verify` compares ledger cost basis against the broker and against investment thesis files in `$CLARION_DATA_ROOT/theses/`. Thesis files are not part of this bundle. Without that directory the thesis columns are simply empty; the ledger-versus-broker check, which is the one that matters for the page, still works.

## Data files (`data/portfolio/`)

- `YYYY-MM-DD.json`: one broker snapshot per day (the last run of the day overwrites). Shape: `{fetched_at, fetched_at_local, accounts: [{account_number, balances{net_liquidating_value, cash_balance, ...}, positions[{symbol, quantity, direction, mark_price, close_price, multiplier, unrealized_pl, unrealized_pl_pct, ...}], transactions_today[...], ...}]}`. `fetched_at` is UTC ISO 8601 and drives all session logic.
- `latest.json`: the newest snapshot. A symlink in production (`fetch.py` creates it); shipped here as a plain copy.
- `lots.json`: `{generated_at, positions[{symbol, qty, avg_cost, realized, lots[{opened, qty, price}]}], closed[], closed_lots[], total_realized, income[], total_income, wash_sales{as_of, symbols[...], cleared[...]}}`. Negative `qty` is a short.
- `stats.json`: `{generated_at, inception_date, as_of, provisional, trading_days, returns{}, risk{}, exposure{}, daily{}, recent_sessions[], monthly[], trade_stats{}, series{dates, nlv, elendil_idx, sp500_idx, sp500_tr_idx, net_pct, gross_pct}}`.
- `portfolio.duckdb`: tables `transactions` (485 rows, primary key `id`, the source of truth for lots), `portfolio_daily` (146), `position_daily` (3,486). Schema notes in `reference/zo-computer-skill/duckdb-schema.md`. This copy was compacted from 140 MB to under 3 MB with `COPY FROM DATABASE`; contents are unchanged.
- `transactions.csv`: flat export of the `transactions` table.
- `YYYY-MM-DD.md`: human-readable snapshot summaries. Not read by anything.

The transaction history cannot be rebuilt from a 7-day sync. Either seed the new system from `portfolio.duckdb` or run `trade-ledger.py sync --full` once with live credentials. The snapshot history cannot be rebuilt at all: the since-inception statistics depend on the dated snapshot files, so they must be carried over.

## Web layer (`code/web/`)

Deployed today on Zo Space (Bun + Hono API routes, Vite + React 19 pages, Tailwind 4). The page uses inline styles and hand-written SVG charts; it imports only `react`.

### `api-ledger.ts` → `GET /api/ledger`

Reads the three JSON files on every request. Behaviour by credentials:

| Request | Response |
|---|---|
| no `x-ledger-auth` header | 200, public payload |
| `x-ledger-auth` present, wrong | 401 `{error: "Unauthorized"}` |
| `x-ledger-auth` valid | 200, full payload |

`x-ledger-auth` carries `base64(username:password)`. Usernames are case-insensitive, passwords exact, compared with `timingSafeEqual`. A custom header is used because the Zo Space proxy consumed the standard `Authorization` header; the route still accepts `Authorization: Basic` as a fallback.

The public payload is built by removal, server side: `positions`, `closed`, `closed_lots`, `income` are emptied; `allocation` keeps only `segments` (category percentages) and `short_pct`; from `stats` it drops `trade_stats`, `series.nlv`, `daily.nlv_change`, and reduces `provisional` to `{date, fetched_at, returns}`. `wash_sales` is never sent publicly.

### `ledger.page.tsx` → `/ledger`

A public page. It always fetches `/api/ledger`. If `sessionStorage.ledger_auth` holds a token it sends it; a 401 clears the token and falls back to the public view. The sign-in form sits inline below the public statistics. Signing in stores the token for the browser session only.

Sections, top to bottom: freshness pill (green, or amber when older than 30 hours) → hero (public: since-inception return vs S&P 500 TR; signed in: NLV with day change) → Performance & risk (latest-session tiles, optional provisional intraday tiles, eight risk tiles) → growth-of-$100 chart → monthly table → equity exposure tiles and chart → allocation bar → (signed in only) summary cards, per-holding allocation, wash-sale panel, positions with lot tables, realized trades, income → methodology footnote.

Branding is "Elendil Labs" throughout. Internal field names such as `bench.clarion` are legacy and never displayed.

### `api-portfolio-benchmark.ts`

A legacy route that serves the site homepage. The ledger page calls it only when signed in, and only as a fallback when `stats` is missing. It depends on a separate index-data service. **Recommendation: do not port it.** Remove the fetch from the page; `stats.json` already carries everything.

## Schedules

See `reference/automations.md`. In short, all times Eastern, weekdays: 10:00 snapshot, 17:00 snapshot, 17:45 email report, 18:00 S&P feed update.
