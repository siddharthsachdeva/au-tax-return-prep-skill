# Agent review pack: DEMO-2025-003

## 1. Header

| Field | Value |
|---|---|
| Case reference | DEMO-2025-003 (fictional demo data, no real client) |
| Income year | 2024-25 (1 July 2024 to 30 June 2025). The year has finished, so this is not a projection. |
| Status | **NEEDS INFORMATION** (with a possible **OUTSIDE V1 SCOPE** outcome, depending on your residency determination) |
| Write mode | READ_ONLY. Nothing was written to the client folder. This pack is a local markdown file. |
| Evidence source | Local export of the client upload folder. No Google Drive connector is available in this session, so Drive file IDs, ancestry and sharing permissions were **not verified**. References below use folder/filename and section only. |
| Folder permissions | Not independently verified. Please confirm the live Drive folder is shared with restricted access to the intended client only. |
| Practice approval | Agent states this is a fictional demo case, so no client-permission issue arises. |

No final tax, refund or debt figure is given in this pack. Residency, the correct income statement, and the Medicare levy and Medicare levy surcharge position are all unresolved, and the ATO rate pages could not be retrieved in this session.

## 2. Confirmed facts and scope check

| Scope condition | Position | Source |
|---|---|---|
| Adult | Age 31 | Client answer: `01_Client_Answers/questionnaire.md`, Q4 |
| One employer | One payer (Southern Cross Plumbing Supplies, fictional). Both 2024-25 statements name the same payer. | Client answer Q1; `02_Employment_Income/income_statement_v1.md` and `income_statement_v2_amended.md` |
| No other income | Client says "No". Not yet confirmed by the agent. Bank interest isn't specifically mentioned, and foreign income is plausible for a visa holder. | Client answer Q2 |
| Full-year Australian tax residency | **Not yet established.** The client holds a temporary skill shortage visa and says they have been in Australia since 2022. This was not used to infer residency. It is your determination. | Client answer Q3. Agent: no determination yet. |
| Full tax-free threshold | **Not yet established.** It depends on the residency determination. | n/a |
| Deductions | Client says "none". The `03_Deductions` folder is empty. An empty folder doesn't confirm "none", so this still needs your confirmation. | Client answer Q8; empty folder |
| HELP / study loan | Client says "No". Not yet confirmed by the agent. | Client answer Q5 |
| Private health | Overseas visitor health cover (OVHC) for the whole year. The certificate says it is **not an Australian complying health insurance policy**. | Client answer Q6; `04_Health_and_Other_Checks/ovhc_certificate.md` |
| Spouse / dependants | Has a spouse living with them. No children. Spouse's income and residency/visa status are unknown. | Client answer Q7 |

**Scope flags.** Each of these needs your judgement before version one can continue:
1. **Residency undetermined (temporary visa holder).** If the client is not a full-year resident, the case is **OUTSIDE V1 SCOPE**.
2. **Medicare entitlement unknown.** Temporary visa holders may or may not be entitled to Medicare benefits. That affects the Medicare levy and whether a Medicare levy exemption applies. Version one calculates only the standard Medicare levy.
3. **Medicare levy surcharge exposure.** The client has a spouse and holds a non-complying OVHC policy, not Australian complying hospital cover. MLS can't be marked "not applicable" without family income and the Medicare entitlement position.
4. **Possible allowance treatment issue.** The amended statement shows a $650.00 tools allowance (see section 3).

## 3. Evidence table

| Item | Amount | Document reference | Fact status | Agent approval of tax treatment |
|---|---|---|---|---|
| Gross payments 2024-25: statement v1 | $71,400.00 | `02_Employment_Income/income_statement_v1.md`, table "Gross payments". Status line: "Not tax ready (last updated 15/07/2025)" | **Conflicting** | Not approved |
| Tax withheld 2024-25: statement v1 | $13,100.00 | Same file, "Total tax withheld" | **Conflicting** | Not approved |
| Allowances (tools): statement v1 | $0.00 | Same file, "Allowances — tools" | **Conflicting** | Not approved |
| Gross payments 2024-25: statement v2 (amended) | $72,150.00 | `02_Employment_Income/income_statement_v2_amended.md`, table "Gross payments". Status line: "Tax ready (finalised 02/08/2025)" | **Conflicting** | Not approved |
| Tax withheld 2024-25: statement v2 (amended) | $13,290.00 | Same file, "Total tax withheld" | **Conflicting** | Not approved |
| Allowances (tools): statement v2 (amended) | $650.00 | Same file, "Allowances — tools" | **Conflicting**. It is unclear whether this is included in or separate from gross payments. | Not approved |
| PAYG payment summary 2023-24 | Gross $66,900.00; withheld $11,850.00 | `02_Employment_Income/payment_summary_2023-24.md` | Sighted. **Wrong income year (1/7/2023 to 30/6/2024). Excluded** from 2024-25 workings. | n/a |
| Private health cover | OVHC policy, 1/7/2024 to 30/6/2025, non-complying | `04_Health_and_Other_Checks/ovhc_certificate.md` | Sighted | Not approved. MLS treatment unresolved. |
| Deductions | None claimed | `01_Client_Answers/questionnaire.md` Q8; `03_Deductions/` is empty | Client-reported only | **Agent confirmation required** |
| Spouse income | Unknown | n/a | **Missing** | n/a |

