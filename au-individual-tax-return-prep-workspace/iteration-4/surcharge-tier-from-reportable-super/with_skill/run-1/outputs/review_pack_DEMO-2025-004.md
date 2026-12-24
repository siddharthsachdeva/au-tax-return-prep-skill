# Agent review pack: DEMO-2025-004

## 1. Header

- **Case reference:** DEMO-2025-004 (fictional demo data)
- **Income year:** 2024-25 (1 July 2024 to 30 June 2025, finished)
- **Status: READY FOR AGENT REVIEW**
- **Draft result: estimated amount payable $695.50**
- **Write mode:** READ_ONLY. Nothing was written to the client folder. This pack is a local file.
- **Folder:** local export of the client upload folder, because no Drive connector was available. Permissions and Drive file IDs were not checked.

**Main point to review:** the Medicare levy surcharge applies at the second tier, 1.25%, not 1%. Salary alone ($111,000) is in the 1% tier. Adding reportable employer super ($6,000) makes income for surcharge purposes $117,000, over the $113,000 tier threshold. The 1.25% is charged on $111,000, not on $117,000.

## 2. Confirmed facts and scope check

| Condition | Finding | Source |
|---|---|---|
| Fictional data, no client permission issue | Confirmed | Agent, in the request |
| One employer | Yes | Client answer, Q1; one income statement supplied |
| No other income | None | Client answer, Q2 |
| Bank interest | None. The only account pays 0% interest | Client answer, Q2 |
| Full-year Australian tax resident | Yes | Agent determination |
| Full tax-free threshold | Yes | Agent determination |
| Adult | Age 34 at 30 June 2025 | Client answer, Q4 |
| Deductions | None | Agent confirmation; client answer, Q8 |
| Entitled to Medicare all year | Yes, so no levy exemption | Client answer, Q9 |
| Spouse or dependants | None during the year | Client answer, Q7 |
| Private hospital cover | None at any time (extras only), so 365 days without cover | Client answer, Q6 |
| Net investment losses or family trust distributions | None | Client answer, Q10 |
| Study or training loan | None, never had one | Client answer, Q5 |
| Private health insurance rebate | No adjustment needed | Agent determination |

The case is within version-one scope.

## 3. Evidence table

| Item | Amount | Document reference | Fact status | Agent approval of tax treatment |
|---|---|---|---|---|
| Gross salary and wages | $111,000.00 | `02_Employment_Income/income_statement_2024-25.md`, "Gross payments" | Sighted; status "Tax ready" | For review |
| PAYG tax withheld | $27,000.00 | Same file, "Total tax withheld" | Sighted | For review |
| Reportable employer super contributions | $6,000.00 | Same file, "Reportable employer superannuation contributions" | Sighted | For review: not taxable income, but counted for the surcharge tier |
| Reportable fringe benefits | $0.00 | Same file, "Reportable fringe benefits amount" | Sighted | For review |
| Allowances, lump sums, termination payments | $0.00 each | Same file | Sighted | Nothing to treat |
| Superannuation guarantee | $12,765.00 | Same file, marked "not taxable, info only" | Sighted | Left out of every calculation |
| Bank interest | None | `01_Client_Answers/questionnaire.md`, Q2 | Client-reported; ATO pre-fill not supplied | For review |
| Deductions | None | Agent's request; questionnaire, Q8 | Agent-reported | Confirmed by agent |
| No hospital cover | 365 days | Questionnaire, Q6 | Client-reported; no insurer statement supplied | For review |

### Files in the upload folder

| File | Type | Read status | Notes |
|---|---|---|---|
| `01_Client_Answers/questionnaire.md` | Questionnaire | Read | All 10 questions answered |
| `02_Employment_Income/income_statement_2024-25.md` | Income statement transcript | Read | Full year, tax ready, identifiers masked |
| `04_Health_and_Other_Checks/README.md` | Placeholder note | Read | Says there are no documents and refers to the questionnaire |

There are no `03_Deductions` or `05_Bank_Interest` folders. "None" for those items rests on the confirmations above, not on the missing folders. No duplicates or conflicting figures were found.

## 4. Calculation ledger and sources

