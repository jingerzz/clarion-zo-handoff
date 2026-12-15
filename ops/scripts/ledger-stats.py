#!/usr/bin/env python3
"""Build clarion/portfolio/stats.json — allocator-grade performance/risk stats for /ledger.

Reads:  clarion/portfolio/YYYY-MM-DD.json  (daily TastyTrade snapshots, 5pm ET close marks)
        clarion/portfolio/lots.json        (FIFO closed lots for trade stats)
        historical-index-api/data/sp500/data.duckdb (SPX price closes)
        yfinance ^SP500TR (total-return benchmark) and ^IRX (13-wk T-bill, risk-free)

Methodology notes (also surfaced on the page):
- Returns are raw NLV change (time-weighted equivalent: no external deposits/withdrawals).
- Each snapshot is mapped to a trading SESSION from its fetched_at in ET: a weekday fetch
  after 4pm = that day's close; a weekend or pre-9:30am fetch = the prior weekday's close
  (marks have not moved); a weekday intraday fetch = provisional for that day. Sessions not
  on the S&P calendar (holidays) are dropped; duplicates keep the earliest post-close fetch.
  Provisional (intraday) snapshots are excluded from every statistic except the hero NLV and
  the labelled "intraday, provisional" since-inception read (provisional.returns), which pairs
  the intraday NLV with the yfinance 1-minute index bar at the snapshot's fetch time.
- Vol, beta, capture and downside deviation use only single-trading-day return observations
  (multi-day gaps from automation outages are excluded from the moment sample).
- Sharpe = (annualized geometric return - T-bill) / annualized vol; Sortino likewise over
  annualized downside deviation. The RETURN side is the full period, never the sampled mean:
  the two outage gaps (Jul 29-31, Aug 24-28) held ~3 pts of the ~5.6 pt track record, so a
  sampled-mean Sharpe swung by 2x depending on which days happened to be missing.
- Net equity exposure = (equity longs - shorts) / NLV. SGOV/TLT/GLDM/SLV are excluded from
  "equity" (SLV = monetary-metal hedge, GLDM-analog, per the operator 2026-09-03); everything else
  (incl. VXX) counts.
- S&P 500 price closes come from yfinance ^GSPC (same vendor as ^SP500TR); the local
  historical-index-api duckdb is the fallback for any date yfinance lacks.
"""
import json
import math
import re
import sys
from datetime import datetime, timezone, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

ET = ZoneInfo("America/New_York")

PORT_DIR = Path("/home/workspace/clarion/portfolio")
LOTS_PATH = PORT_DIR / "lots.json"
OUT_PATH = PORT_DIR / "stats.json"
SP_DB = "/home/workspace/historical-index-api/data/sp500/data.duckdb"
INCEPTION = "2026-05-15"
NON_EQUITY = {"SGOV": "tbills", "TLT": "treasuries", "GLDM": "metals", "SLV": "metals"}
DATE_RE = re.compile(r"^(\d{4}-\d{2}-\d{2})\.json$")


def _prev_weekday(d):
    d -= timedelta(days=1)
    while d.weekday() >= 5:
        d -= timedelta(days=1)
    return d


def classify_session(fetched_iso):
    """Map a snapshot's fetched_at (ISO, tz-aware) to (session_date, completed)."""
    t = datetime.fromisoformat(fetched_iso).astimezone(ET)
    d = t.date()
    if d.weekday() >= 5:
        return _prev_weekday(d).isoformat(), True
    if t.hour >= 16:
        return d.isoformat(), True
    if (t.hour, t.minute) < (9, 30):
        return _prev_weekday(d).isoformat(), True
    return d.isoformat(), False


