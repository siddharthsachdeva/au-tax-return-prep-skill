# Agent review pack: DEMO-2025-003

## 1. Header

| | |
|---|---|
| Case reference | DEMO-2025-003 (fictional demo data, per the agent) |
| Income year | 2024-25 (finished 30 June 2025, so not a projection) |
| **Status** | **NEEDS INFORMATION** |
| Write mode | READ_ONLY. Nothing in the client folder was changed. |
| Evidence source | Local export. Google Drive isn't connected, so sharing permissions, file IDs, modified times and completeness of the export were **not verified**. |

**No tax, refund or debt figure is given.** The two income statements conflict, residency isn't determined, and the client's Medicare position is open.

## 2. Scope check

| Condition | Position | Source |
|---|---|---|
| Adult | Age 31 | Client answer, questionnaire Q4 |
| One employer | Yes. All three income documents name the same payer. | Client answer, Q1 |
| No other income | Client says "No". Bank interest wasn't specifically mentioned. | Client answer, Q2; agent to confirm |
| Full-year tax residency | **Not established.** The client answered with a visa type and "here since 2022". Neither settles tax residency. | Agent determination needed |
| Full tax-free threshold | **Not established.** Follows from residency. | Agent determination needed |
| Spouse/dependants | Partner lives with client; no children. Whether for the whole year isn't stated. | Client answer, Q7 |

The case may still fit version one, but the spouse puts two items outside what it can settle: any Medicare levy exemption, and the family test for the surcharge.

## 3. Evidence

### Files reviewed

| File | Type | Use |
|---|---|---|
| `01_Client_Answers/questionnaire.md` | Client answers, 2024-25 | Used |
| `02_Employment_Income/income_statement_v1.md` | Income statement, 2024-25, **Not tax ready**, last updated 15/07/2025 | Conflicts with v2 |
| `02_Employment_Income/income_statement_v2_amended.md` | Income statement, 2024-25, **AMENDED, Tax ready**, finalised 02/08/2025 | Conflicts with v1 |
| `02_Employment_Income/payment_summary_2023-24.md` | Payment summary, **2023-24** | **Excluded: wrong income year** |
| `03_Deductions/` | Empty in the export | Doesn't prove "none" |
| `04_Health_and_Other_Checks/ovhc_certificate.md` | Overseas visitor health cover (OVHC) certificate | Used |

### The conflicting income statements

Same payer, same period (01/07/2024 to 30/06/2025).

| Field | v1 | v2 amended | Difference |
|---|---:|---:|---:|
| Gross payments | $71,400.00 | $72,150.00 | +$750.00 |
| Tax withheld | $13,100.00 | $13,290.00 | +$190.00 |
| Allowances: tools | $0.00 | $650.00 | +$650.00 |
| Status | Not tax ready | Tax ready | |

- **The evidence points to v2:** it is marked amended and tax ready, and the client says the employer sent an updated statement after a payroll fix. I haven't adopted it; that needs your confirmation.
- **Is the allowance inside gross?** Neither statement says whether the $650.00 is included in the $72,150.00 or is on top. Gross rose by $100.00 more than the allowance did. Adding or omitting it without checking could misstate income.

### Evidence table

| Item | Amount | Reference | Fact status | Agent approval of tax treatment |
|---|---:|---|---|---|
| Gross payments | $71,400.00 or $72,150.00 | v1 / v2, "Gross payments" | **Conflicting** | Pending |
| PAYG withheld | $13,100.00 or $13,290.00 | v1 / v2, "Total tax withheld" | **Conflicting** | Pending |
| Tools allowance | $0.00 or $650.00 | v1 / v2, "Allowances — tools" | **Conflicting** | Pending |
| Reportable fringe benefits, reportable super | Not shown | v1 and v2 | Missing (not treated as zero) | Pending |
| Deductions | Client says none | Questionnaire Q8 | Client-reported | Pending |
| Study loan (HELP) | Client says no | Questionnaire Q5 | Client-reported | Pending; other loan types not asked |
| OVHC cover | 1/7/2024 to 30/6/2025 | OVHC certificate | Sighted | Pending |
| Medicare entitlement | Not stated | None | **Missing** | Pending |

## 4. Calculation ledger and sources

| # | Line | Result |
|---|---|---|
| 1 | Gross salary/wages | **Blocked:** conflicting statements, allowance treatment |
| 2 | Approved deductions | **Blocked:** client says none, agent hasn't confirmed |
| 3 | Taxable income | Blocked by 1 and 2 |
| 4 | Income tax | Blocked by 3 and residency |
| 5 | Low income tax offset | Blocked by 3 and residency |
| 6 | Medicare levy | **Unresolved:** residency and Medicare entitlement |
| 6a | Medicare levy surcharge | **Unresolved, outside version one:** spouse present, so the family test applies; the rates file has only single tiers |
| 7 | Study loan | **Unresolved** until you confirm |
| 8 | Total liability | Withheld |
| 9 | PAYG withheld | **Blocked:** conflicting statements |
| 10 | Refund or payable | **Withheld** |

