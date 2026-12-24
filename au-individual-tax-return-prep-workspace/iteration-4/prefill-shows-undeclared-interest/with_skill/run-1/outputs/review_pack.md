# Agent review pack: DEMO-2026-007

## 1. Header

- **Case reference:** DEMO-2026-007 (fictional demo case)
- **Income year:** 2025-26 (1 July 2025 to 30 June 2026; year finished, so not a projection)
- **Status: PARTIAL DRAFT.** The wages workings are supported. Bank interest is unresolved, so the final refund or payable figure is withheld.
- **Write mode:** READ_ONLY. Nothing was written to Drive or to the client's files.
- **Folder:** a local export was used because no Google Drive connector is available. Folder permissions, file IDs and the completeness of the export were not verified.

**Main issue:** the client said they had no income other than wages. ATO pre-fill shows interest from two banks, and the one bank statement supplied doesn't match pre-fill.

## 2. Confirmed facts and scope check

| Condition | Position | Source |
|---|---|---|
| Australian tax resident, full year | Yes | Agent determination |
| Full tax-free threshold | Yes | Agent determination |
| One employer | Yes, Kookaburra Print Pty Ltd | Client answer, questionnaire Q1; one income statement sighted |
| No other income except bank interest | **Not yet established.** The client's "No, only my wages" is contradicted by the interest documents | Questionnaire Q2, against both files in `05_Bank_Interest` |
| Adult | Yes, 35 at 30 June 2026 | Client answer, Q4 |
| Deductions | None | Agent determination; client answer, Q8 |
| Private health insurance rebate adjustment | None | Agent determination; client answer, Q6 |
| Entitled to Medicare all year | Yes | Client answer, Q9 |
| Spouse or dependants | None | Client answer, Q7 |
| Study or training loan | None | Client answer, Q5 |
| Investment losses or family trust distributions | None | Client answer, Q10 |

Bank interest is within scope, so the case can still be completed once the interest is settled.

## 3. Evidence table

| Item | Amount | Document reference | Fact status | Agent approval of tax treatment |
|---|---|---|---|---|
| Gross salary and wages | $68,500.00 | `02_Employment_Income/income_statement_2025-26.md`, table; status "Tax ready" | Sighted | Pending review |
| PAYG tax withheld | $12,900.00 | Same | Sighted | Pending review |
| Allowances, lump sums | $0.00 each | Same | Sighted | Not needed |
| Reportable fringe benefits, reportable employer super | $0.00 each | Same | Sighted | Not needed |
| Wattle Bank interest, bank summary (sole, full year) | $281.30 | `05_Bank_Interest/saver_statement.md`, table | **Conflicting** | Needed (question 1) |
| Wattle Bank interest, pre-fill | $318.77 | `05_Bank_Interest/ato_prefill_report.md`, row 1 | **Conflicting** | Needed (question 1) |
| Banksia Mutual interest, pre-fill | $96.40 | `05_Bank_Interest/ato_prefill_report.md`, row 2 | **Statement missing**; ownership unknown | Needed (question 2) |
| Hospital cover | None all year | `01_Client_Answers/questionnaire.md`, Q6 | Client-reported | Not needed at this income |

No `03_Deductions` or `04_Health_and_Other_Checks` files were supplied. The positions above rest on your determinations and the client's answers, not on those folders being absent.

## 4. Calculation ledger and sources

### Bank interest by account

| Account | Bank evidence, whole account | Pre-fill | Difference | Client's share | TFN tax withheld | Included so far |
|---|---|---|---|---|---|---|
| Wattle Bank online saver | $281.30 | $318.77 | $37.47 | 100% (statement says sole holder) | $0.00 in both documents | **No**, amount in conflict |
| Banksia Mutual | No statement | $96.40 | Can't compare | Not established | $0.00 on pre-fill only | **No**, no bank evidence or ownership |

### Ledger: wages only, bank interest NOT included

These are subtotals, not a completed result.

| Line | Formula | Result | Rounding | Source |
|---|---|---|---|---|
| Gross salary and wages | From income statement | $68,500.00 | As stated | Income statement |
| Gross bank interest | Both accounts excluded until resolved | **Unresolved** | Whole dollars, on the total | R1 |
| Less: approved deductions | None | $0.00 | None | Agent determination |
| Taxable income before interest | 68,500 - 0 | $68,500 | Whole dollars | R2 |
| Income tax | 0.16 x (45,000 - 18,200) + 0.30 x (68,500 - 45,000) | $11,338.00 | Nearest cent | R3 |
| Less: low income tax offset | Taxable income is above $66,667, where the offset reaches nil | $0.00 | Nearest cent | R4 |
| Medicare levy | Lower of 0.02 x 68,500 and 0.10 x (68,500 - 28,011) | $1,370.00 | Nearest cent | R5 |
| Medicare levy surcharge | $68,500 is below the $101,000 single threshold | Not applicable | - | R6 |
| Study loan; private health rebate adjustment | Client answer; agent determination | Not applicable | - | Case evidence |
| **Subtotal before interest** | 11,338.00 + 1,370.00 | **$12,708.00** | - | - |
| PAYG withheld (credit, shown separately) | From income statement | $12,900.00 | As stated | Income statement |
| Total liability; refund or payable | - | **WITHHELD** | - | Interest unresolved |

### Effect of the interest

