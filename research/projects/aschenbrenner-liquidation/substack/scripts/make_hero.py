"""Hero title card: porcelain editorial, real BE price path as motif."""
import csv, json
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm

ROOT = "/home/workspace/clarion/projects/aschenbrenner-liquidation"
OUT = f"{ROOT}/substack/assets"
BG, INK, INK2, INK3, GRID = "#F7F7F4", "#1F2023", "#6C6A64", "#9A958C", "#E4E3DE"
GREEN, RED = "#1E6B45", "#9B2C2C"

news = fm.FontProperties(fname="/tmp/newsreader.ttf")
inter = fm.FontProperties(fname="/tmp/inter.ttf")

with open(f"{ROOT}/longbook/raw/BE_daily_1y_20250730-20260729.csv") as f:
    rows = list(csv.DictReader(f))
closes = [float(r["close"]) for r in rows]
dates = [r["date"] for r in rows]
snap = json.load(open(f"{ROOT}/longbook/raw/intraday_snapshot_20260730.json"))["bars"]["BE"]
closes.append(snap["last"])

fig = plt.figure(figsize=(12, 6.75), dpi=200, facecolor=BG)
ax = fig.add_axes([0.0, 0.0, 1.0, 1.0])
ax.set_facecolor(BG)
ax.axis("off")

# price path, faint, lower two-thirds
axp = fig.add_axes([0.04, 0.05, 0.92, 0.46])
axp.set_facecolor(BG)
axp.axis("off")
n = len(closes)
peak_i = closes.index(max(closes))
axp.plot(range(peak_i + 1), closes[:peak_i + 1], color="#C9C6BE", lw=2.2, solid_capstyle="round")
axp.plot(range(peak_i, n - 1), closes[peak_i:-1], color=RED, lw=2.6, alpha=0.75, solid_capstyle="round")
axp.plot([n - 2, n - 1], closes[-2:], color=GREEN, lw=3.0, solid_capstyle="round")
axp.scatter([n - 1], [closes[-1]], s=42, color=GREEN, zorder=5)
axp.annotate("Jul 30 — Citadel buys the book", (n - 1, closes[-1]), xytext=(-262, 52),
             textcoords="offset points", fontsize=12, color=GREEN, fontproperties=inter)
axp.annotate("the June peak", (peak_i, max(closes)), xytext=(-30, 10), textcoords="offset points",
             fontsize=11, color=INK3, fontproperties=inter)
axp.set_xlim(-4, n + 6)
axp.set_ylim(min(closes) * 0.82, max(closes) * 1.16)

# text
fig.text(0.055, 0.90, "ELENDIL LABS  ·  EVENT RESEARCH  ·  JULY 30, 2026",
         fontsize=12.5, color=INK3, fontproperties=inter)
fig.text(0.05, 0.665, "The Situational Awareness Unwind",
         fontsize=42, color=INK, fontproperties=news, fontweight=500)
fig.text(0.055, 0.575, "A high-flying AI hedge fund just sold its book to Citadel after deep losses. Here is what the",
         fontsize=15.5, color=INK2, fontproperties=news, style="italic")
fig.text(0.055, 0.52, "forced seller left behind — and how we researched both sides of it in one day.",
         fontsize=15.5, color=INK2, fontproperties=news, style="italic")
fig.text(0.945, 0.055, "Bloom Energy, one year of daily closes — the fund's largest common-stock long",
         fontsize=9.5, color=INK3, ha="right", fontproperties=inter)

plt.savefig(f"{OUT}/hero-sa-unwind.png", facecolor=BG, bbox_inches=None)
plt.close()
print("hero done")