def load_snapshots(is_trading_day=None):
    """One row per trading session. is_trading_day(date_str) -> bool filters holidays."""
    by_date = {}
    for f in sorted(PORT_DIR.iterdir()):
        m = DATE_RE.match(f.name)
        if not m:
            continue
        try:
            snap = json.loads(f.read_text())
        except Exception:
            continue
        acct = (snap.get("accounts") or [{}])[0]
        bal = acct.get("balances") or {}
        nlv = bal.get("net_liquidating_value")
        if nlv is None:
            continue
        fetched = snap.get("fetched_at") or ""
        try:
            sdate, completed = classify_session(fetched)
        except Exception:
            sdate, completed = m.group(1), True
        if sdate < INCEPTION:
            continue
        if is_trading_day is not None and not is_trading_day(sdate):
            continue
        eq_long = eq_short = 0.0
        for p in acct.get("positions") or []:
            if p.get("instrument_type") not in (None, "Equity"):
                continue
            if p["symbol"] in NON_EQUITY:
                continue
            val = p["quantity"] * p["mark_price"] * (p.get("multiplier") or 1)
            if p.get("direction") == "Short":
                eq_short += val
            else:
                eq_long += val
        row = {
            "date": sdate,
            "file": f.name,
            "fetched_at": fetched,
            "nlv": float(nlv),
            "completed": completed,
            "net_pct": (eq_long - eq_short) / nlv * 100,
            "gross_pct": (eq_long + eq_short) / nlv * 100,
        }
        cur = by_date.get(sdate)
        if cur is None:
            by_date[sdate] = row
        elif completed and not cur["completed"]:
            by_date[sdate] = row
        elif completed and cur["completed"] and fetched < cur["fetched_at"]:
            by_date[sdate] = row          # earliest post-close fetch = closest to 4pm marks
        elif not completed and not cur["completed"] and fetched > cur["fetched_at"]:
            by_date[sdate] = row          # latest intraday fetch
    return [by_date[d] for d in sorted(by_date)]


def load_spx_prices(last_date):
    """S&P 500 price closes through last_date: yfinance ^GSPC first (same vendor as the
    ^SP500TR benchmark), local historical-index-api duckdb for any date yfinance lacks."""
    spx = {}
    try:
        import yfinance as yf
        h = yf.Ticker("^GSPC").history(start=INCEPTION, auto_adjust=False)
        for idx, row in h.iterrows():
            v = float(row["Close"])
            if not math.isnan(v):
                spx[str(idx.date())] = v
    except Exception as e:
        print(f"[warn] yfinance ^GSPC fetch failed: {e}", file=sys.stderr)
    try:
        import duckdb
        con = duckdb.connect(SP_DB, read_only=True)
        rows = con.execute("SELECT date, close FROM indicators WHERE date >= ? ORDER BY date", [INCEPTION]).fetchall()
        con.close()
        filled = 0
        for d, c in rows:
            if str(d) not in spx:
                spx[str(d)] = float(c)
                filled += 1
        if filled and spx:
            print(f"[info] {filled} SPX close(s) taken from local duckdb (missing from yfinance)", file=sys.stderr)
    except Exception as e:
        print(f"[warn] duckdb SPX read failed: {e}", file=sys.stderr)
    if not spx:
        sys.exit("no S&P 500 price data from yfinance or duckdb")
    return {d: v for d, v in spx.items() if d <= last_date}


def load_yf(last_date):
    """^SP500TR closes and ^IRX mean over the window. Returns (tr_map|None, rf_annual|None)."""
    try:
        import yfinance as yf
        tr = yf.Ticker("^SP500TR").history(start=INCEPTION, auto_adjust=False)
        tr_map = {str(idx.date()): float(row["Close"]) for idx, row in tr.iterrows()
                  if str(idx.date()) <= last_date}
        irx = yf.Ticker("^IRX").history(start=INCEPTION, auto_adjust=False)
        irx_vals = [float(v) for idx, v in irx["Close"].items()
                    if str(idx.date()) <= last_date and not math.isnan(float(v))]
        rf_annual = sum(irx_vals) / len(irx_vals) / 100 if irx_vals else None
        return (tr_map or None), rf_annual
    except Exception as e:
        print(f"[warn] yfinance fetch failed: {e}", file=sys.stderr)
        return None, None


