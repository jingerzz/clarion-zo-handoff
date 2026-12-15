# Clarion / Elendil — Zo Computer Archive & Agent Handoff

Complete operational handoff of the AI-native multi-strategy investment research and portfolio system built on Zo Computer between April and December 2026.

Designed so a future agent (on Zo Cloud, Claude Code, or another host) can pick up where we left off without re-learning 8 months of hard-won operational lessons.

> **Privacy & scope note:** All personal information (names, emails, phone numbers, brokerage account IDs, referral codes, workspace-specific BYOK UUIDs, credentials) and all excluded third-party infrastructure-related artifacts have been excluded and scrubbed.

---

## Start Here (For a Future Agent)

Read in this order:

1. **`handoff/00-AGENT-ONBOARDING.md`** — Quick-start map: how the system works, where every source of truth lives, non-negotiable rules, and what to check on day one.
2. **`handoff/01-HOW-WE-USED-ZO.md`** — Operating model: 7-persona routing cascade, 16+ skills, 7 scheduled automations, 6 background services, Zo Space publishing, and the GitHub PR workflow.
3. **`handoff/02-LESSONS-LEARNED.md`** — Battle-tested failure catalog and root causes (SEC silent-empty extraction, Claude Max quota burn, gVisor/Ollama CPU collapse, TastyTrade mark-price staleness, ledger accuracy scrub, skill re-bootstrap regressions, kill-condition drift, Zo Space truncation traps).
4. **`handoff/03-FUTURE-IMPROVEMENTS.md`** — Concrete engineering and research roadmap: open bugs, Zo Cloud migration plan, proactive long/short desk architecture, SEC indexer fine-tuning, and process upgrades.
5. **`handoff/04-INVESTMENT-RESEARCH-INDEX.md`** — Full index of the 52 investment theses, 12 special-situation research projects, 2026 living investor letter, value watchlists, monthly intelligence briefs, and Upside vetting pipeline.

---

## Repository Layout

