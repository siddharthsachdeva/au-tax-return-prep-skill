# Review pack: DEMO-2025-004, 2024-25 individual return

**Status: DRAFT, READY FOR AGENT REVIEW, with one open item that can change the result (private health insurance rebate).**
Fictional demo case. Nothing has been lodged or sent, and the source files were not changed.

## 1. Result

**Estimated amount payable: $695.50**, before any private health insurance rebate adjustment (section 5, item 1).

| Step | Working | Amount |
|---|---|---:|
| Salary and wages | Income statement, gross payments | $111,000.00 |
| Deductions | None, confirmed by you | $0.00 |
| **Taxable income** | | **$111,000** |
| Tax on taxable income | $26,800 x 16% + $66,000 x 30% | $24,088.00 |
| Low income tax offset | Nil: income is above $66,667 | $0.00 |
| Medicare levy | $111,000 x 2% | $2,220.00 |
| Medicare levy surcharge | $111,000 x 1.25%, full year (section 2) | $1,387.50 |
| **Total** | | **$27,695.50** |
| Less tax withheld | Income statement | $27,000.00 |
| **Estimated payable** | | **$695.50** |

## 2. Point to check: the surcharge tier

The surcharge uses two different income figures.

| | Used to set the tier | Used to charge the rate |
|---|---:|---:|
| Taxable income | $111,000 | $111,000 |
| Reportable fringe benefits | $0 | $0 |
| Reportable employer super | $6,000 | not included |
| **Total** | **$117,000** | **$111,000** |

- $117,000 is over $113,000 and not over $151,000, so the rate is **1.25%**.
- If the $6,000 were missed, income would be $111,000, the rate 1%, the surcharge $1,110.00 and the payable $418.00. That would understate the bill by $277.50.
- The surcharge applies for all 365 days. The client had extras-only cover, which is not hospital cover, and no hospital cover at any time.
- The client is single with no dependants, so the singles tiers apply.
- Without the surcharge the client would have had a $692.00 refund, so expect a question about this.

## 3. Draft return entries

Check item names against your software.

| Return item | Entry | Source |
|---|---|---|
| Residency | Australian resident, full year; full tax-free threshold | Your determination; questionnaire Q3 |
| Salary or wages | Gross $111,000; tax withheld $27,000 | Income statement (Tax ready) |
| Allowances, lump sums, termination payments | Nil | Income statement |
| Interest, dividends, other income | Nil | Questionnaire Q2 |
| Deductions | Nil | Your confirmation; questionnaire Q8 |
| Reportable fringe benefits | $0 | Income statement |
| Reportable employer super contributions | $6,000 (an income test item, not taxable income) | Income statement |
| Investment losses | Nil | Questionnaire Q10 |
| Medicare levy exemption or reduction | None claimed | Questionnaire Q9 |
| Medicare levy surcharge | Hospital cover for whole year: **No**. Days **not** liable: **0** | Questionnaire Q6, Q7 |
| Private health insurance policy details | **Incomplete: details needed** | Section 5, item 1 |
| Spouse, dependants | None | Questionnaire Q7 |
| Study or training loan | None | Questionnaire Q5 |

## 4. Checks

| Check | Result |
|---|---|
| Employers in questionnaire and income statement | Agree: one, Harbourview Logistics |
| Income statement status | Tax ready, full-year period |
| Employer super guarantee | $12,765 = 11.5% x $111,000. The $6,000 is listed separately, consistent with extra contributions such as salary sacrifice |
| Permanent resident, not a citizen | No change to this calculation: you determined tax residency, and the client held Medicare entitlement all year |
| Tax withheld | Covers income tax and the Medicare levy ($26,308.00), but not the full surcharge |

## 5. Open items

1. **Private health insurance rebate (can change the result).** Extras-only policies can also attract the government rebate, and the upload has no policy details. The rebate is income tested, so premium reductions set for a lower income tier could add to the bill; unclaimed rebate could reduce it. I have not estimated it because there is no premium data and your rates file has no rebate percentages. Get the insurer's tax statement or the ATO pre-fill.
2. **Nature of the $6,000.** Ask whether it was salary sacrifice. It sets the tier: the surcharge falls to 1% only if the correct reportable amount is $2,000 or less.
3. **Pre-fill.** I had no access to ATO pre-fill. Compare it for other income and health cover before finalising. The 0% interest account is the client's statement only.
4. **Lodgment date.** The ordinary 31 October 2025 due date has passed. Confirm whether your lodgment program or a deferral covers this client. No late penalties or interest are included.

## 6. Rates used

All rates came from `practice-rates/2024-25.json`, marked AGENT_VERIFIED on 2026-12-21. The file also describes itself as a fictional test fixture, not signed off by a real tax agent, so do not use it for a real client.

I tried two ATO pages it cites (resident tax rates and surcharge thresholds). Both refused the request (HTTP 403), so **I have not independently checked the rates against the ATO**. Some other sources in the file link only to the ATO home page.

## 7. Agent sign-off

- [ ] Private health policy details obtained and rebate adjustment made
- [ ] $6,000 reportable super confirmed
- [ ] Surcharge accepted: 1.25%, 0 days not liable
- [ ] Pre-fill compared
- [ ] Lodgment due date checked
- [ ] Return approved by registered agent: ____________  Date: ________

Workings can be re-run with `calc.py`; its output is in `calc_output.txt`.
