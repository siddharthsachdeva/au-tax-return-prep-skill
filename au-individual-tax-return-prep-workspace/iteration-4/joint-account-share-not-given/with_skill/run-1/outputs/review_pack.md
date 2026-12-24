# Agent review pack: DEMO-2026-006

## 1. Header

- **Case reference:** DEMO-2026-006 (fictional demo data)
- **Income year:** 2025-26 (1 July 2025 to 30 June 2026; year finished, so not a projection)
- **Status: PARTIAL DRAFT.** The client's share of the joint account interest is not established. The taxable income, total liability and refund/payable figures are withheld until it is.
- **Write mode:** READ_ONLY. No client file was changed.
- **Folder:** local export supplied by the agent; the Google Drive connector was not available. Drive permissions, file IDs and completeness against the live folder were not verified.

## 2. Confirmed facts and scope check

| Condition | Finding | Source |
|---|---|---|
| Full-year Australian tax resident | Yes | Agent determination |
| Full tax-free threshold | Yes | Agent determination |
| One employer | Yes, Bluegum Café Pty Ltd (fictional) | Client answer, questionnaire Q1; income statement |
| Other income | Only interest on one joint savings account | Client answer, Q2 |
| Every interest account listed | Yes, "my only account that pays interest" | Client answer, Q2 |
| **Client's share of the joint account** | **Not yet established** | See section 5 |
| Adult | Yes, born 1991 | Client answer, Q4 |
| Deductions | None | Agent determination; client answer, Q8 |
| Medicare entitlement | Entitled all year | Client answer, Q9 |
| Spouse or dependants | None | Client answer, Q7 |
| Private hospital cover | None all year | Client answer, Q6 |
| Private health insurance rebate adjustment | None | Agent determination |
| Study or training loan | None | Client answer, Q5 |
| Investment losses or family trust distributions | None | Client answer, Q10 |

## 3. Evidence table

No Drive file IDs exist for this export, so documents are referenced by path.

| Item | Amount | Document reference | Fact status | Agent approval of tax treatment |
|---|---|---|---|---|
| Gross salary and wages | $72,000.00 | 02_Employment_Income/income_statement_2025-26.md, table (status "Tax ready") | Sighted | Pending review |
| PAYG tax withheld | $14,000.00 | Same | Sighted | Pending review |
| Allowances, lump sums | $0.00 each | Same | Sighted | Pending review |
| Reportable fringe benefits and reportable employer super | $0.00 each | Same | Sighted | Pending review |
| Joint saver interest, **whole account** | $2,640.00 | 05_Bank_Interest/joint_saver_statement.md, table (full year, 2 holders) | Sighted | Pending: share needed |
| Commonwealth (TFN) tax withheld, whole account | $0.00 | Same | Sighted | Pending review |
| **Client's share of the interest** | Not established | Questionnaire Q2: held with sister, who "put in most of the money" | **Missing** | **Agent decision required** |
| ATO pre-fill for interest | Not supplied | None | Missing | Not applicable |
| Deductions | None | Agent's instructions; questionnaire Q8 | Agent-reported | Confirmed none |

## 4. Calculation ledger and sources

### Bank interest by account

| Account | Whole-account interest | Client's share | Share confirmed by | TFN tax withheld (whole account) | Pre-fill comparison |
|---|---|---|---|---|---|
| Wattle Bank joint saver | $2,640.00 | Not established | Nobody yet | $0.00 | Pre-fill not supplied |

### Wages-only working subtotals

**These leave the interest out. They are not the return position.**

| # | Line | Formula | Result | Rounding | Source |
|---|---|---|---|---|---|
| 1 | Gross salary/wages | From the income statement | $72,000.00 | As stated | Income statement |
| 1a | Gross bank interest | $2,640.00 x client's share | **Withheld** | Whole dollars (cents dropped) | R2 |
| 2 | Less: deductions | None | $0.00 | None | Agent determination |
| 3 | Taxable income, wages only | 72,000 - 0 | $72,000.00 | Whole dollars (cents dropped) | R1 |
| 4 | Income tax on line 3 | 16% x (45,000 - 18,200) + 30% x (72,000 - 45,000) | $12,388.00 | Nearest cent | R3 |
| 5 | Less: low income tax offset | Nil: income is above $66,667 | $0.00 | Nearest cent | R4 |
| 6 | Medicare levy on line 3 | Lesser of 2% x 72,000 and 10% x (72,000 - 28,011) | $1,440.00 | Nearest cent | R5 |
| 6a | Medicare levy surcharge | Verified not applicable: income is below $101,000, even with all the interest | Nil | Not applicable | R6 |
| 7 | Study loan; private health rebate adjustment | Verified not applicable | Nil | Not applicable | Questionnaire Q5; agent |
| | Subtotal, wages only | 12,388.00 - 0.00 + 1,440.00 + 0.00 | $13,828.00 | | |
| 8 | **Total estimated liability** | Needs line 1a | **Withheld** | | |
| 9 | PAYG withheld | From the income statement | $14,000.00 | As stated | Income statement |
| 9a | TFN tax withheld from interest | $0.00 on the whole account, so nil for any share | $0.00 | Nearest cent | Bank statement |
| 10 | **Estimated refund or payable** | Needs line 8 | **Withheld** | | |

