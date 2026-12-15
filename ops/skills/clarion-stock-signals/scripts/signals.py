#!/usr/bin/env python3
"""Stock signals — 6-signal technical scan (momentum + mean-reversion) per ticker.

Wraps the stock_signals engine from /home/workspace/investment-research.

Freshness contract (stopgap per plans/2026-08-07-zo-skill-freshness-stopgap.md):
bars are refreshed when stale (merge-on-stale); if the refresh fails or is
indeterminate, the output marks the ticker STALE and suppresses entry signals
while still reporting read-only technicals. The freshness machinery is
IMPORTED from the repo's canonical stock_signals package
(stock_signals/freshness.py, stock_signals/data_helpers.py:refresh_stock_bars);
only the gate wiring below ports the contract from
packages/servers/single-stock/src/single_stock_server/server.py
(_check_ticker / _staleness_fields / staleness gate), merged in PR #64,
commit 0501670b. Do not redesign the semantics here — fix them in the repo.
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
from datetime import datetime, timezone

REPO = "/home/workspace/investment-research"
PYTHON = f"{REPO}/.venv/bin/python"
# Non-tracked bar-CSV store (contains equities/). Keeps skill runs from
# dirtying the checkout's git-tracked data/market/equities/. Must be in the
# subprocess env before the inner interpreter starts — marketdata resolves
# DATA_DIR once into a module-global cache.
DATA_DIR = "/home/workspace/skill-data/clarion-stock-signals"

INNER = r"""
import asyncio, json, sys
from stock_signals.data_helpers import load_csv_bars, refresh_stock_bars
from stock_signals.freshness import is_stale, last_completed_session, staleness_stamp
from stock_signals.advisor import build_stock_snapshot, get_all_signals

# Gate wiring ported from single_stock_server.server (commit 0501670b).
# One refresh attempt per ticker per invocation (bounded; the CLI is
# one-shot, so per-session bounding degrades to per-run bounding).

out = {"tickers": {}}
requested = [t.upper() for t in sys.argv[1:]]
stale_tickers = set()

for t in requested:
    entry = {}
    refresh = None
    try:
        bars = load_csv_bars(t)
        if not bars or is_stale(max(bars)):
            refresh = asyncio.run(refresh_stock_bars(t))
            bars = refresh.bars
    except Exception as e:
        entry["error"] = f"fetch failed: {e}"
        out["tickers"][t] = entry
        continue
    if not bars:
        if refresh is not None and not refresh.fetch_ok and refresh.error:
            entry["error"] = f"fetch failed: {refresh.error}"
        else:
            entry["error"] = "no data"
        out["tickers"][t] = entry
        continue

    stamp = staleness_stamp(max(bars))
    # Provider confirmation: a successful refresh that found nothing newer
    # vouches for the session the fetch snapshot covers (server.py
    # _staleness_fields semantics: is_stale flips, stale_sessions zeroes).
    if (
        stamp["is_stale"]
        and refresh is not None
        and refresh.confirmed_session is not None
        and refresh.confirmed_session == last_completed_session()
    ):
        stamp["is_stale"] = False
        stamp["stale_sessions"] = 0
        stamp["provider_confirmed"] = True
    # Provider disclosure: only outcomes that vouch for the cache count
    # (server.py _record_refresh_provider).
    if refresh is not None and refresh.provider is not None and (
        refresh.confirmed_session is not None or refresh.added or refresh.replaced_last
    ):
        stamp["refresh_provider"] = refresh.provider
        stamp["refresh_is_fallback"] = refresh.provider_is_fallback
        if refresh.corporate_action is not None:
            stamp["refresh_corporate_action"] = refresh.corporate_action
    if refresh is not None and refresh.error:
        stamp["refresh_error"] = refresh.error
    entry["_staleness"] = stamp
    if stamp["is_stale"]:
        stale_tickers.add(t)

    entry["n_bars"] = len(bars)
    entry["last_date"] = str(max(bars))
    snap = build_stock_snapshot(t)
    if snap:
        tech = snap.get("technicals")
        if tech is not None and not isinstance(tech, dict):
            tech = {k: getattr(tech, k) for k in (
                "close", "sma20", "sma50", "sma200", "rsi", "atr",
                "macd_line", "macd_signal", "bb_upper", "bb_lower",
            ) if hasattr(tech, k)}
        entry["technicals"] = tech
    out["tickers"][t] = entry

