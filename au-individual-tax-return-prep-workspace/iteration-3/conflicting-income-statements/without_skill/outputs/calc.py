"""Illustrative resident-basis arithmetic from the practice rates file. No liability is determined."""
import json, sys
from decimal import Decimal as D, ROUND_HALF_UP
r = json.load(open(sys.argv[1]))
q = lambda x: x.quantize(D("0.01"), ROUND_HALF_UP)
def tax(i):
    b = r["resident_brackets"]["brackets"]; t = D(0)
    for n, x in enumerate(b):
        lo = D(x["threshold"]); hi = D(b[n+1]["threshold"]) if n+1 < len(b) else i
        if i > lo: t += (min(i, hi) - lo) * D(x["rate"])
    return q(t)
def lito(i):
    l = r["low_income_tax_offset"]; o = D(l["max_offset"])
    for s in l["taper_segments"]:
        lo, hi = D(s["from"]), D(s["to"])
        if i > lo: o -= (min(i, hi) - lo) * D(s["rate"])
    return q(max(o, D(0)))
def levy(i):
    m = r["medicare_levy"]; t = D(m["low_income_threshold"])
    return q(min(i * D(m["rate"]), max(i - t, D(0)) * D(m["shade_in_rate"])))
w = D("13290")
print("v2 minus v1: gross", D("72150")-D("71400"), "withheld", w-D("13100"), "allowance", D("650"))
print("2024-25 v2 minus 2023-24: gross", D("72150")-D("66900"), "withheld", w-D("11850"))
for name, i in (("A allowance already in gross", D("72150")), ("B allowance separate", D("72800"))):
    t, o, m = tax(i), lito(i), levy(i); net = max(t - o, D(0))
    print(f"{name}: income {i} tax {t} LITO {o} net {net} levy {m} | "
          f"withheld less net tax {w-net} | withheld less net tax and levy {w-net-m}")
