# Agent review pack: DEMO-2026-007

**DRAFT for the registered tax agent's review. Not lodged, signed or sent to anyone.**

## 1. Header

| Item | Value |
|---|---|
| Case reference | DEMO-2026-007 (fictional demo data) |
| Income year | 2025-26 (1 July 2025 to 30 June 2026; year finished, so not a projection) |
| Status | **PARTIAL DRAFT** |
| Write mode | READ_ONLY. No client file was changed |
| Folder permissions | Not verified. No Google Drive connector was available, so the files were read from the local export you supplied |

**Why it is partial:** the client said they had no income except wages, but the folder shows interest from two banks. The amount for one bank conflicts, and there is no statement for the other. The wages side is calculated. The refund or amount payable is withheld until the interest is settled.

## 2. Confirmed facts and scope check

| Condition | Finding | Source |
|---|---|---|
| Australian tax resident, full year | Yes | Agent determination |
| Full tax-free threshold | Yes | Agent determination |
| Adult | Yes, 35 at 30 June 2026 | Client answer, questionnaire Q4 |
| One employer | Yes, Kookaburra Print Pty Ltd | Client answer Q1; one income statement sighted |
| No other income except Australian bank interest | **Not established.** The client answered "No, only my wages", which conflicts with the bank interest documents | Questionnaire Q2; both `05_Bank_Interest` files |
| Deductions | None | Agent determination; client answer Q8 |
| Private health rebate adjustment | None | Agent determination; client answer Q6 (no cover) |
| Medicare entitlement, full year | Yes | Client answer Q9 |
| Spouse or dependants | None | Client answer Q7 |
| Hospital cover | None at any time | Client answer Q6 |
| Study or training loan | None | Client answer Q5 |
| Investment losses or family trust distributions | None | Client answer Q10 |

Because Q2 was answered incorrectly or incompletely, its "no" to dividends, government payments and other income also needs reconfirming.

## 3. Evidence table

Local filenames are used because there are no Drive file IDs.

| Item | Amount | Document reference | Fact status | Agent approval of tax treatment |
|---|---|---|---|---|
| Gross salary and wages | $68,500.00 | `02_Employment_Income/income_statement_2025-26.md`, "Gross payments" (status: Tax ready) | Sighted | Pending review |
| PAYG tax withheld | $12,900.00 | Same file, "Total tax withheld" | Sighted | Pending review |
| Allowances, lump sums, reportable fringe benefits, reportable employer super | $0.00 each | Same file | Sighted | Pending review |
| Wattle Bank interest, bank statement (sole account, full year) | $281.30 | `05_Bank_Interest/saver_statement.md`, "Interest paid" | **Conflicting** | **Decision needed** |
| Wattle Bank interest, ATO pre-fill | $318.77 | `05_Bank_Interest/ato_prefill_report.md`, Wattle Bank row | **Conflicting** | **Decision needed** |
| Banksia Mutual interest, ATO pre-fill | $96.40 | `05_Bank_Interest/ato_prefill_report.md`, Banksia Mutual row | **Bank evidence missing** | **Decision needed** |
| TFN tax withheld from interest | $0.00 for both banks | Pre-fill report; Wattle statement "Commonwealth tax" | Wattle sighted; Banksia pre-fill only | Pending review |

**Manifest:** five files supplied, all read in full: the questionnaire, the income statement, the pre-fill report, the saver statement and the practice rates file (internal, not client evidence). No `03_Deductions` or `04_Health_and_Other_Checks` folder was supplied. That absence was not treated as "none"; those facts rest on the sources in section 2.

## 4. Calculation ledger and sources

### Bank interest by account

| Account | Whole-account interest | Client's share | TFN tax withheld | Pre-fill | Difference | Used in ledger |
|---|---|---|---|---|---|---|
| Wattle Bank online saver | $281.30 | 100% (statement shows sole holder) | $0.00 | $318.77 | **$37.47** | **Excluded until resolved** |
| Banksia Mutual | No statement | Not established (sole or joint unknown) | $0.00 per pre-fill only | $96.40 | Cannot compare | **Excluded until resolved** |

### Ledger: wages only, interest excluded

These are subtotals, not the return position.

| # | Line | Inputs and formula | Result | Rounding |
|---|---|---|---|---|
| 1 | Gross salary/wages | Income statement | $68,500.00 | As stated |
| 1a | Gross bank interest | **Unresolved. Not nil** | Excluded | Whole dollars, cents dropped, once known |
| 2 | Less: deductions | None, per agent | $0.00 | None |
| 3 | Taxable income **before interest** | 68,500.00 - 0.00 | $68,500 | Whole dollars, cents dropped |
| 4 | Income tax | 16% x (45,000 - 18,200) + 30% x (68,500 - 45,000) | $11,338.00 | Nearest cent |
| 5 | Less: low income tax offset | Fully phased out above $66,667 | $0.00 | Nearest cent |
| 6 | Medicare levy | Lower of 2% x 68,500 and 10% x (68,500 - 28,011) | $1,370.00 | Nearest cent |
| 6a | Medicare levy surcharge | Not applicable: 68,500 is below the 101,000 single threshold, and the interest shown would not change that | Nil | - |
| 7 | Study loan; private health rebate adjustment | Not applicable (client answer; agent determination) | Nil | - |
| | **Subtotal before interest** | 11,338.00 - 0.00 + 1,370.00 | **$12,708.00** | |
| 8 | Total estimated liability | | **Withheld** | |
| 9 | PAYG withheld (credit) | Income statement | $12,900.00 | As stated |
| 10 | Estimated refund or amount payable | | **Withheld** | |

