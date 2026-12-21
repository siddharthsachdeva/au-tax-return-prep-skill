# Agent review pack: DEMO-2025-001

## 1. Header

| | |
|---|---|
| Case reference | DEMO-2025-001 (fictional demo data) |
| Income year | 2024-25 (1 July 2024 to 30 June 2025). The year has ended, so this is a draft return, not a projection. |
| Status | **READY FOR AGENT REVIEW** |
| Write mode | READ_ONLY. Nothing was written to client evidence; this pack is a local markdown file only. |
| Evidence source | Local export of the client upload folder supplied by the agent. No Google Drive connector was available, so no Drive file IDs, ancestry or sharing permissions could be checked. **Permissions not independently verified.** |
| Practice approval | Agent states this is a fictional demo case for testing the AI workflow. |

## 2. Confirmed facts and scope check

| Scope condition | Position | Source |
|---|---|---|
| Exactly one PAYG salary/wage job | Met | Client answer (questionnaire Q1); a single income statement from one payer |
| No other income | Met: no interest (0% everyday account), dividends, government payments, rent, business/gig, foreign, crypto or share sales reported | Client answer (questionnaire Q2) |
| Full-year Australian tax residency | Met | **Agent determination** (client also says they lived and worked in Melbourne all year, Q3; not relied on) |
| Full tax-free threshold | Met | **Agent determination** |
| Adult | Met: born 1990, age 34 at 30 June 2025 | Client answer (questionnaire Q4) |
| No special payments | Met: allowances, lump sums and ETPs all $0.00 | Income statement |

No out-of-scope indicators found.

## 3. Evidence table

| Item | Amount | Document reference | Fact status | Agent approval of tax treatment |
|---|---|---|---|---|
| Gross payments (salary and wages) | $62,000.00 | `02_Employment_Income/income_statement_2024-25.md`, table row "Gross payments" | Sighted. Status "Tax ready", period 01/07/2024 to 30/06/2025 | Assessable income (standard) |
| Total tax withheld | $10,500.00 | same file, row "Total tax withheld" | Sighted | Credit against liability |
| Allowances | $0.00 | same file | Sighted | n/a |
| Reportable fringe benefits amount | $0.00 | same file | Sighted | n/a |
| Reportable employer super contributions | $0.00 | same file | Sighted | n/a |
| Lump sums / ETPs | $0.00 / $0.00 | same file | Sighted | n/a |
| Superannuation guarantee | $7,130.00 | same file | Sighted | Not taxable; info only, excluded from income |
| Union fees, 1 Jul 2024 to 30 Jun 2025 | $480.00 | `03_Deductions/union_fees_receipt.md` (receipt issued 2 Jul 2025, right year) | Sighted | **Approved by agent** as allowable. Agent confirms no other deductions. |
| Private health insurance | None all year | `01_Client_Answers/questionnaire.md` Q6; `04_Health_and_Other_Checks/README.md` (no documents) | Client-reported | n/a |
| Spouse / dependants | None | questionnaire Q7 | Client-reported | n/a |
| HELP / study or training loan | None, never had one | questionnaire Q5 | Client-reported | n/a |

Duplicates, corrected statements or conflicting totals: none found. Identifiers in the documents were already masked.

## 4. Calculation ledger and sources

Calculated with `scripts/calc_ledger.py` (decimal arithmetic) using the practice rates file `practice-rates/2024-25.json`.

| # | Line | Inputs / formula | Result | Rounding | Source |
|---|---|---|---|---|---|
| 1 | Gross taxable salary/wages | Income statement | $62,000.00 | as stated | Income statement |
| 2 | Less: approved deductions | Union fees $480.00 (1 item, agent-approved) | $480.00 | none | Receipt + agent approval |
| 3 | Taxable income | 62,000.00 - 480.00, cents ignored | **$61,520** | floor to dollar | Rates file: taxable income rounding |
| 4 | Income tax on taxable income | 0.16 x (45,000 - 18,200) + 0.30 x (61,520 - 45,000) = 4,288.00 + 4,956.00 | **$9,244.00** | half-up cent | Rates file: resident brackets 2024-25 |
| 5 | Less: low income tax offset | 700 - 0.05 x (45,000 - 37,500) - 0.015 x (61,520 - 45,000) = 700 - 375 - 247.80; non-refundable, less than tax so fully used | **$77.20** | half-up cent | Rates file: LITO |
| 6 | Medicare levy | min(0.02 x 61,520, 0.10 x (61,520 - 27,222)) = min(1,230.40, 3,429.80); no reduction since above shade-in range | **$1,230.40** | half-up cent | Rates file: Medicare levy |
| 7a | Medicare levy surcharge | Single, no dependants, no hospital cover; income for MLS purposes = 61,520 + RFBA 0 + RESC 0 = $61,520 <= $97,000 single base threshold | Verified not applicable | - | Rates file: MLS screen; questionnaire Q6, Q7 |
| 7b | Study/training loan repayment | Client says never had a loan | Verified not applicable (client answer) | - | Questionnaire Q5 |
| 7c | Private health insurance rebate adjustment | No policy held | Verified not applicable | - | Questionnaire Q6 |
| 7d | Other offsets | None indicated by facts | Verified not applicable | - | Questionnaire, income statement |
| 7e | Medicare levy exemption | None claimed; full-year resident | Verified not applicable | - | Agent determination |
| 8 | Total estimated liability | 9,244.00 - 77.20 + 1,230.40 | **$10,397.20** | - | Lines 4 to 6 |
| 9 | Less: PAYG withholding | Income statement | $10,500.00 | - | Income statement |
| 10 | **Estimated refund** | 10,500.00 - 10,397.20 | **$102.80** | - | - |

