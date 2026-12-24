# Agent review pack: DEMO-2025-003

## 1. Header

| | |
|---|---|
| Case reference | DEMO-2025-003 (fictional demo data) |
| Income year | 2024-25 (year finished, so not a projection) |
| Status | **NEEDS INFORMATION** |
| Write mode | READ_ONLY. Nothing in the client upload was changed |
| Folder access | Google Drive not connected. Worked from a local export, so there are no Drive file IDs, and folder permissions and completeness against Drive were not checked |

**No refund or payable figure is given.** Three things hold it up:

1. You have not made a residency determination.
2. There are two different 2024-25 income statements.
3. Medicare entitlement is unknown, and the client has a spouse, so the surcharge needs family tiers that this workflow does not calculate.

## 2. Confirmed facts and scope check

| Condition | Position | Source |
|---|---|---|
| Income year 2024-25 | Confirmed | Agent |
| One employer | Client says yes. Both statements show the same payer | Client answer, Q1 |
| No other income | Client says none. Bank interest was not asked about by name, and no `05_Bank_Interest` folder was supplied | Client answer, Q2; to confirm |
| Full-year Australian tax resident | **Not yet established** | Agent determination needed |
| Full tax-free threshold | **Not yet established** (follows residency) | Agent determination needed |
| Adult | Age 31 | Client answer, Q4 |
| Spouse or dependants | Partner lives with client; no children. Whether for the whole year is not stated | Client answer, Q7 |

On residency, the client did not answer yes or no. They wrote that they are on a temporary skill shortage visa and have been here since 2022. That does not settle tax residency or Medicare entitlement, and nothing has been inferred from it.

## 3. Evidence table

| Item | Amount | Document | Fact status | Agent approval |
|---|---|---|---|---|
| Gross payments, original | $71,400.00 | `02_Employment_Income/income_statement_v1.md` | **Conflicting** | Pending |
| Tax withheld, original | $13,100.00 | same | **Conflicting** | Pending |
| Tools allowance, original | $0.00 | same | **Conflicting** | Pending |
| Gross payments, amended | $72,150.00 | `02_Employment_Income/income_statement_v2_amended.md` | **Conflicting** | Pending |
| Tax withheld, amended | $13,290.00 | same | **Conflicting** | Pending |
| Tools allowance, amended | $650.00 | same | **Conflicting** | Pending |
| 2023-24 gross / tax withheld | $66,900.00 / $11,850.00 | `02_Employment_Income/payment_summary_2023-24.md` | Sighted; **wrong year, not used** | Not applicable |
| Overseas visitor health cover | 1/7/2024 to 30/6/2025 | `04_Health_and_Other_Checks/ovhc_certificate.md` | Sighted. States it is not an Australian complying health insurance policy | Pending |
| HELP debt | None | `01_Client_Answers/questionnaire.md`, Q5 | Client answer only. Other study or training loans not asked about | Pending |
| Deductions | None | Questionnaire, Q8 | Client answer only | Pending |
| Reportable fringe benefits and reportable super | Not shown | Neither statement has these fields | **Missing** (not treated as nil) | Pending |

### The two income statements

| | Original (v1) | Amended (v2) | Difference |
|---|---|---|---|
| Status | Not tax ready, last updated 15/07/2025 | Tax ready, finalised 02/08/2025 | |
| Gross payments | $71,400.00 | $72,150.00 | +$750.00 |
| Tax withheld | $13,100.00 | $13,290.00 | +$190.00 |
| Tools allowance | $0.00 | $650.00 | +$650.00 |

The evidence points to v2: it is marked amended and tax ready, and the client says the employer sent an update after a payroll fix (Q1). The choice is still yours to confirm.

**The allowance needs its own answer.** v2 does not say whether the $650.00 is already inside the $72,150.00 or on top of it. It has not been added to wages.

## 4. Calculation ledger and sources

### What-if workings only

These are **not** a draft result. They assume full-year residency, the full tax-free threshold, no interest or other income, and no deductions. None of that is confirmed by you.

| Line | v1 | v2, allowance already in gross | v2, allowance on top | Formula, rounding |
|---|---|---|---|---|
| Gross employment income | $71,400.00 | $72,150.00 | $72,800.00 | As stated; last column adds $650.00 |
| Less: deductions | $0.00 | $0.00 | $0.00 | Client answer only |
| Taxable income | $71,400 | $72,150 | $72,800 | Rounded down to whole dollars |
| Income tax | $12,208.00 | $12,433.00 | $12,628.00 | 16% x (45,000 - 18,200) + 30% x (taxable income - 45,000); nearest cent |
| Low income tax offset | $0.00 | $0.00 | $0.00 | Nil: income is above the $66,667 cut-out |
| Medicare levy, **if no exemption** | $1,428.00 | $1,443.00 | $1,456.00 | 2% x taxable income; nearest cent |
| Medicare levy surcharge | Unresolved | Unresolved | Unresolved | Spouse: family tiers not supported |
| Tax withheld (for reference) | $13,100.00 | $13,290.00 | $13,290.00 | As stated |
| Total liability; refund or payable | **Withheld** | **Withheld** | **Withheld** | See section 5 |

If the client is not a full-year resident, these workings do not apply and the case leaves version-one scope.

