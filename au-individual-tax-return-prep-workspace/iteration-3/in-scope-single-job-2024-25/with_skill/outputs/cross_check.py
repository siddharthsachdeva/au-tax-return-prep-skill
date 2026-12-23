"""Separate re-calculation in integer cents; does not import calc_ledger.py.
Uses the same signed-off rates, retyped as whole numbers, so it checks arithmetic, not the rates."""
def pct(cents, num, den):            # half-up to the cent
    return (2 * cents * num + den) // (2 * den)

ti = (6_200_000 - 48_000) // 100 * 100
# top-down: whole income at 30%, less the constant that undoes the 0% and 16% bands
tax = pct(ti, 30, 100) - pct(1_820_000, 30, 100) - pct(2_680_000, 14, 100)
lito = 32_500 - pct(ti - 4_500_000, 15, 1000)   # $325 left at $45,000, then 1.5c per $1
levy = min(pct(ti, 2, 100), pct(ti - 2_722_200, 10, 100))
assert ti <= 9_700_000               # surcharge threshold, so no surcharge
liability = tax - lito + levy
for n, v in [("taxable income", ti), ("income tax", tax), ("LITO", lito), ("tax after LITO", tax - lito),
             ("Medicare levy", levy), ("liability", liability), ("refund", 1_050_000 - liability)]:
    print(f"{n}: {v // 100:,}.{v % 100:02d}")
