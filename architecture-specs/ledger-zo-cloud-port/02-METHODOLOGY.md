# 02. Methodology: rules that must survive the port

Each rule below exists because the simpler version produced a wrong number in production. The code in `ledger-stats.py` and `trade-ledger.py` implements all of them; port the code, do not re-derive it.

## Returns and benchmark

- Portfolio return is raw change in net liquidating value from the first snapshot (2026-05-15). This equals a time-weighted return only because there have been no deposits or withdrawals. **If the owner ever adds or removes cash, the calculation must change.** Add a guard that flags any `Money Movement` transaction that is not a dividend, interest or fee.
- Primary benchmark is the S&P 500 **total return** index, yfinance `^SP500TR`. The portfolio's NLV includes dividends received, so a price-index comparison would flatter it.
- The S&P 500 price index (`^GSPC`) is shown as a secondary figure. It comes from yfinance first; the local DuckDB feed fills only dates yfinance lacks.
- Risk-free rate is the 13-week T-bill, yfinance `^IRX`, averaged over the period.

## Mapping snapshots to trading sessions

A snapshot's session is decided from `fetched_at` converted to Eastern Time (`classify_session`):

| Fetch time (ET) | Treated as |
|---|---|
| Weekday, 16:00 or later | that day's close |
| Weekend, or weekday before 09:30 | the prior weekday's close |
| Weekday, 09:30 to 16:00 | provisional (intraday) for that day |

Then:

- Sessions that are not on the S&P calendar (market holidays) are dropped.
- When several snapshots map to one session, the earliest post-close fetch wins.
- Provisional snapshots feed **no statistic**. They appear only as the signed-in NLV and the labelled "intraday, provisional" read.

Never classify by UTC clock time or by the snapshot's file name. An earlier UTC-based rule silently dropped every snapshot fetched after 8pm ET.

## Provisional intraday read

When the latest snapshot is intraday, `stats.provisional.returns` pairs that NLV with the yfinance **1-minute bar at or just before the fetch time** for `^SP500TR` and `^GSPC`. A "last quote" lookup is wrong: a rebuild at 4:30pm would pair a 10am NLV with the closing index. If 1-minute bars are unavailable it falls back to the last quote and labels the source. The block disappears when a post-close snapshot lands.

## Risk statistics

- Volatility, beta, correlation, up/down capture and downside deviation use only **single-session** return observations. Multi-day gaps from missed runs are excluded from this sample.
- Sharpe = (annualized geometric return over the full period − T-bill) ÷ annualized volatility. Sortino likewise over annualized downside deviation. The return side is always the full period, never the mean of the sampled days. Missed-run gaps once held more than half the track record's return, and a sampled-mean Sharpe swung twofold depending on which days were missing.
- Max drawdown is peak-to-trough on session closes.
- The page states that ratio statistics on a short record carry wide error bars. Keep that caveat.

## Exposure and allocation

- Equity exposure counts every position except SGOV (T-bills), TLT (Treasuries), GLDM and SLV (monetary metals). VXX and all shorts count as equity.
- Net = (equity longs − shorts) ÷ NLV. Gross = (equity longs + shorts) ÷ NLV.
- The allocation bar's denominator is cash plus long holdings, not NLV, and is labelled that way. Shorts are reported separately as a percentage of NLV.

## Lots, realized P/L, income

- Lots are FIFO per symbol, built from the `transactions` table. Shorts are lots with negative quantity. A symbol can flip from short to long.
- Every FIFO close is recorded in `closed_lots` with its realized P/L. `total_realized` is their sum.
- Dividends are reported separately as income and are not blended into realized P/L. A dividend paid while short a stock is negative income.

## Wash sales

`derive_wash_sales` matches each loss sale to purchases 30 days before or after it, share for share, moves the disallowed loss into the replacement lot's basis and carries the holding period. For each affected symbol `lots.json` carries plain-language `facts` and a status. The page explains the central point: a closed 30-day window prevents new washes but does not reverse one already triggered. Dates use Eastern Time.

## Public versus private

The rule is enforced at the API, not in the page. The public payload must contain no dollar amount and nothing from which account size can be derived. The check used in production: walk every numeric value in the public JSON and confirm none is an account-scale dollar figure. Today the largest public number is a gross-exposure percentage near 230. Anything in the thousands is a leak.

## Daily change

Day P/L everywhere (page and email) is NLV minus the prior session's close from the snapshot series. Do not use TastyTrade's own day-P/L fields; they carry stale marks.
