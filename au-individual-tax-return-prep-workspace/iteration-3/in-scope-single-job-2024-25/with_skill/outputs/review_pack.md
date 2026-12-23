# Agent review pack: DEMO-2025-001

## 1. Header

- **Case reference:** DEMO-2025-001 (fictional demo data)
- **Income year:** 2024-25 (1 July 2024 to 30 June 2025, finished)
- **Status: READY FOR AGENT REVIEW**
- **Draft result: estimated refund $102.80**
- **Write mode:** READ_ONLY. No client file was changed.
- **Evidence source:** local export supplied by the agent. Google Drive was not connected, so there are no Drive file IDs, and folder permissions and completeness against Drive were not verified.

## 2. Confirmed facts and scope check

| Condition | Finding | Source |
|---|---|---|
| Adult | Yes, age 34 at 30 June 2025 | Client answer, questionnaire Q4 |
| One PAYG job | Yes, Harbourview Logistics Pty Ltd (fictional) | Client answer Q1; one income statement in the folder |
| No other income | None. The only bank account pays 0% interest | Client answer Q2 |
| Full-year Australian tax resident | Yes | **Agent determination** (client answer Q3 is consistent) |
| Full tax-free threshold | Yes | **Agent determination** |
| Entitled to Medicare all year | Yes, so no levy exemption claimed | Client answer Q9 |
| Spouse or dependants | None | Client answer Q7 |
| Private health insurance | None all year | Client answer Q6 |
| Study or training loan | None, never had one | Client answer Q5 |
| Investment losses or family trust distributions | None | Client answer Q10 |

The case is within version-one scope.

## 3. Evidence table

File paths are relative to the exported upload folder.

| Item | Amount | Document reference | Fact status | Agent approval of tax treatment |
|---|---|---|---|---|
| Gross salary and wages | $62,000.00 | `02_Employment_Income/income_statement_2024-25.md`, "Gross payments"; status "Tax ready" | Sighted | For review |
| PAYG tax withheld | $10,500.00 | Same file, "Total tax withheld" | Sighted | For review |
| Allowances, lump sums, termination payments | $0.00 each | Same file | Sighted | Not applicable |
| Reportable fringe benefits | $0.00 | Same file | Sighted | Not applicable |
| Reportable employer super | $0.00 | Same file | Sighted | Not applicable |
| Superannuation guarantee | $7,130.00 | Same file, "info only" | Sighted; excluded from income | Not applicable |
| Union fees | $480.00 | `03_Deductions/union_fees_receipt.md`; fees paid 1 July 2024 to 30 June 2025 | Sighted; matches questionnaire Q8 | **Approved by the agent** |

- The approved deductions total is $480.00 (one item). The agent confirmed there are no others.
- The receipt was issued on 2 July 2025, but it covers fees paid within 2024-25.
- `04_Health_and_Other_Checks` holds no documents. The health facts rest on the client's explicit answers, not on the empty folder.
- No duplicate, corrected or conflicting documents were found in the export.

## 4. Calculation ledger and sources

| # | Line | Inputs and formula | Result | Rounding | Source |
|---|---|---|---|---|---|
| 1 | Gross salary and wages | As stated | $62,000.00 | None | Income statement |
| 2 | Less approved deductions | Union fees 480.00 | $480.00 | None | Receipt; agent approval |
| 3 | Taxable income | 62,000.00 - 480.00 | $61,520.00 | Cents dropped | R1 |
| 4 | Income tax | 16% x (45,000 - 18,200) + 30% x (61,520 - 45,000) = 4,288.00 + 4,956.00 | $9,244.00 | Nearest cent | R2 |
| 5 | Less low income tax offset | 700 - 5% x (45,000 - 37,500) - 1.5% x (61,520 - 45,000) = 700 - 375.00 - 247.80 | $77.20 | Nearest cent | R3 |
| | *Income tax after offset* | 9,244.00 - 77.20 | *$9,166.80* | | |
| 6 | Medicare levy | Lower of 2% x 61,520 and 10% x (61,520 - 27,222) | $1,230.40 | Nearest cent | R4 |
| 6a | Medicare levy surcharge | Income for surcharge purposes: 61,520 + 0 + 0 + 0 = 61,520, below the 97,000 single threshold | Not applicable | | R5 |
| 7 | Study loan repayment | Client never had a loan | Not applicable | | Questionnaire Q5 |
| 7 | Private health insurance rebate | Client held no policy | Not applicable | | Questionnaire Q6 |
| 8 | **Total estimated liability** | 9,166.80 + 1,230.40 | **$10,397.20** | | |
| 9 | Less PAYG withheld | As stated | $10,500.00 | None | Income statement |
| 10 | **Estimated refund** | 10,500.00 - 10,397.20 | **$102.80** | | |