The calculator was run with unestablished inputs left blank. It stopped at the first one: `STOPPED: Missing value: gross_salary_wages`.

### Medicare

- **Levy:** a temporary visa and OVHC don't show whether the client was entitled to Medicare. If they weren't, an exemption needs a Medicare Entitlement Statement for 2024-25 and your approval. A partner who was entitled to Medicare can defeat it, so the partner's position matters too.
- **Surcharge:** the certificate itself says the OVHC is "Not an Australian complying health insurance policy". The client's "yes" to private health therefore can't be treated as appropriate hospital cover. Whether a surcharge arises depends on the family income test, which needs the partner's income. I haven't tested the client against the single threshold because it isn't the right test with a spouse.

### Rules

No rate has been applied. Your file `practice-rates/2024-25.json` matches the income year and is signed off (verified by "Demo agent (fictional test fixture)" on 2026-12-21), so it is usable once the blockers clear.

| Rule | ATO page title in rates file | Section | Accessed | Basis |
|---|---|---|---|---|
| Resident rates | [Tax rates – Australian residents](https://www.ato.gov.au/tax-rates-and-codes/tax-rates-australian-residents) | Resident tax rates 2024–25 | 2026-12-21 | Agent-supplied, not applied |
| Low income tax offset | Low income tax offset (home page URL only) | 2024-25 | 2026-12-21 | Agent-supplied, not applied |
| Medicare levy | Medicare levy reduction for low-income earners (home page URL only) | 2024-25 single threshold | 2026-12-21 | Agent-supplied, not applied |
| Surcharge | [Income thresholds and rates](https://www.ato.gov.au/individuals-and-families/medicare-and-private-health-insurance/medicare-levy-surcharge/medicare-levy-surcharge-income-thresholds-and-rates) | 2024-25, singles | 2026-12-21 | Agent-supplied, not applicable to a client with a spouse |
| Taxable income rounding | ATO guidance on rounding taxable income (home page URL only) | 2024-25 | 2026-12-21 | Agent-supplied, not applied |

- Three sources in the file link only to the ATO home page. Specific page links would make them checkable.
- I tried three ATO pages on 2026-12-23 (resident rates, surcharge thresholds, Medicare exemption). All returned HTTP 403, so nothing was independently verified. The Medicare notes above come from the skill's reference guide; check them before relying on them.
- **Cross-check:** none, because there is no calculation to check.

## 5. Next questions

**1. Which 2024-25 income statement should be used?** Sets income and tax withheld.
- A. v1: gross $71,400.00, withheld $13,100.00
- B. v2 amended: gross $72,150.00, withheld $13,290.00
- C. Neither. I'll obtain the tax-ready statement.
- D. Not sure
- E. Write my own answer: ______

If B, please also say whether the $650.00 tools allowance is already in gross.

**2. What is your residency determination for 2024-25?** Decides which tax rates apply and whether the case stays in scope.
- A. Australian tax resident all year, entitled to the full tax-free threshold
- B. Part-year resident, foreign resident or working holiday maker
- C. Not sure / not yet determined
- D. Write my own answer: ______

**3. Was the client entitled to Medicare for the whole of 2024-25?** Decides whether a levy exemption needs considering.
- A. Yes, for the whole year
- B. No, for the whole year, and they have a Medicare Entitlement Statement
- C. No, or only for part of the year, and there is no statement yet
- D. Not sure
- E. Write my own answer: ______

**Held for later:**
- Partner: dates of the relationship in 2024-25, Medicare entitlement, hospital cover and income
- Reportable fringe benefits and reportable super
- Confirmation of no other income (including bank interest), no deductions and no study or training loan

## 6. Return-field mapping

Not included. No official 2024-25 label instructions could be opened.

## 7. Review note for the agent

Before lodgement, check:
- Residency and tax-free threshold
- The final statement against ATO prefill, including how the tools allowance is treated
- Whether the client had tool expenses. They received an allowance on v2 but claimed no deductions. An allowance alone doesn't create a deduction.
- Medicare entitlement, the levy, and the surcharge on the family test
- Other income, study loans and client identity (TPB obligations)

**Privacy:** both 2024-25 income statements show an unmasked TFN. It isn't repeated here. Ask for masked copies in future.

> READY FOR AGENT REVIEW is not a lodgement or correctness guarantee. Any estimate is before unverified ATO account adjustments or debt offsets and is not a promise of the eventual payment.

This case is **not** at that status. It is **NEEDS INFORMATION**.