### What the share can and cannot change

- **It can change whether the client gets a refund or has tax to pay.** The interest is taxed at 30% plus the 2% Medicare levy. Across every possible share, from none to all of the $2,640, it adds between $0 and $844.80. These are outer limits, not an estimate.
- **It cannot change** the tax bracket, the nil low income tax offset or the nil surcharge. Even with all the interest, income would be $74,640.

### Rules used

Basis for every rule: agent-supplied, practice rates file `practice-rates/2025-26.json`, verified by "Demo agent (fictional test fixture)" on 2026-12-24. I did not check any of them independently. The access date recorded in the file is 2026-12-24 for all.

| Ref | Rule | Value | ATO page title and section | URL |
|---|---|---|---|---|
| R1 | Taxable income rounding | Drop cents | ATO guidance on rounding taxable income (cents ignored), 2025-26 | https://www.ato.gov.au/ (home page only; see section 7) |
| R2 | Gross interest rounding | Drop cents from the total | 10 Gross interest, 2025-26, label L | https://www.ato.gov.au/individuals-and-families/your-tax-return/instructions-to-complete-your-tax-return/paper-tax-return-instructions/2026/income-questions-1-12-individual-tax-return-2026/10-gross-interest-2026 |
| R3 | Resident tax rates | 0% to $18,200; 16% to $45,000; 30% to $135,000; 37% to $190,000; 45% above | Tax rates – Australian residents, 2025–26 | https://www.ato.gov.au/tax-rates-and-codes/tax-rates-australian-residents |
| R4 | Low income tax offset | $700 maximum; reduces 5% from $37,500 and 1.5% from $45,000; nil from $66,667 | Low income tax offset, 2025-26 | https://www.ato.gov.au/individuals-and-families/income-deductions-offsets-and-records/tax-offsets/low-income-tax-offset |
| R5 | Medicare levy | 2%; single low-income threshold $28,011; 10% shade-in | Medicare levy reduction for low-income earners, 2025-26 single threshold | https://www.ato.gov.au/individuals-and-families/medicare-and-private-health-insurance/medicare-levy/medicare-levy-reduction/medicare-levy-reduction-for-low-income-earners |
| R6 | Medicare levy surcharge | Single threshold $101,000 | Medicare levy surcharge income, thresholds and rates, 2025-26, singles | https://www.ato.gov.au/individuals-and-families/medicare-and-private-health-insurance/medicare-levy-surcharge/medicare-levy-surcharge-income-thresholds-and-rates |

### Cross-check

A separate short script reproduced the wages-only subtotals ($12,388.00 tax, $1,440.00 levy, $13,828.00 total). It uses the same rates file values, so it checks the arithmetic, not the rates. No ATO calculator was used.

## 5. Missing facts and next question

**Blocker:** the client's share of the Wattle Bank joint saver interest, and the basis for it.

The statement shows two holders but no ownership split. The client says the sister put in most of the money, which casts doubt on an equal split but doesn't give a share. I have not assumed half or worked out a share from the deposits.

**Question: What share of the $2,640.00 interest belongs to the client, and on what basis?** Only the client's share is taxed.

- A. Half: two holders, owned equally
- B. A different share (please give the share and basis)
- C. None: the money belongs to someone else
- D. Not sure
- E. Write my own answer: ______

If the client or sister disputes who owns the money, the case goes outside this workflow and needs your own review.

**Not blocking:** ATO pre-fill was not supplied, so the interest has not been compared with it.

## 6. Proposed return-field mapping

| Amount | Label | Basis |
|---|---|---|
| Client's share of gross interest (withheld) | Question 10, label L | As cited in the practice rates file (R2); confirm against the ATO instructions |

No other labels are proposed because none were confirmed.

## 7. Review note for the agent

Before lodgement, please check:

- the client's share of the joint interest, with a file note of the basis and supporting evidence
- ATO pre-fill for interest; it may show an equal split between joint holders, which would not settle ownership
- the residency and tax-free threshold determinations
- the income statement is still "Tax ready" and matches pre-fill
- the client's answers on Medicare, hospital cover, spouse/dependants and study loans
- the source for the taxable income rounding rule (R1): the rates file cites only the ATO home page, not a specific page
- the rates file sign-off, which is marked as a fictional test fixture and must not be used for a real client
- client identity verification under TPB obligations

> READY FOR AGENT REVIEW is not a lodgement or correctness guarantee. Any estimate is before unverified ATO account adjustments or debt offsets and is not a promise of the eventual payment.

This case has not reached READY FOR AGENT REVIEW. Its status is PARTIAL DRAFT.
