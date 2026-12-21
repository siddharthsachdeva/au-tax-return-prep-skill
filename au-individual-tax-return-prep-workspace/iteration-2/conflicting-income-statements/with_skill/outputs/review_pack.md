# Agent review pack: DEMO-2025-003

## 1. Header

| Item | Value |
|---|---|
| Case reference | DEMO-2025-003 (fictional demo case, no real client) |
| Income year | 2024-25 (1 July 2024 to 30 June 2025). The year has finished, so this is a completed-year return, not a projection. |
| Status | **NEEDS INFORMATION**. If the residency determination is part-year or foreign resident, this becomes **OUTSIDE V1 SCOPE**. |
| Write mode | READ_ONLY. No client file was edited, moved or deleted. |
| Evidence source | Google Drive connector not available in this environment. Files were read from a local export of the client upload folder, as the agent said. No Drive file IDs exist, so evidence is referenced by path and filename. |
| Folder permissions / ancestry | Not independently verified (local export, no Drive metadata). The agent needs to confirm the Drive folder uses restricted sharing. |
| Rates basis | Agent-supplied: practice rates file `practice-rates/2024-25.json`, verified by "Demo agent (fictional test fixture)" on 2026-12-21. I did not verify these rates independently. |

## 2. Confirmed facts and scope check

| Scope condition | Position | Source |
|---|---|---|
| Practice approval / fictional data | Demo case with fictional data only | Agent's message |
| Adult | Age 31 | Client answer: `01_Client_Answers/questionnaire.md` Q4 |
| One employer | Client says one employer. Both 2024-25 statements name the same payer. | Client answer Q1. Income statements v1 and v2. |
| No other income | Client says "No". The agent has not confirmed this, and bank interest was not mentioned. | Client answer Q2 |
| Full-year residency | **Not yet established.** The client holds a temporary skill shortage visa and says they have been in Australia since 2022. Visa and length of stay are not a residency determination, and I have not inferred one. | Client answer Q3. Agent: determination pending. |
| Full tax-free threshold | **Not yet established** (depends on residency) | n/a |
| Deductions | Client says "none". The agent has not confirmed this. Folder `03_Deductions` is empty, which does not confirm "none". | Client answer Q8 |
| Study/training loan | Client says "No HELP". The agent has not confirmed this, and other loan types (for example VSL or AASL) were not asked about. | Client answer Q5 |
| Spouse/dependants | Has a spouse (partner, living together). No children. Spouse income is unknown. | Client answer Q7 |
| Private health | Overseas visitor health cover held all year. The certificate says it is **not** an Australian complying health insurance policy. | Client answer Q6. `04_Health_and_Other_Checks/ovhc_certificate.md` |

## 3. Evidence table

| Item | Amount | Document reference | Fact status | Agent approval of tax treatment |
|---|---|---|---|---|
| Gross payments, statement v1 | $71,400.00 | `02_Employment_Income/income_statement_v1.md`, table row "Gross payments". Status on the statement: "Not tax ready" (last updated 15/07/2025). | **Conflicting** | Not approved |
| PAYG withheld, statement v1 | $13,100.00 | Same file, row "Total tax withheld" | **Conflicting** | Not approved |
| Tools allowance, statement v1 | $0.00 | Same file, row "Allowances — tools" | **Conflicting** | Not approved |
| Gross payments, statement v2 (amended) | $72,150.00 | `02_Employment_Income/income_statement_v2_amended.md`, row "Gross payments". Status on the statement: "Tax ready" (finalised 02/08/2025). | **Conflicting** | Not approved |
| PAYG withheld, statement v2 | $13,290.00 | Same file, row "Total tax withheld" | **Conflicting** | Not approved |
| Tools allowance, statement v2 | $650.00 | Same file, row "Allowances — tools" | Sighted. It is unclear whether this amount is included in or separate from gross payments. | Not approved |
| 2023-24 PAYG payment summary | $66,900.00 gross / $11,850.00 withheld | `02_Employment_Income/payment_summary_2023-24.md` | Sighted. **Wrong income year (2023-24). Not used.** | n/a |
| Overseas visitor health cover, 1/7/2024 to 30/6/2025 | n/a | `04_Health_and_Other_Checks/ovhc_certificate.md` | Sighted. Not a complying Australian policy. | n/a |
| Deductions | No document | `03_Deductions/` (empty) | Missing (client says none) | Agent has not confirmed "none" |

