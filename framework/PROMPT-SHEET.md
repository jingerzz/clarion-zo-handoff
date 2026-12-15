# Clarion Prompt Sheet

A copy-paste friendly set of prompts for using the Clarion Intelligence System through Zo chat. Designed so non-technical users can run the full investment workflow without writing code or knowing which skill/persona to invoke — Clarion's routing rules handle that automatically.

---

## How to use this sheet

- **Copy a prompt verbatim** into the same Zo chat thread.
- **Replace `TICKER`** with the actual ticker symbol (e.g., `ARM`, `ADBE`).
- **Where you see "2 turns"**, run turn 1, wait the suggested time, then paste turn 2 **into the same chat thread**. Persona context only persists within a single chat.
- **For pre-indexed tickers**, you can skip turn 1 and go straight to turn 2. To check what's already indexed, ask: `What tickers do I already have SEC filings indexed for?`
- **Never wait inside a single turn.** If something will take more than ~5 minutes, split it across turns.

---

## Category 1: Understand the market & regime

These are all fast (~30s–1 min, single turn).

### Daily market check
```
What's the market regime right now? Give me the color (Red / Orange / Green), breadth signal, and the current equity hurdle rate.
```

### Stocks vs T-bills decision
```
Should I be putting new money into stocks or T-bills right now? Use the expected-return framework and give me a clear verdict for the Value bucket allocation.
```

### Market color, one paragraph
```
Summarize what SPY, TLT, and RSP are doing this week and what it means for risk-on vs risk-off positioning.
```

### Hurdle rate for new positions
```
What hurdle rate should I use for any new equity position I'm considering today?
```

---

## Category 2: Idea generation

Two flavors: directed (you supply tickers) and undirected (Clarion suggests).

### Run a value screen on a list you supply (1 turn, ~2–3 min)
```
Run a value screen on these tickers and rank them by composite score: XOM, CVX, JPM, BAC, V, MA, KO, PEP, JNJ, PFE, MSFT, GOOGL, META.
```

### Run a wide screen across the S&P 500 (1 turn, ~3–5 min)
```
Run a value screen across the S&P 500. Apply sector caps and give me the top 10 names. Save the watchlist file.
```

### Refresh the latest watchlist (1 turn, ~30 sec)
```
Check my latest watchlist — what's moved more than 10% since the screen, and is anything close to a trigger price?
```

### Ask Clarion for fresh ideas given the regime (1 turn, ~1 min)
```
Given today's regime, what kind of names should I be hunting? Suggest 3 sectors and 3–5 specific tickers in each that fit. No commitments yet — just candidates worth a closer look.
```

### Quick sanity check on a name from the news
```
I'm seeing TICKER mentioned in the news. Before I dig in — give me a one-paragraph fact sheet (what they do, market cap, P/E, recent price action) and tell me if it's worth a deeper look.
```

---

## Category 3: Deep due diligence — SEC + web

The **2-turn pattern**, designed to be resilient to chat timeouts.

### Turn 1: kick off indexing
```
Index the latest SEC filings for TICKER (10-K, 10-Q, Form 4s — and equivalents like 20-F / 6-K if it's a foreign issuer). Return immediately with the number of filings queued and an expected wait time. Do not wait for indexing to finish — I will ping you back.
```

*Then wait 5–15 minutes. The indexing runs in the background on Clarion's `sec-indexer` service.*

### Turn 2: do the analysis
```
TICKER indexing should be complete now. Confirm via status, then:
1. Run the Buffett-lens evaluation (moat / management / financials / risks)
2. Pull supporting evidence from the indexed filings
3. Give me your verdict: Add / Hold / Watchlist / Skip
4. If Add or Hold: tell me the buy zone and full-position price
5. If Skip: tell me the price that would change your mind
6. Write a thesis to clarion/theses/TICKER.md and publish a page at cis.zo.space/TICKER
```

### Targeted single-question SEC searches (1 turn each, ~30 sec)

Use these once filings are indexed, to drill into a specific concern:

```
Search TICKER filings for license agreements. Give me the top 3 snippets with citations.
```

