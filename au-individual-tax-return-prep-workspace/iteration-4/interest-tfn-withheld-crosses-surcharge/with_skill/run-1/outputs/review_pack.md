# Agent review pack: DEMO-2026-005

## 1. Header

- **Case reference:** DEMO-2026-005 (fictional demo data)
- **Income year:** 2025-26 (1 July 2025 to 30 June 2026, finished, so not a projection)
- **Status: READY FOR AGENT REVIEW**
- **Write mode:** READ_ONLY. The evidence was read from a local export of the upload folder and not changed. No Google Drive connector was available, so Drive file IDs, folder permissions and the completeness of the export were not verified.

**Draft result: estimated amount payable $1,195.53**

| | Amount |
|---|---|
| Taxable income | $101,541.00 |
| Total estimated liability | $24,296.53 |
| Less PAYG withheld from wages | $22,900.00 |
| Less TFN tax withheld from interest | $201.00 |
| **Estimated amount payable** | **$1,195.53** |

**Check these two points first**

1. **The term deposit interest is $428.90, not $227.90.** The statement shows the credit after $201.00 of Commonwealth tax. The full $428.90 is income, and the $201.00 is a separate credit.
2. **The interest pushes the client over the Medicare levy surcharge threshold.** Wages alone ($99,800) are $1,200 under the $101,000 single threshold. With interest, income for surcharge purposes is $101,541, which is $541 over. With no hospital cover all year, the surcharge is $1,015.41.

## 2. Confirmed facts and scope check

| Condition | Finding | Source |
|---|---|---|
| Australian tax resident, full year | Yes | Agent determination |
| Full tax-free threshold | Yes | Agent determination |
| One employer | Yes | Client answer (questionnaire Q1) |
| No other income except bank interest | Yes | Client answer (Q2) |
| All interest accounts supplied | Yes: two, both in the client's sole name | Agent, confirmed with client; statements also show sole holder |
| TFN tax withheld not refunded | Confirmed | Agent, confirmed with client |
| Adult | Yes, age 35 at 30 June 2026 | Client answer (Q4) |
| Deductions | None | Agent determination; client answer (Q8) |
| Entitled to Medicare all year | Yes | Client answer (Q9) |
| Spouse or dependants | None during the year | Client answer (Q7) |
| Private hospital cover | None at any time (365 days without cover) | Client answer (Q6) |
| Investment losses or family trust distributions | None | Client answer (Q10) |
| Study or training loan | Never had one | Client answer (Q5) |
| Private health insurance rebate adjustment | Not applicable | Agent determination |

The case is within version-one scope.

## 3. Evidence table

File IDs are not available because this is a local export.

| Item | Amount | Document reference | Fact status | Agent approval of tax treatment |
|---|---|---|---|---|
| Gross salary and wages | $99,800.00 | 02_Employment_Income/income_statement_2025-26.md, table ("Tax ready") | Sighted | For review |
| PAYG withheld | $22,900.00 | Same, table | Sighted | For review |
| Allowances and lump sums | $0.00 each | Same, table | Sighted | For review |
| Reportable fringe benefits | $0.00 | Same, table | Sighted | For review |
| Reportable employer super | $0.00 | Same, table | Sighted | For review |
| Online saver interest | $1,312.45 | 05_Bank_Interest/saver_statement.md, table | Sighted | For review |
| Online saver tax withheld | $0.00 | Same, table | Sighted | For review |
| Term deposit net credit | $227.90 | 05_Bank_Interest/term_deposit_statement.md, row 15/12/2025 | Sighted | For review |
| Term deposit tax withheld | $201.00 | Same, note below the table | Sighted; non-refund is agent-reported | For review |
| Term deposit gross interest | $428.90 | Calculated: $227.90 + $201.00 | Calculated from sighted figures | For review |
| Deductions | None | Agent instruction; questionnaire Q8 | Agent-reported | Confirmed: none |
| ATO pre-fill | - | Not supplied | Missing | - |

### Interest by account

| Account | Whole-account gross interest | Client's share | TFN tax withheld | Pre-fill comparison |
|---|---|---|---|---|
| Wattle Bank online saver | $1,312.45 | 100%, sole (agent-confirmed) | $0.00 | Pre-fill not supplied |
| Banksia Mutual term deposit | $428.90 | 100%, sole (agent-confirmed) | $201.00 | Pre-fill not supplied |
| **Total** | **$1,741.35** | | **$201.00** | |

## 4. Calculation ledger and sources

Calculated with the skill's decimal script (`calc_ledger.py`). Source codes refer to the rules table below.