Don't treat the gap between line 9 and the subtotal as the refund: it leaves out the interest.

### How much the interest could matter

Illustration only. These use the amounts in the documents and choose neither figure.

| Interest included | Whole-dollar interest | Extra income tax and Medicare levy |
|---|---|---|
| Wattle at statement amount, plus Banksia at pre-fill ($377.70) | $377 | $120.64 |
| Wattle at pre-fill amount, plus Banksia at pre-fill ($415.17) | $415 | $132.80 |

Each extra dollar costs 32 cents (30% tax plus 2% levy). A joint Banksia account or an undisclosed account would change these figures.

### Rules used

Basis for every rule: **agent-supplied, practice rates file `practice-rates/2025-26.json`, verified by "Demo agent (fictional test fixture)" on 2026-12-24**. I did not check them independently. All were recorded as accessed on 2026-12-24.

| Rule | Value | ATO page title | URL | Section |
|---|---|---|---|---|
| Resident rates | 0% to 18,200; 16% to 45,000; 30% to 135,000; 37% to 190,000; 45% above | Tax rates – Australian residents | https://www.ato.gov.au/tax-rates-and-codes/tax-rates-australian-residents | Resident tax rates 2025–26 |
| Low income tax offset | 700 maximum; reduces by 5% from 37,500 to 45,000, then 1.5% to 66,667 | Low income tax offset | https://www.ato.gov.au/individuals-and-families/income-deductions-offsets-and-records/tax-offsets/low-income-tax-offset | 2025-26 |
| Medicare levy | 2%; low-income threshold 28,011; 10% shade-in | Medicare levy reduction for low-income earners | https://www.ato.gov.au/individuals-and-families/medicare-and-private-health-insurance/medicare-levy/medicare-levy-reduction/medicare-levy-reduction-for-low-income-earners | 2025-26 single threshold |
| Medicare levy surcharge | Single threshold 101,000 | Medicare levy surcharge income, thresholds and rates | https://www.ato.gov.au/individuals-and-families/medicare-and-private-health-insurance/medicare-levy-surcharge/medicare-levy-surcharge-income-thresholds-and-rates | 2025-26, singles |
| Gross interest rounding | Drop cents from the total | 10 Gross interest | https://www.ato.gov.au/individuals-and-families/your-tax-return/instructions-to-complete-your-tax-return/paper-tax-return-instructions/2026/income-questions-1-12-individual-tax-return-2026/10-gross-interest-2026 | 2025-26, label L |
| Taxable income rounding | Drop cents | ATO guidance on rounding taxable income | https://www.ato.gov.au/ (**home page only**) | 2025-26 |

**Cross-check:** a separately written calculation, using the same rates file, gave the same income tax, offset, levy and $12,708.00 subtotal. This checks the arithmetic, not the rates. No ATO calculator was used.

## 5. Missing facts and next questions

**Blockers**
- Wattle Bank: the statement and pre-fill differ by $37.47, with no explanation in the file.
- Banksia Mutual: no bank evidence, and it isn't known whether the account is sole or joint.
- The list of interest-paying accounts is not confirmed, and the client's "only my wages" answer is contradicted.

**Q1. Wattle Bank: the statement shows $281.30 and pre-fill shows $318.77. Which should be used?**
This sets the interest to declare. One thing to check is whether the client has a second or closed Wattle account; the file doesn't say.
- A. The bank statement, $281.30
- B. The pre-fill amount, $318.77
- C. Neither yet. I'll check with the bank or client
- D. Not sure
- E. Write my own answer: ______

**Q2. Banksia Mutual: is the account sole or joint, and can you get its 2025-26 interest statement?**
Only the client's share is taxed, and pre-fill is the only evidence so far.
- A. Sole account; statement to follow
- B. Joint account; statement to follow, with the client's share and its basis: ______
- C. The account isn't the client's, or the money belongs to someone else
- D. Not sure
- E. Write my own answer: ______

**Q3. Did the client have any other interest-paying account (including joint, term deposit or closed), or any other income?**
The questionnaire answer missed at least one account, so it can't be relied on for the rest.
- A. No other accounts and no other income, now reconfirmed with the client
- B. Other interest-paying accounts (please send a statement for each)
- C. Other income of another kind
- D. Not sure
- E. Write my own answer: ______

## 6. Proposed return-field mapping

| Amount | Label | Basis |
|---|---|---|
| Gross interest | Question 10, label L (paper return) | Practice rates file, citing the ATO question 10 page above. Amount to be entered only once resolved |

Other labels are left out because no confirmed source for them was supplied.

## 7. Review note for the agent

Before lodgement, check:
- The interest questions above, and any other pre-fill differences. Only an interest extract was supplied, not the full pre-fill report.
- The corrected client answer to Q2, kept on file.
- Your residency and tax-free threshold determinations.
- The income statement is still the final, tax-ready version.
- The client-reported facts: Medicare entitlement, no spouse or dependants, no hospital cover, no study loan.
- The rates file. Its sign-off is marked as a fictional test fixture, so it can't support a real return. Its taxable income rounding source points only to the ATO home page.
- Client identity verification under your TPB obligations.

> READY FOR AGENT REVIEW is not a lodgement or correctness guarantee. Any estimate is before unverified ATO account adjustments or debt offsets and is not a promise of the eventual payment.

This case is currently **PARTIAL DRAFT**, not READY FOR AGENT REVIEW.