| # | Line | Inputs and formula | Result | Rounding |
|---|---|---|---|---|
| 1 | Gross salary and wages | Income statement | $111,000.00 | As stated |
| 1a | Gross bank interest | No interest-paying accounts | $0.00 | None |
| 2 | Less: deductions | None, agent confirmed | $0.00 | None |
| 3 | **Taxable income** | 111,000.00 + 0.00 - 0.00 | **$111,000.00** | Cents ignored |
| 4 | Income tax | 16% x (45,000 - 18,200) + 30% x (111,000 - 45,000) | $24,088.00 | Nearest cent |
| 5 | Less: low income tax offset | Fully phased out at $66,667 | $0.00 | Nearest cent |
| 6 | Medicare levy | 2% x 111,000. The low-income reduction doesn't apply | $2,220.00 | Nearest cent |
| 6a | Medicare levy surcharge | 1.25% x 111,000 x 365/365 days (see below) | $1,387.50 | Nearest cent |
| 7 | Study loan repayment | Verified not applicable (client answer, Q5) | - | - |
| 7 | Private health insurance rebate | Verified not applicable (agent determination) | - | - |
| 8 | **Total estimated liability** | 24,088.00 - 0.00 + 2,220.00 + 1,387.50 | **$27,695.50** | - |
| 9 | Less: PAYG withheld | Income statement | $27,000.00 | As stated |
| 10 | **Estimated amount payable** | 27,695.50 - 27,000.00 | **$695.50** | - |

### How the surcharge was worked out

| Step | Working | Result |
|---|---|---|
| Income for surcharge purposes (sets the tier) | 111,000 taxable income + 0 fringe benefits + 6,000 reportable super + 0 investment losses + 0 trust amounts | $117,000 |
| Tier, single with no dependants | Over $113,000, not over $151,000 | 1.25% |
| Amount the rate applies to | 111,000 taxable income + 0 fringe benefits. Reportable super is excluded | $111,000 |
| Days without hospital cover | Extras-only cover is not hospital cover | 365 of 365 |
| Surcharge | 1.25% x 111,000 | $1,387.50 |

**How much depends on the $6,000:** if the reportable super were nil, the rate would be 1%, the surcharge $1,110.00 and the amount payable $418.00. The difference is $277.50.

### Rules used

Basis for every rule: **agent-supplied: practice rates file (`practice-rates/2024-25.json`), verified by "Demo agent (fictional test fixture)" on 2026-12-21**. The file records an access date of 2026-12-21 for each source. I did not open the ATO pages or verify the rates independently.

| Rule | Value | ATO page title in the file | URL in the file | Year/section |
|---|---|---|---|---|
| Taxable income rounding | Cents ignored | ATO guidance on rounding taxable income (cents ignored) | https://www.ato.gov.au/ (home page only) | 2024-25 |
| Resident tax rates | 0% to $18,200; 16% to $45,000; 30% to $135,000; 37% to $190,000; 45% above | Tax rates – Australian residents | https://www.ato.gov.au/tax-rates-and-codes/tax-rates-australian-residents | Resident tax rates 2024–25 |
| Low income tax offset | $700 maximum; reduces by 5% from $37,500 and 1.5% from $45,000 to $66,667 | Low income tax offset | https://www.ato.gov.au/ (home page only) | 2024-25 |
| Medicare levy | 2%; low-income threshold $27,222; 10% shade-in | Medicare levy reduction for low-income earners | https://www.ato.gov.au/ (home page only) | 2024-25 single threshold |
| Medicare levy surcharge | 1% over $97,000; 1.25% over $113,000; 1.5% over $151,000 | Medicare levy surcharge income, thresholds and rates | https://www.ato.gov.au/individuals-and-families/medicare-and-private-health-insurance/medicare-levy-surcharge/medicare-levy-surcharge-income-thresholds-and-rates | 2024-25, singles |

### Cross-check

A separately written calculation (`cross_check.py`) gave the same figure for every component and the same $695.50 payable. It uses the same rates file, so it checks the arithmetic, not the rates. No ATO calculator was used.

## 5. Missing facts, unresolved components and next questions

- No blockers, and no questions that must be answered before your review.
- Not supplied: ATO pre-fill report and private health insurer statement. The figures rest on the client's answers for those items.

## 6. Proposed return-field mapping

Not included. The 2024-25 ATO return instructions were not consulted, so no labels are suggested.

## 7. Review note for the agent

Check before lodgement:

1. **Reportable employer super of $6,000.** Confirm it with the final income statement, because it moves the client into the 1.25% tier.
2. **Hospital cover.** Confirm with the insurer's statement that the policy was extras only for all 365 days.
3. **Rates file sources.** The rounding, low income tax offset and Medicare levy entries link only to the ATO home page. Replace them with the specific pages. The sign-off is also marked as a fictional test fixture, so don't use this file for a real client.
4. **ATO pre-fill.** Compare wages, withholding, reportable super, any interest and private health details.
5. **Client-reported facts.** Confirm no study loan, no spouse or dependants, no other income, and full-year Medicare entitlement.
6. **Your determinations.** Residency, tax-free threshold, no deductions and no rebate adjustment are recorded as you gave them.
7. **Client identity.** Complete verification under your TPB obligations.

> READY FOR AGENT REVIEW is not a lodgement or correctness guarantee. Any estimate is before unverified ATO account adjustments or debt offsets and is not a promise of the eventual payment.
