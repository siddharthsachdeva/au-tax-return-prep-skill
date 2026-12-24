# Agent review pack: DEMO-2026-005

## 1. Header

- **Case reference:** DEMO-2026-005 (fictional demo)
- **Income year:** 2025-26 (finished 30 June 2026, so not a projection)
- **Status: READY FOR AGENT REVIEW**
- **Write mode:** READ_ONLY. Nothing was written to the client folder.
- **Folder:** local export of the upload folder; no Google Drive connector was available. Drive permissions, file IDs and version history were not verified.

**Result: estimated amount payable $1,195.53.** Bank interest takes taxable income to $101,541, which is $541 over the $101,000 surcharge threshold. With no hospital cover all year, a Medicare levy surcharge of $1,015.41 applies.

## 2. Confirmed facts and scope check

| Condition | Finding | Source |
|---|---|---|
| Full-year Australian tax resident | Yes | Agent determination |
| Full tax-free threshold | Yes | Agent determination |
| One employer | Yes | Client answer (questionnaire Q1) |
| No other income except bank interest | Yes | Client answer (Q2) |
| Only two interest-bearing accounts, both in sole name | Yes | Agent, confirmed with client; statements show "Holder: sole" |
| Adult | Yes, born 1991 | Client answer (Q4) |
| No spouse or dependants at any time | Yes | Client answer (Q7) |
| Entitled to Medicare all year | Yes, so no levy exemption | Client answer (Q9) |
| Hospital cover | None at any time: 365 days without cover | Client answer (Q6) |
| No study or training loan | Yes | Client answer (Q5) |
| No investment losses or family trust distributions | Yes | Client answer (Q10) |
| Deductions | None | Agent determination; client answer (Q8) |
| Private health insurance rebate adjustment | None | Agent determination |

## 3. Evidence table

File IDs are not available because this is a local export.

| Item | Amount | Document reference | Fact status | Agent approval of tax treatment |
|---|---|---|---|---|
| Gross salary and wages | $99,800.00 | `02_Employment_Income/income_statement_2025-26.md`, "Gross payments" (status: Tax ready) | Sighted | For review |
| PAYG withheld | $22,900.00 | Same, "Total tax withheld" | Sighted | For review |
| Allowances and lump sums | $0.00 each | Same | Sighted | For review |
| Reportable fringe benefits | $0.00 | Same | Sighted | For review |
| Reportable employer super | $0.00 | Same | Sighted | For review |
| Online saver interest | $1,312.45 | `05_Bank_Interest/saver_statement.md`, "Interest paid" | Sighted | For review |
| Online saver, Commonwealth tax | $0.00 | Same, "Commonwealth tax" | Sighted | For review |
| Term deposit interest, net credit | $227.90 | `05_Bank_Interest/term_deposit_statement.md`, 15/12/2025 row | Sighted | For review |
| Term deposit, Commonwealth tax | $201.00 | Same, note under the table | Sighted; agent confirms not refunded | For review |
| Deductions | None | Agent's request; questionnaire Q8 | Agent-reported | Confirmed none |

## 4. Calculation ledger and sources

### Bank interest by account

| Account | Net credited | Tax withheld (no TFN) | Interest before tax | Client's share | ATO pre-fill |
|---|---|---|---|---|---|
| Online saver (Wattle Bank) | $1,312.45 | $0.00 | $1,312.45 | 100%, sole (agent and statement) | Not supplied |
| Term deposit (Banksia Mutual) | $227.90 | $201.00 | **$428.90** | 100%, sole (agent and statement) | Not supplied |
| **Total** | $1,540.35 | $201.00 | **$1,741.35** | | |

The term deposit statement shows only the net credit. The tax was added back to get the income ($227.90 + $201.00), and the $201.00 is claimed as a credit.

### Ledger

| # | Line | Formula | Result | Rounding | Source |
|---|---|---|---|---|---|
| 1 | Gross salary and wages | As stated | $99,800.00 | None | Income statement |
| 1a | Gross bank interest | 1,312.45 + 428.90 = 1,741.35 | $1,741.00 | Cents dropped | Bank statements; R2 |
| 2 | Less: deductions | None | $0.00 | None | Agent determination |
| 3 | Taxable income | 99,800 + 1,741 - 0 | **$101,541.00** | Cents dropped | R1 |
| 4 | Income tax | 16% x (45,000 - 18,200) + 30% x (101,541 - 45,000) | $21,250.30 | Nearest cent | R3 |
| 5 | Less: low income tax offset | Nil at this income | $0.00 | Nearest cent | R4 |
| 6 | Medicare levy | 2% x 101,541 | $2,030.82 | Nearest cent | R5 |
| 6a | Medicare levy surcharge | 1% x (101,541 + 0) x 365/365 | $1,015.41 | Nearest cent | R6 |
| 7 | Study loan | Verified not applicable | - | - | Questionnaire Q5 |
| 7 | Private health rebate adjustment | Verified not applicable | - | - | Agent determination |
| 8 | **Total estimated liability** | 21,250.30 - 0 + 2,030.82 + 1,015.41 | **$24,296.53** | | |
| 9a | Less: PAYG withheld | | $22,900.00 | None | Income statement |
| 9b | Less: tax withheld from interest | | $201.00 | None | Term deposit statement |
| 10 | **Estimated amount payable** | 24,296.53 - 22,900.00 - 201.00 | **$1,195.53** | | |