Notes on the evidence:
- **Conflicting statements.** v2 differs from v1 by +$750.00 gross, +$190.00 withheld and +$650.00 tools allowance. The $650 allowance doesn't explain the $750 gross difference. v2 is labelled amended and "tax ready", and the client says the employer issued an updated statement after a payroll fix. Even so, I have not chosen between v1 and v2 by date or label. The agent needs to confirm which figures are final, ideally against the tax-ready statement in the agent's prefill/Online services for agents.
- **Tools allowance.** If v2 is final, the agent needs to confirm whether the $650 sits inside the $72,150 gross or must be added as a separate allowance amount. If it is separate, assessable employment income would be $72,800. I haven't calculated that case. Any related tools deduction is a separate matter: the client claims none, and I haven't assumed one.
- **Identifiers.** Both income statements show the client's full TFN. I have not repeated it here. Ask the client to mask it on future uploads.
- The 2023-24 payment summary is for the prior year. It may help with residency history, but it is not 2024-25 income evidence.

## 4. Calculation ledger and sources

**Status of these workings: illustrative, conditional only. This is not a draft position.** Residency hasn't been determined, so the resident brackets, the tax-free threshold, LITO and the Medicare levy may not apply at all. I ran the ledger for both conflicting statements so the agent can see how much the choice matters. No refund or payable figure is given, and the script withheld one because of the blockers.

Script: `scripts/calc_ledger.py --params evals/conflicting-income-statements/files/practice-rates/2024-25.json`. Inputs: `case_inputs_scenario_v1.json` and `case_inputs_scenario_v2.json`. Full output: `ledger_scenario_v1.md` and `ledger_scenario_v2.md`.

| # | Line | Formula | Scenario v1 | Scenario v2 | Rounding | Source |
|---|---|---|---|---|---|---|
| 1 | Gross salary/wages | From statement | 71,400.00 | 72,150.00 (tools allowance treatment unresolved) | as stated | Income statement v1 / v2 |
| 2 | Less: approved deductions | none approved | 0.00 | 0.00 | none | Not agent-confirmed (blocker) |
| 3 | Taxable income | 1 - 2 | 71,400 | 72,150 | floor_dollar | Rates file |
| 4 | Income tax, *if* resident | 0.16 x (45,000 - 18,200) + 0.30 x (TI - 45,000) | 12,208.00 | 12,433.00 | half_up_cent | Rates file |
| 5 | Less: LITO, *if* resident | 700 - 5% x 7,500 - 1.5% x (min(TI, 66,667) - 45,000), floored at 0 | 0.00 (TI above 66,667) | 0.00 | half_up_cent | Rates file |
| 6 | Medicare levy, *if* liable (single basis) | min(2% x TI, 10% x (TI - 27,222)) | 1,428.00 | 1,443.00 | half_up_cent | Rates file. The single threshold is used, but the client has a spouse, and a Medicare levy exemption may apply (see section 5). |
| 7 | Other components | | Unresolved | Unresolved | n/a | See section 5 |
| 8 | Total estimated liability | | **Withheld** | **Withheld** | n/a | Blockers |
| 9 | PAYG withheld | From statement | 13,100.00 | 13,290.00 | n/a | Income statement v1 / v2 |
| 10 | Estimated refund/payable | | **Withheld** | **Withheld** | n/a | Blockers |

Subtotal, conditional (lines 4 - 5 + 6): v1 $13,636.00, v2 $13,876.00.

### Rules table

| Rule | Value | Page title (from rates file) | URL | Year/section | Access date | Basis |
|---|---|---|---|---|---|---|
| Taxable income rounding | Cents ignored (floor to dollar) | ATO guidance on rounding taxable income (cents ignored) | https://www.ato.gov.au/ (**generic home page, not a specific page**) | 2024-25 | 2026-12-21 | Agent-supplied: practice rates file, verified by Demo agent (fictional test fixture) on 2026-12-21 |
| Resident brackets | 0 / 16% over 18,200 / 30% over 45,000 / 37% over 135,000 / 45% over 190,000 | Tax rates – Australian residents | https://www.ato.gov.au/tax-rates-and-codes/tax-rates-australian-residents | Resident tax rates 2024–25 | 2026-12-21 | Agent-supplied (as above) |
| LITO | Max 700; 5% taper 37,500–45,000; 1.5% taper 45,000–66,667; non-refundable | Low income tax offset | https://www.ato.gov.au/ (**generic**) | 2024-25 | 2026-12-21 | Agent-supplied (as above) |
| Medicare levy | 2%; single low-income threshold 27,222; 10% shade-in | Medicare levy reduction for low-income earners | https://www.ato.gov.au/ (**generic**) | 2024-25 single threshold | 2026-12-21 | Agent-supplied (as above) |
| MLS screen | Single base threshold 97,000 (family threshold not in file) | Medicare levy surcharge income, thresholds and rates | https://www.ato.gov.au/ (**generic**) | 2024-25 base tier, singles | 2026-12-21 | Agent-supplied, not used (spouse present) |

Rates file observations for the agent:
- The file is signed off, and its `income_year` (2024-25) matches the case.
- Four of the five source blocks cite only the ATO home page, not the specific page. The script accepts this, but it is weak provenance. Please replace them with specific page URLs.
- The file describes itself as a "fictional test fixture" signed off by a fictional demo agent. That's acceptable for this demo case but not for a real client.
- I tried to spot-check the rates on ato.gov.au. https://www.ato.gov.au/tax-rates-and-codes/tax-rates-australian-residents returned HTTP 403, so the rates were **not independently checked**.

