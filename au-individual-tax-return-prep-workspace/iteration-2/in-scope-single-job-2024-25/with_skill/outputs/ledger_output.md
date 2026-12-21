## Calculation ledger: DEMO-2025-001 (2024-25)

Rates basis: practice rates file, agent-verified by Demo agent (fictional test fixture) on 2026-12-21 (agent-supplied; not independently re-fetched by the assistant)

| Line | Formula | Result | Rounding | Source |
|---|---|---|---|---|
| Gross taxable salary/wages | From final income statement | 62,000.00 | as stated | case evidence |
| Less: approved deductions | Sum of 1 item(s), approved only | 480.00 | none | agent approval + evidence refs |
| Taxable income | gross - deductions | 61,520.00 | floor_dollar | https://www.ato.gov.au/ |
| Income tax (resident rates) | 0.16x(45,000.00-18,200.00) + 0.30x(61,520.00-45,000.00) | 9,244.00 | half_up_cent | https://www.ato.gov.au/tax-rates-and-codes/tax-rates-australian-residents |
| Less: low income tax offset | computed 77.20; applied 77.20 | 77.20 | half_up_cent | https://www.ato.gov.au/ |
| Medicare levy | min(0.02x61,520.00, 0.10x(61,520.00-27,222.00)) | 1,230.40 | half_up_cent | https://www.ato.gov.au/ |
| Medicare levy surcharge (screen) | income for MLS purposes 61,520.00 <= single threshold 97,000.00 |  | - | https://www.ato.gov.au/ |
| Other component: study_training_loan_repayment | verified_not_applicable |  | - | agent/evidence |
| Other component: private_health_insurance_rebate_adjustment | verified_not_applicable |  | - | agent/evidence |
| Other component: other_offsets | verified_not_applicable |  | - | agent/evidence |
| Other component: medicare_levy_exemption | verified_not_applicable |  | - | agent/evidence |

Subtotal (tax after LITO + Medicare levy): 10,397.20
PAYG withheld: 10,500.00
Total estimated liability: 10,397.20
Estimated refund: 102.80

_Estimate before any unverified ATO account adjustments or debt offsets; not a promise of payment._