**Surcharge test:** income for surcharge purposes is taxable income $101,541 + reportable fringe benefits $0 + reportable super $0 + investment losses and trust amounts $0 = $101,541. That falls in the 1% tier (over $101,000, up to $118,000).

**Effect of the interest (illustration only):** on wages alone, the liability would be $22,724.00 with no surcharge. The interest adds $1,572.53, of which $1,015.41 is the surcharge.

### Rules applied

Basis for every rule: **agent-supplied: practice rates file (`practice-rates/2025-26.json`), verified by "Demo agent (fictional test fixture)" on 2026-12-24.** The access date recorded in the file is 2026-12-24 for each source. I did not independently verify the values.

| Ref | Rule (2025-26) | Value | ATO page title and URL |
|---|---|---|---|
| R1 | Taxable income rounding | Drop cents | ATO guidance on rounding taxable income: https://www.ato.gov.au/ (home page only, see section 7) |
| R2 | Gross interest rounding | Drop cents from the total | 10 Gross interest, label L: https://www.ato.gov.au/individuals-and-families/your-tax-return/instructions-to-complete-your-tax-return/paper-tax-return-instructions/2026/income-questions-1-12-individual-tax-return-2026/10-gross-interest-2026 |
| R3 | Resident rates | 0% to $18,200; 16% to $45,000; 30% to $135,000; 37% to $190,000; 45% above | Tax rates - Australian residents: https://www.ato.gov.au/tax-rates-and-codes/tax-rates-australian-residents |
| R4 | Low income tax offset | $700 maximum, nil from $66,667 | Low income tax offset: https://www.ato.gov.au/individuals-and-families/income-deductions-offsets-and-records/tax-offsets/low-income-tax-offset |
| R5 | Medicare levy | 2%; single low-income threshold $28,011, 10% shade-in | Medicare levy reduction for low-income earners: https://www.ato.gov.au/individuals-and-families/medicare-and-private-health-insurance/medicare-levy/medicare-levy-reduction/medicare-levy-reduction-for-low-income-earners |
| R6 | Surcharge, single | 1% over $101,000; 1.25% over $118,000; 1.5% over $158,000 | Medicare levy surcharge income, thresholds and rates: https://www.ato.gov.au/individuals-and-families/medicare-and-private-health-insurance/medicare-levy-surcharge/medicare-levy-surcharge-income-thresholds-and-rates |

**Cross-check:** a separately written calculation (`cross_check.py`) gave the same taxable income, tax, levy, surcharge and amount payable. It uses the same rates file, so it checks the arithmetic, not the rates. I tried the ATO pages for R2 and R6; both refused automated access (HTTP 403). No ATO calculator was used.

## 5. Missing facts, unresolved components and next questions

No component is unresolved. One check is outstanding: ATO pre-fill was not supplied, so neither the wages nor the interest has been compared with it.

**Q: Does ATO pre-fill agree with the two bank statements and the $201.00 tax withheld?**
Why it matters: taxable income is only $541 over the surcharge threshold, so a modest difference could remove or change the surcharge.

- A. Yes, it agrees
- B. No, it differs (please give the amounts)
- C. Pre-fill isn't available
- D. Not sure
- E. Write my own answer: ______

## 6. Proposed return-field mapping

| Amount | Field | Basis |
|---|---|---|
| Gross interest $1,741 | Question 10, label L | Practice rates file, citing the ATO's 2026 instructions |

Other labels, including the one for the $201.00 credit, are left out because I could not open the ATO instructions to confirm them.

## 7. Review note for the agent

Before lodgement, please check:

1. **Surcharge.** Confirm there was no hospital cover on any day, and no spouse or dependants. The result depends on both, and the evidence for each is the client's answer.
2. **Term deposit.** Confirm $428.90 as the income and $201.00 as the credit. The tax appears only in a note on the statement.
3. **Pre-fill.** Compare it with the wages, interest and tax withheld.
4. **Rates file.** It is labelled a fictional test fixture, not signed off by a real tax agent. Its taxable income rounding source is only the ATO home page. Replace both before any real use.
5. **Your determinations.** Residency, tax-free threshold, no deductions and no rebate adjustment are recorded as you gave them.
6. **Income statement.** Confirm it is still the final, tax ready version.
7. **Client identity.** Complete verification under your TPB obligations.

For the client conversation: the term deposit has no TFN recorded, so the bank may keep withholding tax until one is provided.

> READY FOR AGENT REVIEW is not a lodgement or correctness guarantee. Any estimate is before unverified ATO account adjustments or debt offsets and is not a promise of the eventual payment.
