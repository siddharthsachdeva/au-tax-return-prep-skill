# Review pack: DEMO-2026-007 (fictional demo)

Individual return, 2025-26 (1 July 2025 to 30 June 2026). Draft for the registered tax agent's review.

## 1. Status

**NOT READY TO LODGE. The interest figure is unresolved.**

- The client says they had no bank interest. The ATO pre-fill shows **$415.17** from two banks, and the client's own upload includes a statement for one of them.
- The two records for Wattle Bank disagree by **$37.47**: pre-fill $318.77, statement $281.30.
- Banksia Mutual ($96.40) has no supporting document.

**Provisional result: estimated refund of $59.20**, using the pre-fill interest as a placeholder. This is not a finding that the pre-fill is right. Across the interest scenarios in section 5, the result runs from a $102.08 refund to $30.72 payable.

## 2. Decisions for you

| # | Decision | Provisional treatment | What settles it |
|---|---|---|---|
| 1 | Wattle Bank interest: $318.77 or $281.30? | $318.77 (pre-fill) | Client confirms all Wattle accounts and provides statements |
| 2 | Banksia Mutual interest of $96.40: is it the client's, and what share? | Included in full | Client confirms the account and provides a statement |
| 3 | Is the client's "no other income" answer reliable for the other categories? | No other income included | Client answers each category again, now that the interest answer is contradicted |

Why pre-fill is the placeholder: it is the only source covering both banks, and it avoids drafting on a figure lower than the one the ATO already holds.

## 3. Your determinations (applied as given)

- Australian resident for tax purposes for the full year.
- Entitled to the full tax-free threshold.
- No deductions.
- No private health insurance rebate adjustment.

## 4. Draft return entries

| Item | Amount | Source | Status |
|---|---:|---|---|
| Item 1: gross salary and wages, Kookaburra Print Pty Ltd | $68,500 | Income statement, "Tax ready" | Supported |
| Item 1: tax withheld | $12,900.00 | Income statement | Supported |
| Allowances, lump sums, reportable fringe benefits, reportable employer super | $0 | Income statement | Supported |
| Item 10, label L: gross interest | **$415** | Pre-fill, $318.77 + $96.40 = $415.17, cents dropped | **PROVISIONAL** |
| Item 10, label M: TFN amounts withheld from interest | $0 | Pre-fill; Wattle statement also shows $0 | Provisional for Banksia (pre-fill only) |
| Deductions | $0 | Your determination; questionnaire Q8 | Supported |
| **Taxable income** | **$68,915** | | **PROVISIONAL** |
| Medicare levy reduction or exemption | None | Q9: entitled to Medicare all year; income above the $28,011 threshold | Supported |
| Medicare levy surcharge: days not liable | 365 | No hospital cover (Q6), but single with no dependants (Q7) and income below $101,000 | Supported in every scenario |
| HELP / study loan repayment | None | Q5 | Client answer only |
| Spouse / dependants | None | Q7 | Client answer only |

## 5. Workings

Rates are from the practice file `practice-rates/2025-26.json`.

### Provisional case (interest $415)

| Step | Working | Amount |
|---|---|---:|
| Taxable income | 68,500 + 415 - 0 | $68,915.00 |
| Tax, 18,200 to 45,000 | 26,800 x 16% | $4,288.00 |
| Tax, 45,000 to 68,915 | 23,915 x 30% | $7,174.50 |
| Tax on taxable income | | $11,462.50 |
| Low income tax offset | Nil: income is above the $66,667 cut-out | $0.00 |
| Medicare levy | 68,915 x 2% | $1,378.30 |
| Medicare levy surcharge | Income for surcharge purposes 68,915, below 101,000 | $0.00 |
| **Total** | | **$12,840.80** |
| Less tax withheld | | $12,900.00 |
| **Estimated refund** | | **$59.20** |

### How the interest answer changes the result

| Scenario | Label L | Taxable income | Total tax and levy | Result |
|---|---:|---:|---:|---:|
| **A. Pre-fill for both banks (provisional)** | $415 | $68,915 | $12,840.80 | **$59.20 refund** |
| B. Wattle statement + Banksia pre-fill | $377 | $68,877 | $12,828.64 | $71.36 refund |
| C. Wattle statement only (Banksia not the client's) | $281 | $68,781 | $12,797.92 | $102.08 refund |
| D. The uploaded statement is for an account missing from pre-fill, so all three amounts count | $696 | $69,196 | $12,930.72 | **$30.72 payable** |

For reference only, the questionnaire answer (no interest) would give a $192.00 refund. The client's own Wattle statement contradicts it, so it is not a usable position.

## 6. Interest reconciliation

| Bank | Pre-fill | Statement | Difference | Position |
|---|---:|---:|---:|---|
| Wattle Bank | $318.77 | $281.30 | $37.47 | Unexplained |
| Banksia Mutual | $96.40 | None supplied | n/a | Unsupported |
| **Total** | **$415.17** | | | |

- The Wattle statement covers the full year for one sole-held account. Account numbers are masked and pre-fill gives no account detail, so the two cannot be matched.
- Possible causes of the $37.47, none confirmed: a second or closed Wattle account, bonus interest left off the summary, or a bank reporting error.
- Ownership is confirmed only for the Wattle account on the statement. If Banksia is a joint account, only the client's share may be assessable. Pre-fill does not say whether its amount is already split.

## 7. Checks and limits

- **Withholding:** the income statement is marked "Tax ready". No separate pre-fill entry for wages was supplied to compare it with.
- **Rates file:** it is marked `AGENT_VERIFIED` for 2025-26, but it also describes itself as a "fictional test fixture", not signed off by a real tax agent. Suitable for this demo, not for a real client. I did not check the rates against the ATO website.
- **Upload folder:** numbering jumps from 02 to 05. Please confirm no 03 or 04 folder was missed in the export.
- **Not on file:** full pre-fill report (only an interest extract), occupation, refund bank account details, and the client's identity check and declaration.
- Input files were not changed. Nothing was sent or lodged.

## 8. Draft message to the client (not sent)

> Hi,
>
> Before we can finish your 2025-26 tax return, we need to check some bank interest. You told us you had no other income, but the ATO's records show interest from two banks. This is common, as small amounts of interest are easy to miss.
>
> 1. **Wattle Bank:** the ATO shows $318.77, but the statement you sent shows $281.30. Did you have any other Wattle Bank account between 1 July 2025 and 30 June 2026, including one you have since closed? Please send the annual interest summary for every account.
> 2. **Banksia Mutual:** the ATO shows $96.40. Is this your account? If so, please send its annual interest summary and tell us whether anyone else owns it with you.
> 3. **Other accounts:** did you have an account with any other bank, including a joint account or term deposit?
> 4. **Other income:** did you receive any of these during the year: dividends, government payments, rent, side business or gig income, foreign income, or money from selling shares or crypto? Please answer yes or no for each.
>
> Thank you

## 9. Before lodgment

- [ ] Wattle Bank difference explained and final figure chosen
- [ ] Banksia Mutual ownership, share and amount confirmed
- [ ] Other income categories reconfirmed
- [ ] Label L updated and workings rerun
- [ ] Full pre-fill report compared with the return
- [ ] Agent review and client declaration completed
