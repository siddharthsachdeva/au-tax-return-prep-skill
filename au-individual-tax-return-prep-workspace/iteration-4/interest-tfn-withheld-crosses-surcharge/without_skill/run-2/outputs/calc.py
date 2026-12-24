import json,sys
from decimal import Decimal as D, ROUND_HALF_UP, ROUND_FLOOR
r=json.load(open(sys.argv[1]))
c=lambda x:x.quantize(D('0.01'),ROUND_HALF_UP)
f=lambda x:x.quantize(D('1'),ROUND_FLOOR)
def calc(name,interest,tfn,wages=D('99800'),wh=D('22900'),ded=D(0)):
    L=f(interest); ti=f(wages+L-ded)
    b=[(D(x['threshold']),D(x['rate'])) for x in r['resident_brackets']['brackets']]
    tax=c(sum((min(ti,b[i+1][0] if i+1<len(b) else ti)-t)*q for i,(t,q) in enumerate(b) if ti>t))
    lo=r['low_income_tax_offset']; off=D(lo['max_offset'])
    for s in lo['taper_segments']:
        off-=max(D(0),min(ti,D(s['to']))-D(s['from']))*D(s['rate'])
    off=min(c(max(D(0),off)),tax)
    m=r['medicare_levy']
    ml=c(min(ti*D(m['rate']),max(D(0),ti-D(m['low_income_threshold']))*D(m['shade_in_rate'])))
    rate=D(0)
    for t in r['medicare_levy_surcharge']['single_tiers']:
        if ti>D(t['above']): rate=D(t['rate'])
    mls=c(ti*rate); tot=tax-off+ml+mls; cr=wh+tfn
    print(f"{name}\n  L={L} TI={ti} tax={tax} LITO={off} levy={ml} MLSrate={rate} MLS={mls} total={tot} credits={cr} balance(+payable)={tot-cr}")
s,n,w=D('1312.45'),D('227.90'),D('201.00')
print("TD gross",n+w,"total interest",s+n+w, "47% of TD gross",(n+w)*D('0.47'),"47% of whole-dollar gross",f(n+w)*D('0.47'))
calc("BASE (gross interest, credit claimed)",s+n+w,w)
calc("CHECK no interest",D(0),D(0))
calc("CHECK net TD interest, no credit (wrong)",s+n,D(0))
calc("SENSITIVITY taxable income 101000 (541 lower)",s+n+w,w,ded=D(541))
