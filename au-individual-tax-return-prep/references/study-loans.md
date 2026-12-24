# Study and training loans

Read this whenever the client has, or might have, a HELP or other study or training support loan. The repayment is worked out on the tax return and added to the bill, so a missed loan turns an apparent refund into a debt.

## What to establish

1. **Is there a loan?** Compare the client's answer with every document: payslips with a study loan or STSL amount, ATO loan account records, ATO pre-fill. "No", "I think it's paid off" and a blank are not the same. If a document contradicts the answer, **ask the agent**.
2. **The balance**, from the client's ATO loan account, with an evidence reference. The script refers the case to the agent if the balance is less than the calculated repayment.
3. **Repayment income.** This is more than taxable income. Add:
   - reportable fringe benefits and reportable super, from **every** employer
   - net investment losses, including net rental losses
   - exempt foreign employment income

   The last two are outside version one, so confirm there are none.
4. **Spouse or dependants.** A client with low family income may not have to repay. Version one doesn't calculate that: refer it to the agent.

## Use the selected year's method

**The method changed, not just the rates.** Up to 2024-25, one rate applied to the whole repayment income. From 2025-26, most people are charged only on the part above the threshold. Using the wrong year's method can change the answer by thousands of dollars.

Take the rule only from the signed-off rates file for that year. If the file has no study loan rule, the repayment is **unresolved**: ask the agent to add and check it. Don't fill it in from memory or borrow another year's rule.

## Tax withheld for the loan

If the client told the employer about the loan, extra tax was probably withheld. It is **already inside** the tax withheld on the income statement, and it doesn't reduce the loan during the year. So:
- credit the withholding once, in full
- don't subtract it from the loan balance or from the repayment
- a payslip showing it is evidence of a loan, not of the repayment amount

Voluntary repayments don't reduce the compulsory repayment while a balance remains.

## Still outside scope: flag it

Overseas levy and worldwide income, clients with a spouse or dependants, a balance smaller than the repayment, and requests to defer or amend a repayment.

## The `study_loan` block in case_inputs.json

```json
"study_loan": {
  "has_loan": true,
  "balance": "27400.00",
  "evidence": "04/loan_account.md",
  "other_repayment_income_confirmed_none": true
}
```

- `has_loan`: `false` only when the client or agent has said so **and** no document contradicts it. Use `null` if it isn't settled.
- `other_repayment_income_confirmed_none`: `true` when investment losses and exempt foreign employment income are ruled out.
- Reportable fringe benefits and super come from the `medicare` block.
- If repayment income is below the year's first threshold, no repayment is due, even if the loan or balance isn't settled.
- **A missing block withholds the refund figure.** Blank is not "no loan".

## Starting points

- Thresholds and rates: https://www.ato.gov.au/tax-rates-and-codes/study-and-training-support-loans-rates-and-repayment-thresholds
- Compulsory repayments: https://www.ato.gov.au/individuals-and-families/study-and-training-support-loans/compulsory-repayments
