import io, sys, requests, pandas as pd, yfinance as yf

W = "/home/.z/workspaces/con_BZBJrDmqd85DmpFp"

# 1. Shiller CAPE history
urls = [
    "http://www.econ.yale.edu/~shiller/data/ie_data.xls",
    "https://img1.wsimg.com/blobby/go/e5e77e0b-59d1-44d9-ab25-4763ac982e53/downloads/ie_data.xls",
]
cape = None
for u in urls:
    try:
        r = requests.get(u, timeout=60, headers={"User-Agent": "Mozilla/5.0"})
        r.raise_for_status()
        df = pd.read_excel(io.BytesIO(r.content), sheet_name="Data", skiprows=7)
        df = df.rename(columns={df.columns[0]: "date_frac"})
        capecol = [c for c in df.columns if "CAPE" in str(c).upper()]
        df = df[["date_frac", capecol[0]]].dropna()
        df.columns = ["date_frac", "cape"]
        df["date_frac"] = df["date_frac"].astype(str)
        df["year"] = df["date_frac"].str.split(".").str[0].astype(int)
        df["month"] = df["date_frac"].str.split(".").str[1].str.ljust(2, "0").astype(int)
        df = df[(df.month >= 1) & (df.month <= 12)]
        df["date"] = pd.to_datetime(dict(year=df.year, month=df.month, day=1))
        cape = df[["date", "cape"]]
        cape.to_csv(f"{W}/cape_history.csv", index=False)
        print(f"CAPE OK from {u}: {len(cape)} rows, {cape.date.min():%Y-%m} to {cape.date.max():%Y-%m}, last={cape.cape.iloc[-1]:.2f}")
        break
    except Exception as e:
        print(f"CAPE fail {u}: {e}", file=sys.stderr)

# 2. S&P 500 daily since 1950
spx = yf.download("^GSPC", start="1950-01-01", auto_adjust=False, progress=False)
spx = spx["Close"] if not isinstance(spx.columns, pd.MultiIndex) else spx["Close"]["^GSPC"]
spx.to_csv(f"{W}/gspc_daily.csv")
print(f"GSPC OK: {len(spx)} rows, last {spx.index[-1]:%Y-%m-%d} = {float(spx.iloc[-1]):.2f}")

# 3. META / MSFT daily Apr 1 - today
mm = yf.download(["META", "MSFT"], start="2026-04-01", auto_adjust=False, progress=False)["Close"]
mm.to_csv(f"{W}/meta_msft_daily.csv")
print(f"META/MSFT OK: {len(mm)} rows, last {mm.index[-1]:%Y-%m-%d} META={float(mm['META'].iloc[-1]):.2f} MSFT={float(mm['MSFT'].iloc[-1]):.2f}")
