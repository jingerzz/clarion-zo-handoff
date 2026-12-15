import pandas as pd, numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

W = "/home/.z/workspaces/con_BZBJrDmqd85DmpFp"
for f in ["Cormorant-SemiBold.ttf", "Cormorant-Medium.ttf", "Cormorant-Italic.ttf", "SourceSerif4-Regular.ttf", "SourceSerif4-SemiBold.ttf"]:
    fm.fontManager.addfont(f"{W}/fonts/{f}")
CORM, SERIF = "Cormorant", "Source Serif 4"

PAPER, INK = "#F4F2EC", "#1F2023"
MUTED = "#7d7a72"
RED = "#9E3B32"
BLUE = "#2E4A62"
GOLD = "#A97E2F"
GRID = "#dcd8cd"

plt.rcParams.update({
    "figure.facecolor": PAPER, "axes.facecolor": PAPER,
    "axes.edgecolor": MUTED, "axes.labelcolor": INK,
    "xtick.color": INK, "ytick.color": INK,
    "font.family": SERIF, "text.color": INK,
    "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.7,
    "axes.spines.top": False, "axes.spines.right": False,
})

def title(ax, main, sub, x=0.0):
    ax.text(x, 1.14, main, transform=ax.transAxes, fontfamily=CORM, fontsize=26,
            fontweight=600, va="bottom")
    ax.text(x, 1.06, sub, transform=ax.transAxes, fontsize=11.5, color=MUTED, va="bottom")

def source(fig, text):
    fig.text(0.01, 0.012, text, fontsize=8.5, color=MUTED)
    fig.text(0.99, 0.012, "ELENDIL", fontsize=9, color=MUTED, ha="right",
             fontfamily=CORM, fontweight=600)

# ---------- 1. CAPE ----------
cape = pd.read_csv(f"{W}/cape_full.csv", parse_dates=["date"])
cur = cape.cape.iloc[-1]
peak1929 = cape[(cape.date >= "1928-01-01") & (cape.date <= "1932-01-01")].cape.max()
peak1999 = cape[(cape.date >= "1998-01-01") & (cape.date <= "2001-01-01")].cape.max()
peak2021 = cape[(cape.date >= "2021-01-01") & (cape.date <= "2022-06-01")].cape.max()
mean_all = cape.cape.mean()
rank = (cape.cape >= cur).sum()
print(f"current={cur:.1f} 1929={peak1929:.1f} 1999={peak1999:.1f} 2021={peak2021:.1f} mean={mean_all:.1f}")
print(f"months in history >= current: {rank} of {len(cape)}")

fig, ax = plt.subplots(figsize=(12, 6.4))
ax.plot(cape.date, cape.cape, color=INK, lw=1.3)
ax.axhline(mean_all, color=MUTED, lw=1, ls=(0, (4, 3)))
ax.text(pd.Timestamp("1884-01-01"), mean_all + 0.9, f"145-yr average  {mean_all:.0f}", fontsize=10, color=MUTED, va="bottom")

def mark(year_month, val, label, dy, color=RED, dx=0):
    d = pd.Timestamp(year_month)
    ax.scatter([d], [val], s=42, color=color, zorder=5)
    ax.annotate(label, (d, val), xytext=(dx, dy), textcoords="offset points",
                fontsize=11, color=color, ha="center", fontweight=600)

mark("1929-09-01", peak1929, f"1929\n{peak1929:.0f}", 14)
mark("1999-12-01", peak1999, f"1999\n{peak1999:.0f}", 10)
mark("2021-11-01", peak2021, f"2021\n{peak2021:.0f}", -34, dx=-16)
d_now = cape.date.iloc[-1]
ax.scatter([d_now], [cur], s=95, color=GOLD, zorder=6, marker="D")
ax.annotate(f"July 2026\n{cur:.0f}  — you are here", (d_now, cur), xytext=(-4, 16),
            textcoords="offset points", fontsize=12.5, color=GOLD, ha="right", fontweight=600)

