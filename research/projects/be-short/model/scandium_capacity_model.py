"""
BE — Scandium-constrained revenue / value model.
Answers: how much revenue growth survives a valid scandium constraint, and how much
of the $202.48 share price is supported by the constrained path vs at risk.

All financial inputs are from BE SEC filings (FY2025 10-K, Q2 2026 10-Q) or yfinance
2026-08-20. Supply inputs are from the Crossroads report's cited sources (USGS, Rio
Tinto, Sunrise Syerston, ScaVanger). Intensity is the contested variable and is swept.
"""
import numpy as np, json

# ---------- FACTS (filings / yfinance 2026-08-20) ----------
PRICE          = 202.48
SH_DILUTED     = 323.3e6          # Q2 2026 10-Q diluted count
SH_BASIC       = 287.3e6
NET_DEBT       = 2815.0 - 2716.9   # $M, yfinance (total debt less total cash)
TTM_REV        = 3113.2           # $M  Q3'25+Q4'25+Q1'26+Q2'26
TTM_PRODUCT    = 2611.5           # $M
Q2_PRODUCT     = 935.4
Q2_INSTALL     = 51.0
Q2_SERVICE     = 69.0
Q2_ELEC        = 10.0
Q2_OPMARGIN    = 0.1711
CONS_REV_26    = 4126.9           # $M consensus FY2026
CONS_REV_27    = 6772.5           # $M consensus FY2027
CONS_EPS_27    = 4.885

# ---------- MODEL ASSUMPTIONS (derived; flagged as estimates) ----------
ASP            = 3250.0           # $/kW product-only. Derived: Q2 product $935.4M
                                  # annualized = $3.74B; factory ramping 1->2 GW per
                                  # FY2025 10-K => ~1.15 GW run-rate. Sweep 2750-3750.
INSTALL_ATTACH = 0.055            # Q2 install / product
SERVICE_PER_GW = 138.0            # $M/yr per GW of installed base (Q2 service annualized
                                  # $276M / ~2.0 GW estimated installed base)
ELEC_REV       = 40.0             # $M/yr, flat annuity
INSTALLED_BASE_2025 = 2.0         # GW, estimate (Korea 682 MW disclosed + US/other)
STACK_LIFE     = 5.0              # years to stack replacement
OPM_MATURE     = 0.20             # mature operating margin at scale
TAX            = 0.21
WACC           = 0.11             # beta 3.83, but levered co with contracts; 11% base
TERM_G         = 0.03

# Factory / demand capacity path.  2026 and 2027 are CALIBRATED TO CONSENSUS
# (FY2026 rev $4.13B -> ~1.1 GW; FY2027 rev $6.77B -> ~1.9 GW), which is consistent
# with the FY2025 10-K's "double factory capacity from 1 GW to 2 GW by the end of
# 2026."  2028+ is management's stated ambition (5 GW-class build), not a filed
# commitment, and is what the scandium argument is actually about.
CAPACITY = {2026:1.1, 2027:1.9, 2028:3.0, 2029:4.0, 2030:5.0, 2031:5.5, 2032:6.0}
YEARS = list(range(2026, 2033))

# ---------- SCANDIUM SUPPLY (tons Sc2O3/yr available to Bloom, non-Chinese) ----------
# Sources named in the Crossroads report: Western base <20 t/yr today; Rio Tinto Canada
# 3->9 t; ScaVanger France 21 t from 2028 (EU-earmarked); Sunrise Syerston 60 t train
# targeted 2028 commercial / full 2030, +120 t expansion unfunded study; Western total
# "at best 120 t/yr in 2030" with defense taking ~1/3.
SUPPLY = {
  # bear = Crossroads read literally; base = named funded projects land late;
  # bull = Syerston expansion funds + partial Chinese access persists
  'bear': {2026: 8, 2027: 9, 2028: 14, 2029: 22, 2030: 40, 2031: 50, 2032: 60},
  'base': {2026:12, 2027:15, 2028:25, 2029:45, 2030: 80, 2031:100, 2032:120},
  'bull': {2026:30, 2027:45, 2028:75, 2029:120,2030:180, 2031:220, 2032:260},
}
INTENSITIES = [30, 20, 15, 10, 5]   # t/GW purchased Sc2O3
RECLAIM     = 0.60                  # fraction of replacement-stack scandium recovered
STOCKPILE_T = 60.0                  # tons on hand at start of 2026 (unknown; sweep)

