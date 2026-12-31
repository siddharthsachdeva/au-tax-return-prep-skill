# Calculation inputs and ledger

## Inputs to confirm or extract

Pause dependent calculations until each input is either established or explicitly flagged.

1. **Income year**, and whether it has finished. A year still in progress produces a labelled **projection**, not a completed return.
2. The **agent's determinations**: full-year tax residency, full tax-free threshold entitlement, and relevant age information. Never infer residency from citizenship, visa or address.
3. **Scope confirmation**: every employer accounted for, and no other income except Australian bank interest and dividends.
4. From the **final income statement or PAYG payment summary**: gross taxable salary/wages and PAYG tax withheld. Check the document's year, its final/corrected status and, where applicable, its "tax ready" status.
   - **Bank interest** (`references/interest.md`): every account, the client's share, and any TFN tax withheld.
   - **Dividends** (`references/dividends.md`): every holding, a statement for each payment, and the franking credits.
5. **Separate fields** for allowances, reportable fringe benefits, reportable employer super contributions and unusual payments. Identify each one; don't add them blindly to gross wages. Keep ordinary employer super separate from taxable salary.
6. **Deductions**: agent-approved itemised deductions with evidence references and a total, or an explicit agent confirmation of none. Ask about work/private-use apportionment and reimbursements where relevant. For working from home, see `references/working-from-home.md`.
7. **Medicare and related facts** (`references/medicare.md`): entitlement or exemption, spouse/dependants, days without hospital cover, reportable fringe benefits and super, and study loans (`references/study-loans.md`), as needed to settle every applicable component. A simple case doesn't make these irrelevant.

### Evidence quality checks

Detect duplicate documents, corrected statements, conflicting totals, unreadable figures, receipts from another year, and amounts in the wrong units (for example cents vs dollars). Ask the agent to resolve material conflicts. Never choose the most favourable figure.

## Ledger lines

For each line, show the **inputs, formula, result, rounding applied and source/evidence reference**.

| # | Line | Notes |
|---|---|---|
| 1 | Gross taxable salary/wages | From the final statement for each employer, each with an evidence reference |
| 1a | Gross bank interest | The client's share of each account, before TFN tax withheld, with an evidence reference |
| 1b | Dividends and franking credits | The client's share: unfranked, franked and franking credits, each on its own line |
| 2 | Less: approved deductions total | Line items reconciled to the total, agent-approved only |
| 2a | Less: working-from-home deduction | Fixed-rate method, recorded hours and agent-approved only |
| 3 | Taxable income | Salary/wages + interest + dividends + franking credits - deductions. Apply the verified rounding rule for taxable income |
| 4 | Income tax on taxable income | The verified year's resident brackets |
| 5 | Less: low income tax offset | Within its verified limits and treatment (for example, it can't reduce tax below nil or be refundable, if that is what the year's rules say) |
| 6 | Medicare levy | Verified rate plus any verified low-income reduction or shade-in. Don't apply a flat percentage automatically. |
| 6a | Medicare levy surcharge | Calculated for a single client with no dependants; otherwise *not applicable* or *unresolved* |
| 6b | Study loan repayment | Set by repayment income, using the selected year's method |
| 7 | Other required components | Each one marked *calculated*, *verified not applicable*, or *unresolved / outside v1* |
| 8 | Total estimated liability | **Only** when every required component is resolved |
| 9 | Less: PAYG withholding, TFN tax withheld from interest or dividends, and franking credits | Shown separately. No double counting |
| 10 | Estimated refund (or amount payable) | **Only** if the case is complete enough |

If any material component is unresolved, show the verified lines and the blocker, and **don't** present a final net refund or debt figure. Leave out line 9 and any tax subtotal: see "When the result is withheld" in `references/review-pack.md`.

## Arithmetic

- Use `scripts/calc_ledger.py`, or other local code using decimal arithmetic. Never rely on language-model arithmetic for money.
- The script needs Python 3.10 or newer and no extra packages. If `python3` isn't found, as on some Windows computers, try `python`.
- The script contains **no rates**. Pass it the signed-off practice rates file for the selected year (`practice-rates/<year>.json`). It stops if the file isn't `AGENT_VERIFIED`, or if any value or source is missing.
- Apply the ATO rounding rule relevant to each field or calculation. Don't impose one generic rounding method everywhere. If a rounding rule hasn't been verified, say so in the ledger.
- If no calculation tool is available, organise the figures and formulas and state that the numbers are unverified.

Run it like this:

```bash
python3 scripts/calc_ledger.py --params practice-rates/2024-25.json --case case_inputs.json
```

`case_inputs.json` shape:

```json
{
  "case_reference": "CASE-0001",
  "income_year": "2025-26",
  "gross_salary_wages": "65000.00",
  "approved_deductions": [{"description": "Union fees", "amount": "450.00", "evidence": "fileId / page 1", "agent_approved": true}],
  "payg_withheld": "11000.00",
  "interest": {"all_accounts_confirmed": true, "accounts": []},
  "dividends": {"all_holdings_confirmed": true, "dividends": []},
  "medicare": {
    "spouse_or_dependants": false,
    "levy_exemption": "none",
    "exemption_evidence": null,
    "exemption_agent_approved": null,
    "days_without_hospital_cover": 365,
    "reportable_fringe_benefits": "0.00",
    "reportable_super_contributions": "0.00",
    "other_mls_income_confirmed_none": true
  },
  "study_loan": {"has_loan": false},
  "other_components": {"private_health_insurance_rebate_adjustment": "verified_not_applicable"}
}
```

- Any `other_components` value other than `verified_not_applicable` or `calculated` blocks the final net figure.
- **`employment`** replaces `gross_salary_wages` and `payg_withheld` when there is more than one income statement: see `references/employment.md`.
- **`interest`** covers bank interest: each field is explained in `references/interest.md`. A missing block withholds the final figure, because blank is not "none".
- **`dividends`** covers shares in Australian companies: see `references/dividends.md`. A missing block withholds the final figure.
- **`working_from_home`** covers a fixed-rate claim: see `references/working-from-home.md`. Leave it out only when there is no such claim.
- **`study_loan`** covers HELP and similar loans: see `references/study-loans.md`. A missing block withholds the final figure.
- **`medicare`** settles both the levy and the surcharge. Each field is explained in `references/medicare.md`. Use `null` for anything not established: a missing block or fact blocks the final figure whenever it could change the answer. Don't repeat these items under `other_components`.

## Reconciliation and cross-checks

- Reconcile deduction line items to the total, and compare income and withholding with the final statement.
- Cross-check independently with an approved ATO calculator where it is accessible and applicable, or with a separately implemented calculation. Report which was done, or that neither was.
- A simple income-tax calculator alone doesn't verify a complete refund, so don't imply that it does.

## Stop and refer to the agent when

- Deductions exceed income, or a loss or special rule arises.
- Any out-of-scope income or circumstance appears.
- ATO sources conflict, or authority outside the allowed sites is needed.
