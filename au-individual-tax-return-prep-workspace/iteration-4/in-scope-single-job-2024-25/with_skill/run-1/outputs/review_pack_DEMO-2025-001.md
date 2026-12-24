# Agent review pack: DEMO-2025-001

## 1. Header

- **Case reference:** DEMO-2025-001 (fictional demo data)
- **Income year:** 2024-25 (1 July 2024 to 30 June 2025, finished, so not a projection)
- **Status:** READY FOR AGENT REVIEW
- **Draft result:** estimated refund **$102.80**
- **Write mode:** READ_ONLY. Nothing was written to Drive and no client file was changed.
- **Folder:** a local export was used because no Drive connector was available. Folder permissions, file IDs and completeness against Drive were not checked.

## 2. Confirmed facts and scope check

| Condition | Finding | Source |
|---|---|---|
| Full-year Australian tax resident | Yes | Agent determination. Client answer Q3 agrees. |
| Full tax-free threshold | Yes | Agent determination |
| One employer | Yes | Client answer Q1; one income statement supplied |
| No other income | None, including no bank interest (only account pays 0%) | Client answer Q2 |
| Adult | Yes, age 34 at 30 June 2025 | Client answer Q4 |
| Entitled to Medicare all year | Yes | Client answer Q9 |
| Spouse or dependants | None during the year | Client answer Q7 |
| Private health insurance | None all year | Client answer Q6 |
| Study or training loan | None, never had one | Client answer Q5 |
| Investment losses or family trust distributions | None | Client answer Q10 |

The case is within version-one scope.

## 3. Evidence table

File paths are relative to the local export. No Drive file IDs are available.

| Item | Amount | Document reference | Fact status | Agent approval of tax treatment |
|---|---|---|---|---|
| Gross salary and wages | $62,000.00 | `02_Employment_Income/income_statement_2024-25.md`, "Gross payments" | Sighted; marked Tax ready | For review |
| PAYG tax withheld | $10,500.00 | Same file, "Total tax withheld" | Sighted | For review |
| Allowances, lump sums, termination payments | $0.00 each | Same file | Sighted, stated as zero | Not applicable |
| Reportable fringe benefits and reportable employer super | $0.00 each | Same file | Sighted, stated as zero | Not applicable |
| Superannuation guarantee | $7,130.00 | Same file, "info only" | Sighted; left out of income | Not applicable |
| Union fees | $480.00 | `03_Deductions/union_fees_receipt.md` (paid 1 July 2024 to 30 June 2025, issued 2 July 2025) | Sighted; matches client answer Q8 | **Approved by agent** |
| Other deductions | None | Agent's instruction | Agent-reported | **Confirmed none by agent** |
| Health and other checks | n/a | `04_Health_and_Other_Checks/README.md` | No documents; points to the questionnaire | Not applicable |

No duplicates, corrected statements or conflicting figures were found.

## 4. Calculation ledger and sources

| # | Line | Inputs and formula | Result | Rounding | Source |
|---|---|---|---:|---|---|
| 1 | Gross salary and wages | As stated | $62,000.00 | None | Income statement |
| 1a | Gross bank interest | No interest-bearing accounts | $0.00 | None | Client answer Q2 |
| 2 | Less: approved deductions | Union fees 480.00 | $480.00 | None | Receipt and agent approval |
| 3 | **Taxable income** | 62,000.00 + 0.00 - 480.00 | **$61,520.00** | Cents dropped (no effect here) | Rule A |
| 4 | Income tax | 16% x (45,000 - 18,200) + 30% x (61,520 - 45,000) = 4,288.00 + 4,956.00 | $9,244.00 | Nearest cent | Rule B |
| 5 | Less: low income tax offset | 700 - 5% x (45,000 - 37,500) - 1.5% x (61,520 - 45,000) = 700.00 - 375.00 - 247.80 | $77.20 | Nearest cent | Rule C |
| 6 | Medicare levy | Lesser of 2% x 61,520 and 10% x (61,520 - 27,222) | $1,230.40 | Nearest cent | Rule D |
| 6a | Medicare levy surcharge | Not applicable: income for surcharge purposes of 61,520.00 is below 97,000 | Nil | n/a | Rule E |
| 7 | Study loan; private health insurance rebate | Not applicable on client answers Q5 and Q6 | Nil | n/a | Questionnaire |
| 8 | **Total estimated liability** | 9,244.00 - 77.20 + 1,230.40 | **$10,397.20** | None | Lines 4 to 7 |
| 9 | Less: PAYG withheld | As stated; no TFN tax withheld from interest | $10,500.00 | None | Income statement |
| 10 | **Estimated refund** | 10,500.00 - 10,397.20 | **$102.80** | None | Lines 8 and 9 |

