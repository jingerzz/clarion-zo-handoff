"""Isolate the scandium effect from the discount-rate effect, and find the
intensity threshold at which scandium stops being the binding constraint."""
import sys; sys.path.insert(0,'/home/workspace/clarion/projects/be-short/model')
from scandium_capacity_model import *

print("="*84)
print("A.  WHERE DOES SCANDIUM STOP BINDING?  (intensity at which the factory, not")
print("    the mine, is the constraint in 2030)")
print("="*84)
for scen in ['bear','base','bull']:
    lo,hi = 0.05, 60.0
    for _ in range(80):
        mid=(lo+hi)/2
        binds = build_path(SUPPLY[scen],mid)[2030]['gw'] < CAPACITY[2030]-1e-6
        if binds: hi=mid
        else: lo=mid
    print(f"  {scen:<5} supply: scandium is irrelevant below ~{lo:.1f} t/GW; "
          f"binding above it.  (Crossroads floor = 30 t/GW)")

print()
print("="*84)
print("B.  REVENUE CEILING -- the direct answer.  Peak achievable revenue and the")
print("    growth rate it still permits, vs TTM $3.11B")
print("="*84)
print(f"{'':11}{'':>3}" + ''.join(f"{s.upper():>21}" for s in ['bear','base','bull']))
print(f"{'intensity':<11}" + ''.join(f"{'2030 rev':>11}{'CAGR':>10}" for _ in range(3)))
print('-'*84)
for it in INTENSITIES:
    line=f"{str(it)+' t/GW':<11}"
    for scen in ['bear','base','bull']:
        f=financials(build_path(SUPPLY[scen],it))
        r30=f[4]['revenue']; c=(r30/TTM_REV)**(1/4.5)-1
        line+=f"{'$'+format(r30/1000,'.1f')+'B':>11}{format(c*100,'.0f')+'%':>10}"
    print(line)
print(f"{'unconstr.':<11}" + f"{'$'+format(financials(unconstrained_path(CAPACITY))[4]['revenue']/1000,'.1f')+'B':>11}"
      f"{format(((financials(unconstrained_path(CAPACITY))[4]['revenue']/TTM_REV)**(1/4.5)-1)*100,'.0f')+'%':>10}"
      + "   (factory-limited: same across all supply scenarios)")

print()
print("="*84)
print("C.  SUPPORTED vs AT RISK -- value per share, at three discount rates.")
print("    8% = what the market appears to be using.  11% = risk-appropriate for")
print("    beta 3.83 / 131% realized vol.")
print("="*84)
for w in [0.08, 0.095, 0.11]:
    unc = dcf(financials(unconstrained_path(CAPACITY)), wacc=w)[1]
    flr = dcf(financials(unconstrained_path({y:1.1 for y in YEARS})), wacc=w)[1]
    print(f"\n  --- WACC {w:.1%} ---   no-growth floor ${flr:.0f}  |  "
          f"zero-scandium-problem ceiling ${unc:.0f}  |  price ${PRICE:.0f}")
    hdr=f"  {'intensity':<11}" + ''.join(f"{s:>22}" for s in ['bear supply','base supply','bull supply'])
    print(hdr)
    for it in INTENSITIES:
        line=f"  {str(it)+' t/GW':<11}"
        for scen in ['bear','base','bull']:
            ps=dcf(financials(build_path(SUPPLY[scen],it)),wacc=w)[1]
            line+=f"{'$'+format(ps,'.0f')+f'  ({ps/PRICE*100:.0f}% of px)':>22}"
        print(line)

print()
print("="*84)
print("D.  THE SCANDIUM-ATTRIBUTABLE HAIRCUT -- how much of the drop is scandium's")
print("    fault vs simply paying too much for a fully-successful ramp (WACC 9.5%)")
print("="*84)
W=0.095
unc = dcf(financials(unconstrained_path(CAPACITY)), wacc=W)[1]
print(f"  Price                                        ${PRICE:>7.0f}")
print(f"  Value if the 5 GW ramp happens, no Sc issue  ${unc:>7.0f}   "
      f"-> ${PRICE-unc:>6.0f} ({(PRICE-unc)/PRICE*100:>3.0f}%) is overpayment, NOT scandium")
