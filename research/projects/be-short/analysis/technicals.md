# BE — Technical read

As of 2026-08-20 close. Price $202.48. Data: yfinance, 2,029 daily bars.

---

## Trend

| Indicator | Value | Position |
|---|---|---|
| Close | $202.48 | — |
| SMA20 | $211.05 | −4.1% **below** |
| SMA50 | $242.89 | −16.6% **below** |
| SMA100 | $242.39 | −16.5% **below** |
| SMA200 | $186.28 | +8.7% **above** |
| SMA200 slope (20d) | **+5.9%** | still rising |
| SMA50 slope (20d) | −10.6% | rolling over |

Price is below the 20/50/100 and above a **rising** 200. That is a correction inside an
uptrend, not a confirmed downtrend. The 50 rolling over while the 200 still climbs is the
classic pre-breakdown geometry — but the breakdown has not happened. The 200-day at $186 is
the line that matters; it has not been tested since the advance began.

## Momentum

| | |
|---|---|
| RSI(14) | **42.9** — neutral, not oversold, no bearish divergence confirmed |
| MACD | −5.50, signal −6.22, histogram **+0.72** |
| MACD state | histogram has turned **positive** — a bullish crossover is pending, not a bearish one |

Momentum is not confirming a short here. RSI at 42.9 has room in both directions and MACD is
curling up from below.

## Structure since the June top

| Date | Level |
|---|---|
| Jun 22 2026 | high **$349.99** — 52-week high (close $345.85) |
| Jul 21–23 | high $229.90 |
| Aug 5–7 | high $249.45 |
| Aug 12–17 | high **$253.31** |
| Aug 20 close | $202.48 |

Lows: Jul 29 **$157.33** → Aug 20 **$197.33**.

Read: lower highs off the June peak, but a **materially higher low**. That is a compression /
coiling pattern, not distribution. Bears own the highs; bulls own the lows. Whoever breaks
first gets the move. $157 is the line that confirms the short; $253 kills it.

Current drawdown: **−41.5%** from the June high. Still **+355%** off the Aug 2025 low of $44.51.

## Volatility — the disqualifying number

| | |
|---|---|
| ATR(14) | **$23.38 = 11.5% of price, per day** |
| Realized vol, 30d annualized | **131%** |
| Realized vol, 90d annualized | 124% |
| Beta | 3.83 |

This is the single most important fact for position sizing. An 11.5% average daily range means
a two-ATR adverse move is −23% *within normal behavior*. The event tape confirms it:

| Date | Move | Note |
|---|---|---|
| Jul 21 | **+14.8%** | |
| Jul 24 | −14.9% | |
| Jul 28 | −11.3% | Q2 earnings, 29.4M shares |
| Jul 29 | −1.9% | 44.3M shares — capitulation volume |
| **Jul 30** | **+26.5%** | 35.3M shares — the squeeze |
| Aug 12 | +12.3% | |
| Aug 18 | −10.0% | |

A single session (Jul 30, +26.5%) would have destroyed a naive short entered a day earlier at
the lows. The Crossroads report describes that sequence accurately as a forced-seller
liquidation followed by a technical unwind.

## Volume

20-day average 17.2M vs 90-day 13.4M (**+28%**). But the last five sessions are 12.2 / 10.6 /
15.4 / 10.3 / **9.4M** — volume is *falling* into the current decline. Distribution without
volume expansion is drift, not breakdown.

## Short mechanics

| | |
|---|---|
| Shares short | 20.36M (prior month 19.35M — **rising**) |
| Short % of float | **7.87%** |
| Short ratio (days to cover) | **1.2** |
| Float | 289.0M |
| Institutional ownership | 86.0% |

Short interest is meaningful and growing, but 1.2 days to cover means this is **not** a
mechanically squeezable float — average daily volume is large enough to unwind the position
quickly. The July 30 squeeze was momentum and forced-seller mechanics, not borrow scarcity.
Borrow cost not verified here; check the actual rate before any structure — it is the missing
input.

## Options — puts already price the thesis

ATM implied vol **84–96%** across expiries.

| Structure | Cost | % of spot | Breakeven | Required move |
|---|---|---|---|---|
| Sep 18 200P | $17.85 | 8.8% | $182.15 | −10.0% |
| **Nov 20 200P** | $34.20 | **16.9%** | $165.80 | **−18.1%** |
| Nov 20 150P | $12.20 | 6.0% | $137.80 | −31.9% |
| Jan 15 175P | $29.00 | 14.3% | $146.00 | −27.9% |
| Jan 15 150P | $18.02 | 8.9% | $131.98 | −34.8% |

The Nov 20 expiry is the one that spans the Nov 10 export-control catalyst. An ATM put there
costs 16.9% of spot — you need an 18% decline just to break even on a three-month hold. Put/call
open-interest ratio at Nov 20 is 1.21 and at Jan 15 is 1.36, so the put side is already the
crowded side at those expiries.

**The market is not asleep on this.** Whatever edge the Crossroads thesis carries, a large
portion of it is already in the vol surface.

## Levels

| Level | Significance |
|---|---|
| $253 | Aug 12–17 high — invalidates the lower-high sequence |
| $242 | SMA50 — first overhead resistance |
| $211 | SMA20 |
| **$202** | current |
| $197 | Aug 20 low — near-term pivot |
| **$186** | **SMA200, rising — the decision line** |
| $157 | Jul 29 low — breakdown confirmation |

## Technical verdict

**No clean short entry here.** Price is mid-range in a compression between $157 and $253,
sitting above a rising 200-day, with RSI neutral and MACD curling bullish. Entering short at
$202 means taking a position in the middle of the coil with an 11.5% daily ATR against you.

The technically disciplined trigger is a **close below $186** (the rising 200-day) — that
converts the pattern from correction-in-uptrend to trend break and puts $157 in play. Above
$253, the lower-high sequence is broken and the thesis needs to wait for the next print.

Note the stock-signals engine returns **no active signal** — it is long-only, so absence of a
signal is expected and is not evidence for the short.

---

*Technical levels are tactical and inform WHERE, never WHETHER. Position sizing and any trade
must clear `clarion/DEPLOYMENT-CHECKLIST.md`. Backtest-derived signals, limited live
validation — historical evidence, not investment advice.*
