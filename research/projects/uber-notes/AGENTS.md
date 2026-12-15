# UBER — Uber Technologies Deep Research Project

> **Investment goal**: long-term buy-and-hold 10x bagger candidate.  
> **Thesis status**: ACTIVE — ADD verdict, 70/100 composite, Value bucket, Opened 2026-05-27

## Where everything lives

| What | Path/URL | Status |
|---|---|---|
| **Thesis** | `~/clarion/theses/UBER.md` | ✅ Written 2026-05-27 (ADD verdict, 5 kill conditions, 8 evidence items, 70 composite) |
| **SEC filings** | `~/clarion/sec/UBER/` | ✅ 65 filings indexed (2× 10-K, 3× 10-Q, 2× DEF 14A, 8-Ks, 43× Form 4, Sched 13G, ARS, Form 144, 13F-HR) |
| **Equity price data** | `~/clarion/data/equities/UBER.csv` | ✅ Fetched 2026-05-27 (5yr history) |
| **Zo Space public page** | https://cis.zo.space/UBER | ✅ Published 2026-05-27 |
| **Homepage registry** | `~/clarion/homepage-theses.json` | ✅ Registered (#29 of 29 entries) |
| **Portfolio snapshot** | `~/clarion/portfolio/latest.json` | ❌ No position |

## Relevant skills (after indexing completes)

| Skill | What it does |
|---|---|
| `clarion-sec-research` | Check indexing status + search filings once indexed |
| `clarion-single-stock-eval` | Full Buffett-lens evaluation (moat, management, financials, risks) |
| `clarion-thesis-write` | Scaffold thesis in canonical format |
| `clarion-regime-check` | Current SPY/TLT/RSP regime and equity hurdle rate |
| `clarion-thesis-monitor` | Health scoring + kill condition checks (after thesis exists) |
| `clarion-portfolio-monitor` | Live TastyTrade position data (after position opened) |

## Pipeline checklist

When ready to run the full pipeline:

1. ✅ SEC indexing — completed (65/65, 2026-05-26 12:14pm ET)
2. ✅ Wait for indexing — ✅ DONE
3. ✅ Regime check — `Skills/clarion-regime-check/scripts/check.py`
4. ✅ Fetch price data — yfinance pull for UBER
5. ✅ Single-stock eval — `Skills/clarion-single-stock-eval/SKILL.md`
6. ✅ Write thesis — `Skills/clarion-thesis-write/` → `~/clarion/theses/UBER.md`
7. ✅ Build Zo Space page — canonical template → `https://cis.zo.space/UBER`
8. ✅ Register on homepage — `register-thesis-on-homepage.py UBER`
9. ✅ Verify — 3-Check Protocol from `~/clarion/ZO-SPACE-VERIFY.md`

## Research deep-dive areas (conviction builders)

Once the thesis is scaffolded, these are the areas to deepen conviction:

1. **Ride-hailing moat depth** — Network effects are real, but what's the switching cost? Is Uber a true two-sided marketplace or a convenience layer that Lyft can compete on?
2. **Delivery unit economics** — Uber Eats margin structure vs DoorDash. Is delivery actually profitable or cross-subsidized by mobility?
3. **Autonomous vehicle exposure** — Is Uber a beneficiary (platform for any AV) or a casualty (AVs cut out the driver, but also the platform)? What's the Waymo/Uber relationship?
4. **Freight business** — Uber Freight: real business or distraction? If it works, it's massive TAM. If it doesn't, it's capital burn.
5. **GAAP profitability trajectory** — They reached profitability. Is it sustainable or one-time? What are the margin expansion levers?
6. **Regulatory risk** — Driver classification (employee vs contractor) is existential. What's the global status?
7. **Dara Khosrowshahi track record** — Expedia turnaround experience. Capital allocation discipline. What's his ownership?
8. **Capital return** — Buybacks started? When? At what scale? Is management thinking like owners?
9. **International exposure** — What markets are profitable? Which are cash-burning? Is there an India/SEA problem?
10. **Competitive landscape** — Lyft, DoorDash, local players in LatAm/India. Who's gaining share?
