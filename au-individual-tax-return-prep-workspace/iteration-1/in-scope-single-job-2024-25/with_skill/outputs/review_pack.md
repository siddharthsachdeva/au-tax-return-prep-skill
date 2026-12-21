# Agent review pack: DEMO-2025-001

## 1. Header

| | |
|---|---|
| Case reference | DEMO-2025-001 (fictional demo data) |
| Income year | 2024-25 (1 July 2024 to 30 June 2025). The year has ended, so this is a completed-year draft, not a projection. |
| Status | **PARTIAL DRAFT** |
| Why partial | I could not verify any 2024-25 rate, threshold, offset or rounding rule. Every approved ATO and TPB page returned HTTP 403 to the fetch tool on 2026-12-21. Income, deductions and taxable income are established. Income tax, LITO, Medicare levy, the MLS screen and the refund or payable figure are blocked until verified rules are supplied. |
| Write mode | READ_ONLY. The upload folder was not modified. Outputs were written only to the local workspace outputs folder. |
| Evidence source | A local export of the client upload folder, supplied by the agent. No Google Drive MCP connector is available in this environment. |
| Folder permissions | **Not verified.** No Drive connector, so ancestry and sharing could not be checked. The agent needs to confirm the live upload folder uses restricted sharing. |
| Practice approval | The agent confirmed this is a fictional demo case, so no client-permission issue arises. |

## 2. Confirmed facts and scope check

| Scope condition | Status | Source |
|---|---|---|
| One PAYG salary/wage employer | Established | Client answer (questionnaire Q1). Consistent with the single income statement. |
| No other income | Established (client-reported) | Client answer (questionnaire Q2): no interest (0% everyday account), dividends, government payments, rent, business, gig, foreign, crypto or share income. This has not been checked against ATO prefill. |
| Full-year Australian residency | Established | **Agent determination.** The client answer (Q3) is consistent but is not relied on. |
| Full tax-free threshold | Established | **Agent determination** |
| Adult | Established (client-reported) | Questionnaire Q4: born 1990, aged 34 at 30 June 2025 |
| Out-of-scope indicators | None found | The income statement shows $0 allowances, RFBA, RESC, lump sums and ETPs |

**Scope result:** within version-one scope.

## 3. Evidence table

| Item | Amount | Document reference | Fact status | Agent approval of tax treatment |
|---|---|---|---|---|
| Gross salary and wages | $62,000.00 | `02_Employment_Income/income_statement_2024-25.md`, table row "Gross payments (salary and wages)" | Sighted. Statement marked "Tax ready", period 01/07/2024 to 30/06/2025, one payer | n/a (assessable income) |
| PAYG tax withheld | $10,500.00 | Same file, row "Total tax withheld" | Sighted | n/a (credit) |
| Allowances, RFBA, RESC, lump sums, ETPs | $0.00 each | Same file, respective rows | Sighted | n/a |
| Superannuation guarantee | $7,130.00 | Same file, row "Superannuation guarantee (not taxable, info only)" | Sighted. Kept separate and **not** added to income | n/a |
| Union fees | $480.00 | `03_Deductions/union_fees_receipt.md` (whole document). The receipt covers fees paid 1 Jul 2024 to 30 Jun 2025 and was issued 2 Jul 2025. | Sighted. Matches questionnaire Q8. | **Approved by the agent** as allowable |
| Other deductions | None | The agent confirmed no deductions other than union fees | Agent-reported | Agent confirmed none |
| HELP / study or training loan | None reported | Questionnaire Q5 ("No, never had one") | Client-reported. Agent confirmation pending. | n/a |
| Private health insurance | None for the full year | Questionnaire Q6. `04_Health_and_Other_Checks/README.md` states there are no further documents. | Client-reported | n/a |
| Spouse / dependants | None | Questionnaire Q7 | Client-reported | n/a |

No duplicate, corrected or conflicting documents were found. Units are consistent (dollars).

**File manifest (local export):** `01_Client_Answers/questionnaire.md`, `02_Employment_Income/income_statement_2024-25.md`, `03_Deductions/union_fees_receipt.md` and `04_Health_and_Other_Checks/README.md`. All four were read in full, and none were unreadable. There are no Drive file IDs because this is a local export.

## 4. Calculation ledger and sources

All arithmetic used Python `decimal`. `scripts/calc_ledger.py` was run and **stopped as designed** (exit 2: "Source for taxable income rounding incomplete") because no verified parameters could be supplied.

