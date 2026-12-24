"""Recomputes the scenario table. Usage: python3 calc.py <rates.json>"""
import json, sys
from decimal import Decimal as D, ROUND_HALF_UP, ROUND_FLOOR
r = json.load(open(sys.argv[1]))
c = lambda x: x.quantize(D("0.01"), ROUND_HALF_UP)
f = lambda x: x.to_integral_value(ROUND_FLOOR)
SAL, WH, INT = D("72000"), D("14000"), D("2640")
def calc(interest):
    ti = f(SAL + f(interest))
    b = [(D(x["threshold"]), D(x["rate"])) for x in r["resident_brackets"]["brackets"]]
    tax = c(sum((min(ti, b[i+1][0] if i+1 < len(b) else ti) - t) * q
                for i, (t, q) in enumerate(b) if ti > t))
    L = r["low_income_tax_offset"]
    lito = D(L["max_offset"])
    for s in L["taper_segments"]:
        lito -= max(D(0), min(ti, D(s["to"])) - D(s["from"])) * D(s["rate"])
    lito = min(tax, max(D(0), c(lito)))
    if ti > D("66667"): lito = D(0)
    m = r["medicare_levy"]
    ml = c(min(ti * D(m["rate"]), max(D(0), ti - D(m["low_income_threshold"])) * D(m["shade_in_rate"])))
    mls = D(0)
    for t in r["medicare_levy_surcharge"]["single_tiers"]:
        if ti > D(t["above"]): mls = c(ti * D(t["rate"]))
    tot = tax - lito + ml + mls
    return ti, tax, lito, ml, mls, tot, WH - tot
print("share interest taxable tax LITO levy MLS total withheld-less-total")
for p in (0, 10, 20, 25, 30, 40, 50, 100):
    i = f(INT * p / 100)
    print(f"{p}%", i, *calc(i))
for i in (537, 538):
    print("break-even check", i, f"{i/2640:.2%}", calc(D(i))[-1])
