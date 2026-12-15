# DBX — Dropbox, Inc.

---

## Metadata

```yaml
ticker: DBX
company: Dropbox, Inc.
bucket: value
status: watchlist
opened: '2026-09-11'
base_case_fair_value: 38
position:
  add_zone: $30.00 (owner-FCF yield ≥ 11%, base upside ≥ +25%)
  full_position: $27.00
  trim_zone: n/a (no position)
  exit_trigger: n/a (no position)
  stop_loss: n/a
valuation:
  bear:
    price: 22
    assumption: User decay resumes -1.5%/yr, revenue -2%/yr to $2.42B (2028), OM compresses to ~36%, owner FCF ~$550M, 8x, ~198M shares
  base:
    price: 38
    assumption: Revenue flat-to-+1% (~$2.55B 2028), non-GAAP OM ~40%, owner FCF ~$700M, 10.5x, ~192M shares
  bull:
    price: 50
    assumption: Dash/Teams re-acceleration, revenue +2.5%/yr to $2.71B (2028), OM 41%, owner FCF ~$790M, 12x, ~188M shares
watch_triggers:
- Price ≤ $30.00 (add zone) with no tripwire active → run DEPLOYMENT-CHECKLIST
- Paying users decline 2 consecutive quarters → abandon (stabilization pillar dead)
- Core ex-FormSwift CC revenue declines >2% yoy → abandon
- Net leverage >3.5x adj EBITDA → abandon (debt treadmill confirmed)
- Dash revenue disclosure appears in a filing → re-underwrite bull case
```

---

**Verdict: Watchlist** — quality confirmed, red team resolved mostly benign, but at $35.05 (2026-09-10, yfinance) the owner-FCF yield (~9.4%) sits just below the ORANGE hurdle (9.85%) and base-case upside is only ~+9%. The entry discipline is the thesis: at $30 this becomes an Add candidate; at $35 it is hope with a buyback attached.

## What I Believe

Dropbox is a shrinking-share-count machine attached to a business that has just stopped shrinking. The company retired 47% of its shares in 5.5 years (413.6M in 2020 → 219.7M at Jun-2026) and the board added $900M of authorization in June 2026 ($1.4B remaining). Meanwhile the melting-ice-cube narrative quietly broke: paying users bottomed at 18.07M in Sep-2025 and have now grown three consecutive quarters to 18.19M, Teams returned to positive license growth, and FY26 guidance was raised in August to $2.513–2.523B revenue at 40.0–40.5% non-GAAP operating margin.

The bet is arithmetic, not narrative: if revenue merely stays flat, ~$700M/yr of owner FCF (levered, after finance-lease principal) buys back 9–10% of the float annually at current prices, compounding per-share value double-digits with zero growth required. Dash — AI universal search over 18M paying users' work content, now with ChatGPT and Claude partnerships — is priced at zero and reported at zero; it is optionality, not a pillar.

What keeps this off the Add list today is price. The stock ran from $21.70 to $35.05 inside twelve months and now sits near the 52-week high ($36.37), right at the 2028 convert conversion price ($35.35). At this price the market has already paid for stabilization. The margin of safety the framework requires appears at ~$30, and the job now is to wait for it.

## Why I Believe It

1. **The user base has genuinely stabilized — demand, not just pricing.** Paying users: 18.22M (Dec-24) → 18.13M (Jun-25) → 18.07M (Sep-25, trough) → 18.08M (Dec-25) → 18.09M (Mar-26) → 18.19M (Jun-26). [^1] Q2-26 added ~96K sequential paying users, the third consecutive growth quarter, with the Simple plan the largest contributor and Teams back to positive license growth. ARPU rose too ($139.68 vs $138.32 yoy), so the recovery is users *and* price, not one masking the other. The honest caveat: constant-currency ex-FormSwift ARR grew just +0.2% yoy — FX is flattering reported numbers, and management guides modest sequential ARPU declines on mix. Stabilization is real; acceleration is not yet.