Swap "license agreements" for any topic, e.g.:
- `risk factors related to customer concentration`
- `share repurchase activity`
- `executive compensation`
- `insider transactions in the last 90 days`
- `AI exposure`
- `competitive moat`
- `goodwill or impairment`

### Web research overlay
```
For TICKER, do a quick web search for any news in the last 30 days that would change the thesis. Summarize and tell me if any of it is material.
```

---

## Category 4: Build & manage a portfolio

### Write a thesis (1 turn if pre-indexed, ~3 min)
```
Write a thesis on TICKER. Use the Buffett evidence already indexed. Include verdict, kill conditions, bear/base/bull valuation, buy zone, and full-position price. Save to clarion/theses/TICKER.md and publish at cis.zo.space/TICKER. Register on the homepage.
```

### Daily thesis health check (1 turn, ~2 min)
```
Monitor all my active theses. Refresh prices, recompute scores, and check kill conditions. Surface EXIT or REDUCE verdicts first. Tell me what action is needed today.
```

### "Is TICKER a buy right now?" (1 turn, ~30 sec)
```
What's my action on TICKER right now? Check the thesis, current price vs buy zone, and any kill conditions. Add / Hold / Reduce / Exit?
```

### Live portfolio status (1 turn, ~1 min)
```
Show me my portfolio from TastyTrade: net liquidation value, positions, today's P/L, and which positions are above or below cost basis. Flag any position that's at or beyond a thesis kill condition.
```

### Update the quarterly letter (1 turn, ~2 min)
```
Update the 2026 investor letter with the Q[N] entry. Auto-fill the regime snapshot, thesis health table, and portfolio bucket positions. Mark the narrative sections (What We Did, Learned, Mistakes, Looking Ahead) as TODO so we can write them together next.
```

### Finalize a year-end letter (1 turn, ~3 min)
```
Finalize the 2026 letter. Pull in all four quarterly entries, lock year-end positions, and list any TODO narrative sections that still need my input.
```

### Update an existing thesis after material news
```
TICKER had a material event today: [describe in one sentence]. Update the thesis: re-score, decide if any kill conditions are now triggered, and tell me what action to take.
```

---

## Category 5: Other useful things

### Refresh a thesis page with current data
```
Refresh the cis.zo.space/TICKER page with today's yfinance data and re-validate. If any kill conditions look close to triggering, flag them in the page.
```

### Schedule a recurring morning briefing
```
Schedule a daily 8:00 AM ET briefing: market regime + thesis health + any kill conditions + watchlist movers. SMS me the summary.
```

### Track insider activity on a name
```
Pull all Form 4 insider transactions for TICKER from the last 90 days. Tell me net direction (buying or selling), notable individual transactions, and whether the pattern is bullish or bearish.
```

### List all my published thesis pages
```
List every thesis page on cis.zo.space and its current verdict, price, and score. Format as a table.
```

### Skip-verdict revisit triggers
```
For every ticker I've marked Skip, tell me the price (or other condition) that would change my mind. Is anything close to triggering today?
```

### One-off SEC question
```
Pull the most recent 10-K for TICKER and answer this question from it: [your question]. Cite the section and chunk.
```

### Memory backup
```
Back up my Clarion memory folder. Zip it to clarion/memory/backups/ with today's date.
```

---

## Tips that prevent failed runs

1. **Always run regime check first** when starting a fresh session — it sets context for everything that follows.
2. **Same chat thread for multi-turn workflows.** Don't start a new chat between turn 1 and turn 2 of a deep-dive — you'll lose the routing context.
3. **For brand-new tickers**, always use the 2-turn pattern in Category 3. Indexing 50+ filings can take 10+ minutes and will time out a single chat turn.
4. **Pre-indexed tickers are fast.** If you've already analyzed a name once, you can skip turn 1 forever (unless you want fresh filings since the last index).
5. **Be specific with prompts.** "Evaluate TICKER" works, but "Evaluate TICKER and tell me the buy zone" works better.
6. **When in doubt, ask Clarion what it can do.** Try: `What are all the Clarion skills available and what is each one for?`

---

*Clarion Intelligence Systems LLC — Research only, not investment advice.*