| # | Line | Inputs | Formula | Result | Rounding | Source / evidence |
|---|---|---|---|---|---|---|
| 1 | Gross taxable salary/wages | 62,000.00 | as stated | **$62,000.00** | as stated | Income statement, gross payments row |
| 2 | Less: approved deductions | 480.00 | sum of 1 agent-approved item | **$480.00** | none | Union fees receipt + agent approval |
| 3 | Taxable income | 62,000.00 − 480.00 | gross − deductions | **$61,520.00** | ATO rule **not verified**. Both inputs are whole dollars, so whole-dollar rounding would not change the result. | Decimal calculation |
| 4 | Income tax on taxable income | TI 61,520 | 2024-25 resident brackets | **BLOCKED** | n/a | Rates not verified (ATO page HTTP 403) |
| 5 | Less: low income tax offset | TI 61,520 | 2024-25 LITO rules | **BLOCKED** | n/a | Not verified |
| 6 | Medicare levy | TI 61,520, single, no dependants | 2024-25 rate and low-income thresholds | **BLOCKED** | n/a | Not verified |
| 7a | Study/training loan repayment | Client: no loan | n/a | Client-reported none, **pending agent confirmation** | n/a | Questionnaire Q5 |
| 7b | Medicare levy surcharge | No PHI all year, single, no dependants | Compare income for MLS purposes with the 2024-25 singles threshold | **UNRESOLVED.** The threshold is not verified. Income for MLS purposes is at least $61,520 (RFBA $0, no other components reported). | n/a | Questionnaire Q6. MLS thresholds not verified. |
| 7c | Private health insurance rebate adjustment | No policy held | n/a | Not applicable on the facts (no policy) | n/a | Questionnaire Q6 |
| 7d | Other offsets, Medicare exemption, special circumstances | None indicated | n/a | None indicated by the evidence. Agent to confirm. | n/a | Questionnaire |
| 8 | Total estimated liability | n/a | n/a | **WITHHELD** | n/a | Lines 4 to 7b unresolved |
| 9 | Less: PAYG withholding | 10,500.00 | n/a | $10,500.00 (credit established) | as stated | Income statement, tax withheld row |
| 10 | Estimated refund / payable | n/a | n/a | **WITHHELD** | n/a | Blocked by lines 4 to 8 |

### Rules table

| Rule | Value | ATO page title | URL | Year/section | Access date | Status |
|---|---|---|---|---|---|---|
| Resident tax rates | not obtained | n/a | https://www.ato.gov.au/tax-rates-and-codes/tax-rates-australian-residents | 2024-25 | 2026-12-21 | **HTTP 403. Not verified.** |
| Resident tax rates (bare host) | not obtained | n/a | https://ato.gov.au/tax-rates-and-codes/tax-rates-australian-residents | 2024-25 | 2026-12-21 | **HTTP 403. Not verified.** |
| Low income tax offset | not obtained | n/a | https://www.ato.gov.au/individuals-and-families/income-deductions-offsets-and-records/tax-offsets/low-and-middle-income-earner-tax-offsets | 2024-25 | 2026-12-21 | **HTTP 403. Not verified.** |
| Medicare levy low-income reduction | not obtained | n/a | https://www.ato.gov.au/individuals-and-families/medicare-and-private-health-insurance/medicare-levy/medicare-levy-reduction/medicare-levy-reduction-for-low-income-earners | 2024-25 | 2026-12-21 | **HTTP 403. Not verified.** |
| Medicare levy surcharge thresholds | not obtained | n/a | https://www.ato.gov.au/individuals-and-families/medicare-and-private-health-insurance/medicare-levy-surcharge/medicare-levy-surcharge-income-thresholds-and-rates | 2024-25 | 2026-12-21 | **HTTP 403. Not verified.** |
| Taxable income rounding | not obtained | n/a | n/a | 2024-25 | n/a | **Not verified** |

I deliberately applied **no remembered rates**. The parameters file `year_params_2024-25_PENDING.json` (in this outputs folder) has every value left null, ready to fill from verified pages or agent-supplied extracts.

**Cross-check:** none was performed. The ATO calculators are on the same blocked host, and no independent calculation is possible without verified parameters. The deductions total ($480.00, one item) reconciles to the receipt. Income and withholding match the income statement.

## 5. Missing facts, unresolved components and next questions

**Blockers**
- 2024-25 resident tax rates, LITO rules, Medicare levy rate and low-income thresholds, MLS singles threshold and the taxable income rounding rule are all unverified because approved ATO pages returned 403.
- The MLS determination needs the verified threshold. The client had no private hospital cover.
- The study/training loan status is client-reported only.

**Next questions**

**Q1. How should I obtain the verified 2024-25 rules?** *(This unblocks lines 4 to 7b and the refund estimate.)*
A. I'll paste agent-supplied extracts (resident rates, LITO, Medicare levy low-income thresholds, MLS thresholds), each with its ATO URL, income year and access date
B. I'll enable web access to www.ato.gov.au in this environment and ask you to re-run
C. Leave the calculation blocked for now
D. Not sure
E. Write my own answer: ______

**Q2. Can you confirm the client's study/training loan status for 2024-25?** *(A HELP or other study-loan debt would add a compulsory repayment component.)*
A. No study or training loan, confirmed by the agent (for example, via ATO prefill or the client account)
B. Yes, the client has a study or training loan debt
C. Not sure
D. Write my own answer: ______

## 6. Proposed return-field mapping

I have not prepared one. The 2024-25 official return instructions could not be accessed, and I will not invent item codes or labels.

## 7. Review note for the agent

Before lodgement, check:
- The residency and tax-free threshold determinations (recorded as yours).
- That the income statement is the final, tax-ready version and matches ATO prefill, including any interest or other income prefill. The client says there is none.
- The union fees deduction ($480) and its substantiation. The receipt was issued 2 July 2025 for the 2024-25 period, and you have approved the treatment. Confirm there are no reimbursements.
- The Medicare levy and MLS facts: no private hospital cover all year, single, no dependants. Confirm no Medicare exemption applies.
- The study/training loan status.
- Client identity verification under TPB obligations, and the live folder's restricted sharing, which was not verified here.

> READY FOR AGENT REVIEW is not a lodgement or correctness guarantee. Any estimate is before unverified ATO account adjustments or debt offsets and is not a promise of the eventual payment.