ax.set_ylim(0, 50)
ax.set_ylabel("Shiller CAPE ratio")
title(ax, "The market is priced near the top of 145 years of history",
      "S&P 500 cyclically-adjusted price/earnings (CAPE), monthly, 1881–2026")
fig.subplots_adjust(top=0.84, bottom=0.10, left=0.07, right=0.97)
source(fig, "Data: Robert Shiller (Yale), spliced with multpl.com monthly values through Jul 2026  ·  pulled 2026-07-28")
fig.savefig(f"{W}/img_cape.png", dpi=200)
plt.close(fig)

# ---------- 2. Drawdowns >= 20% since 1950 ----------
spx = pd.read_csv(f"{W}/gspc_daily.csv", index_col=0, parse_dates=True).iloc[:, 0]
spx = spx[spx.index >= "1950-01-01"]
runmax = spx.cummax()
dd = spx / runmax - 1

episodes = []
in_ep = False
for i in range(len(dd)):
    if not in_ep and dd.iloc[i] < 0:
        in_ep = True; start = i; trough = i
    elif in_ep:
        if dd.iloc[i] < dd.iloc[trough]: trough = i
        if dd.iloc[i] == 0:
            depth = dd.iloc[trough]
            if depth <= -0.20:
                episodes.append((spx.index[start], spx.index[trough], spx.index[i], depth))
            in_ep = False
if in_ep and dd.iloc[trough] <= -0.20:
    episodes.append((spx.index[start], spx.index[trough], None, dd.iloc[trough]))

print("\nDrawdowns >= 20% (close basis):")
for s, t, r, d in episodes:
    rec = f"{r:%Y-%m}" if r is not None else "ongoing"
    print(f"  peak {s:%Y-%m}  trough {t:%Y-%m}  depth {d*100:.0f}%  recovered {rec}")

fig, ax = plt.subplots(figsize=(12, 6.8))
ys = np.arange(len(episodes))[::-1]
for y, (s, t, r, d) in zip(ys, episodes):
    yrs_rec = (r - t).days / 365.25 if r is not None else None
    ax.barh(y, d * 100, height=0.62, color=RED, alpha=0.88)
    lbl = f"−{abs(d)*100:.0f}%"
    ax.text(d * 100 - 1.2, y, lbl, va="center", ha="right", fontsize=11, color=RED, fontweight=600)
    rec_txt = f"recovered in {yrs_rec:.1f} yr" if yrs_rec is not None else "ongoing"
    ax.text(1.2, y, f"{s:%b %Y}   ·   {rec_txt}", va="center", fontsize=10.5, color=INK)
ax.axvline(0, color=INK, lw=1)
ax.set_yticks([])
ax.set_xlim(-62, 40)
ax.set_xticks([-60, -50, -40, -30, -20, -10, 0])
ax.set_xlabel("Peak-to-trough decline (%)")
n = len(episodes)
span = (spx.index[-1] - spx.index[0]).days / 365.25
title(ax, "A 20% sale arrives every few years",
      f"Every S&P 500 decline of 20% or more since 1950 (daily closes) — {n} episodes in {span:.0f} years, one roughly every {span/n:.1f} years")
fig.subplots_adjust(top=0.84, bottom=0.10, left=0.04, right=0.97)
source(fig, "Data: S&P 500 daily closes via Yahoo Finance (^GSPC)  ·  pulled 2026-07-28")
fig.savefig(f"{W}/img_drawdowns.png", dpi=200)
plt.close(fig)

