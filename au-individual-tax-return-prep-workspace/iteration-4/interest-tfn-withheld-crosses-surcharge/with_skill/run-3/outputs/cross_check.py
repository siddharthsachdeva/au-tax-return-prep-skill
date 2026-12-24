"""Separate implementation in whole cents, using cumulative bracket bases. Reads rates from the practice file."""
import json, sys
from fractions import Fraction as F
p = json.load(open(sys.argv[1]))
def cents(x): return int(x * 100 + F(1, 2))
def run(salary, interest, credits):
    ti = int(salary) + int(interest)          # both whole dollars here
    b = [(int(x["threshold"]), F(x["rate"])) for x in p["resident_brackets"]["brackets"]]
    base = 0
    for i, (t, r) in enumerate(b):            # base tax at bottom of the bracket
        if i + 1 == len(b) or ti <= b[i + 1][0]:
            tax = cents(base + (ti - t) * r); break
        base += (b[i + 1][0] - t) * r
    assert ti > 66667                          # LITO fully tapered out
    m = p["medicare_levy"]; levy = cents(ti * F(m["rate"]))
    assert levy < (ti - int(m["low_income_threshold"])) * F(m["shade_in_rate"]) * 100
    rate = max([F(t["rate"]) for t in p["medicare_levy_surcharge"]["single_tiers"] if ti > int(t["above"])], default=F(0))
    mls = cents(ti * rate)
    tot = tax + levy + mls
    print(f"TI {ti} tax {tax/100:.2f} levy {levy/100:.2f} MLS {mls/100:.2f} total {tot/100:.2f} net {(credits*100-tot)/100:.2f}")
td = F("227.90") + F("201.00"); tot = F("1312.45") + td
print("Term deposit gross", float(td), "total interest", float(tot))
print("Case:"); run(99800, tot, 23101)
print("Comparison only, wages without interest:"); run(99800, 0, 22900)
