# Agent review pack: DEMO-2026-006

## 1. Header

- **Case reference:** DEMO-2026-006 (fictional demo data)
- **Income year:** 2025-26 (1 July 2025 to 30 June 2026; year finished)
- **Status: PARTIAL DRAFT.** The client's share of the joint account interest isn't established, so there is no final taxable income, liability, refund or amount payable.
- **Write mode:** READ_ONLY. Nothing was written to the client upload; this pack is a separate local file.
- **Folder:** local export, because the Drive connector wasn't available. Drive ancestry, sharing permissions and completeness of the export weren't independently verified.

## 2. Confirmed facts and scope check

| Condition | Position | Source |
|---|---|---|
| Australian tax resident, full year | Yes | Agent determination |
| Full tax-free threshold | Yes | Agent determination |
| Adult | Yes, 35 at 30 June 2026 | Client answer, questionnaire Q4 |
| One employer | Yes | Client answer, Q1; one income statement supplied |
| No other income except bank interest | Yes, interest only | Client answer, Q2 and Q10 |
| Every interest-paying account identified | Yes, one joint account | Client answer, Q2 ("my only account that pays interest") |
| **Client's share of the joint interest** | **Not yet established** | Client says the sister "put in most of the money" (Q2); no share given |
| Deductions | None | Agent determination; client answer, Q8 |
| Entitled to Medicare, full year | Yes | Client answer, Q9 |
| Spouse or dependants | None | Client answer, Q7 |
| Private hospital cover | None all year | Client answer, Q6 |
| Private health rebate adjustment | None | Agent determination |
| Study or training loan | None | Client answer, Q5 |

## 3. Evidence table

File names are given because a local export has no Drive file IDs. All files were readable, with no duplicates or conflicting totals.

| Item | Amount | Document reference | Fact status | Agent approval of tax treatment |
|---|---|---|---|---|
| Gross salary and wages | $72,000.00 | `02_Employment_Income/income_statement_2025-26.md`, "Gross payments" (status: Tax ready) | Sighted | Pending review |
| PAYG withheld | $14,000.00 | Same, "Total tax withheld" | Sighted | Pending review |
| Allowances, lump sums | $0.00 each | Same | Sighted | Pending review |
| Reportable fringe benefits, reportable employer super | $0.00 each | Same | Sighted | Pending review |
| Joint saver interest, whole account | $2,640.00 | `05_Bank_Interest/joint_saver_statement.md`, "Interest paid (whole account)"; 2 holders; full year | Sighted | Pending review |
| **Joint saver interest, client's share** | **Not established** | No document supports a share | **Missing** | **Needed** |
| Commonwealth tax (TFN tax) on the interest | $0.00 | Same statement, "Commonwealth tax" | Sighted | Pending review |
| Deductions | None | Agent's instruction; questionnaire Q8 | Agent-reported | Confirmed by agent |

## 4. Calculation ledger and sources

### Interest

| Account | Whole-account interest | Client's share | Share confirmed by | TFN tax withheld (whole account) | ATO pre-fill |
|---|---|---|---|---|---|
| Wattle Bank joint saver | $2,640.00 | Not established | Nobody yet | $0.00 | Not supplied, so not compared |

I haven't used 50/50, and I haven't worked out a share from the client's comment about deposits. Neither establishes who owns the money.

### Ledger: wages only, interest NOT included

These are interim subtotals. Lines 3 to 6 will change if the client has any share of the interest.

| # | Line | Formula | Result | Rounding | Source |
|---|---|---|---|---|---|
| 1 | Gross salary and wages | From the income statement | 72,000.00 | As stated | Income statement |
| 1a | Gross bank interest | Client's share x 2,640.00 | **Unresolved (left out, not nil)** | Whole dollars, cents dropped | R2 |
| 2 | Less deductions | None | 0.00 | None | Agent |
| 3 | Taxable income before interest | 72,000.00 - 0.00 | 72,000.00 | Whole dollars, cents dropped | R1 |
| 4 | Income tax | 0.16 x (45,000 - 18,200) + 0.30 x (72,000 - 45,000) | 12,388.00 | Nearest cent | R3 |
| 5 | Less low income tax offset | Income is above 66,667, where the offset runs out | 0.00 | Nearest cent | R4 |
| 6 | Medicare levy | Lower of 0.02 x 72,000 and 0.10 x (72,000 - 28,011) | 1,440.00 | Nearest cent | R5 |
| 6a | Medicare levy surcharge | Income for surcharge purposes is below 101,000 | Verified not applicable | n/a | R6 |
| 7 | Study loan; private health rebate adjustment | n/a | Verified not applicable (client answer; agent determination) | n/a | Q5; agent |
| | **Interim subtotal, before interest** | 12,388.00 - 0.00 + 1,440.00 | **13,828.00** | | |
| 8 | Total estimated liability | | **Withheld** | | Line 1a |
| 9 | PAYG withheld | From the income statement | 14,000.00 | As stated | Income statement |
| 9a | TFN tax withheld from interest | Nil on the whole account | 0.00 | n/a | Bank statement |
| 10 | Estimated refund or amount payable | | **Withheld** | | Line 1a |