2. **FormSwift wind-down masks the core.** Management chose to kill FormSwift (full wind-down by end-2026), which drags reported ARR/users. [^2] Ex-FormSwift, Q2-26 revenue grew +1.7% yoy and ARR +1.7%. The reported flat line understates the core business.

3. **The buyback is enormous, authorized, and now measurably accretive — with a debt caveat.** H1-26: $697M repurchased (26.9M shares at ~$25.90 avg — management bought the dip well). [^3] $1.4B authorization remains after the June 2026 +$900M add. Funding math: owner FCF runs ~$720M/yr (OCF ~$890M − capex − ~$160M finance-lease principal), while the H1 pace annualizes to ~$1.4B — the gap was funded by a $1.2B term-loan draw ($695M of which retired the 2026 converts at maturity). Term debt costs SOFR+3.75% ≈ 7.6% pre-tax (~6.2% after tax) against a 9.4% owner-FCF yield — accretive, but net of ~$297M/yr SBC the "clean" yield is ~5.5%, *below* the debt cost. Translation: the FCF-funded portion of the buyback is unambiguously good; the debt-funded portion only works if the equity is cheap. At $30 it clearly is; at $35 it is marginal.

4. **The balance sheet is manageable, not fortress.** Net debt ~$2.9B (term loans $2.61B due Dec-2029/Sep-2030 with 1%/yr amortization, 2028 converts $691M due Mar-2028, finance leases $286M, against $1.06B cash) ≈ 2.6x adjusted EBITDA. [^4] No maturity wall before Mar-2028, and if the stock holds above $35.35 the converts can settle in shares. Stockholders' equity is −$2.2B — cosmetic for a buyback machine, but it means the equity is a leveraged stub and the bear case is violent (see What It's Worth).

5. **Insider tape is clean.** July Form 4s: three small pre-scheduled 10b5-1 sales (director Peacock 2K shares, CTO Dasdan ~2.5% of stake, CAO Schubach ~1%), plans adopted May–Dec 2025 — no discretionary selling, no clustering. [^5] September Form 4s: all RSU grants at $0, including a 842K-RSU new-hire grant to Michael Torres, the new Chief Product Officer (effective Jul-2026) — a product-leadership refresh concurrent with the Dash push. [^6]

6. **Dash is free optionality, honestly held at zero.** The filings disclose no Dash revenue; it is sold as a team add-on and management is embedding it into the core product rather than selling it standalone, with ChatGPT/Claude integration partnerships. [^7] 18M paying users is the distribution answer to "why not Glean/Copilot" — but OneDrive and Drive come bundled, so the red-team point stands: AI is as plausibly the accelerant of decay as the escape. Zero is the right carrying value; the 2028 convert refinancing is cheaper if it works.

## What It's Worth

Owner FCF = operating cash flow − capex − finance-lease principal (Dropbox finances datacenter gear through leases, so stated capex of ~$9M/yr is not the real number). Shares assume FCF-funded-only buyback net of ~9M/yr RSU issuance.

| Scenario | 2028 Revenue | Owner FCF | Multiple | Shares | Per Share | vs $35.05 |
|----------|-------------|-----------|----------|--------|-----------|-----------|
| Bear | $2.42B (−2%/yr) | ~$550M | 8x | ~198M | **$22** | −37% |
| Base | $2.55B (flat-to-+1%) | ~$700M | 10.5x | ~192M | **$38** | +9% |
| Bull | $2.71B (+2.5%/yr) | ~$790M | 12x | ~188M | **$50** | +43% |

Probability-weighted (25/50/25): ~$37 → +6% expected — below the 9.85% ORANGE hurdle. At $30.00, base upside is +27% and the owner-FCF yield is 11.0%; expected value clears the hurdle with room. The bear case is not a gentle de-rate: negative equity plus $4.0B of debt means a 25–30% FCF erosion compounds through the leverage into a −37% equity outcome. Respect it — that is why the add zone is $30, not $33.

## What Changes My Mind

