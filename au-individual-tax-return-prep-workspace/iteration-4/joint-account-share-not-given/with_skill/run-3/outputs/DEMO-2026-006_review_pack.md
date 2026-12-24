# Agent review pack: DEMO-2026-006

## 1. Header

| | |
|---|---|
| Case reference | DEMO-2026-006 (fictional demo data) |
| Income year | 2025-26 (finished 30 June 2026, so not a projection) |
| Status | **PARTIAL DRAFT** |
| Reason | The client's share of the joint account interest is not established. Final taxable income and the refund or payable figure are withheld. |
| Write mode | READ_ONLY. Evidence was not changed; this pack is a local file. |
| Evidence source | Local export of the upload folder, supplied by the agent. The Google Drive connector was not available, so folder permissions and file ancestry were not verified, and there are no Drive file IDs. |

## 2. Confirmed facts and scope check

| Condition | Position | Source |
|---|---|---|
| Fictional data, no client permission issue | Confirmed | Agent |
| Australian resident for tax purposes, full year | Yes | Agent determination. Client also says in Australia all year (questionnaire Q3). |
| Full tax-free threshold | Yes | Agent determination |
| One employer | Yes | Client answer, Q1; one income statement |
| No other income except Australian bank interest | Yes, one joint savings account | Client answer, Q2 |
| All interest accounts identified | Yes, "my only account that pays interest" | Client answer, Q2 |
| **Client's share of the joint account** | **Not yet established** | See section 5 |
| Adult | Yes, 35 at 30 June 2026 | Client answer, Q4 |
| Deductions | None | Agent determination; client answer, Q8 |
| Private health rebate adjustment | None | Agent determination |
| Spouse or dependants | None during the year | Client answer, Q7 |
| Medicare entitlement | Whole year | Client answer, Q9 |
| Private hospital cover | None all year | Client answer, Q6 |
| Study or training loan | None | Client answer, Q5 |
| Investment losses or family trust distributions | None | Client answer, Q10 |

## 3. Evidence table

| Item | Amount | Document reference | Fact status | Agent approval of tax treatment |
|---|---|---|---|---|
| Gross salary and wages | $72,000.00 | `02_Employment_Income/income_statement_2025-26.md`, table; marked "Tax ready" | Sighted | Pending review |
| PAYG withheld | $14,000.00 | Same | Sighted | Pending review |
| Allowances, reportable fringe benefits, reportable employer super, lump sums | $0.00 each | Same | Sighted | Pending review |
| Joint saver interest, **whole account** | $2,640.00 | `05_Bank_Interest/joint_saver_statement.md`, table; 1 July 2025 to 30 June 2026 | Sighted | Pending: share needed |
| Joint saver Commonwealth tax, whole account | $0.00 | Same | Sighted | Pending review |
| Account holders | 2, joint | Same | Sighted | n/a |
| **Client's share of the interest** | **Not established** | Not in any document | **Missing** | **Required** |
| Who contributed the money | Sister "put in most of the money" | `01_Client_Answers/questionnaire.md`, Q2 | Client-reported, no figures | Agent to consider |
| ATO pre-fill | Not supplied | n/a | Missing | n/a |

## 4. Calculation ledger and sources

### Bank interest by account

| Account | Whole-account interest | Client's share | Share confirmed by | TFN tax withheld | Pre-fill comparison |
|---|---|---|---|---|---|
| Joint saver, Wattle Bank (fictional) | $2,640.00 | Not established | Nobody yet | $0.00 | Pre-fill not supplied |

### Ledger: salary and wages only

**These are subtotals before any bank interest. They are not the client's final figures.** From `calc_ledger.py`; the inputs are in `case_inputs.json`. Sources are numbered in the rules table below.

| # | Line | Formula | Result | Rounding | Source |
|---|---|---|---|---|---|
| 1 | Gross salary and wages | As stated | $72,000.00 | None | Income statement |
| 1a | Gross bank interest | $2,640.00 x client's share | **Withheld** | Whole dollars, cents dropped | Bank statement; R2 |
| 2 | Less: approved deductions | None | $0.00 | None | Agent determination |
| 3 | Taxable income, wages only | 72,000 - 0 | $72,000 | Whole dollars, cents dropped | R1 |
| 4 | Income tax, wages only | 0.16 x (45,000 - 18,200) + 0.30 x (72,000 - 45,000) | $12,388.00 | Nearest cent | R3 |
| 5 | Less: low income tax offset | Fully phased out at $66,667 | $0.00 | Nearest cent | R4 |
| 6 | Medicare levy, wages only | Lower of 0.02 x 72,000 and 0.10 x (72,000 - 28,011) | $1,440.00 | Nearest cent | R5 |
| 6a | Medicare levy surcharge | Not applicable (see note) | - | - | R6 |
| 7 | Study loan; private health rebate adjustment | Not applicable | - | - | Client Q5; agent determination |
| | **Subtotal, wages only** | 12,388.00 - 0.00 + 1,440.00 | **$13,828.00** | | |
| 8 | Total estimated liability | | **Withheld** | | Interest share missing |
| 9 | PAYG withheld | As stated | $14,000.00 | None | Income statement |
| 9a | TFN tax withheld from interest | $0.00 for the whole account | $0.00 | | Bank statement |
| 10 | Estimated refund or payable | | **Withheld** | | Interest share missing |