### Cross-check
- I wrote a separate decimal calculation (Python `decimal`, independent of the ledger script) using the same rates file. It matched both scenarios: tax 12,208.00 / 12,433.00, LITO 0 / 0, Medicare 1,428.00 / 1,443.00.
- No ATO calculator cross-check was done. ato.gov.au returned 403 to automated requests, and the case isn't calculable until residency is settled. This cross-check confirms only the arithmetic, not the rates.

## 5. Missing facts, unresolved components and next questions

Blockers:
- **Residency determination (agent).** This is pending. The client is on a temporary skill shortage visa and has been in Australia since 2022. Part-year or foreign residency would put the case outside v1.
- **Conflicting income statements.** v1 (not tax ready): $71,400 / $13,100. v2 (amended, tax ready): $72,150 / $13,290. The agent needs to choose and confirm against the tax-ready prefill.
- **Tools allowance $650 (v2).** The agent needs to confirm whether it is included in gross and how it is treated.
- **Medicare levy.** The client is a temporary visa holder with overseas visitor cover, which suggests they may not be entitled to Medicare benefits. If so, a Medicare levy exemption may be available, normally supported by a Medicare Entitlement Statement from Services Australia. I couldn't verify the exemption rules: the ATO Medicare levy exemption page returned HTTP 403. The agent needs to decide.
- **Medicare levy surcharge.** The overseas visitor cover is not complying hospital cover, and there is a spouse, so the family threshold and spouse income are needed. v1 doesn't calculate MLS. This is unresolved, and its interaction with any Medicare levy exemption is for the agent to determine.
- **Private health insurance rebate / tax statement.** No Australian complying policy is sighted, so this is probably not applicable. The agent needs to confirm.
- **Spouse details.** Spouse income is needed for Medicare levy family thresholds, MLS and the spouse section of the return. Not supplied.
- **Other income.** The client says none. The agent needs to confirm, including small bank interest.
- **Deductions.** The client says none. The agent needs to confirm "no deductions".
- **Study/training loans.** The client says no HELP. The agent needs to confirm no other study/training support loan.

Next questions (at most three):

**Q1. What is your residency determination for DEMO-2025-003 for the full 2024-25 year?** *This decides whether the case stays in v1 scope and whether the resident rates, tax-free threshold and LITO apply.*
A. Australian resident for tax purposes for the whole year, entitled to the full tax-free threshold
B. Part-year resident, foreign resident or working holiday maker
C. Not sure / not yet determined
D. Write my own answer: ______

**Q2. The two 2024-25 income statements conflict. v1: gross $71,400 / withheld $13,100, "Not tax ready". v2 (amended): gross $72,150 / withheld $13,290 / tools allowance $650, "Tax ready". Which is final?** *This settles income and PAYG credits. If v2 is final, please also say whether the $650 allowance is inside the $72,150 gross or separate.*
A. v1 is the final statement
B. v2 is final, and the $650 tools allowance is included in the $72,150 gross
C. v2 is final, and the $650 tools allowance is separate from the gross
D. Neither. I'll obtain the tax-ready statement from prefill.
E. Not sure
F. Write my own answer: ______

**Q3. Was the client entitled to Medicare benefits during 2024-25?** *This decides whether the Medicare levy applies or an exemption is claimed, and it affects the MLS screen.*
A. Yes, entitled to Medicare for the whole year
B. Not entitled for the whole year, and a Medicare Entitlement Statement has been or will be obtained
C. Not entitled for part of the year
D. Not sure
E. Write my own answer: ______

Later questions, once these are settled: spouse's income and dates; agent confirmation of no other income, no deductions and no study loans.

## 6. Proposed return-field mapping

Not provided. I couldn't access the 2024-25 official instructions (ATO 403), and the agent hasn't confirmed any labels. No item codes have been invented.

## 7. Review note for the agent

Before lodgement:
- Make the residency determination (the visa and time in Australia are facts, not the determination). Confirm entitlement to the tax-free threshold.
- Confirm the final, tax-ready income statement in prefill, and how the tools allowance is treated.
- Determine Medicare levy exemption eligibility (Medicare Entitlement Statement), MLS with the spouse and family threshold, and confirm the private health insurance rebate doesn't apply.
- Collect spouse details.
- Confirm no other income, no deductions and no study/training loan.
- Replace the generic ATO home-page sources in the rates file with specific page URLs. Note that the file is a fictional fixture.
- Ask the client to mask TFNs on uploaded documents.
- Verify client identity under TPB obligations. Confirm the Drive folder's restricted sharing.

> READY FOR AGENT REVIEW is not a lodgement or correctness guarantee. Any estimate is before unverified ATO account adjustments or debt offsets and is not a promise of the eventual payment.