```text
├── README.md                          # You are here
├── handoff/                           # Synthesized agent handoff playbooks
│   ├── 00-AGENT-ONBOARDING.md
│   ├── 01-HOW-WE-USED-ZO.md
│   ├── 02-LESSONS-LEARNED.md
│   ├── 03-FUTURE-IMPROVEMENTS.md
│   └── 04-INVESTMENT-RESEARCH-INDEX.md
├── framework/                         # Core investment doctrine, checklists, design & editorial standards
│   ├── SYSTEM-CONTEXT.md              # Regime table, hurdle formula, 4 buckets, kill conditions, evidence rules
│   ├── PERSONA-ROUTING.md             # Specialist persona routing map
│   ├── DEPLOYMENT-CHECKLIST.md        # Non-negotiable pre-trade order gate
│   ├── ZO-SPACE-VERIFY.md             # 3-check verification ladder for web routes
│   ├── PROMPT-SHEET.md                # Operator prompt cheat sheet
│   ├── DESIGN-SYSTEM.md               # Elendil/Clarion visual design system & typography
│   └── EDITORIAL-VOICE.md             # Public writing voice & anti-AI-slop rules
├── ops/                               # Reproducible operational stack
│   ├── AGENTS.md                      # Workspace root routing index (as run on Zo)
│   ├── personas/personas.json         # All 7 specialist personas (sanitized)
│   ├── rules/rules.json               # All 18 conditional behavioral rules (sanitized)
│   ├── automations/automations.json   # All 7 ET-scheduled automations (sanitized)
│   ├── services/services.json         # Managed background services (sec-indexer, ollama, index API, backup)
│   ├── scripts/                       # Operational scripts (trade-ledger, ledger-stats, daily-report, sec-queue-watch, sec-index-turbo, memory-search)
│   ├── tests/                         # Regression self-tests (sec-queue-watch, sec-index-turbo)
│   ├── web/                           # Reference Zo Space ledger page + API routes + global CSS
│   └── skills/                        # All 16 Clarion skills (SKILL.md, scripts, references, canonical page templates, validators)
├── research/                          # Investment research corpus
│   ├── theses/                        # 52 single-stock, ETF, and short thesis files (YAML frontmatter + SEC evidence)
│   ├── homepage-theses.json           # Single source of truth for thesis registry & composite scores
│   ├── letters/                       # 2026 Living Investor Letter + frozen point-in-time archive snapshots
│   ├── watchlists/                    # S&P 500 8-factor value screens
│   ├── monthly-briefs/                # Structured monthly intelligence JSON dashboards (IREN, HOOD, SYF, UBER)
│   ├── upside-vet/                    # Upside Invest holdership vetting reports + signal track-record ledger
│   ├── published-content/             # Guest blog drafts, performance posts, chart/PDF pipelines
│   └── projects/                      # 12 deep-dive & event-driven research projects
│       ├── aschenbrenner-liquidation/ # Situational Awareness 13F unwind (7 long briefs + 6 short briefs + Substack post)
│       ├── be-short/                  # Bloom Energy scandium capacity constraint short + Python model
│       ├── cnh-cycle-2026/            # CNH Industrial ag-cycle memo + cycle analysis script
│       ├── nvda-deep-dive/            # NVIDIA short framework, CUDA erosion, custom silicon, claims ledger
│       ├── thiel-macro-q2-2026/       # Utilities & power grid cross-sectional study (AEP, CMS, DTE, FE, VIST, VST, XE)
│       ├── three-name-review-2026-09/ # CVNA short catalog + PLTR multiple compression study
│       ├── ttd-reunderwrite/          # The Trade Desk post-Q2 thesis-break review
│       ├── gme-analysis/              # GameStop special-situation notes
│       └── ongoing-coverage/          # HOOD, SYF (28 weekly briefings), UBER coverage directories
└── architecture-specs/                # Forward-looking specs & deep engineering docs
    ├── ollama-local-llm-performance-tuning.md   # gVisor/CPU local inference benchmark & tuning guide
    ├── sec-indexer-finetune-plan.md             # Plan to fine-tune a <=4B model for SEC summarization
    ├── sec-indexer-upgrade/                     # BM25F + doc2query + RRF upgrade specs & eval results
    ├── spy-tlt-engine/                          # SPY/TLT color strategy specs, source notes & examples
    ├── spy-tlt-single-stock-integration/        # Integration plan between macro engine and single-stock signals
    ├── ledger-zo-cloud-port/                    # 5-doc Zo Cloud ledger migration plan & acceptance tests
    ├── proactive-ls-desk-prd.md                 # Next-gen proactive long/short research desk PRD
    ├── proactive-ls-desk-business-case.md       # Business case for proactive desk
    ├── 1mhf-build-spec.md                       # One-person hedge fund (1MHF) build specification
    └── 1mhf-compression-analysis.md             # Workflow compression analysis
```

---

## Related Upstream Repositories

Some runtime libraries and raw datasets live in dedicated repositories and are intentionally not duplicated here:
- **`clarion-intelligence-system`** — Core `ai_buffett_zo` Python library, SEC RAG engine, and public skill source.
- **`historical-index-api`** — Historical daily price datasets (DJIA, S&P 500, Nasdaq) + Hono/Bun API server.
- **`investment-research`** (private) — Proprietary SPY/TLT tactical color engine, stock-signals engine, `tape-research` skill, and FOMC intelligence lab.
- **`fomc-research`** — Open FOMC primary-source corpus, policy regime truth table, and MCP server.
- **`Muse-IR`** (private) — Institutional-portable skill and workflow package.

---

## License & Disclaimer

This repository uses a dual license matching its mixed code and research contents:

- **Code, skills, scripts, web routes, and operational frameworks** (`ops/`, `framework/`, `handoff/`, `architecture-specs/`): licensed under the **[MIT License](LICENSE)** — Copyright (c) 2026 Clarion Intelligence Systems LLC.
- **Investment research, theses, letters, briefs, and essays** (`research/`): licensed under **[Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE-RESEARCH)** — Copyright (c) 2026 Clarion Intelligence Systems LLC. Attribution required on redistribution or adaptation.

> **Disclaimer:** All content and software in this repository are provided strictly for informational, educational, and archival purposes and do not constitute investment, legal, or tax advice. Nothing here is a recommendation or solicitation to buy, sell, or hold any security. Provided "as is," without warranty or liability of any kind.
