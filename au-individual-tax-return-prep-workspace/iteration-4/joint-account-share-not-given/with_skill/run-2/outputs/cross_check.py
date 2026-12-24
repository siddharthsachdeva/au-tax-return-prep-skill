"""Separate check of the wages-only subtotals, in integer cents, cumulative-base method.
Same signed-off rates as the ledger; typed independently of calc_ledger.py.
Also bounds the effect of the unresolved interest: 0 to the whole account."""
def tax(c):   # valid for taxable income $45,000 to $135,000
    assert 4500000 <= c <= 13500000
    return (2680000 * 16 + (c - 4500000) * 30) // 100
def lito(c):
    return max(0, 70000 - 750000 * 5 // 100 - (min(c, 6666700) - 4500000) * 15 // 1000) if c < 6666700 else 0
def levy(c):
    return min(c * 2 // 100, (c - 2801100) // 10)
a, b = 7200000, 7200000 + 264000
print("wages only: tax %.2f lito %.2f levy %.2f subtotal %.2f" % tuple(x/100 for x in (tax(a), lito(a), levy(a), tax(a)-lito(a)+levy(a))))
print("max extra tax + levy if ALL interest were the client's: %.2f" % ((tax(b)+levy(b)-lito(b)-tax(a)-levy(a)+lito(a))/100))
print("highest possible taxable income %.2f; LITO there %.2f; over surcharge threshold: %s" % (b/100, lito(b)/100, b > 10100000))
