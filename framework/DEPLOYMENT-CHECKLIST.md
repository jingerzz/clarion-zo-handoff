# DEPLOYMENT-CHECKLIST.md — Trade Recommendation Pre-Flight

**Purpose**: Every buy/sell/limit-order recommendation to the portfolio manager must pass this checklist before being issued. No exceptions. No fudges. No "close enough."

**Last updated**: 2026-05-18

---

## Pre-Recommendation Verification

For each ticker being recommended:

### 0. Zo Space Cross-Reference Verification

**Before any trade recommendation**, verify that the `.md` thesis file and the zo.space page agree on all actionable numbers.

**Procedure:**
1. Fetch the thesis metadata from the API: `GET https://cis.zo.space/api/thesis/{TICKER}`
2. Open the zo.space page at `https://cis.zo.space/{TICKER}` and locate the **Position Mgmt** tab
3. Compare these fields:

| Field | API (.md source) | Page (zo.space) | Cross-Check |
|-------|-----------------|----------------|-------------|
| `add_zone` | from /api/thesis/:ticker | from Position Mgmt tab | Must match |
| `full_position` | from /api/thesis/:ticker | from Position Mgmt tab | Must match |
| `trim_zone` | from /api/thesis/:ticker | from Position Mgmt tab | Must match |
| `exit_trigger` | from /api/thesis/:ticker | from Position Mgmt tab | Must match |
| `stop_loss` | from /api/thesis/:ticker | from Position Mgmt tab | Must match |

4. **If all fields match:** proceed to step 1.
5. **If any field mismatches:** flag the discrepancy. Report both values verbatim. **Do NOT proceed with the trade recommendation.** The user must resolve which source is correct and sync them.

**Rationale:** The `.md` thesis file is the canonical source of truth. The zo.space page is the user-facing dashboard. When they drift, trade recommendations based on stale data are dangerous (see: HOOD add_zone discrepancy, 2026-05-18 — page had $60-77, .md had <= $110).

### 1. Re-read the thesis source document
- Open `~/clarion/theses/{TICKER}.md`
- Locate the **Entry/Exit Levels** section (or equivalent)
- Do NOT rely on memory — read the actual file

### 2. Extract and cite
Pull the exact values from the thesis and cite the line:

| Value | Source | Example |
|---|---|---|
| Add-zone price | Thesis Entry/Exit section | DECK thesis: "Add zone: Below $95" |
| Full-position price | Thesis Entry/Exit section | DECK thesis: "Full position at: $88 or below" |
| Max position size | Allocation policy + thesis | Policy: 10% max single equity. IBM thesis: "2-3% starter, max 5%." |

### 3. Fetch live price
- Run yfinance for the ticker fresh — never use a cached price from earlier in the session
- Compare to add-zone price

### 4. Apply the hard rules

| Rule | If violated | Action |
|---|---|---|
| Price ≤ add-zone price? | Price > add zone | **No buy.** Set a GTC limit order at add-zone price instead. |
| Price ≤ full-position price? | Price > full-position price | **Starter size only.** Scale to full only when price hits. |
| Position size ≤ thesis max? | Exceeds thesis max | Cap at thesis max. |

### 5. Construct the order

Every order recommendation must include ALL of:
- **Ticker** (e.g., DECK)
- **Action** (buy / sell / GTC limit)
- **Order type** (market / limit)
- **Limit price** (for limit orders)
- **Shares** (whole numbers — round down)
- **Dollar amount** (shares × price, verifiable)
- **% of total portfolio** (based on $10K denominator)

### 6. Summary table

All orders in a single table with columns:
`Ticker | Action | Type | Price | Shares | $ Amount | % Portfolio | Rationale`

---

## Post-Recommendation

- **Record the recommendations** in the session note for traceability
- **Note any thesis files that need updating** (e.g., entry prices need clarification, missing Entry/Exit section)

---

## Anti-Patterns (things this checklist prevents)

- "Price is $405, add zone is $400 — close enough" → **NOT close enough.** No buy.
- "I remember the add zone is below $95" → **Read the thesis.** Some have tiered sizing.
- Recommending a buy with no share count → **Incomplete.** Every order needs shares.
- Using a price fetched 15 minutes ago → **Re-fetch.** Markets move.
