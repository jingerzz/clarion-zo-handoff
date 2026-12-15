#!/usr/bin/env python3
"""Generate the Elendil portfolio daily email report.

Reads clarion/portfolio/{latest.json, stats.json, lots.json} and writes
an HTML email body to clarion/portfolio/daily-report.html.

Usage:
    python3 daily-report.py            # write HTML, print subject + path + freshness
    python3 daily-report.py --check    # exit 3 if snapshot is stale (>8h old)
"""
import importlib.util
import json
import sys
from datetime import datetime, timezone, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

_spec = importlib.util.spec_from_file_location("ledger_stats", Path(__file__).resolve().parent / "ledger-stats.py")
ledger_stats = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(ledger_stats)

ET = ZoneInfo("America/New_York")
PORT = Path("/home/workspace/clarion/portfolio")
OUT = PORT / "daily-report.html"
STALE_HOURS = 8

CATEGORY = {
    "SGOV": "T-Bills",
    "TLT": "Treasuries",
    "GLDM": "Gold",
    "SLV": "Silver",
}


def money(x, signed=False):
    s = f"{abs(x):,.2f}"
    if signed:
        return ("+$" if x >= 0 else "−$") + s
    return ("-$" if x < 0 else "$") + s


def pct(x, signed=True):
    sign = "+" if (x >= 0 and signed) else ""
    return f"{sign}{x:.2f}%"


def color(x):
    return "#1a7f37" if x >= 0 else "#b42318"


