import json, sys
from decimal import Decimal as D, ROUND_HALF_UP, ROUND_FLOOR
r = json.load(open(sys.argv[1]))
c = lambda x: x.quantize(D('0.01'), ROUND_HALF_UP)
fl = lambda x: x.quantize(D('1'), ROUND_FLOOR)
def tiered(ti):
    b = r['resident_brackets']['brackets']; t = D(0)
    for i, x in enumerate(b):
        lo = D(x['threshold']); hi = D(b[i+1]['threshold']) if i+1 < len(b) else ti
        if ti > lo: t += (min(ti, hi) - lo) * D(x['rate'])
    return c(t)
def lito(ti):
    l = r['low_income_tax_offset']; o = D(l['max_offset'])
    for s in l['taper_segments']:
        if ti > D(s['from']): o -= (min(ti, D(s['to'])) - D(s['from'])) * D(s['rate'])
    return c(max(o, D(0)))
def medicare(ti):
    m = r['medicare_levy']
    return c(min(ti*D(m['rate']), max(D(0), ti-D(m['low_income_threshold']))*D(m['shade_in_rate'])))
def mls(ti):
    rate = D(0)
    for t in r['medicare_levy_surcharge']['single_tiers']:
        if ti > D(t['above']): rate = D(t['rate'])
    return c(ti*rate)
def run(name, interest, credit):
    ti = fl(D('99800') + fl(interest))
    t, l, m, s = tiered(ti), lito(ti), medicare(ti), mls(ti)
    tot = max(t-l, D(0))+m+s
    cr = D('22900')+credit
    print(f'{name}: interest {interest} -> {fl(interest)}; TI {ti}; tax {t}; LITO {l}; ML {m}; MLS {s}; total {tot}; credits {cr}; payable(+)/refund(-) {tot-cr}')
gross_td = D('227.90')+D('201.00')
print('TD gross', gross_td, '| 47% of it', gross_td*D('0.47'))
run('DRAFT RETURN', D('1312.45')+gross_td, D('201'))
run('Check: wages only', D(0), D(0))
run('Check: net TD interest used (wrong), credit kept', D('1312.45')+D('227.90'), D('201'))
run('Check: TI exactly 101,000 (illustration)', D('1200'), D('201'))
