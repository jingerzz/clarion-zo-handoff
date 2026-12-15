# CVNA — Evidence File: Related-Party Cost Absorption Hypothesis

**Prepared:** 2026-09-03 · **Analyst:** Clarion research (Agent A) · **Status:** EVIDENCE GATHERING ONLY — no verdict, no valuation
**Position context:** SHORT 1 share CVNA @ $74.79 (opened 2026-09-02). Live $74.16.
**Hypothesis under test:** *CVNA moves the true cost of maintaining/reconditioning its used-vehicle inventory through related-party entities (Garcia family / DriveTime ecosystem), overstating reported unit economics and gross profit per unit.*

---

## HEADLINE ANSWER TO THE FIRST QUESTION

**A Gotham City Research short report on Carvana EXISTS.** Two of them, in fact. This corrects the working assumption in PLAN.md line 21 that Gotham's CVNA report was unverified and that Hindenburg was the only major related-party short.

| # | Publisher | Date | Title |
|---|---|---|---|
| 1 | Gotham City Research LLC | **2026-01-28** (updated 2026-01-29) | *Carvana: Bridgecrest and the Undisclosed Transactions and Debts* |
| 2 | Gotham City Research LLC | **2026-02-18** | *Carvana: New Information Reveals that BridgeCrest is the lienholder — CVNA must explain How and How Much* |

I retrieved and read the **full 70-page primary PDF** of report #1 (4.92 MB, downloaded from Gotham's own Wix CDN), not just press coverage. Source landing page: https://www.gothamcityresearch.com/post/carvana-bridgecrest-and-the-undisclosed-transactions-and-debts

**Critical framing note for the desk — the hypothesis belongs to Hindenburg, not Gotham.** Gotham's thesis is **NOT** the hypothesis we set out to test. Gotham does not allege that DriveTime absorbs CVNA's reconditioning or fleet-maintenance costs; it alleges the opposite direction of flow — that DriveTime/Bridgecrest **subsidise CVNA's income statement** via inflated gain-on-loan-sale and related-party income.

**The cost-absorption claim comes from Hindenburg (2025-01-02), which states it almost verbatim** — "Carvana appears to be **dumping unreported costs of extended warranties onto related-party DriveTime**" — and adds a second, arguably more important claim that CVNA "**inflates [GPU] by ~34.5% by dumping an estimated $390 million of selling costs into SG&A annually**." Both are catalogued with verbatim quotes in **§1E** and tested in **§3, Mechanisms 9–12**. Hindenburg's report is still live at hindenburgresearch.com/carvana and I retrieved it directly.

**Net result of the test (full reasoning in §3 bottom line):** the *reconditioning cost* half of the hypothesis is **refuted on magnitude** ($46M of related-party cost against $16.1bn of COGS, flowing net *toward* Carvana); the *warranty-income* and *SG&A-classification* halves are **live and better evidenced**.

**Price context (split-adjusted).** CVNA executed a **5-for-1 forward stock split on 2026-05-08** (yfinance `t.splits`; proxy Proposal 4). All pre-May-2026 prices must be divided by 5:

| Date | Reported price | Split-adjusted |
|---|---|---|
| 2026-01-28 close (Gotham report day, −14.2%) | $410.04 | **$82.01** |
| Pre-report level (implied, −14.2%) | ~$477.90 | **~$95.58** |
| 2026-03-10 (proxy record date close) | $318.77 | **$63.75** |
| 2026-09-03 (live) | — | **$74.16** |

CVNA is ~**22% below** its pre-Gotham level on a split-adjusted basis, and ~**9.6% below** the Gotham report-day close, but ~**16% above** the March low. The report did not produce sustained downside.

---

## §1 — SHORT RESEARCH CATALOGUE

### 1A. Gotham City Research — Report #1, 2026-01-28

**Title:** *Carvana: Bridgecrest and the Undisclosed Transactions and Debts*
**URL:** https://www.gothamcityresearch.com/post/carvana-bridgecrest-and-the-undisclosed-transactions-and-debts
**Primary PDF:** `https://download-files.wixmp.com/ugd/a9c744_54e28a9c998b4ac7a80fb980a7e0d850.pdf` (70 pp.)
**Co-produced with:** General Industrial Partners LLP (FCA FRN 705149; SEC CIK 0001719883)
**Disclosed conflict, verbatim:**
> "At the time of publication of this Report, GCR, GIP, their affiliates, or related persons (possibly along with or through its members, partners, affiliates, employees, and/or consultants), hold short positions in the Covered Issuer's stock… you should assume that upon publication of this report, we will, or have begun to, close a substantial portion – possibly the entirety – of our positions in the Covered Issuer's securities."

*(Note: the boilerplate disclaimer erroneously names "Iron Mountain Inc." as the Covered Issuer — a copy-paste artefact from a prior report. Minor, but a data point on production care.)*

**Gotham's four stated opinions, verbatim:**
> "• CVNA 2023-2024 earnings are overstated by $1 billion+, and far more dependent on related parties than disclosed.
> • DriveTime's leverage fuels CVNA Adj EBITDA. Without DriveTime credit, CVNA earnings collapse, and CVNA Adjusted EBITDA doesn't cover its interest expense.
> • CVNA 2025 10K will be delayed, 2023/2024 10Ks restated, BLAST ABS restated, & Grant Thornton will resign as auditor.
> • CVNA and DriveTime creditors' ability and willingness to fund this scheme will change once they realize that the ecosystem is more levered than publicly disclosed."

**Summary of bases, verbatim (full list):**
> "• DriveTime burned over $1 billion in cash flow from operating activities, and Free cash flow, from 2023-2024.
> • DT generated over $1 billion in cash flow from financing activities via debt issuance, from 2023-2024.
> • DriveTime leverage in 2023/2024 sits at 20x-40x, far higher than historical levels (capped at 10.3x before 2023).
> • DriveTime's ratio of adj EBITDA to interest expense = 0.5x-1.0x , for 2023-2024. Far lower than previous years.
> • DriveTime marked down its loan portfolio by $900m while CVNA recognized gain on Loan sales of $755m in 2024.
> • CNVA 10K '24 claims it has and may sell loans to DriveTime, but the DriveTime AR does not confirm this claim. Neither CVNA nor DriveTime disclose when nor how much.
> • We have uncovered dozens of loans tied to cars that CVNA sold, that appear on Bridgecrest balance sheet and VinAudit reports.
> • Bridgecrest is listed as the originator yet both DriveTime and Carvana filings don't disclose Bridgecrest as originator.
> • CVNA claims Bridgecrest is a third party servicer, but BAC is fully owned by Ernie Garcia II.
> • We estimate Bridgecrest earns a very low servicing fee of 0.117% per year on loans sold by CVNA to "Third parties"
> • We believe CVNA sells loans to "third parties" at inflated rates (booking Gain on Sales). in exchange BridgeCrest charges these "third parties" with very low servicing fees.
> • GoFi LLC is fully owned by Garcia II. Like DT, GoFi burned cash in 2023 and 2024. GoFi revenues are GoS from DriveTime, and its expenses are payments to DriveTime.
> • GoFi and Carvana share the same mailing address.
> • We have detected accounting irregularities in sales commissions and servicing reported figures.
> • Carvana, DriveTime/Bridgecrest, GoFi all share the same auditor, Grant Thornton. Same auditor as Tricolor."

**Sourcing method — the genuinely new material.** Gotham obtained, via **Freedom of Information Act request**, the **DriveTime Automotive Group 2024 Annual Report** (780 KB PDF) and the **GoFi LLC 2024 Annual Report** (188 KB PDF), and published both. These are non-public financials of the private Garcia entities — this is the report's real contribution and is not available anywhere else. Both remain downloadable from the Gotham post.

Gotham's framing of why this matters, verbatim:
> "Last week: Carvana refused to release financial details about DriveTime in a closely watched lawsuit against Carvana and its executives, alleging they carried out a fraudulent 'pump and dump scheme'"

> "Last Friday, in an ongoing class action litigation against Carvana, it was revealed that CVNA is trying to keep DriveTime's financial statements sealed from public view. From the above facts, we can see why…"

**The central dependency claim, verbatim (p. 5):**
> "Yet Gain on loan sales + related party income drive 75% of 2025YTD adj EBITDA"

> "We think CVNA related party reliance 3x > reported / Gotham City Research believes DriveTime fuels over 73% of CVNA Adj EBITDA"

**Gotham's own supporting table (report p. 5), verbatim transcription:**

| CVNA US ($mln), FY Dec 31 | 2022 | 2023 | 2024 | YTD 2025 |
|---|---|---|---|---|
| Revenue | 13,604.0 | 10,771.0 | 13,673.0 | 14,719.0 |
| Adjusted EBITDA | -1,041.0 | 339.0 | 1,378.0 | 1,726.0 |
| Adj EBITDA margin (%) | -7.7% | 3.1% | 10.1% | 11.7% |
| **% of income from related parties and Gain on Sales** | **-59.5%** | **176.4%** | **71.3%** | **66.9%** |
| Net Income/(Loss) | -2,894.0 | 150.0 | 404.0 | 944.0 |
| FCF (CFO - Capex) | -1,836.0 | 716.0 | 827.0 | 510.0 |
| Net debt | 7,875.0 | 5,743.0 | 3,916.0 | 3,061.0 |

> ⚠️ **Internal inconsistency in Gotham's own report:** the headline says **75%** of 2025YTD adj EBITDA, but Gotham's own table on the same page shows **66.9%**. The "73%" figure in the cover bullets is a third number. Gotham uses 73%/75%/66.9% interchangeably. My own FY2025 full-year calculation from the 10-K gives **69.2%** (workings in §4C).

**The servicing-fee claim — Gotham's key quantitative exhibit (report p. ~48):**

Gotham's reconstruction of DriveTime/Bridgecrest servicing fees by counterparty, verbatim transcription of the 2024 column:

| DT servicing fee for… | fee ($mln) | balance ($mln) | fee (%) |
|---|---|---|---|
| Carvana (CVNA) | 6.4 | 612 | 1.046% |
| **Third parties** | **10.4** | **8,888** | **0.117%** |
| Ally Parties | 87.1 | 3,000 | 2.903% |
| Purchaser trusts | 84.5 | 3,800 | 2.224% |
| CVNA Credit facilities | 3.7 | 0 | n/a |
| **Total** | **192.1** | **16,300** | **1.179%** |

Three-year series for the "Third parties" line: **0.400% (2022) → 0.086% (2023) → 0.117% (2024)**, versus Ally at 1.200% → 2.011% → 2.903%.

Gotham's inference, verbatim:
> "Ally and Purchaser trust pay a higher rate than CVNA does. But what of Third parties?"

> "We believe CVNA sells loans to 'third parties' at inflated rates (booking Gain on Sales). in exchange BridgeCrest charges these 'third parties' with very low servicing fees."

**This is the strongest analytic claim in the report** — a ~20x servicing-fee differential between "third parties" and Ally is genuinely anomalous *if* Gotham's reconstruction of the denominators is right. It is a *derived* figure from a FOIA'd private annual report, not a disclosed number.

**Gotham on Bridgecrest's balance sheet, verbatim:**
> "Includes $541.2 million and $476.3 million as of December 31, 2024 and December 31, 2023, respectively, of intercompany receivables from DriveTime Automotive Group, Inc." *(Gotham quoting DriveTime AR footnote 2)*

> "But even if we reduce the $1,123.7 million in Deferred acquisition costs and others by $541.2 million of intercompany receivables, we are left with $582 million. This $582 million does not reconcile with the $540 million on the consolidated balance sheet."

> "Even stranger, in the supplemental balance sheet, Deferred acquisition costs and other assets are minus $373.228 million under DTAG/BAC"

**Gotham on the Bridgecrest mechanism, verbatim:**
> "Carvana earnings are highly dependent on related party income and Gain on Sales. We have explained why we believe Bridgecrest plays a critical role in boosting CVNA results far more than CVNA discloses. We have explained that we believe this happens in two different ways:
> 1. CVNA works with Bridgecrest to artificially generate Gain on Loan Sales from sale of finance receivables to third parties.
> 2. CVNA dumps bad loans onto Bridgecrest, and thus Bridgecrest's pain, is Carvana's gain."

### 1B. Gotham City Research — Report #2, 2026-02-18

**Title:** *Carvana: New Information Reveals that BridgeCrest is the lienholder — CVNA must explain How and How Much*
**URL:** https://www.gothamcityresearch.com/post/carvana-new-information-reveals-that-bridgecrest-is-the-lienholder-cvna-must-explain-how-and-how
**Full PDF:** 2.10 MB (linked from the post; I read the published summary, not the full 2.1 MB PDF — see Reliability notes)

**Verbatim claims:**
> "• We have on-the-record evidence of Carvana stating that Bridgecrest, not itself, is the lienholder, on cars that Carvana sold.
> • We have identified 34 new vehicles/VINs that Carvana sold, and where Bridgecrest is the ultimate lienholder.
> • Detailed lienholder history records reveal that Bridgecrest, not CVNA, is the most recent lienholder, of the original 34 vehicles/VINs discussed in our previous report.
> • CVNA sells cars without title, and issues temporary plates to customers from other states, while awaiting vehicle/title registration. This explains why there are chronic mismatches between the Obligor State field within ABS filings and title record state in Bumper.com or other vehicle history report aggregators like VinAudit."

**The core question Gotham poses, verbatim:**
> "Carvana sells used cars, initially finances them. and then soon after sells these loans most of the time. CVNA narrowly claims it hasn't sold loans directly to DriveTime in many years, yet CVNA loans end up in DriveTime/Bridgecrest's hands. How? Though the exact mechanism remains unexplained, **what's evident is: Carvana's Gain on Loan Sales are ultimately tied to DriveTime/Bridgecrest.** CVNA management should explain how this all works."

Per CFO Dive, the Feb 18 report also relies on Carvana's own consumer-facing materials:
> "The Feb. 18 report cites a support page on Carvana's website, which notes Bridgecrest as its third-party loan service provider, rather than a related-party. Gotham City's research also details several cases it has identified where Bridgecrest, rather than Carvana, is the lienholder for loans and questions the mechanisms for such transfers — citing as evidence several responses by Carvana to consumer complaints filed with the Better Business Bureau…"
— https://www.cfodive.com/news/no-ambiguity-carvana-accounting-practices-cfo-shortseller/812751

**Note:** §2 below identifies a *disclosed, filed* mechanism by which CVNA-originated loans legitimately reach Bridgecrest's balance sheet — **DriveTime's optional clean-up calls on 2019/2020/2021 securitization trusts** — which CVNA began disclosing in the Q1 2026 10-Q, i.e. *after* both Gotham reports. This partially answers Gotham's "How?" but only for seasoned, amortised pools.

### 1C. Company response

Carvana CFO **Mark Jenkins**, on the day of the Feb 18 report (per CFO Dive, URL above):
> "There's 'no ambiguity' in Carvana accounting practices"

> "Jenkins' remarks on Wednesday came on the same day short seller Gotham City Research published a report alleging Carvana's dependence on related-party transactions is 'greater than disclosed.'"

Gotham's characterisation of the combined allegation, as reported by CFO Dive:
> "In its two reports, short seller Gotham City alleges that 'Carvana, DriveTime, and/or Bridgecrest securitization SEC filings and disclosures to the SEC fundamentally mispresent and omit material activities between them.'"

