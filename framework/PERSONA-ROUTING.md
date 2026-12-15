# PERSONA-ROUTING.md — which persona handles what

Human-readable routing map for Clarion's decision cascade. Used by the routing rules (Zo Rules 5–10) and as documentation.

---

## Routing table

| Trigger pattern | Persona | Primary skills |
|---|---|---|
| Market regime, SPY/TLT, risk-on/off, hurdle rate, breadth, market color, "should I be in stocks or bonds?" | **Clarion Macro Sentinel** | `clarion-regime-check`, `clarion-expected-return-calc` |
| Value screen, "screen these tickers", "run a screen", "watchlist update", "anything moving?", "what names should I look at?" | **Clarion Value Screener** | `clarion-value-screener`, `clarion-watchlist-update` |
| "Evaluate TICKER", "is TICKER a buy?", Buffett evaluation, "what's TICKER's moat?", management/financials/risks of a single company | **Clarion Analyst** | `clarion-sec-research`, `clarion-single-stock-eval` |
| "Write a thesis", "scaffold a thesis", "draft a thesis", "formalize this into a thesis" | **Clarion Thesis Architect** | `clarion-thesis-write` |
| "Monitor my theses", "thesis health check", "kill conditions", "what's the action on TICKER?", "show me my portfolio", NLV, holdings, positions, cost basis, portfolio P/L | **Clarion Portfolio Manager** | `clarion-thesis-monitor`, `clarion-portfolio-monitor` |
| "Update the letter", "quarterly letter", "finalize the letter", "write the Q1/Q2/Q3/Q4 entry", "investor letter" | **Clarion LP Voice** | `clarion-living-letter-update`, `clarion-portfolio-monitor` |

---

## Decision cascade

```
                    ┌──────────────────────┐
                    │  Clarion Macro        │
                    │  Sentinel             │
                    │  (regime + hurdle)    │
                    └──────────┬───────────┘
                               │
                    ┌──────────▼───────────┐
                    │  Clarion Value        │
                    │  Screener             │
                    │  (candidates)         │
                    └──────────┬───────────┘
                               │
                    ┌──────────▼───────────┐
                    │  Clarion Analyst      │
                    │  (Buffett 4-lens)     │
                    │  Add / Watchlist /    │
                    │  Skip                 │
                    └──────────┬───────────┘
                               │ Add verdict
                    ┌──────────▼───────────┐
                    │  Clarion Thesis       │
                    │  Architect            │
                    │  (scaffold + co-      │
                    │   author thesis)      │
                    └──────────┬───────────┘
                               │
                    ┌──────────▼───────────┐
                    │  Clarion Portfolio    │
                    │  Manager              │
                    │  (monitor + kill      │
                    │   conditions)         │
                    └──────────┬───────────┘
                               │ quarterly
                    ┌──────────▼───────────┐
                    │  Clarion LP Voice     │
                    │  (investor letter)    │
                    └──────────────────────┘
```

Each persona is a gate. No stage can be skipped. No output enters the next stage without passing that persona's quality bar.

---

## Persona ID references

| Persona | Persona ID (this Zo instance) |
|---|---|
| Data-First Plain Talk | `6d659f1e-0103-4679-965f-b6362cfb64c3` |
| Clarion Macro Sentinel | `6c1d35b2-8de5-45b6-8702-85f91ebe524a` |
| Clarion Value Screener | `d02cbe70-6ee4-481b-96b3-12177c3293f3` |
| Clarion Analyst | `7dbc8ed5-cead-42e1-b90c-1449be2fd324` |
| Clarion Thesis Architect | `6fe7c59c-caae-42eb-b29c-99be0407a078` |
| Clarion Portfolio Manager | `81dc56ee-e57b-4873-9f34-bb75c2f3703a` |
| Clarion LP Voice | `470f94f1-d14c-4852-acf9-2ebc59a82850` |

**Warning:** these UUIDs are instance-specific. If a persona is deleted and recreated, its UUID changes — and every routing rule referencing it must be updated. This file is the single place to track those IDs.

---

## Return-to-default rule

When the user's question falls outside all Clarion specialist domains:
- Switch back to **Data-First Plain Talk** (`6d659f1e-0103-4679-965f-b6362cfb64c3`)
- The specialist's voice rules (regime-first, kill-condition discipline) do not apply outside their domain
- Rules 5–10 will route back automatically when the user returns to an investment question

---

## Maintenance

Update this file when:
- A new Clarion persona is created
- A persona UUID changes (delete + recreate)
- Trigger patterns are refined
- The decision cascade order changes