def main():
    latest = json.loads((PORT / "latest.json").read_text())
    stats = json.loads((PORT / "stats.json").read_text())
    lots = json.loads((PORT / "lots.json").read_text())
    acct = latest["accounts"][0]

    fetched = datetime.fromisoformat(latest["fetched_at"])
    now = datetime.now(timezone.utc)
    age_h = (now - fetched).total_seconds() / 3600
    if "--check" in sys.argv:
        print(f"snapshot age: {age_h:.1f}h")
        sys.exit(3 if age_h > STALE_HOURS else 0)

    fetched_et = fetched.astimezone(ET)
    report_date = fetched_et.strftime("%A, %B %-d, %Y")
    report_day = fetched_et.strftime("%Y-%m-%d")

    bal = acct["balances"]
    nlv = bal["net_liquidating_value"]
    cash = bal["cash_balance"]
    # Day P/L = NLV change vs the prior session's close from OUR snapshot history,
    # classified exactly as ledger-stats.py does (shared code), so the email and the
    # /ledger page can never disagree. TastyTrade's own nlv_history_30d closes differ
    # from the 5pm snapshots by several dollars (after-hours marks) and total_pl_day
    # carries stale/position-level values — both are fallbacks only.
    session_date, _completed = ledger_stats.classify_session(latest["fetched_at"])
    prior = [s for s in ledger_stats.load_snapshots() if s["completed"] and s["date"] < session_date]
    prev_close = prior[-1]["nlv"] if prior else None
    if prev_close is None:
        for h in acct.get("nlv_history_30d", []):
            if h["time"][:10] < report_day:
                prev_close = h["close"]
    if prev_close:
        day_pl = nlv - prev_close
    else:
        day_pl = acct.get("total_pl_day", 0)
    day_pl_pct = (day_pl / prev_close * 100) if prev_close else None

    r = stats["returns"]
    stale_note = ""
    if age_h > STALE_HOURS:
        stale_note = (
            f'<p style="color:#b42318;font-weight:600">⚠ Data is {age_h:.0f} hours old '
            f'(fetched {fetched_et.strftime("%b %-d, %-I:%M %p ET")}) — '
            f"the portfolio snapshot may not reflect today's close.</p>"
        )

    # trades
    txs = acct.get("transactions_today", []) or []
    trades = [t for t in txs if t.get("type") == "Trade"]
    closed_today = [c for c in lots.get("closed_lots", []) if c.get("closed") == report_day]
    realized_today = sum(c["pl"] for c in closed_today)
    income_today = [i for i in lots.get("income", []) if i.get("date") == report_day]

    if trades:
        rows = []
        for t in sorted(trades, key=lambda t: t["executed_at"]):
            ts = datetime.fromisoformat(t["executed_at"]).astimezone(ET).strftime("%-I:%M %p")
            rows.append(
                f"<tr><td>{ts}</td><td><b>{t['symbol']}</b></td><td>{t['sub_type']}</td>"
                f"<td style='text-align:right'>{t['quantity']:g}</td>"
                f"<td style='text-align:right'>${t['price']:,.2f}</td>"
                f"<td style='text-align:right'>{money(t['net_value'], signed=True)}</td></tr>"
            )
        realized_line = ""
        if closed_today:
            realized_line = (
                f"<p style='margin:6px 0 0'>Realized P/L on today's closes: "
                f"<b style='color:{color(realized_today)}'>{money(realized_today, signed=True)}</b> "
                f"({len(closed_today)} lot{'s' if len(closed_today) != 1 else ''})</p>"
            )
        trades_html = f"""
  <table>
    <tr><th>Time (ET)</th><th>Symbol</th><th>Action</th><th style='text-align:right'>Qty</th><th style='text-align:right'>Price</th><th style='text-align:right'>Net</th></tr>
    {''.join(rows)}
  </table>{realized_line}"""
    else:
        trades_html = "<p>No trades today.</p>"

    income_html = ""
    if income_today:
        items = ", ".join(
            f"{i['symbol']} {money(i['amount'], signed=True)}" for i in income_today
        )
        income_html = f"<p>Dividends received today: {items}</p>"

    # holdings
    positions = sorted(
        acct["positions"],
        key=lambda p: abs(p["quantity"] * p["mark_price"] * p.get("multiplier", 1)),
        reverse=True,
    )
    rows = []
    tot_val = tot_cost = tot_upl = tot_day = 0.0
    for p in positions:
        qty = p["quantity"]
        mult = p.get("multiplier", 1)
        sign = -1 if p["direction"] == "Short" else 1
        val = sign * qty * p["mark_price"] * mult
        cost = qty * p["cost_basis"] * mult
        upl = p["unrealized_pl"]
        dpl = p.get("realized_day_pl", 0)
        tot_val += val
        tot_cost += sign * cost
        tot_upl += upl
        tot_day += dpl
        tag = " <span style='color:#b42318;font-size:11px'>(short)</span>" if sign < 0 else ""
        cat = CATEGORY.get(p["symbol"], "")
        cat_tag = f" <span style='color:#667085;font-size:11px'>{cat}</span>" if cat else ""
        rows.append(
            f"<tr><td><b>{p['symbol']}</b>{tag}{cat_tag}</td>"
            f"<td style='text-align:right'>{sign * qty:g}</td>"
            f"<td style='text-align:right'>${p['cost_basis']:,.2f}</td>"
            f"<td style='text-align:right'>${p['mark_price']:,.2f}</td>"
            f"<td style='text-align:right'>{money(val)}</td>"
            f"<td style='text-align:right;color:{color(upl)}'>{money(upl, signed=True)}</td>"
            f"<td style='text-align:right;color:{color(upl)}'>{pct(p['unrealized_pl_pct'])}</td></tr>"
        )
    holdings_html = f"""
  <table>
    <tr><th>Symbol</th><th style='text-align:right'>Qty</th><th style='text-align:right'>Avg cost</th><th style='text-align:right'>Mark</th><th style='text-align:right'>Value</th><th style='text-align:right'>Unreal P/L</th><th style='text-align:right'>%</th></tr>
    {''.join(rows)}
    <tr style='font-weight:700;border-top:2px solid #333'><td>Total ({len(positions)})</td><td></td><td></td><td></td>
      <td style='text-align:right'>{money(tot_val)}</td>
      <td style='text-align:right;color:{color(tot_upl)}'>{money(tot_upl, signed=True)}</td><td></td></tr>
  </table>"""

    day_str = (
        f"<b style='color:{color(day_pl)}'>{money(day_pl, signed=True)}"
        + (f" ({pct(day_pl_pct)})" if day_pl_pct is not None else "")
        + "</b>"
    )

    html = f"""<html><body style="font-family:-apple-system,Segoe UI,Helvetica,Arial,sans-serif;color:#1a1a1a;max-width:760px;margin:0 auto;padding:16px">
<style>
  table {{border-collapse:collapse;width:100%;margin:8px 0;font-size:13px}}
  th {{text-align:left;border-bottom:1px solid #999;padding:4px 8px;font-size:12px;color:#555}}
  td {{padding:4px 8px;border-bottom:1px solid #eee}}
  h2 {{font-size:16px;margin:24px 0 4px}}
</style>
<h1 style="font-size:20px;margin-bottom:2px">Elendil Portfolio — Daily Report</h1>
<p style="color:#667085;margin-top:0">{report_date} · data as of {fetched_et.strftime("%-I:%M %p ET")}</p>
{stale_note}
<table>
  <tr>
    <td style="border:none"><div style="font-size:12px;color:#667085">Net liquidating value</div><div style="font-size:26px;font-weight:700">{money(nlv)}</div></td>
    <td style="border:none"><div style="font-size:12px;color:#667085">Day P/L</div><div style="font-size:20px">{day_str}</div></td>
    <td style="border:none"><div style="font-size:12px;color:#667085">Cash</div><div style="font-size:20px">{money(cash)}</div></td>
  </tr>
</table>
<p style="font-size:13px;color:#333">Since inception (May 15): <b style="color:{color(r['since_inception_pct'])}">{pct(r['since_inception_pct'])}</b>
 vs S&amp;P 500 TR <b>{pct(r['sp500_tr_pct'])}</b> · excess <b style="color:{color(r['excess_vs_tr_pp'])}">{pct(r['excess_vs_tr_pp'])} pp</b>
 <span style="color:#667085">(benchmark through {stats['as_of']})</span></p>
<h2>Trades today</h2>
{trades_html}
{income_html}
<h2>Holdings</h2>
{holdings_html}
<p style="font-size:11px;color:#667085">Realized P/L since inception: {money(lots.get('total_realized', 0), signed=True)} · Dividend income: {money(lots.get('total_income', 0), signed=True)}</p>
<div style="border-top:1px solid rgba(0,0,0,0.08);margin-top:24px;padding-top:8px;font-size:12px;color:#667085">
Automated daily report · Elendil portfolio · account <TASTYTRADE_ACCOUNT>. Data: TastyTrade snapshot + S&amp;P 500 TR (yfinance). Not investment advice.
</div>
</body></html>"""

    OUT.write_text(html)
    subject = f"Elendil Daily Report — {fetched_et.strftime('%b %-d')}: NLV {money(nlv)}, day {money(day_pl, signed=True)}" + (
        f", {len(trades)} trade{'s' if len(trades) != 1 else ''}" if trades else ""
    )
    print(f"SUBJECT: {subject}")
    print(f"HTML: {OUT}")
    print(f"FRESHNESS: fetched {fetched_et.strftime('%Y-%m-%d %H:%M ET')} ({age_h:.1f}h ago)")
    print(f"TRADES: {len(trades)}")


if __name__ == "__main__":
    main()