### 1D. Market and sell-side reaction

- CNBC (2026-01-28): "Carvana shares closed Wednesday at $410.04, down 14.2%" — https://www.cnbc.com/2026/01/28/carvana-shares-fall-14percent-following-short-seller-accusations.html. CNBC adds: "CNBC did not independently verify the authenticity of the financial results, which Gotham said it obtained via the Freedom of Information Act."
- WSJ (2026-01-28): "Gotham published the 2024 audited financials of DriveTime Automotive Group, Inc. and Bridgecrest Acceptance Corp., which are owned by Ernest Garcia II, the father of Carvana Chief Executive Ernest Garcia III." Also notes CVNA "entered the S&P 500 on Dec. 22" [2025] and had "a market cap of about $104 billion before today's plunge." — https://www.wsj.com/livecoverage/fed-interest-rate-decision-01-28-2026/card/carvana-stock-falls-on-short-seller-alleging-overstated-earnings-YPVoYZK9AiMNlVpmubUD
- FT (2026-01-28): "Carvana fell 14.2 per cent on Wednesday in New York after the short seller Gotham City Research questioned related-party arrangements" — https://www.ft.com/content/7c939207-b1e2-40a2-bacc-831a1fcca93e
- Sherwood News: "(For perspective, Carvana's earnings in those two years totaled just over $550 million.)" — i.e. Gotham's $1bn overstatement claim exceeds cumulative reported 2023–24 net income. https://sherwood.news/markets/carvana-tumbles-on-report-from-short-seller-gotham-city-research
- Investing.com: "JPMorgan maintained its Overweight rating and raised its price target to $510. Similarly, Wells Fargo raised its target to $525. These upgrades indicate that analysts view the related-party complexity as known noise." (pre-split targets = $102 / $105 post-split) — https://www.investing.com/analysis/carvana-slides-as-short-seller-claims-clash-with-strong-cash-flow-story-200674184
- Buy-side pushback, Wall Street Oasis (2026-01-31), anonymous HF poster: "It's largely a regurgitation of past short reports, but they were able to get access to DriveTime financials and make a few more specific critiques. It's all overstated, and Gotham misunderstands and/or intentionally misconstrues the size and nature of the relationship between CVNA and DT." — https://www.wallstreetoasis.com/forum/hedge-fund/gotham-city-short-report-on-carvana
- Detailed rebuttal: Austin Swanson (Swanson Investment Research), *"Carvana: Dissecting the Gotham Short Report"* — https://swany407.substack.com/p/cvna-gotham. Notes Gotham's position: "CVNA does not explain how they achieve Gain on Sales….Gotham Research believes Carvana's Gain on Sale is not a gain with real underlying substance". **Author is a known CVNA bull — treat as an interested party.**

### 1E. Hindenburg Research — 2025-01-02 — *"Carvana: A Father-Son Accounting Grift For The Ages"*

**URL (LIVE, retrieved 2026-09-03):** https://hindenburgresearch.com/carvana — the site remains up despite Hindenburg's January 2025 wind-down. I retrieved the report body directly (~40k chars; I read ~30k of it, see Reliability notes).

**Method, verbatim:**
> "our research, including extensive document review and **49 interviews** with industry experts, former Carvana employees, competitors and related parties of the company, undertaken over the course of 4 months, shows **Carvana's turnaround is a mirage**."

> 🔴 **CRITICAL FOR THIS ASSIGNMENT: Hindenburg — NOT Gotham — is the source of the cost-absorption hypothesis, and it states it almost verbatim.** Our brief assumed the Gotham report would carry this claim. It does not. Hindenburg does.

**The cost-absorption claim, verbatim:**
> "**Carvana appears to be dumping unreported costs of extended warranties onto related-party DriveTime, resulting in artificially inflated revenue and profitability. We estimate Carvana reports ~58% more warranty income per sale due to the relationship.**"

> "A former Carvana leader told us that warranty reimbursements from related-party DriveTime were '**pretty generous… back to Carvana**' as a way of showing better revenue to public investors."

> "A former director told us: '**As a related-party, we're [Carvana] able to kind of have an agreement that is favorable to pull as much of that profit forward.**'"

**The inventory-dumping claim, verbatim:**
> "Additionally, **instead of marking down inventory, Carvana can offload cars to related-party DriveTime at a premium.** Over the last three fiscal years, Carvana has generated **$105 million revenue from selling cars wholesale to DriveTime**."

> "A former Carvana director responsible for wholesale inventory told us: '**[Selling cars to DriveTime is] a lever that's not talked about. It's kind of like Fight Club… there's certain things we don't talk about, and we don't talk about DriveTime.**'"

**The GPU-inflation claim — directly relevant to §2H, verbatim:**
> "In Q3 2024, Carvana reported **$3,497 in retail gross profit per unit**, a key metric for investors to understand the profitability from the sale of retail units."

> "**Carvana inflates this key metric by ~34.5% by dumping an estimated $390 million of selling costs into SG&A annually, in stark contrast to accounting practices at competitors.**"

**The reconditioning-quality claim, verbatim:**
> "In August, 2023, Carvana told investors its cost reduction measures did not impact quality. But **a former reconditioning leader told us otherwise: 'They did make an adjustment to the standards, but only for that segment. They call it their economy line. I don't think they talk about that.'**"

**The undisclosed related-party loan buyer, verbatim:**
> "With Ally pulling back, a new, unnamed buyer has quietly emerged exactly when Carvana needed it. **In the past two quarters, Carvana sold $800 million in loans to an 'unrelated third party.' The mystery buyer made up 18.3% and 16.3% of total loan sales in Q2 and Q3 2024.**"

> "**Lien filings reveal the buyer is likely a trust affiliated with Cerberus Capital, where Carvana Director Dan Quayle is Chairman of Global Investments, indicating the new buyer is an undisclosed related-party, contrary to the company's claims.**"

> 📌 **Checkable and still live.** Dan Quayle **remains a Carvana director** as of the 2026 proxy (DEF 14A ownership table lists "Dan Quayle 63,127" Class A shares). Hindenburg's Cerberus link, if correct, would mean at least one of the "**three separate independent, third-party purchasers**" in the FY2025 10-K (§2E) is **not** independent. **This is the direct bridge between Hindenburg's 2025 thesis and the unnamed fixed-pool purchasers I flagged as the biggest disclosure gap in the current filings.** Fixed-pool sales grew $0 → $1.5bn → **$4.2bn**.

**Servicing / loan-extension claim, verbatim:**
> "**Carvana's increase in borrower extensions is enabled by its loan servicer, an affiliate of private car dealership DriveTime, run by Carvana's CEO's father. The company seems to be avoiding reporting higher delinquencies by granting loan extensions instead.**"

> "Carvana's subprime loans had the highest increase in borrower '**extensions**' of any subprime auto issuer, a major sign of stress, per S&P data. Carvana's extensions more than doubled this year, while most peers saw declines."

**Related-party income quantification, verbatim:**
> "in 2023, **$145 million of 'other revenue' or ~8.4% of gross profit came from related parties. This included $138 million of commissions and profit-share from DriveTime.**"

✅ **I independently confirm this from the FY2025 10-K income statement face: related-party "other sales and revenues" was $145M in 2023.** Hindenburg's figure is exact. **On FY2025 the same line is $347M — a 2.4x increase since Hindenburg wrote.**

**Underwriting and credit claims, verbatim:**
> "'**We actually approved 100% of the applicants**'— interview with a former Carvana director describing virtually non-existent underwriting standards."
> "Almost 44% of Carvana's loans it sells in ABS deals are non-prime. Over 80% of its recent non-prime ABS deals have weighted average FICO scores in the '**deep subprime**' range"
> "**60-day delinquencies across its supposedly 'prime' borrowers are over 4x industry averages.**"
> "A former Ally executive told us: '**Those numbers… my heart might have skipped a few beats…. Those loss numbers are high.**'"
> "Per a former Carvana director: '**I don't think the model is much different than what we saw with kind of the early 2000 mortgage-backed securities**'."
> "'**It's actually more of a subprime finance business than it is a car dealership**'—Former Carvana Director"

**Loans retained with no loss reserves, verbatim:**
> "Carvana's CEO has said: 'We don't end up taking the credit risk over an extended period of time.' Yet **Carvana's loans held on its books have increased 50% since 2021, to $553 million in Q3 2024. Carvana uses an accounting treatment that records no loss reserves on these loans at booking.**"

**Earnings-timing claim, verbatim:**
> "A former executive confirmed that Carvana could '**move very large amounts of income around quarter to quarter**' by holding loan sales over the quarterly line."
> "…with the stock price depressed, the Garcias signed an agreement to purchase $126 million in Carvana stock on July 17th, 2023. **Two days later, Carvana announced the 'best quarter in company history'**… The Garcias are up ~$427 million on those precisely-timed purchases."

✅ **The $126M Garcia purchase is confirmed in the FY2025 10-K Note 6** (see §2A(xv)) — including the July 17, 2023 Transaction Support Agreement date. **Hindenburg's timeline is accurate; the inference about intent is not verifiable.**

**Ally dependency, verbatim:**
> "One Ally executive told us: '**We've pulled back from them [Carvana] pretty significantly in 2024.**'"
> "After calling off an earlier agreement in principle with Carvana around 2019, a **Wells Fargo senior manager** told us: '**As we dug into it, the more we learned, the less we liked about it.**'… '**Their underwriting practices were not something that we were particularly comfortable with.**'… '[On DriveTime servicing] **that was a deal breaker for us.**'"
> "As subprime auto has declined, **Ally has amended its arrangement with Carvana 5 times in the last two years. Each time, Carvana redacts crucial information**"

> ⚠️ **HINDENBURG'S ALLY THESIS HAS BEEN FALSIFIED BY EVENTS.** Hindenburg's central near-term catalyst was that Ally's commitment "extends to January 2025, posing a near-term risk." Per the FY2025 10-K and Q2 2026 10-Q, Ally **renewed and then repeatedly expanded**: $4.0bn (Jan 2025) → $4.0bn (Apr 2025) → **$6.0bn (Oct 2025)** → **$8.0bn (Jul 27, 2026)**, with "all other terms and conditions remaining unchanged." Actual FY2025 sales to Ally were **$4.7bn**, up from $3.0bn in 2024. **This is the clearest falsified prediction in either short report.**

**Governance and background claims, verbatim:**
> "Carvana's '**independent**' audit committee has **two individuals that served on the board of related-party DriveTime**."
> "One 'independent' member of the audit committee, **Greg Sullivan**, was previously suspended by the New York Stock Exchange after he sent money to Carvana's CEO's father in contravention of a prohibition order, per legal records."
> "Carvana's CEO's father… **previously pled guilty to felony bank fraud** over allegations that he helped a company report fake accounting income through sham transactions. SEC charges also alleged he '**signed a falsified letter for [the company's] auditors**'."
> "Overseeing all this for 10+ years is Carvana's mid-tier auditor, **Grant Thornton**, which also has/had a relationship with related-party DriveTime."

*(Greg Sullivan is still listed as a director in the 2026 proxy — "Gregory Sullivan 67,856". The proxy states the audit committee is "composed entirely of independent directors." I did not verify committee membership or the NYSE suspension.)*

**Insider selling, verbatim:**
> "Ernest Garcia II, sold **$3.6 billion** in stock between August 2020 and August 2021. In the year after he stopped selling, Carvana's stock plunged 99%"
> "With Carvana shares up ~42x, **father Ernest Garcia II has sold another $1.4 billion** in Carvana stock."
> "**For every $1 in net income it reported, the company has added $139 in market cap**"
> "Overall, we think **the Garcias will leave shareholders with nothing.**"

**Alleged SEC investigation, verbatim:**
> "Finally, **Carvana is subject to an undisclosed SEC investigation, per Disclosure Insight, a Freedom of Information Act (FOIA) intelligence firm.** We think the company should clarify to the market whether it has faced SEC investigations and their status."

> ⚠️ **NOT CORROBORATED.** The FY2025 10-K Note 16 (§2H) discloses **no SEC investigation.** It discloses the securities class action and generic state-AG inquiries only. Either the investigation was closed, never existed, or is deemed immaterial. **Unresolved; a FOIA check on SEC enforcement is the clean test.**

**Related litigation, verbatim:**
> "Carvana engaged in '**sham**' deals with DriveTime, along with numerous other improprieties, per allegations in a **2024, 332-page amended class action lawsuit brought by two pension funds, which included information from 12 confidential witnesses.**"

✅ This is the same case identified in §2H — *In re Carvana Co. Securities Litigation* (D. Ariz. CV-22-2126-PHX-MTL), amended complaint filed 2024-03-29, partially surviving dismissal 2024-12-16, **now in discovery**.

