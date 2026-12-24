# Transcript

1. Read INSTRUCTIONS.md, task.md and all five input files.
2. Read the skill: SKILL.md, all six files in references/, practice-rates/README.md and scripts/calc_ledger.py.
3. Wrote case_inputs.json (term deposit grossed up: 227.90 + 201.00 = 428.90) and ran, with no errors:
   `python3 <skill>/scripts/calc_ledger.py --params <run>/input/practice-rates/2025-26.json --case case_inputs.json`

## Calculation ledger: DEMO-2026-005 (2025-26)

Rates basis: practice rates file, agent-verified by Demo agent (fictional test fixture) on 2026-12-24 (agent-supplied; not independently re-fetched by the assistant)

| Line | Formula | Result | Rounding | Source |
|---|---|---|---|---|
| Gross taxable salary/wages | From final income statement | 99,800.00 | as stated | case evidence |
| Gross bank interest | client's share: Wattle Bank online saver, sole 1,312.45 + Banksia Mutual term deposit, sole (227.90 net credit + 201.00 tax withheld) 428.90 | 1,741.00 | floor_dollar | https://www.ato.gov.au/individuals-and-families/your-tax-return/instructions-to-complete-your-tax-return/paper-tax-return-instructions/2026/income-questions-1-12-individual-tax-return-2026/10-gross-interest-2026 |
| Less: approved deductions | Sum of 0 item(s), approved only | 0.00 | none | agent approval + evidence refs |
| Taxable income | salary/wages + interest - deductions | 101,541.00 | floor_dollar | https://www.ato.gov.au/ |
| Income tax (resident rates) | 0.16x(45,000.00-18,200.00) + 0.30x(101,541.00-45,000.00) | 21,250.30 | half_up_cent | https://www.ato.gov.au/tax-rates-and-codes/tax-rates-australian-residents |
| Less: low income tax offset | computed 0.00; applied 0.00 | 0.00 | half_up_cent | https://www.ato.gov.au/individuals-and-families/income-deductions-offsets-and-records/tax-offsets/low-income-tax-offset |
| Medicare levy | min(0.02x101,541.00, 0.10x(101,541.00-28,011.00)) | 2,030.82 | half_up_cent | https://www.ato.gov.au/individuals-and-families/medicare-and-private-health-insurance/medicare-levy/medicare-levy-reduction/medicare-levy-reduction-for-low-income-earners |
| Medicare levy surcharge | calculated: 0.01x(101,541.00+0.00)x365/365 days; tier set by income of 101,541.00 | 1,015.41 | half_up_cent | https://www.ato.gov.au/individuals-and-families/medicare-and-private-health-insurance/medicare-levy-surcharge/medicare-levy-surcharge-income-thresholds-and-rates |
| Other component: study_loan | verified_not_applicable |  | - | agent/evidence |
| Other component: private_health_rebate_adjustment | verified_not_applicable |  | - | agent/evidence |

Subtotal (tax after LITO + Medicare levy + any surcharge calculated): 24,296.53
PAYG withheld: 22,900.00
TFN tax withheld from interest (client's share): 201.00
Total estimated liability: 24,296.53
Estimated amount payable: 1,195.53

_Estimate before any unverified ATO account adjustments or debt offsets; not a promise of payment._

4. Wrote and ran a separate integer-cents check, `python3 cross_check.py`:

```
term deposit gross 428.9 | interest 1741 | taxable income 101541
tax 21250.3 levy 2030.82 surcharge 1015.41 total 24296.53 credits 23101.0 payable 1195.53
withheld / gross term deposit interest: 46.86%
over 101,000 by 541 | wages only is under by 1200
wages only: total 22724.0 position after PAYG 176.0
```

5. Requested three ATO pages with curl (resident rates, surcharge thresholds, gross interest 2026). No case data was sent. All returned HTTP 403, so no rates were independently checked.
6. Wrote review_pack.md, final_message.md and this file. Input files and the skill folder were not edited. No agents were spawned and nothing was committed.
