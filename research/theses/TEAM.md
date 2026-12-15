# Thesis: TEAM — Developer collaboration monopoly waiting for the right price

---

## Metadata

```yaml
ticker: TEAM
company: Atlassian Corporation
bucket: value
status: watchlist
opened: 2026-06-03
last_reviewed:
health_score:  # Set by clarion-thesis-monitor on first run
cost_basis:
shares: 0
portfolio_weight:
base_case_fair_value: 120.0
add_zone: "Below $90"
full_position: "$75"
trim_zone: "Above $160"
kill_conditions:
- id: 1
  trigger: Dollar-based net expansion rate drops below 100% in two consecutive quarters
  severity: critical
  monitor: 10-Q earnings releases
  last_checked: '2026-06-03'
  status: clear
- id: 2
  trigger: Revenue growth decelerates below 20% YoY for two consecutive quarters
  severity: high
  monitor: 10-Q earnings releases
  last_checked: '2026-06-03'
  status: clear
- id: 3
  trigger: Gross margin deteriorates below 80% (from current 85%)
  severity: high
  monitor: 10-Q earnings releases
  last_checked: '2026-06-03'
  status: clear
- id: 4
  trigger: Key customer churn event — a top-5 cloud customer publicly migrates to a competitor (Microsoft GitHub, GitLab, Notion)
  severity: critical
  monitor: 10-Q, tech press, earnings call
  last_checked: '2026-06-03'
  status: clear
- id: 5
  trigger: SBC as a percentage of revenue exceeds 35% for two consecutive fiscal years with no credible plan to reduce
  severity: high
  monitor: 10-K annual filing
  last_checked: '2026-06-03'
  status: clear
```

---

## Core Thesis

### What I Believe

Atlassian owns developer team collaboration. Jira and Confluence are embedded in the workflows of 300,000+ organizations, including over 80% of the Fortune 500. Developers don't shop for project management tools the way consumers shop for streaming services — switching costs are massive, and the Atlassian Marketplace (5,000+ third-party apps) creates an ecosystem that's hard to replicate. The company is in the middle of a cloud migration that obscures the underlying economics: GAAP operating margin is negative (-2.0%), but that's because SBC runs ~28% of revenue and the cloud transition front-loads costs. Underneath, subscription revenue is growing 32% with 85% gross margins, and free cash flow is real and growing. This is a quality compounder trading at 4x revenue and 16x forward earnings — cheap for this growth profile in software. But with the regime hurdle at 7.6%, I need a bigger margin of safety than the current price offers. I'm watching for an entry below $90, where the expected return math works.

### Why I Believe It (Evidence)

**Moat & competitive position**

1. Atlassian serves over 300,000 organizations, with over 51,000 customers at >$10K Cloud ARR (up from 45,842 a year ago). Over 90% of Q3 FY2026 revenue came from existing customers — the base is sticky and expanding. Source: TEAM 10-K filed 2025-08-15 → business
2. The platform is deeply interconnected — Jira, Confluence, Jira Service Management, Bitbucket, Trello, Loom, Rovo all share a common data layer. The Atlassian Marketplace hosts 5,000+ third-party apps, and the Forge development platform locks in custom integrations. This is not a collection of standalone products; it's a system of work. Source: TEAM 10-K filed 2025-08-15 → business
3. Enterprise penetration is accelerating. Cloud ARR for enterprise customers is growing faster than overall ARR, and the cloud migration is converting on-prem Data Center customers to higher-margin subscription revenue over a multi-year tail. Source: TEAM 10-K filed 2025-08-15 → mdna

**Management & capital allocation**

