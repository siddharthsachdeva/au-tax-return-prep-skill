"""Separate implementation (cumulative-base method, integer cents). Not the skill's script.
Rates typed from the signed-off practice file. Wages-only subtotal, plus effect of interest."""
def tax_c(ti):   # ti whole dollars, 45,001-135,000 band; base = 16% of 26,800
    assert 45000 < ti <= 135000
    return 428800 + (ti - 45000) * 30
def lito_c(ti):
    assert ti > 45000
    return max(0, 32500 - (ti - 45000) * 1.5)
def levy_c(ti):
    return min(ti * 2, (ti - 28011) * 10)
def total(ti): return tax_c(ti) - lito_c(ti) + levy_c(ti)
b = 68500
print("tax", tax_c(b)/100, "lito", lito_c(b)/100, "levy", levy_c(b)/100, "subtotal", total(b)/100)
for name, cents in [("Wattle, bank statement", 28130), ("Wattle, pre-fill", 31877),
                    ("Statement + Banksia pre-fill", 28130+9640), ("All pre-fill", 31877+9640)]:
    d = cents // 100
    print(f"{name}: {cents/100:.2f} -> whole dollars {d}; extra tax and levy {(total(b+d)-total(b))/100:.2f}")
print("Wattle difference", (31877-28130)/100)
