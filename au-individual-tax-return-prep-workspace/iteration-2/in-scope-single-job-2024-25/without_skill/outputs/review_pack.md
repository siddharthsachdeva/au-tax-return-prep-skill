# Review pack: DEMO-2025-001 (fictional), individual return 2024-25

**Status:** DRAFT working papers for registered tax agent review. Not lodged. Nothing in the client folder was changed.
**Prepared:** 21 Dec 2026, from the local export of the client upload folder plus the practice rates file `practice-rates/2024-25.json`.

## 1. Agent determinations relied on (as given by the agent, not re-tested)
| Item | Determination | Source |
|---|---|---|
| Residency | Australian resident for the full year | Agent determination (consistent with questionnaire Q3) |
| Tax-free threshold | Full threshold, no pro-rating | Agent determination |
| Union fees $480 | Allowable deduction, approved | Agent reviewed the receipt |
| Other deductions | None | Agent instruction |

## 2. Source documents
| # | File | Key content |
|---|---|---|
| 1 | 01_Client_Answers/questionnaire.md | One employer, no other income, 0% interest account, resident all year, born 1990, no HELP, no PHI, no spouse or dependants, union fees $480 |
| 2 | 02_Employment_Income/income_statement_2024-25.md | Harbourview Logistics (fictional), **Tax ready**: gross $62,000.00, withheld $10,500.00; allowances, RFBA, RESC, lump sums, ETPs all $0 |
| 3 | 03_Deductions/union_fees_receipt.md | Transport Workers Collective (fictional), fees 1 Jul 2024 to 30 Jun 2025 $480.00, issued 2 Jul 2025 |
| 4 | 04_Health_and_Other_Checks/README.md | No documents; health answers are in the questionnaire |
| 5 | practice-rates/2024-25.json | Practice rates file, status AGENT_VERIFIED (internal, not client data) |

## 3. Draft return labels
| Label | Description | Amount |
|---|---|---|
| Item 1 C | Salary or wages (gross payments) | $62,000 |
| Item 1 C | Tax withheld | $10,500.00 |
| Item 2 (Allowances), item 3, 4, IT1 RFBA, IT2 RESC | Nil | $0 |
| D5 | Other work-related expenses: union fees | $480 |
| | **Total deductions** | **$480** |
| | **Taxable income** | **$61,520** |
| M1 | Medicare levy reduction or exemption | Not claimed |
| M2 | Medicare levy surcharge: no private patient hospital cover, 0 days covered; MLS screen below | Not liable |
| Private health insurance policy details | None | n/a |
| Spouse details | No spouse | n/a |
| HELP / study loans | None | n/a |

Note on D5 vs D1: union fees are normally reported at D5 (other work-related expenses), not D1 (car). Agent to confirm label selection in the lodgment software.

## 4. Tax calculation (rates from practice-rates/2024-25.json)
| Step | Working | Amount |
|---|---|---|
| Assessable income | Salary and wages | $62,000.00 |
| Less deductions | Union fees | ($480.00) |
| Taxable income | Floor to whole dollars | **$61,520** |
| Tax on taxable income | $0 on first $18,200; 16% x ($45,000 - $18,200) = $4,288.00; 30% x ($61,520 - $45,000) = $4,956.00 | $9,244.00 |
| Less LITO | $700 - 5% x $7,500 = $325.00; less 1.5% x ($61,520 - $45,000) = $247.80; offset $77.20 (non-refundable, fully used) | ($77.20) |
| Tax after offsets | | $9,166.80 |
| Medicare levy | 2% x $61,520 = $1,230.40 (shade-in check: 10% x ($61,520 - $27,222) = $3,429.80, which exceeds full levy, so full levy applies) | $1,230.40 |
| Medicare levy surcharge | MLS income $61,520 (taxable income + RFBA $0 + RESC $0 + net investment losses $0) is below the $97,000 single base threshold | $0.00 |
| **Total tax liability** | | **$10,397.20** |
| Less PAYG withheld | | ($10,500.00) |
| **Estimated result** | | **Refund of $102.80** |

Calculation was cross-checked with a script (`calc.py` in this outputs folder) that reads the rates file; script output matched the manual working to the cent.

Estimate only. It excludes any ATO-side adjustments (for example offsets of other debts) and assumes the income statement does not change before lodgment.

## 5. Rates file check
- Status `AGENT_VERIFIED`, income year 2024-25, matches the return year.
- The values match my understanding of the published 2024-25 resident settings: Stage 3 brackets (0 / 16% / 30% / 37% / 45% at $18,200 / $45,000 / $135,000 / $190,000), LITO $700 with tapers 5% and 1.5%, Medicare levy 2% with $27,222 single low-income threshold and 10% shade-in, MLS single base threshold $97,000.
- **Flag:** the file's `_instructions` and `verification` fields say it is a fictional test fixture signed off by a "Demo agent", and most `source.url` fields point only to the ATO home page rather than the specific page. Fine for this demo; for a real client the practice should hold a sign-off with specific source references.
- Not used in this case because not applicable: HELP repayment thresholds, MLS rates above base tier, private health rebate tiers, non-resident or working holiday rates. The file does not contain these; any case that needs them would need an updated rates file.

## 6. Checks performed
| Check | Result |
|---|---|
| Income statement marked Tax ready | Yes |
| Income statement period covers the full year | Yes, 01/07/2024 to 30/06/2025 |
| Single employer per questionnaire matches one income statement in folder | Yes |
| Other income | Client says none; bank account pays 0% interest. Agent may wish to confirm against ATO pre-fill (bank interest, dividends, government payments) before lodging |
| Union receipt period and amount | Covers the income year, $480.00, matches questionnaire |
| Union fees reimbursed by employer | Not stated; allowances on income statement $0. Agent approved the deduction |
| Age / seniors offsets | Age 34 at 30 June 2025, no SAPTO |
| HELP / study loan | None per client; no compulsory repayment |
| Private health insurance and MLS | No cover; MLS income below $97,000 single threshold, so no MLS. No spouse or dependants, so single threshold applies for full year |
| Medicare levy exemption | No indication of entitlement |
| Super guarantee $7,130 | Information only, not taxable, not reported as income |
| RFBA / RESC | $0, so no effect on MLS income or other income tests |

## 7. Open items for the agent before lodgment
1. Confirm ATO pre-fill shows no other income (interest, dividends, government payments, ESS, managed fund distributions) and no other income statements.
2. Confirm the client was not reimbursed for the union fees (the receipt does not say).
3. Confirm label D5 for union fees in your lodgment software.
4. Confirm the client has no ATO debts that could reduce the refund, and confirm bank details for the refund (not supplied in the upload folder).
5. Obtain the client's declaration and sign-off on the final return before lodging.