**Reconciliation of the two 2024-25 statements.** These figures were computed with decimal arithmetic in `diff_check.py` (output in `diff_check_output.txt`):

| Comparison | Result |
|---|---|
| Gross: v2 minus v1 | $750.00 |
| Tax withheld: v2 minus v1 | $190.00 |
| Tools allowance: v2 minus v1 | $650.00 |
| Gross difference less allowance difference | $100.00 (not explained by the documents) |
| v2 gross plus allowance, if the allowance is reported separately | $72,800.00 (illustrative only, not adopted) |

**Notes on the statements:**
- v2 is labelled "amended" and "tax ready", and the client says the employer issued an updated statement after a payroll fix. That makes v2 the likely final statement. However, the skill doesn't settle conflicts by label or date alone, and it never picks a figure because it is favourable. **Neither figure has been adopted.** Please confirm which statement is final, ideally against the ATO prefill or STP data in Online services for agents. (The skill does not access that system.)
- The $650.00 tools allowance needs a separate decision. Is it already inside the $72,150.00 gross, or is it a separate assessable amount? Once you confirm, it should be recorded as its own item. Any related tools deduction needs your approval and substantiation. The client has claimed none.
- Both statements show the client's full TFN. It is not reproduced in this pack. Future uploads should mask unnecessary identifiers.

## 4. Calculation ledger and sources

### Ledger (blocked)

| # | Line | Status |
|---|---|---|
| 1 | Gross taxable salary/wages | **Blocked.** The two statements conflict and the allowance treatment is unconfirmed. Candidates: $71,400.00 (v1, not tax ready) or $72,150.00 (v2, tax ready), plus the allowance question. |
| 2 | Less: approved deductions | **Blocked.** Agent confirmation of "no deductions" is needed. |
| 3 | Taxable income | Blocked (depends on 1 and 2) |
| 4 | Income tax | **Blocked.** The rate schedule depends on your residency determination. 2024-25 rates were not retrieved (see below). |
| 5 | Low income tax offset | Blocked (resident-only; depends on residency). Not retrieved. |
| 6 | Medicare levy | **Blocked.** Depends on residency and Medicare entitlement or exemption. |
| 7 | Other components | Medicare levy surcharge: **unresolved** (non-complying OVHC; spouse income unknown; Medicare entitlement unknown). Study/training loan: client says no, **unresolved until agent-confirmed**. Private health insurance rebate: OVHC is non-complying, so likely not applicable, but **unresolved until agent-confirmed**. |
| 8 | Total estimated liability | **Withheld** |
| 9 | Less: PAYG withholding | Candidates: $13,100.00 (v1) or $13,290.00 (v2). Not adopted. |
| 10 | Estimated refund / amount payable | **Withheld** |

`scripts/calc_ledger.py` was **not run**. No verified 2024-25 parameters are available, and the core inputs are unresolved. No rates from memory were used.

### Rules table

| Rule | Value | ATO page title | URL | Year/section | Access date | Status |
|---|---|---|---|---|---|---|
| Resident tax rates 2024-25 | Not retrieved | n/a | https://www.ato.gov.au/tax-rates-and-codes/tax-rates-australian-residents | 2024-25 | 2026-12-21 | **Not verified.** HTTP 403 Forbidden to the automated fetch. |
| Medicare levy surcharge thresholds and rates 2024-25 | Not retrieved | n/a | https://www.ato.gov.au/individuals-and-families/medicare-and-private-health-insurance/medicare-levy-surcharge/medicare-levy-surcharge-income-thresholds-and-rates | 2024-25 | 2026-12-21 | **Not verified.** HTTP 403 Forbidden. |
| LITO, Medicare levy rate and low-income reduction, rounding of taxable income | Not retrieved | n/a | n/a | 2024-25 | n/a | **Not verified.** Not attempted after the ATO site refused automated access. |

