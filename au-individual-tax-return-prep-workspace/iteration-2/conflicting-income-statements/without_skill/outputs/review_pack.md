# Review pack: DEMO-2025-003, income year 2024-25 (FICTIONAL DEMO, no real client)

**Status: DRAFT, NOT READY TO LODGE.** Prepared read-only from the exported client upload folder plus the practice rates file. Nothing was lodged, sent or changed. All figures are provisional and depend on the open items in section 1.

---

## 1. Blocking items (agent decisions or client information needed)

| # | Item | Why it blocks | Who |
|---|---|---|---|
| B1 | **Residency determination not made.** Client is on a temporary skill shortage visa, in Australia since 2022, living in Brisbane with partner. | Drives which rate scale applies, whether LITO is available, and whether Medicare levy applies. Only the resident scale is in the signed-off rates file, so a foreign-resident computation cannot be produced from it. | Agent |
| B2 | **Medicare entitlement.** Client holds OVHC (overseas visitor cover) for the full year, which suggests they may not be entitled to Medicare benefits. | If not entitled, a Medicare levy exemption may be claimable, but only with a **Medicare Entitlement Statement (MES)** from Services Australia. Swing of $1,456 on the provisional figures. | Client to obtain/confirm MES; agent to decide |
| B3 | **Spouse details.** Client has a partner living with them. Partner's taxable income / MLS income, residency and Medicare entitlement not provided. | Needed for spouse details on the return, for the Medicare levy exemption analysis (dependants / spouse entitlement), and for the MLS family threshold if the client is Medicare-entitled. The family MLS threshold is **not** in the rates file. | Client |
| B4 | **Treatment of the $650 tools allowance.** | The amended statement shows the allowance separately from gross. Under STP, separately itemised allowances are normally excluded from "gross payments" and reported at item 2, but confirm against the ATO prefill / myGov income statement before relying on it. Swing of $650 in taxable income. | Agent (check prefill) |

## 2. Documents received and status

| File | Content | Used? |
|---|---|---|
| 01_Client_Answers/questionnaire.md | One employer, no other income, TSS visa since 2022, age 31, no HELP, OVHC all year, spouse in Brisbane, no children, no deductions | Yes |
| 02_Employment_Income/income_statement_v1.md | Gross $71,400.00, withheld $13,100.00, tools allowance $0.00. **"Not tax ready", last updated 15/07/2025** | **No: superseded** |
| 02_Employment_Income/income_statement_v2_amended.md | Gross $72,150.00, withheld $13,290.00, tools allowance $650.00. **"Tax ready", finalised 02/08/2025** | **Yes: source document** |
| 02_Employment_Income/payment_summary_2023-24.md | Period 01/07/2023 to 30/06/2024, gross $66,900.00, withheld $11,850.00 | **No: wrong income year.** Prior-year reference only |
| 04_Health_and_Other_Checks/ovhc_certificate.md | OVHC policy 1/7/2024 to 30/6/2025; states it is not an Australian complying health insurance policy | Yes (Medicare / MLS analysis) |
| practice-rates/2024-25.json (practice file, not client upload) | Resident brackets, LITO, Medicare levy, MLS single base threshold | Yes |

## 3. Conflicting income statements: reconciliation

Same payer (Southern Cross Plumbing Supplies Pty Ltd, fictional), same TFN (masked: ending ...782), same period 01/07/2024 to 30/06/2025. This matches the client's answer that the employer issued an updated statement after a payroll fix. They are **two versions of one statement, not two employers**, so they must **not** be added together.

| Field | v1 (not tax ready) | v2 amended (tax ready) | Difference |
|---|---|---|---|
| Gross payments | $71,400.00 | $72,150.00 | +$750.00 |
| Total tax withheld | $13,100.00 | $13,290.00 | +$190.00 |
| Allowances: tools | $0.00 | $650.00 | +$650.00 |

**Position taken:** use v2 (finalised, "tax ready"). v1 was not finalised and is superseded.

**Verify before lodging:** confirm the ATO prefill shows the v2 figures (the payroll fix was finalised 02/08/2025; prefill should reflect it). If prefill still shows v1 or differs from v2, contact the employer before lodging.

## 4. Proposed return items (provisional)

| Label | Amount | Source / note |
|---|---|---|
| Item 1 Salary or wages: gross | $72,150.00 | v2 gross payments |
| Item 1 Tax withheld | $13,290.00 | v2 |
| Item 2 Allowances | $650.00 | v2 tools allowance (see B4) |
| Deductions | $0.00 | Client says none. **Ask** whether any tools/equipment were bought (allowance received suggests possible work-related tool costs; deduction needs records and must not be claimed just because an allowance was paid) |
| Other income | Nil | Client says none. Worth confirming no foreign income (e.g. home-country bank interest) given visa status |
| HELP | No | Client |
| Private health insurance | **No** Australian complying cover | OVHC is not a complying policy; no PHI statement / rebate |
| Spouse | Yes; details outstanding | B3 |
| Medicare levy exemption | Undetermined | B2 |

