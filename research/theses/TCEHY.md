# Thesis: TCEHY (Tencent) — The Super-App Compounder Hiding Inside KWEB

---

## Metadata

```yaml
ticker: TCEHY
company: Tencent Holdings Ltd.
also_listed: 0700.HK (Hong Kong primary listing)
bucket: value
status: watch
opened: N/A (no direct position — held via KWEB look-through only)
last_reviewed: 2026-07-08
health_score: 74
cost_basis: N/A
shares: 0
portfolio_weight: 0 direct; ~10.5% of KWEB (largest single KWEB holding)
base_case_fair_value: 79
position:
  entry_zone: < $60 (research-stage; currently ~$59, near 52wk low $52.84)
  full_position: < $50
  trim_zone: "> $100"
  exit_trigger: kill condition trigger
  stop_loss: N/A
evidence_standard: HKEX (NOT SEC) — see prominent note below
health_components:
- name: Valuation Safety
  weight: 25
  score: 76
  notes: 11.6x forward P/E for a mid-teens grower; ~$144B investment portfolio + net cash; core operating stub ~10-11x
- name: Business Health
  weight: 20
  score: 85
  notes: 1.418B Weixin/WeChat MAU network moat; diversified games/social/ads/fintech/cloud; 37% non-IFRS op margin; cloud now scale-profitable; 20.5% ROE
- name: Insider Alignment
  weight: 10
  score: 80
  notes: HK$80B repurchased in 2025 (~153.4M shares); dividend +17.8% to HK$5.30; founder-led (Pony Ma)
- name: Catalyst Proximity
  weight: 10
  score: 60
  notes: AI monetization (Yuanbao / WeChat) still early; gaming pipeline solid; ongoing buyback; full re-rating not imminent
- name: Thesis Integrity
  weight: 25
  score: 72
  notes: clean quality-at-a-discount story; but fresh, no direct position, and evidence is HKEX not SEC (adaptation)
- name: Risk Environment
  weight: 10
  score: 58
  notes: ORANGE regime; China/VIE/HFCAA discount; gaming regulatory tail (2021 precedent); US access is OTC-only (TCEHY liquidity/spread)
```

---

## ⚠️ Evidence Standard Note — Tencent Does NOT File With the SEC

**This is the single most important process caveat in this thesis.** Every other single-name thesis in this book (BABA, JD, COIN, etc.) is underwritten against SEC/EDGAR filings via the `clarion-sec-research` pipeline. **Tencent has nothing in that pipeline and never will** — it is not an SEC registrant. It reports to the **Hong Kong Stock Exchange (HKEX, stock code 0700)** under HK listing rules and IFRS, not to EDGAR under a 10-K/20-F. The US-tradeable security, **TCEHY, is an unsponsored Level-1 ADR on OTCQX** — created by a depositary bank, not by a Tencent SEC registration, so it generates no US filings.

**Consequence for the Thesis Architect standard:** the usual "kill conditions must be anchored to an indexed 10-K/20-F" gate **cannot be satisfied** for Tencent. Rather than fake it, this thesis adapts the evidence standard honestly: all evidence is sourced from **Tencent's HKEX results announcements, its HKEX annual report, and Tencent IR** (see footnotes). Kill conditions are monitored against **quarterly HKEX results releases and Tencent IR disclosures**, not SEC filings. Anyone maintaining this file must NOT expect `clarion-sec-research status TCEHY` to return anything — it won't. Use `tencent.com/en-us/investors` and the HKEX filings instead.

---

## Core Thesis

### What I Believe

Tencent is the closest thing China has to a genuine super-platform monopoly, and the largest single holding inside the KWEB ETF (~10.5%) that we have been buying without underwriting. This file underwrites it. Weixin/WeChat is the operating system of Chinese digital life — **1.418 billion monthly active users** on one messaging-plus-payments-plus-mini-programs graph — and that graph is the distribution moat under everything else Tencent does: the world's largest games business, a top-two Chinese digital-ad network, a scaled fintech/payments franchise, and a now-profitable cloud business.

