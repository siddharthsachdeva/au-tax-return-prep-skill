"""Draft estimate for DEMO-2025-004. Usage: calc.py <rates.json>"""
import json, sys
from decimal import Decimal as D, ROUND_HALF_UP
r = json.load(open(sys.argv[1]))
c = lambda x: x.quantize(D("0.01"), ROUND_HALF_UP)
gross, withheld, rfba, resc, deductions = D(111000), D(27000), D(0), D(6000), D(0)
ti = D(int(gross - deductions))
b = r["resident_brackets"]["brackets"]
tax = D(0)
for i, x in enumerate(b):
    lo = D(x["threshold"]); hi = D(b[i+1]["threshold"]) if i+1 < len(b) else ti
    part = max(D(0), min(ti, hi) - lo)
    if part: print(f"bracket over {lo}: {part} x {x['rate']} = {part*D(x['rate'])}")
    tax += part * D(x["rate"])
tax = c(tax)
l = r["low_income_tax_offset"]
lito = D(l["max_offset"])
for s in l["taper_segments"]:
    lito -= max(D(0), min(ti, D(s["to"])) - D(s["from"])) * D(s["rate"])
lito = min(tax, c(max(D(0), lito)))
m = r["medicare_levy"]
levy = c(min(ti*D(m["rate"]), max(D(0), ti-D(m["low_income_threshold"]))*D(m["shade_in_rate"])))
def mls(income):
    rate = D(0)
    for t in r["medicare_levy_surcharge"]["single_tiers"]:
        if income > D(t["above"]): rate = D(t["rate"])
    return rate, c((ti+rfba)*rate)
inc = ti + rfba + resc
rate, sur = mls(inc)
total = tax - lito + levy + sur
print("taxable income", ti); print("tax", tax); print("LITO", lito); print("Medicare levy", levy)
print("income for surcharge purposes", inc, "rate", rate, "surcharge", sur)
print("total", total, "withheld", withheld, "payable(+)/refund(-)", total-withheld)
r2, s2 = mls(ti+rfba)
print("check, reportable super omitted: rate", r2, "surcharge", s2, "payable", total-sur+s2-withheld)
print("check, no surcharge:", total-sur-withheld)
print("SG check 11.5%:", c(gross*D("0.115")))