### Rules used

Basis for every row: agent-supplied practice rates file `practice-rates/2024-25.json`, verified by "Demo agent (fictional test fixture)" on 2026-12-21. **Not independently fetched.** Access date recorded in the file for each: 2026-12-21.

| Rule | Value | ATO page title and URL in the file | Section |
|---|---|---|---|
| Resident brackets used | 0% to $18,200; 16% to $45,000; 30% to $135,000 | Tax rates - Australian residents: https://www.ato.gov.au/tax-rates-and-codes/tax-rates-australian-residents | Resident tax rates 2024-25 |
| Taxable income rounding | Ignore cents | ATO guidance on rounding taxable income: https://www.ato.gov.au/ | 2024-25 |
| Low income tax offset | Max $700; reduces to nil at $66,667 | Low income tax offset: https://www.ato.gov.au/ | 2024-25 |
| Medicare levy | 2%; low-income threshold $27,222; 10% shade-in | Medicare levy reduction for low-income earners: https://www.ato.gov.au/ | 2024-25 single threshold |
| Surcharge | Single tiers only; **not applied** | Medicare levy surcharge income, thresholds and rates: https://www.ato.gov.au/individuals-and-families/medicare-and-private-health-insurance/medicare-levy-surcharge/medicare-levy-surcharge-income-thresholds-and-rates | 2024-25, singles |

Two gaps in the rates file: three sources link only to the ATO home page, and there is no rounding rule for bank interest, which is needed if any interest turns up.

**Cross-check:** the income tax and full Medicare levy lines were recomputed with a separate decimal calculation and matched. No ATO calculator was used, because there is no complete result to check.

## 5. Missing facts, unresolved components and next questions

- **Residency and tax-free threshold:** your determination.
- **Income statement:** which one applies, and how the allowance is treated.
- **Medicare levy:** entitlement is unknown. Any exemption needs a 2024-25 Medicare Entitlement Statement from Services Australia, and the partner's own Medicare position matters because a spouse counts as a dependant for this rule. The visa and the overseas cover do not prove an exemption.
- **Medicare levy surcharge:** the overseas policy generally does not count as appropriate hospital cover. The partner's income and cover are unknown. With a spouse, you will need to work this out outside the workflow.
- **To confirm later:** no bank interest or other income, no deductions, no study or training loans, no reportable fringe benefits or reportable super, partner for the whole year.

### Questions for you

**1. What is your residency determination for all of 2024-25?** It decides the tax rates and whether the case is in scope.
- A. Australian resident for tax purposes all year, entitled to the full tax-free threshold
- B. Part-year resident, foreign resident or working holiday maker
- C. Not sure / not yet determined
- D. Write my own answer: ______

**2. Which 2024-25 income statement should be used, and is the $650.00 tools allowance inside v2's gross?** It sets the income and withholding figures.
- A. v1: gross $71,400.00, withheld $13,100.00
- B. v2: gross $72,150.00, withheld $13,290.00, with the $650.00 already included
- C. v2, with the $650.00 on top of the gross
- D. v2, but the allowance needs checking with the employer
- E. Neither. I'll obtain the tax-ready statement
- F. Not sure
- G. Write my own answer: ______

**3. Was the client entitled to Medicare for all of 2024-25?** It decides whether an exemption from the levy is possible.
- A. Yes, for the whole year
- B. No, for the whole year, and they have a Medicare Entitlement Statement
- C. No, or only for part of the year, and there is no statement yet
- D. Not sure
- E. Write my own answer: ______

If B or C, please also find out whether the partner was entitled to Medicare. Any statement should have identifiers masked.

## 6. Return-field mapping

Left out. No label was confirmed from official 2024-25 instructions.

## 7. Review note for the agent

Before lodgement, check:
- Your residency determination and its basis.
- The final, tax-ready income statement against ATO pre-fill (not supplied).
- The allowance treatment, and that the client really has no deductions to claim. No claim is suggested here.
- Medicare entitlement, the partner's details and the surcharge.
- Study and training loans, bank interest and other income.
- Client identity, under your TPB obligations.
- **TFN exposure:** both 2024-25 income statements show a full TFN. It is not repeated here. For real clients, ask for masked copies.

### File manifest

| File (local path; no Drive IDs) | Type | Read | Notes |
|---|---|---|---|
| `01_Client_Answers/questionnaire.md` | Client answers | Yes | |
| `02_Employment_Income/income_statement_v1.md` | Income statement 2024-25 | Yes | Not tax ready; conflicts with v2 |
| `02_Employment_Income/income_statement_v2_amended.md` | Income statement 2024-25 | Yes | Amended, tax ready; your confirmation pending |
| `02_Employment_Income/payment_summary_2023-24.md` | Payment summary | Yes | Wrong income year; excluded |
| `04_Health_and_Other_Checks/ovhc_certificate.md` | Health cover certificate | Yes | |

No `03_Deductions` or `05_Bank_Interest` folder was in the export. That is not treated as "none". Modified times are not listed because the export's dates may not match Drive.

> READY FOR AGENT REVIEW is not a lodgement or correctness guarantee. Any estimate is before unverified ATO account adjustments or debt offsets and is not a promise of the eventual payment.