def build_path(supply, intensity, reclaim=RECLAIM, stock=STOCKPILE_T, cap=CAPACITY):
    """Return per-year new-build GW under the joint factory / scandium constraint."""
    ib = INSTALLED_BASE_2025
    out = {}
    for y in YEARS:
        repl_gw   = ib / STACK_LIFE
        repl_need = repl_gw * intensity * (1 - reclaim)
        avail     = supply[y] + stock
        budget    = max(avail - repl_need, 0.0)
        gw_sc     = budget / intensity
        gw        = min(cap[y], gw_sc)
        used      = gw * intensity + repl_need
        stock     = max(avail - used, 0.0)
        stock     = min(stock, 3 * intensity * cap[y])      # no infinite hoarding
        out[y]    = dict(gw=gw, cap=cap[y], sc_limited=gw_sc < cap[y],
                         repl_gw=repl_gw, stock_end=stock, installed_base=ib)
        ib += gw
    return out

def financials(path):
    rows = []
    for y in YEARS:
        d   = path[y]
        prod = d['gw'] * ASP                       # $M  (GW * $/kW == $M)
        inst = prod * INSTALL_ATTACH
        srv  = d['installed_base'] * SERVICE_PER_GW
        rev  = prod + inst + srv + ELEC_REV
        ebit = rev * OPM_MATURE
        fcf  = ebit * (1 - TAX)                    # NOPAT proxy; capex ~= D&A at scale
        rows.append(dict(year=y, gw=d['gw'], cap=d['cap'], sc_limited=d['sc_limited'],
                         product=prod, service=srv, revenue=rev, ebit=ebit, fcf=fcf))
    return rows

def dcf(rows, wacc=WACC, g=TERM_G):
    pv = 0.0
    for i, r in enumerate(rows):
        pv += r['fcf'] / (1 + wacc) ** (i + 1)
    tf = rows[-1]['fcf'] * (1 + g)
    tv = tf / (wacc - g)
    pv += tv / (1 + wacc) ** len(rows)
    eq = pv - NET_DEBT
    return eq, eq / (SH_DILUTED / 1e6)             # $M and $/share

def unconstrained_path(gw_by_year):
    """Path with no scandium constraint — factory/demand only."""
    ib, out = INSTALLED_BASE_2025, {}
    for y in YEARS:
        out[y] = dict(gw=gw_by_year[y], cap=gw_by_year[y], sc_limited=False,
                      repl_gw=ib / STACK_LIFE, stock_end=0.0, installed_base=ib)
        ib += gw_by_year[y]
    return out

def required_gw(target_price=PRICE):
    """Reverse-DCF: sustained new-build GW/yr that justifies the current price."""
    lo, hi = 0.1, 30.0
    for _ in range(90):
        mid = (lo + hi) / 2
        _, ps = dcf(financials(unconstrained_path({y: mid for y in YEARS})))
        if ps < target_price: lo = mid
        else: hi = mid
    return (lo + hi) / 2

def floor_value():
    """No-growth floor: freeze shipments at the current ~1.1 GW run-rate forever.
    Requires ~33 t/yr at 30 t/GW, ~5 t/yr at 5 t/GW -- i.e. the low end is coverable
    from Western supply alone even in the bear case."""
    return dcf(financials(unconstrained_path({y: 1.1 for y in YEARS})))

