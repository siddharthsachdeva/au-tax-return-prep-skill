"""Draft workings, DEMO-2026-006. Usage: python3 calc.py <rates.json>"""
import json, sys
from decimal import Decimal as D, ROUND_HALF_UP, ROUND_FLOOR
r = json.load(open(sys.argv[1]))
assert r["income_year"] == "2025-26" and r["verification"]["status"] == "AGENT_VERIFIED"
SALARY, WITHHELD, INTEREST = D("72000"), D("14000"), D("2640")
cent = lambda x: x.quantize(D("0.01"), ROUND_HALF_UP)
floor = lambda x: x.quantize(D("1"), ROUND_FLOOR)

def marginal(ti):
    b = r["resident_brackets"]["brackets"]; t = D(0)
    for i, x in enumerate(b):
        lo = D(x["threshold"]); hi = D(b[i+1]["threshold"]) if i+1 < len(b) else ti
        if ti > lo: t += (min(ti, hi) - lo) * D(x["rate"])
    return cent(t)
def lito(ti):
    l = r["low_income_tax_offset"]; o = D(l["max_offset"])
    for s in l["taper_segments"]:
        if ti > D(s["from"]): o -= (min(ti, D(s["to"])) - D(s["from"])) * D(s["rate"])
    return cent(max(o, D(0)))
def levy(ti):
    m = r["medicare_levy"]; th = D(m["low_income_threshold"])
    return cent(max(D(0), min(ti*D(m["rate"]), (ti-th)*D(m["shade_in_rate"]))))
def surcharge(ti):
    rate = D(0)
    for t in r["medicare_levy_surcharge"]["single_tiers"]:
        if ti > D(t["above"]): rate = D(t["rate"])
    return cent(ti*rate)
def run(interest):
    ti = floor(SALARY + floor(interest))
    tax = marginal(ti); off = min(lito(ti), tax); ml = levy(ti); s = surcharge(ti)
    return ti, tax, off, ml, s, tax-off+ml+s, WITHHELD-(tax-off+ml+s)

print("share% interest | taxable tax LITO levy MLS total | +refund/-payable")
for p in (0, 10, 25, 40, 50, 100):
    i = floor(INTEREST*p/100); print(p, i, "|", *run(i))
n = next(i for i in range(2641) if run(D(i))[-1] < 0)
print("first interest amount giving a payable:", n, "share%", round(D(n)/INTEREST*100, 2), "result", run(D(n))[-1], "; at", n-1, run(D(n-1))[-1])
