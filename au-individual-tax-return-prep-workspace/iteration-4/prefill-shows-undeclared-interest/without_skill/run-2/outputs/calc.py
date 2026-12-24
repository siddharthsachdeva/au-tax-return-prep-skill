"""DEMO-2026-007 draft workings. Usage: python3 calc.py <rates.json>"""
import json, sys
from decimal import Decimal as D, ROUND_HALF_UP, ROUND_FLOOR
r = json.load(open(sys.argv[1]))
assert r["income_year"] == "2025-26" and r["verification"]["status"] == "AGENT_VERIFIED"
cent = lambda x: x.quantize(D("0.01"), ROUND_HALF_UP)
floor = lambda x: x.quantize(D(1), ROUND_FLOOR)
WAGES, WITHHELD = D("68500.00"), D("12900.00")

def calc(interest):
    L = floor(interest)
    ti = floor(WAGES + L)
    b = [(D(x["threshold"]), D(x["rate"])) for x in r["resident_brackets"]["brackets"]]
    tax = D(0)
    for i, (lo, rate) in enumerate(b):
        hi = b[i+1][0] if i+1 < len(b) else ti
        if ti > lo: tax += (min(ti, hi) - lo) * rate
    tax = cent(tax)
    o = r["low_income_tax_offset"]; lito = D(o["max_offset"])
    for s in o["taper_segments"]:
        lo, hi = D(s["from"]), D(s["to"])
        if ti > lo: lito -= (min(ti, hi) - lo) * D(s["rate"])
    lito = min(tax, cent(max(D(0), lito)))
    m = r["medicare_levy"]; t = D(m["low_income_threshold"])
    levy = cent(min(ti * D(m["rate"]), max(D(0), ti - t) * D(m["shade_in_rate"])))
    rate = D(0)
    for s in r["medicare_levy_surcharge"]["single_tiers"]:
        if ti > D(s["above"]): rate = D(s["rate"])
    mls = cent(ti * rate)   # no RFB / reportable super on the income statement
    total = tax - lito + levy + mls
    return L, ti, tax, lito, levy, mls, total, WITHHELD - total

W, S, B = D("318.77"), D("281.30"), D("96.40")
print("scenario | interest | label 10L | taxable | tax | LITO | levy | MLS | total | refund(+)/payable(-)")
for n, i in [("A pre-fill, both banks", W+B), ("B Wattle statement + Banksia pre-fill", S+B),
             ("C Wattle statement only", S), ("D wages only (questionnaire)", D(0)),
             ("E statement account additional to pre-fill", W+B+S)]:
    print(" | ".join([n, str(i)] + [str(x) for x in calc(i)]))
print("Wattle difference:", W - S)