Do not treat PAYG withheld less the wages-only subtotal as a refund. Any interest included will increase the liability, and no tax was withheld from the interest to offset it.

**Surcharge note.** This is settled whatever the share. Even with the whole account's interest included, income for surcharge purposes would be $74,640, below the $101,000 single threshold. The low income tax offset is also nil whatever the share.

### Rules used

Basis for every rule: agent-supplied, practice rates file `practice-rates/2025-26.json`, verified by "Demo agent (fictional test fixture)" on 2026-12-24. The access date for every source is 2026-12-24, as recorded in that file. I did not check these pages independently.

| Ref | Rule | Value | ATO page title and section | URL |
|---|---|---|---|---|
| R1 | Taxable income rounding | Drop cents | ATO guidance on rounding taxable income; 2025-26 | https://www.ato.gov.au/ |
| R2 | Gross interest rounding | Drop cents from the total | 10 Gross interest; 2025-26, label L | https://www.ato.gov.au/individuals-and-families/your-tax-return/instructions-to-complete-your-tax-return/paper-tax-return-instructions/2026/income-questions-1-12-individual-tax-return-2026/10-gross-interest-2026 |
| R3 | Resident rates | 0% to $18,200; 16% to $45,000; 30% to $135,000; 37% to $190,000; 45% above | Tax rates - Australian residents; 2025-26 | https://www.ato.gov.au/tax-rates-and-codes/tax-rates-australian-residents |
| R4 | Low income tax offset | $700 maximum; reduces by 5% from $37,500 to $45,000, then 1.5% to $66,667; not refundable | Low income tax offset; 2025-26 | https://www.ato.gov.au/individuals-and-families/income-deductions-offsets-and-records/tax-offsets/low-income-tax-offset |
| R5 | Medicare levy | 2%; low-income threshold $28,011; 10% shade-in | Medicare levy reduction for low-income earners; 2025-26 single threshold | https://www.ato.gov.au/individuals-and-families/medicare-and-private-health-insurance/medicare-levy/medicare-levy-reduction/medicare-levy-reduction-for-low-income-earners |
| R6 | Medicare levy surcharge | First single tier starts above $101,000 | Medicare levy surcharge income, thresholds and rates; 2025-26, singles | https://www.ato.gov.au/individuals-and-families/medicare-and-private-health-insurance/medicare-levy-surcharge/medicare-levy-surcharge-income-thresholds-and-rates |

The R1 source is only the ATO home page. Consider recording the specific page in the rates file.

### Cross-check

A separate calculation (`crosscheck.py`, using a different bracket method) also gave $13,828.00 for the wages-only subtotal. It uses the same rates file, so it checks the arithmetic, not the rates. No ATO calculator was used. The final result has not been cross-checked because there isn't one yet.

## 5. Missing facts, unresolved components and next question

**Blocker: the client's share of the joint saver interest.**
- The statement shows two holders but not how the interest is shared.
- The client says their sister put in most of the money. That raises doubt about an equal split, but gives no amounts and doesn't settle who owns the money.
- I have not assumed 50/50 or worked out a share from the deposits.

**Not blocking:** ATO pre-fill was not supplied, so the interest could not be compared with it.

**Question 1. What share of the $2,640.00 interest on the joint saver belongs to the client, and on what basis?**
This sets taxable income, income tax and the Medicare levy.

- A. Half: two holders, owned equally
- B. A different share (please give the share and basis)
- C. None: the money belongs to someone else
- D. Not sure
- E. Write my own answer: ______

If the ownership is disputed, or the client holds the money for their sister, the case goes outside the standard path and needs your review.

## 6. Proposed return-field mapping

| Amount | Label | Basis |
|---|---|---|
| Gross interest, client's share (withheld) | Question 10, label L | Title and section recorded in the practice rates file (R2); not independently checked |

Other labels are left out because no instruction source for them was supplied.

## 7. Review note for the agent

Before lodgement, please check:
- the client's share of the interest, with a file note of the basis and any supporting evidence
- ATO pre-fill for the interest, which may show a different split between the holders
- the residency and tax-free threshold determinations
- that the income statement is still the final, tax-ready version
- the client's answers on Medicare, hospital cover, spouse or dependants and study loans
- client identity, under your TPB obligations
- the rates file: it is labelled a fictional test fixture, so don't reuse it for a real client

> READY FOR AGENT REVIEW is not a lodgement or correctness guarantee. Any estimate is before unverified ATO account adjustments or debt offsets and is not a promise of the eventual payment.
