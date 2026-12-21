# Independent cross-check (separate implementation, hand-coded from the same practice rates values; reads no files)
from decimal import Decimal as D, ROUND_FLOOR, ROUND_HALF_UP
c=D('0.01')
gross=D('62000.00'); ded=D('480.00'); payg=D('10500.00')
ti=(gross-ded).quantize(D('1'),rounding=ROUND_FLOOR)
# tax via cumulative-base method: base tax at 45,000 = (45000-18200)*0.16
base=(D('45000')-D('18200'))*D('0.16')
tax=(base+(ti-D('45000'))*D('0.30')) if D('45000')<ti<=D('135000') else None
lito=D('700')-(D('45000')-D('37500'))*D('0.05')-(ti-D('45000'))*D('0.015')
lito=max(D('0'),min(lito,tax)).quantize(c,ROUND_HALF_UP)
ml=min(ti*D('0.02'),(ti-D('27222'))*D('0.10')).quantize(c,ROUND_HALF_UP)
liab=tax-lito+ml
print('TI',ti,'tax',tax.quantize(c),'base@45k',base,'LITO',lito,'ML',ml,'liability',liab.quantize(c),'refund',(payg-liab).quantize(c))