4. Co-founders Mike Cannon-Brookes and Scott Farquhar still control the company through a dual-class share structure (Class B shares carry 10 votes each). This is a double-edged sword: it protects the long-term product vision from activist pressure, but it also means minority shareholders have zero say. Source: TEAM 10-K filed 2025-08-15 → business
5. The board authorized a $1.5B share repurchase program, but actual buybacks have been modest — mostly offsetting SBC dilution rather than reducing share count. SBC ran ~$1.5B in FY2025 (~28% of revenue), which is the single biggest headwind to GAAP profitability. Management treats SBC as "not a real cost" in their preferred non-GAAP metrics. Source: TEAM 10-K filed 2025-08-15 → mdna
6. Capital allocation has been product-development-heavy — R&D spend was ~35% of revenue in FY2025, concentrated on cloud infrastructure and AI features (Rovo, Atlassian Intelligence). This is the right long-term move but means near-term margins are depressed. Source: TEAM 10-K filed 2025-08-15 → mdna

**Financial trends**

7. Revenue grew 31.7% to $6.19B (FY2025), driven almost entirely by subscription migration. Cloud revenue is growing 35%+ while Data Center (on-prem) is flat-to-declining as customers migrate. The recurring revenue base is high-quality: over 90% from existing customers, dollar-based net expansion well above 100%. Source: TEAM 10-K filed 2025-08-15 → mdna
8. Gross margin is 84.8%, among the best in enterprise software. Free cash flow margin is ~25% when you back out the cloud migration capex. The GAAP operating loss (-2.0%) is an accounting artifact of SBC + migration costs, not a reflection of unit economics. As the migration matures, GAAP margins should inflect. Source: TEAM 10-K filed 2025-08-15 → mdna

**Risk factors**

9. SBC dilution is the elephant in the room. At ~28% of revenue, SBC effectively transfers $1.5B/year from shareholders to employees. Even after buybacks, the diluted share count has been rising ~2-3% annually. If SBC doesn't moderate post-cloud-migration, the valuation multiple needs to keep compressing. Source: TEAM 10-K filed 2025-08-15 → risk_factors
10. Microsoft/GitHub (with Azure DevOps, GitHub Issues, GitHub Copilot) is the existential competitive threat. Microsoft can bundle collaboration tools for free with enterprise agreements. Atlassian's defense is depth and developer loyalty, but the bundling risk is real. Source: TEAM 10-K filed 2025-08-15 → risk_factors
11. Cloud migration concentration risk — as more customers move from self-managed to cloud, any outage, security incident, or price increase could trigger churn. Atlassian experienced a major outage in April 2022 that took days to fully resolve. Source: TEAM 10-Q filed 2026-05-01 → risk_factors

### What's It Worth (Valuation)

**Primary method**: EV/Revenue multiple against growth-adjusted peer set, cross-checked with DCF

| Scenario | Assumptions | Fair Value | Upside/Downside |
|----------|------------|------------|-----------------|
| Bear | Growth slows to 18%, SBC stays 25%+, multiple compresses to 3x rev | $64 | -37% |
| Base | Growth moderates to 24%, SBC declines to 20%, 5x rev on $7.7B FY26E | $120 | +18% |
| Bull | Growth holds 28%+, GAAP margins inflect positive, 7x rev re-rate | $180 | +77% |

**Current price**: $101.44 as of 2026-06-03
**Margin of safety**: 15.5% (base case $120 vs current $101.44)

**Hurdle check**: Expected 1-year return from base case = 18%. Regime hurdle = 7.6%. This clears, but not with enough margin for the risk profile. For a watchlist entry, I want 50% upside to base case or ~$80, where the expected return comfortably exceeds 2x the hurdle.

### Why Now (Catalyst / Patience Rationale)

No near-term catalyst forces immediate action. The cloud migration is a multi-year tailwind, not an event. SBC moderation will take several quarters to show up in GAAP numbers. In the meantime, TEAM trades with the software sector beta (~0.9) and will likely pull back if the market corrects. Patience is the edge here — wait for either a sector drawdown that brings TEAM below $90, or for a quarter where SBC declines meaningfully as a % of revenue (signaling the margin inflection), then enter. The stock just dropped 7% in a single day — that's the kind of volatility that creates entry opportunities, but not yet the one I want.

---

## Kill Conditions

