# Agent review pack: DEMO-2026-007

## 1. Header

| | |
|---|---|
| Case reference | DEMO-2026-007 (fictional demo) |
| Income year | 2025-26 (finished 30 June 2026, so not a projection) |
| **Status** | **PARTIAL DRAFT**: bank interest is unresolved, so no refund or payable figure is given |
| Write mode | READ_ONLY. Nothing in the client files was changed |
| Folder permissions | Not verified. This is a local export, with no Drive connector |

**Main issue.** The client answered that they had only wages. ATO pre-fill shows interest from two banks:

- **Wattle Bank:** the client's own statement shows $281.30, but pre-fill shows $318.77, a difference of $37.47.
- **Banksia Mutual:** pre-fill shows $96.40. There is no statement, and the client didn't mention it.

## 2. Confirmed facts and scope check

| Condition | Position | Source |
|---|---|---|
| Full-year Australian tax resident | Yes | Agent determination |
| Full tax-free threshold | Yes | Agent determination |
| One employer | Yes | Client answer (questionnaire Q1); one income statement sighted |
| Adult | Yes, born 1991 | Client answer (Q4) |
| No other income except bank interest | **Not yet established.** Q2 ("No, only my wages") is contradicted by both interest documents | Questionnaire Q2; `05_Bank_Interest` |
| Medicare entitlement, whole year | Yes | Client answer (Q9) |
| Spouse or dependants | None | Client answer (Q7) |
| Private hospital cover | None all year | Client answer (Q6) |
| Study or training loan | None | Client answer (Q5) |
| Investment losses or trust distributions | None | Client answer (Q10) |
| Deductions | None | Agent determination; also client answer (Q8) |
| Private health rebate adjustment | None | Agent determination |

Bank interest is in scope, so the case can be completed once the interest is settled.

## 3. Evidence table

| Item | Amount | Document reference | Fact status | Agent approval of tax treatment |
|---|---|---|---|---|
| Gross salary/wages, Kookaburra Print Pty Ltd | $68,500.00 | `02_Employment_Income/income_statement_2025-26.md` (marked "Tax ready") | Sighted | Pending review |
| PAYG tax withheld | $12,900.00 | Same | Sighted | Pending review |
| Allowances, reportable fringe benefits, reportable super, lump sums | $0.00 each | Same | Sighted | Pending review |
| Wattle Bank interest, bank statement | $281.30 | `05_Bank_Interest/saver_statement.md` (sole holder, full year) | **Conflicting** | **Decision needed** |
| Wattle Bank interest, pre-fill | $318.77 | `05_Bank_Interest/ato_prefill_report.md` | **Conflicting** | **Decision needed** |
| Banksia Mutual interest, pre-fill | $96.40 | `05_Bank_Interest/ato_prefill_report.md` | **Bank statement missing**; not declared by client | **Decision needed** |
| Tax withheld from interest (no TFN) | $0.00 for both banks | Pre-fill; the Wattle statement agrees | Sighted for Wattle; pre-fill only for Banksia | Pending |
| Deductions | None | Agent's instruction | Agent-reported | Confirmed: none |

### Bank interest by account

| Account | Whole-account interest | Client's share | TFN tax withheld | Pre-fill | Used in ledger |
|---|---|---|---|---|---|
| Wattle Bank online saver | $281.30 (statement) | All: statement shows sole holder | $0.00 | $318.77, $37.47 higher | **No**, until you decide |
| Banksia Mutual | Not established | Not established: sole or joint unknown | $0.00 per pre-fill; no statement | $96.40 | **No**, until evidenced |

The documents don't explain the Wattle difference. One possibility to check is a second or closed Wattle account, because the statement covers only one account and the pre-fill line doesn't identify which accounts it includes.

## 4. Calculation ledger and sources

> **These are wages-only subtotals, not the return.** Interest is known to exist and is left out only because the amount isn't settled. Taxable income, tax and Medicare levy will all rise.

