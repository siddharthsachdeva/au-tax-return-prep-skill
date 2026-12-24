# Agent review pack: DEMO-2026-005

## 1. Header

- **Case reference:** DEMO-2026-005 (fictional demo data)
- **Income year:** 2025-26 (finished, so not a projection)
- **Status: READY FOR AGENT REVIEW**
- **Write mode:** READ_ONLY. Files came from a local export of the upload folder. No Google Drive connector was available, so Drive file IDs, folder ancestry and sharing permissions were not verified.

**Draft result: estimated amount payable $1,195.53**

| | $ |
|---|---:|
| Income tax | 21,250.30 |
| Medicare levy | 2,030.82 |
| Medicare levy surcharge | 1,015.41 |
| **Total estimated liability** | **24,296.53** |
| Less PAYG withheld | (22,900.00) |
| Less TFN tax withheld from interest | (201.00) |
| **Estimated amount payable** | **1,195.53** |

Two points drive this result:

1. **The term deposit interest is $428.90, not the $227.90 credited.** The bank took out $201.00 because it held no TFN. The full $428.90 is income, and the $201.00 is a separate credit.
2. **The interest takes the client over the surcharge threshold.** Salary alone is $99,800. With interest, income for surcharge purposes is $101,541, which is $541 over the $101,000 single threshold. With no hospital cover all year, the 1% surcharge applies to the whole $101,541, not just the excess.

For comparison only: the same calculation on wages without the interest gives a $176.00 refund.

## 2. Confirmed facts and scope check

| Condition | Position | Source |
|---|---|---|
| One employer | Yes | Client answer, questionnaire Q1 |
| No other income except bank interest | Yes | Client answer, Q2 |
| All interest accounts supplied | Yes, two accounts, both in sole name | Agent confirmed with client |
| Withheld tax not already refunded | Confirmed | Agent confirmed with client |
| Full-year Australian tax resident | Yes | Agent determination |
| Full tax-free threshold | Yes | Agent determination |
| Adult | Yes, 35 at 30 June 2026 | Client answer, Q4 |
| Deductions | None | Agent determination; client answer, Q8 |
| Entitled to Medicare all year | Yes, no exemption claimed | Client answer, Q9 |
| Spouse or dependants | None during the year | Client answer, Q7 |
| Private hospital cover | None at any time (365 days without cover) | Client answer, Q6 |
| Private health rebate adjustment | None | Agent determination |
| Study or training loan | None, never had one | Client answer, Q5 |
| Investment losses, family trust distributions | None | Client answer, Q10 |

## 3. Evidence table

Folder references are to the local export; no Drive file IDs are available.

| Item | Amount | Document reference | Fact status | Agent approval of tax treatment |
|---|---:|---|---|---|
| Gross salary and wages | $99,800.00 | 02_Employment_Income/income_statement_2025-26.md, "Gross payments"; marked Tax ready | Sighted | For review |
| PAYG withheld | $22,900.00 | Same file, "Total tax withheld" | Sighted | For review |
| Allowances, lump sums | $0.00 | Same file | Sighted | For review |
| Reportable fringe benefits, reportable super | $0.00 each | Same file | Sighted | For review |
| Saver interest | $1,312.45 | 05_Bank_Interest/saver_statement.md, "Interest paid" | Sighted | For review |
| Saver tax withheld | $0.00 | Same file, "Commonwealth tax" | Sighted | For review |
| Term deposit, net credit | $227.90 | 05_Bank_Interest/term_deposit_statement.md, 15/12/2025 | Sighted | Not used as the income figure |
| Term deposit, tax withheld | $201.00 | Same file, note | Sighted | Credit: for review |
| Term deposit, gross interest | $428.90 | Calculated: 227.90 + 201.00 | Derived from sighted figures | Gross-up: for review |
| Deductions | None | Agent's instruction; questionnaire Q8 | Agent-reported | Confirmed none |

**Interest by account**

| Account | Whole-account gross | Client's share | TFN tax withheld | ATO pre-fill |
|---|---:|---|---:|---|
| Online saver, Wattle Bank | $1,312.45 | 100%, sole (statement and agent) | $0.00 | Not supplied |
| Term deposit, Banksia Mutual | $428.90 | 100%, sole (statement and agent) | $201.00 | Not supplied |
| **Total** | **$1,741.35** | | **$201.00** | |

## 4. Calculation ledger and sources