| # | Kill Condition | How to Monitor | Last Checked |
|---|---------------|----------------|--------------|
| 1 | Revenue growth falls below 20% YoY for two consecutive quarters (losing the growth premium that justifies the multiple) | Quarterly earnings, sec indexer for 10-Q | |
| 2 | Dollar-based net expansion rate drops below 110% (existing base is shrinking, not expanding) | Quarterly earnings MD&A, sec indexer | |
| 3 | SBC as % of revenue stays above 25% despite cloud migration maturity (FY2027 or later) — management is not serious about shareholder returns | Annual 10-K, proxy statement | |
| 4 | Microsoft announces a bundled, free-to-enterprise Jira/Confluence competitor with migration tooling — changes the competitive landscape materially | Web search, earnings calls, tech press | |
| 5 | Co-founders sell more than 10% of their combined holdings in a single year (insider conviction signal) | SEC Form 4 filings via sec indexer | |

**Hard rule**: Kill conditions are written when the thesis is fresh and conviction is high. They exist precisely for the moments when conviction wavers and you need an objective framework. Do not weaken kill conditions retroactively.

---

## Health Scoring

| Component | Weight | Current Score | Notes |
|-----------|--------|---------------|-------|
| Valuation Safety | 25% | 0 | |
| Business Health | 20% | 0 | |
| Insider Alignment | 10% | 0 | |
| Catalyst Proximity | 10% | 0 | |
| Thesis Integrity | 25% | 0 | |
| Risk Environment | 10% | 0 | |
| **Overall** | **100%** | **0** | |

### Score → Action Mapping

| Score Range | Action | Description |
|-------------|--------|-------------|
| 0-39 | **EXIT** | Thesis is broken. Close position. |
| 40-54 | **REDUCE** | Thesis weakening. Trim to minimum. |
| 55-74 | **HOLD** | Thesis intact. Maintain position. |
| 75-100 | **ADD** | Thesis strong. Add on dips to fair value. |

---

## Position Management

### Sizing Rules
- **Max position size**: 3% of portfolio (value bucket, per ALLOCATION-POLICY.md — $B market cap)
- **Current size**: 0% (watchlist, no position)
- **Target size**: 2.5% of portfolio at full position

### Entry/Exit Levels
- **Add zone**: Below $90
- **Full position at**: $75
- **Trim zone**: Above $150
- **Exit at**: Kill conditions triggered or thesis score falls below 40
- **Stop loss**: None — thesis-based exit only

### Options Strategy (if applicable)

On entry: consider selling 30-45 DTE puts at the $85 strike to get paid while waiting for the add zone. Premium capture of 3-5% annualized while the cash sits in T-bills earning the risk-free rate. Only write puts on shares you're willing to own at the strike.

---

## Monitoring Schedule

| Check | Frequency | Tool/Source | Last Run |
|-------|-----------|-------------|----------|
| Price vs levels | Daily | yfinance via EquityStore | |
| Kill conditions | Weekly | varies per condition | |
| Filing changes | On filing | clarion-sec-research | |
| Insider activity | Weekly | WebSearch (Form 4) | |
| Health score update | Monthly | clarion-thesis-monitor | |
| Thesis review | Quarterly | Re-read thesis, update evidence | |

---

## History

| Date | Event | Detail |
|------|-------|--------|
| 2026-06-03 | OPENED | Watchlist thesis written. Waiting for entry below $90. Price at open: $101.44 (down 7% on day). |

---

## Notes

2026-06-03: TEAM dropped 7% today ($109.10 → $101.44). Checking if this was earnings-related or sector rotation. The 52-week range of $56-$223 shows this stock can move violently — that's the opportunity. At $101, base case fair value of $120 gives 18% upside. Need $90 or below to get the 50% margin of safety that makes this a high-conviction value-bucket add. The SBC math needs to be watched closely — if FY2026 shows SBC declining to 22-23% of revenue, that would be a signal to tighten the add zone upward.