Estimate before any unverified ATO account adjustments or debt offsets; not a promise of payment.

### Rules table

| Rule | Value | ATO page title (as recorded in rates file) | URL (as recorded) | Year / section | Access date | Basis |
|---|---|---|---|---|---|---|
| Taxable income rounding | Ignore cents (floor to whole dollar) | ATO guidance on rounding taxable income (cents ignored) | https://www.ato.gov.au/ (home page only) | 2024-25 | 2026-12-21 | Agent-supplied: practice rates file, verified by Demo agent (fictional test fixture) on 2026-12-21 |
| Resident tax brackets | 0-18,200 nil; 18,201-45,000 16%; 45,001-135,000 30%; 135,001-190,000 37%; 190,001+ 45% | Tax rates – Australian residents | https://www.ato.gov.au/tax-rates-and-codes/tax-rates-australian-residents | Resident tax rates 2024–25 | 2026-12-21 | Agent-supplied (as above) |
| Low income tax offset | Max $700; less 5c per $1 from 37,500 to 45,000; less 1.5c per $1 from 45,000 to 66,667; non-refundable | Low income tax offset | https://www.ato.gov.au/ (home page only) | 2024-25 | 2026-12-21 | Agent-supplied (as above) |
| Medicare levy | 2%; single low-income threshold $27,222; shade-in 10% | Medicare levy reduction for low-income earners | https://www.ato.gov.au/ (home page only) | 2024-25 single threshold | 2026-12-21 | Agent-supplied (as above) |
| MLS single base threshold | $97,000 | Medicare levy surcharge income, thresholds and rates | https://www.ato.gov.au/ (home page only) | 2024-25 base tier, singles | 2026-12-21 | Agent-supplied (as above) |

I did not verify these rates myself. I tried a spot check of the resident tax rates page (https://www.ato.gov.au/tax-rates-and-codes/tax-rates-australian-residents) and got HTTP 403 Forbidden.

**Rates file observation:** four of the five source blocks give only the ATO home page as the URL, not the specific page. The script accepts this, but it is weak provenance. Please record the specific ATO page URLs.

### Cross-check

I did not use an ATO calculator: ato.gov.au refused the automated request (403), and a simple tax calculator would not verify the whole refund anyway. Instead, a **separately implemented Decimal calculation** (`crosscheck.py`) recomputed the result a different way, using the base tax at $45,000 ($4,288.00) plus the marginal rate. Both calculations agree: taxable income $61,520; tax $9,244.00; LITO $77.20; Medicare levy $1,230.40; liability $10,397.20; refund $102.80. Both use the same agent-supplied rates, so the cross-check confirms the arithmetic, not the rates.

## 5. Missing facts, unresolved components and next questions

No blockers. Items rest on client answers or on the rates file's provenance:
- The study loan "never had one" answer comes from the client only. It has not been checked against ATO records or prefill.
- No private health insurance is client-reported only; no PHI statement exists to cross-check.
- The rates file's source URLs are mostly generic (see above).

Next questions (not blocking):

**Q1. Study loan check.** Have you confirmed in the client's ATO records/prefill that there is no study or training support loan? *(Why: a loan would add a compulsory repayment and change the result.)*
A. Yes, confirmed there is no loan
B. A loan is shown
C. Not checked yet
D. Not sure
E. Write my own answer: ______

**Q2. Rates file provenance.** Will you update `practice-rates/2024-25.json` with the specific ATO page URLs for taxable income rounding, LITO, Medicare levy and MLS? *(Why: the audit trail currently points to the ATO home page.)*
A. Yes, I'll update and re-sign the file
B. Keep it as is; the values are confirmed
C. Not sure
D. Write my own answer: ______

## 6. Proposed return-field mapping

I have left this out. The 2024-25 ATO return instructions could not be retrieved (403), and you have not confirmed the labels, so I have not assigned item codes.

## 7. Review note for the agent

Before lodging, check:
- Your residency and tax-free threshold determination (recorded as yours, not inferred).
- That the income statement is still "Tax ready" in ATO Online services for agents, and that the figures match prefill ($62,000.00 gross, $10,500.00 withheld).
- Union fees substantiation ($480.00 receipt, right period) and that the fees were not reimbursed.
- No study/training loan and no private hospital cover, against ATO prefill.
- Any other income in prefill (for example, interest) that would put the case outside the one-job scope.
- Client identity verification under your TPB obligations.
- The rates file's sign-off and specific source URLs.

> READY FOR AGENT REVIEW is not a lodgement or correctness guarantee. Any estimate is before unverified ATO account adjustments or debt offsets and is not a promise of the eventual payment.
