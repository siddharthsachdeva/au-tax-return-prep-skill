"""Draft workings DEMO-2026-006. Usage: python3 workings.py <rates.json>"""
import json, sys
from decimal import Decimal as D, ROUND_HALF_UP, ROUND_FLOOR
r = json.load(open(sys.argv[1]))
assert r["income_year"] == "2025-26" and r["verification"]["status"] == "AGENT_VERIFIED"
c = lambda x: x.quantize(D("0.01"), ROUND_HALF_UP)
fl = lambda x: x.quantize(D(1), ROUND_FLOOR)
WAGES, WITHHELD, INTEREST = D("72000.00"), D("14000.00"), D("2640.00")

def calc(share):
    interest = fl(INTEREST * share / 100)
    ti = fl(WAGES + interest)
    b = [(D(x["threshold"]), D(x["rate"])) for x in r["resident_brackets"]["brackets"]]
    tax = D(0)
    for i, (t, rate) in enumerate(b):
        top = b[i+1][0] if i+1 < len(b) else ti
        tax += max(D(0), min(ti, top) - t) * rate
    tax = c(tax)
    l = r["low_income_tax_offset"]; lito = D(l["max_offset"])
    for s in l["taper_segments"]:
        lito -= max(D(0), min(ti, D(s["to"])) - D(s["from"])) * D(s["rate"])
    lito = min(tax, c(max(D(0), lito)))
    m = r["medicare_levy"]
    levy = c(min(ti*D(m["rate"]), max(D(0), ti-D(m["low_income_threshold"]))*D(m["shade_in_rate"])))
    mls = D(0)
    for t in r["medicare_levy_surcharge"]["single_tiers"]:
        if ti > D(t["above"]): mls = c(ti*D(t["rate"]))
    total = tax - lito + levy + mls
    return interest, ti, tax, lito, levy, mls, total, WITHHELD - total

if __name__ == "__main__":
    print("share% interest taxable tax LITO levy MLS total  refund(+)/payable(-)")
    for s in (0, 10, 20, 25, 30, 40, 50, 100):
        v = calc(D(s)); print(s, *v)
        # independent closed-form check for this income range
        assert v[6] == c(D(4288) + (v[1]-45000)*D("0.30") + v[1]*D("0.02"))
    print("last whole-dollar interest giving a refund:",
          max(i for i in range(2641) if WITHHELD - (D(4288)+(D(27000)+i)*D("0.3")+(D(72000)+i)*D("0.02")) >= 0))