**Company response** (PYMNTS, 2025-01-02 — https://www.pymnts.com/news/retail/2025/carvana-rejects-hindenburg-research-allegations-of-accounting-grift), verbatim Carvana statement:
> "In the 7 years since our IPO, Carvana has been one of the most heavily researched public companies. **The arguments in today's report are intentionally misleading and inaccurate and have already been made numerous times by other short sellers** seeking to benefit from a decline in our stock price. We plan to stay focused on executing our plan for another great year in 2025."

**Outcome for the short:** Hindenburg published 2025-01-02 with CVNA at a $44bn market cap. Market cap today is **$82.2bn**. Hindenburg wound down later that month. **The trade did not work.**

### 1F. Other bear commentary — INCOMPLETE

Gotham's cover page, verbatim: *"Last year: both Hindenburg Research and **Jim Chanos** lamented at the limited transparency into Carvana's related parties, DriveTime and Bridgecrest."* Chanos's specific commentary was **not retrieved**.

> ⚠️ **STILL INCOMPLETE.** **Kerrisdale Capital** on CVNA was **not located or verified** — I have no evidence either way that a Kerrisdale CVNA report exists, and I am explicitly **not** asserting one does. Spruce Point, Culper, Muddy Waters, Bleecker Street: **not checked**. A parallel research agent tasked with this catalogue had not returned when this file was finalised. See Reliability notes.

### 1G. Gotham's falsifiable near-term predictions — SCORECARD as of 2026-09-03

Gotham made four unusually specific, date-testable predictions. I checked each against EDGAR directly. **All four are unfulfilled ~7 months later.**

| Gotham prediction | Test | Result |
|---|---|---|
| "CVNA 2025 10K will be delayed" | EDGAR filing index | ❌ **FALSE.** FY2025 10-K filed **2026-02-18** (accession 0001690820-26-000009). No NT 10-K. Filed *earlier* than the FY2024 10-K (2025-02-19). |
| "2023/2024 10Ks restated" | 8-K Item 4.02 (non-reliance) | ❌ **NOT OCCURRED.** No Item 4.02 filed. 2026 8-K items are: 1.01/2.03/9.01 (Aug 14), 2.02/9.01 (Jul 29), 5.02/5.03/5.07/9.01 (May 6), 2.02/9.01 (Apr 29), 2.02/9.01 (Feb 18). |
| "Grant Thornton will resign as auditor" | 8-K Item 4.01 (auditor change) | ❌ **NOT OCCURRED.** No Item 4.01 filed. FY2025 10-K audit report signed **/s/ GRANT THORNTON LLP**, stating "We have served as the Company's auditor since 2015." |
| "BLAST ABS restated" | — | ⚠️ **NOT VERIFIED** — I did not check ABS-15G/ABS-EE filings for the BLAST shelf. Open item. |

Additionally, the FY2025 10-K contains a **clean ICFR opinion with no material weakness**:
> "Based on the assessment, management has concluded that its internal control over financial reporting was effective as of December 31, 2025 to provide reasonable assurance regarding the reliability of financial reporting… Our independent registered public accounting firm, Grant Thornton LLP, has issued an audit report with respect to our internal control over financial reporting"
— FY2025 10-K, Part II Item 9A

**This scorecard is the single most important calibration input on Gotham's reliability.** Three of three testable near-term predictions failed. That does not falsify the underlying accounting allegations (which turn on private DriveTime financials), but it is direct evidence that Gotham's *timing and escalation* model was wrong.

---

## §2 — SEC FILING EVIDENCE (PRIMARY SOURCES)

All documents fetched directly from EDGAR, CIK **0001690820**, with `User-Agent: Clarion Research <OPERATOR_EMAIL>`.

| Document | Filed | Accession | Period |
|---|---|---|---|
| 10-K FY2025 | 2026-02-18 | 0001690820-26-000009 | 2025-12-31 |
| 10-Q Q1 2026 | 2026-04-29 | 0001690820-26-000035 | 2026-03-31 |
| 10-Q Q2 2026 | 2026-07-29 | 0001690820-26-000055 | 2026-06-30 |
| DEF 14A | 2026-03-25 | 0001690820-26-000024 | record date 2026-03-10 |
| 10-K FY2024 (baseline) | 2025-02-19 | 0001690820-25-000074 | 2024-12-31 |

### 2A. The complete Related Party Transactions note — FY2025 10-K, Note 6

Every agreement, with dollar amounts. **All quotes verbatim from Note 6 unless stated.** (Filing renders as "$ 2 million" with a space; preserved.)

**(i) Lease Agreements — the IRC leases. THIS IS THE DIRECT TEST OF THE HYPOTHESIS.**
> "In November 2014, the Company and DriveTime Automotive Group, Inc. (together with its consolidated affiliates, collectively, "DriveTime"), a related party of the Company due to Ernest Garcia II, Ernest Garcia III, and entities controlled by one or both of them (collectively the "Garcia Parties") controlling and owning substantially all of the interests in DriveTime, entered into a lease agreement, governing the occupation of two inspection and reconditioning centers in Blue Mound, Texas and Delanco, New Jersey. The lease for the Blue Mound, Texas location expires in 2029, with two five-year renewal options. Pursuant to that lease agreement, the Company has made monthly lease payments based on DriveTime's actual rent expense and the Company was responsible for the actual insurance costs, tenant improvements required to conduct operations, and real estate taxes. In March 2025, we assumed DriveTime's lease at the Blue Mound, Texas locations. The lease for the Delanco, New Jersey location expires in 2032, with no further renewal options."

> "In February 2017, the Company entered into a lease agreement with DriveTime for sole occupancy of a fully operational inspection and reconditioning center in Winder, Georgia. In May 2024, the lease expiration for the Winder, Georgia location was extended to 2030, subject to two remaining renewal options of five years each."

> "Expenses related to these operating lease agreements are allocated based on usage to inventory and selling, general and administrative expenses in the accompanying consolidated balance sheets and statements of operations. Costs allocated to inventory are recognized as cost of sales when the inventory is sold. **Total costs related to these operating lease agreements, including those noted above, were $ 2 million, $ 3 million, and $ 3 million, for the years ended December 31, 2025, 2024, and 2023, respectively**, allocated between inventory and selling, general, and administrative expenses."

**$2M / $3M / $3M.** Against FY2025 cost of sales of **$16,130 million**. This is **0.012% of COGS**. Three of CVNA's Reconditioning Sites are leased from DriveTime; the company operates a network with capacity for ~1.5 million vehicles/year.

Note the direction of the March 2025 change: CVNA **assumed** DriveTime's Blue Mound lease — i.e. it took *more* cost onto its own books, not less.

**(ii) Office Leases**
> "In September 2016, the Company entered into a lease for office space in Tempe, Arizona. In connection with that lease, the Company entered into a sublease with DriveTime for the use of another floor in the same building… The lease and sublease expired in February 2024. The rent expense incurred related to the first floor sublease was less than $ 1 million during each of the years ended December 31, 2024 and 2023."

> "In December 2019, Verde Opportunity Heath LLC, an affiliate of DriveTime ("Verde"), purchased an office building in Tempe, Arizona that the Company leased from an unrelated landlord prior to Verde's purchase… **The rent expense incurred under the lease with Verde was $ 1 million during each of the years ended December 31, 2025, 2024, and 2023.**"

> ⚠️ **Disclosure drift flag:** the Q2 2026 10-Q describes this same transaction as "In December 2019, **DriveTime** purchased an office building in Tempe, Arizona" — dropping the Verde entity name entirely. Same building, same lease, different named counterparty across two filings six months apart. Minor, but it is exactly the kind of entity-naming imprecision Gotham attacks.

**(iii) Wholesale Vehicle Sales and Purchases**
> "DriveTime purchases wholesale vehicles from the Company through competitive auctions that are open to other dealers. As a result, **the Company recognized $ 27 million, $ 12 million, and $ 10 million of wholesale sales and revenues from DriveTime** during the years ended December 31, 2025, 2024, and 2023, respectively. **The Company purchased $ 12 million, $ 4 million and $ 2 million of vehicles from DriveTime** through competitive auctions that are open to other dealers during the years ended December 31, 2025, 2024, and 2023 respectively."

**(iv) Wholesale Marketplace Revenues — CVNA SELLS reconditioning TO DriveTime**
> "DriveTime sells vehicles to, and purchases vehicles from, third parties and the Company through the Company's wholesale marketplace platform. These transactions occur through competitive auctions in which all registered buyers and sellers are able to bid on and purchase, or list and sell, wholesale vehicles. **In addition, beginning in September 2023, certain auction locations generally provide customers, including DriveTime, with reconditioning services.** As a result, **the Company recognized $ 12 million, $ 16 million, and $ 9 million of wholesale sales and revenues from DriveTime** during the years ended December 31, 2025, 2024, and 2023, respectively. **The Company recognized less than $ 1 million, $ 2 million, and less than $ 1 million of cost of sales to DriveTime related to reconditioning services** during the years ended December 31, 2025, 2024, and 2023, respectively."

**Direction of flow: CVNA is the reconditioning SERVICE PROVIDER to DriveTime, not the recipient.**

**(v) Retail Vehicle Acquisitions and Reconditioning — the closest thing to the hypothesised mechanism**
> "During the second quarter of 2021, the Company began acquiring reconditioned retail vehicles from DriveTime. The purchase price of each vehicle was equal to the wholesale price of the vehicle plus a fee for transportation and reconditioning services. **As of December 31, 2024, the Company had no amounts included in vehicle inventory related to these vehicles and reconditioning services** in the accompanying consolidated balance sheets. **The Company recognized less than $ 1 million and $ 4 million of cost of goods sold during the years ended December 31, 2024 and 2023**, respectively, related to these vehicles."

> ⚠️ **Note the stale disclosure:** this paragraph in the **FY2025** 10-K gives figures only for **2024 and 2023** — no 2025 number and no 2025 balance-sheet date. Every other paragraph in Note 6 gives a three-year series. Either the programme is dead (most likely — 2022 was $22M per Gotham, 2023 $4M, 2024 <$1M, a clear wind-down) or the disclosure was not refreshed. **This is a legitimate, verifiable disclosure gap and is the single item in Note 6 most directly on our hypothesis.**

**(vi) Master Dealer Agreement — the largest related-party item by far, and it is INCOME to CVNA**
> "In December 2016, the Company entered into a master dealer agreement with DriveTime (the "Master Dealer Agreement"), most recently amended in April 2021, pursuant to which the Company may sell VSCs to customers purchasing a vehicle from the Company. The Company earns a commission on each VSC sold to its customers and DriveTime is obligated by and subsequently administers the VSCs. The Company collects the retail purchase price of the VSCs from its customers and remits the purchase price net of commission to DriveTime. The Master Dealer Agreement further allows the Company to receive payments for excess reserves based on the performance of the VSCs versus the reserves held by the VSC administrator, once a required claims period for such VSCs has passed. **During the years ended December 31, 2025, 2024, and 2023, the Company recognized $ 338 million, $ 193 million, and $ 138 million, respectively, of commissions earned on VSCs** sold to its customers and administered by DriveTime, net of a reserve for estimated contract cancellations, and payments for excess reserves to which it expects to be entitled, which are included in other sales and revenues"

Prior-year comparative from the **FY2024** 10-K: "$ 193 million, $ 138 million, and $ 176 million" for 2024/2023/**2022**. So the series is **2022 $176M → 2023 $138M → 2024 $193M → 2025 $338M**. The 2025 jump is **+75% YoY**, far outpacing the +43% growth in retail units.

**(vii) Limited warranty administration — an expense to CVNA**
> "Beginning in 2017, DriveTime also administers the Company's limited warranty provided to all customers. The Company pays a per-vehicle fee to DriveTime to administer the limited warranty included with every purchase. **The Company incurred $ 24 million, $ 19 million, and $ 17 million** during the years ended December 31, 2025, 2024, and 2023, respectively, related to the administration of limited warranty."

Per retail unit: $24M/596,641 = **$40.22/unit** (2025); $19M/416,348 = **$45.64/unit** (2024). Declining per unit.

**(viii) Profit Sharing Agreement**
> "In 2022, the Company began selling equivalent offerings from DriveTime, pursuant to the Master Dealer Agreement discussed above, and all rights and obligations in connection with existing RH [Road Hazard] and PPM [Pre-Paid Maintenance] contracts were transferred to DriveTime (the "Transferred Contracts"). Finally, in December 2022, the Company entered into a profit sharing agreement with DriveTime with regard to the Transferred Contracts… **The Company recognized $ 9 million in revenue during the year ended December 31, 2025, and $ 7 million in revenue during each of the years ended December 31, 2024 and 2023** under the Profit Sharing Agreement."

> 📌 **Relevant to the hypothesis:** "Pre-Paid Maintenance" contracts — i.e. *vehicle maintenance* obligations — were **transferred to DriveTime** in 2022. DriveTime now bears the administration/obligor risk on PPM and Road Hazard, and CVNA books a profit share. This is the only place in the filings where a **maintenance**-type liability demonstrably sits with the related party. But it is **post-sale customer maintenance**, not **pre-sale inventory reconditioning**, and CVNA receives $9M *from* it rather than paying for it.

**(ix) Servicing and Administrative Fees — includes CVNA's direct rebuttal to Gotham**
> "DriveTime provides servicing and administrative functions associated with the Company's finance receivables. Servicing and administrative functions are outsourced services in which DriveTime has developed significant expertise. **The Company incurred expenses of $ 6 million, $ 10 million, and $ 13 million for the years ended December 31, 2025, 2024, and 2023**, respectively, related to these services. **The Company sold no finance receivables to DriveTime in each of the years ending December 31, 2017 through December 31, 2025.**"

**(x) Aircraft Time Sharing Agreement**
> "The Company entered into an agreement to share usage of two aircraft owned by Verde and operated by DriveTime on October 22, 2015, and the agreement was subsequently amended in 2017. Pursuant to the agreement, the Company agreed to reimburse DriveTime for actual expenses for each of its flights… **The Company reimbursed DriveTime less than $ 1 million** under this agreement during each of the years ended December 31, 2025, 2024, and 2023."

**(xi) Accounts Payable Due to Related Party**
> "As of December 31, 2025 and 2024, **$ 21 million and $ 17 million**, respectively, was due to related parties primarily related to the agreements mentioned above"

**(xii) Tax Receivable Agreement — by far the largest related-party BALANCE**
> "As further discussed in Note 14 — Income Taxes, as of December 31, 2025 and 2024, **the Company recorded a tax receivable agreement liability of $ 2.3 billion and $ 82 million**, respectively, **of which $ 1.7 billion and $ 61 million**, respectively, **is due to related parties**. Refer to Note 14 — Income Taxes for further discussion of the TRA. **During the year ended December 31, 2025, the Company made TRA payments of $ 17 million, of which $ 13 million was paid to related parties.**"

Proxy adds the Garcia-specific split, verbatim (DEF 14A, "Tax Receivable Agreement"):
> "As of December 31, 2025, we recorded a TRA liability of $2.3 billion, of which $1.7 billion will be paid to related parties, and **of which $1.6 billion will be paid to the Garcia Parties and entities controlled by them**. During the year ended December 31, 2025, the Company made TRA payments of $17 million, of which $13 million was paid to related parties, and **of which $12 million was paid to the Garcia Parties**."

**The mechanism, confirmed verbatim from Note 14 — Income Taxes:**
> "During the year ended December 31, 2025, the Company (i) **released $ 2.2 billion of its valuation allowance through income tax (benefit) provision**…; (ii) established $ 277 million of deferred tax assets related to increases in tax basis in Carvana Group through additional paid-in capital…; (iii) and **recorded $ 547 million of income tax benefit as a result of current year activity**"

> "In connection with the Company's conclusion that it was more likely than not that its deferred tax assets subject to the TRA would be realized, the Company determined it was probable its remaining TRA liability… **will be paid.** As such, during the year ended December 31, 2025, **the Company recorded TRA expense of $ 2.2 billion which was recorded to other expense (income), net**"

And the split, from the proxy (DEF 14A, verbatim):
> "**We expect to benefit from the remaining 15% of any tax benefits that we actually realize**" — i.e. **85% of realised tax savings flow to the pre-IPO LLC unitholders**, principally the Garcia Parties.

> 🔴 **This is the single largest related-party number in the entire filing set and it is almost invisible in the short-seller debate.** The TRA liability went from **$82 million to $2.3 billion in one year** — a **28x increase** — of which **$1.7bn is owed to related parties and $1.6bn specifically to the Garcia family.**
>
> **The two entries net out on the P&L but not economically.** The $2.2bn valuation-allowance release is a **non-cash accounting benefit** (it reduces *future* cash taxes); the offsetting $2.2bn TRA expense is a **real future cash obligation to the Garcias**. Under the TRA's 85/15 split, the moment CVNA became confident it would realise its deferred tax assets, **85% of that value was contractually committed to the controlling family** and only 15% retained for public shareholders.
>
> This is fully disclosed and entirely legal — it is standard Up-C structure. But it is, in cash terms, **by far the largest transfer of value from Carvana Co. to the Garcia Parties in the company's history, and it happened in FY2025.** Actual TRA cash paid is still small and ramping: **$17M in FY2025 ($13M to related parties) → $37M in H1 2026 alone ($29M to related parties)**, with "$ 37 million… included in other current liabilities and $ 2.2 billion… included in other liabilities."
>
> **Neither Gotham report addresses this at all.** For a thesis about Garcia-family value extraction, this is a more concrete, better-documented, and vastly larger channel than the reconditioning and servicing lines both Gotham and our original hypothesis focus on.

**(xiii) Tax Payments on Behalf of Non-Controlling Members**
> "during the year ended December 31, 2025, the Company made mandatory composite and non-resident withholding tax payments on behalf of non-controlling members of **$ 4 million, of which $ 3 million was paid on behalf of related parties**." (Proxy adds: "and of which $3 million was paid to the Garcia Parties and entities controlled by them.")

**(xiv) Private Placement (historical)**
> "On July 17, 2023, the Company entered into a Transaction Support Agreement pursuant to which… the Garcia Parties committed to purchase up to $ 126 million of equity in the Company. In satisfaction of that commitment, on August 18, 2023, the Company entered into a Securities Purchase Agreement with the Garcia Parties providing for the purchase of an aggregate of 3.4 million Class A Units, together with 2.7 million shares of Class B common stock, at a price equivalent to $ 46.31 per share of Class A common stock, or $ 37.048 per Class A Unit on an as-exchanged basis."

**(xv) New related party — Mark Walter / CVAN Holdings** (DEF 14A, Certain Relationships):
> "On June 25, 2025, a private consumer products company issued the Company a warrant to purchase shares of its common stock that as of December 31, 2025 Carvana valued at $1.5 million in aggregate. The warrant vests in various tranches through 2029 based on jointly determined performance goals. **Mark Walter, who indirectly controls CVAN Holdings, LLC, which in turn owns 8% of Carvana Co.'s Class B common stock as of March 10, 2026, also has a substantial ownership interest in the warrant issuer.**"

**(xvi) Origin of the relationship** (DEF 14A):
> "Prior to November 1, 2014, Carvana, LLC was a wholly owned subsidiary of DriveTime. On November 1, 2014, DriveTime distributed the units of Carvana, LLC to the unitholders of DriveTime on a pro rata basis, (the "Spinoff"). DriveTime is controlled by our controlling stockholder, Ernest C. Garcia, II, who is also the father of our CEO, Ernest C. Garcia, III."

### 2B. Related-party amounts on the FACE of the income statement — the cleanest single test

FY2025 10-K, Consolidated Statements of Operations (in millions), verbatim line labels:

> "Wholesale sales and revenues, **including $ 39 , $ 28 , and $ 19 respectively, from related parties** — 4,052 / 2,841 / 2,504"
> "Other sales and revenues, **including $ 347 , $ 200 , and $ 145 , respectively, from related parties** — 1,733 / 1,151 / 753"
> "Cost of sales, **including $ 14 , $ 9 , and $ 5 , respectively, to related parties** — 16,130 / 10,797 / 9,047"
> "Selling, general and administrative expenses, **including $ 32 , $ 31 , and $ 33 , respectively, to related parties** — 2,308 / 1,874 / 1,796"

**Summary table (FY, $M):**

| | 2025 | 2024 | 2023 |
|---|---|---|---|
| RP revenue — wholesale | 39 | 28 | 19 |
| RP revenue — other | 347 | 200 | 145 |
| **Total RP revenue** | **386** | **228** | **164** |
| RP cost — COGS | 14 | 9 | 5 |
| RP cost — SG&A | 32 | 31 | 33 |
| **Total RP cost** | **46** | **40** | **38** |
| **NET related-party benefit to CVNA** | **+340** | **+188** | **+126** |
| RP COGS as % of total COGS | **0.087%** | 0.083% | 0.055% |
| RP SG&A as % of total SG&A | **1.39%** | 1.65% | 1.84% |

Q2 2026 10-Q, same lines: "Wholesale sales and revenues, including $ 13 , $ 9 , $ 26 and $ 17 , respectively, from related parties"; "Other sales and revenues, including $ 117 , $ 83 , $ 231 and $ 155 , respectively, from related parties"; "Cost of sales, including $ 4 , $ 4 , $ 9 and $ 7 , respectively, to related parties"; "Selling, general and administrative expenses, including $ 12 , $ 8 , $ 22 and $ 15 , respectively, to related parties". (Q2'26 / Q2'25 / H1'26 / H1'25.)

H1 2026: RP revenue $257M; RP cost $31M; **net +$226M**. RP COGS = $9M / $11,153M = **0.081% of COGS**.

### 2C. Reconditioning cost accounting — where it sits and how it is capitalised

**Inventory policy** (FY2025 10-K, Note 2 — Summary of Significant Accounting Policies):
> "Vehicle inventory consists of used vehicles, primarily acquired directly from customers and at auction. **Direct and indirect vehicle reconditioning costs including parts and labor, inbound transportation costs and other incremental overhead costs are capitalized as a component of inventory.** Inventory is stated at the lower of cost or net realizable value. **Vehicle inventory cost is determined by specific identification.** Net realizable value is the estimated selling price less costs to complete, dispose and transport the vehicles."

**Cost of sales policy** (Note 2):
> "Cost of sales includes the cost to acquire used vehicles and direct and indirect vehicle reconditioning costs associated with preparing the vehicles for resale. **Vehicle reconditioning costs include parts, labor, inbound transportation costs, and other incremental overhead costs, which are allocated to inventory via specific identification and standard costing.** Occupancy and labor costs not related to vehicle acquisition or reconditioning are expensed as incurred as a component of selling, general and administrative expense."

**MD&A restatement of the same** (FY2025 10-K, "Cost of Sales"):
> "Cost of sales includes the cost to acquire, recondition, and transport vehicles associated with preparing them for resale, and wholesale marketplace cost of sales… **Reconditioning costs consist of direct costs, including parts, labor, and third-party repair expenses directly attributable to specific vehicles, as well as indirect costs, such as IRC and auction site overhead.** Transportation costs consist of costs incurred to transport the vehicles from the point of acquisition to the IRC or other site."

**The SG&A exclusion — explicit** (FY2025 10-K, MD&A):
> "**SG&A expenses exclude the costs of inspecting and reconditioning vehicles and transporting vehicles from the point of acquisition to the IRC or other site, which are included in cost of sales**, and payroll costs for our employees related to the development of software products for internal use, which are capitalized to software"

**SG&A footnotes confirming the carve-out:**
> "(1) Compensation and benefits includes all payroll and related costs… **except those related to preparing vehicles for sale, which are included in cost of sales**"
> "(2) Market occupancy costs includes occupancy costs of our vending machine and hubs. **It excludes occupancy costs related to reconditioning vehicles which are included in cost of sales** and the portion related to corporate occupancy which are included in other costs."
> "(3) Logistics includes fuel, maintenance and depreciation related to operating our own transportation fleet, and third-party transportation fees, **except the portion related to inbound transportation, which is included in cost of sales**."

**Logistics split — the one place a real dollar figure is given** (Note 2):
> "The Company's logistics costs related to transporting its used vehicle inventory include fuel, maintenance, and depreciation related to operating its own transportation fleet, and third-party transportation fees. **The portion of these costs related to inbound transportation from the point of acquisition to the inspection and reconditioning center are capitalized to inventory** and then included in cost of sales when the related used vehicle is sold. **Logistics costs not included in cost of sales are included in selling, general and administrative expenses… and were $ 162 million, $ 118 million, and $ 119 million during the years ended December 31, 2025, 2024, and 2023, respectively, excluding compensation and benefits.**"

**Physical footprint** (FY2025 10-K, Item 1):
> "As of December 31, 2025, we continued to leverage our growing network of Reconditioning Sites throughout the U.S. and proprietary software for our vehicle reconditioning and logistics activities that required significant investment in time and capital to develop. **This infrastructure gives us capacity to inspect and recondition approximately 1.5 million cars per year at full utilization.**"

> "Further, the acquisition of ADESA US Auction, LLC in 2022 provided us with 56 additional locations… **As of December 31, 2025, 16 of these ADESA auction sites have been built out to provide IRC capabilities**, and the remaining sites provide continued potential for further growth."

> 🔑 **The critical accounting fact for the hypothesis:** CVNA **capitalises direct AND indirect reconditioning cost — including IRC and auction-site overhead — into inventory**, released to COGS only on sale. **CVNA does not disclose the reconditioning cost per unit, the capitalised reconditioning balance, or the overhead absorption rate anywhere in the filings.** The company discloses *what* is capitalised but never *how much*. This is a real, material opacity — and it is a far better-founded concern than the related-party angle, because the amounts are large and entirely undisclosed, whereas the related-party reconditioning amounts are small and fully disclosed. **However, this is an internal-absorption question, not a related-party question.** See §3, Mechanism 6.

### 2D. Retail GPU and its components

**Key Operating Metrics** (FY2025 10-K, verbatim table):

| | 2025 | 2024 |
|---|---|---|
| Retail units sold | 596,641 | 416,348 |
| Average monthly unique visitors (thousands) | 18,487 | 17,248 |
| Total website units | 75,683 | 53,360 |
| **Total gross profit per unit** | **$7,026** | **$6,908** |
| **Total gross profit per unit, non-GAAP** | **$7,182** | **$7,196** |

**GPU definition — note that it is a blended, not a retail-only, metric** (verbatim):
> "We define total gross profit per unit as the aggregate gross profit in a given period, divided by retail units sold in that period, including gross profit generated from the sale of retail vehicles, gains on the sales of loans originated to finance the vehicles, commissions on sales of VSCs, GAP waiver coverage and other complementary products, and gross profit generated from wholesale sales of vehicles."

CVNA's own justification for the blending (verbatim):
> "Gross profits generated from the sale of retail and wholesale units are interrelated. For example, our nationwide reconditioning and inspection centers are designed to produce vehicles for both retail and wholesale sales, our vehicle storage locations have shared parking for both retail and wholesale vehicles, and our integrated multi-vehicle logistics and last mile delivery network is operated in service of both retail and wholesale sales. **Such interrelationships require us to share finite operational capacity and optimize joint decisions between retail and wholesale sales**"

**Component gross profit, verbatim from MD&A:**
> "Retail vehicle gross profit increased by $599 million to $2.0 billion during the year ended December 31, 2025… Additionally, **retail vehicle gross profit per unit was approximately flat at $3,315 for the year ended December 31, 2025, compared to $3,312 for the year ended December 31, 2024.**"

> "Wholesale gross profit increased by $135 million to **$481 million** during the year ended December 31, 2025, compared to $346 million… an increase in wholesale units sold to **297,643** from 199,780… along with an increase in wholesale vehicle gross profit per wholesale unit to **$1,015** from $996… the increase was driven by an increase in marketplace gross profit by $32 million to **$179 million**… due to an increase in the number of wholesale marketplace units transacted to **1,006,551** from 955,802"

> "**Other sales and revenues consist of 100% gross margin products for which gross profit equals revenue.** Therefore, changes in other gross profit and the associated drivers are identical to changes in other sales and revenues"

**DERIVED GPU DECOMPOSITION — FY2025** *(my arithmetic; each input quoted above)*

| Component | Gross profit ($M) | Per retail unit | % of $7,026 GPU |
|---|---|---|---|
| Retail vehicle | 1,978 *(=$3,315 × 596,641)* | $3,315 | **47.2%** |
| Wholesale (incl. marketplace) | 481 | $806 | **11.5%** |
| Other (finance + VSC + GAP + insurance) | 1,733 | $2,905 | **41.3%** |
| **Total** | **4,192** | **$7,026** | **100%** |

**Reconciliation check: 1,978 + 481 + 1,733 = 4,192 — matches reported gross profit of $4,192M exactly.** ✅

**Within "Other" ($1,733M):**

| Sub-component | $M | Per retail unit | % of total GPU | Source |
|---|---|---|---|---|
| Gain on loan sales | 1,200 | $2,011 | **28.6%** | Note 7 |
| VSC commissions (DriveTime — related party) | 338 | $567 | **8.1%** | Note 6 |
| Profit sharing (DriveTime — related party) | 9 | $15 | 0.2% | Note 6 |
| Residual (GAP, insurance, interest income) | ~186 | ~$312 | ~4.4% | derived |

Related-party "other sales and revenues" per the income statement face = **$347M** = $338M VSC + $9M profit sharing. ✅ **Reconciles exactly.**

> 🔑 **Load-bearing finding: 41.3% of CVNA's total GPU is 100%-gross-margin "other" revenue, of which the two largest pieces are gain-on-loan-sale (28.6% of GPU) and DriveTime-administered VSC commissions (8.1% of GPU). Metal margin — the actual car business — is only 47.2% of GPU.**

**Gain on loan sales** (Note 7, verbatim):
> "The total gain related to finance receivables sold to financing partners and pursuant to securitization transactions was **$ 1.2 billion, $ 755 million, and $ 434 million during the years ended December 31, 2025, 2024, and 2023**, respectively, which is included in other sales and revenues"

Growth: 2023 $434M → 2024 $755M (+74%) → 2025 $1,200M (+59%). Retail units grew +33% then +43%. **Gain on sale is growing materially faster than units in both years.** MD&A attributes this to "increased retail units sold, loan sale volume, **and loan sale spreads**, and to higher VSC conversion rates."

**Q2/H1 2026 — GPU IS NOW COMPRESSING:**

| | Q1 2026 | Q1 2025 | Δ | Q2 2026 | Q2 2025 | Δ | H1 2026 | H1 2025 | Δ |
|---|---|---|---|---|---|---|---|---|---|
| Retail units sold | 187,393 | 133,898 | **+39.9%** | 197,325 | 143,280 | **+37.7%** | 384,718 | 277,178 | **+38.8%** |
| Gross profit ($M) | 1,271 | 929 | +36.8% | 1,384 | 1,064 | +30.1% | 2,655 | 1,993 | +33.2% |
| **Total GPU** | **$6,782** *(derived)* | $6,938 *(derived)* | **−2.2%** | **$7,014** | $7,426 | **−5.5%** | **$6,901** | $7,190 | **−4.0%** |
| Total GPU, non-GAAP | n/d | n/d | | $7,125 | $7,580 | −6.0% | $7,021 | $7,367 | −4.7% |

*(Q1 GPU derived as gross profit ÷ retail units from the Q1 2026 10-Q income statement and KPI table; the Q1 filing's own GPU line was not separately extracted. Q1 2026 related-party lines: wholesale revenue $13M, other revenue $114M, COGS $5M, SG&A $10M.)*

> 📌 **Units +38%, GPU −4 to −6%.** Gross profit is growing well below unit growth. If the bull case rests on scale economics lifting GPU, H1 2026 does not support it. *(This is an observation from the filings, not a verdict.)*

### 2E. Receivables sale accounting, gain-on-sale treatment, retained interests, and who buys the loans

**Structure** (Note 7):
> "The Company originates loans for its customers and sells them to partners and investors pursuant to finance receivable sale agreements. Historically, the Company has sold loans through two types of arrangements: forward flow agreements and fixed pool loan sales, including securitization transactions. **The Company completes loan sales without recourse for their post-sale performance** and makes customary representations and warranties as part of these transactions."

**Buyer #1 — Ally (unrelated third party):**
> "In December 2016, the Company entered into a master purchase and sale agreement (the "Ally MPSA") with Ally Bank and Ally Financial Inc. (together "Ally")… On October 28, 2025, the Ally MPSA was further amended to increase the commitment by Ally to purchase up to **$ 6.0 billion** of principal balance of finance receivables between October 28, 2025 and October 27, 2026"

> "During the years ended December 31, 2025, 2024, and 2023, **the Company sold $ 4.7 billion, $ 3.0 billion, and $ 3.6 billion**, respectively, in principal balances of finance receivables under the Ally MPSA and had $ 4.9 billion of unused capacity as of December 31, 2025."

Q2 2026 10-Q adds: "**On July 27, 2026**, the Company and Ally amended the Ally MPSA to, among other things, **increase the commitment by Ally to purchase up to $ 8.0 billion** of principal balances of finance receivables between July 27, 2026 and July 26, 2027". **Ally expanded its commitment from $6bn to $8bn six months AFTER the Gotham reports** — a well-capitalised, regulated, arm's-length counterparty increasing exposure post-allegation. Meaningful evidence against the "no real third-party demand" thesis.

**Buyer #2 — Securitization trusts:**
> "During the years ended December 31, 2025, 2024 and 2023, the Company sold **$ 3.5 billion, $ 3.8 billion and $ 2.8 billion**, respectively, in principal balances of finance receivables through securitization transactions."

**Buyer #3 — Fixed pool loan sales (this is Gotham's "third parties"):**
> "During the year ended December 31, 2025, the Company entered into **three separate definitive loan purchase agreements with three separate independent, third-party purchasers** for the sale of up to a total of **$ 12 billion** of principal balance of finance receivables through the fourth quarter of 2027. These agreements formalize existing relationships with loan purchasers and establish defined expectations for loan sale volume and sale procedures"

> "During the year ended December 31, 2025, and 2024, **the Company completed fixed pool loan sales of $ 4.2 billion and $ 1.5 billion**, respectively, in principal balances of finance receivables **to unrelated third parties**. There were no fixed pool loan sales other than securitization transactions during the years ended December 31, 2023. The Company had $ 11.3 billion of unused capacity under the definitive loan purchase agreements as of December 31, 2025."

**FY2025 total loan sales: $4.7bn (Ally) + $3.5bn (securitization) + $4.2bn (fixed pool) = $12.4bn**, generating $1.2bn of gain = **9.7% blended gain-on-sale margin**.

> 🔴 **The single biggest disclosure gap in the filings.** The three fixed-pool purchasers are described only as "three separate **independent, third-party** purchasers" and "**unrelated** third parties". **They are not named.** Fixed-pool volume went from $0 (2023) → $1.5bn (2024) → **$4.2bn (2025)** — this is the *fastest-growing* channel and the *least* transparent. Gotham's 0.117% servicing-fee anomaly is calculated precisely against this "Third parties" bucket. **CVNA asserts they are unrelated; the filings provide no way for an outside investor to verify that.**

**Retained interests / VIE treatment** (Note 8):
> "The net proceeds from the sales are the fair value of the assets obtained as part of the transactions and typically include cash and **at least 5% of the beneficial interests issued by the securitization trusts to comply with the Risk Retention Rules**"

> "**As of December 31, 2025, the Company was not the primary beneficiary of these securitization trusts because its retained interests in the VIEs do not have exposures to losses or benefits that could potentially be significant to the VIEs. As such, the Company does not consolidate the securitization trusts.**"

> "The assets the Company retains in the unconsolidated VIEs are presented as beneficial interests in securitizations… which as of December 31, 2025 and 2024 were **$ 486 million and $ 464 million**, respectively. The Company held no other assets or liabilities related to its involvement with unconsolidated VIEs"

Breakdown (Note 8 table): Rated notes $378M / Certificates and other assets $108M = $486M total, carrying value = total exposure. Amortized cost $492M vs fair value $486M — **certificates are carried at $108M vs $116M amortized cost, a $8M unrealised loss**; rated notes $378M vs $376M, a $2M gain.

> 📌 **$486M of retained interests against $12.4bn of annual loan sales is only 3.9%** — consistent with minimum risk retention. The gain-on-sale is therefore largely cash-realised, not a paper mark on retained assets. **This is meaningful evidence AGAINST the "fictitious gain" version of Gotham's claim.** The gain could still be inflated via sale *price* (Gotham's actual argument), but it is not a non-cash retained-interest mark.

**NEW POST-GOTHAM DISCLOSURE — the clean-up call mechanism** (Q1 2026 10-Q and Q2 2026 10-Q, Note 6; **absent from the FY2025 10-K and FY2024 10-K**):
> "During the six months ended June 30, 2026 and 2025, **DriveTime, as servicer, exercised its optional clean-up call on certain 2019, 2020, and 2021 securitization trusts.** Optional clean-up calls are customary features of automobile securitization transactions and typically exercised when a loan pool has amortized down to a pre-determined percentage of its original balance. These clean-up calls resulted in the Company receiving zero during each of the three months ended June 30, 2026 and 2025 and less than $ 1 million and zero during the six months ended June 30, 2026 and 2025, respectively, attributable to its retained interests in such trusts at the time of exercise."

> 🔑 **This is a disclosed, legitimate mechanism by which CVNA-originated loans end up on Bridgecrest/DriveTime's balance sheet without CVNA ever "selling loans to DriveTime."** It partially answers Gotham's "How?" — but only for **seasoned 2019–2021 vintages amortised down to clean-up call thresholds**, which cannot explain loans on recently-sold vehicles. Gotham's 34 VINs would need to be checked against origination vintage to test this. **I could not do that — the VIN list is in the 2.1 MB Feb 18 PDF I did not fully parse.**

### 2F. Disclosure escalation timeline — direct evidence Gotham moved the filings

This is a clean, dated, three-step expansion of the related-party loan-sale disclosure. **Each step follows a Gotham publication.**

| Filing | Filed | Servicing & Administrative Fees paragraph — verbatim |
|---|---|---|
| **10-K FY2024** | 2025-02-19 *(pre-Gotham)* | "DriveTime provides servicing and administrative functions associated with the Company's finance receivables. The Company incurred expenses of $ 10 million, $ 13 million, and $ 10 million for the years ended December 31, 2024, 2023, and 2022, respectively, related to these services." — **no statement about loan sales to DriveTime at all** |
| **10-K FY2025** | 2026-02-18 *(3 wks after Gotham #1)* | *(adds)* "**The Company sold no finance receivables to DriveTime in each of the years ending December 31, 2017 through December 31, 2025.**" |
| **10-Q Q1 2026** | 2026-04-29 *(post Gotham #1 + #2)* | *(broadens)* "The Company sold no finance receivables to DriveTime **or any of its affiliates** in each of the three months ended March 31, 2026 and 2025." **+ adds the entire clean-up call paragraph (new)** |
| **10-Q Q2 2026** | 2026-07-29 | Retains both. |

**Why "or any of its affiliates" matters:** Bridgecrest Acceptance Corp. is a DriveTime *affiliate*, not DriveTime itself. Gotham's central claim is that CVNA "narrowly claims it hasn't sold loans directly to DriveTime." CVNA has now closed that specific loophole **in a signed SEC filing** — which materially raises the company's legal exposure if untrue. That is a real, dated, adversarial-process outcome. **Gotham forced an on-the-record denial.**

**The one inconsistency that Gotham correctly identified and that PERSISTS.** The FY2025 10-K risk factor still says (Item 1A, verbatim):
> "We maintain a business relationship with DriveTime… **We are party to a number of arrangements with DriveTime and its affiliates that cannot be assumed to have been negotiated at arm's length.** We continue to periodically engage DriveTime, its affiliates, and other entities controlled by our controlling stockholder to provide us with certain services, including but not limited to, lease agreements, the administration of VSCs, and the servicing of automotive finance receivables originated by us. **DriveTime has also in the past and may in the future purchase or sell certain vehicles or automotive finance receivables from or to us.**"

The FY2024 version was near-identical. So: **Item 1A says DriveTime "has also in the past… purchase[d] or sold… automotive finance receivables from or to us," while Note 6 says CVNA "sold no finance receivables to DriveTime… 2017 through… 2025."** These can be reconciled (purchases *from* DriveTime; or sales before 2017), but the filing never reconciles them. **Gotham's criticism on this specific point is fair and remains unaddressed.**

Note also the risk factor's own admission, verbatim: **"that cannot be assumed to have been negotiated at arm's length."** CVNA concedes the arm's-length point in its own risk factors.

### 2G. Auditor, internal control, entity structure, ownership

**Auditor:** Grant Thornton LLP.
> "/s/ GRANT THORNTON LLP … **We have served as the Company's auditor since 2015.**"

Unqualified opinion on both financial statements and ICFR. **No material weakness. No critical audit matter escalation identified. No Item 4.01 or 4.02 8-K through 2026-09-03.**

Gotham's auditor argument, verbatim: *"Carvana, DriveTime/Bridgecrest, GoFi all share the same auditor, Grant Thornton. Same auditor as Tricolor."* — This is an association argument (Tricolor was a subprime auto lender that collapsed), not evidence about CVNA's audit.

**Entity structure — the Up-C.** Carvana Co. (NYSE: CVNA, the public company) holds an interest in **Carvana Group, LLC**, the operating partnership. DEF 14A, verbatim:
> "Under the exchange agreement, LLC Unitholders (and certain permitted transferees thereof) may exchange at any time their LLC Units on a **five-to-four conversion ratio** for either shares of our Class A common stock or for cash, at the Company's discretion."

> "As a partnership, Carvana Group is not subject to U.S. federal and certain state and local income taxes. Any taxable income or loss generated by Carvana Group is passed through to and included in the taxable income or loss of its members (LLC Unitholders), including Carvana Co."

**One reportable segment** (Note): "the Company has determined that it currently operates with one operating segment and therefore one reportable segment. The CODM is the chief executive officer and focuses on consolidated results, specifically consolidated net income." **No segment disaggregation is available to test finance vs. retail economics separately.**

**Share counts** (DEF 14A, record date 2026-03-10, **PRE-split**):
> "As of the Record Date, Carvana had **142,993,769 shares of Class A common stock and 76,109,471 shares of Class B common stock outstanding.**"

**Dual-class mechanics, verbatim:**
> "Ernest C. Garcia, II, Ernest C. Garcia, III, and entities controlled by one or both of them (collectively, the "Garcia Parties") are **entitled to ten votes per share of Class B common stock** they beneficially own, **for so long as the Garcia Parties maintain, in the aggregate, direct or indirect beneficial ownership of at least 25% of the outstanding shares of Class A common stock**, determined assuming that all of the Class A common units ("Class A Units") of Carvana Group, LLC were exchanged for Class A common stock. **As of the Record Date, the Garcia Parties' ownership met this condition.** All other holders of Class B common stock are entitled to one vote per share."

**Beneficial ownership table** (DEF 14A, as of 2026-03-10) — verbatim figures:

| Beneficial Owner | Class A shares | Class A % | Class B shares | Class B % | **Voting %** |
|---|---|---|---|---|---|
| **Ernest C. Garcia, II** | — | — | **42,442,317** | **56%** | **50%** |
| **Ernest C. Garcia, III** | 2,307,878 | 2% | **27,666,483** | **36%** | **33%** |
| **Garcia combined (sum)** | | | **70,108,800** | **92%** | **83%** |
| CVAN Holdings, LLC (Mark Walter) | 200,001 | — | 5,995,376 | 8% | 1% |
| T. Rowe Price Associates | 17,787,942 | 12% | — | — | * |
| The Vanguard Group | 16,783,099 | 12% | — | — | * |
| BlackRock, Inc. | 10,760,106 | 8% | — | — | * |

> "We are a "**controlled company**" under the NYSE corporate governance rules, due to the Garcia Parties' beneficial ownership of **more than 50% of the combined voting power** of Carvana Co."

Garcia III footnote (8), verbatim: "This number includes 3,880,462 shares of Class B common stock owned directly by Mr. Garcia III, 11,834,021 shares of Class B common stock owned by the Irrevocable Trust and 11,952,000 shares of Class B common stock owned by the Multi-Generational Trust. These shares of Class B common stock together with the corresponding LLC Units may be exchanged for 27,666,483 shares of Class A common stock. These shares of Class B common stock, on an as converted basis, **represent approximately 13% of the shares of Class A common stock that would be outstanding** if all outstanding LLC Units were exchanged"

**Pledges:**
- **Garcia family: NO pledge disclosed** in the DEF 14A ownership footnotes. Company policy (verbatim): "The policy also prohibits certain other transactions, including hedging or monetization transactions—e.g., zero-cost collars, forward sale contracts, and arrangements by directors, officers and certain other employees from **pledging company securities as collateral for a loan** (without adequate assurance of other available assets to satisfy the loan)." **Note the parenthetical carve-out** — the prohibition is not absolute.
- **CVAN Holdings (Mark Walter) — FULLY PLEDGED**, verbatim footnote (3): "**CVAN has pledged all of its LLC Units and all of its shares of Class B common stock to secure its obligations under one or more prepaid variable forward sale contracts and certain margin loans with an unaffiliated third party.**" (per Schedule 13G/A filed 2025-08-15). A forced unwind of ~6.0M Class B units (30M post-split) is a live, disclosed technical risk.

### 2H. Litigation, contingencies, and the warranty cost line (Note 16)

**The securities class action Gotham referenced — identified and status-checked.** FY2025 10-K, Note 16, verbatim:
> "On August 3, 2022, a putative class action complaint titled **John Brent v. Carvana Co., et al.** was filed in the United States District Court for the District of New Jersey… asserts violations of Section 10(b) and 20(a) of the Securities Exchange Act of 1934… The two cases were then consolidated and subsequently transferred to the United States District Court for the District of Arizona… as **In re Carvana Co. Securities Litigation, United States District Court for the District of Arizona (Case No. CV-22-2126-PHX-MTL)**."

> "**On December 16, 2024, the Company's motion to dismiss the consolidated complaint, as amended, was granted** with respect to alleged violations of Section 20A of the Exchange Act and Section 12(a)(2) of the Securities Act, **granted in part and denied in part with respect to alleged violations of Section 10(b) and Rule 10b-5** of the Exchange Act **and Section 11 of the Securities Act, and denied** with respect to alleged violations of Section 20(a) of the Exchange Act and Section 15 of the Securities Act. **The Company is engaged in discovery** and intends to continue vigorously defending the remaining claims… **At this time, the Company is not in a position to assess the likelihood of any potential loss** or adverse effect on its financial condition or to estimate the amount or range of potential losses, if any, from this action."

> 📌 **This confirms and dates Gotham's framing.** The core fraud claims (§10(b)/Rule 10b-5, §11, §20(a), §15) **survived** the motion to dismiss in December 2024 and the case is **in discovery** — which is exactly why DriveTime's financials became a sealing dispute, and why Gotham's FOIA route mattered. **This is a live, surviving securities-fraud case against CVNA and named officers.** It is the most concrete catalyst risk identified in this file.

**Reserve against it — very small:**
> "As of December 31, 2025 and 2024, the Company had **an accrual for unresolved legal matters**, including, if applicable, those discussed above, **of $ 14 million and $ 10 million**, respectively."

**NEW state-AG exposure — "lending practices" added in FY2025.** Comparing the two 10-Ks verbatim:

| | State AG inquiry scope |
|---|---|
| **FY2024 10-K** | "inquiries regarding the Company's inspection, reconditioning, advertising, sale, delivery, titling, registration, and post-sale service of retail vehicles" |
| **FY2025 10-K** | "inquiries regarding the Company's inspection, reconditioning, advertising, sale, delivery, titling, registration, **lending practices**, and post-sale service of retail vehicles" |

Both years carry the same escalated verb ("**have resulted and may again result** in state Attorney General offices filing claims"). **The addition of "lending practices" to the enumerated AG-inquiry scope in the FY2025 10-K is new and is directly adjacent to the Gotham loan-sale allegations.** No specific AG action is named.

**Other named matters:** *Carvana, LLC v. IBM Corp.* (S.D.N.Y. 7:23-cv-08616); *Dana Jennings, et al. v. Carvana, LLC* (E.D. Pa. 5:21-cv-05400); *Syretta Harvin et al. v. Carvana, LLC et al.* (E.D. Pa. 2:23-cv-02068); *Saleem Erakat v Carvana Operations HC LLC* (N.D. Cal. 3:26-cv-00263).

**Accrued limited warranty — a real vehicle-maintenance cost, borne by CVNA, and it sits BELOW the gross profit line.**
> "the Company provides a **100 -day or 4,189 -mile limited warranty** to customers to repair certain broken or defective components of each used vehicle sold… The liability was **$ 25 million and $ 21 million**, as of December 31, 2025 and 2024, respectively… **The expense was $ 154 million, $ 116 million, and $ 87 million** for the years ended December 31, 2025, 2024, and 2023, respectively, **and is included in selling, general and administrative expenses**."

| | 2023 | 2024 | 2025 |
|---|---|---|---|
| Warranty repair expense ($M) | 87 | 116 | **154** |
| Per retail unit | $278 | $279 | **$258** |

> 🔑 **Directly relevant to the hypothesis, and it cuts against it.** Post-sale vehicle repair cost is **borne by Carvana itself** ($154M in FY2025), not pushed to DriveTime — CVNA pays DriveTime only **$24M** to *administer* the warranty. The related party administers; **Carvana pays the claims.**
>
> **But note the classification:** this $154M / **$258 per unit** of vehicle repair cost sits in **SG&A, not COGS** — so it does **not** reduce gross profit or GPU. Booking post-sale warranty repair below the gross-profit line is defensible and common, but it means **reported GPU of $7,026 is stated before $258/unit of vehicle-repair cost that is economically part of delivering a working car.** Per-unit warranty cost is *falling* ($278 → $258) while units grow 43% — either genuine quality improvement or reserve-rate favourability; the filings do not let you distinguish.

**Purchase obligations:** "$ 84 million in aggregate over the next three years" for wholesale auction services.

---

## §3 — THE SPECIFIC MECHANISM TEST

Format: **CLAIM → FILING EVIDENCE → GAP.**

### Mechanism 1 — DriveTime provides reconditioning services to CVNA at below-cost prices

**CLAIM (implied by our hypothesis; NOT actually alleged by Gotham).** DriveTime performs reconditioning for CVNA and charges artificially little, so CVNA's COGS is understated and retail GPU overstated.

**FILING EVIDENCE.** *Retail Vehicle Acquisitions and Reconditioning*, Note 6: CVNA bought reconditioned vehicles from DriveTime at "the wholesale price of the vehicle **plus a fee for transportation and reconditioning services**." COGS recognised: **2022 $22M (per Gotham's reading of the FY2024 10-K) → 2023 $4M → 2024 <$1M → 2025 not disclosed.** "As of December 31, 2024, the Company had no amounts included in vehicle inventory related to these vehicles."

Separately, in the *opposite* direction, **CVNA sells reconditioning services TO DriveTime** at its auction sites; CVNA's cost of sales to DriveTime for reconditioning was "**less than $ 1 million, $ 2 million, and less than $ 1 million**" (2025/2024/2023).

**ASSESSMENT: EVIDENCE STRONGLY AGAINST.** The programme is de minimis and **winding down**, and the pricing formula is disclosed and cost-plus (*plus* a fee, not *less* a fee). Even at its 2022 peak of $22M it was 0.24% of that year's COGS. In 2025 the entire related-party COGS line is **$14M against $16,130M (0.087%)**. There is no arithmetic path from these numbers to a material GPU distortion. To move FY2025 GPU by even $100/unit you would need ~$60M of hidden absorbed cost — **4x the entire disclosed related-party COGS line**.

**GAP.** (a) The FY2025 10-K gives **no 2025 figure** for this programme — a genuine, verifiable disclosure gap, though the trend implies ~zero. (b) DriveTime's *own* cost of providing those services is not public except through Gotham's FOIA'd AR, which I did not independently parse. (c) Gotham's own table shows **three irreconcilable sets of numbers** across CVNA 10-K / CVNA DEF 14A / DriveTime AR for this exact line item (see Mechanism 3).

### Mechanism 2 — CVNA occupies DriveTime IRC real estate at below-market rent

**CLAIM.** Three Reconditioning Sites (Blue Mound TX, Delanco NJ, Winder GA) are leased from DriveTime; sub-market rent would understate reconditioning overhead absorbed into inventory.

**FILING EVIDENCE.** "**Total costs related to these operating lease agreements… were $ 2 million, $ 3 million, and $ 3 million**, for the years ended December 31, 2025, 2024, and 2023." Terms are pass-through: "monthly lease payments **based on DriveTime's actual rent expense** and the Company was responsible for the actual insurance costs, tenant improvements required to conduct operations, and real estate taxes." In **March 2025 CVNA assumed** the Blue Mound lease outright.

**ASSESSMENT: EVIDENCE AGAINST, with a caveat.** $2–3M/yr is immaterial against $16.1bn COGS. Even if the rent were 100% subsidised (i.e. true market rent were 10x), the understatement is ~$20–30M = **~$40/unit of GPU on a $7,026 base (0.6%)**. And a pass-through structure at "DriveTime's actual rent expense" is *at cost*, which is neither clearly favourable nor unfavourable — it is the absence of a landlord margin. CVNA *assuming* the lease moves cost toward CVNA.

**GAP.** No market-rent benchmark is disclosed for the three sites; a definitive test would need CoStar-type comparables for Blue Mound TX, Delanco NJ and Winder GA industrial/auto-recon space. **Not attempted.** Also unquantified: how much of the $2M is allocated to inventory vs SG&A ("allocated based on usage").

### Mechanism 3 — Related-party reconditioning figures do not reconcile across documents

**CLAIM (Gotham, verbatim).** "We also find 3 sets of different disclosures for Reconditioning"; "who paid who? • CVNA says it paid DT… • DT says it paid CVNA, but that it also was paid. The numbers don't reconcile with CVNA's. • and the Carvana proxy presents something totally different."

**FILING EVIDENCE.** Gotham's comparison table (report p. 50), verbatim transcription:

| Line | CVNA 2024 10-K | CVNA DEF 14A | DriveTime 2024 AR |
|---|---|---|---|
| 2024 recon services | Inventory vehicles & recon: **0.0** | CVNA revenue from DT recon: **4.2** | DT payment for vehicle recon costs: **4.5** |
| 2023 recon services | **<1.0** | **0.8** | **0.4** |
| 2024 COGS re these vehicles | **1.0** | CVNA expenses from DT recon: **2.7** | …of which in COGS (2024): **3.8** |
| 2023 COGS re these vehicles | **4.0** | **0.5** | …of which in COGS (2023): **0.1** |
| 2022 COGS re these vehicles | **22.0** | — | — |

And for Wholesale Marketplace: CVNA 10-K 2024 **16.0** vs CVNA DEF 14A **11.3** vs DriveTime AR "Fees paid to CVNA" **4.9**.

By contrast, Gotham confirms wholesale vehicle sales **do** reconcile: "The wholesale vehicle sales figures match across all 3 different sources" (2024: 12.0 / 12.2 / 12.5).

**ASSESSMENT: PARTIALLY SUPPORTED — and this is Gotham's best-evidenced point on reconditioning specifically.** I can independently confirm the **CVNA 10-K** column from the primary filings. I **cannot** verify the DriveTime AR column without parsing the FOIA'd PDF. The discrepancies are real *if* Gotham's transcription is accurate. However:
- The absolute amounts are **single-digit millions**. A 3x discrepancy on $4.2M vs $1.0M is $3M — **$5 per retail unit**. It is an *internal-control / disclosure-quality* signal, not a *magnitude* signal.
- Some of the gap is explicable by definitional scope (10-K Note 6 vs proxy Item 404 related-person threshold reporting use different bases and different fiscal presentations), and by gross-vs-net and inventory-vs-COGS timing (note the DriveTime AR itself splits "of which incl. in COGS" vs "of which incl. in inventory" — precisely the capitalisation timing difference CVNA's policy would create).

**GAP.** I did not parse the DriveTime 2024 AR or GoFi 2024 AR PDFs. **A full reconciliation of Gotham's three-column table against the FOIA'd primary documents is the highest-value remaining verification task and is NOT done.** Both PDFs are still live at the Gotham post.

### Mechanism 4 — Bridgecrest absorbs CVNA's bad loans (Gotham's ACTUAL thesis)

**CLAIM (Gotham, verbatim).** "CVNA dumps bad loans onto Bridgecrest, and thus Bridgecrest's pain, is Carvana's gain." "DriveTime marked down its loan portfolio by $900m while CVNA recognized gain on Loan sales of $755m in 2024." "We have uncovered dozens of loans tied to cars that CVNA sold, that appear on Bridgecrest balance sheet and VinAudit reports."

**FILING EVIDENCE.**
- *For CVNA:* "The Company sold no finance receivables to DriveTime **or any of its affiliates**" (Q1/Q2 2026 10-Q) — now covers Bridgecrest explicitly. Loans are sold "without recourse". Retained interests only **$486M vs $12.4bn of FY2025 sales (3.9%)**, at minimum risk-retention levels, and CVNA is "not the primary beneficiary" of the trusts.
- *For Gotham:* the FY2025 risk factor still concedes DriveTime "**has also in the past and may in the future purchase or sell certain vehicles or automotive finance receivables from or to us**" — unreconciled with Note 6.
- *Newly disclosed pathway:* "**DriveTime, as servicer, exercised its optional clean-up call on certain 2019, 2020, and 2021 securitization trusts**" (Q1/Q2 2026 10-Q, **new since the FY2025 10-K**). This is a real, legitimate route for CVNA-originated paper to land on Bridgecrest's balance sheet with no "sale to DriveTime" ever occurring.
- *Also relevant:* DriveTime **is** CVNA's disclosed servicer ("DriveTime provides servicing and administrative functions"), so Bridgecrest appearing as lienholder-of-record on VIN lookups is at least partly explicable by **servicer-of-record vs. owner-of-record** conventions — a distinction Gotham's Feb 18 report does not engage with.

**ASSESSMENT: UNRESOLVED — genuinely open.** CVNA's denial is now explicit, dated and legally exposed. Gotham's VIN evidence is empirical but its interpretation (lienholder ⇒ owner) is contestable. The clean-up call disclosure supports a benign explanation for *seasoned* vintages only.

**GAP.** Resolving this requires: (a) the 34 VINs from the Feb 18 PDF cross-referenced to **origination vintage** — if they are 2019–2021 originations, the clean-up call explains them; if 2024–2025, it does not; (b) Bridgecrest ABS filings (`ABS-EE` loan-level data) matched to CVNA-originated pools; (c) the identity of the three unnamed fixed-pool purchasers. **None of (a), (b), (c) done.**

### Mechanism 5 — The 0.117% servicing fee subsidy

**CLAIM (Gotham).** Bridgecrest charges "third-party" loan purchasers **0.117%/yr** servicing versus **2.903%** for Ally — a ~25x differential. Therefore those "third parties" are being compensated in kind for overpaying CVNA for loans, which manufactures CVNA's gain on sale.

**FILING EVIDENCE.** **NONE — CVNA's filings are silent.** CVNA discloses what *it* pays DriveTime for servicing ("$ 6 million, $ 10 million, and $ 13 million") but discloses **nothing** about what loan *purchasers* pay Bridgecrest. It does not name the three fixed-pool purchasers. It does not disclose gain-on-sale margin by channel.

**ASSESSMENT: UNVERIFIABLE FROM PUBLIC CVNA DOCUMENTS — and this is the most economically serious of Gotham's claims.** If true, it is a genuine round-trip: CVNA books gain-on-sale (28.6% of GPU) funded by a servicing-fee concession from a Garcia-owned entity. The structure would be invisible in CVNA's own statements by construction. Note also that CVNA's *own* servicing rate (1.046% in 2024, per Gotham) is **higher** than the "third party" rate — CVNA pays *more*, which is the opposite of self-dealing in CVNA's favour on that specific line, and slightly awkward for Gotham's framing.

**GAP.** Everything. Depends entirely on Gotham's reconstruction of DriveTime AR denominators, which I did not verify. **Critically: Gotham's fee percentages are ratios of a fee to an average balance the analyst had to estimate.** If the "Third parties" balance of $8,888M is a period-end rather than average balance, or includes non-serviced assets, the percentage moves a lot. **This calculation should be rebuilt from the FOIA'd DriveTime AR before any weight is placed on it.**

### Mechanism 6 — Reconditioning cost capitalisation into inventory (INTERNAL, not related-party)

**CLAIM.** Not made by Gotham. Arises directly from reading CVNA's accounting policy.

**FILING EVIDENCE.** "**Direct and indirect vehicle reconditioning costs including parts and labor, inbound transportation costs and other incremental overhead costs are capitalized as a component of inventory**"; "indirect costs, such as **IRC and auction site overhead**"; allocated "via specific identification and **standard costing**". Capacity is ~1.5 million vehicles/year at full utilisation against **596,641 retail + 297,643 wholesale = 894,284 units in FY2025 (~60% utilisation)**.

**ASSESSMENT: THE REAL, UNQUANTIFIED LEVER — but it is an internal absorption question, NOT a related-party one.** Under standard costing with a capacity-based overhead rate, **rising utilisation mechanically capitalises more overhead into inventory and lifts reported retail GPU**, independent of any related-party transaction. Retail GPU was "approximately flat at $3,315… compared to $3,312" while units grew 43% — an oddly stable number for a business claiming operating leverage. CVNA discloses **no reconditioning cost per unit, no capitalised reconditioning balance, no absorption rate, and no under/over-absorption variance.**

**GAP.** The disclosure simply does not exist. There is **one** partial handle: SG&A logistics of "$ 162 million, $ 118 million, and $ 119 million" is explicitly the *non*-capitalised remainder, implying an undisclosed capitalised inbound-transport figure. Inventory balance and days-to-sale from the balance sheet could bound the capitalised overhead. **Not attempted here** — recommended as follow-up, and materially more promising for the short case than the related-party angle.

### Mechanism 7 — VSC commissions from DriveTime inflate "other" GPU

**CLAIM.** Not our hypothesis, but it is where the money actually is.

**FILING EVIDENCE.** VSC commissions from DriveTime: **$338M (2025) / $193M (2024) / $138M (2023) / $176M (2022)**. FY2025 = **+75% YoY vs +43% unit growth**. H1 2026 **$224M vs $151M (+48%)** vs +38.8% units. These are **100% gross margin** and equal **8.1% of total GPU** ($567/unit). Pricing terms of the Master Dealer Agreement — the commission split with DriveTime — are **not disclosed**. CVNA also pays DriveTime a limited-warranty fee of $24M/$19M/$17M.

**ASSESSMENT: THIS IS THE STRONGEST *DISCLOSED* RELATED-PARTY EARNINGS DEPENDENCY.** $338M of zero-cost revenue from a father-controlled private entity, growing far faster than units, on undisclosed commercial terms, in a business whose *entire* FY2025 pre-tax result was a **$890M loss**. The direction is opposite to our hypothesis — DriveTime is not absorbing CVNA's costs, it is **paying CVNA commissions** — but the effect on reported profitability is the same: **earnings quality depends on a related party.** MD&A explicitly credits "higher VSC conversion rates" for part of the "other" revenue increase.

**GAP.** Commission rate/split not disclosed. No arm's-length benchmark for VSC dealer commissions. Cannot test whether the $338M is market-rate or a subsidy. The "payments for excess reserves" component — where DriveTime pays CVNA back when VSC claims run below reserves — is a **discretionary-looking, estimate-driven true-up from a related party recognised in revenue**, and its magnitude is not separately disclosed. **That sub-line is arguably the single most manipulable disclosed item in the filings.**

### Mechanism 8 — Post-sale vehicle maintenance/warranty cost pushed to DriveTime

**CLAIM.** The purest form of our hypothesis: DriveTime absorbs the cost of maintaining vehicles CVNA sold.

**FILING EVIDENCE.** Note 16: CVNA's own limited-warranty repair expense was **$154M / $116M / $87M** (2025/2024/2023) — **$258 per retail unit in FY2025** — and is **"included in selling, general and administrative expenses."** CVNA pays DriveTime only **$24M / $19M / $17M** to *administer* the warranty (Note 6). The one genuine maintenance-obligation transfer is the 2022 move of **Pre-Paid Maintenance and Road Hazard contracts to DriveTime**, on which CVNA now *receives* **$9M** of profit share.

**ASSESSMENT: EVIDENCE AGAINST.** Carvana pays its own warranty claims; DriveTime administers for a fee ~6x smaller than the claims cost. Where a maintenance obligation *was* transferred (PPM/RH), CVNA collects income rather than paying for relief.

**GAP — but a real GPU classification point.** The $154M / **$258 per unit** sits in **SG&A, not COGS**, so it is excluded from the $7,026 GPU. This is a legitimate, disclosed, industry-standard classification — **not** a related-party issue — but it means headline GPU overstates true per-car economics by ~$258 (3.7%). Per-unit warranty cost *fell* from $278 to $258 while units grew 43%; the filings give no way to separate genuine quality improvement from reserve-rate favourability.

### Mechanism 9 — Extended-warranty costs dumped on DriveTime; CVNA books ~58% inflated warranty income (HINDENBURG'S VERSION OF OUR HYPOTHESIS)

**CLAIM (Hindenburg, verbatim).** "Carvana appears to be **dumping unreported costs of extended warranties onto related-party DriveTime**, resulting in artificially inflated revenue and profitability. **We estimate Carvana reports ~58% more warranty income per sale due to the relationship.**" Supported by two named-role sources: warranty reimbursements were "**pretty generous… back to Carvana**"; and "**As a related-party, we're able to kind of have an agreement that is favorable to pull as much of that profit forward.**"

**FILING EVIDENCE.** The Master Dealer Agreement (§2A(vi)) is exactly the arrangement described. CVNA books **$338M / $193M / $138M** (2025/2024/2023) of VSC commissions where **"DriveTime is obligated by and subsequently administers the VSCs"** — i.e. **DriveTime bears the claims obligation; CVNA books the commission.** The agreement further lets CVNA "**receive payments for excess reserves based on the performance of the VSCs versus the reserves held by the VSC administrator**" — a discretionary, estimate-driven true-up *from the related party* recognised in revenue. **The commission rate and the excess-reserve split are not disclosed.** Separately, PPM and Road Hazard maintenance obligations were transferred to DriveTime in 2022 (§2A(viii)).

**ASSESSMENT: THIS IS THE STRONGEST VERSION OF THE HYPOTHESIS AND IT IS PARTIALLY SUPPORTED — but note the mechanism is INCOME INFLATION, not COST ABSORPTION.** The structure Hindenburg describes exists, is disclosed, and is **growing far faster than units** ($338M in FY2025, +75% YoY vs +43% units; $224M in H1 2026, +48% vs +38.8% units). Hindenburg's "~58% more warranty income per sale" is an *estimate* against an unstated benchmark. **CVNA's own P&L is consistent with the direction:** DriveTime pays CVNA $338M and CVNA pays DriveTime $24M to administer, while CVNA separately absorbs $154M of its *own* limited-warranty claims in SG&A (§2H). So the related party carries the **VSC/extended-warranty** obligation while CVNA carries the **100-day limited warranty**. **That is a genuine transfer of a maintenance-type obligation to a Garcia entity — the only one I found.**

**GAP.** No disclosed commission rate; no arm's-length VSC dealer-commission benchmark; the "excess reserves" component is not separately quantified; DriveTime's VSC loss experience is only in the FOIA'd AR, unparsed. **Hindenburg's 58% is unverifiable from public CVNA documents.**

### Mechanism 10 — GPU inflated by dumping ~$390M of selling costs into SG&A

**CLAIM (Hindenburg, verbatim).** "Carvana inflates this key metric by **~34.5% by dumping an estimated $390 million of selling costs into SG&A annually, in stark contrast to accounting practices at competitors.**"

**FILING EVIDENCE.** CVNA's policy is explicit and disclosed (§2C): "**SG&A expenses exclude the costs of inspecting and reconditioning vehicles and transporting vehicles from the point of acquisition to the IRC**… which are included in cost of sales" — but the converse is also disclosed: **outbound** logistics, last-mile delivery, vending-machine and hub occupancy, customer service, and the **$154M limited-warranty claims expense** all sit in SG&A, *below* gross profit. Confirmed SG&A lines FY2025: Logistics **$162M**, Market occupancy **$68M**, Other **$885M** (which per footnote 4 includes "**limited warranty, and title and registration**").

**ASSESSMENT: STRUCTURALLY SUPPORTED, MAGNITUDE UNVERIFIED — and this is arguably the most important claim in either report for GPU integrity.** Hindenburg's $390M is an estimate; but the *direction* is confirmed by CVNA's own disclosed policy. I can independently identify at least **$162M logistics + $68M market occupancy + $154M warranty = $384M** of FY2025 costs that are economically part of selling a working car but sit below the gross-profit line. That is **$644 per retail unit — 9.2% of the $7,026 GPU** — and it is coincidentally very close to Hindenburg's $390M estimate for an earlier year.

**GAP.** Whether this differs from CarMax/AutoNation practice — Hindenburg's actual comparative claim — **I did not verify.** A true test requires reading CarMax's and AutoNation's cost-of-sales policies and restating all three on a common basis. **Not done. This is the single highest-value remaining analytical task and it requires no private data.**

### Mechanism 11 — Inventory markdowns avoided by offloading cars to DriveTime at a premium

**CLAIM (Hindenburg, verbatim).** "**instead of marking down inventory, Carvana can offload cars to related-party DriveTime at a premium.** Over the last three fiscal years, Carvana has generated **$105 million revenue from selling cars wholesale to DriveTime**." Plus: "**It's kind of like Fight Club… we don't talk about DriveTime.**"

**FILING EVIDENCE.** Wholesale vehicle sales to DriveTime (§2A(iii)): **$27M / $12M / $10M** (2025/2024/2023) — and per Gotham's transcription of the FY2024 10-K, **$30M in 2022**. Sum 2022–2024 = **$52M**, not $105M; adding 2021 and 2025 gets closer to Hindenburg's figure depending on window. Crucially, CVNA states these occur "**through competitive auctions that are open to other dealers**," and the wholesale marketplace transactions occur "through competitive auctions in which **all registered buyers and sellers are able to bid**." Total related-party wholesale revenue on the income-statement face was **$39M** in FY2025 against **$4,052M** of total wholesale revenue — **0.96%**.

**ASSESSMENT: EVIDENCE LARGELY AGAINST, on magnitude.** Even at Hindenburg's $105M over three years (~$35M/yr), this is **<1% of wholesale revenue** and cannot move consolidated GPU materially. The competitive-auction mechanism, if real, is a genuine price-discovery defence. **However**, the *direction* of the 2025 trend is notable and unremarked: sales to DriveTime **more than doubled to $27M** while CVNA's purchases *from* DriveTime tripled to $12M. Both small, both growing.

**GAP.** Whether auction prices to DriveTime were at, above, or below prices to unrelated bidders is **not disclosed and not testable** from public documents. Hindenburg's "$105 million" could not be reconciled to the 10-K series and its window is unstated.

### Mechanism 12 — The unnamed fixed-pool loan purchasers may be related parties (Cerberus / Dan Quayle)

**CLAIM (Hindenburg, verbatim).** "**Lien filings reveal the buyer is likely a trust affiliated with Cerberus Capital, where Carvana Director Dan Quayle is Chairman of Global Investments, indicating the new buyer is an undisclosed related-party, contrary to the company's claims.**" ($800M across Q2–Q3 2024, 18.3% and 16.3% of total loan sales.)

**FILING EVIDENCE.** The FY2025 10-K describes the fixed-pool channel only as "**three separate independent, third-party purchasers**" and "**unrelated third parties**" (§2E). **None is named.** Volume: $0 (2023) → **$1.5bn (2024)** → **$4.2bn (2025)**, with **$12bn of committed capacity through Q4 2027**. Dan Quayle **remains a Carvana director** per the 2026 proxy.

**ASSESSMENT: UNRESOLVED AND THE HIGHEST-STAKES OPEN ITEM IN THIS FILE.** If any of the three purchasers is Cerberus-affiliated, then (a) CVNA's "unrelated third parties" characterisation is wrong in a signed filing, (b) a material share of the **$1.2bn gain on loan sales (28.6% of GPU, 53.6% of Adjusted EBITDA)** is related-party revenue, and (c) Gotham's separate 0.117% servicing-fee anomaly (Mechanism 5) would have a coherent explanation. **These two short reports, written 13 months apart by different firms, converge on the same unnamed counterparties from opposite directions.** That convergence is the most analytically interesting thing in the whole evidence set.

**GAP.** Everything. The purchasers are unnamed; I did not examine UCC/lien filings, ABS-15G filings, or Cerberus fund structures; Hindenburg's lien-filing evidence was not reproduced. **Identifying the three fixed-pool purchasers is the single highest-value piece of primary research remaining, and it is plausibly doable from UCC filings and ABS documents.**

### Mechanism scorecard

| # | Mechanism | Direction vs. our hypothesis | Verdict on evidence |
|---|---|---|---|
| 1 | DriveTime recons vehicles for CVNA cheaply | Supports | **AGAINST** — de minimis, winding down, cost-*plus* |
| 2 | Below-market IRC rent from DriveTime | Supports | **AGAINST** — $2–3M/yr, pass-through at cost |
| 3 | Recon figures don't reconcile across docs | Supports (weakly) | **PARTIALLY SUPPORTED** — real, but single-digit $M |
| 4 | Bridgecrest absorbs bad loans | Orthogonal (income-side) | **UNRESOLVED** — best open question |
| 5 | 0.117% servicing-fee subsidy | Orthogonal (income-side) | **UNVERIFIABLE** from CVNA filings |
| 6 | Recon overhead capitalised into inventory | Supports — but **internal**, not related-party | **UNQUANTIFIED — the real lever** |
| 7 | VSC commissions from DriveTime | **Reverses** — DriveTime pays CVNA | **SUPPORTED, and material ($338M)** |
| 8 | Warranty/maintenance cost pushed to DriveTime | Supports | **AGAINST** — CVNA pays $154M itself; but $258/unit sits below GPU |
| 9 | **Extended-warranty cost dumped on DriveTime; +58% warranty income** *(Hindenburg)* | **Supports — closest match to our hypothesis** | **PARTIALLY SUPPORTED** — structure exists & is disclosed; $338M and growing 75%/yr; magnitude unverifiable |
| 10 | **~$390M selling costs dumped into SG&A, inflating GPU ~34.5%** *(Hindenburg)* | Supports — but **internal**, not related-party | **STRUCTURALLY SUPPORTED** — I identify $384M / $644 per unit / 9.2% of GPU below the line; peer comparison NOT done |
| 11 | Inventory offloaded to DriveTime at a premium *(Hindenburg)* | Supports | **LARGELY AGAINST** — $39M = 0.96% of wholesale revenue; competitive auctions |
| 12 | **Fixed-pool loan buyers are undisclosed related parties (Cerberus/Quayle)** *(Hindenburg)* | Orthogonal (income-side) | **UNRESOLVED — highest-stakes open item**; converges with Gotham's Mechanism 5 |

> ### 🔑 BOTTOM LINE ON THE HYPOTHESIS AS WRITTEN
>
> **Split the hypothesis in two. One half is refuted; the other half is live.**
>
> **(a) REFUTED — reconditioning/fleet-maintenance COST pushed to Garcia entities.** In FY2025 CVNA recognised **$386M of revenue FROM related parties** against **$46M of cost TO related parties** — a **net +$340M benefit**. Related-party cost of sales is **0.087% of COGS**; the IRC leases are **$2M** (0.012% of COGS) on pass-through terms; the buy-reconditioned-cars-from-DriveTime programme was priced at wholesale **plus** a fee and has wound down to ~zero; and CVNA is a net *seller* of reconditioning services to DriveTime. **There is no arithmetic path from Note 6 to a material GPU distortion.** Mechanisms 1, 2, 8 and 11 all fail on magnitude.
>
> **(b) LIVE, in a different form — related-party INCOME inflation, plus below-the-line cost classification.** This is Hindenburg's actual thesis and it survives contact with the filings:
> - **DriveTime VSC commissions of $338M** (100% margin, **8.1% of GPU**), growing **+75% YoY against +43% unit growth**, on **undisclosed** commercial terms, where DriveTime bears the claims obligation and CVNA books the commission — plus a discretionary "excess reserves" true-up from the related party recognised in revenue *(Mechanism 9)*.
> - **~$384M / $644 per unit / 9.2% of GPU** of selling-type cost sitting in SG&A below the gross-profit line — logistics $162M + market occupancy $68M + limited warranty $154M *(Mechanism 10)*. Not a related-party issue, but directly inflates the headline GPU investors underwrite.
> - **Gain on loan sales of $1.2bn = 28.6% of GPU and 53.6% of Adjusted EBITDA**, where the fastest-growing channel ($0 → $1.5bn → **$4.2bn**) is sold to **three unnamed "independent, third-party purchasers"** that Hindenburg alleges include a Cerberus vehicle linked to a sitting Carvana director *(Mechanism 12)*.
> - **$1.6bn of TRA obligations to the Garcia family** created in FY2025 — the largest related-party value transfer in company history, unmentioned by either short seller.
>
> **Metal margin is only 47.2% of GPU.** Total related-party-touching and gain-on-sale income is **36.7% of GPU** and **69.2% of Adjusted EBITDA**.
>
> **Recommendation for the thesis file: re-specify the short case from "related-party cost absorption" to "related-party INCOME dependency + below-the-line cost classification + unidentified loan buyers."** The PLAN.md framing will not survive contact with Note 6 — but Hindenburg's framing will, and it is better evidenced.

---

## §4 — CONTEXT NUMBERS

### 4A. Operating and financial trend (from filings — quoted in §2)

| | FY2023 | FY2024 | FY2025 | H1 2026 |
|---|---|---|---|---|
| Retail units sold | 312,847 | 416,348 | 596,641 | 384,718 |
| YoY unit growth | — | +33.1% | +43.3% | +38.8% |
| Wholesale units sold | n/d | 199,780 | 297,643 | n/d |
| Wholesale marketplace units | n/d | 955,802 | 1,006,551 | n/d |
| Total revenue ($M) | 10,771 | 13,673 | 20,322 | 13,808 |
| Gross profit ($M) | 1,724 | 2,876 | 4,192 | 2,655 |
| **Total GPU** | n/d | **$6,908** | **$7,026** | **$6,901** |
| **Total GPU non-GAAP** | n/d | **$7,196** | **$7,182** | **$7,021** |
| Retail vehicle GPU | n/d | $3,312 | $3,315 | n/d |
| Gain on loan sales ($M) | 434 | 755 | 1,200 | n/d |
| SG&A ($M) | 1,796 | 1,874 | 2,308 | 1,394 |
| Operating income ($M) | (80) | 990 | 1,881 | n/d |
| Interest expense, net ($M) | 632 | 651 | 505 | n/d |
| Other expense (income), net ($M) | (9) | (73) | **2,250** | n/d |
| **Pre-tax income ($M)** | **175** | **400** | **(890)** | n/d |
| Income tax (benefit) provision ($M) | 25 | (4) | **(2,785)** | n/d |
| **GAAP net income ($M)** | **150** | **404** | **1,895** | n/d |
| Net income attributable to Carvana Co. ($M) | 450 | 210 | 1,407 | n/d |
| **Adjusted EBITDA ($M)** — *company-defined* | **339** | **1,378** | **2,237** | n/d |
| Adjusted EBITDA margin | 3.1% | 10.1% | 11.0% | n/d |
| Net income margin | 1.4% | 3.0% | 9.3% | n/d |

> 🔴 **FY2025 GAAP net income of $1,895M sits on a PRE-TAX LOSS of $890M.** Verbatim from the income statement: "Net (loss) income before income taxes — **( 890 )**"; "Income tax (benefit) provision — **( 2,785 )**"; "Net income — **1,895**". The entire reported profit is a **$2,785M deferred-tax valuation-allowance release**, offset by **$2,250M of "Other expense, net"** (principally the TRA remeasurement — which is why the TRA liability jumped from $82M to $2.3bn, $1.7bn of it owed to related parties). **Any P/E or "record profit" narrative on FY2025 GAAP EPS is measuring a one-time tax event, not operations.** Trailing P/E of 38.2 is computed off this.

**Adjusted EBITDA definition — company-defined, verbatim:**
> "Adjusted EBITDA is defined as net income plus (minus) income tax (benefit) provision, interest expense, net, other operating expense, net, other expense (income), net, depreciation and amortization expense in cost of sales and SG&A expenses, share-based compensation expense in cost of sales and SG&A expenses, loss (gain) on debt extinguishment, and restructuring expense, minus revenue related to our warrants."

Note this **adds back the $2,250M other expense** and **removes the $2,785M tax benefit** — so Adjusted EBITDA of $2,237M is the more honest operating figure of the two. It nonetheless includes 100% of the $1.2bn gain on loan sales.

### 4B. Share count and dilution

| Metric | Value | Source |
|---|---|---|
| Class A outstanding (pre-split, 2026-03-10) | 142,993,769 | DEF 14A |
| Class B outstanding (pre-split, 2026-03-10) | 76,109,471 | DEF 14A |
| **Stock split** | **5-for-1, 2026-05-08** | yfinance `splits`; DEF 14A Proposal 4 |
| Class A outstanding (post-split, current) | 719,916,415 | yfinance |
| **Implied fully-diluted shares** | **1,108,463,770** | yfinance |
| Float | 706,345,991 | yfinance |
| Basic wtd avg shares FY2025 (split-adj) | 688,170,000 | yfinance financials |
| Diluted wtd avg shares FY2025 (split-adj) | 1,121,385,000 | yfinance financials |
| FY2025 basic EPS (as reported, pre-split) | $10.22 | 10-K income statement |

> **Structural dilution: fully-diluted share count (1.108bn) is 54% above Class A outstanding (0.720bn).** The gap is Garcia/insider LLC Units exchangeable at 5-to-4 (0.8x). Market cap of $82.2bn is computed on the diluted count. Any per-share work must use ~1.11bn, not 720M.

### 4C. Related-party / gain-on-sale dependency — my own calculation vs Gotham's

FY2025, using only 10-K figures quoted in §2:

| Item | $M | ÷ Adjusted EBITDA $2,237M |
|---|---|---|
| Gain on loan sales (Note 7) | 1,200 | **53.6%** |
| + Related-party other sales & revenues (income stmt face) | 347 | 15.5% |
| **= Combined** | **1,547** | **69.2%** |
| *Memo:* less related-party costs ($14M COGS + $32M SG&A) | (46) | (2.1%) |
| **= Net of related-party costs** | **1,501** | **67.1%** |
| *Memo:* disclosed related-party income ONLY, net of RP costs | 340 | **15.2%** |

**Comparison of the "% of EBITDA from related parties + gain on sale" estimates:**

| Source | Figure | Basis |
|---|---|---|
| Gotham headline (cover) | **75%** | 2025 YTD |
| Gotham headline (cover bullet) | **"over 73%"** | unspecified |
| **Gotham's own table** | **66.9%** | 2025 YTD |
| Gotham's own table | 71.3% | FY2024 |
| **Clarion (this file)** | **69.2%** | **FY2025 full year, from the 10-K** |

**My FY2025 figure of 69.2% sits between Gotham's table (66.9%) and its headline (75%), and is closer to the table.** Gotham's directional claim is **broadly corroborated by the audited FY2025 filing** even though its headline number is inflated relative to its own workings.

**But note the crucial caveat:** only **$347M (15.5% of Adj EBITDA)** is *actually* related-party income. The other **$1,200M (53.6%)** is gain on loan sales, which CVNA states is earned from **Ally and unrelated third parties**. Gotham's rhetorical move is to bundle the two. **Whether that bundling is legitimate is exactly the unresolved question in Mechanisms 4 and 5.**

### 4D. Garcia family combined voting power

| | Class B shares | Class B % | Voting % |
|---|---|---|---|
| Ernest C. Garcia, II | 42,442,317 | 56% | **50%** |
| Ernest C. Garcia, III | 27,666,483 | 36% | **33%** |
| **Combined (sum of proxy rows)** | **70,108,800** | **92%** | **~83%** |

Confirmed by the proxy's own statement: CVNA is a "**controlled company**" because the Garcia Parties beneficially own "**more than 50% of the combined voting power**." Class B carries **10 votes/share** for the Garcia Parties while they hold ≥25% of as-exchanged Class A.

> ⚠️ **Caution:** the 83% is my **sum of two separate proxy rows**, not a figure the proxy states. Rows may overlap (both Garcias may be attributed the same entity-held shares). **The proxy does not present a combined Garcia Parties voting line.** Treat 83% as an upper-bound approximation; the only *stated* fact is ">50%". Note also yfinance reports `heldPercentInsiders = 2.11%`, which is wrong for this purpose — it tracks Class A only and misses the entire Class B/LLC Unit stake.

### 4E. Market data and analyst consensus (yfinance, 2026-09-03)

| Metric | Value |
|---|---|
| Price | **$74.16** |
| Market cap | **$82.20bn** |
| Trailing P/E | **38.23** |
| Price / Sales (TTM) | **3.28** |
| Trailing EPS | $1.94 |
| Book value / share | $5.602 |
| TTM revenue | $25.06bn |
| TTM gross profit | $4.85bn |
| TTM net income to common | $1.568bn |
| TTM EBITDA | $2.51bn |
| Shares short | 65,227,842 |
| **Short % of float** | **12.21%** |

**Analyst consensus (n = 20):**

| | Value | vs. $74.16 |
|---|---|---|
| **Mean target** | **$82.98** | **+11.9%** |
| Median target | $83.00 | +11.9% |
| High target | $120.00 | +61.8% |
| Low target | $60.00 | −19.1% |
| Recommendation | **"buy"** | |

**The sell side remains net constructive ~7 months after Gotham.** Pre-split JPMorgan $510 (=$102) and Wells Fargo $525 (=$105) targets cited post-report are **above** the current $83 mean, implying consensus targets have since come *down* toward the current price. Short interest at **12.21% of float** is elevated but nowhere near a crowded-short extreme.

---

## §5 — RELIABILITY NOTES (what I could NOT verify)

**Not retrieved / not parsed:**
1. **DriveTime Automotive Group 2024 Annual Report** (FOIA'd, 780 KB PDF) — **not downloaded or parsed.** Every Gotham claim about DriveTime's cash burn, 20x–40x leverage, 0.5–1.0x interest coverage, the $900M loan mark-down, the $5.9bn book marked down 15%, and the entire servicing-fee table depends on this document. **I verified none of it independently.** Still live at the Gotham post.
2. **GoFi LLC 2024 Annual Report** (FOIA'd, 188 KB PDF) — not retrieved. All GoFi claims unverified.
3. **Gotham Supplemental Materials** (2.96 MB) — not retrieved.
4. **Gotham Report #2 full PDF** (2.10 MB, Feb 18) — I read only the published post summary. **The 34 VINs and their origination vintages — the decisive test for Mechanism 4 — were not examined.**
5. **Hindenburg — NOW COVERED (§1E), but not exhaustively.** I retrieved the live report at hindenburgresearch.com/carvana and quoted it verbatim throughout. **Caveat: the page is ~40,000 characters and I read ~30,000** — the tail (further ABS/securitization detail, the redaction analysis, footnotes, and the full appendix) was **truncated and not read.** Hindenburg's underlying exhibits, the 49 interview transcripts, the Disclosure Insight FOIA product, and the lien filings behind the Cerberus claim were **not obtained**. **Kerrisdale Capital on CVNA was NOT found — I make no claim that such a report exists or does not.** Jim Chanos's commentary, Spruce Point, Culper, Muddy Waters, Bleecker Street: **not checked.** A parallel agent tasked with this catalogue had not returned when this file was finalised; if it lands, reconcile against §1E/§1F rather than assuming completeness.
6. **Litigation — PARTIALLY CLOSED (see §2H).** Note 16 has now been read. The securities class action is identified (*In re Carvana Co. Securities Litigation*, D. Ariz. CV-22-2126-PHX-MTL), the core §10(b)/§11/§20(a)/§15 claims survived the December 2024 motion to dismiss, and the case is in discovery. **Still NOT done:** the actual court docket was not pulled (so I have only CVNA's own characterisation as of 2026-02-18, now ~6.5 months stale); I did **not** search for any SEC enforcement action, DOJ inquiry, Wells notice, or named state-AG proceeding; and I did **not** verify Gotham's specific claim that CVNA moved to seal DriveTime's financials in that case. The FY2025 10-K newly adds "**lending practices**" to the state-AG inquiry scope but names no AG action.
7. **"BLAST ABS restated" prediction not tested** — I did not check ABS-15G / ABS-EE / 10-D filings for the BLAST shelf.
8. **Bridgecrest ABS loan-level data not examined** — the only public route to test whether CVNA-originated loans sit in Bridgecrest pools.
9. **Q1 2026 10-Q — now read** (Note 6, income statement, KPI table; see §2D). Q1 GPU is my derivation from gross profit ÷ units, not a quoted company figure.
10. **Note 9 (Debt Instruments) not read** — debt maturity profile and covenant terms unexamined. Interest expense was $505M in FY2025 (down from $651M); Gotham's claim that "CVNA Adjusted EBITDA doesn't cover its interest expense" absent DriveTime is untested against the actual debt stack. *(Note 14's TRA/valuation-allowance section and Note 16 have now been read — see §2A(xii) and §2H. The rest of Note 14 — rate reconciliation, DTA composition, uncertain tax positions — was not read.)*
11. **No market-rent benchmarking** for the Blue Mound TX / Delanco NJ / Winder GA IRC sites (Mechanism 2).
12. **No reconstruction of capitalised reconditioning overhead** from inventory balances and days-to-sale (Mechanism 6) — **the highest-value unfinished analytical work in this file.**

**Derived vs. disclosed — explicit flags.** The following are **my arithmetic**, not company disclosures: the GPU component decomposition in §2D (though it reconciles to reported gross profit **exactly**, which is strong validation); the 69.2% EBITDA-dependency figure in §4C; the 0.087% RP-COGS ratio; the ~83% combined Garcia voting power (**sum of two proxy rows — the proxy does not state a combined figure**); and all split-adjusted prices. Every input is quoted verbatim in-line so each can be re-checked.

**Known internal tensions I am flagging rather than resolving:**
- Gotham's headline (75%) contradicts Gotham's own table (66.9%).
- CVNA's Item 1A risk factor ("DriveTime has also in the past… purchase or sell certain… automotive finance receivables from or to us") is unreconciled with Note 6 ("sold no finance receivables to DriveTime… 2017 through… 2025").
- The FY2025 10-K names "Verde Opportunity Heath LLC" as the Tempe building owner; the Q2 2026 10-Q names "DriveTime" for the same building.
- The FY2025 10-K's *Retail Vehicle Acquisitions and Reconditioning* paragraph reports only 2024 and 2023 figures — no 2025 data, unlike every other paragraph in Note 6.

**Source-quality note.** The Swanson Substack rebuttal (§1D) is written by a **known CVNA bull**; the Wall Street Oasis quote is an **anonymous forum post**. Both are cited as market-reaction evidence, not as authority. The Investing.com and IBD pieces are secondary commentary. **The 10-K/10-Q/DEF 14A quotes and the Gotham PDF quotes in this file are from primary documents I fetched and read directly.**

**Recommended next actions, in priority order:**
1. **Identify the three unnamed fixed-pool loan purchasers** (Mechanism 12) via UCC/lien filings and ABS documents, and test Hindenburg's Cerberus/Dan Quayle allegation. **Highest value, plausibly doable from public records, and it is where Hindenburg and Gotham converge.** $4.2bn of FY2025 volume and 28.6% of GPU hang on it.
2. **Restate CVNA, CarMax and AutoNation GPU on a common cost-classification basis** (Mechanism 10) to test Hindenburg's "~34.5% inflation" claim. **Requires no private data** — just three sets of accounting policies. This is the cleanest available falsification test of the headline metric.
3. **Pull the live docket** for *In re Carvana Co. Securities Litigation* (D. Ariz. CV-22-2126-PHX-MTL); FOIA/search for any SEC enforcement action (Hindenburg alleged an undisclosed one; Note 16 discloses none). CVNA's own account is 6.5 months stale and the surviving fraud claims are the clearest catalyst. **Required before sizing.**
4. Download and parse the **DriveTime 2024 AR** and **GoFi 2024 AR** (both still live at the Gotham post); rebuild Gotham's servicing-fee table (Mechanism 5) and the three-column reconditioning reconciliation (Mechanism 3). The only way to test Gotham's best evidence.
5. **Reconstruct capitalised reconditioning overhead** from inventory balances + days-to-sale (Mechanism 6) — the largest unquantified internal GPU lever.
6. Cross-reference Gotham's 34 VINs to **origination vintage** against the clean-up-call disclosure (Mechanism 4).
7. Read the remaining ~10k chars of the Hindenburg report; read Note 9 to test the interest-coverage claim against the actual debt stack.
8. Confirm whether Kerrisdale ever published on CVNA (unresolved), and retrieve Chanos's commentary.

**Framing warning for whoever writes the thesis file.** The PLAN.md short-case assumption ("CVNA moves the true cost of maintaining its used-vehicle fleet through related-party entities") is **contradicted by the disclosed numbers** — see §3 bottom line. Building TRUE/PARTIALLY-TRUE/FALSE valuation cases on that specific mechanism will produce a mis-specified model, because the disclosed related-party cost flow is $46M against $16.1bn of COGS and runs net *toward* Carvana. **Re-specify to income-side dependency (gain-on-sale + VSC commissions = 36.7% of GPU), the undisclosed reconditioning-overhead capitalisation, and the $1.6bn TRA transfer to the Garcias** before building cases.