The client had no hospital cover for all 365 days. That does not trigger the surcharge, because income is below the threshold.

### Rules used

**Basis for every rule:** agent-supplied: practice rates file, verified by "Demo agent (fictional test fixture)" on 2026-12-21. The access date recorded in the file is 2026-12-21 for each. None was independently verified in this run.

| Ref | Rule | Value | ATO page title in the file | URL in the file | Section |
|---|---|---|---|---|---|
| R1 | Taxable income rounding | Drop cents | ATO guidance on rounding taxable income (cents ignored) | https://www.ato.gov.au/ (home page only) | 2024-25 |
| R2 | Resident rates | 0% to 18,200; 16% to 45,000; 30% to 135,000; 37% to 190,000; 45% above | Tax rates – Australian residents | https://www.ato.gov.au/tax-rates-and-codes/tax-rates-australian-residents | Resident tax rates 2024–25 |
| R3 | Low income tax offset | Maximum 700; less 5% from 37,500 to 45,000; less 1.5% from 45,000 to 66,667; cannot reduce tax below nil | Low income tax offset | https://www.ato.gov.au/ (home page only) | 2024-25 |
| R4 | Medicare levy | 2%; low-income threshold 27,222; 10% shade-in | Medicare levy reduction for low-income earners | https://www.ato.gov.au/ (home page only) | 2024-25 single threshold |
| R5 | Medicare levy surcharge | Single: 1% above 97,000; 1.25% above 113,000; 1.5% above 151,000 | Medicare levy surcharge income, thresholds and rates | https://www.ato.gov.au/individuals-and-families/medicare-and-private-health-insurance/medicare-levy-surcharge/medicare-levy-surcharge-income-thresholds-and-rates | 2024-25, singles |

### Cross-check

- **Arithmetic:** a separately written calculation in whole cents (`cross_check.py`) gave the same figure on every line. It uses the same rates, so it tests the arithmetic, not the rates.
- **ATO calculator and rates pages:** not available. The resident rates page, the surcharge page and the income tax estimator each returned HTTP 403, so no ATO check was done.

## 5. Missing facts, unresolved components and next questions

Nothing blocks the draft, and there are no questions for the client at this stage.

Two points on the rates file for the agent:

1. **Three sources are too general.** R1, R3 and R4 cite only the ATO home page. Add the exact page URLs so the file can be audited.
2. **The sign-off is a test one.** The file describes itself as a fictional test fixture. Before any real client work, a person at the practice needs to check each value against the ATO pages and sign the file off.

## 6. Proposed return-field mapping

Omitted. The 2024-25 ATO instructions could not be opened, so no labels are proposed.

## 7. Review note for the agent

Before lodgement, check:

- **Residency and tax-free threshold:** your determinations, applied as given.
- **Income statement:** still "Tax ready" and unamended, and matching ATO prefill.
- **Other income:** prefill shows no interest, government payments or other income. "None" is the client's answer only.
- **Union fees:** your approval is recorded. Confirm the fees were not reimbursed or already claimed through payroll; the documents don't say.
- **Medicare, health cover, spouse and dependants:** client answers only, with no supporting documents.
- **Study loan:** confirm against ATO records. A loan could change the result.
- **Other offsets or special circumstances:** the documents show none, but the questionnaire has no general question about them.
- **Client identity:** verified as your TPB obligations require.

> READY FOR AGENT REVIEW is not a lodgement or correctness guarantee. Any estimate is before unverified ATO account adjustments or debt offsets and is not a promise of the eventual payment.
