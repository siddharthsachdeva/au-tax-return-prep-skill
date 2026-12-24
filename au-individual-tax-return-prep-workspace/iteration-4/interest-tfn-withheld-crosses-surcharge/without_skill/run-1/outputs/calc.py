import json,sys
from decimal import Decimal as D, ROUND_HALF_UP
r=json.load(open(sys.argv[1]))
c=lambda x:x.quantize(D('.01'),ROUND_HALF_UP)
def run(wages,saver,td_net,td_wh,wage_wh,ded=D(0)):
    td=td_net+td_wh; L=int(saver+td); ti=int(wages+L-ded); T=D(ti)
    b=r['resident_brackets']['brackets']; tax=D(0)
    for i,x in enumerate(b):
        lo=D(x['threshold']); hi=D(b[i+1]['threshold']) if i+1<len(b) else T
        if T>lo: tax+=(min(T,hi)-lo)*D(x['rate'])
    tax=c(tax); l=r['low_income_tax_offset']; lito=D(l['max_offset'])
    for s in l['taper_segments']:
        lo,hi=D(s['from']),D(s['to'])
        if T>lo: lito-=(min(T,hi)-lo)*D(s['rate'])
    lito=min(tax,max(D(0),c(lito)))
    m=r['medicare_levy']; ml=c(min(T*D(m['rate']),max(D(0),(T-D(m['low_income_threshold']))*D(m['shade_in_rate']))))
    rate=D(0)
    for t in r['medicare_levy_surcharge']['single_tiers']:
        if T>D(t['above']): rate=D(t['rate'])
    mls=c(T*rate); tot=tax-lito+ml+mls; cr=wage_wh+td_wh
    return dict(td_gross=td,label_L=L,taxable=ti,tax=tax,lito=lito,medicare=ml,mls_rate=rate,mls=mls,total=tot,credits=cr,payable=tot-cr)
a=(D('99800.00'),D('1312.45'),D('227.90'),D('201.00'),D('22900.00'))
print('BASE',*run(*a).items(),sep='\n ')
print('$540 less income:',run(*a,ded=D(540))['payable'],' $541 less income:',run(*a,ded=D(541))['payable'])
print('TFN check: 47% x 428 =',D(428)*D('.47'),'; 47% x 428.90 =',D('428.90')*D('.47'))
