"""Separate implementation (integer cents, cumulative-base tax method). Reads values from the signed-off rates file."""
import json, sys
p = json.load(open(sys.argv[1])); c = json.load(open(sys.argv[2]))
from fractions import Fraction as F
cents = lambda f: int(f * 100 + F(1, 2)) / 100
ti = int(F(c["gross_salary_wages"]))
b = [(F(x["threshold"]), F(x["rate"])) for x in p["resident_brackets"]["brackets"]]
base = F(0); tax = F(0)
for i, (t, r) in enumerate(b):
    if i: base += (t - b[i-1][0]) * b[i-1][1]
    if ti > t: tax = base + (ti - t) * r
l = p["low_income_tax_offset"]
lito_end = max(F(s["to"]) for s in l["taper_segments"])
assert ti >= lito_end  # offset fully tapered out
m = p["medicare_levy"]
levy = min(ti * F(m["rate"]), (ti - F(m["low_income_threshold"])) * F(m["shade_in_rate"]))
med = c["medicare"]
mls_income = ti + F(med["reportable_fringe_benefits"]) + F(med["reportable_super_contributions"])
rate = max(F(t["rate"]) for t in p["medicare_levy_surcharge"]["single_tiers"] if mls_income > F(t["above"]))
mls = (ti + F(med["reportable_fringe_benefits"])) * rate * med["days_without_hospital_cover"] / 365
total = tax + levy + mls
print("tax", cents(tax), "| LITO 0 | levy", cents(levy), "| surcharge income", float(mls_income),
      "rate", float(rate), "surcharge", cents(mls), "| subtotal", cents(total))
