# Independent decimal cross-check (does not import calc_ledger.py). Rates typed from the agent-supplied practice rates file.
from decimal import Decimal as D, ROUND_HALF_UP
ti = D("48300")
tax = (min(ti, D("45000")) - D("18200")) * D("0.16") + max(ti - D("45000"), 0) * D("0.30")
lito = D("700") - (D("45000") - D("37500")) * D("0.05") - (min(ti, D("66667")) - D("45000")) * D("0.015")
lito = max(lito, D(0)); lito_used = min(lito, tax)
ml = min(ti * D("0.02"), (ti - D("27222")) * D("0.10"))
q = lambda x: x.quantize(D("0.01"), ROUND_HALF_UP)
sub = q(tax) - q(lito_used) + q(ml)
print("tax", q(tax), "lito", q(lito_used), "medicare", q(ml), "subtotal", sub)
print("PAYG 6020.00 minus subtotal (wages-only, illustrative):", D("6020.00") - sub)
print("interest sighted Jan-Jun 2025:", D("21.47") + D("23.05"))
print("wages + sighted interest:", D("48300.00") + D("21.47") + D("23.05"))
print("client phone list 960 vs debits sighted 3x80:", D("80")*3)