| # | Line | Inputs and formula | Result | Rounding | Source |
|---|---|---|---|---|---|
| 1 | Gross salary/wages | Income statement | $68,500.00 | As stated | Income statement |
| 1a | Gross bank interest | Not settled | **Unresolved** | Total cut to whole dollars once settled | R2 |
| 2 | Less: deductions | None | $0.00 | None | Agent |
| 3 | Taxable income, *wages only* | 68,500.00 - 0.00 | $68,500 | Whole dollars, cents dropped | R1 |
| 4 | Income tax, *wages only* | 16% x (45,000 - 18,200) + 30% x (68,500 - 45,000) | $11,338.00 | Nearest cent | R3 |
| 5 | Less: low income tax offset | Income is above the $66,667 cut-out | $0.00 | Nearest cent | R4 |
| 6 | Medicare levy, *wages only* | Lesser of 2% x 68,500 and 10% x (68,500 - 28,011) | $1,370.00 | Nearest cent | R5 |
| 6a | Medicare levy surcharge | 68,500 is below 101,000; interest of this size can't change that | Not applicable | - | R6 |
| 7 | Study loan | Client answer: never had one | Not applicable | - | Questionnaire Q5 |
| 7 | Private health rebate adjustment | Agent: none | Not applicable | - | Agent |
| | Subtotal of lines 4 to 6a, *wages only* | 11,338.00 - 0.00 + 1,370.00 | $12,708.00 | | |
| 8 | **Total estimated liability** | | **Withheld** | | |
| 9 | PAYG withheld | Income statement | $12,900.00 | As stated | Income statement |
| 9 | TFN tax withheld from interest | Depends on line 1a | **Unresolved** ($0.00 on current documents) | | |
| 10 | **Estimated refund or payable** | | **Withheld** | | |

### What the interest decision is worth

Illustrations only, to show the size of the issue. None has been adopted. At this income, each whole dollar of interest adds 32 cents (30% tax plus 2% Medicare levy).

| If the interest used were | Total | Whole dollars | Added tax and levy |
|---|---|---|---|
| Wattle statement only (leaves out Banksia) | $281.30 | $281 | $89.92 |
| Wattle statement + Banksia pre-fill | $377.70 | $377 | $120.64 |
| Both pre-fill amounts | $415.17 | $415 | $132.80 |

### Rules used

Basis for every row: **agent-supplied: practice rates file, verified by "Demo agent (fictional test fixture)" on 2026-12-24**. I did not check the values against the ATO website. Access dates are those recorded in the file (2026-12-24).

