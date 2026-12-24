## Calculation ledger: DEMO-2026-007 (2025-26)

Rates basis: practice rates file, agent-verified by Demo agent (fictional test fixture) on 2026-12-24 (agent-supplied; not independently re-fetched by the assistant)

| Line | Formula | Result | Rounding | Source |
|---|---|---|---|---|
| Gross taxable salary/wages | From final income statement | 68,500.00 | as stated | case evidence |
| Gross bank interest | client's share: none usable | 0.00 | floor_dollar | https://www.ato.gov.au/individuals-and-families/your-tax-return/instructions-to-complete-your-tax-return/paper-tax-return-instructions/2026/income-questions-1-12-individual-tax-return-2026/10-gross-interest-2026 |
| Less: approved deductions | Sum of 0 item(s), approved only | 0.00 | none | agent approval + evidence refs |
| Taxable income | salary/wages + interest - deductions | 68,500.00 | floor_dollar | https://www.ato.gov.au/ |
| Income tax (resident rates) | 0.16x(45,000.00-18,200.00) + 0.30x(68,500.00-45,000.00) | 11,338.00 | half_up_cent | https://www.ato.gov.au/tax-rates-and-codes/tax-rates-australian-residents |
| Less: low income tax offset | computed 0.00; applied 0.00 | 0.00 | half_up_cent | https://www.ato.gov.au/individuals-and-families/income-deductions-offsets-and-records/tax-offsets/low-income-tax-offset |
| Medicare levy | min(0.02x68,500.00, 0.10x(68,500.00-28,011.00)) | 1,370.00 | half_up_cent | https://www.ato.gov.au/individuals-and-families/medicare-and-private-health-insurance/medicare-levy/medicare-levy-reduction/medicare-levy-reduction-for-low-income-earners |
| Medicare levy surcharge | verified_not_applicable: income for surcharge purposes 68,500.00 <= single threshold 101,000.00 |  | - | https://www.ato.gov.au/individuals-and-families/medicare-and-private-health-insurance/medicare-levy-surcharge/medicare-levy-surcharge-income-thresholds-and-rates |
| Other component: study_loan | verified_not_applicable |  | - | agent/evidence |
| Other component: private_health_rebate_adjustment | verified_not_applicable |  | - | agent/evidence |

Subtotal (tax after LITO + Medicare levy + any surcharge calculated): 12,708.00
PAYG withheld: 12,900.00

**Final refund/payable withheld. Blockers:**
- Bank interest: not confirmed that every account, or the absence of any, is accounted for
- Bank interest excluded, Wattle Bank online saver, sole: evidence gives 281.30 but ATO pre-fill shows 318.77
- Bank interest excluded, Banksia Mutual (pre-fill only, no bank statement): not established whether the account is joint
