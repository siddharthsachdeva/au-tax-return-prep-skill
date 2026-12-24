# Employment income: one or more employers

Read this whenever there is more than one income statement, or any sign of a second employer. The tax rules don't change with a second job. The mistakes come from a missing employer, or from counting the same wages twice.

## What to establish

1. **Every employer.** Compare the client's answer with every document: income statements, payslips, bank credits, separation letters and any ATO pre-fill. A payer that appears in only one place is a question for the agent, not a detail to drop.
2. **A final statement from each.** It should be for the right year and marked tax ready or final. **Payslips, contracts and bank credits show that a job existed. They don't replace the income statement**, so don't build the year's income from them.
3. **Two statements from the same payer.** They could be:
   - separate jobs or payroll records: both count
   - an original and its correction: only the corrected one counts
   - a duplicate: count it once

   Overlapping periods, similar amounts and different issue dates are clues, not answers. Show both and **ask the agent**. Don't add them together, and don't choose the later or larger one.
4. **Special payments on leaving a job.** Look for lump sums A, B, D or E, unused leave, redundancy, back pay and employment termination payments. Some are taxed differently and some may already be inside gross. Version one doesn't calculate them: flag them for the agent.
5. **Reportable fringe benefits and super from every employer.** Add them across jobs. No single job may be near the Medicare levy surcharge threshold while the total is over it (`references/medicare.md`).

## Why two jobs often mean a bill

Each employer withholds tax as if its job were the only one. If the client claimed the tax-free threshold with more than one employer at the same time, too little is usually withheld. This doesn't change the tax on the return; it explains the result.

An income statement usually doesn't show whether the threshold was claimed. So in the pack, offer it as a **possible** reason to check with the client, never as a fact, unless a document or the client's answer supports it.

The full tax-free threshold applies **once** to the client's total income, not once per job. Don't calculate each job separately and add the results.

## Still outside scope: flag it

Lump sums and termination payments, working holiday maker or foreign employment income, income under an ABN, and personal services or labour-hire income reported in its own category.

## The `employment` block in case_inputs.json

Use it in place of `gross_salary_wages` and `payg_withheld`. Those two fields still work for a single employer, but the script refuses a file that has both.

```json
"employment": {
  "all_employers_confirmed": true,
  "statements": [
    {
      "payer": "Employer A",
      "evidence": "02/statement_a.pdf, page 1",
      "final": true,
      "special_payments": false,
      "same_payer_separate": null,
      "gross": "42000.00",
      "payg_withheld": "5400.00",
      "reportable_fringe_benefits": "0.00",
      "reportable_super_contributions": "0.00"
    }
  ]
}
```

- `all_employers_confirmed`: `true` only when the client or agent has confirmed the list and no document contradicts it.
- `final`: `true` for a tax ready or final statement.
- `special_payments`: `false` only when the statement shows none. Use `true` or `null` otherwise.
- `same_payer_separate`: needed only when a payer appears more than once. `true` after the agent confirms that the statements are separate and both count. If one replaces the other, enter only the one the agent chose.
- **Use `null` for anything not established.** The script leaves that statement out, names it and withholds the refund figure.
- In the `medicare` block, enter the client's **total** reportable fringe benefits and super. The script stops if a total is below what the statements show.

## Starting points

- Multiple jobs or change of job: https://www.ato.gov.au/individuals-and-families/jobs-and-employment-types/tax-free-threshold/multiple-jobs-or-change-of-job
- Income statement not tax ready: https://www.ato.gov.au/individuals-and-families/jobs-and-employment-types/working-as-an-employee/income-statements/income-statement-not-tax-ready
- Salary and wages: https://www.ato.gov.au/individuals-and-families/your-tax-return/instructions-to-complete-your-tax-return/mytax-instructions/2026/income/salary-wages-or-other-income-on-an-income-statement-or-payment-summary/salary-and-wages
