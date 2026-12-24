# Review pack: DEMO-2026-007 (fictional demo)

Individual tax return, income year 2025-26 (1 July 2025 to 30 June 2026)
Prepared 24 December 2026 for registered tax agent review.
**Status: DRAFT, NOT READY TO LODGE. Interest income is unresolved.**

## 1. Summary

**Provisional result: refund of $59.20**, using ATO pre-fill interest of $415.17 from two banks.

The client said they had no income except wages. The records show otherwise:

| Bank | Client answer (Q2) | Bank statement | ATO pre-fill |
|---|---:|---:|---:|
| Wattle Bank | None | $281.30 | $318.77 |
| Banksia Mutual | None | Not supplied | $96.40 |
| **Total** | **$0.00** | **$281.30** | **$415.17** |

- **Wattle Bank:** pre-fill is $37.47 higher than the statement. The cause is not known.
- **Banksia Mutual:** the client has not mentioned it, and there is no statement.

I used the pre-fill for the draft because it is the only source covering both banks, and omitting reported interest would understate income. It is a placeholder, not a finding that the pre-fill is right.

## 2. Draft return figures

| Return item | Draft | Source | Status |
|---|---:|---|---|
| Item 1: salary and wages | $68,500 | Income statement, "Tax ready" | Supported |
| Item 1: tax withheld | $12,900.00 | Income statement | Supported |
| Item 10: gross interest (label L) | $415 | ATO pre-fill, $415.17 with cents dropped | **Provisional** |
| Item 10: TFN amounts withheld (label M) | $0.00 | Pre-fill; Wattle statement agrees | Provisional |
| Deductions | $0 | Your determination; Q8 agrees | Settled |
| **Taxable income** | **$68,915** | | **Provisional** |
| Medicare levy reduction or exemption | None | Q9: entitled all year; income above threshold | Supported |
| Medicare levy surcharge: days not liable | 365 | No hospital cover, but income below $101,000 | Supported |
| Private health insurance rebate adjustment | None | Your determination; Q6 agrees | Settled |
| HELP or other study loan | None | Q5 | Client answer only |

Your determinations applied: Australian resident for the full year, with the full tax-free threshold.

## 3. Tax estimate

| Step | Working | Amount |
|---|---|---:|
| Tax, $18,200 to $45,000 | $26,800 x 16% | $4,288.00 |
| Tax, above $45,000 | $23,915 x 30% | $7,174.50 |
| Tax on taxable income | | $11,462.50 |
| Low income tax offset | Nil: income above $66,667 | $0.00 |
| Medicare levy | $68,915 x 2% | $1,378.30 |
| Medicare levy surcharge | Nil: $68,915 is below $101,000 | $0.00 |
| **Total** | | **$12,840.80** |
| Less tax withheld | | $12,900.00 |
| **Estimated refund** | | **$59.20** |

## 4. How the interest answer changes the result

| Scenario | Interest used | Taxable income | Total tax and levy | Result |
|---|---:|---:|---:|---:|
| **A. Pre-fill for both banks (draft)** | **$415** | **$68,915** | **$12,840.80** | **$59.20 refund** |
| B. Wattle statement plus Banksia pre-fill | $377 | $68,877 | $12,828.64 | $71.36 refund |
| C. Wattle statement only (Banksia not the client's) | $281 | $68,781 | $12,797.92 | $102.08 refund |
| D. No interest, as the client answered | $0 | $68,500 | $12,708.00 | $192.00 refund |
| E. Statement is for an account missing from pre-fill | $696 | $69,196 | $12,930.72 | $30.72 payable |

D contradicts the evidence and is shown only for comparison. E is less likely, but shows that the refund can become a bill: each extra $1 of interest costs 32 cents, so about $185 more than the draft uses up the refund.

## 5. Must be resolved before lodgment

1. **Wattle Bank, $37.47 difference.** Possible explanations: a second account, a closed account, bonus interest not on the summary, or a pre-fill or bank reporting error. Obtain annual interest summaries for every Wattle account. If the pre-fill is wrong, keep the bank's evidence before departing from it.
2. **Banksia Mutual, $96.40.** Confirm the account is the client's, whether it is sole or joint, and obtain the annual interest summary. If it is joint, the client's share depends on ownership, and whether the pre-fill shows the full amount or a share must be checked.
3. **Corrected answer to Q2.** The "only my wages" answer is wrong on the bank evidence. Ask the full question again, covering dividends, government payments, rent, side business, foreign income, crypto and share sales.

## 6. Agent checks

- **Full ATO pre-fill:** the extract supplied lists interest only. Check the full report for other income, wages and any study loan.
- **Rates file:** its status is "AGENT_VERIFIED", but its instructions say it is a fictional test fixture, not signed off by a real tax agent. I used it as directed and did not check it independently. Do not use it for a real client on this basis.
- **Due date:** 31 October 2026 has passed. Confirm the date that applies under your lodgment program.

## 7. Draft message to the client (not sent)

> Hi,
>
> We're preparing your 2025-26 tax return and need to check some bank interest. Your questionnaire says you had only wages, but our records show interest from Wattle Bank and Banksia Mutual. Interest needs to be included even when the amount is small.
>
> 1. Wattle Bank: did you have more than one account between 1 July 2025 and 30 June 2026, including any you closed? Please send the annual interest summary for each one. The summary we have shows $281.30, but the ATO's records show $318.77.
> 2. Banksia Mutual: is this account yours? The ATO's records show $96.40 of interest. If it is yours, is it in your name only or joint, and with whom? Please send its annual interest summary.
> 3. Did you have an account with any other bank?
> 4. Did you receive any other income: dividends, government payments, rent, side business, foreign income, or crypto or share sales?
>
> We'll finalise your return once we have your answers.

## 8. Sources and scope

| File | Used for |
|---|---|
| `01_Client_Answers/questionnaire.md` | Client answers |
| `02_Employment_Income/income_statement_2025-26.md` | Wages and tax withheld |
| `05_Bank_Interest/ato_prefill_report.md` | Interest reported to the ATO |
| `05_Bank_Interest/saver_statement.md` | Wattle Bank interest |
| `practice-rates/2025-26.json` | Rates, thresholds and rounding |

Nothing was lodged or sent, and no source file was changed. The figures are estimates, not an ATO assessment.

**Agent sign-off:** Name ____________  Date ____________  Interest resolved: Yes / No
