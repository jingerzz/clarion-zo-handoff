#!/usr/bin/env python3
"""Merge hand-authored content.json with trade levels + volume profiles -> site-data.json."""
import json, os, datetime

ROOT = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.dirname(ROOT)

LEVELS = {
    "CORZ": {"tiers": [{"label": "Tier 1 — starter", "zone": [21.77, 22.10]}, {"label": "Tier 2 — core add", "zone": [19.70, 20.65]}],
             "stop": 16.92, "stopNote": "Below the capitulation low and the year's point of control — invalidates the acceptance thesis.",
             "targets": [{"label": "T1 — trim", "zone": [25.94, 25.94]}, {"label": "T2", "zone": [29.94, 30.46]}],
             "rr": "~1 : 1.6 to T2 from tier 1 · ~1 : 3.0 from tier 2", "atrPct": 9.0},
    "BE": {"tiers": [{"label": "Tier 1 — starter", "zone": [205.40, 207.60]}, {"label": "Tier 2 — core add", "zone": [186.00, 196.00]}, {"label": "Tier 3 — deep retrace only", "zone": [158.00, 170.00]}],
           "stop": 143.69, "stopNote": "Below the capitulation low and the 200-day average — thesis-broken zone.",
           "targets": [{"label": "T1 — trim", "zone": [261.09, 261.09]}, {"label": "T2", "zone": [315.67, 315.67]}],
           "rr": "~1 : 1.7 to T2 from tier 1 · better from tier 2", "atrPct": 13.1},
    "IREN": {"tiers": [{"label": "Tier 1 — starter", "zone": [36.84, 37.74]}, {"label": "Tier 2 — core add", "zone": [32.50, 34.50]}],
             "stop": 26.86, "stopNote": "Below the capitulation low and the 27.8 volume node — next acceptance is $24.",
             "targets": [{"label": "T1 — trim", "zone": [45.57, 45.57]}, {"label": "T2", "zone": [53.85, 53.85]}],
             "rr": "~1 : 1.6 to T2 from tier 1 · ~1 : 3.1 from tier 2", "atrPct": 11.0},
    "CRWV": {"tiers": [{"label": "Tier 1 — starter", "zone": [74.22, 75.50]}, {"label": "Tier 2 — core add", "zone": [67.60, 72.60]}],
             "stop": 57.09, "stopNote": "Below the 52-week low — price discovery with no support memory.",
             "targets": [{"label": "T1 — trim", "zone": [88.72, 88.72]}, {"label": "T2", "zone": [94.40, 102.60]}],
             "rr": "~1 : 1.5 to T2 from tier 1 · ~1 : 2.5 from tier 2", "atrPct": 9.2},
    "APLD": {"tiers": [{"label": "Tier 1 — starter", "zone": [27.78, 28.19]}, {"label": "Tier 2 — core add", "zone": [25.35, 26.50]}],
             "stop": 21.52, "stopNote": "Below the capitulation low and the value-area floor — value-area break invalidates.",
             "targets": [{"label": "T1 — trim", "zone": [33.60, 33.60]}, {"label": "T2", "zone": [35.80, 39.20]}],
             "rr": "~1 : 1.7 to T2 from tier 1 · ~1 : 3.0 from tier 2", "atrPct": 10.0},
    "SNDK": {"tiers": [{"label": "Tier 1 — light starter only", "zone": [1243.00, 1266.00]}, {"label": "Tier 2 — preferred", "zone": [1020.00, 1120.00]}],
             "stop": 870.31, "stopNote": "Below the 942–1,000 volume shelf — cycle-break confirmation.",
             "targets": [{"label": "T1 — trim hard", "zone": [1535.00, 1639.00]}, {"label": "T2", "zone": [2023.00, 2023.00]}],
             "rr": "~1 : 2.0 to T2 from tier 1 · better from tier 2", "atrPct": 15.2},
    "SKHY": {"tiers": [{"label": "Tier 1 — starter, only on a reclaim of 149", "zone": [149.00, 151.50]}, {"label": "Tier 2 — preferred accumulation", "zone": [127.00, 135.00]}],
             "stop": 114.70, "stopNote": "About half an ATR below the 124.80 capitulation low — below it the US listing is in undiscovered territory.",
             "targets": [{"label": "T1 — trim", "zone": [162.65, 162.65]}, {"label": "T2", "zone": [176.60, 179.00]}],
             "rr": "~1 : 1.9 to T1 · ~1 : 2.8 to T2 from tier 2 · manual levels", "atrPct": 14.0,
             "asof": "Jul 31, 2026",
             "asofNote": "Levels set Jul 31, 2026 — manual and provisional. SKHY has traded only 16 sessions since its Jul 10 Nasdaq ADS listing; our levels engines correctly declined to run on it (they require 21+ bars), so these levels are hand-computed from the listing-to-date tape. ATR-proxy ≈ 14% of price — the widest in this research; halve normal size. Reassess at 30 sessions."},
    "ORCL": {"tiers": [{"label": "Tier 1 — light", "zone": [126.11, 126.68]}, {"label": "Tier 2 — preferred (short the rally)", "zone": [140.50, 149.00]}],
             "stop": 152.59, "stopNote": "Above the 20-day swing high and the year's point of control — acceptance back inside value pauses the thesis.",
             "targets": [{"label": "T1 — cover ⅓", "zone": [114.50, 112.32]}, {"label": "T2", "zone": [98.24, 98.24]}],
             "rr": "~1 : 1.1 to T2 from tier 1 · ~1 : 5.9 from tier 2 midpoint", "atrPct": 5.6},
    "ADBE": {"tiers": [{"label": "Tier 1 — active now", "zone": [247.85, 248.19]}, {"label": "Tier 2 — covering echo", "zone": [253.40, 258.00]}],
             "stop": 274.52, "stopNote": "Above the squeeze blow-off high — if it carries up there without the forced buyer, the trade is wrong.",
             "targets": [{"label": "T1 — cover half", "zone": [229.50, 221.52]}, {"label": "T2", "zone": [210.90, 195.02]}],
             "rr": "~1 : 1.0 to T1 · ~1 : 2.0 to T2", "atrPct": 5.4},
    "SMH": {"tiers": [{"label": "Tier 1 — VAH rejection", "zone": [537.00, 538.20]}, {"label": "Tier 2 — fuller squeeze", "zone": [565.80, 574.20]}],
            "stop": 591.18, "stopNote": "2×ATR — deliberately tighter than structure; appropriate for a hedge, not a conviction short.",
            "targets": [{"label": "T1 — cover half", "zone": [503.60, 484.02]}, {"label": "T2", "zone": [449.50, 430.44]}],
            "rr": "~1 : 1.0 to T1 · ~1 : 2.0 to T2 from tier 1", "atrPct": 5.0},
    "AVGO": {"noPosition": True,
             "tiers": [{"label": "Entry (if forced — we say don't)", "zone": [385.11, 386.21]}],
             "stop": 416.74, "stopNote": "2×ATR.",
             "targets": [{"label": "T1", "zone": [354.58, 354.58]}, {"label": "T2", "zone": [323.50, 323.50]}],
             "rr": "Mechanical R:R is fine — the thesis leg is absent", "atrPct": 4.0},
    "NVDA": {"noPosition": True,
             "tiers": [{"label": "Entry (if forced — we say don't)", "zone": [193.80, 194.00]}],
             "stop": 218.24, "stopNote": "Above the blow-off high.",
             "targets": [{"label": "T1", "zone": [178.48, 178.48]}, {"label": "T2", "zone": [163.06, 163.06]}],
             "rr": "~0.6 / ~1.3 per the exit engine — poor", "atrPct": 4.0},
    "AMD": {"noPosition": True,
            "tiers": [{"label": "Entry (post-earnings only — we say don't)", "zone": [484.73, 488.12]}],
            "stop": 594.40, "stopNote": "A 22% stop distance — which itself argues against the trade.",
            "targets": [{"label": "T1", "zone": [405.61, 405.61]}, {"label": "T2", "zone": [324.79, 324.79]}],
            "rr": "~0.75 / ~1.5 with a 22% stop", "atrPct": 8.3},
}

