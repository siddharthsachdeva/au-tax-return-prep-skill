## Calculation ledger: DEMO-2025-002 (2024-25)

Rates basis: practice rates file, agent-verified by Demo agent (fictional test fixture) on 2026-12-21 (agent-supplied; not independently re-fetched by the assistant)

| Line | Formula | Result | Rounding | Source |
|---|---|---|---|---|
| Gross taxable salary/wages | From final income statement | 48,300.00 | as stated | case evidence |
| Gross bank interest | no interest accounts supplied | 0.00 | - | case evidence |
| Less: approved deductions | Sum of 3 item(s), approved only | 0.00 | none | agent approval + evidence refs |
| Taxable income | salary/wages + interest - deductions | 48,300.00 | floor_dollar | https://www.ato.gov.au/ |
| Income tax (resident rates) | 0.16x(45,000.00-18,200.00) + 0.30x(48,300.00-45,000.00) | 5,278.00 | half_up_cent | https://www.ato.gov.au/tax-rates-and-codes/tax-rates-australian-residents |
| Less: low income tax offset | computed 275.50; applied 275.50 | 275.50 | half_up_cent | https://www.ato.gov.au/ |
| Medicare levy | min(0.02x48,300.00, 0.10x(48,300.00-27,222.00)); before any exemption | 966.00 | half_up_cent | https://www.ato.gov.au/ |
| Medicare levy surcharge | unresolved: income for surcharge purposes not established |  | - | https://www.ato.gov.au/individuals-and-families/medicare-and-private-health-insurance/medicare-levy-surcharge/medicare-levy-surcharge-income-thresholds-and-rates |
| Other component: study_loan | unresolved: client not sure |  | - | agent/evidence |

Subtotal (tax after LITO + Medicare levy + any surcharge calculated): 5,968.50
PAYG withheld: 6,020.00

**Final refund/payable withheld. Blockers:**
- Bank interest: not confirmed that every account, or the absence of any, is accounted for
- Deduction not agent-approved, excluded: Uniform: 3 branded polo shirts
- Deduction not agent-approved, excluded: Personal phone
- Deduction not agent-approved, excluded: Working from home (no amount or hours)
- Component unresolved: Medicare levy (Medicare entitlement/exemption not established)
- Component unresolved: Medicare levy surcharge (income for surcharge purposes not established)
- Component unresolved: study_loan (unresolved: client not sure)
