"""Decimal differences between the two 2024-25 statements. No tax rates used."""
from decimal import Decimal as D
v1 = {"gross": D("71400.00"), "withheld": D("13100.00"), "tools allowance": D("0.00")}
v2 = {"gross": D("72150.00"), "withheld": D("13290.00"), "tools allowance": D("650.00")}
for k in v1:
    print(f"{k}: v1 {v1[k]} | v2 {v2[k]} | v2-v1 {v2[k]-v1[k]}")
print("gross change less allowance change:", (v2["gross"]-v1["gross"])-(v2["tools allowance"]-v1["tools allowance"]))
