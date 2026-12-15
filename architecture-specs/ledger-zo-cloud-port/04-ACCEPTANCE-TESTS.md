# 04. Acceptance tests

Golden files are in `reference/golden/`, captured 2026-12-11 09:25 ET from production (data through the 2026-12-10 close):

- `api-ledger.public.json`: the API response with no credentials.
- `api-ledger.authenticated.json`: the API response with valid credentials. Sensitive.
- `daily-report.sample.html`: a generated email body (from the 2026-12-09 run). Sensitive.

Headline values in the golden data, for a quick sanity check:

| Field | Value |
|---|---|
| `stats.as_of` | 2026-12-10 |
| `stats.trading_days` | 140 |
| `stats.returns.since_inception_pct` | −2.8884 |
| `stats.returns.sp500_tr_pct` | −4.2535 |
| `stats.returns.excess_vs_tr_pp` | 1.3651 |
| `stats.risk.n_obs` | 136 |
| `stats.risk.max_drawdown_pct` | −29.6896 (2026-09-21 → 2026-11-20) |
| Latest session 12-09 → 12-10 | Elendil −3.312%, S&P 500 TR −2.9097% |
| NLV (authenticated only) | 9,758.63 |
| Open positions | 35 |
| `transactions` rows | 485 |

## Test 1. Offline reproduction (no credentials needed)

```sh
cp -a data/portfolio /tmp/t/portfolio
cd code/pipeline
CLARION_DATA_ROOT=/tmp/t SP500_DB=$PWD/../../data/sp500/data.duckdb python trade-ledger.py lots --json
```

Pass: `/tmp/t/portfolio/lots.json` and `stats.json` equal the copies in `data/portfolio/` once `generated_at` is ignored. This passed on Zo Computer on 2026-12-11.

Caveats. `stats.json` needs internet access to Yahoo Finance. Index history is occasionally revised by the vendor, so if a benchmark figure differs in the fourth decimal place, compare the portfolio-side fields (`series.nlv`, `series.elendil_idx`, `returns.since_inception_pct`, `exposure`) exactly and the benchmark fields to two decimals. `wash_sales.as_of` is today's date and will differ on a later day.

## Test 2. Live fetch

With TastyTrade credentials set, run `python fetch.py`.

Pass: a new `portfolio/{ET date}.json` exists, `latest.json` points to it, `fetched_at` is within the last minute, `lots.json` and `stats.json` have fresh `generated_at`, exit code 0.

Warnings such as `possibly delisted; no price data found` for a few symbols come from the yfinance price overlay and are not failures. Confirm those symbols still appear in the snapshot with a `mark_price`.

## Test 3. Reconciliation

`python trade-ledger.py verify`

Pass: every row shows 0.00 between the Ledger and Broker columns and matching quantities. `NO THESIS` and `THESIS DRIFT` statuses are expected without thesis files and are not failures.

## Test 4. API auth matrix

| Request to `/api/ledger` | Expect |
|---|---|
| no auth header | 200, `authorized: false`, `positions: []` |
| `x-ledger-auth: base64("operator:wrong")` | 401 |
| `x-ledger-auth: base64("operator:<password>")` | 200, `authorized: true`, 35 positions (on golden data) |
| `x-ledger-auth: base64("OPERATOR:<password>")` | 200 (usernames are case-insensitive) |
| valid user whose password variable is unset | 401 |

Pass also requires both 200 responses to match the golden files structurally (same keys at every level).

## Test 5. Public payload leak scan

Walk every numeric value in the unauthenticated response.

Pass: no value has magnitude above 1,000; `allocation.nlv`, `allocation.cash` are null; `allocation.holdings`, `positions`, `closed`, `closed_lots`, `income` are empty; there is no `wash_sales`, `stats.trade_stats`, `stats.series.nlv` or `stats.daily.nlv_change`; `stats.provisional`, when present, has only `date`, `fetched_at`, `returns`. On the golden data the largest public number is about 230.

Also open the public page with the browser's network panel and confirm it makes exactly one data request, to `/api/ledger`, with no credentials.

## Test 6. Page

Compare against `reference/screenshots/` at 1280px and 375px wide.

- Public: no dollar sign appears anywhere except chart axis labels for growth of $100; sign-in form is inline near the bottom; no horizontal scroll on mobile.
- Wrong password shows "Incorrect username or password" inline and stays on the public view.
- Correct password reveals NLV, the position cards with lot tables, the wash-sale panel, realized trades and income, without a page reload losing them; closing the tab signs out.
- The freshness pill is green after a run and amber when the snapshot is more than 30 hours old.

## Test 7. Session behaviour across a day

- After the 10:00 run: `stats.as_of` is still the prior close; `stats.provisional` is populated; the page shows the amber "Intraday, provisional" line.
- After the 17:00 run: `stats.as_of` is today; `stats.provisional` is null; the provisional line is gone; `trading_days` rose by one.
- A run on a weekend or market holiday must not add a trading day.

## Test 8. Daily report

`python daily-report.py --check` exits 0 after a fresh fetch and 3 when the snapshot is more than 8 hours old. `python daily-report.py` prints a `SUBJECT:` line and writes an HTML file of roughly 10 to 15 KB. The delivered email body must be that HTML, and its day P/L must equal `stats.daily.nlv_change`.

## Test 9. Failure is loud

Revoke or blank the TastyTrade credential and trigger the snapshot job. Pass: the run is recorded as failed and the owner is alerted. Pause a schedule past a due time and confirm the missed-schedule alert fires.