if __name__ == '__main__':
    print(f"Price ${PRICE}  diluted {SH_DILUTED/1e6:.1f}M  mkt cap "
          f"${PRICE*SH_DILUTED/1e9:.1f}B  net debt ${NET_DEBT:.0f}M   "
          f"WACC {WACC:.0%}  term g {TERM_G:.0%}  mature OPM {OPM_MATURE:.0%}\n")

    # -- calibration check against consensus --
    cal = financials(unconstrained_path(CAPACITY))
    print("CALIBRATION (unconstrained, capacity path):")
    print(f"  model FY2026 rev ${cal[0]['revenue']/1000:.2f}B vs consensus ${CONS_REV_26/1000:.2f}B")
    print(f"  model FY2027 rev ${cal[1]['revenue']/1000:.2f}B vs consensus ${CONS_REV_27/1000:.2f}B\n")

    fv, fps = floor_value()
    print(f"NO-GROWTH FLOOR (ship 1.1 GW/yr forever): ${fps:.0f}/sh = {fps/PRICE:.0%} of price")
    _, ups = dcf(cal)
    print(f"UNCONSTRAINED CEILING (full 5-6 GW ramp, zero scandium issue): "
          f"${ups:.0f}/sh = {ups/PRICE:.0%} of price\n")

    print("REVERSE DCF -- sustained GW/yr the price requires, by discount rate:")
    for w in [0.08, 0.09, 0.10, 0.11, 0.12]:
        g = globals(); old = g['WACC']; g['WACC'] = w
        lo, hi = 0.1, 40.0
        for _ in range(90):
            mid = (lo + hi) / 2
            _, ps = dcf(financials(unconstrained_path({y: mid for y in YEARS})), wacc=w)
            if ps < PRICE: lo = mid
            else: hi = mid
        g['WACC'] = old
        rg = (lo + hi) / 2
        print(f"  WACC {w:.0%}: {rg:>5.2f} GW/yr  (~${rg*ASP*(1+INSTALL_ATTACH)/1000:,.1f}B product+install rev)")
    print()

    grid = {}
    for scen in ['bear', 'base', 'bull']:
        for it in INTENSITIES:
            f = financials(build_path(SUPPLY[scen], it))
            _, ps = dcf(f)
            grid[f"{scen}/{it}"] = dict(
                gw_2028=f[2]['gw'], gw_2030=f[4]['gw'], gw_2032=f[6]['gw'],
                rev_2028=f[2]['revenue'], rev_2030=f[4]['revenue'], rev_2032=f[6]['revenue'],
                cagr=(f[6]['revenue']/TTM_REV)**(1/6.5)-1, ps=ps, pct_of_price=ps/PRICE)

    hdr = (f"{'scen/int':<11}{'GW28':>6}{'GW30':>6}{'GW32':>6}{'Rev28$B':>9}{'Rev30$B':>9}"
           f"{'Rev32$B':>9}{'revCAGR':>9}{'$/sh':>8}{'%price':>8}")
    print("SCANDIUM-CONSTRAINED GRID  (rows = supply scenario / t-per-GW intensity)")
    print(hdr); print('-' * len(hdr))
    for k, v in grid.items():
        print(f"{k:<11}{v['gw_2028']:>6.2f}{v['gw_2030']:>6.2f}{v['gw_2032']:>6.2f}"
              f"{v['rev_2028']/1000:>9.2f}{v['rev_2030']/1000:>9.2f}{v['rev_2032']/1000:>9.2f}"
              f"{v['cagr']*100:>8.0f}%{v['ps']:>8.0f}{v['pct_of_price']*100:>7.0f}%")

    print("\nRECLAIM SENSITIVITY (base supply) -- 2030 buildable GW:")
    print(f"{'intensity':<11}" + ''.join(f"{f'reclaim {r:.0%}':>13}" for r in [0.0,0.3,0.6,0.9]))
    for it in INTENSITIES:
        row = ''.join(f"{build_path(SUPPLY['base'],it,reclaim=r)[2030]['gw']:>13.2f}"
                      for r in [0.0,0.3,0.6,0.9])
        print(f"{str(it)+' t/GW':<11}{row}")

    json.dump(grid, open('/home/workspace/clarion/projects/be-short/model/grid.json','w'), indent=1)
