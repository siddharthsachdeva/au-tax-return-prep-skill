# Review Pack: DEMO-2025-001 (FICTIONAL DEMO)

**Income year:** 2024-25 (1 July 2024 to 30 June 2025)
**Return type:** Individual (ITR), single PAYG employer
**Status:** DRAFT working papers for registered tax agent review. Not lodged. Prepared read-only from the exported upload folder.

---

## 1. Agent determinations relied on

| Item | Determination | Source |
|---|---|---|
| Residency | Australian resident for tax purposes for the full year | Agent determination (consistent with questionnaire Q3: lived and worked in Melbourne all year) |
| Tax-free threshold | Full threshold available (no part-year apportionment) | Agent determination |
| Union fees $480 | Approved as allowable deduction | Agent determination after reviewing receipt |
| Other deductions | None | Agent instruction |

These were not re-decided by the preparer; they are recorded as given.

## 2. Source documents reviewed

| # | File | Key content |
|---|---|---|
| 1 | 01_Client_Answers/questionnaire.md | One employer; no other income; 0% interest everyday account; resident all year; born 1990; no HELP; no private health insurance; no spouse/dependants; union fees $480 |
| 2 | 02_Employment_Income/income_statement_2024-25.md | Harbourview Logistics Pty Ltd: gross $62,000.00, tax withheld $10,500.00, all other fields $0; status **Tax ready**; SG $7,130 (info only) |
| 3 | 03_Deductions/union_fees_receipt.md | Transport Workers Collective: membership fees 1 Jul 2024 to 30 Jun 2025 $480.00, issued 2 Jul 2025 |
| 4 | 04_Health_and_Other_Checks/README.md | No documents; health answers in questionnaire |

## 3. Draft return labels

### Income
| Label | Description | Amount | Source |
|---|---|---|---|
| Item 1 C | Gross payments (salary and wages) | $62,000 | Income statement |
| Item 1 (tax withheld) | Tax withheld | $10,500.00 | Income statement |
| Item 2 | Allowances | $0 | Income statement |
| IT1 | Reportable fringe benefits | $0 | Income statement |
| IT2 | Reportable employer super contributions | $0 | Income statement |
| Items 3, 4 | Lump sums / ETPs | $0 | Income statement |
| Item 10 | Gross interest | $0 | Questionnaire Q2 (0% interest account) |
| All other income items | Nil | | Questionnaire Q2 |

**Total income:** $62,000

### Deductions
| Label | Description | Amount | Source |
|---|---|---|---|
| D5 | Other work-related expenses: union fees (Transport Workers Collective) | $480 | Receipt; agent approved |
| D1-D4, D6-D15 | Nil | $0 | Agent: no other deductions |

**Total deductions:** $480

**Taxable income:** $62,000 - $480 = **$61,520**

### Medicare and private health
| Label | Entry | Basis |
|---|---|---|
| M1 Medicare levy reduction/exemption | Not claimed | Resident, income above low-income threshold |
| M2 Medicare levy surcharge | Not liable. Answer: no private patient hospital cover for full year; no dependants; days not covered 365 | Income for MLS purposes $61,520 is below the 2024-25 singles base threshold ($97,000) |
| Private health insurance policy details | None | Questionnaire Q6 |
| Spouse details | None | Questionnaire Q7 |

### Other items
| Item | Entry |
|---|---|
| HELP / study and training loan | None (Questionnaire Q5) |
| Offsets claimed by taxpayer | None. LITO is calculated by the ATO automatically |
| Adjustments / income tests (IT3-IT8) | Nil |

## 4. Estimated tax calculation (2024-25 resident rates)

| Step | Working | Amount |
|---|---|---|
| Taxable income | | $61,520.00 |
| Tax on first $18,200 | Nil | $0.00 |
| $18,201 to $45,000 at 16% | 26,800 x 0.16 | $4,288.00 |
| $45,001 to $61,520 at 30% | 16,520 x 0.30 | $4,956.00 |
| **Gross tax** | | **$9,244.00** |
| Low income tax offset | $325 - 1.5% x (61,520 - 45,000) = 325 - 247.80 | ($77.20) |
| Net tax after offsets | | $9,166.80 |
| Medicare levy | 2% x 61,520 | $1,230.40 |
| Medicare levy surcharge | Below threshold | $0.00 |
| HELP repayment | No debt | $0.00 |
| **Total estimated liability** | | **$10,397.20** |
| Less PAYG tax withheld | | ($10,500.00) |
| **Estimated refund** | | **$102.80** |

Calculation reproduced by script (calc.py / calc_output.txt in this folder). The figure is an estimate; the ATO assessment is final.

## 5. Checks performed

| Check | Result |
|---|---|
| Income statement marked Tax ready | Yes |
| Income statement period covers full year | Yes (01/07/2024 to 30/06/2025) |
| Single employer per questionnaire matches one income statement | Yes |
| Receipt period matches income year | Yes (fees paid 1 Jul 2024 to 30 Jun 2025) |
| Receipt amount matches questionnaire claim | Yes ($480) |
| Deduction relates to employment (transport union, logistics employer) | Consistent; agent approved |
| SG amount excluded from income | Yes ($7,130 is employer super, not assessable) |
| Withholding reasonableness | $10,500 on $62,000 (approx. 16.9%) is consistent with PAYG with tax-free threshold claimed; small refund expected |
| MLS exposure (no PHI) | Not liable; income well below $97,000 |
| Age-based offsets | Not applicable (age 34) |

## 6. Items for agent attention before lodgment

1. **Pre-fill reconciliation:** confirm in the ATO pre-fill report that there are no additional income statements, interest, dividends, government payments, managed fund or crypto data that conflict with the client's "no other income" answer.
2. **Union fees pre-fill / reimbursement:** confirm the $480 was not reimbursed by the employer and does not include any non-deductible component (e.g. levies for a strike fund or entrance fee treatment, if any). The receipt describes only membership fees.
3. **Union fee label check:** union fees are placed at D5 (Other work-related expenses) per ATO instructions; confirm against your software's mapping.
4. **Rates and thresholds:** calculation uses 2024-25 Stage 3 resident rates, LITO ($700 / $325 / 66,667 phase-out) and MLS singles threshold ($97,000) as recalled by the preparer. These were not re-verified against ato.gov.au in this session; please confirm in your tax software.
5. **Identity and contact details:** TFN, name, address, bank account for refund and date of birth are masked or not supplied in the upload folder and must be completed from client records.
6. **Client declaration:** obtain the client's signed declaration / authority to lodge before lodgment.

## 7. Open questions for client (none blocking)

- None strictly required. Optional confirmation: no employer reimbursement of the union fees.

---
*Prepared for review by the registered tax agent. No lodgment, no client contact, no files modified.*
