#!/usr/bin/env python3
"""FOMC intel — stated regime, two-axis state, next meeting (data-outputs mode).

Reads the pre-built fomc-spy-tlt-lab data via fomc_server loader functions
in-process. No MCP server, no network calls.
"""

from __future__ import annotations

import json
import subprocess
import sys
from datetime import datetime, timezone

REPO = "/home/workspace/investment-research"

INNER = r"""
import json
from fomc_server.tools.regime import get_regime_read, get_two_axis_state
out = {"read": get_regime_read(), "two_axis": get_two_axis_state()}
print(json.dumps(out, default=str))
"""


def main() -> int:
    proc = subprocess.run(
        ["uv", "run", "python", "-c", INNER],
        cwd=REPO, capture_output=True, text=True, timeout=180,
    )
    payload = None
    for line in reversed(proc.stdout.strip().splitlines()):
        line = line.strip()
        if line.startswith("{"):
            try:
                payload = json.loads(line)
                break
            except json.JSONDecodeError:
                continue
    if payload is None:
        print("FOMC_INTEL_ERROR: loader produced no JSON", file=sys.stderr)
        if proc.stderr.strip():
            print(proc.stderr.strip()[-800:], file=sys.stderr)
        return 1

    r = payload.get("read", {})
    ta = payload.get("two_axis", {})
    run_ts = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M")
    git_head = subprocess.run(
        ["git", "log", "-1", "--format=%h %s (%cs)"],
        cwd=REPO, capture_output=True, text=True,
    ).stdout.strip()

    print("# 🏛 FOMC Intel — stated vs inferred (lab data)")
    print()
    if r.get("stale"):
        print("> ⚠️ **Lab data flagged STALE.** Run "
              "`git -C /home/workspace/investment-research pull` and re-run.")
        print()
    print(f"- **Fed's stated regime** (statement-parsed): **{r.get('stated_regime', '—')}** "
          f"as of meeting {r.get('stated_regime_as_of', '—')}")
    print(f"- **Inferred lean** (weighted news evidence): **{r.get('descriptor', '—')}** · "
          f"conviction {r.get('conviction', '—')} · net lean {r.get('net_lean', '—')} "
          f"({r.get('n_sources', '?')} sources)")
    quadrant = ta.get("quadrant") or ta.get("state")
    if quadrant:
        div = " · ⚠️ axes DIVERGE" if ta.get("divergence") else ""
        print(f"- **Two-axis state** (news × balance sheet): {quadrant}{div}")
    print(f"- **Next FOMC meeting:** {r.get('next_fomc_meeting', '—')}")
    if r.get("summary"):
        print()
        print(f"> {r['summary']}")
    print()
    print("---")
    print(f"*Source: fomc-spy-tlt-lab pre-built data · repo HEAD: {git_head} · "
          f"read {run_ts} UTC. Data refreshes only via repo pulls.*")
    print("*Historical/observational evidence — not investment advice.*")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