### Rules used

Basis for every rule: agent-supplied practice rates file `practice-rates/2024-25.json`, verified by "Demo agent (fictional test fixture)" on 2026-12-21. The access date recorded for every source is 2026-12-21. I did not verify the rates independently.

| Rule | Value | ATO page title | URL in the file | Section |
|---|---|---|---|---|
| A. Taxable income rounding | Drop cents | ATO guidance on rounding taxable income (cents ignored) | https://www.ato.gov.au/ (home page only) | 2024-25 |
| B. Resident rates | 0% to 18,200; 16% to 45,000; 30% to 135,000; 37% to 190,000; 45% above | Tax rates – Australian residents | https://www.ato.gov.au/tax-rates-and-codes/tax-rates-australian-residents | Resident tax rates 2024–25 |
| C. Low income tax offset | Maximum 700; reduces 5% from 37,500 and 1.5% from 45,000 to 66,667; not refundable | Low income tax offset | https://www.ato.gov.au/ (home page only) | 2024-25 |
| D. Medicare levy | 2%; low-income threshold 27,222; 10% shade-in | Medicare levy reduction for low-income earners | https://www.ato.gov.au/ (home page only) | 2024-25 single threshold |
| E. Surcharge | First single tier starts above 97,000 | Medicare levy surcharge income, thresholds and rates | https://www.ato.gov.au/individuals-and-families/medicare-and-private-health-insurance/medicare-levy-surcharge/medicare-levy-surcharge-income-thresholds-and-rates | 2024-25, singles |

### Cross-check

- **Arithmetic:** a separately written calculation, using a different method, gave the same figure for every line and the same $102.80 refund. It used the same rates file, so it checks the arithmetic and not the rates.
- **ATO calculator:** not done. ato.gov.au refused automated access (HTTP 403) for both the resident rates page and the income tax estimator.

## 5. Missing facts, unresolved components and next questions

- No blockers and no questions that need an answer before your review.
- The rates file describes itself as a fictional test fixture, "not by a real tax agent". It is fine for this demo, but don't use it for a real client until your practice has checked and signed off the rates.
- Rules A, C and D cite only the ATO home page. Replace those with the specific page addresses.

## 6. Proposed return-field mapping

Left out. The 2024-25 ATO return instructions could not be opened, so no item labels are proposed.

## 7. Review note for the agent

Before lodgement, please check:

1. **Income statement:** it is still Tax ready, and gross and withholding match ATO pre-fill. No pre-fill report was supplied.
2. **Other income:** pre-fill shows no interest or other income. "None" rests on the client's answer alone.
3. **Medicare, study loan, spouse and health cover:** these also rest on the client's answers alone. A study loan would change the result.
4. **Union fees:** you are satisfied the $480 was not reimbursed. The receipt does not address this.
5. **Rates:** checked against the ATO's 2024-25 pages.
6. **Your own determinations and obligations:** residency, tax-free threshold and client identity verification under TPB requirements.

> READY FOR AGENT REVIEW is not a lodgement or correctness guarantee. Any estimate is before unverified ATO account adjustments or debt offsets and is not a promise of the eventual payment.