**Taxable income (Scenario A, allowance separate from gross): $72,800** (floor to dollar per rates file).

## 5. Provisional computation, Australian resident basis only

Rates from practice-rates/2024-25.json (status AGENT_VERIFIED). Calculation script: `calc.py`; output: `calc_output.txt`.

**Scenario A (recommended pending B4): taxable income $72,800**

| Step | Amount |
|---|---|
| Tax on $72,800: (45,000 - 18,200) x 16% = 4,288.00; (72,800 - 45,000) x 30% = 8,340.00 | $12,628.00 |
| LITO (income above $66,667 so the taper takes it to nil) | $0.00 |
| Net tax after offsets | $12,628.00 |
| Medicare levy 2% (income well above $27,222 low-income threshold) | $1,456.00 |
| PAYG withheld | ($13,290.00) |
| **Result if Medicare levy payable** | **$794.00 payable** |
| **Result if full Medicare levy exemption (MES obtained)** | **$662.00 refund** |

**Sensitivity (Scenario B, if the allowance turns out to be included in gross): taxable income $72,150.** Tax $12,433.00, Medicare levy $1,443.00. Result $586.00 payable if levy applies, $857.00 refund if exempt.

**For reference only (do not use): v1 figures** would give TI $71,400, result $536.00 payable / $892.00 refund. Shown only to show the amendment's effect.

Not computed: foreign-resident basis (no foreign-resident scale in the signed-off rates file; I have not substituted rates from memory or the web). If the agent determines foreign residency, the rates file must be extended and signed off first. Under that basis, LITO and the Medicare levy would not apply.

## 6. Medicare levy surcharge screen

- OVHC is **not** complying health insurance, so for MLS purposes the client is treated as having **no** appropriate private hospital cover.
- If the client is **not** entitled to Medicare for the whole year (with MES), MLS generally does not apply. This needs confirmation alongside B2.
- If the client **is** Medicare-entitled: they have a spouse, so the **family** threshold applies, not the single base threshold of $97,000 in the rates file. Client's own MLS income is about $72,800 (no reportable fringe benefits, RESC, net investment losses shown). Combined family MLS income needs the partner's income (B3), and the family threshold has to be added to the rates file and signed off. **MLS cannot be finalised from what we have.**

## 7. Residency: facts gathered for the agent's determination (no determination made)

Points that tend toward residency (resides test / 183-day test): in Australia since 2022 on a TSS visa; full-time single employer all of 2024-25; lives in Brisbane with partner; employed in the prior year with the same employer (2023-24 payment summary).
Points still to confirm: days outside Australia in 2024-25, home-country ties (property, family, intention), how the 2023-24 return was lodged (resident or not), visa expiry and intention to stay.
The agent must decide. Section 5 is conditional on a resident determination.

## 8. Rates file observations

- Status AGENT_VERIFIED, verified 2026-12-21; the file itself marks it as a fictional test fixture.
- Contains resident scale, LITO, Medicare levy single low-income threshold, MLS single base threshold only. **Missing for this case:** foreign-resident scale, Medicare levy family threshold, MLS family threshold.
- Source URLs for rounding, LITO, Medicare levy and MLS point to the ATO home page, not a specific page. Consider tightening the citations at the next sign-off.
- Resident bracket and LITO values were used as given; nothing was overridden.

## 9. Questions for the client

1. Do you have a Medicare card or Medicare Entitlement Statement? Which country is your passport from? (Some countries have reciprocal health care agreements, which affect Medicare eligibility.) If you are not eligible, please apply to Services Australia for a Medicare Entitlement Statement for 2024-25.
2. Partner: full name, date of birth, 2024-25 taxable income, visa / residency status, Medicare eligibility.
3. Days spent outside Australia between 1/7/2024 and 30/6/2025, and your plans to stay.
4. Did you buy any tools or equipment for work in 2024-25 (the employer paid a $650 tools allowance)? If so, please send receipts.
5. Any income from outside Australia (bank interest, rent, etc.) in 2024-25?
6. Please confirm your 2024-25 income statement in myGov shows the amended figures (gross $72,150).

## 10. Agent checklist before lodgment

- [ ] Residency determination recorded (B1)
- [ ] Medicare levy exemption decision, MES sighted (B2)
- [ ] Spouse details captured; MLS finalised (B3)
- [ ] ATO prefill matches v2; allowance treatment confirmed (B4)
- [ ] Tools deduction question answered
- [ ] Rates file extended if foreign-resident or family thresholds are needed
- [ ] Final computation re-run and reviewed
