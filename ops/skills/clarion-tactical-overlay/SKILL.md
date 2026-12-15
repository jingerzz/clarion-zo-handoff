---
name: clarion-tactical-overlay
description: Daily tactical read from the SPY/TLT color day-trading system (ColorStrategy V5 in the investment-research repo) — tactical color, tier signal, boost state, danger/greed flags, and target-exposure lean. This is a DAY-TRADING overlay, entirely separate from the Clarion investing-horizon regime — its colors (Blue/Green/Red...) are NOT Clarion regime colors. Advisory context only; never feeds thesis verdicts or DEPLOYMENT-CHECKLIST sizing. Use when the user asks for the tactical read, day-trading color, SPY/TLT tactical signal, or wants tactical context alongside the Clarion regime.
compatibility: Created for Zo Computer
metadata:
  author: cis.zo.computer
---

# Clarion Tactical Overlay (SPY-TLT day system)

Wraps `regime.advisor` (ColorStrategy V5) from `/home/workspace/investment-research`.

## Iron rules (from clarion/projects/spy-tlt-single-stock-integration/PLAN.md)

1. **Namespace the vocabulary.** Always present the output as "Tactical color (SPY-TLT day system)". Never let a tactical "Green"/"Blue" read as the Clarion regime color. When both appear in one response, label both explicitly.
2. **Advisory overlay only.** Exposure targets (1.0x-2.0x) describe the day-trading sleeve concept in the backtest — they NEVER flow into thesis verdicts, position sizing, or DEPLOYMENT-CHECKLIST.md math.
3. **Provenance + caveat.** Every output carries data-as-of and the validation caveat (limited live validation; backtest assumptions documented in the repo's STRATEGY.md).

## Run

```bash
python3 /home/workspace/Skills/clarion-tactical-overlay/scripts/overlay.py            # today's read (auto-fetches fresh bars)
python3 /home/workspace/Skills/clarion-tactical-overlay/scripts/overlay.py --history  # last 20 days dashboard
```

Present the script output verbatim — the header/footer framing is part of the contract.

## Upgrading

The engine lives in the repo; `git -C /home/workspace/investment-research pull` upgrades it. No vendored copy.