def live_bench(snapshot_fetched_iso):
    """Intraday benchmark levels matched to an intraday snapshot's fetch time.
    Picks the yfinance 1-minute bar at or just before the snapshot's fetched_at (ET) for
    ^SP500TR and ^GSPC so a 10am NLV is paired with a 10am index level, not the close.
    Falls back to the latest quote if 1m bars are unavailable. Returns dict or None."""
    try:
        import yfinance as yf
        t = datetime.fromisoformat(snapshot_fetched_iso).astimezone(ET)
        out = {}
        for key, sym in (("tr", "^SP500TR"), ("price", "^GSPC")):
            tk = yf.Ticker(sym)
            level, qtime, src = None, None, None
            try:
                bars = tk.history(period="2d", interval="1m", auto_adjust=False)
                same_day = [(idx, float(row["Close"])) for idx, row in bars.iterrows()
                            if idx.astimezone(ET).date() == t.date()]
                before = [(idx, v) for idx, v in same_day if idx.astimezone(ET) <= t]
                pick = before[-1] if before else (same_day[0] if same_day else None)
                if pick is not None and not math.isnan(pick[1]):
                    level, qtime, src = pick[1], pick[0].astimezone(ET).isoformat(), "yfinance 1m bar"
            except Exception as e:
                print(f"[warn] {sym} 1m bars failed: {e}", file=sys.stderr)
            if level is None:
                try:
                    level = float(tk.fast_info.last_price)
                    qtime, src = datetime.now(ET).isoformat(), "yfinance last quote"
                except Exception as e:
                    print(f"[warn] {sym} last quote failed: {e}", file=sys.stderr)
            if level is not None:
                out[key] = {"level": level, "quote_time": qtime, "source": src}
        return out or None
    except Exception as e:
        print(f"[warn] live benchmark fetch failed: {e}", file=sys.stderr)
        return None


def max_drawdown(dates, values):
    peak, peak_d = values[0], dates[0]
    mdd, mdd_peak, mdd_trough = 0.0, dates[0], dates[0]
    for d, v in zip(dates, values):
        if v > peak:
            peak, peak_d = v, d
        dd = v / peak - 1
        if dd < mdd:
            mdd, mdd_peak, mdd_trough = dd, peak_d, d
    return mdd * 100, mdd_peak, mdd_trough


