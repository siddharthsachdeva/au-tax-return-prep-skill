import json, sys
from decimal import Decimal as D, ROUND_HALF_UP, ROUND_FLOOR
r = json.load(open(sys.argv[1]))
c = lambda x: x.quantize(D("0.01"), ROUND_HALF_UP)
gross, withheld, union = D("62000.00"), D("10500.00"), D("480.00")
ti = (gross - union).to_integral_value(ROUND_FLOOR)
br = r["resident_brackets"]["brackets"]; tax = D(0)
for i,b in enumerate(br):
    lo = D(b["threshold"]); hi = D(br[i+1]["threshold"]) if i+1 < len(br) else None
    if ti > lo: tax += (min(ti, hi) - lo if hi else ti - lo) * D(b["rate"])
tax = c(tax)
l = r["low_income_tax_offset"]; lito = D(l["max_offset"])
for s in l["taper_segments"]:
    f,t = D(s["from"]), D(s["to"])
    if ti > f: lito -= (min(ti,t)-f)*D(s["rate"])
lito = c(max(lito, D(0))); lito_used = min(lito, tax)
m = r["medicare_levy"]; full = ti*D(m["rate"]); shade = max(D(0),(ti-D(m["low_income_threshold"]))*D(m["shade_in_rate"]))
ml = c(min(full, shade))
mls_income = ti  # + RFBA 0 + RESC 0 + net invest loss 0
mls = D(0) if mls_income <= D(r["medicare_levy_surcharge_screen"]["single_base_threshold"]) else None
net = tax - lito_used + ml + (mls or 0)
print(f"taxable_income={ti}\ntax_on_ti={tax}\nlito={lito}\nlito_applied={lito_used}\nml_full={c(full)} ml_shade={c(shade)} ml={ml}\nmls_income={mls_income} mls={mls}\nnet_tax={net}\nwithheld={withheld}\nresult={withheld-net} (positive=refund)")