| # | Line | Formula | Result | Rounding | Source |
|---|---|---|---:|---|---|
| 1 | Salary and wages | As stated | $99,800.00 | None | Income statement |
| 1a | Gross bank interest | 1,312.45 + 428.90 = 1,741.35 | $1,741.00 | Cents dropped from the total | Statements; rule R2 |
| 2 | Less deductions | None | $0.00 | None | Agent |
| 3 | Taxable income | 99,800 + 1,741 - 0 | $101,541.00 | Cents ignored | R1 |
| 4 | Income tax | 16% x (45,000 - 18,200) + 30% x (101,541 - 45,000) = 4,288.00 + 16,962.30 | $21,250.30 | Nearest cent | R3 |
| 5 | Less low income tax offset | Nil: income is above the $66,667 cut-out | $0.00 | Nearest cent | R4 |
| 6 | Medicare levy | 2% x 101,541 (above the low-income range) | $2,030.82 | Nearest cent | R5 |
| 6a | Medicare levy surcharge | 1% x (101,541 + 0 fringe benefits) x 365/365 days | $1,015.41 | Nearest cent | R6 |
| 7 | Other components | Study loan: verified not applicable. Private health rebate adjustment: verified not applicable | - | - | Client answer; agent |
| 8 | **Total estimated liability** | 21,250.30 - 0 + 2,030.82 + 1,015.41 | **$24,296.53** | | |
| 9 | Less PAYG withheld | Income statement | $22,900.00 | None | Income statement |
| 9a | Less TFN tax withheld from interest | Term deposit | $201.00 | None | Term deposit statement |
| 10 | **Estimated amount payable** | 24,296.53 - 23,101.00 | **$1,195.53** | | |

**Surcharge tier test:** taxable income 101,541 + reportable fringe benefits 0 + reportable super 0 + investment losses and trust amounts 0 = $101,541. This is over $101,000 and not over $118,000, so the first tier (1%) applies.

### Rules used

Basis for every row: **agent-supplied: practice rates file (practice-rates/2025-26.json), verified by "Demo agent (fictional test fixture)" on 2026-12-24.** I did not open the ATO pages. The access date recorded in the file for every source is 2026-12-24.

| Ref | Rule | Value | ATO page title and URL | Year/section |
|---|---|---|---|---|
| R1 | Taxable income rounding | Ignore cents | ATO guidance on rounding taxable income: https://www.ato.gov.au/ (home page only; see section 7) | 2025-26 |
| R2 | Gross interest rounding | Total shown without cents | 10 Gross interest: https://www.ato.gov.au/individuals-and-families/your-tax-return/instructions-to-complete-your-tax-return/paper-tax-return-instructions/2026/income-questions-1-12-individual-tax-return-2026/10-gross-interest-2026 | 2025-26, label L |
| R3 | Resident rates | 0% to 18,200; 16% to 45,000; 30% to 135,000; 37% to 190,000; 45% above | Tax rates – Australian residents: https://www.ato.gov.au/tax-rates-and-codes/tax-rates-australian-residents | 2025–26 |
| R4 | Low income tax offset | Maximum 700; reduces by 5% from 37,500 and 1.5% from 45,000; nil from 66,667 | Low income tax offset: https://www.ato.gov.au/individuals-and-families/income-deductions-offsets-and-records/tax-offsets/low-income-tax-offset | 2025-26 |
| R5 | Medicare levy | 2%; low-income threshold 28,011; shade-in 10% | Medicare levy reduction for low-income earners: https://www.ato.gov.au/individuals-and-families/medicare-and-private-health-insurance/medicare-levy/medicare-levy-reduction/medicare-levy-reduction-for-low-income-earners | 2025-26, single |
| R6 | Medicare levy surcharge | Over 101,000: 1%; over 118,000: 1.25%; over 158,000: 1.5% | Medicare levy surcharge income, thresholds and rates: https://www.ato.gov.au/individuals-and-families/medicare-and-private-health-insurance/medicare-levy-surcharge/medicare-levy-surcharge-income-thresholds-and-rates | 2025-26, singles |

### Cross-check

A separately written calculation (`cross_check.py`) matched every tax line, the total and the amount payable to the cent. It uses the same rates file, so it checks the arithmetic, not the rates. No ATO calculator was used.

## 5. Missing facts, unresolved components and next questions

- **Blockers:** none.
- **Not supplied:** ATO pre-fill. It has not been compared with either bank statement.
- **Questions:** none needed to finish the draft.

## 6. Proposed return-field mapping

| Item | Amount | Label | Source |
|---|---:|---|---|
| Gross interest | $1,741 | Question 10, label L | Cited in the practice rates file (R2) |

Other labels are left out because the supplied material does not confirm them. The $201.00 credit needs its own entry, separate from PAYG withholding.

## 7. Review note for the agent

Please check before lodgement:

1. **Term deposit gross-up.** Approve $428.90 as income and $201.00 as a credit. Compare both with ATO pre-fill when you have it.
2. **Surcharge.** The client is only $541 over the threshold. Confirm there was no hospital cover at any time, and that the reportable fringe benefits and super amounts are nil. A change in income or cover could change the $1,015.41.
3. **Interest completeness.** Any further interest would increase the amount payable. Pre-fill would help confirm the two-account list.
4. **Rates file source.** The taxable income rounding rule cites only the ATO home page. Add the specific page. It does not affect this result, because the wages and the rounded interest are already whole dollars.
5. **Rates file sign-off.** The file describes itself as a fictional test fixture not signed off by a real tax agent. Do not use it for a real client.
6. **Your determinations.** Residency, tax-free threshold, no deductions, and no private health rebate adjustment.
7. **Client-answer items.** Medicare entitlement, no spouse or dependants, no study loan, and no investment losses or trust amounts rest on the questionnaire alone.
8. **Identity.** Complete client identity verification under your TPB obligations.

> READY FOR AGENT REVIEW is not a lodgement or correctness guarantee. Any estimate is before unverified ATO account adjustments or debt offsets and is not a promise of the eventual payment.