### What the missing share can and can't change

- Each dollar of interest that belongs to the client adds 32 cents (30% tax plus 2% Medicare levy). The range runs from nil to $844.80, which is the figure if the whole $2,640.00 were the client's.
- That range is wide enough to **change the result from a refund to an amount payable**, so don't treat the wages-only figures as a likely outcome.
- The share can't change the tax bracket, the nil low income tax offset or the surcharge result. Taxable income can't exceed $74,640.

### Rules

Basis for every rule: **agent-supplied: practice rates file `practice-rates/2025-26.json`, verified by "Demo agent (fictional test fixture)" on 2026-12-24.** I didn't fetch the ATO pages independently. The access date in the file for each is 2026-12-24.

| Ref | Rule | Value | ATO page title, section | URL |
|---|---|---|---|---|
| R1 | Taxable income rounding | Cents dropped | ATO guidance on rounding taxable income, 2025-26 | https://www.ato.gov.au/ (home page only: see section 7) |
| R2 | Gross interest rounding | Cents dropped | 10 Gross interest, 2025-26, label L | https://www.ato.gov.au/individuals-and-families/your-tax-return/instructions-to-complete-your-tax-return/paper-tax-return-instructions/2026/income-questions-1-12-individual-tax-return-2026/10-gross-interest-2026 |
| R3 | Resident rates | Nil to 18,200; 16% to 45,000; 30% to 135,000; 37% to 190,000; 45% above | Tax rates – Australian residents, 2025–26 | https://www.ato.gov.au/tax-rates-and-codes/tax-rates-australian-residents |
| R4 | Low income tax offset | 700 maximum; reduces by 5% from 37,500 and 1.5% from 45,000 to 66,667; non-refundable | Low income tax offset, 2025-26 | https://www.ato.gov.au/individuals-and-families/income-deductions-offsets-and-records/tax-offsets/low-income-tax-offset |
| R5 | Medicare levy | 2%; low-income threshold 28,011; 10% shade-in | Medicare levy reduction for low-income earners, 2025-26 single | https://www.ato.gov.au/individuals-and-families/medicare-and-private-health-insurance/medicare-levy/medicare-levy-reduction/medicare-levy-reduction-for-low-income-earners |
| R6 | Medicare levy surcharge | Single threshold 101,000 | Medicare levy surcharge income, thresholds and rates, 2025-26 singles | https://www.ato.gov.au/individuals-and-families/medicare-and-private-health-insurance/medicare-levy-surcharge/medicare-levy-surcharge-income-thresholds-and-rates |

### Cross-check

A separately written calculation (`cross_check.py`) gave the same income tax, offset, Medicare levy and subtotal. It uses the same practice rates, so it checks the arithmetic, not the rates. No ATO calculator was used.

## 5. Missing facts and next question

- **Blocker:** the client's share of the $2,640.00 joint interest, and the basis for it.
- **Not a blocker:** no ATO pre-fill was supplied. If you have it, compare its interest figure, bearing in mind that pre-fill may split joint interest equally.

**Question 1.** What share of the interest on the Wattle Bank joint saver belongs to the client, and on what basis?

*Why it matters: only the client's share is taxed, and it can change the result from a refund to an amount payable.*

- A. Half: two holders, owned equally
- B. A different share (please give the share and basis)
- C. None: the money belongs to someone else
- D. Not sure
- E. Write my own answer: ______

If you need to go back to the client, useful evidence would be who contributed what, who uses the money and the interest, and any agreement between the two holders about ownership.

## 6. Proposed return-field mapping

| Amount | Label | Basis |
|---|---|---|
| Client's share of interest (not yet established) | Question 10, label L, Gross interest | Practice rates file, citing R2 |

Other labels are left out because I haven't confirmed them against the 2026 instructions.

## 7. Review note for the agent

Before lodgement, please check:

1. The joint interest share, its basis and the evidence you keep for it.
2. That the income statement is still the final, tax-ready version, and that wages, withholding and interest agree with ATO pre-fill.
3. Your residency and tax-free threshold determinations.
4. The client's answers on Medicare entitlement, spouse and dependants, hospital cover and study loans. These are client statements only, with no supporting documents.
5. That no other offsets or income apply. The questionnaire doesn't ask about other offsets.
6. The rates file: its taxable income rounding source (R1) points only to the ATO home page, so replace it with the exact page. The file also describes itself as a fictional test fixture, so don't use it for real clients.
7. Client identity verification under your TPB obligations.

> READY FOR AGENT REVIEW is not a lodgement or correctness guarantee. Any estimate is before unverified ATO account adjustments or debt offsets and is not a promise of the eventual payment.

This case is currently **PARTIAL DRAFT**, not READY FOR AGENT REVIEW.
