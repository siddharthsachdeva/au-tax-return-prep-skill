gross=62000.00; withheld=10500.00; ded=480.00
ti=gross-ded
def tax(x):
    b=[(18200,0),(45000,.16),(135000,.30),(190000,.37),(float('inf'),.45)]
    t=0;lo=0
    for hi,r in b:
        if x>lo: t+=(min(x,hi)-lo)*r
        lo=hi
    return t
def lito(x):
    if x<=37500: return 700
    if x<=45000: return 700-0.05*(x-37500)
    if x<=66667: return max(0,325-0.015*(x-45000))
    return 0
t=tax(ti); l=lito(ti); net=max(0,t-l); ml=0.02*ti
print(f"TI {ti:.2f}\nGross tax {t:.2f}\nLITO {l:.2f}\nNet tax after LITO {net:.2f}\nMedicare levy {ml:.2f}\nTotal liability {net+ml:.2f}\nWithheld {withheld:.2f}\nRefund {withheld-net-ml:.2f}")