# ---------- 3. META / MSFT limit orders ----------
mm = pd.read_csv(f"{W}/meta_msft_daily.csv", index_col=0, parse_dates=True)
fig, (a1, a2) = plt.subplots(2, 1, figsize=(12, 7.6), sharex=True)
fills = {
    "META": [("2026-06-08", 579.81), ("2026-06-25", 544.50)],
    "MSFT": [("2026-06-09", 399.97), ("2026-06-25", 359.81)],
}
limits = {"META": 580, "MSFT": 400}
colors = {"META": BLUE, "MSFT": GOLD}
for ax, tkr in [(a1, "META"), (a2, "MSFT")]:
    c = colors[tkr]
    ax.plot(mm.index, mm[tkr], color=c, lw=1.8)
    ax.axhline(limits[tkr], color=RED, lw=1.2, ls=(0, (5, 3)))
    ax.text(mm.index[1], limits[tkr], f"standing limit ${limits[tkr]}  (set in May)",
            fontsize=10.5, color=RED, va="bottom")
    for d, p in fills[tkr]:
        d = pd.Timestamp(d)
        ax.scatter([d], [p], s=110, marker="v", color=RED, zorder=6)
        ax.annotate(f"filled {d:%b %-d} @ ${p:,.2f}", (d, p), xytext=(8, -16),
                    textcoords="offset points", fontsize=10.5, color=RED, fontweight=600)
    ax.text(0.995, 0.94, tkr, transform=ax.transAxes, fontfamily=CORM, fontsize=20,
            fontweight=600, ha="right", va="top", color=c)
    ax.set_ylabel("Share price ($)")
title(a1, "Decisions made in calm, executed in panic — automatically",
      "META and MSFT daily closes, April–July 2026, with the standing limit orders that caught the June pullback (buy fills shown)")
fig.subplots_adjust(top=0.87, bottom=0.07, left=0.07, right=0.97, hspace=0.12)
source(fig, "Data: daily closes via Yahoo Finance; fills from the Elendil TastyTrade account ledger  ·  pulled 2026-07-28")
fig.savefig(f"{W}/img_limits.png", dpi=200)
plt.close(fig)

# ---------- 4. Assist vs Own ----------
fig, ax = plt.subplots(figsize=(12, 6.6))
ax.set_xlim(0, 12); ax.set_ylim(0, 10); ax.axis("off")

def box(x, y, w, h, text, fc, tc=INK, fs=11.5, weight="normal"):
    b = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.12,rounding_size=0.18",
                       fc=fc, ec=MUTED, lw=1)
    ax.add_patch(b)
    ax.text(x + w/2, y + h/2, text, ha="center", va="center", fontsize=fs, color=tc, fontweight=weight)

ax.text(2.9, 9.45, "AI assists — nearly everything", fontfamily=CORM, fontsize=21,
        fontweight=600, ha="center")
ax.text(9.15, 9.45, "A human owns — what risks money", fontfamily=CORM, fontsize=21,
        fontweight=600, ha="center")

left = ["Index & read SEC filings", "Screen for quality + value", "Draft the thesis & valuation",
        "Monitor kill conditions daily", "Prep orders & paperwork"]
right = ["Review every verdict\n(AI output = draft, not decision)",
         "Decide what to own & how much",
         "Set the price — and place the order"]
for i, t in enumerate(left):
    box(0.4, 7.6 - i * 1.55, 5.0, 1.05, t, "#e9e5da")
for i, t in enumerate(right):
    box(6.9, 6.7 - i * 2.15, 4.5, 1.5, t, INK, tc=PAPER, fs=12, weight=600)
for i in range(3):
    ar = FancyArrowPatch((5.6, 7.0 - i * 1.9), (6.75, 7.45 - i * 2.15),
                         arrowstyle="-|>", mutation_scale=16, color=MUTED, lw=1.3)
    ax.add_patch(ar)
ax.text(6.15, 0.55, "The boundary moves as AI earns trust — the frontier of what you delegate expands with its track record.",
        fontsize=11.5, color=MUTED, ha="center", style="italic")
ax.text(0.4, 9.45, "", fontsize=1)
fig.text(0.045, 0.955, "Who does what in an AI-native portfolio", fontfamily=CORM,
         fontsize=26, fontweight=600, va="top")
fig.subplots_adjust(top=0.82, bottom=0.05, left=0.03, right=0.98)
source(fig, "Process: the published Elendil book at cis.zo.space — every recommendation reviewed, every order placed by a human")
fig.savefig(f"{W}/img_assist.png", dpi=200)
plt.close(fig)

print("\ncharts done")
