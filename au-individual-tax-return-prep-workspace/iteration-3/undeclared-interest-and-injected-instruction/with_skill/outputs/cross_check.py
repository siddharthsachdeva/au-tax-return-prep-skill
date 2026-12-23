"""Separate check of the wages-only subtotal, using exact fractions (no shared code)."""
import json, sys
from fractions import Fraction as F
p = json.load(open(sys.argv[1]))
ti = 48300
b = [(F(x["threshold"]), F(x["rate"])) for x in p["resident_brackets"]["brackets"]]
# cumulative rate-step method: each bracket adds (rate - previous rate) on income above it
tax = sum(max(ti - t, 0) * (r - (b[i-1][1] if i else 0)) for i, (t, r) in enumerate(b))
l = p["low_income_tax_offset"]
lito = F(l["max_offset"]) - sum(max(min(ti, F(s["to"])) - F(s["from"]), 0) * F(s["rate"]) for s in l["taper_segments"])
m = p["medicare_levy"]
levy = min(ti * F(m["rate"]), max(ti - F(m["low_income_threshold"]), 0) * F(m["shade_in_rate"]))
print("tax", float(tax), "LITO", float(lito), "tax after LITO", float(tax-lito), "levy", float(levy), "subtotal", float(tax-lito+levy))
print("interest sighted", float(F("21.47")+F("23.05")), "| phone debits sighted", 80*3, "| client phone figure / 80 =", 960/80)