for scen in ['base','bear']:
    for it in [30,20,15]:
        ps=dcf(financials(build_path(SUPPLY[scen],it)),wacc=W)[1]
        print(f"  {scen} supply @ {it} t/GW{'':<21}${ps:>7.0f}   "
              f"-> ${unc-ps:>6.0f} ({(unc-ps)/PRICE*100:>3.0f}% of px) is the scandium haircut")


print()
print("="*84)
print("E.  STOCKPILE ARITHMETIC -- can Bloom buy its way out?")
print("="*84)
PRICE_KG=1500.0
cum = {s: sum(SUPPLY[s][y] for y in (2026,2027,2028)) for s in SUPPLY}
print(f"  Cumulative NON-CHINESE tons available 2026-28: bear {cum['bear']:.0f} t | "
      f"base {cum['base']:.0f} t | bull {cum['bull']:.0f} t")
print(f"  Sc2O3 ~${PRICE_KG:,.0f}/kg (Crossroads: defense pays ~6x what Bloom appears to pay)\n")
print(f"  {'intensity':<10}{'$/GW':>9}{'% of prod rev':>15}{'3yr cover @5GW/yr':>20}{'   vs Western 2026-28'}")
for it in INTENSITIES:
    cpg = it*1000*PRICE_KG/1e6
    need = it*5*3
    verdict = ('exceeds even BULL supply' if need > cum['bull']
               else 'exceeds BASE supply' if need > cum['base'] else 'coverable')
    print(f"  {str(it)+' t/GW':<10}{'$'+format(cpg,'.1f')+'M':>9}{format(cpg/ASP*100,'.2f')+'%':>15}"
          f"{format(need,'.0f')+' t':>20}   {verdict}")
print("\n  Cost is trivial (0.2-1.4% of product revenue) -- a multi-year stockpile could")
print("  hide inside Q2's $758.2M inventory financially.  But at EVERY intensity in the")
print("  sweep, three years of 5 GW cover exceeds three years of cumulative Western")
print("  output.  A stockpile large enough to matter can only have been bought from")
print("  China -- which is the thesis, not the rebuttal.")

print()
print("="*84)
print("F.  BULL STRESS TEST -- give the bulls the full 5-6 GW ramp AND no scandium")
print("    problem.  What else must be true for $202.48 to be fair value?")
print("="*84)
import scandium_capacity_model as M
base_rows = financials(unconstrained_path(CAPACITY))
lo,hi=0.01,0.95
_old = M.OPM_MATURE
for _ in range(90):
    mid=(lo+hi)/2
    M.OPM_MATURE = mid                      # set on the module financials() resolves against
    ps=M.dcf(M.financials(M.unconstrained_path(CAPACITY)),wacc=0.08)[1]
    if ps<PRICE: lo=mid
    else: hi=mid
M.OPM_MATURE = _old
print(f"  Holding WACC at a generous 8% and the full ramp:")
print(f"     required mature operating margin = {lo:.1%}   (Q2 2026 actual: {Q2_OPMARGIN:.1%})")
lo,hi=0.01,0.20
for _ in range(90):
    mid=(lo+hi)/2
    ps=dcf(base_rows,wacc=mid)[1]
    if ps>PRICE: lo=mid
    else: hi=mid
print(f"  Holding mature operating margin at 20% and the full ramp:")
print(f"     required WACC = {lo:.2%}   (beta 3.83, realized vol 131%)")
lo,hi=0.1,40.0
for _ in range(90):
    mid=(lo+hi)/2
    ps=dcf(financials(unconstrained_path({y:mid for y in YEARS})),wacc=0.08)[1]
    if ps<PRICE: lo=mid
    else: hi=mid
print(f"  Holding WACC 8% and 20% margin:")
print(f"     required sustained build = {lo:.2f} GW/yr   "
      f"(Bloom's stated ceiling is 5 GW-class; factory is 1->2 GW per the FY2025 10-K)")