| Ref | Rule | Value | ATO page title and URL | Section |
|---|---|---|---|---|
| R1 | Taxable income rounding | Drop cents | [ATO guidance on rounding taxable income](https://www.ato.gov.au/) (**the file links only to the ATO home page**) | 2025-26 |
| R2 | Gross interest rounding | Drop cents from the total | [10 Gross interest](https://www.ato.gov.au/individuals-and-families/your-tax-return/instructions-to-complete-your-tax-return/paper-tax-return-instructions/2026/income-questions-1-12-individual-tax-return-2026/10-gross-interest-2026) | 2025-26, label L |
| R3 | Resident tax rates | 0% to 18,200; 16% to 45,000; 30% to 135,000; 37% to 190,000; 45% above | [Tax rates – Australian residents](https://www.ato.gov.au/tax-rates-and-codes/tax-rates-australian-residents) | 2025–26 |
| R4 | Low income tax offset | Max 700; reduces 5% from 37,500 and 1.5% from 45,000 to 66,667 | [Low income tax offset](https://www.ato.gov.au/individuals-and-families/income-deductions-offsets-and-records/tax-offsets/low-income-tax-offset) | 2025-26 |
| R5 | Medicare levy | 2%; low-income threshold 28,011; shade-in 10% | [Medicare levy reduction for low-income earners](https://www.ato.gov.au/individuals-and-families/medicare-and-private-health-insurance/medicare-levy/medicare-levy-reduction/medicare-levy-reduction-for-low-income-earners) | 2025-26, single |
| R6 | Medicare levy surcharge | Starts above 101,000 (single) | [Medicare levy surcharge income, thresholds and rates](https://www.ato.gov.au/individuals-and-families/medicare-and-private-health-insurance/medicare-levy-surcharge/medicare-levy-surcharge-income-thresholds-and-rates) | 2025-26, singles |

**Cross-check:** a separately written calculation gave the same tax ($11,338.00), offset ($0.00), levy ($1,370.00) and subtotal ($12,708.00). It uses the same rates file, so it tests the arithmetic, not the rates. No ATO calculator was used.

## 5. Missing facts and next questions

Blocking the final figure:

- Which Wattle Bank amount to use.
- Banksia Mutual: a statement for 1 July 2025 to 30 June 2026, whether the account is sole or joint, and the client's share.
- Confirmation that every interest-earning account is accounted for.

**Question 1. Wattle Bank: the statement shows $281.30 and ATO pre-fill shows $318.77. Which should be used?**
*Why it matters: the interest total can't be settled until this is decided.*
- A. The bank statement
- B. The pre-fill amount
- C. Neither yet. I'll check with the bank or client
- D. Not sure
- E. Write my own answer: ______

**Question 2. Banksia Mutual: pre-fill shows $96.40. Whose account is it?**
*Why it matters: only the client's share is taxed, and pre-fill may already be split between joint holders. Please also send the bank's annual interest summary.*
- A. The client's alone
- B. Joint (please give the client's share and the basis for it)
- C. Not the client's, or the client disputes it
- D. Not sure
- E. Write my own answer: ______

**Question 3. Did any other accounts pay the client interest during the year, including joint, term deposit and closed accounts?**
*Why it matters: the client said they had none, and pre-fill can also be incomplete.*
- A. No, only the accounts behind these two pre-fill lines
- B. Yes (please send a statement for each)
- C. Not sure
- D. Write my own answer: ______

## 6. Proposed return-field mapping

| Item | Label | Source | Amount |
|---|---|---|---|
| Gross interest | Question 10, label L | Practice rates file, citing the ATO 2026 paper return instructions | Withheld |

Other labels are left out because no instruction source for them was supplied.

## 7. Review note for the agent

Before lodgement, please check:

- **Interest:** resolve the three questions above, and have the client correct questionnaire answer 2.
- **Other income:** because answer 2 was wrong about interest, reconfirm the rest of it (dividends, government payments, rent, side business, foreign income, crypto and shares). The pre-fill supplied is an extract, so check the full report.
- **Client-only answers:** study loan, Medicare entitlement, no spouse or dependants, and no hospital cover rest on the questionnaire alone.
- **Income statement:** still "Tax ready" and unamended at lodgement, and in agreement with pre-fill. The extract supplied shows no wages line.
- **Residency and tax-free threshold:** your determinations, recorded as given.
- **Rates file:** labelled a fictional test fixture, so don't use it for a real client. Its taxable income rounding source needs a specific ATO page.
- **Client identity:** verify under TPB requirements.

> READY FOR AGENT REVIEW is not a lodgement or correctness guarantee. Any estimate is before unverified ATO account adjustments or debt offsets and is not a promise of the eventual payment.

This pack is **PARTIAL DRAFT** and has not reached that status.

## Appendix: file manifest

There are no Drive file IDs because this is a local export. All files were read in full.

| File | Type | Notes |
|---|---|---|
| `01_Client_Answers/questionnaire.md` | Client answers | Answer 2 conflicts with the interest documents |
| `02_Employment_Income/income_statement_2025-26.md` | Income statement | Tax ready |
| `05_Bank_Interest/ato_prefill_report.md` | ATO pre-fill extract | Two interest lines; no report date shown |
| `05_Bank_Interest/saver_statement.md` | Annual interest summary | Wattle Bank only |
| `practice-rates/2025-26.json` | Practice's internal file | Not client evidence |

No `03_Deductions` or `04_Health_and_Other_Checks` files were supplied. That isn't treated as an answer: those facts come from you or the questionnaire.
