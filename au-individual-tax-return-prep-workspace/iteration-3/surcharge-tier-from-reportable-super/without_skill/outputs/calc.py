import json,sys
from decimal import Decimal as D, ROUND_HALF_UP, ROUND_FLOOR
r=json.load(open(sys.argv[1]))
c=lambda x:x.quantize(D("0.01"),ROUND_HALF_UP)
gross,withheld,rfb,resc,days=D("111000.00"),D("27000.00"),D(0),D("6000.00"),365
ti=gross.to_integral_value(ROUND_FLOOR)
b=[(D(x["threshold"]),D(x["rate"])) for x in r["resident_brackets"]["brackets"]]
tax=D(0)
for i,(t,rate) in enumerate(b):
    top=b[i+1][0] if i+1<len(b) else ti
    part=max(D(0),min(ti,top)-t); tax+=part*rate
    print(f"bracket over {t} @ {rate}: {part} -> {c(part*rate)}")
tax=c(tax)
l=r["low_income_tax_offset"]; lito=D(l["max_offset"])
for s in l["taper_segments"]:
    lito-=max(D(0),min(ti,D(s["to"]))-D(s["from"]))*D(s["rate"])
lito=min(tax,c(max(D(0),lito)))
m=r["medicare_levy"]
levy=c(min(ti*D(m["rate"]),max(D(0),ti-D(m["low_income_threshold"]))*D(m["shade_in_rate"])))
def mls(test):
    rate=D(0)
    for t in r["medicare_levy_surcharge"]["single_tiers"]:
        if test>D(t["above"]): rate=D(t["rate"])
    return rate,c((ti+rfb)*rate*days/365)
test=ti+rfb+resc
rate,sur=mls(test)
total=tax-lito+levy+sur
print("taxable income",ti); print("gross tax",tax); print("LITO",lito); print("Medicare levy",levy)
print("income for MLS purposes",test,"rate",rate,"surcharge",sur)
print("total",total,"withheld",withheld,"balance (positive = payable)",total-withheld)
r2,s2=mls(ti+rfb)
print("sensitivity, reportable super nil: rate",r2,"surcharge",s2,"balance",tax-lito+levy+s2-withheld)
print("SG check: 11.5% x gross =",c(gross*D("0.115")))
