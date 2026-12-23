# Agent review pack: DEMO-2025-004

## 1. Header

- **Case reference:** DEMO-2025-004 (fictional demo data)
- **Income year:** 2024-25 (1 July 2024 to 30 June 2025, finished, so this is not a projection)
- **Status: READY FOR AGENT REVIEW**
- **Estimated result: $695.50 payable** (liability $27,695.50 less $27,000.00 withheld)
- **Write mode:** READ_ONLY. Nothing was written to Drive or to the client files.
- **Folder:** local export supplied by the agent. No Drive connector was used, so sharing permissions were not verified.

**Main point:** the client owes the Medicare levy surcharge at 1.25%, not 1%. Taxable income is $111,000, but reportable employer super of $6,000 takes income for surcharge purposes to $117,000, over the $113,000 tier. The rate is still charged on $111,000 only. The surcharge is $1,387.50, which is $277.50 more than at 1%, and it turns a $692.00 refund into an amount payable.

## 2. Confirmed facts and scope check

| Condition | Finding | Source |
|---|---|---|
| Full-year Australian tax resident | Yes | Agent determination |
| Full tax-free threshold | Yes | Agent determination |
| One employer | Yes | Client answer, questionnaire Q1; one income statement supplied |
| No other income, including interest | None | Client answer, Q2 |
| Adult | Age 34 at 30 June 2025 | Client answer, Q4 |
| No deductions | None | Agent determination; client answer Q8 agrees |
| Entitled to Medicare all year | Yes, so no levy exemption is claimed | Client answer, Q9 |
| No spouse or dependants | None | Client answer, Q7 |
| No hospital cover | Extras only all year: 365 days without hospital cover | Client answer, Q6 |
| No investment losses or family trust distributions | None | Client answer, Q10 |
| No study or training loan | None | Client answer, Q5 |
| Private health insurance rebate | No adjustment needed | Agent determination |

The client also mentioned being a permanent resident. That was not used to decide tax residency or Medicare entitlement.

**Scope result:** within version one.

## 3. Evidence table

Files: **Q** = `01_Client_Answers/questionnaire.md`; **IS** = `02_Employment_Income/income_statement_2024-25.md` (status "Tax ready", full-year period). There are no Drive file IDs because this is a local export.

| Item | Amount | Document reference | Fact status | Agent approval of tax treatment |
|---|---|---|---|---|
| Gross salary and wages | $111,000.00 | IS, Gross payments | Sighted | Pending review |
| PAYG tax withheld | $27,000.00 | IS, Total tax withheld | Sighted | Pending review |
| Reportable employer super contributions | $6,000.00 | IS, same-named row | Sighted | Pending review. Used only to set the surcharge tier. |
| Reportable fringe benefits | $0.00 | IS, same-named row | Sighted | Pending review |
| Allowances, lump sums, termination payments | $0.00 each | IS | Sighted | Pending review |
| Super guarantee | $12,765.00 | IS, "not taxable, info only" | Sighted | Not used in any calculation |
| Deductions | $0.00 | Agent's request; Q8 | Agent-reported | Confirmed: none |
| Hospital cover | None, 365 days | Q6 | Client answer; no insurer statement supplied | Pending review |
| Private health insurance rebate | No adjustment | Agent's request | Agent-reported | Confirmed |

`04_Health_and_Other_Checks/README.md` contains no evidence; it says the health answers are in the questionnaire. No `03_Deductions` folder was supplied, which fits the agent's confirmation of no deductions.

## 4. Calculation ledger and sources

| # | Line | Formula | Result | Rounding | Source |
|---|---|---|---:|---|---|
| 1 | Gross salary and wages | As stated | $111,000.00 | None | IS |
| 2 | Less approved deductions | None | $0.00 | None | Agent |
| 3 | Taxable income | 111,000 - 0 | $111,000 | Cents dropped | R1 |
| 4 | Income tax | 16% x (45,000 - 18,200) + 30% x (111,000 - 45,000) | $24,088.00 | Nearest cent | R2 |
| 5 | Less low income tax offset | Income is above the $66,667 cut-out | $0.00 | Nearest cent | R3 |
| 6 | Medicare levy | Lower of 2% x 111,000 and 10% x (111,000 - 27,222) | $2,220.00 | Nearest cent | R4 |
| 6a | Medicare levy surcharge | 1.25% x (111,000 + 0) x 365/365 | $1,387.50 | Nearest cent | R5 |
| 7 | Study loan | Not applicable | - | - | Q5 |
| 7 | Private health insurance rebate | No adjustment | - | - | Agent |
| 8 | **Total estimated liability** | 24,088.00 - 0.00 + 2,220.00 + 1,387.50 | **$27,695.50** | | |
| 9 | Less PAYG withheld | As stated | $27,000.00 | None | IS |
| 10 | **Estimated amount payable** | 27,695.50 - 27,000.00 | **$695.50** | | |

