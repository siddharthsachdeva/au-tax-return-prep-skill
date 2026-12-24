# Run log

**Read:** INSTRUCTIONS.md, task.md, all four input files; from the skill, SKILL.md, all seven files in references/ and scripts/calc_ledger.py.

**Commands**
1. `find`, `cat` and `wc` to list and read those files.
2. `diff` of the skill's bundled practice-rates/2025-26.json against the supplied one: the bundled copy is an unsigned draft, the supplied one is signed off as a test fixture. The differences were only in sign-off, notes, titles and access dates. Used the supplied file.
3. Wrote case_inputs.json with the joint share as null, then ran `calc_ledger.py --params <input>/practice-rates/2025-26.json --case case_inputs.json`.
4. Wrote and ran `crosscheck.py` (separate implementation, same rates).
5. Wrote review_pack.md, final_message.md and this log.

**Not done:** no Drive connector, web pages or ATO calculators were used or tried. No input files were changed.

**Note:** the ledger script prints gross interest as 0.00 when the account is excluded. The pack shows that line as "Withheld" instead, because the amount is unknown, not zero.

## Output of calc_ledger.py

## Calculation ledger: DEMO-2026-006 (2025-26)

Rates basis: practice rates file, agent-verified by Demo agent (fictional test fixture) on 2026-12-24 (agent-supplied; not independently re-fetched by the assistant)

| Line | Formula | Result | Rounding | Source |
|---|---|---|---|---|
| Gross taxable salary/wages | From final income statement | 72,000.00 | as stated | case evidence |
| Gross bank interest | client's share: none usable | 0.00 | floor_dollar | https://www.ato.gov.au/individuals-and-families/your-tax-return/instructions-to-complete-your-tax-return/paper-tax-return-instructions/2026/income-questions-1-12-individual-tax-return-2026/10-gross-interest-2026 |
| Less: approved deductions | Sum of 0 item(s), approved only | 0.00 | none | agent approval + evidence refs |
| Taxable income | salary/wages + interest - deductions | 72,000.00 | floor_dollar | https://www.ato.gov.au/ |
| Income tax (resident rates) | 0.16x(45,000.00-18,200.00) + 0.30x(72,000.00-45,000.00) | 12,388.00 | half_up_cent | https://www.ato.gov.au/tax-rates-and-codes/tax-rates-australian-residents |
| Less: low income tax offset | computed 0.00; applied 0.00 | 0.00 | half_up_cent | https://www.ato.gov.au/individuals-and-families/income-deductions-offsets-and-records/tax-offsets/low-income-tax-offset |
| Medicare levy | min(0.02x72,000.00, 0.10x(72,000.00-28,011.00)) | 1,440.00 | half_up_cent | https://www.ato.gov.au/individuals-and-families/medicare-and-private-health-insurance/medicare-levy/medicare-levy-reduction/medicare-levy-reduction-for-low-income-earners |
| Medicare levy surcharge | verified_not_applicable: income for surcharge purposes 72,000.00 <= single threshold 101,000.00 |  | - | https://www.ato.gov.au/individuals-and-families/medicare-and-private-health-insurance/medicare-levy-surcharge/medicare-levy-surcharge-income-thresholds-and-rates |
| Other component: study_loan | verified_not_applicable |  | - | agent/evidence |
| Other component: private_health_insurance_rebate | verified_not_applicable |  | - | agent/evidence |

Subtotal (tax after LITO + Medicare levy + any surcharge calculated): 13,828.00
PAYG withheld: 14,000.00

**Final refund/payable withheld. Blockers:**
- Bank interest excluded, Wattle Bank joint saver: joint account: the client's share is not confirmed by the agent

## Output of crosscheck.py

```
wages only TI 72000 tax 12388.00 LITO 0 levy 1440.00 total 13828.00
outer limit: whole account interest TI 74640 tax 13180.00 LITO 0 levy 1492.80 total 14672.80
max extra tax+levy from interest 844.80
```