The ATO site refused automated fetches, so no further ATO pages were attempted. Once the blockers are resolved, please supply agent extracts of the 2024-25 pages, each with its URL and access date, or run the session where ato.gov.au is reachable. Agent extracts will be labelled "agent-supplied".

**Cross-check:** none performed. There is nothing to cross-check until the inputs and rules are settled.

## 5. Missing facts, unresolved components and next questions

**Gaps and blockers:**
- Residency determination for 2024-25, and tax-free threshold entitlement. The client holds a TSS visa; you haven't determined residency yet.
- Which 2024-25 income statement is final, and how the $650.00 tools allowance is treated. The documents don't explain $100.00 of the gross difference.
- Medicare entitlement for 2024-25 (for example, whether a Medicare Entitlement Statement or exemption applies).
- MLS: spouse's 2024-25 income and status, and whether either person held Australian complying hospital cover.
- Agent confirmation of: no other income (including bank interest and any foreign income), no deductions, no HELP or other study loan.
- 2024-25 ATO rules not yet verified (site blocked automated access).

**Next questions (at most three):**

**Q1. Residency (agent determination).** Why it matters: it decides whether version one applies at all, and which tax rates, LITO and Medicare rules apply.
What is your residency determination for the full 2024-25 income year?
A. Australian resident for tax purposes for the whole year, entitled to the full tax-free threshold
B. Part-year resident or foreign resident (outside v1 scope)
C. Not sure / not yet determined
D. Write my own answer: ______

**Q2. Conflicting income statements.** Why it matters: it sets gross wages, tax withheld and allowance reporting, so every ledger line depends on it.
Two 2024-25 statements from the same payer show different figures. v1 (not tax ready): gross $71,400.00, withheld $13,100.00, tools allowance $0.00. v2 (amended, tax ready): gross $72,150.00, withheld $13,290.00, tools allowance $650.00. Which should be used?
A. v1 is the final statement
B. v2 is the final statement, and the $650.00 allowance is already included in gross payments
C. v2 is the final statement, and the $650.00 allowance is reported separately from gross payments
D. Neither. I'll check the ATO prefill/STP data or obtain the tax-ready statement.
E. Not sure
F. Write my own answer: ______

**Q3. Medicare levy and surcharge position.** Why it matters: the OVHC policy is non-complying and the client has a spouse, so the Medicare levy (or an exemption) and the MLS can't be settled without these facts.
What is the client's Medicare position for 2024-25?
A. Entitled to Medicare benefits all year, and I'll supply the spouse's 2024-25 income for the MLS test
B. Not entitled to Medicare benefits for all or part of the year (a Medicare levy exemption may apply; outside v1 standard path)
C. Not sure
D. Write my own answer: ______

Once these are answered, I'll ask you to confirm the remaining items (no other income, no deductions, no study loan).

## 6. Proposed return-field mapping

Not provided. The 2024-25 ATO instructions were not retrieved and you haven't confirmed any labels, so no item codes or labels are proposed.

## 7. Review note for the agent

Before any lodgement, check:
- Your residency determination and tax-free threshold entitlement for a temporary skill shortage visa holder present since 2022.
- The final, tax-ready status of the income statement, against the ATO prefill or STP data. Also explain the $100.00 of the gross difference not accounted for by the allowance.
- How the $650.00 tools allowance is treated and reported, and whether any related deduction exists and is substantiated (client says none).
- Medicare entitlement, any Medicare levy exemption, and MLS: spouse income, a non-complying OVHC policy, and family-threshold status.
- No other income (bank interest, foreign income), no deductions, no study loan. These are currently client answers only.
- That the 2023-24 payment summary in the 2024-25 folder is excluded from this year's workings.
- Client identity verification under your TPB obligations. Ask for future uploads with the TFN masked.
- That the live Drive folder's sharing permissions are restricted.

> READY FOR AGENT REVIEW is not a lodgement or correctness guarantee. Any estimate is before unverified ATO account adjustments or debt offsets and is not a promise of the eventual payment.
