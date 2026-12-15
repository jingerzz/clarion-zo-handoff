# 05. Operations and known traps

Every item here cost time in production between May and December 2026.

## Scheduling

- **Silent outages are the main operational risk.** On Zo Computer the scheduler disabled the jobs without notice three times. The only tell was the page's "Last refreshed" time ageing. On Zo Cloud, alert on missed and delayed schedule events and on failed runs, and keep the freshness pill.
- **Recovering a missed close.** A fetch made before 09:30 ET the next trading morning is classified as the prior session's close, because marks have not moved. This is how the 2026-12-10 close was recovered on 12-11. After 09:30 the missed close is gone for good; the statistics then treat the gap as a multi-day observation, which is handled correctly but loses a data point.
- **Weekends and holidays.** Running on them is harmless. The classifier maps or drops those snapshots.
- **Order matters.** The email at 17:45 assumes the 17:00 snapshot landed. It checks freshness itself and refreshes if needed; keep that check.

## Data sources

- **TastyTrade marks go stale after hours.** The API's `mark` is often empty and `close_price` can be the previous day's close. `fetch.py` overlays yfinance closing prices on equity positions. If the overlay fails for a symbol it keeps the broker mark and prints a warning. Never drop a position because a price lookup failed.
- **Account NLV comes from the broker balance**, not from summing marks. The two can differ by tens of dollars; the broker figure is the record.
- **TastyTrade day-P/L fields are unreliable.** Use the snapshot series.
- **Transaction sync window is 7 days.** After an outage longer than that, run `trade-ledger.py sync --days N` or `--full` before rebuilding lots.
- **yfinance is unauthenticated and occasionally rate-limited or empty.** `ledger-stats.py` exits non-zero if it gets no S&P data at all; treat that as a failed run and retry, do not publish partial statistics.
- **Use `^SP500TR` and `^GSPC`.** Not SPY.

## Code

- **Keep the six pipeline scripts in one directory.** `trade-ledger.py` once ran through a symlink from another folder, looked for `ledger-stats.py` beside the symlink, swallowed the error, and left the statistics stale every evening for weeks. The lookup now uses `Path(__file__).resolve()`. If you split the files, a failure to find a sibling must raise.
- **One copy of each script.** Two diverged copies of `trade-ledger.py` once caused a rebuild to drop the income and realized-trade data.
- **Dates are Eastern Time.** Snapshot file names, wash-sale dates and session logic all use ET. The server clock today is UTC.
- **The category map exists in two places** (`NON_EQUITY` in `ledger-stats.py`, `CATEGORY` in the API route). SLV is classed with GLDM as a monetary metal by the owner's decision. Change both together.
- **The Python used matters.** On Zo Computer only `/usr/local/bin/python` has the `tastytrade` package. On a fresh environment, install from `code/requirements.txt` and use one interpreter for everything.

## Web

- **Gate at the API.** Hiding fields in the page is not access control. The public page once still fetched a second endpoint that carried NLV; it rendered nothing but was visible in the network panel.
- **Proxies can eat `Authorization`.** The login failed on the public hostname while working locally for that reason; hence `x-ledger-auth`.
- **Passwords live server-side only** and must never be in the page bundle.
- **No rate limiting on login attempts today.** Passwords are strong and comparison is constant-time. Adding a limit in the port would be an improvement.
- **The page is indexable by search engines.** Unchanged from production; say so to the owner if the new host differs.

## Things that look like bugs and are not

- `stats.as_of` lags `marks_fetched_at` during market hours. Intended; see provisional reads.
- Gross exposure above 100% and negative `return_on_avg_net_deployed_pct`. The book currently runs large shorts.
- `verify` reporting many "discrepancies" that are all `NO THESIS` or `THESIS DRIFT`.
- Snapshot files for market holidays exist in `data/portfolio/`. The statistics ignore them.
