"""Second implementation (whole cents, cumulative-base method), rates read from the same signed-off file.
Checks arithmetic only; does not verify the rates."""
import json, sys
from fractions import Fraction as F
p = json.load(open(sys.argv[1]))
ti, rfb, rsc, withheld = 111000, 0, 6000, 27000
cents = lambda x: F(int(x * 100 + F(1, 2)), 100)
b = [(F(x["threshold"]), F(x["rate"])) for x in p["resident_brackets"]["brackets"]]
base, bases = F(0), []
for i, (t, r) in enumerate(b):
    if i: base += (t - b[i-1][0]) * b[i-1][1]
    bases.append((t, r, base))
t, r, base = [x for x in bases if ti > x[0]][-1]
tax = cents(base + (ti - t) * r)
l = p["low_income_tax_offset"]
off = F(l["max_offset"]) - sum((min(ti, F(s["to"])) - F(s["from"])) * F(s["rate"]) for s in l["taper_segments"] if ti > F(s["from"]))
off = min(max(cents(off) if off > 0 else F(0), F(0)), tax)
m = p["medicare_levy"]
levy = cents(min(ti * F(m["rate"]), max(F(0), (ti - F(m["low_income_threshold"])) * F(m["shade_in_rate"]))))
mlsi = ti + rfb + rsc
rate = max([F(x["rate"]) for x in p["medicare_levy_surcharge"]["single_tiers"] if mlsi > F(x["above"])], default=F(0))
mls = cents((ti + rfb) * rate)
total = tax - off + levy + mls
for k, v in [("tax", tax), ("LITO", off), ("levy", levy), ("surcharge income", mlsi), ("surcharge rate", rate),
             ("surcharge", mls), ("liability", total), ("withheld - liability", withheld - total)]:
    print(f"{k}: {float(v):.4f}")
