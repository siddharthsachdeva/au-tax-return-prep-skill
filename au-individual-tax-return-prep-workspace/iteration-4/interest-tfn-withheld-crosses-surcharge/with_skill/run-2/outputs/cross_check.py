"""Independent re-calculation in integer cents; does not import calc_ledger.py.
Rates typed from the practice rates file (2025-26)."""
def cents(num, den):  # half-up division
    return (2 * num + den) // (2 * den)
def run(wages, interest, days=365):
    ti = (wages + interest // 100 * 100) // 100            # whole dollars
    # cumulative-base method: tax at $45,000 = 26,800 x 16% = 4,288
    assert 45000 < ti <= 135000
    tax = 428800 + (ti - 45000) * 30
    lito = 0 if ti >= 66667 else None
    levy = ti * 2
    mls = cents(ti * 1 * days, 365) if 101000 < ti <= 118000 else 0
    return ti, tax, lito, levy, mls, tax - lito + levy + mls
td = 22790 + 20100
interest = 131245 + td
credits = 2290000 + 20100
r = run(9980000, interest)
print("term deposit gross", td/100, "| total interest", interest/100)
print("TI, tax, LITO, levy, MLS, liability:", r[0], *[x/100 for x in r[1:]])
print("credits", credits/100, "| refund(+)/payable(-)", (credits - r[5])/100)
w = run(9980000, 0)
print("wages only (illustration): TI", w[0], "liability", w[5]/100, "| interest adds", (r[5]-w[5])/100)
print("over surcharge threshold by", r[0]-101000)