**Triggers to move to Add (either):**
1. **Price ≤ $30.00** with no tripwire active → run DEPLOYMENT-CHECKLIST, starter 2–3% of NLV, full position only ≤ $27.
2. **Evidence gate:** two more quarters (Q3+Q4 FY26) of sequential paying-user growth *and* constant-currency ex-FormSwift ARR growth ≥ +1% yoy → underwrite at up to $32 (the base case strengthens enough to lower the required margin of safety one notch).

**Tripwires that kill the candidacy:**
1. Paying users decline two consecutive quarters — the stabilization pillar is dead; this reverts to a leveraged melting ice cube.
2. Core ex-FormSwift constant-currency revenue declines >2% yoy — decay resumed from a worse balance sheet.
3. Net leverage >3.5x adjusted EBITDA, or a new debt-funded buyback acceleration above ~$1.5B/yr pace — treadmill confirmed.
4. Buyback pace falls below ~$120M/quarter without an explicit debt-paydown rationale — capital-return thesis abandoned by management.
5. Discretionary (non-10b5-1) C-suite selling clusters.

## History

| Date | Event | Detail |
|------|-------|--------|
| 2026-08-06 | EVAL | Single-stock eval + BOX-vs-DBX AI context-store screen. Informal Watchlist Tier 2 — cheap on cash flow, zero growth, at 52-week high ($35.00). No thesis file. |
| 2026-09-09 | REINDEX | Full DBX corpus rebuilt (18 filings) via Haiku turbo — Q2 FY26 10-Q indexed, three stub 10-Qs rebuilt with real MD&A. |
| 2026-09-11 | OPENED | Thesis scaffolded as WATCHLIST after red-team resolution: users/ARPU decomposition (stabilization real), buyback sustainability model (accretive but partly debt-funded), Form 4s benign, Dash held at zero. Price $35.05, regime ORANGE, hurdle 9.85%. Add zone $30 / full $27. Composite screener score 47.1 (v2 formula; ROE/ROIC/DE/Insider n/a on negative equity). |

## Notes

- 8-factor composite 47.1 understates quality: four factors return n/a because buybacks drove equity negative (P/E 19.2 trailing / 10.6 fwd, P/FCF 9.7, OpM 26.1%, ProfM 17.5% all score well). Read it as "cheap cash machine the formula can't fully see," not as a failing grade.
- yfinance sharesOutstanding (142M) is Class A only — use 10-Q total shares (219.7M at Jun-30-2026; ~217M implied now).
- 8-K earnings-release exhibits (Ex-99.1) are not indexed (repo issue #80) — guidance figures here come from the earnings call transcript and press coverage, not the index. Cross-check at next 10-Q.
- CFO Tennenbaum reportedly filed a sale notice days after the August guidance raise (press coverage; the Form 144/4 is not in the indexed corpus). Small vs. his 788K-share post-grant holding; watch the tape but not a tripwire yet.

[^1]: DBX 10-Q filed 2026-08-07 (0001467623-26-000049) → mdna; trajectory from 10-Qs/10-Ks 2025-08-08 through 2026-08-07
[^2]: DBX 10-Q filed 2026-08-07 → mdna (FormSwift wind-down by end-2026)
[^3]: DBX 10-Q filed 2026-08-07 → financial_statements (statements of stockholders' deficit; Note 11 — $1.4B remaining authorization incl. June 2026 +$900M)
[^4]: DBX 10-Q filed 2026-08-07 → financial_statements (Note 7 Debt: 2026 Revolving Credit Agreement $400M undrawn; term loans SOFR+3.75%, maturities Dec-11-2029 / Sep-9-2030; 2028 Notes conversion price $35.35)
[^5]: DBX Form 4s filed 2026-07-09, 2026-07-16, 2026-07-17 (Peacock, Dasdan, Schubach)
[^6]: DBX Form 4s filed 2026-09-03 (Tennenbaum, Yoon, Torres — RSU grants)
[^7]: DBX 10-K filed 2026-02-20 → business (Dash description; "offered to teams at an additional cost"); Q2-26 earnings call (Dash-in-core strategy, ChatGPT/Claude partnerships)
