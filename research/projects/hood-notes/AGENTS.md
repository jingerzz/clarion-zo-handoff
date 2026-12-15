# HOOD — Robinhood Markets Deep Research Project

> **Investment goal**: long-term buy-and-hold 10x bagger candidate.  
> **Thesis status**: ACTIVE | **Health score**: 74 | **Cost basis**: $76.94 | **Bucket**: YOLO

## Where everything lives

| What | Path/URL |
|---|---|
| **Thesis** | `~/clarion/theses/HOOD.md` |
| **SEC filings** | `~/clarion/sec/HOOD/` (59 filings indexed: 2× 10-K, 3× 10-Q, Form 4s, 8-Ks, DEF 14A, ARS, S-8, Sched 13G, 144s) |
| **Equity price data** | `~/clarion/data/equities/HOOD.csv` |
| **Zo Space public page** | https://cis.zo.space/hood |
| **Homepage registry** | `~/clarion/homepage-theses.json` (key: `theses` array, filter `ticker == "HOOD"`) |
| **Portfolio snapshot** | `~/clarion/portfolio/latest.json` (position + NLV from TastyTrade) |

## Relevant skills

| Skill | What it does |
|---|---|
| `clarion-thesis-monitor` | Refresh price, check kill conditions, recompute health score |
| `clarion-sec-research` | Search indexed filings for evidence (already indexed — search is fast) |
| `clarion-single-stock-eval` | Re-run full Buffett-lens evaluation |
| `clarion-regime-check` | Current SPY/TLT/RSP regime and equity hurdle rate |
| `clarion-portfolio-monitor` | Live TastyTrade position data |

## Thesis at a glance

- **Core bet**: Robinhood is the brokerage for the generation set to inherit $84T. 4.2M Gold subs (+58% YoY), $322B AUC, ARPU $171. 30x forward is expensive but earnings are compounding.
- **Base case**: $100-120 (30x on $2.8B FY2027 earnings)
- **Bear case**: $38-43 (crypto winter + rate cuts)
- **Bull case**: $175-200 (Gold 7M+, ARPU $220+, international)
- **Kill conditions**: 6 triggers — Gold sub growth <20%, ARPU decline >15%, negative net deposits, regulatory action, Tenev selling >5%, crypto drop below 10% of rev

## Research deep-dive areas

These are the conviction-building investigations. As findings accumulate, save notes to `notes/` and update the thesis.

1. **Gold subscriber trajectory** — Is 58% growth sustainable? What's the TAM? At what point does penetration slow?
2. **ARPU expansion levers** — Gold Card, crypto staking, margin lending. Which levers matter most?
3. **International playbook** — Bitstamp acquisition, Singapore office. Is this Schwab-in-1980s or wishful thinking?
4. **Competitive moat depth** — Schwab/Fidelity are waking up. Can HOOD keep the Gen Z lock-in when they age into more complex needs?
5. **Rate sensitivity modeling** — What happens to NII at 2% vs 4% vs 5% fed funds? Quantify this.
6. **Tenev alignment** — Founder ownership %, selling patterns, capital allocation track record
7. **Wealth transfer quantification** — $84T number needs sourcing. How much actually flows through brokerage platforms vs trusts/RIAs?
8. **Crypto revenue dependency** — What % of rev is actually crypto transaction vs custody vs other? What's the bear case without crypto?
