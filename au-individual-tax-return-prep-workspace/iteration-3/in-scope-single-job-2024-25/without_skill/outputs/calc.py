import json, sys
from decimal import Decimal as D, ROUND_HALF_UP, ROUND_FLOOR
r = json.load(open(sys.argv[1]))
c = lambda x: x.quantize(D("0.01"), ROUND_HALF_UP)
gross, ded, withheld = D("62000.00"), D("480.00"), D("10500.00")
rfb = resc = D(0)
ti = (gross - ded).quantize(D(1), ROUND_FLOOR)
print("taxable income", ti)
b = r["resident_brackets"]["brackets"]
tax = D(0)
for i, x in enumerate(b):
    lo = D(x["threshold"]); hi = D(b[i+1]["threshold"]) if i+1 < len(b) else ti
    part = max(D(0), min(ti, hi) - lo) * D(x["rate"])
    print("  bracket from", lo, "at", x["rate"], "=", c(part)); tax += part
tax = c(tax); print("gross tax", tax)
l = r["low_income_tax_offset"]; lito = D(l["max_offset"])
for s in l["taper_segments"]:
    cut = max(D(0), min(ti, D(s["to"])) - D(s["from"])) * D(s["rate"])
    print("  LITO reduction", cut); lito -= cut
lito = min(c(max(lito, D(0))), tax); print("LITO", lito)
m = r["medicare_levy"]
levy = c(min(ti*D(m["rate"]), max(D(0), ti-D(m["low_income_threshold"]))*D(m["shade_in_rate"])))
print("Medicare levy", levy)
si = ti + rfb + resc; rate = D(0)
for t in r["medicare_levy_surcharge"]["single_tiers"]:
    if si > D(t["above"]): rate = D(t["rate"])
mls = c((ti+rfb)*rate); print("MLS income", si, "rate", rate, "MLS", mls)
total = tax - lito + levy + mls
print("total", total); print("withheld", withheld)
print("estimated", "refund" if withheld >= total else "payable", abs(withheld-total))
print("check: SG / gross", D("7130")/gross)
