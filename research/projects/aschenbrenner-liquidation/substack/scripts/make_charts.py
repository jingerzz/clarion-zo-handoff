"""Substack visuals for the SA unwind post. All data from project raw files."""
import csv, json, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm

ROOT = "/home/workspace/clarion/projects/aschenbrenner-liquidation"
OUT = f"{ROOT}/substack/assets"
os.makedirs(OUT, exist_ok=True)

BG, SURFACE, INK, INK2, INK3, GRID = "#F7F7F4", "#EFEEEA", "#1F2023", "#6C6A64", "#9A958C", "#E4E3DE"
GREEN, RED, AMBER, BLUE = "#1E6B45", "#9B2C2C", "#8A6D1C", "#2B5A78"

plt.rcParams.update({
    "figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG,
    "font.family": "DejaVu Sans", "text.color": INK, "axes.edgecolor": GRID,
    "axes.labelcolor": INK2, "xtick.color": INK2, "ytick.color": INK2,
    "axes.grid": False, "font.size": 11,
})

def close_729(book, tk):
    path = f"{ROOT}/{book}/raw/{tk}_daily_1y_20250730-20260729.csv"
    with open(path) as f:
        rows = list(csv.DictReader(f))
    last = rows[-1]
    assert last["date"].startswith("2026-07-29"), (tk, last["date"])
    return float(last["close"])

snap_l = json.load(open(f"{ROOT}/longbook/raw/intraday_snapshot_20260730.json"))["bars"]
snap_s = json.load(open(f"{ROOT}/shortbook/raw/intraday_snapshot_20260730.json"))["bars"]

moves = []
for tk in ["CORZ", "BE", "IREN", "CRWV", "APLD", "SNDK"]:
    c = close_729("longbook", tk)
    moves.append((tk, "long", (snap_l[tk]["last"] / c - 1) * 100))
for tk in ["AMD", "ORCL", "SMH", "AVGO", "NVDA", "ADBE"]:
    c = close_729("shortbook", tk)
    moves.append((tk, "short", (snap_s[tk]["last"] / c - 1) * 100))
print("7/30 moves vs 7/29 close:")
for tk, side, m in moves:
    print(f"  {tk:5s} {side:5s} {m:+.1f}%")

# ---- Chart 1: one day, two directions -------------------------------------
moves_sorted = sorted(moves, key=lambda x: x[2])
fig, ax = plt.subplots(figsize=(9.6, 6.4), dpi=200)
names = [m[0] for m in moves_sorted]
vals = [m[2] for m in moves_sorted]
colors = []
for tk, side, v in moves_sorted:
    if side == "long":
        colors.append(GREEN)
    else:
        colors.append(RED if v >= 0 else "#C4956A")
colors = [GREEN if s == "long" else RED for _, s, _ in moves_sorted]
bars = ax.barh(names, vals, color=colors, height=0.62, alpha=0.92)
for bar, (tk, side, v) in zip(bars, moves_sorted):
    x = v + (0.5 if v >= 0 else -0.5)
    ax.text(x, bar.get_y() + bar.get_height() / 2, f"{v:+.1f}%",
            va="center", ha="left" if v >= 0 else "right",
            fontsize=10.5, color=INK, fontweight="bold")
ax.axvline(0, color=INK3, lw=0.8)
ax.set_xlim(min(vals) - 6, max(vals) + 7)
ax.set_title("July 30, 2026 — the day the forced seller disappeared",
             fontsize=15, fontweight="bold", loc="left", pad=16, color=INK)
ax.text(0, 1.015, "Intraday move vs. July 29 close · green = fund's longs (Citadel distributing) · red = fund's shorts (Citadel covering)",
        transform=ax.transAxes, fontsize=9.5, color=INK2)
for spine in ["top", "right", "left"]:
    ax.spines[spine].set_visible(False)
ax.tick_params(axis="y", length=0, labelsize=11.5)
ax.set_xlabel("Intraday move, % (snapshot ~12:41 ET longs / ~13:46 ET shorts)")
fig.text(0.99, 0.01, "Source: Robinhood market data · Elendil Labs", ha="right", fontsize=8, color=INK3)
plt.tight_layout()
plt.savefig(f"{OUT}/chart-one-day-two-directions.png", bbox_inches="tight")
plt.close()

# ---- Chart 2: what the rout did (peak -> 7/29 trough area) ----------------
def peak_trough(book, tk):
    path = f"{ROOT}/{book}/raw/{tk}_daily_1y_20250730-20260729.csv"
    with open(path) as f:
        rows = list(csv.DictReader(f))
    rows = [r for r in rows if r["date"] >= "2026-06-01"]
    peak = max(float(r["high"]) for r in rows)
    trough = min(float(r["low"]) for r in rows)
    return peak, trough, (trough / peak - 1) * 100

dd = []
for tk in ["CORZ", "BE", "IREN", "CRWV", "APLD", "SNDK"]:
    p, tr, d = peak_trough("longbook", tk)
    dd.append((tk, d))
    print(f"  {tk}: peak {p:.2f} trough {tr:.2f} dd {d:.1f}%")
dd_sorted = sorted(dd, key=lambda x: x[1])
fig, ax = plt.subplots(figsize=(9.6, 5.6), dpi=200)
names = [x[0] for x in dd_sorted]
vals = [x[1] for x in dd_sorted]
bars = ax.barh(names, vals, color=RED, height=0.6, alpha=0.9)
for bar, (tk, v) in zip(bars, dd_sorted):
    ax.text(v - 0.8, bar.get_y() + bar.get_height() / 2, f"{v:.0f}%",
            va="center", ha="right", fontsize=10.5, color=INK, fontweight="bold")
ax.axvline(0, color=INK3, lw=0.8)
ax.set_xlim(min(vals) - 9, 4)
ax.set_title("What five weeks of forced selling did to the long book",
             fontsize=15, fontweight="bold", loc="left", pad=16, color=INK)
ax.text(0, 1.02, "Peak-to-trough decline, June highs → July 29–30 lows (daily bars)",
        transform=ax.transAxes, fontsize=9.5, color=INK2)
for spine in ["top", "right", "left"]:
    ax.spines[spine].set_visible(False)
ax.tick_params(axis="y", length=0, labelsize=11.5)
ax.set_xlabel("Decline from June peak, %")
fig.text(0.99, 0.01, "Source: split-adjusted daily OHLCV · Elendil Labs", ha="right", fontsize=8, color=INK3)
plt.tight_layout()
plt.savefig(f"{OUT}/chart-forced-selling-drawdowns.png", bbox_inches="tight")
plt.close()

# ---- Chart 3: CORZ volume profile with trade levels -----------------------
vp = json.load(open(f"{ROOT}/longbook/raw/CORZ_volume_profile_1y.json"))
levels = json.load(open(f"{ROOT}/longbook/raw/trade_levels_20260730.json"))
print("VP keys:", list(vp.keys()))
print("levels keys:", list(levels.keys())[:8])
