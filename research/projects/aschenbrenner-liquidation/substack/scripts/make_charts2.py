"""Chart 3: CORZ volume profile + levels. Chart 4: methodology stack."""
import json
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

ROOT = "/home/workspace/clarion/projects/aschenbrenner-liquidation"
OUT = f"{ROOT}/substack/assets"
BG, SURFACE, INK, INK2, INK3, GRID = "#F7F7F4", "#EFEEEA", "#1F2023", "#6C6A64", "#9A958C", "#E4E3DE"
GREEN, RED, AMBER, BLUE = "#1E6B45", "#9B2C2C", "#8A6D1C", "#2B5A78"
plt.rcParams.update({
    "figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG,
    "font.family": "DejaVu Sans", "text.color": INK, "axes.edgecolor": GRID,
    "axes.labelcolor": INK2, "xtick.color": INK2, "ytick.color": INK2, "font.size": 11,
})

# ---- Chart 3: CORZ volume profile ----------------------------------------
vp = json.load(open(f"{ROOT}/longbook/raw/CORZ_volume_profile_1y.json"))
lv = json.load(open(f"{ROOT}/longbook/raw/trade_levels_20260730.json"))["CORZ"]

prices = [b["price"] for b in vp["profile"]]
vols = [b["volume"] / 1e6 for b in vp["profile"]]

fig, ax = plt.subplots(figsize=(9.6, 7.2), dpi=200)
ax.barh(prices, vols, height=vp["bin_width"] * 0.88, color="#C9C6BE", alpha=0.9, zorder=2)
# value area shading
ax.axhspan(vp["val"], vp["vah"], color="#DDD9CF", alpha=0.45, zorder=1)
# POC
poc_vol = max(vols)
ax.barh([vp["poc"]], [vols[prices.index(min(prices, key=lambda p: abs(p - vp["poc"])))]],
        height=vp["bin_width"] * 0.88, color=INK2, zorder=3)

def hline(y, color, label, xfrac=1.0, lw=1.6, ls="-"):
    ax.axhline(y, color=color, lw=lw, ls=ls, zorder=4)
    ax.text(max(vols) * 1.02, y, label, va="center", fontsize=9.5, color=color, fontweight="bold")

# entry zones
ax.axhspan(21.77, 22.10, color=GREEN, alpha=0.28, zorder=3)
ax.text(max(vols) * 1.02, 21.55, "Entry tier 1  21.77–22.10", va="center", fontsize=9.5, color=GREEN, fontweight="bold")
ax.axhspan(19.70, 20.65, color=GREEN, alpha=0.16, zorder=3)
ax.text(max(vols) * 1.02, 20.18, "Entry tier 2  19.70–20.65", va="center", fontsize=9.5, color=GREEN)
hline(lv["recommended_stop"], RED, f"Hard stop  {lv['recommended_stop']:.2f}", ls="--")
hline(lv["T1_atr"], BLUE, f"Target 1  {lv['T1_atr']:.2f}")
hline(lv["T2_atr"], BLUE, f"Target 2  {lv['T2_atr']:.2f}–30.46")
ax.axhline(lv["close"], color=INK, lw=1.2, zorder=4)
ax.text(max(vols) * 1.02, lv["close"] + 0.45, f"7/30 price  {lv['close']:.2f}", va="center", fontsize=9.5, color=INK, fontweight="bold")
ax.text(max(vols) * 0.985, vp["poc"], f"POC {vp['poc']:.2f} — the year's heaviest shelf",
        va="center", ha="right", fontsize=9, color=INK2, style="italic")

ax.set_title("CORZ — one year of volume by price, and where the levels come from",
             fontsize=14.5, fontweight="bold", loc="left", pad=14, color=INK)
ax.text(0, 1.015, "50-bin volume profile, Jul 2025–Jul 2026 · shaded band = value area (VAL 13.49 – VAH 20.63) · levels set 7/30 intraday",
        transform=ax.transAxes, fontsize=9, color=INK2)
ax.set_xlabel("Volume traded at price (millions of shares)")
ax.set_ylabel("Price ($)")
ax.set_xlim(0, max(vols) * 1.55)
ax.set_ylim(12, 31.5)
for spine in ["top", "right"]:
    ax.spines[spine].set_visible(False)
fig.text(0.99, 0.01, "Source: split-adjusted daily OHLCV, 50-bin profile · single-stock-strat-v2 levels · Elendil Labs",
         ha="right", fontsize=8, color=INK3)
plt.tight_layout()
plt.savefig(f"{OUT}/chart-corz-volume-profile.png", bbox_inches="tight")
plt.close()

# ---- Chart 4: methodology stack ------------------------------------------
fig, ax = plt.subplots(figsize=(9.6, 6.0), dpi=200)
ax.set_xlim(0, 10)
ax.set_ylim(0, 10)
ax.axis("off")

tools = [
    ("SEC filings engine", "10-Ks, 10-Qs, 8-Ks pulled from EDGAR, indexed,\nevery figure cited to an accession number", "#2B5A78"),
    ("Brokerage market data", "live quotes · 1 yr split-adjusted daily OHLCV ·\nfundamentals for every name", "#1E6B45"),
    ("Levels engine", "volume profiles, ATR, swing structure →\nentry tiers, stops, targets", "#8A6D1C"),
    ("Fed intelligence", "policy regime read · FRED series ·\nFOMC calendar (the September risk)", "#9B2C2C"),
    ("Web verification", "WSJ, CNBC, press releases, transcripts —\nevent reporting checked in real time", "#6C6A64"),
]
y = 8.75
for name, desc, color in tools:
    box = FancyBboxPatch((0.3, y - 1.25), 4.6, 1.42, boxstyle="round,pad=0.06,rounding_size=0.08",
                         fc="#FFFFFF", ec=color, lw=1.6)
    ax.add_patch(box)
    ax.text(0.55, y - 0.08, name, fontsize=11.5, fontweight="bold", color=color, va="top")
    ax.text(0.55, y - 0.52, desc, fontsize=8.2, color=INK2, va="top", linespacing=1.35)
    ax.annotate("", xy=(6.35, 5.1), xytext=(4.95, y - 0.5),
                arrowprops=dict(arrowstyle="-", color=INK3, lw=1.0, alpha=0.7,
                                connectionstyle="arc3,rad=-0.12"))
    y -= 1.78

box = FancyBboxPatch((6.4, 3.6), 3.2, 2.9, boxstyle="round,pad=0.06,rounding_size=0.1",
                     fc=INK, ec=INK, lw=1.5)
ax.add_patch(box)
ax.text(8.0, 5.9, "AI research agent", fontsize=12, fontweight="bold", color=BG, ha="center", va="top")
ax.text(8.0, 5.45, "(Model Context Protocol)", fontsize=8.5, color="#C2C0B9", ha="center", va="top")
ax.text(8.0, 4.85, "12 briefs · both books\nranked verdicts · trade levels\n+ a live public research site", fontsize=9, color=BG,
        ha="center", va="top", linespacing=1.6)
ax.text(5.0, 9.65, "How the research was produced — one person, one day, five tool systems",
        fontsize=13.5, fontweight="bold", color=INK, ha="center")
ax.text(8.0, 3.2, "every claim traceable to a\nprimary source in the data room", fontsize=8.2, color=INK2,
        ha="center", va="top", style="italic", linespacing=1.5)
fig.text(0.99, 0.02, "Elendil Labs", ha="right", fontsize=8, color=INK3)
plt.savefig(f"{OUT}/chart-methodology-stack.png", bbox_inches="tight")
plt.close()
print("done")