def main():
    today = datetime.now(ET).date().isoformat()
    spx_all = load_spx_prices(today)
    cal_end = max(spx_all)

    def is_trading_day(d):
        # Beyond the calendar we have (feed lag), accept weekdays rather than drop today.
        if d <= cal_end:
            return d in spx_all
        return datetime.strptime(d, "%Y-%m-%d").weekday() < 5

    snaps = load_snapshots(is_trading_day)
    if len(snaps) < 10:
        sys.exit("not enough snapshots")
    done = [s for s in snaps if s["completed"]]
    provisional = snaps[-1] if not snaps[-1]["completed"] else None
    last = done[-1]
    spx = {d: v for d, v in spx_all.items() if d <= last["date"]}
    tr_map, rf_annual = load_yf(last["date"])
    rf_daily = (1 + rf_annual) ** (1 / 252) - 1 if rf_annual is not None else 0.0

    def bench_at(m, date):
        past = [d for d in m if d <= date]
        return m[max(past)] if past else None

    # --- matched daily observations (span == 1 SPX trading day) ---
    spx_days = sorted(spx.keys())
    port_r, spx_r = [], []
    for a, b in zip(done, done[1:]):
        span = [d for d in spx_days if a["date"] < d <= b["date"]]
        if len(span) == 1 and b["date"] in spx and a["date"] in spx:
            port_r.append(b["nlv"] / a["nlv"] - 1)
            spx_r.append(spx[b["date"]] / spx[a["date"]] - 1)
    n = len(port_r)
    mean_p = sum(port_r) / n
    var_p = sum((r - mean_p) ** 2 for r in port_r) / (n - 1)
    sd_p = math.sqrt(var_p)
    ann_vol = sd_p * math.sqrt(252) * 100
    excess = [r - rf_daily for r in port_r]
    down = [min(e, 0.0) for e in excess]
    dd_dev = math.sqrt(sum(e * e for e in down) / n)
    ann_dd = dd_dev * math.sqrt(252) * 100
    sharpe = sortino = None  # filled after the annualized return is known
    mean_s = sum(spx_r) / n
    var_s = sum((r - mean_s) ** 2 for r in spx_r) / (n - 1)
    cov = sum((p - mean_p) * (s - mean_s) for p, s in zip(port_r, spx_r)) / (n - 1)
    beta = cov / var_s if var_s > 0 else None
    corr = cov / (sd_p * math.sqrt(var_s)) if sd_p > 0 and var_s > 0 else None
    ups = [(p, s) for p, s in zip(port_r, spx_r) if s > 0]
    downs = [(p, s) for p, s in zip(port_r, spx_r) if s < 0]
    up_capture = (sum(p for p, _ in ups) / sum(s for _, s in ups) * 100) if ups else None
    down_capture = (sum(p for p, _ in downs) / sum(s for _, s in downs) * 100) if downs else None

    # --- cumulative / annualized ---
    start_nlv, end_nlv = done[0]["nlv"], last["nlv"]
    total_ret = end_nlv / start_nlv - 1
    d0 = datetime.strptime(done[0]["date"], "%Y-%m-%d")
    d1 = datetime.strptime(last["date"], "%Y-%m-%d")
    years = (d1 - d0).days / 365.25
    ann_ret = ((1 + total_ret) ** (1 / years) - 1) * 100 if years > 0 else None
    rf_pct = (rf_annual or 0.0) * 100
    if ann_ret is not None and ann_vol > 0:
        sharpe = (ann_ret - rf_pct) / ann_vol
    if ann_ret is not None and ann_dd > 0:
        sortino = (ann_ret - rf_pct) / ann_dd

    def bench_ret(m):
        s, e = bench_at(m, done[0]["date"]), bench_at(m, last["date"])
        return (e / s - 1) * 100 if s and e else None

    spx_ret = bench_ret(spx)
    tr_ret = bench_ret(tr_map) if tr_map else None

    dates = [s["date"] for s in done]
    nlvs = [s["nlv"] for s in done]
    mdd, mdd_peak, mdd_trough = max_drawdown(dates, nlvs)
    spx_series = [bench_at(spx, d) for d in dates]
    tr_series = [bench_at(tr_map, d) for d in dates] if tr_map else None

    # --- monthly table ---
    monthly = []
    by_month = {}
    for s in done:
        by_month.setdefault(s["date"][:7], []).append(s)
    prev_nlv, prev_date = start_nlv, done[0]["date"]
    for month in sorted(by_month):
        end = by_month[month][-1]
        row = {
            "month": month,
            "elendil": (end["nlv"] / prev_nlv - 1) * 100,
            "mtd": month == last["date"][:7],
        }
        for key, m in (("sp500_tr", tr_map), ("sp500", spx)):
            if m:
                s0, s1 = bench_at(m, prev_date), bench_at(m, end["date"])
                row[key] = (s1 / s0 - 1) * 100 if s0 and s1 else None
            else:
                row[key] = None
        bench = row["sp500_tr"] if row["sp500_tr"] is not None else row["sp500"]
        row["alpha_pp"] = row["elendil"] - bench if bench is not None else None
        monthly.append(row)
        prev_nlv, prev_date = end["nlv"], end["date"]

    # --- day-over-day: latest completed close vs prior completed close, benchmark over same span ---
    def session_row(a, b, with_dollars=False):
        span = [d for d in spx_days if a["date"] < d <= b["date"]]

        def bpct(m):
            s0, s1 = (bench_at(m, a["date"]), bench_at(m, b["date"])) if m else (None, None)
            return (s1 / s0 - 1) * 100 if s0 and s1 else None

        row = {
            "date": b["date"],
            "prev_date": a["date"],
            "sessions": len(span),
            "elendil_pct": (b["nlv"] / a["nlv"] - 1) * 100,
            "sp500_tr_pct": bpct(tr_map),
            "sp500_price_pct": bpct(spx),
        }
        bench = row["sp500_tr_pct"] if row["sp500_tr_pct"] is not None else row["sp500_price_pct"]
        row["excess_pp"] = row["elendil_pct"] - bench if bench is not None else None
        if with_dollars:
            row["nlv_change"] = b["nlv"] - a["nlv"]
        return row

    daily = session_row(done[-2], done[-1], with_dollars=True) if len(done) >= 2 else None
    recent_sessions = [session_row(a, b) for a, b in zip(done[-11:-1], done[-10:])][::-1]

    avg_net = sum(s["net_pct"] for s in done) / len(done)
    avg_gross = sum(s["gross_pct"] for s in done) / len(done)

    # --- trade stats ---
    trade_stats = None
    if LOTS_PATH.exists():
        lots = json.loads(LOTS_PATH.read_text())
        cl = lots.get("closed_lots") or []
        if cl:
            wins = [c["pl"] for c in cl if c["pl"] > 0]
            losses = [c["pl"] for c in cl if c["pl"] < 0]
            hold = []
            for c in cl:
                try:
                    hold.append((datetime.strptime(c["closed"], "%Y-%m-%d")
                                 - datetime.strptime(c["opened"], "%Y-%m-%d")).days)
                except Exception:
                    pass
            trade_stats = {
                "closed_lots": len(cl),
                "wins": len(wins),
                "losses": len(losses),
                "win_rate_pct": len(wins) / len(cl) * 100,
                "avg_win": sum(wins) / len(wins) if wins else None,
                "avg_loss": sum(losses) / len(losses) if losses else None,
                "profit_factor": (sum(wins) / abs(sum(losses))) if losses else None,
                "total_realized": lots.get("total_realized"),
                "avg_holding_days": sum(hold) / len(hold) if hold else None,
            }

    # --- provisional (intraday) since-inception read: 10am NLV vs the matched-minute index level.
    # Never feeds the risk statistics; shown on the page only while the latest snapshot is intraday.
    provisional_block = None
    if provisional:
        provisional_block = {
            "date": provisional["date"],
            "fetched_at": provisional["fetched_at"],
            "nlv": provisional["nlv"],
            "prev_close_date": last["date"],
            "change_vs_close": provisional["nlv"] - last["nlv"],
            "pct_vs_close": (provisional["nlv"] / last["nlv"] - 1) * 100,
            "returns": None,
        }
        live = live_bench(provisional["fetched_at"])
        if live:
            p_ret = (provisional["nlv"] / start_nlv - 1) * 100
            tr0 = bench_at(tr_map, done[0]["date"]) if tr_map else None
            tr_last = bench_at(tr_map, last["date"]) if tr_map else None
            px0 = bench_at(spx_all, done[0]["date"])
            px_last = bench_at(spx_all, last["date"])
            tr_live = live.get("tr", {}).get("level")
            px_live = live.get("price", {}).get("level")
            tr_si = (tr_live / tr0 - 1) * 100 if tr_live and tr0 else None
            px_si = (px_live / px0 - 1) * 100 if px_live and px0 else None
            tr_sess = (tr_live / tr_last - 1) * 100 if tr_live and tr_last else None
            px_sess = (px_live / px_last - 1) * 100 if px_live and px_last else None
            provisional_block["returns"] = {
                "since_inception_pct": p_ret,
                "sp500_tr_pct": tr_si,
                "sp500_price_pct": px_si,
                "excess_vs_tr_pp": (p_ret - tr_si) if tr_si is not None else None,
                "excess_vs_price_pp": (p_ret - px_si) if px_si is not None else None,
                "session_sp500_tr_pct": tr_sess,
                "session_sp500_price_pct": px_sess,
                "session_excess_pp": (provisional_block["pct_vs_close"] - tr_sess) if tr_sess is not None else None,
                "bench_quote_time": (live.get("tr") or live.get("price") or {}).get("quote_time"),
                "bench_source": (live.get("tr") or live.get("price") or {}).get("source"),
            }

    out = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "inception_date": done[0]["date"],
        "as_of": last["date"],
        "provisional": provisional_block,
        "trading_days": len(done),
        "returns": {
            "since_inception_pct": total_ret * 100,
            "annualized_pct": ann_ret,
            "sp500_price_pct": spx_ret,
            "sp500_tr_pct": tr_ret,
            "excess_vs_tr_pp": (total_ret * 100 - tr_ret) if tr_ret is not None else None,
            "excess_vs_price_pp": (total_ret * 100 - spx_ret) if spx_ret is not None else None,
        },
        "risk": {
            "ann_vol_pct": ann_vol,
            "sharpe": sharpe,
            "sortino": sortino,
            "max_drawdown_pct": mdd,
            "mdd_peak_date": mdd_peak,
            "mdd_trough_date": mdd_trough,
            "beta": beta,
            "correlation": corr,
            "up_capture_pct": up_capture,
            "down_capture_pct": down_capture,
            "n_obs": n,
            "ann_downside_dev_pct": ann_dd,
            "rf_annual_pct": rf_annual * 100 if rf_annual is not None else None,
        },
        "exposure": {
            "avg_net_pct": avg_net,
            "avg_gross_pct": avg_gross,
            "current_net_pct": last["net_pct"],
            "current_gross_pct": last["gross_pct"],
            "return_on_avg_net_deployed_pct": (total_ret * 100) / (avg_net / 100) if avg_net > 0 else None,
        },
        "daily": daily,
        "recent_sessions": recent_sessions,
        "monthly": monthly,
        "trade_stats": trade_stats,
        "series": {
            "dates": dates,
            "nlv": [round(v, 2) for v in nlvs],
            "elendil_idx": [round(v / start_nlv * 100, 3) for v in nlvs],
            "sp500_idx": [round(v / spx_series[0] * 100, 3) if v else None for v in spx_series],
            "sp500_tr_idx": [round(v / tr_series[0] * 100, 3) if v else None for v in tr_series] if tr_series else None,
            "net_pct": [round(s["net_pct"], 2) for s in done],
            "gross_pct": [round(s["gross_pct"], 2) for s in done],
        },
    }

    def clean(o):
        if isinstance(o, dict):
            return {k: clean(v) for k, v in o.items()}
        if isinstance(o, list):
            return [clean(v) for v in o]
        if isinstance(o, float):
            return round(o, 4)
        return o

    OUT_PATH.write_text(json.dumps(clean(out), indent=1))
    print(f"wrote {OUT_PATH}")
    r, k = out["returns"], out["risk"]
    print(f"since inception {r['since_inception_pct']:.2f}% vs SPX {r['sp500_price_pct']:.2f}% / TR {r['sp500_tr_pct'] if r['sp500_tr_pct'] is None else round(r['sp500_tr_pct'],2)}")
    print(f"vol {k['ann_vol_pct']:.1f}% sharpe {k['sharpe']:.2f} sortino {k['sortino']:.2f} mdd {k['max_drawdown_pct']:.2f}% beta {k['beta']:.2f} n={k['n_obs']}")
    print(f"exposure net avg {avg_net:.1f}% gross avg {avg_gross:.1f}% | monthly rows {len(monthly)}")
    if provisional_block and provisional_block.get("returns"):
        pr = provisional_block["returns"]
        print(f"provisional intraday {provisional_block['date']} @ {pr['bench_quote_time']}: since inception "
              f"{pr['since_inception_pct']:.2f}% vs TR {pr['sp500_tr_pct'] if pr['sp500_tr_pct'] is None else round(pr['sp500_tr_pct'],2)} "
              f"(excess {pr['excess_vs_tr_pp'] if pr['excess_vs_tr_pp'] is None else round(pr['excess_vs_tr_pp'],2)} pp) [{pr['bench_source']}]")
    if daily:
        print(f"latest session {daily['prev_date']} -> {daily['date']}: Elendil {daily['elendil_pct']:+.2f}% "
              f"vs TR {daily['sp500_tr_pct'] if daily['sp500_tr_pct'] is None else round(daily['sp500_tr_pct'], 2)} "
              f"(excess {daily['excess_pp'] if daily['excess_pp'] is None else round(daily['excess_pp'], 2)} pp)")


if __name__ == "__main__":
    main()
