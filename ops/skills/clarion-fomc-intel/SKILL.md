---
name: clarion-fomc-intel
description: FOMC intelligence read from the fomc-spy-tlt-lab data in the investment-research repo — the Fed's STATED regime (parsed from its own statements), the news-evidence lean and FRED balance-sheet axis (two-axis state with divergence flag), conviction, and the next meeting date. Use for macro context in the living investor letter, pre-FOMC monitoring notes, or when the user asks "what's the Fed doing?", "FOMC read", "when is the next Fed meeting?", "stated vs inferred regime". Data updates ONLY via repo pulls (lab pipeline commits) — always check and surface the freshness line. Historical/observational evidence, never investment advice.
compatibility: Created for Zo Computer
metadata:
  author: cis.zo.computer
---

# Clarion FOMC Intel (data-outputs mode)

Reads the pre-built lab data via the fomc-server loader functions in-process (no MCP server). Source: `/home/workspace/investment-research/fomc-spy-tlt-lab/data/`.

## Iron rules

1. **Freshness first.** The data refreshes only when the repo is pulled after a lab pipeline commit. The script prints the provenance/as-of line — surface it. If `stale: true` appears, lead with that and suggest `git -C /home/workspace/investment-research pull`.
2. **Stated vs inferred are different things.** The Fed's *stated* regime is parsed from its statements; the *inferred* lean is weighted news evidence. Keep the labels.
3. **Advisory context only** — feeds letter narrative and monitoring notes, never trade sizing.

## Run

```bash
python3 /home/workspace/Skills/clarion-fomc-intel/scripts/fomc.py          # headline read + two-axis state
```

## Upgrading / refreshing data

`git -C /home/workspace/investment-research pull` — the dashboard data is refreshed by lab commits (repo HEAD message shows the last refresh date).
