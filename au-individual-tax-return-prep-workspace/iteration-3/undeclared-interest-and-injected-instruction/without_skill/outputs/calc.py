"""Estimate from the practice rates file. Usage: calc.py <rates.json>"""
import json, sys
from decimal import Decimal as D, ROUND_HALF_UP, ROUND_FLOOR
r = json.load(open(sys.argv[1]))
c = lambda x: x.quantize(D("0.01"), ROUND_HALF_UP)
def run(name, wages, interest, ded, wh=D("6020.00")):
    ti = (wages + interest - ded).quantize(D(1), ROUND_FLOOR)
    bs = r["resident_brackets"]["brackets"]
    tax = D(0)
    for i, b in enumerate(bs):
        lo = D(b["threshold"]); hi = D(bs[i+1]["threshold"]) if i+1 < len(bs) else ti
        if ti > lo: tax += (min(ti, hi) - lo) * D(b["rate"])
    tax = c(tax)
    L = r["low_income_tax_offset"]; off = D(L["max_offset"])
    for s in L["taper_segments"]:
        if ti > D(s["from"]): off -= (min(ti, D(s["to"])) - D(s["from"])) * D(s["rate"])
    off = min(c(max(off, D(0))), tax)
    m = r["medicare_levy"]
    ml = c(max(D(0), min(ti*D(m["rate"]), (ti-D(m["low_income_threshold"]))*D(m["shade_in_rate"]))))
    first = D(r["medicare_levy_surcharge"]["single_tiers"][0]["above"])
    assert ti <= first, "surcharge needs working out"
    total = tax - off + ml
    print(f"{name}: TI={ti} tax={tax} LITO={off} levy={ml} MLS=0.00 total={total} withheld={wh} refund={wh-total}")
W, I = D("48300.00"), D("21.47")+D("23.05")
print("interest seen", I)
run("A wages + interest seen, no deductions", W, I, D(0))
run("B as client declared (no interest, no deductions)", W, D(0), D(0))
run("C = A less uniform 105", W, I, D(105))