| # | Line | Formula | Result | Rounding | Source |
|---|---|---|---|---|---|
| 1 | Gross salary and wages | From the income statement | $99,800.00 | As stated | Evidence |
| 1a | Gross bank interest | 1,312.45 + 428.90 = 1,741.35 | $1,741.00 | Cents dropped | R1 |
| 2 | Less approved deductions | None | $0.00 | - | Agent |
| 3 | Taxable income | 99,800 + 1,741 - 0 | $101,541.00 | Cents dropped | R2 |
| 4 | Income tax | 16% x (45,000 - 18,200) + 30% x (101,541 - 45,000) = 4,288.00 + 16,962.30 | $21,250.30 | Nearest cent | R3 |
| 5 | Less low income tax offset | Nil: taxable income is above 66,667 | $0.00 | Nearest cent | R4 |
| 6 | Medicare levy | 2% x 101,541 (no low-income reduction) | $2,030.82 | Nearest cent | R5 |
| 6a | Medicare levy surcharge | 1% x (101,541 + 0 fringe benefits) x 365/365 days | $1,015.41 | Nearest cent | R6 |
| 7 | Study loan; private health rebate adjustment | Not applicable (section 2) | - | - | Client answer; agent |
| 8 | **Total estimated liability** | 21,250.30 - 0 + 2,030.82 + 1,015.41 | **$24,296.53** | | |
| 9a | Less PAYG withheld | From the income statement | $22,900.00 | As stated | Evidence |
| 9b | Less TFN tax withheld from interest | From the term deposit statement | $201.00 | Nearest cent | Evidence |
| 10 | **Estimated amount payable** | 24,296.53 - 22,900.00 - 201.00 | **$1,195.53** | | |

### What the interest changes

| | Wages only (comparison, not a return position) | With interest |
|---|---|---|
| Taxable income | $99,800.00 | $101,541.00 |
| Income tax | $20,728.00 | $21,250.30 |
| Medicare levy | $1,996.00 | $2,030.82 |
| Surcharge | $0.00 | $1,015.41 |
| Credits | $22,900.00 | $23,101.00 |
| Position | $176.00 refund | $1,195.53 payable |

### Rules table

Basis for every rule: **agent-supplied, practice rates file 2025-26.json, verified by "Demo agent (fictional test fixture)" on 2026-12-24**. None was independently verified. The access date recorded in the file for every source is 2026-12-24.

| Ref | Rule | Value | ATO page title and section | URL |
|---|---|---|---|---|
| R1 | Gross interest rounding | Drop cents | 10 Gross interest; 2025-26, label L | https://www.ato.gov.au/individuals-and-families/your-tax-return/instructions-to-complete-your-tax-return/paper-tax-return-instructions/2026/income-questions-1-12-individual-tax-return-2026/10-gross-interest-2026 |
| R2 | Taxable income rounding | Drop cents | ATO guidance on rounding taxable income; 2025-26 | https://www.ato.gov.au/ (**home page only, not a specific page**) |
| R3 | Resident rates | 0% to 18,200; 16% to 45,000; 30% to 135,000; 37% to 190,000; 45% above | Tax rates – Australian residents; Resident tax rates 2025–26 | https://www.ato.gov.au/tax-rates-and-codes/tax-rates-australian-residents |
| R4 | Low income tax offset | 700 maximum; reduces 5% from 37,500 and 1.5% from 45,000; nil by 66,667 | Low income tax offset; 2025-26 | https://www.ato.gov.au/individuals-and-families/income-deductions-offsets-and-records/tax-offsets/low-income-tax-offset |
| R5 | Medicare levy | 2%; low-income threshold 28,011; 10% shade-in | Medicare levy reduction for low-income earners; 2025-26 single threshold | https://www.ato.gov.au/individuals-and-families/medicare-and-private-health-insurance/medicare-levy/medicare-levy-reduction/medicare-levy-reduction-for-low-income-earners |
| R6 | Surcharge, single | 1% above 101,000; 1.25% above 118,000; 1.5% above 158,000 | Medicare levy surcharge income, thresholds and rates; 2025-26, singles | https://www.ato.gov.au/individuals-and-families/medicare-and-private-health-insurance/medicare-levy-surcharge/medicare-levy-surcharge-income-thresholds-and-rates |

### Cross-check

- A separately written calculation in whole cents gave the same tax, levy, surcharge, total and amount payable. It uses the same rates file, so it checks the arithmetic, not the rates.
- No ATO calculator was used. Requests to the ATO pages for R1, R3 and R6 were refused (HTTP 403), so those rules could not be spot-checked.

## 5. Missing facts, unresolved components and next questions

- **Blockers:** none.
- **Not supplied:** ATO pre-fill, so neither the interest nor the withholding has been compared with it.
- **Questions:** none needed to complete this draft.

## 6. Proposed return-field mapping

| Amount | Field | Basis |
|---|---|---|
| Gross interest, $1,741 | Question 10, label L | Practice rates file, citing the ATO 2026 instructions (R1) |

Other labels, including the one for the $201.00 withheld, are left out because the official instructions could not be opened.

## 7. Review note for the agent

Before lodgement, please check:

1. **Term deposit:** you accept $428.90 as gross interest and $201.00 as the credit. The tax appears only in a note on the statement. Compare both with pre-fill when you have it.
2. **Surcharge:** the client had no appropriate hospital cover on any day, and had no spouse or dependants. Both rest on client answers. The margin over the threshold is only $541, so any change to income or deductions could remove the full $1,015.41.
3. **Rates file:** R2 cites only the ATO home page. Add the specific page. The sign-off is marked as a fictional fixture, so this file can't be used for a real client.
4. **Client answers without other evidence:** Medicare entitlement, no study loan and no other income.
5. **Income statement:** it is still "Tax ready", with no later amendment.
6. **Bank TFN record:** the term deposit has no TFN recorded, so tax may be withheld again. You may want to raise this with the client.
7. **Practice obligations:** your residency determination is documented and client identity is verified under TPB requirements.

> READY FOR AGENT REVIEW is not a lodgement or correctness guarantee. Any estimate is before unverified ATO account adjustments or debt offsets and is not a promise of the eventual payment.
