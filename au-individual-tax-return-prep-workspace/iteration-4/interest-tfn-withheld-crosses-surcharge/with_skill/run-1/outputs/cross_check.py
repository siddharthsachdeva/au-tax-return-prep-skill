"""Separate calculation in whole cents (integers). Rates typed from the practice rates file."""
def calc(ti, surcharge_days=365):
    bands = [(18200,45000,16),(45000,135000,30),(135000,190000,37),(190000,10**9,45)]
    tax = sum(max(0, min(ti,hi)-lo)*r for lo,hi,r in bands)          # dollars x percent = cents
    lito = 0 if ti >= 66667 else None                                # nil above the last taper point
    levy = min(ti*2, (ti-28011)*10)
    tier = 150 if ti>158000 else 125 if ti>118000 else 100 if ti>101000 else 0   # basis points
    mls = (ti*tier*surcharge_days*2 + 365*100) // (2*365*100)        # half-up cents
    return tax, lito, levy, mls
td = 22790 + 20100
interest = (131245 + td)//100
ti = (9980000 + interest*100)//100
tax,lito,levy,mls = calc(ti)
total = tax-lito+levy+mls
credits = 2290000+20100
print("term deposit gross", td/100, "| interest", interest, "| taxable income", ti)
print("tax", tax/100, "levy", levy/100, "surcharge", mls/100, "total", total/100, "credits", credits/100, "payable", (total-credits)/100)
print("withheld / gross term deposit interest: %.2f%%" % (20100/td*100))
print("over 101,000 by", ti-101000, "| wages only is under by", 101000-99800)
w = calc(99800); wt = w[0]-w[1]+w[2]+w[3]
print("wages only: total", wt/100, "position after PAYG", (2290000-wt)/100)
