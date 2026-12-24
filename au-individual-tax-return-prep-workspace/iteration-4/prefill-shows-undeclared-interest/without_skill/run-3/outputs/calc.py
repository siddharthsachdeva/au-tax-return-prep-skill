"""Draft calc for DEMO-2026-007. Usage: python3 calc.py <rates.json>"""
import json, sys
from decimal import Decimal as D, ROUND_HALF_UP, ROUND_FLOOR
r = json.load(open(sys.argv[1]))
assert r["income_year"] == "2025-26" and r["verification"]["status"] == "AGENT_VERIFIED"
c = lambda x: x.quantize(D("0.01"), ROUND_HALF_UP)
fl = lambda x: x.quantize(D("1"), ROUND_FLOOR)
WAGES, WITHHELD = D("68500.00"), D("12900.00")

def calc(interest):
    L = fl(interest); ti = fl(WAGES + L)
    b = r["resident_brackets"]["brackets"]; tax = D(0)
    for i, x in enumerate(b):
        lo = D(x["threshold"]); hi = D(b[i+1]["threshold"]) if i+1 < len(b) else ti
        tax += max(D(0), min(ti, hi) - lo) * D(x["rate"])
    tax = c(tax)
    o = r["low_income_tax_offset"]; lito = D(o["max_offset"])
    for s in o["taper_segments"]:
        lito -= max(D(0), min(ti, D(s["to"])) - D(s["from"])) * D(s["rate"])
    lito = min(tax, max(D(0), c(lito))) if ti < D(o["taper_segments"][-1]["to"]) else D("0.00")
    m = r["medicare_levy"]
    ml = c(min(ti * D(m["rate"]), max(D(0), ti - D(m["low_income_threshold"])) * D(m["shade_in_rate"])))
    rate = D(0)
    for t in r["medicare_levy_surcharge"]["single_tiers"]:
        if ti > D(t["above"]): rate = D(t["rate"])
    mls = c(ti * rate); total = tax - lito + ml + mls
    return L, ti, tax, lito, ml, mls, total, WITHHELD - total

print("scenario | L | taxable | tax | LITO | levy | MLS | total | refund(+)/payable(-)")
for n, i in [("A pre-fill both banks", D("318.77")+D("96.40")),
             ("B Wattle statement + Banksia pre-fill", D("281.30")+D("96.40")),
             ("C Wattle statement only", D("281.30")),
             ("D client answer: no interest", D(0))]:
    print(n, *calc(i), sep=" | ")
