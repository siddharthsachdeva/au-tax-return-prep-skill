import json,sys
from decimal import Decimal as D, ROUND_HALF_UP, ROUND_FLOOR
r=json.load(open(sys.argv[1]))
c=lambda x:x.quantize(D('0.01'),ROUND_HALF_UP)
fl=lambda x:x.quantize(D('1'),ROUND_FLOOR)
W,PAYG=D('68500.00'),D('12900.00')
S={'A pre-fill, both banks':['318.77','96.40'],
'B statement for Wattle + Banksia pre-fill':['281.30','96.40'],
'C Wattle statement only':['281.30'],
'D wages only (questionnaire)':[],
'E statement account additional to pre-fill':['318.77','96.40','281.30']}
def tax(t):
    b=r['resident_brackets']['brackets'];x=D(0)
    for i,k in enumerate(b):
        hi=D(b[i+1]['threshold']) if i+1<len(b) else t
        x+=max(D(0),min(t,hi)-D(k['threshold']))*D(k['rate'])
    return c(x)
def lito(t):
    l=r['low_income_tax_offset'];x=D(l['max_offset'])
    for s in l['taper_segments']: x-=max(D(0),min(t,D(s['to']))-D(s['from']))*D(s['rate'])
    return c(max(D(0),x))
def ml(t):
    m=r['medicare_levy'];return c(max(D(0),min(t*D(m['rate']),(t-D(m['low_income_threshold']))*D(m['shade_in_rate']))))
for n,v in S.items():
    g=sum(map(D,v),D(0));t=fl(W+fl(g));gt=tax(t);lo=lito(t);nt=max(D(0),gt-lo);m=ml(t)
    assert t<=D(r['medicare_levy_surcharge']['single_tiers'][0]['above'])
    print(f"{n}: interest {g}->{fl(g)} taxable {t} tax {gt} LITO {lo} ML {m} MLS 0.00 total {nt+m} balance {PAYG-nt-m}")