The bet is quality-at-a-discount, not deep-value-with-a-catalyst (that is JD's job in the basket). Tencent trades at **~11.6x forward earnings** ($58.92 TCEHY / ~$5.06 forward EPS) for a business that grew FY2025 revenue **+14% to RMB 751.8B (~$109B)** and **non-IFRS net profit +17% to RMB 259.6B (~$36B)** at a **37% non-IFRS operating margin** and **20.5% ROE**. [^1][^2] Global megacap platforms of remotely comparable quality (Meta, Microsoft, Alphabet) trade at 20-30x forward. Tencent is at less than half that — and the discount is China-risk (VIE/HFCAA/regulatory), not business decay.

On top of the operating engine sits a second asset most screens miss: an **investment portfolio worth ~RMB 1.04 trillion (~$144B)** — RMB 672.7B of *listed* stakes marked to market (Snap, Nu Holdings, Nio, and many more) plus RMB 363.1B of *unlisted* stakes carried at book (including ~40% of Epic Games), across 600+ companies. [^3] Strip that portfolio and net cash out of the ~$530B market cap and the *core operating business* is priced at roughly **10-11x earnings** — you are effectively getting the investment portfolio thrown in cheap.

### Why I Believe It (Evidence)

1. **The Weixin/WeChat network is a 1.418-billion-user distribution moat, and it is still growing.** Combined Weixin and WeChat MAU reached **1.418 billion, +2% YoY** in FY2025. This is the graph that gives Tencent near-zero-cost distribution for games, ads (Video Accounts / Mini Programs), payments (Weixin Pay), and now AI (Yuanbao integrated into Weixin). No competitor has an equivalent. Source: Tencent FY2025 Annual Results announcement, 2026-03-18. [^1]

2. **Games — the profit engine — reaccelerated on both fronts.** FY2025 domestic games revenue **RMB 164.2B (+18%)** on Delta Force, Honour of Kings, Peacekeeper Elite and the VALORANT franchise; international games **RMB 77.4B (+33%, +32% constant-currency)** on Supercell, PUBG Mobile and Wuthering Waves. Total games ≈ **RMB 241.6B** — the single largest revenue line and the highest-margin one. The 2021-2022 regulatory freeze on game approvals has normalized; the pipeline is shipping again. Source: Tencent FY2025 Annual Results. [^1]

3. **Advertising and cloud are the second and third legs, both inflecting.** Marketing Services (ads) grew **+19% to RMB 145.0B**, driven by Video Accounts and AI-improved ad targeting. Business Services (cloud) grew high-teens and **Tencent Cloud reached scale profitability** for the first time, with incremental demand from AI services and Mini-Shops eCommerce GMV. FinTech grew high-single-digits (wealth management, consumer lending, commercial payments). This is a genuinely diversified earnings base, not a one-product company. Source: Tencent FY2025 Annual Results. [^1]

4. **Management returns real capital: HK$80B of buybacks and a fast-growing dividend.** Tencent repurchased **153,415,000 shares for ~HK$80.0B (~$10.3B) in 2025** and raised the final dividend **+17.8% to HK$5.30/share** (TCEHY: ~$0.67, ~1.15% yield). Buybacks at ~11-12x earnings are accretive; the founder (Pony Ma) remains chairman/CEO and a major holder. Source: Tencent FY2025 Annual Results; yfinance. [^1][^2]

5. **The ~$144B investment portfolio is a real, partly-marked asset — not vaporware.** Fair value of *listed* investee stakes was **RMB 672.7B at 31 Dec 2025** (marked to market; down from RMB 800.8B at 30 Sep 2025 on China-tech weakness), and *unlisted* stakes carried at **RMB 363.1B book** (likely conservative). Named holdings include >16% of Snap (largest shareholder), ~4% of Nu Holdings, a Nio stake, and ~40% of Epic Games. This ~RMB 1.04T (~$144B) is ~27% of the market cap and is the crux of the sum-of-the-parts discount. Source: Tencent FY2025 results disclosures; public shareholding data. [^3]

6. **Tencent is a Cayman holdco over PRC VIEs, and the US line is an OTC ADR — permanent, priced-in discounts.** Like BABA and JD, shareholders own a Cayman holding company that controls the PRC operating entities through contractual VIE arrangements, not direct equity. The US-listed TCEHY is an *unsponsored Level-1 ADR on OTCQX* (1 ADR = 1 ordinary 0700.HK share), with lower volume and wider spreads than the HK line. These are the structural reasons a franchise this good trades at 11.6x — the discount is real risk, not free money. Source: Tencent corporate structure disclosures; OTCQX/ADR facts. [^4]

### What's It Worth (Valuation)

**Primary method**: Forward P/E on ADS earnings, cross-checked with a sum-of-the-parts. **1 TCEHY = 1 ordinary 0700.HK share** (confirmed: TCEHY trailing EPS $3.55 ≈ HK$27.86 / 7.8; dividend $0.67 ≈ HK$5.30 / 7.8). yfinance forward EPS is **$5.06** at **11.6x forward P/E** (trailing $3.55 at 16.6x). RMB/USD ~7.2, HKD/USD ~7.8. FY2025 grew non-IFRS EPS mid-teens; I anchor the base case on continued mid-teens earnings growth plus a modest multiple re-rating off a depressed base (the stock sits near its 52-week low of $52.84, well below the $87.68 high).

| Scenario | Normalized Fwd EPS (USD/ADS) | Assigned Fwd P/E | Fair Value | Upside/Downside from $58.92 |
|----------|------------------------------|------------------|------------|------------------------------|
| **Bear** | $4.50 | 10x | **$45** | −24% |
| **Base** | $5.25 | 15x | **$79** | +34% |
| **Bull** | $5.75 | 20x | **$115** | +95% |

**Bear case assumptions**: China consumption stays weak, a fresh regulatory shock hits games or fintech (2021-style), AI capex (doubling to >RMB 36B in 2026) depresses free cash flow, and the listed investment portfolio is marked down further. Earnings growth stalls to low-single-digits (EPS ~$4.50) and the multiple stays compressed at 10x → **$45**, *below* the current 52-week low. A genuine stress case, cushioned by the buyback and the investment portfolio.

**Base case assumptions**: Games keep growing double-digits, ads compound high-teens on Video Accounts + AI targeting, cloud scales its new profitability, and the HK$80B/yr buyback shrinks the share count. Earnings grow mid-teens to ~$5.25 and the multiple re-rates modestly from 11.6x toward **15x** — still a deep discount to global quality peers (20-30x) and even to Tencent's own history (20-40x). → **$79, +34%**, clearing the 9.69% ORANGE hurdle comfortably over 12-24 months.

**Bull case assumptions**: AI monetization (Yuanbao in Weixin, WorkBuddy, cloud AI) proves out, gaming stays strong, the ~$144B investment portfolio value gets recognized in the price, and the market re-rates Tencent toward a global-platform multiple. EPS ~$5.75 at **20x → $115, +95%**.

**Sum-of-the-parts cross-check** (supports the base/bull): Market cap ~$530B (TCEHY-implied). Subtract the investment portfolio (~$144B: $93B listed marked-to-market + ~$50B unlisted at conservative book) and modest net cash → a **core operating stub of ~$380B against ~$36B non-IFRS net profit ≈ ~10.5x**, versus a ~16.6x headline trailing multiple. You are paying ~10-11x for a 37%-non-IFRS-op-margin, mid-teens-growing super-platform and getting $144B of investments cheap. That is the value hook.

**Margin of safety**: +34% base case, with the bear case ($45) only ~24% below spot for a business generating ~$36B of annual profit, sitting on ~$144B of investments, and buying back ~$10B/yr of its own stock. The MOS here is *quality bought at a cyclical/geopolitical discount*, distinct from JD's balance-sheet-cushioned deep-value and BABA's higher-beta AI-cloud re-rating bet.

### Why Now (Catalyst / Patience Rationale)

The setup is that a fortress franchise is trading near a 52-week low on China-macro and China-regulatory fear, while the fundamentals are quietly reaccelerating (games +18%/+33%, ads +19%, cloud profitable, non-IFRS profit +17%):

- **Ongoing HK$80B+ buyback**: retiring stock at ~11-12x earnings is accretive every quarter; watch the daily HKEX repurchase disclosures.
- **AI monetization inflection (Yuanbao / Weixin / cloud)**: Tencent spent ~RMB 18B on HunYuan + Yuanbao in 2025 and will **more than double it to >RMB 36B in 2026**. This is a cost today and an option on ad-targeting, cloud, and agent revenue tomorrow. Early, not yet monetized — the reason Catalyst Proximity scores only 60.
- **Investment-portfolio value recognition**: if China-tech sentiment turns, the ~RMB 672.7B listed book re-rates and the SOTP discount narrows.
- **Regime posture**: ORANGE, 9.69% hurdle. Base case (+34%) clears it with room. Like JD, the base case alone justifies the name — the bull case is upside, not a requirement.

**Important framing**: this is an *underwriting of the largest KWEB look-through exposure*, not a live buy recommendation. We currently own Tencent only via KWEB (~10.5% of a 5-share KWEB position = a few dollars of absolute exposure). The open portfolio-construction question — teed up in the living letter — is whether to express Tencent *directly* (cleaner, higher-conviction) versus continuing to rent it through KWEB alongside ~88% of un-chosen basket exposure. This file exists so that decision can be made on underwritten facts.

---

## Kill Conditions

*Monitored against Tencent HKEX quarterly results and Tencent IR — NOT SEC filings (Tencent is not an SEC registrant; see Evidence Standard Note).*

| # | Kill Condition | How to Monitor | Last Checked |
|---|---------------|----------------|--------------|
| 1 | **Total games revenue (domestic + international) declines YoY for two consecutive quarters** — the primary profit engine is contracting, not just mix-shifting. | Quarterly HKEX results releases; VAS/games segment disclosure. | 2026-07-08 |
| 2 | **Weixin/WeChat combined MAU declines for two consecutive quarters** — the 1.418B-user distribution graph that underpins every other segment is eroding. | Quarterly HKEX results; MAU disclosure. | 2026-07-08 |
| 3 | **Non-IFRS operating margin falls below ~30% (from 37%) for two consecutive quarters** — AI capex or competition is structurally impairing profitability rather than investing through a cycle. | Quarterly HKEX results; non-IFRS operating profit / margin. | 2026-07-08 |
| 4 | **The share buyback is suspended OR the dividend is cut** — removes the capital-return leg that supports the valuation floor. | HKEX daily repurchase disclosures; annual results dividend declaration; Tencent IR. | 2026-07-08 |
| 5 | **Material new PRC regulatory action targeting Tencent** — a games-approval freeze/rollback (2021 precedent), forced fintech restructuring, or an antitrust ruling against the platform or VIE structure. | Tencent IR announcements; web/regulatory monitoring; HKEX filings. | 2026-07-08 |
| 6 | **Investment portfolio forced divestiture or major impairment, OR US-access deterioration** — e.g., a forced unwind of the listed stakes, a large unlisted writedown, or an HFCAA/OTC event that removes TCEHY investability. | Tencent results (investee fair-value disclosure); OTCQX/depositary notices; HFCAA headlines. | 2026-07-08 |

**Hard rule**: Kill conditions are written when the thesis is fresh and conviction is high. They exist precisely for the moments when conviction wavers and you need an objective framework. Do not weaken kill conditions retroactively.

---

## Health Scoring

| Component | Weight | Current Score | Notes |
|-----------|--------|---------------|-------|
| Valuation Safety | 25% | 76 | 11.6x fwd for a mid-teens grower; ~$144B investment portfolio + net cash; core stub ~10-11x |
| Business Health | 20% | 85 | 1.418B WeChat MAU moat; diversified games/social/ads/fintech/cloud; 37% non-IFRS op margin; cloud scale-profitable; 20.5% ROE |
| Insider Alignment | 10% | 80 | HK$80B repurchased in 2025; dividend +17.8% to HK$5.30; founder-led (Pony Ma) |
| Catalyst Proximity | 10% | 60 | AI monetization (Yuanbao/WeChat) early; gaming pipeline solid; ongoing buyback; full re-rating not imminent |
| Thesis Integrity | 25% | 72 | clean quality-at-a-discount story; fresh, no direct position, evidence is HKEX not SEC |
| Risk Environment | 10% | 58 | ORANGE regime; China/VIE/HFCAA discount; gaming regulatory tail; US access OTC-only |
| **Overall** | **100%** | **74** | |

Weighted calc: (76×0.25) + (85×0.20) + (80×0.10) + (60×0.10) + (72×0.25) + (58×0.10) = 19.0 + 17.0 + 8.0 + 6.0 + 18.0 + 5.8 = **73.8 → 74**.

### Score → Action Mapping

| Score Range | Action | Description |
|-------------|--------|-------------|
| 0-39 | **EXIT** | Thesis is broken. Close position. |
| 40-54 | **REDUCE** | Thesis weakening. Trim to minimum. |
| 55-74 | **HOLD** | Thesis intact. Maintain position. |
| 75-100 | **ADD** | Thesis strong. Add on dips to fair value. |

Overall 74 → top of the **HOLD** band, one point below ADD. Because there is **no direct position**, the practical action is **WATCHLIST / candidate for a direct add** — the quality and discount justify a direct expression, but the buy decision is a portfolio-construction call the user has teed up (direct vs. KWEB wrapper), not an automatic trigger.

---

## Position Management

### Sizing Rules
- **Max position size**: 8% of portfolio (value bucket single-stock cap per ALLOCATION-POLICY.md) — but China big-tech is sized *jointly* with BABA, JD, and the KWEB look-through so aggregate China exposure stays within tolerance.
- **Current size**: 0% direct. Exposure is indirect only: ~10.5% of a 5-share KWEB position (a few dollars absolute).
- **Target size (if opened directly)**: start 1-2%, sized down for the joint China-basket cap; Tencent is the *quality* leg (vs JD deep-value, BABA AI-cloud beta).

### Entry/Exit Levels
- **Entry/add zone**: below ~$60 (currently ~$59, near the 52-week low of $52.84) — already in a reasonable entry band on quality-at-discount grounds
- **Full position at**: below $50 — deep discount / stress-case territory
- **Trim zone**: above $100 — approaching bull-case; re-underwrite
- **Exit at**: kill-condition trigger — thesis-based only
- **Stop loss**: No hard stop — quality-at-a-discount thesis; weakness is opportunity unless a kill condition fires

### Options Strategy (if applicable)
Not practical. TCEHY is an unsponsored OTC ADR with thin options liquidity; the HK line (0700.HK) options are not accessible in this account. Direct share accumulation (or continued KWEB look-through) is the only clean expression.

---

## Monitoring Schedule

| Check | Frequency | Tool/Source | Last Run |
|-------|-----------|-------------|----------|
| Price vs levels | Daily | yfinance (TCEHY / 0700.HK) | 2026-07-08 |
| Kill conditions | Quarterly (results-driven) | Tencent HKEX results + IR | 2026-07-08 |
| Filing/results changes | On results | tencent.com/en-us/investors (NOT SEC/EDGAR) | 2026-07-08 |
| Buyback progress | Weekly | HKEX daily repurchase disclosures | 2026-07-08 |
| Investment-portfolio value | Quarterly | Tencent results investee fair-value disclosure | 2026-07-08 |
| KWEB weight drift (Tencent %) | Quarterly | yfinance funds_data / KraneShares | 2026-07-08 |
| Health score update | Monthly | manual (no clarion-sec-research coverage) | 2026-07-08 |

---

## History

| Date | Event | Detail |
|------|-------|--------|
| 2026-07-08 | UNDERWRITTEN | Thesis written to underwrite the largest KWEB look-through exposure (~10.5%). No direct position. Quality-at-a-discount: 11.6x fwd for a 1.418B-MAU super-platform growing non-IFRS profit +17%, at 37% op margin, with a ~$144B investment portfolio and HK$80B/yr buyback. Base FV $79 (+34%), score 74. ORANGE regime, hurdle 9.69%. Key process caveat: Tencent does NOT file with the SEC — evidence is HKEX/IR only. Direct-vs-KWEB expression teed up for the user in the living letter. |

---

## Notes

**2026-07-08 — Why this thesis exists (KWEB underwriting)**: KWEB's four largest weights — Tencent (~10.5%), PDD (~7.9%), NetEase (~7.0%), Meituan (~6.8%) — are all bigger than our BABA (~7.7%) or JD (~3.9%) inside the ETF, and none were underwritten. Tencent is the single biggest and the highest-leverage addition, so it goes first. See KWEB.md and the 2026 letter's Q3 mid-quarter update for the wrapper rationale.

**2026-07-08 — Evidence standard (repeat of the ⚠️ note, because it matters)**: Tencent is not an SEC registrant. There is no 10-K/20-F, no EDGAR trail, and `clarion-sec-research` will never cover it. All evidence is from Tencent's HKEX results announcements, HKEX annual report, and Tencent IR. The Thesis Architect's "indexed 10-K" gate is deliberately adapted here — this is a known, documented exception, not an oversight.

**2026-07-08 — VIE / ADR structure (permanent discount)**: Tencent is a Cayman holdco controlling PRC opcos via contractual VIE arrangements; TCEHY is an unsponsored Level-1 ADR on OTCQX (1:1 with 0700.HK), thinner and wider-spread than the HK line. These structural facts are a large part of *why* an 11.6x multiple exists on a franchise this good. Priced in, not free money.

**2026-07-08 — Gaming regulatory tail**: The 2021-2022 PRC crackdown (game-approval freeze, minors' play-time limits, the "spiritual opium" rhetoric) is the template for kill condition #5. Approvals have normalized and the pipeline is shipping (Delta Force, VALORANT mobile, Wuthering Waves), but Chinese games regulation can reverse quickly. This is the highest-probability idiosyncratic shock.

**2026-07-08 — Competition & counterweights**: Tencent competes with ByteDance (Douyin) for attention/ads, NetEase in games, Alibaba/PDD/JD in commerce-adjacent fintech and cloud. Note the KWEB irony: several of Tencent's competitors (PDD, Meituan, NetEase) are *also* large KWEB holdings — the ETF owns both sides of multiple Chinese platform rivalries.

**2026-07-08 — yfinance ADR data quirks**: yfinance reports Tencent's financials in RMB (revenue RMB ~752-768B, cash RMB 459.7B, debt RMB 405.5B) while TCEHY price/EPS are in USD and 0700.HK price/EPS in HKD. Do not mix currencies. Forward P/E (11.6x TCEHY / 12.6x 0700.HK) and forward EPS ($5.06 / HK$38.01) were used directly and cross-checked via the 1:1 ADR ratio and dividend parity ($0.67 ≈ HK$5.30 / 7.8). Net cash per yfinance is modest (~RMB 54B) and understates true financial strength because the ~RMB 1.04T investment portfolio sits outside "totalCash."

[^1]: Tencent Holdings Ltd. — 2025 Annual and Fourth Quarter Results announcement, 2026-03-18 (revenue RMB 751.8B +14%; IFRS net profit RMB 224.8B +16%; non-IFRS operating profit RMB 280.7B +18%, 37% non-IFRS op margin; non-IFRS net profit attributable RMB 259.6B +17%; VAS RMB 369.3B +16% [domestic games RMB 164.2B +18%, international games RMB 77.4B +33%, social networks RMB 127.7B +5%]; Marketing Services RMB 145.0B +19%; FinTech high-single-digit growth; Business Services high-teens growth, Tencent Cloud scale-profitable; Weixin/WeChat MAU 1.418B +2%; 2025 buyback ~153.4M shares / ~HK$80.0B; final dividend HK$5.30 +17.8%; AI/HunYuan+Yuanbao spend ~RMB 18B in 2025, guided >RMB 36B in 2026). https://static.www.tencent.com/uploads/2026/03/18/e6a646796d0d869acc76271c9ee1a6a5.pdf · https://www.prnewswire.com/apac/news-releases/tencent-announces-2025-annual-and-fourth-quarter-results-302717280.html
[^2]: yfinance .info for TCEHY and 0700.HK, pulled 2026-07-08 (TCEHY $58.92, prevClose $57.68, mkt cap $530.65B, trailing P/E 16.6x, forward P/E 11.6x, trailing EPS $3.55, forward EPS $5.06, P/B 3.14x, dividend $0.67 = 1.15% yield, 52wk $52.84–$87.68, shares out 9.006B, gross margin 56.4%, operating margin 34.3% GAAP, profit margin 30.6%, ROE 20.5%, total cash RMB 459.7B, total debt RMB 405.5B, FCF RMB 130.1B, OCF RMB 327.5B; 0700.HK HK$478.80, EPS HK$27.86 / fwd HK$38.01, dividend HK$5.30).
[^3]: Tencent FY2025 investment-portfolio disclosure and public shareholding data (fair value of listed investee stakes RMB 672.7B at 31 Dec 2025, vs RMB 800.8B at 30 Sep 2025; unlisted investee stakes carried at RMB 363.1B book at 31 Dec 2025, vs RMB 345.2B at 30 Sep 2025; stakes in 600+ companies incl. >16% of Snap [largest shareholder], ~4% of Nu Holdings, a Nio stake, ~40% of Epic Games). https://www.prnewswire.com/apac/news-releases/tencent-announces-2025-annual-and-fourth-quarter-results-302717280.html · https://www.fool.com/investing/how-to-invest/stocks/what-does-tencent-own/ · https://en.wikipedia.org/wiki/Tencent
[^4]: TCEHY ADR / corporate-structure facts — 1 TCEHY = 1 ordinary 0700.HK share; unsponsored Level-1 ADR on OTCQX (highest OTC tier), lower volume / wider spreads than the HK primary listing; Tencent is a Cayman Islands holding company controlling PRC operating entities via contractual VIE arrangements. Confirmed against EPS/dividend parity in [^2]. https://www.biyapay.com/en/blogdetail/2891-tencent-adr-tcehy-vs-hong-kong-shares-00700-whats
