"""Separate check of the wages-only subtotal, using exact fractions; reads the rates file only."""
import json, sys
from fractions import Fraction as F
p = json.load(open(sys.argv[1])); ti = 72000
b = [(F(x["threshold"]), F(x["rate"])) for x in p["resident_brackets"]["brackets"]]
# rate-increment method: each threshold adds the increase in the marginal rate
tax = sum((r - (b[i-1][1] if i else 0)) * max(0, ti - t) for i, (t, r) in enumerate(b))
l = p["low_income_tax_offset"]
lito = max(F(0), F(l["max_offset"]) - sum(F(s["rate"]) * max(0, min(ti, F(s["to"])) - F(s["from"])) for s in l["taper_segments"]))
m = p["medicare_levy"]
levy = min(ti * F(m["rate"]), (ti - F(m["low_income_threshold"])) * F(m["shade_in_rate"]))
print("tax", float(tax), "LITO", float(lito), "levy", float(levy), "subtotal", float(tax - lito + levy))
top = 72000 + 2640
print("wages + whole-account interest", top, "at or below surcharge threshold:", top <= F(p["medicare_levy_surcharge"]["single_tiers"][0]["above"]))