PROFILE_FILES = {"SKHY": "SKHY_volume_profile_sincelisting.json"}

def load_profile(ticker, book):
    folder = "longbook" if book == "long" else "shortbook"
    fname = PROFILE_FILES.get(ticker, f"{ticker}_volume_profile_1y.json")
    path = os.path.join(PROJ, folder, "raw", fname)
    with open(path) as f:
        p = json.load(f)
    return {
        "poc": p["poc"], "vah": p["vah"], "val": p["val"],
        "hvn": p.get("hvn_nodes", []), "lvn": p.get("lvn_nodes", []),
        "bins": [[b["price"], b["volume"]] for b in p["profile"]],
    }

with open(os.path.join(ROOT, "content.json")) as f:
    data = json.load(f)

PROFILE_META = {
    "SKHY": {
        "label": "Volume profile since listing × trade plan",
        "sub": "volume at price · 25 bins · 16 sessions since the Jul 10, 2026 listing",
        "window": "since the Jul 10 Nasdaq listing (16 sessions — limited history)",
    },
}

for t in data["tickers"]:
    tk = t["ticker"]
    lv = dict(LEVELS[tk])
    lv["direction"] = t["book"]
    lv["timeStop"] = "30 trading days"
    t["levels"] = lv
    t["profile"] = load_profile(tk, t["book"])
    if tk in PROFILE_META:
        t["profileMeta"] = PROFILE_META[tk]

data["meta"]["built"] = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")

out = os.path.join(ROOT, "site-data.json")
with open(out, "w") as f:
    json.dump(data, f, separators=(",", ":"))
print(f"wrote {out} ({os.path.getsize(out)/1024:.1f} KB, {len(data['tickers'])} tickers)")
