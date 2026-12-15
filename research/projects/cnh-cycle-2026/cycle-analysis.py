import yfinance as yf, pandas as pd, numpy as np, json, warnings
warnings.filterwarnings("ignore")
pd.set_option("display.width", 200)

out = {}

# ---------- FX ----------
fx = yf.download(["CNH=X","CNY=X","EURUSD=X","JPY=X","DX-Y.NYB"], start="2016-01-01", auto_adjust=True, progress=False)["Close"]
fx = fx.rename(columns={"CNH=X":"USDCNH","CNY=X":"USDCNY","EURUSD=X":"EURUSD","JPY=X":"USDJPY","DX-Y.NYB":"DXY"})
fx["EURCNY"] = fx["EURUSD"]*fx["USDCNY"]
fx["CNYJPY"] = fx["USDJPY"]/fx["USDCNY"]
print("=== FX latest ===", fx.index[-1].date())
for c in ["USDCNH","USDCNY","EURCNY","CNYJPY","DXY"]:
    s = fx[c].dropna()
    if len(s) < 260:
        print(f"{c}: insufficient data ({len(s)} rows)"); continue
    print(f"{c}: {s.iloc[-1]:.4f} on {s.index[-1].date()} | 3m ago {s.iloc[-63]:.4f} | 12m ago {s.iloc[-252]:.4f} | 12m chg {(s.iloc[-1]/s.iloc[-252]-1)*100:+.2f}%")

cny = fx["USDCNY"].dropna()
print("\nUSDCNY milestones:")
for d in ["2025-01-02","2025-04-01","2025-06-02","2025-08-01","2025-10-01","2026-01-02","2026-03-02","2026-05-01","2026-07-01"]:
    try:
        v = cny.loc[:d].iloc[-1]; print(f"  {d}: {v:.4f}")
    except Exception as e: print("  ", d, e)
print(f"  2025 peak (max since 2024-06): {cny.loc['2024-06-01':].max():.4f} on {cny.loc['2024-06-01':].idxmax().date()}")
print(f"  latest: {cny.iloc[-1]:.4f} on {cny.index[-1].date()}")

# ---------- cycle detection on USDCNY since 2016 ----------
# swing detection: reversal threshold 2.5%
s = cny.copy()
piv = [(s.index[0], s.iloc[0])]
direction = 0
ext_i, ext_v = s.index[0], s.iloc[0]
TH = 0.025
for t, v in s.items():
    if direction >= 0 and v > ext_v: ext_i, ext_v = t, v
    if direction <= 0 and v < ext_v and direction < 0: ext_i, ext_v = t, v
    if direction == 0:
        if v >= ext_v*(1+TH): direction = 1; piv=[(s.index[0], s.iloc[0])]; ext_i,ext_v=t,v
        elif v <= ext_v*(1-TH): direction = -1; piv=[(s.index[0], s.iloc[0])]; ext_i,ext_v=t,v
    elif direction == 1:
        if v > ext_v: ext_i, ext_v = t, v
        elif v <= ext_v*(1-TH):
            piv.append((ext_i, ext_v)); direction=-1; ext_i,ext_v=t,v
    else:
        if v < ext_v: ext_i, ext_v = t, v
        elif v >= ext_v*(1+TH):
            piv.append((ext_i, ext_v)); direction=1; ext_i,ext_v=t,v
piv.append((ext_i, ext_v))

def dl(t):
    d = yf.download(t, start="2016-01-01", auto_adjust=True, progress=False)["Close"]
    s = d.squeeze()
    return s if hasattr(s, "iloc") and len(s) > 100 else None
csi = dl("000300.SS"); csi_src = "000300.SS"
if csi is None:
    csi = dl("510300.SS"); csi_src = "510300.SS ETF proxy"
hsi = dl("^HSI")
mchi = dl("MCHI")
print("CSI300 source:", csi_src)

print("\n=== CNY appreciation cycles (USDCNY peak->trough, >=2.5% swings) ===")
print(f"{'start':>12} {'end':>12} {'from':>7} {'to':>7} {'CNYchg%':>8} {'mo':>4} {'CSI300%':>8} {'HSI%':>8} {'MCHI%':>8}")
for (t0,v0),(t1,v1) in zip(piv[:-1],piv[1:]):
    if v1 < v0:  # USDCNY falling = CNY appreciating
        chg = (v0/v1-1)*100
        months = (t1-t0).days/30.4
        def ret(series):
            try:
                a = series.loc[:t0].iloc[-1]; b = series.loc[:t1].iloc[-1]
                return (b/a-1)*100
            except: return np.nan
        print(f"{t0.date()} {t1.date()} {v0:7.3f} {v1:7.3f} {chg:8.2f} {months:4.1f} {ret(csi):8.2f} {ret(hsi):8.2f} {ret(mchi):8.2f}")

print("\n=== Index levels ===")
for name, ser in [("CSI300",csi),("HSI",hsi),("MCHI",mchi)]:
    if ser is None:
        print(f"{name}: download failed"); continue
    print(f"{name}: {ser.iloc[-1]:.1f} ({ser.index[-1].date()}) | 12m {(ser.iloc[-1]/ser.iloc[-252]-1)*100:+.1f}% | YTD {(ser.iloc[-1]/ser.loc[:'2026-01-01'].iloc[-1]-1)*100:+.1f}% | 2025 {(ser.loc[:'2026-01-01'].iloc[-1]/ser.loc[:'2025-01-01'].iloc[-1]-1)*100:+.1f}%")

# ---------- tickers ----------
tickers = ["MCHI","ASHR","FXI","KWEB","CQQQ","BABA","PDD","TCEHY","JD","BIDU",
           "TCOM","FUTU","YUMC","HTHT","NTES","BEKE","ZTO","LI","BILI","VIPS","EWH"]
px = yf.download(tickers, start="2024-08-01", auto_adjust=True, progress=False)["Close"]
print("\n=== US-listed names ===")
rows=[]
for t in tickers:
    try:
        tk = yf.Ticker(t); info = tk.info
        s2 = px[t].dropna()
        r12 = (s2.iloc[-1]/s2.iloc[-252]-1)*100 if len(s2)>252 else np.nan
        ytd = (s2.iloc[-1]/s2.loc[:'2026-01-01'].iloc[-1]-1)*100
        rows.append(dict(tkr=t, px=round(float(s2.iloc[-1]),2), r12m=round(float(r12),1), ytd=round(float(ytd),1),
            mcap=info.get("marketCap"), trailPE=info.get("trailingPE"), fwdPE=info.get("forwardPE"),
            pb=info.get("priceToBook"), lo52=info.get("fiftyTwoWeekLow"), hi52=info.get("fiftyTwoWeekHigh"),
            advol=info.get("averageVolume")))
    except Exception as e:
        rows.append(dict(tkr=t, err=str(e)[:60]))
df = pd.DataFrame(rows)
print(df.to_string(index=False))
df.to_json("/home/.z/workspaces/con_JEwN6Hx29vJIXCnt/names.json", orient="records")

# CSI300 12m for relative
csi12 = (csi.iloc[-1]/csi.iloc[-252]-1)*100
print(f"\nCSI300 12m for relative-return baseline: {csi12:+.1f}%")