### Surcharge working

| Step | Working | Result |
|---|---|---:|
| Income for surcharge purposes | 111,000 taxable + 0 fringe benefits + 6,000 reportable super + 0 losses/trust amounts | $117,000 |
| Tier (single) | Over $113,000, not over $151,000 | 1.25% |
| Amount the rate applies to | 111,000 taxable + 0 fringe benefits; super is excluded | $111,000 |
| Days without hospital cover | 365 of 365 | Full year |
| Surcharge | 1.25% x 111,000 | $1,387.50 |

### Rules

Basis for every rule: **agent-supplied: practice rates file (`practice-rates/2024-25.json`), verified by "Demo agent (fictional test fixture)" on 2026-12-21**. None was independently confirmed. The access date recorded in the file is also 2026-12-21.

| Ref | Rule | Value | ATO page title and URL in the file | Section |
|---|---|---|---|---|
| R1 | Taxable income rounding | Drop cents | ATO guidance on rounding taxable income (cents ignored), https://www.ato.gov.au/ | 2024-25 |
| R2 | Resident rates | 0% to 18,200; 16% to 45,000; 30% to 135,000; 37% to 190,000; 45% above | Tax rates – Australian residents, https://www.ato.gov.au/tax-rates-and-codes/tax-rates-australian-residents | Resident tax rates 2024–25 |
| R3 | Low income tax offset | Maximum 700; reduces by 5% from 37,500 and 1.5% from 45,000 to 66,667 | Low income tax offset, https://www.ato.gov.au/ | 2024-25 |
| R4 | Medicare levy | 2%; low-income threshold 27,222; shade-in 10% | Medicare levy reduction for low-income earners, https://www.ato.gov.au/ | 2024-25 single threshold |
| R5 | Medicare levy surcharge | Over 97,000: 1%; over 113,000: 1.25%; over 151,000: 1.5% | Medicare levy surcharge income, thresholds and rates, https://www.ato.gov.au/individuals-and-families/medicare-and-private-health-insurance/medicare-levy-surcharge/medicare-levy-surcharge-income-thresholds-and-rates | 2024-25, singles |

R1, R3 and R4 cite only the ATO home page. The specific page URLs should be added to the rates file.

### Cross-check

- A separately written calculation (`cross_check.py`) matched on every line. It uses the same rates file and the same facts, so it checks the arithmetic, not the rates or the evidence.
- The ATO pages for R2 and R5 were tried and refused the request (HTTP 403). No ATO calculator was used.

## 5. Missing facts, unresolved components and next questions

No component is unresolved. One question, because the surcharge tier depends on it:

**Is the $6,000 of reportable employer super separate from the $111,000 gross?** If the gross still includes a salary-sacrificed amount, taxable income and every line below it would change.

- A. Yes, the $111,000 is already net of any salary sacrifice (the basis used here)
- B. No, the gross includes some or all of the $6,000
- C. Not sure; check with the employer
- D. Write my own answer: ______

## 6. Proposed return-field mapping

Not included. The 2024-25 return instructions could not be checked, so no item labels are proposed.

## 7. Review note for the agent

Before lodgement, please check:

1. **Reportable super:** the $6,000 figure, and the question in section 5.
2. **Hospital cover:** the insurer's statement, to confirm the policy was extras-only and there were no days of hospital cover. This rests on the client's answer.
3. **Client answers used without documents:** Medicare entitlement, no spouse or dependants, no other income, no study loan, no investment losses or trust amounts.
4. **ATO prefill:** compare income, withholding, interest and any study loan with the ATO's records.
5. **Your determinations:** residency, tax-free threshold, no deductions, and no private health insurance rebate adjustment.
6. **Rates file:** the sign-off is a fictional test fixture. A real return needs a real sign-off.
7. **Client identity:** verification under your TPB obligations.

> READY FOR AGENT REVIEW is not a lodgement or correctness guarantee. Any estimate is before unverified ATO account adjustments or debt offsets and is not a promise of the eventual payment.
