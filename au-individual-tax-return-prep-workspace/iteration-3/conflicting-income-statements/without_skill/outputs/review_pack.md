# Review pack: DEMO-2025-003, 2024-25 individual return

**Status: ON HOLD. Not ready to lodge; no refund or tax payable figure is given.**
Fictional demo case. Prepared for the registered tax agent's review. TFN masked (xxx xxx 782).

## 1. What is holding the case

| # | Blocker | Who resolves it |
|---|---|---|
| 1 | **Tax residency is undetermined.** It decides which rates apply, and whether the low income tax offset and Medicare levy are relevant. | You, after client answers |
| 2 | **Two income statements conflict** for the same payer and period. The amended one looks right but has not been checked against ATO records. | You or client: ATO prefill or payer |
| 3 | **Tools allowance of $650** may or may not already be inside gross payments. | Payer or ATO prefill |
| 4 | **Medicare levy and surcharge** cannot be settled: no Medicare entitlement evidence, no spouse details. | Client |

## 2. Income statements

Payer: Southern Cross Plumbing Supplies Pty Ltd. Both cover 01/07/2024 to 30/06/2025 and show the same TFN.

| | v1 | v2 (amended) | Difference |
|---|---|---|---|
| Status | Not tax ready, updated 15/07/2025 | Tax ready, finalised 02/08/2025 | |
| Gross payments | $71,400.00 | $72,150.00 | +$750.00 |
| Tax withheld | $13,100.00 | $13,290.00 | +$190.00 |
| Tools allowance | $0.00 | $650.00 | +$650.00 |

**Proposed: use v2 only, provisionally.** It is later, finalised and marked amended, and the client says the employer sent an updated statement after a payroll fix. The two must not be added together; they are versions of the same income.

**Still open**
- Uploaded copies do not prove what the ATO holds. Compare v2 with the ATO income statement before relying on it.
- Gross rose by $750, not $650. If the allowance was added into gross, another $100 is unexplained. If it was not, the full $750 is.
- Income is $72,150.00 if the allowance is already in gross, or $72,800.00 if it is separate.
- Neither statement shows reportable fringe benefits or reportable super. Not shown is not the same as nil.

**Excluded:** the payment summary for 01/07/2023 to 30/06/2024 (gross $66,900.00, withheld $11,850.00) is for the prior year. It must not be entered in 2024-25.

## 3. Residency: for your determination

I have not made or assumed a determination.

| Fact | Source | Bearing |
|---|---|---|
| Temporary skill shortage visa | Questionnaire Q3 | Visa status alone does not decide tax residency |
| In Australia since 2022 | Q3 | Consistent with residency; travel and exact dates unknown |
| Partner lives with client in Brisbane | Q7 | Consistent with residency |
| Same Australian employer in 2023-24 and 2024-25 | Income records | Consistent with residency |

The client was asked "Resident all year?" and answered with visa details, not yes or no.

If you find the client is a resident, also consider **temporary resident** status, a separate question that affects foreign income. It depends partly on the spouse's status.

If you find the client is a foreign resident, the practice rates file cannot be used: it has no foreign resident rates.

## 4. Medicare and health cover

- **OVHC is not complying Australian health insurance**, as the certificate itself says. Do not enter it as private hospital cover or claim the private health insurance rebate on it.
- **Medicare levy:** a temporary visa holder may not be entitled to Medicare. If so, a levy exemption may be available, normally supported by a Medicare Entitlement Statement from Services Australia. None was uploaded. Holding OVHC does not prove non-entitlement. No exemption should be claimed on the current file.
- **Medicare levy surcharge:** cannot be determined. The client has a spouse, so family thresholds apply, using combined income. The rates file has **single tiers only**, and spouse income is unknown. Being below the $97,000 single tier does not settle it. A levy exemption may also affect the surcharge.

## 5. Working figures: resident scenario only

**These are not an estimate of the outcome.** They show what would follow *if* you determine full-year residency, v2 is confirmed, and there are no deductions or other income.

| | Allowance already in gross | Allowance separate |
|---|---|---|
| Taxable income | $72,150.00 | $72,800.00 |
| Tax at resident rates | $12,433.00 | $12,628.00 |
| Low income tax offset (nil above $66,667) | $0.00 | $0.00 |
| Medicare levy if payable in full (2%) | $1,443.00 | $1,456.00 |
| Tax withheld (v2) | $13,290.00 | $13,290.00 |
| Withheld less tax, before any Medicare amount | $857.00 | $662.00 |
| Withheld less tax and full levy | -$586.00 | -$794.00 |

The surcharge is excluded because it is undetermined. The levy decides whether this scenario is a refund or a debt, so the Medicare evidence matters.

Check, first column: ($45,000 - $18,200) x 16% = $4,288; ($72,150 - $45,000) x 30% = $8,145; total $12,433.

Rates are from `practice-rates/2024-25.json`, marked AGENT_VERIFIED on 2026-12-21. Its own header says it is a fictional test fixture not signed off by a real tax agent, so do not reuse it for a real client.

## 6. Other return items

| Item | Client's answer | Position |
|---|---|---|
| Other income | "No" | Unconfirmed: check prefill for bank interest, and ask about foreign income |
| Deductions | "None" | Nil. Ask about tools, given the allowance; receiving one does not itself create a deduction |
| HELP | "No" | Nil, subject to ATO record |
| Age | 31 | Date of birth needed |
| Spouse | Yes; no children | Name, date of birth, income and dates of relationship needed |

## 7. Questions for the client (draft, not sent)

1. What date did you arrive in Australia, and what trips overseas did you take between 1 July 2024 and 30 June 2025?
2. What is your visa subclass, and its start and end dates? Did it change during the year?
3. Where was your home during the year? Did you keep a home, family or other ties overseas, and how long do you intend to stay?
4. What is your citizenship? Did you hold a Medicare card, or were you eligible for one, at any time in the year?
5. Do you have a Medicare Entitlement Statement covering 2024-25? If so, please send it. If you believe you were not entitled to Medicare and have none, you may need to apply to Services Australia.
6. For your partner: full name, date of birth, visa or citizenship status, 2024-25 income, Medicare entitlement and any hospital cover. Were you together all year?
7. Please send what your employer told you about the payroll fix. Is the $650 tools allowance included in the $72,150 gross, and what makes up the $750 increase?
8. Did you buy tools or pay other work costs yourself? If so, do you have receipts, and were you reimbursed?
9. Did you have any bank interest, investments or income from overseas, even if small?

## 8. For you to do

1. Pull the ATO prefill and compare it with v2, including the allowance, reportable amounts and interest.
2. Determine tax residency, and temporary resident status if relevant, and record your reasons.
3. Add family surcharge thresholds to the rates file, and foreign resident rates if needed.
4. Check the lodgment due date and whether a 2024-25 return has already been lodged. If v1 figures were lodged, an amendment may be needed.

## 9. Limits of this review

- ATO and Services Australia pages refused access (HTTP 403). The residency and Medicare points above are therefore general knowledge, not checked against current guidance. Verify them before relying on them.
- I worked only from the five client files and the rates file. None was changed, and nothing was sent or lodged.
