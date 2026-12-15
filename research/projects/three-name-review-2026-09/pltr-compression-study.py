"""Multiple-compression base-rate study for the PLTR short.
Cohort: large-cap software names that traded >40x TTM P/S in 2020-2021.
Revenue + shares from SEC XBRL companyfacts (authoritative), prices from yfinance.
"""
import json, time, datetime as dt
import requests
import pandas as pd
import yfinance as yf

UA = {"User-Agent": "the operator <OPERATOR_EMAIL>"}
CIKS = {
    "SNOW": "0001640147",
    "ZM": "0001585521",
    "NET": "0001477333",
    "DDOG": "0001561550",
    "U": "0001810806",
    "FSLY": "0001517413",
}
REV_TAGS = ["RevenueFromContractWithCustomerExcludingAssessedTax", "Revenues"]

def quarterly_revenue(cik):
    url = f"https://data.sec.gov/api/xbrl/companyfacts/CIK{cik}.json"
    r = requests.get(url, headers=UA, timeout=60)
    r.raise_for_status()
    facts = r.json()["facts"]["us-gaap"]
    rows = {}
    for tag in REV_TAGS:
        if tag not in facts:
            continue
        for unit in facts[tag]["units"].values():
            for it in unit:
                if not it.get("start") or not it.get("end"):
                    continue
                start = dt.date.fromisoformat(it["start"])
                end = dt.date.fromisoformat(it["end"])
                days = (end - start).days
                if 80 <= days <= 100:  # quarterly period
                    rows.setdefault(end, it["val"])
        if rows:
            break
    s = pd.Series(rows).sort_index()
    s.index = pd.to_datetime(s.index)
    return s

def study(ticker):
    cik = CIKS[ticker]
    rev = quarterly_revenue(cik)
    ttm = rev.rolling(4).sum().dropna()
    tk = yf.Ticker(ticker)
    px = tk.history(start="2019-06-01", auto_adjust=False)["Close"]
    px.index = px.index.tz_localize(None)
    shares = tk.get_shares_full(start="2019-06-01")
    if shares is not None:
        shares.index = shares.index.tz_localize(None)
        shares = shares[~shares.index.duplicated(keep="last")]
        sh = shares.reindex(px.index, method="ffill").bfill()
    else:
        sh = pd.Series(tk.info.get("sharesOutstanding"), index=px.index)
    ttm_daily = ttm.reindex(px.index, method="ffill")
    ps = (px * sh) / ttm_daily
    ps = ps.dropna()
    out = {"ticker": ticker}
    peak_date = ps.idxmax()
    out["peak_ps"] = round(float(ps.max()), 1)
    out["peak_date"] = str(peak_date.date())
    above40 = ps[ps > 40]
    out["first_above40"] = str(above40.index[0].date()) if len(above40) else None
    for label, anchor in [("peak", peak_date)] + ([("cross40", above40.index[0])] if len(above40) else []):
        p0 = px.loc[anchor]
        for months in (6, 12, 24):
            target = anchor + pd.DateOffset(months=months)
            fut = px[px.index >= target]
            out[f"{label}_fwd{months}m"] = round(float(fut.iloc[0] / p0 - 1) * 100, 1) if len(fut) else None
        # revenue growth over the 12m after anchor (execution check)
        t0 = ttm[ttm.index <= anchor]
        t1 = ttm[ttm.index <= anchor + pd.DateOffset(months=12)]
        if len(t0) and len(t1) and t1.iloc[-1] != t0.iloc[-1]:
            out[f"{label}_ttmrev_growth_next12m"] = round(float(t1.iloc[-1] / t0.iloc[-1] - 1) * 100, 1)
    trough_after = px[px.index >= peak_date]
    out["maxdd_from_peak"] = round(float(trough_after.min() / px.loc[peak_date] - 1) * 100, 1)
    out["ps_now"] = round(float(ps.iloc[-1]), 1)
    return out

results = []
for tkr in CIKS:
    try:
        results.append(study(tkr))
        print(json.dumps(results[-1]))
    except Exception as e:
        print(f"{tkr}: FAILED {type(e).__name__}: {e}")
    time.sleep(0.5)

df = pd.DataFrame(results)
df.to_csv("/home/.z/workspaces/con_jhIcj5BYpnQYEK3g/compression_results.csv", index=False)
print("\nSaved compression_results.csv")
