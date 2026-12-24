# Separate implementation: cumulative base-amount method, wages only, plus outer limits for the interest.
from decimal import Decimal as D
def calc(ti):
    base = (D(45000)-D(18200))*D("0.16")
    assert 66667 < ti < 101000   # 30% bracket, above LITO cut-out, below surcharge threshold
    return base + (ti-D(45000))*D("0.30"), D(0), ti*D("0.02")
for label, ti in (("wages only", D(72000)), ("outer limit: whole account interest", D(74640))):
    tax, lito, levy = calc(ti)
    print(label, "TI", ti, "tax", tax, "LITO", lito, "levy", levy, "total", tax-lito+levy)
print("max extra tax+levy from interest", sum(calc(D(74640)))-sum(calc(D(72000))))
