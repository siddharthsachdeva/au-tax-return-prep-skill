from decimal import Decimal as D
v1g,v1t,v1a=D("71400.00"),D("13100.00"),D("0.00")
v2g,v2t,v2a=D("72150.00"),D("13290.00"),D("650.00")
print("gross diff", v2g-v1g); print("tax diff", v2t-v1t); print("allow diff", v2a-v1a)
print("gross diff minus allowance diff", (v2g-v1g)-(v2a-v1a))
print("v2 gross + allowance (if allowance separate)", v2g+v2a)
