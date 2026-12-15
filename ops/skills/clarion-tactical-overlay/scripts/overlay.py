#!/usr/bin/env python3
"""Tactical overlay — SPY/TLT color day-trading system read.

Wraps regime.advisor (ColorStrategy V5) from /home/workspace/investment-research
with the mandatory namespacing header and validation-caveat footer.
"""

from __future__ import annotations

import argparse
import subprocess
import sys
from datetime import datetime, timezone

REPO = "/home/workspace/investment-research"
ADVISOR = "packages/engines/regime/src/regime/advisor.py"
SPY_CSV = "data/market/equities/SPY-history.csv"
TLT_CSV = "data/market/equities/TLT-history.csv"

HEADER = """\
# ⚡ Tactical Overlay — SPY-TLT DAY-TRADING system

> **Namespace warning:** the colors below (Blue/Green/Red/...) belong to the
> ColorStrategy V5 *day-trading* system. They are **NOT** Clarion regime
> colors. This is an advisory overlay for tactical context only — it never
> changes a thesis verdict and never feeds DEPLOYMENT-CHECKLIST sizing.
"""

FOOTER_TEMPLATE = """\

---
*Engine: ColorStrategy V5 (`investment-research/packages/engines/regime`) ·
run {run_ts} UTC · bars auto-fetched via yfinance.*
*Validation status: limited live validation — backtest-derived signals with
assumptions documented in the repo's STRATEGY.md. Historical/observational
evidence, not investment advice.*
"""


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--history", action="store_true", help="20-day dashboard instead of latest")
    p.add_argument("--no-fetch", action="store_true", help="skip yfinance auto-fetch (offline)")
    args = p.parse_args()

    cmd = [
        "uv", "run", "python", ADVISOR,
        "--spy-csv", SPY_CSV,
        "--tlt-csv", TLT_CSV,
    ]
    if args.history:
        cmd += ["history", "--limit", "20", "--no-color"]
    else:
        cmd += ["latest", "--no-color"]
    if not args.no_fetch:
        cmd.append("--auto-fetch")

    proc = subprocess.run(cmd, cwd=REPO, capture_output=True, text=True, timeout=300)
    body = proc.stdout.strip()
    # uv prints bytecode-compilation noise to stdout on cold cache; drop it.
    lines = [l for l in body.splitlines() if not l.startswith("Bytecode compiled")]
    body = "\n".join(lines).strip()

    if proc.returncode != 0 or not body:
        print(HEADER)
        print(f"TACTICAL_OVERLAY_ERROR: advisor exited {proc.returncode}", file=sys.stderr)
        if proc.stderr.strip():
            print(proc.stderr.strip()[-800:], file=sys.stderr)
        return 1

    run_ts = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M")
    print(HEADER)
    print(body)
    print(FOOTER_TEMPLATE.format(run_ts=run_ts))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
