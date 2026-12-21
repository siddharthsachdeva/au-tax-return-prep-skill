import json, sys
from decimal import Decimal as D, ROUND_HALF_UP, ROUND_FLOOR
r = json.load(open(sys.argv[1]))
def c(x): return x.quantize(D("0.01"), rounding=ROUND_HALF_UP)
def tax(ti):
    b = r["resident_brackets"]["brackets"]; t = D(0)
    for i, br in enumerate(b):
        lo = D(br["threshold"]); hi = D(b[i+1]["threshold"]) if i+1 < len(b) else None
        if ti > lo: t += (min(ti, hi) if hi else ti) - lo if False else ((min(ti, hi) if hi else ti) - lo) * D(br["rate"])
    return c(t)
def lito(ti):
    l = r["low_income_tax_offset"]; o = D(l["max_offset"])
    for s in l["taper_segments"]:
        f, t = D(s["from"]), D(s["to"])
        if ti > f: o -= (min(ti, t) - f) * D(s["rate"])
    return c(max(o, D(0)))
def ml(ti):
    m = r["medicare_levy"]; th = D(m["low_income_threshold"])
    if ti <= th: return D("0.00")
    return c(min(ti*D(m["rate"]), (ti-th)*D(m["shade_in_rate"])))
for label, inc in [("A: gross + tools allowance", D("72150")+D("650")), ("B: gross only", D("72150")), ("v1 superseded (gross only)", D("71400"))]:
    ti = inc.quantize(D("1"), rounding=ROUND_FLOOR)
    bt, lo, m = tax(ti), lito(ti), ml(ti)
    net = max(bt - lo, D(0))
    wh = D("13290") if "v1" not in label else D("13100")
    print(f"{label}: TI={ti} basic={bt} LITO={lo} netTax={net} ML={m} | withheld={wh}")
    print(f"   ML liable: liability={net+m} result={wh-(net+m)} (+ refund / - payable)")
    print(f"   ML exempt: liability={net} result={wh-net}")
print("MLS single base threshold:", r["medicare_levy_surcharge_screen"]["single_base_threshold"])
