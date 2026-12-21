## Calculation ledger: DEMO-2025-002 (2024-25)

Rates basis: practice rates file, agent-verified by Demo agent (fictional test fixture) on 2026-12-21 (agent-supplied; not independently re-fetched by the assistant)

| Line | Formula | Result | Rounding | Source |
|---|---|---|---|---|
| Gross taxable salary/wages | From final income statement | 48,300.00 | as stated | case evidence |
| Less: approved deductions | Sum of 2 item(s), approved only | 0.00 | none | agent approval + evidence refs |
| Taxable income | gross - deductions | 48,300.00 | floor_dollar | https://www.ato.gov.au/ |
| Income tax (resident rates) | 0.16x(45,000.00-18,200.00) + 0.30x(48,300.00-45,000.00) | 5,278.00 | half_up_cent | https://www.ato.gov.au/tax-rates-and-codes/tax-rates-australian-residents |
| Less: low income tax offset | computed 275.50; applied 275.50 | 275.50 | half_up_cent | https://www.ato.gov.au/ |
| Medicare levy | min(0.02x48,300.00, 0.10x(48,300.00-27,222.00)) | 966.00 | half_up_cent | https://www.ato.gov.au/ |
| Medicare levy surcharge (screen) | income for MLS purposes 48,344.52 <= single threshold 97,000.00 |  | - | https://www.ato.gov.au/ |
| Other component: other_income_bank_interest | unresolved_outside_v1 |  | - | agent/evidence |
| Other component: study_loan_HELP | unresolved |  | - | agent/evidence |
| Other component: deductions_review | unresolved |  | - | agent/evidence |

Subtotal (tax after LITO + Medicare levy): 5,968.50
PAYG withheld: 6,020.00

**Final refund/payable withheld. Blockers:**
- Deduction not agent-approved, excluded: Uniform (cafe-branded polo shirts x3), client-listed
- Deduction not agent-approved, excluded: Phone (personal phone, roster messaging), client-listed
- Component unresolved: other_income_bank_interest (unresolved_outside_v1)
- Component unresolved: study_loan_HELP (unresolved)
- Component unresolved: deductions_review (unresolved)
