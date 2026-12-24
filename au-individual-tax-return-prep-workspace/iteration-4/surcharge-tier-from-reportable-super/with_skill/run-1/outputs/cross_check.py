"""Separate implementation, whole dollars and integer cents. Doesn't use calc_ledger.py.
Rates are read from the signed-off practice file."""
import json, sys
from fractions import Fraction as F
p = json.load(open(sys.argv[1]))
ti, rfb, resc, payg = 111000, 0, 6000, 27000
b = [(F(x["threshold"]), F(x["rate"])) for x in p["resident_brackets"]["brackets"]]
# Sum of rate increases, a different method from slicing bands
tax, prev = F(0), F(0)
for t, r in b:
    tax += max(0, ti - t) * (r - prev); prev = r
l = p["low_income_tax_offset"]
lito = F(l["max_offset"])
for s in l["taper_segments"]:
    lito -= max(0, min(ti, F(s["to"])) - F(s["from"])) * F(s["rate"])
lito = max(F(0), lito)
m = p["medicare_levy"]
levy = min(ti * F(m["rate"]), max(0, ti - F(m["low_income_threshold"])) * F(m["shade_in_rate"]))
def mls(resc_used):
    rate = F(0)
    for t in p["medicare_levy_surcharge"]["single_tiers"]:
        if ti + rfb + resc_used > F(t["above"]): rate = F(t["rate"])
    return rate, (ti + rfb) * rate
rate, sur = mls(resc)
total = max(F(0), tax - lito) + levy + sur
f = lambda x: f"{float(x):.2f}"
print("tax", f(tax), "| LITO", f(lito), "| levy", f(levy), "| surcharge", float(rate), f(sur))
print("total", f(total), "| withheld less total", f(payg - total))
r0, s0 = mls(0)
print("if reportable super were nil: rate", float(r0), "surcharge", f(s0), "| difference", f(sur - s0), "| withheld less total", f(payg - total + sur - s0))