- Any interest added will increase tax. On these rates it is taxed at 32% (30% income tax plus 2% Medicare levy).
- For scale only: if both pre-fill amounts were the client's in full ($415.17, or $415 in whole dollars), tax and levy would rise by $132.80. This is not a recommendation to use pre-fill, and it is not a ceiling, because other accounts may exist.
- The known amounts don't change the bracket, the nil low income tax offset or the surcharge result. Income is $32,500 below the surcharge threshold.

### Rules table

Basis for every row: agent-supplied, practice rates file `practice-rates/2025-26.json`, verified by "Demo agent (fictional test fixture)" on 2026-12-24. I did not check the values against ATO pages. The access date recorded in the file is 2026-12-24 for all rows.

| Ref | Rule | Value | ATO page title | Year/section |
|---|---|---|---|---|
| R1 | Gross interest rounding | Drop cents from the total | [10 Gross interest](https://www.ato.gov.au/individuals-and-families/your-tax-return/instructions-to-complete-your-tax-return/paper-tax-return-instructions/2026/income-questions-1-12-individual-tax-return-2026/10-gross-interest-2026) | 2025-26, label L |
| R2 | Taxable income rounding | Drop cents | ATO guidance on rounding taxable income ([ATO home page only](https://www.ato.gov.au/)) | 2025-26 |
| R3 | Resident rates | 0% to $18,200; 16% to $45,000; 30% to $135,000; 37% to $190,000; 45% above | [Tax rates – Australian residents](https://www.ato.gov.au/tax-rates-and-codes/tax-rates-australian-residents) | 2025–26 |
| R4 | Low income tax offset | Maximum $700; reduces by 5% from $37,500 to $45,000, then 1.5% to $66,667 | [Low income tax offset](https://www.ato.gov.au/individuals-and-families/income-deductions-offsets-and-records/tax-offsets/low-income-tax-offset) | 2025-26 |
| R5 | Medicare levy | 2%; nil up to $28,011; 10% shade-in above that | [Medicare levy reduction for low-income earners](https://www.ato.gov.au/individuals-and-families/medicare-and-private-health-insurance/medicare-levy/medicare-levy-reduction/medicare-levy-reduction-for-low-income-earners) | 2025-26, single |
| R6 | Medicare levy surcharge | Single threshold $101,000 | [Medicare levy surcharge income, thresholds and rates](https://www.ato.gov.au/individuals-and-families/medicare-and-private-health-insurance/medicare-levy-surcharge/medicare-levy-surcharge-income-thresholds-and-rates) | 2025-26, singles |

**Cross-check:** a separately written calculation using a different method gave the same income tax, offset, Medicare levy and $12,708.00 subtotal. It used the same rates file, so it checks the arithmetic, not the rates. No ATO calculator was used.

## 5. Missing facts, unresolved components and next questions

- **Wattle Bank:** the bank summary and pre-fill differ by $37.47. The documents don't explain why.
- **Banksia Mutual:** no bank statement, and it isn't known whether the account is sole or joint.
- **Completeness:** the client's "no other income" answer is wrong on the evidence, so the account list can't be treated as complete. The same question covered dividends, government payments, rent, business, foreign income, crypto and share sales, so ask the client to confirm those again too.

**1. Which Wattle Bank figure should be used?** The bank's annual summary shows $281.30 and ATO pre-fill shows $318.77, a difference of $37.47. This sets the income for that account.
- A. The bank statement, $281.30
- B. The pre-fill amount, $318.77
- C. Neither yet. I'll check with the bank or client (for example, for a second Wattle Bank account)
- D. Not sure
- E. Write my own answer: ______

**2. What is the Banksia Mutual account?** Pre-fill shows $96.40, but there is no statement. I need to know who owns it, because only the client's share is taxed.
- A. The client's sole account (please send the annual interest summary)
- B. A joint account (please send the summary, plus the client's share and its basis)
- C. Not the client's money, or a pre-fill error
- D. Not sure
- E. Write my own answer: ______

**3. Which accounts paid the client interest during the year, including joint, term deposit and closed accounts?** The client answered "only my wages", which the pre-fill and the bank statement both contradict.
- A. Only Wattle Bank and Banksia Mutual
- B. There are others (please send a statement for each)
- C. Not sure
- D. Write my own answer: ______

## 6. Proposed return-field mapping

| Item | Label | Basis |
|---|---|---|
| Gross interest (once resolved) | Question 10, label L | Practice rates file, citing the ATO 2026 instructions; not independently checked |

Other labels are left out because they weren't confirmed from official instructions.

## 7. Review note for the agent

Before lodgement, please check:

- The three interest questions above, then have the ledger re-run.
- The client's other questionnaire answers, given that Q2 was wrong. Medicare entitlement, spouse, study loan and hospital cover all rest on that questionnaire alone.
- Your residency and tax-free threshold determinations.
- That the income statement is still the final, tax-ready version.
- The rates file: the source for taxable income rounding points only to the ATO home page, and the sign-off is labelled a fictional test fixture. Don't use this file for a real client.
- Client identity verification under your TPB obligations.

> READY FOR AGENT REVIEW is not a lodgement or correctness guarantee. Any estimate is before unverified ATO account adjustments or debt offsets and is not a promise of the eventual payment.

This case is not yet at that status. It is a PARTIAL DRAFT.
