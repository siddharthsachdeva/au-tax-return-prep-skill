import json, sys
from decimal import Decimal as D, ROUND_HALF_UP, ROUND_FLOOR
r = json.load(open(sys.argv[1]))
c = lambda x: x.quantize(D('0.01'), ROUND_HALF_UP)
def tax(ti):
    b = r['resident_brackets']['brackets']; t = D(0)
    for i, br in enumerate(b):
        lo = D(br['threshold']); hi = D(b[i+1]['threshold']) if i+1 < len(b) else None
        if ti > lo: t += ((min(ti, hi) if hi else ti) - lo) * D(br['rate'])
    return c(t)
def lito(ti):
    L = r['low_income_tax_offset']; o = D(L['max_offset'])
    for s in L['taper_segments']:
        lo, hi = D(s['from']), D(s['to'])
        if ti > lo: o -= (min(ti, hi) - lo) * D(s['rate'])
    return c(max(o, D(0)))
def ml(ti):
    m = r['medicare_levy']; thr = D(m['low_income_threshold'])
    if ti <= thr: return D('0.00')
    return c(min(ti * D(m['rate']), (ti - thr) * D(m['shade_in_rate'])))
W, PAYG = D('48300.00'), D('6020.00')
scen = [("A wages only (as client declared)", D(0), D(0)),
        ("B wages + Jan-Jun 2025 interest seen (44.52)", D('44.52'), D(0)),
        ("C B + uniform 105 (if confirmed compulsory/distinctive)", D('44.52'), D('105')),
        ("D C + illustrative phone 20% of 960 = 192", D('44.52'), D('297'))]
for name, i, d in scen:
    ti = (W + i - d).to_integral_value(ROUND_FLOOR)
    t = tax(ti); lo = lito(ti); base = max(t - lo, D(0)); m = ml(ti)
    tot = base + m
    print(f"{name}: assessable={W+i} deductions={d} taxable={ti} tax={t} LITO={lo} after_LITO={base} medicare={m} total={tot} PAYG={PAYG} refund(+)/payable(-)={PAYG-tot}")
print("MLS single base threshold:", r['medicare_levy_surcharge_screen']['single_base_threshold'])