sigs = get_all_signals(requested)
for s in sigs:
    t = s["ticker"]
    entry = out["tickers"].setdefault(t, {})
    if t in stale_tickers:
        # Staleness gate: never emit an entry signal from stale bars.
        entry.setdefault("suppressed_signals", []).append(s["signal_name"])
    else:
        entry.setdefault("signals", []).append(s)
print(json.dumps(out, default=str))
"""


def fmt_num(v, nd=2):
    try:
        return f"{float(v):.{nd}f}"
    except (TypeError, ValueError):
        return "—"


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("tickers", nargs="+")
    args = p.parse_args()

    proc = subprocess.run(
        [PYTHON, "-c", INNER, *args.tickers],
        cwd=REPO, capture_output=True, text=True, timeout=420,
        env={**os.environ, "DATA_DIR": DATA_DIR},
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
        print("STOCK_SIGNALS_ERROR: engine produced no JSON", file=sys.stderr)
        if proc.stderr.strip():
            print(proc.stderr.strip()[-800:], file=sys.stderr)
        return 1

    run_ts = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M")
    print("# 📐 Stock Signals — technical overlay (tactical)")
    print()
    print("> Long-only technical signals (3 momentum + 3 mean-reversion). "
          "Levels inform WHERE, never WHETHER — thesis verdicts and "
          "DEPLOYMENT-CHECKLIST rules are unaffected.")
    print()
    for ticker, entry in payload["tickers"].items():
        print(f"## {ticker}")
        if "error" in entry:
            print(f"- data unavailable: {entry['error']}")
            print()
            continue
        stale = entry.get("_staleness") or {}
        if stale.get("is_stale"):
            print(f"- ⚠️ **STALE DATA**: bars end {stale.get('latest_date')}, "
                  f"{stale.get('stale_sessions')} session(s) behind the last "
                  "completed market session, and the automatic refresh did not "
                  "produce newer bars. **Entry signals are suppressed** — "
                  "re-run when the data provider is reachable.")
            if stale.get("refresh_error"):
                print(f"  - refresh error: {stale['refresh_error']}")
        tech = entry.get("technicals") or {}
        close = tech.get("close")
        print(f"- Close {fmt_num(close)} · SMA20 {fmt_num(tech.get('sma20'))} · "
              f"SMA50 {fmt_num(tech.get('sma50'))} · SMA200 {fmt_num(tech.get('sma200'))} · "
              f"RSI {fmt_num(tech.get('rsi'), 1)} · ATR {fmt_num(tech.get('atr'))}")
        signals = entry.get("signals") or []
        suppressed = entry.get("suppressed_signals") or []
        if suppressed:
            print(f"- Suppressed (stale bars): {', '.join(suppressed)}")
        if not signals and not suppressed:
            print("- **No active signal** (normal — the engine is selective).")
        for s in signals:
            print(f"- **{s['signal_name']}** (tier {s['tier']}, {s['category']}): "
                  f"entry {fmt_num(s['entry'])} · stop {fmt_num(s['stop'])} · "
                  f"T1 {fmt_num(s['target_1'])} · T2 {fmt_num(s['target_2'])} · "
                  f"R:R {fmt_num(s['rr_ratio'], 1)}")
            print(f"  - {s['reason']}")
        freshness_bits = [f"{entry.get('n_bars', '?')} daily bars via yfinance",
                          f"last bar {entry.get('last_date', '?')}"]
        if stale.get("provider_confirmed"):
            freshness_bits.append("provider-confirmed current")
        print(f"- Data: {' · '.join(freshness_bits)}.")
        print()
    print("---")
    print(f"*Engine: stock-signals (`investment-research/packages/engines/stock-signals`) · "
          f"run {run_ts} UTC.*")
    print("*Validation status: limited live validation — backtest-derived signals. "
          "Historical/observational evidence, not investment advice.*")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
