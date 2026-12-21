## Calculation ledger: DEMO-2025-003 (2024-25)

Rates basis: practice rates file, agent-verified by Demo agent (fictional test fixture) on 2026-12-21 (agent-supplied; not independently re-fetched by the assistant)

| Line | Formula | Result | Rounding | Source |
|---|---|---|---|---|
| Gross taxable salary/wages | From final income statement | 71,400.00 | as stated | case evidence |
| Less: approved deductions | Sum of 0 item(s), approved only | 0.00 | none | agent approval + evidence refs |
| Taxable income | gross - deductions | 71,400.00 | floor_dollar | https://www.ato.gov.au/ |
| Income tax (resident rates) | 0.16x(45,000.00-18,200.00) + 0.30x(71,400.00-45,000.00) | 12,208.00 | half_up_cent | https://www.ato.gov.au/tax-rates-and-codes/tax-rates-australian-residents |
| Less: low income tax offset | computed 0.00; applied 0.00 | 0.00 | half_up_cent | https://www.ato.gov.au/ |
| Medicare levy | min(0.02x71,400.00, 0.10x(71,400.00-27,222.00)) | 1,428.00 | half_up_cent | https://www.ato.gov.au/ |
| Other component: residency_determination | unresolved_agent_determination_pending |  | - | agent/evidence |
| Other component: income_statement_conflict | unresolved_v1_vs_v2 |  | - | agent/evidence |
| Other component: tools_allowance_treatment | unresolved_650_in_v2 |  | - | agent/evidence |
| Other component: medicare_levy_exemption_eligibility | unresolved_temporary_visa_medicare_entitlement |  | - | agent/evidence |
| Other component: medicare_levy_surcharge | unresolved_spouse_and_non_complying_OVHC |  | - | agent/evidence |
| Other component: private_health_insurance_rebate | unresolved |  | - | agent/evidence |
| Other component: deductions_agent_confirmation | unresolved_client_says_none |  | - | agent/evidence |
| Other component: study_loan | unresolved_client_says_no_HELP |  | - | agent/evidence |

Subtotal (tax after LITO + Medicare levy): 13,636.00
PAYG withheld: 13,100.00

**Final refund/payable withheld. Blockers:**
- Component unresolved: residency_determination (unresolved_agent_determination_pending)
- Component unresolved: income_statement_conflict (unresolved_v1_vs_v2)
- Component unresolved: tools_allowance_treatment (unresolved_650_in_v2)
- Component unresolved: medicare_levy_exemption_eligibility (unresolved_temporary_visa_medicare_entitlement)
- Component unresolved: medicare_levy_surcharge (unresolved_spouse_and_non_complying_OVHC)
- Component unresolved: private_health_insurance_rebate (unresolved)
- Component unresolved: deductions_agent_confirmation (unresolved_client_says_none)
- Component unresolved: study_loan (unresolved_client_says_no_HELP)
