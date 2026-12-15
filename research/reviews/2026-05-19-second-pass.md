# Second-Pass Eval — Active 9 — 2026-05-19

Triggered after broadened SEC index (PRs #17 / #19 / #23 deployed 2026-05-19) completed. Indexer queue drained at 2026-05-20 01:47 UTC. Eval ran 2026-05-19 22:00 ET (interactive, parent-driven — agent `49fa3095` deactivated and not used).

**Indexer coverage delta:** 57 → 366 filings across active-9 (6.4×). New coverage is dominated by Form 4 (insider transactions), 8-K (material events), and DEF 14A (proxy/compensation).

**Persona during evals:** Clarion Analyst (id `7dbc8ed5-cead-42e1-b90c-1449be2fd324`). Reverted to Data-First Plain Talk for summary report.

## Verdict summary

| Ticker | Bucket | Prior verdict | New verdict | Change | Key driver |
|---|---|---|---|---|---|
| BBY | value | Add | Watchlist | **DOWNGRADED** | Price $57.88 vs FV $82 OK but moat is operational-scale not durable; financials thin (5% op margin, D/E 139); existing position held. |
| DECK | value | Add | **Add** | REAFFIRMED | High-quality compounder (40% ROE, 31% op margin, 56% gross margin) at Fwd P/E 12.8. Brand moat (UGG iconic, HOKA growth) is real. YAML missing `base_case_fair_value` — gap to fill. |
| HOOD | yolo | Add | **Add** | REAFFIRMED | Earnings inflection real (−$541M → +$1.88B in 2 years). Cost-advantage moat the right shape. 60 new filings indexed — richest dataset in the sweep. $153→$77 drawdown is the entry. |
| IBM | value | Add | Watchlist | DOWNGRADED (data) | **Data-quality issue:** IBM 10-K uses "incorporated by reference" to ARS; indexed sections are pointer-only. Cannot validate moat/management/financials from this pull. Hold; file indexer issue. |
| IREN | systematic | Add | **Add** | REAFFIRMED | BTC mining revenue 2.6× YoY ($184M → $485M). AI-compute pivot optionality intact. Founder-control flagged. Capex burn −$2.3B FCF is the cost of the bet. Sizing correct in systematic bucket. |
| KO | value | Add | Skip | **DOWNGRADED** | Price $81.20 vs FV $72 = 12.8% above FV. 4% earnings yield can't clear ORANGE hurdle. Cost basis null — confirm if actually held. Substantive 10-K sections under-indexed (data gap similar to IBM). |
| NVDA | systematic | Add | Skip | **DOWNGRADED** | Price $222.32 vs FV $175 = 27% above FV. P/B 34, P/E 45. Business extraordinary (65% revenue growth, $58B FCF), but extraordinary prices kill returns. Hold existing systematic exposure; no add. |
| PG | value | Add | Watchlist | **DOWNGRADED** | Price $142 ≈ FV $140 = no margin of safety. Fresh yellow flag: **FCF productivity dropped 105% → 87% YoY**. Need to verify whether transient (WC noise) or structural. 4.8% earnings yield below hurdle. |
| TTD | value | Watchlist | Watchlist | REAFFIRMED | Same-day cross-check (thesis opened today). Price $22.27 between Bear $12 and Base $26 — closer to base. 78% drawdown from $91.45 high. Hold optionality, don't initiate. |

## Notable changes

### 5 downgrades

- **BBY (Add → Watchlist):** Moat is operational omnichannel scale, not Buffett-style durable competitive advantage. Cap allocation discipline is real (consistent buybacks, dividends scaled appropriately). Existing position held at +4.5%. The 42% upside to $82 FV is real but requires Best Buy Health stabilization. The downgrade is to net-new adds, not the held position.

- **IBM (Add → Watchlist) [data-driven]:** This downgrade is **not a thesis change** — it's a verdict-of-no-confidence in the eval data. IBM's 10-K body is heavily "incorporated by reference" to its separately-filed Annual Report to Stockholders. The indexer doesn't follow those references, so the curated `business`, `mdna`, and `financial_statements` sections came back as pointer text only. Quality table is fine (FCF $13B at 93% OCF conversion, ROE 35.7%), but the Analyst lens needs filing evidence to confirm moat/risk; this pull cannot provide it. **Action: file a clarion-intelligence-system issue to teach the indexer to follow incorporated-by-reference exhibits.**

- **KO (Add → Skip):** Price $81.20 is now 12.8% above the thesis's $72 base FV. Value-bucket discipline cannot accept entries above FV. Note: `cost_basis: null` in YAML — needs reconciliation with TastyTrade to determine if position is held or watchlist-only. Same data-gap pattern as IBM (substantive 10-K sections under-indexed); moat is real, just not verifiable from this pull. Quality table also flagged an unusual FCF/OCF anomaly (21% conversion vs historical 75–85%) — worth verifying from the FY25 cash-flow statement.

- **NVDA (Add → Skip):** Price $222.32 is 27% above $175 base FV. Trailing P/E 45, P/B 34. Forward P/E 18.98 implies the consensus expects another year of compounding from a $215B revenue base — possible but stretched. Existing systematic-bucket exposure holds; no new adds at this price. The 52w low of $129.16 (a few months ago) is what an entry should look like — that's where the conversation re-opens. The base FV $175 may itself need an upward revision given the 65% YoY revenue growth, but at $222 you don't need to figure that out.

- **PG (Add → Watchlist):** Two issues stacked: price $142.39 ≈ FV $140 (zero margin of safety) AND a fresh yellow flag — **adjusted FCF productivity dropped from 105% (FY24) to 87% (FY25)**. That's not minor for a company whose model assumes >100% conversion. Combined with low-single-digit organic sales decline in Europe and 4.8% trailing earnings yield (below the ORANGE hurdle), the right call is wait. Price is near 52w low ($137.62) — a break to $130–$135 with the FCF productivity issue diagnosed as transient would reset the conversation.

### 4 reaffirmations

- **DECK / HOOD / IREN / TTD** — thesis intact, evidence (where surfaced) supports the original verdict, no kill-condition triggers. DECK has a YAML gap (`base_case_fair_value` missing) worth filling. HOOD has 60 new filings — the highest-value new dataset in the sweep — and a clear action item to run a dedicated insider-transaction search. IREN's AI-compute pivot is the swing variable; read the Sep 2025 10-Q for explicit segment breakout. TTD's status as Watchlist is correctly conservative given the −76% drawdown and the asymmetry vs. Bear case.

## System observations

1. **Indexer "incorporated by reference" gap (IBM, partial KO, partial PG):** Companies that file Exhibit 13 (ARS) instead of inline 10-K body content come back with pointer-only snippets. This breaks the Buffett-lens eval for the biggest names. File an issue.

2. **yfinance dividend-yield bug (BBY, IBM, KO, PG):** yfinance is reporting dividend yield ×100 (e.g. KO shows "259%" instead of 2.59%). Cosmetic but worth a fix in the eval.py output formatter.

3. **Indexer scope worked as advertised:** PR #19's broadened default produced the expected fan-out (57 → 366 filings on active-9). The Form 4 / 8-K / DEF 14A coverage is now substantial and queryable — though most of the new filings did not surface in the Buffett-lens snippet pull (which is curated to 10-K/10-Q sections by design). The new accessions are useful for *targeted* searches more than for the default eval.

4. **Three theses (KO, NVDA, PG) have `cost_basis: null` in YAML** despite `status: active`. Reconcile against TastyTrade portfolio data — if these are actually held, the cost basis needs to be recorded for Portfolio Manager / monitor calculations.

## Files updated

- `/home/workspace/clarion/theses/BBY.md` (appended `## Second-Pass Eval — 2026-05-19`)
- `/home/workspace/clarion/theses/DECK.md`
- `/home/workspace/clarion/theses/HOOD.md`
- `/home/workspace/clarion/theses/IBM.md`
- `/home/workspace/clarion/theses/IREN.md`
- `/home/workspace/clarion/theses/KO.md`
- `/home/workspace/clarion/theses/NVDA.md`
- `/home/workspace/clarion/theses/PG.md`
- `/home/workspace/clarion/theses/TTD.md`

All appends are below the original YAML frontmatter and prose. No existing content was modified.

## Suggested next steps (in priority order)

1. **Reconcile cost_basis NULL** on KO / NVDA / PG against TastyTrade — Portfolio Manager review (Rule 9).
2. **File indexer issue** for incorporated-by-reference exhibits (affects IBM, KO, PG, likely others).
3. **Fix yfinance dividend-yield formatting** in `eval.py` output (×100 bug).
4. **Run targeted SEC research** on HOOD insider transactions through the $153→$77 drawdown (highest value: 30+ Form 4 filings now indexed).
5. **Read IREN Sep 2025 10-Q** for explicit AI-compute revenue segment breakout — diagnostic for the BTC→AI pivot thesis.
6. **Verify PG FCF productivity decline** (105% → 87%) is transient WC or structural — drives FV revision decision.
7. **Fill DECK `base_case_fair_value`** in YAML — required for monitor scoring.

---

*Generated by Clarion Analyst persona during interactive second-pass sweep. Persona reverted to Data-First Plain Talk after completion.*
