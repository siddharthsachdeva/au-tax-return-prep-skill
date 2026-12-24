"""Separate integer-cents check of the ledger; same rates file, different code and method.
Usage: python3 cross_check.py <rates.json>"""
import json, sys
from fractions import Fraction as F
p = json.load(open(sys.argv[1]))
ti = (6200000 - 48000) // 100
b = [(int(x["threshold"]), F(x["rate"])) for x in p["resident_brackets"]["brackets"]]
# whole-income-at-top-rate less cumulative subtraction constant
rate, const, prev = F(0), F(0), F(0)
for t, r in b:
    if ti > t:
        const += t * (r - prev); rate = prev = r
tax = ti * rate - const
# offset built up from the cut-out point instead of tapering down from the maximum
s = p["low_income_tax_offset"]["taper_segments"][1]
at_45k = F(p["low_income_tax_offset"]["max_offset"]) - 7500 * F(p["low_income_tax_offset"]["taper_segments"][0]["rate"])
assert int(s["from"]) < ti < int(s["to"])
lito = at_45k - (ti - int(s["from"])) * F(s["rate"])
m = p["medicare_levy"]
levy = min(ti * F(m["rate"]), (ti - int(m["low_income_threshold"])) * F(m["shade_in_rate"]))
assert ti <= int(p["medicare_levy_surcharge"]["single_tiers"][0]["above"])
liab = tax - lito + levy
for n, v in [("taxable", ti), ("tax", tax), ("lito", lito), ("levy", levy), ("liability", liab), ("refund", 10500 - liab),
             ("SG as % of gross", F(7130, 62000) * 100)]:
    print(f"{n}: {float(v):.2f}")
