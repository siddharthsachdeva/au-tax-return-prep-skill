# Review pack: DEMO-2026-007 (fictional demo)

Individual return, income year 2025-26 (1 July 2025 to 30 June 2026). Prepared 24 December 2026.
**Status: DRAFT. Not ready to lodge.** Bank interest is unresolved (section 2).

## 1. Summary

| | Provisional draft |
|---|---:|
| Taxable income | $68,915 |
| Tax, including Medicare levy | $12,840.80 |
| Tax withheld | $12,900.00 |
| **Estimated refund** | **$59.20** |

- The client said they had no income other than wages. The ATO pre-fill shows interest from two banks, and the client's own upload includes a statement from one of them.
- The draft uses the pre-fill interest ($415.17) as a placeholder, not a confirmed figure. It is the highest amount the documents support, so the refund is not overstated on the evidence held.
- On the documents held, the refund is $59.20 to $71.36. The client's "no other income" answer would give $192.00, but the documents contradict it.

## 2. Bank interest: resolve before lodging

| Bank | Client's answer | Bank statement | ATO pre-fill | Difference |
|---|---|---:|---:|---:|
| Wattle Bank | Not declared | $281.30 | $318.77 | $37.47 |
| Banksia Mutual | Not declared | None provided | $96.40 | Cannot check |
| **Total** | **None** | | **$415.17** | |

1. **Undeclared interest.** Questionnaire answer 2 ("No, only my wages") needs a corrected answer from the client.
2. **Wattle Bank, $37.47 gap.** The cause is unknown. The statement covers one account for the full year, so a second Wattle account is one possibility. Bonus interest or a reporting error are others. I have not assumed any of them.
3. **Banksia Mutual, $96.40.** There is no statement, so the amount, ownership and account are unconfirmed. If the account is joint, only the client's share is assessable.
4. **Possible further accounts.** Two accounts were missed, so the client should confirm there are no others.

### Effect on the result

| Interest basis | Label L | Taxable income | Total tax | Refund |
|---|---:|---:|---:|---:|
| **A. Pre-fill, both banks (used in draft)** | **$415** | **$68,915** | **$12,840.80** | **$59.20** |
| B. Wattle statement + Banksia pre-fill | $377 | $68,877 | $12,828.64 | $71.36 |
| C. Wattle statement only | $281 | $68,781 | $12,797.92 | $102.08 |
| D. Client's answer, no interest (contradicted) | $0 | $68,500 | $12,708.00 | $192.00 |

Each extra $1 of interest costs 32 cents. Total interest above $600 would turn the refund into tax payable.

## 3. Draft return items

| Item | Amount | Source | Status |
|---|---:|---|---|
| 1 Salary or wages: gross, Kookaburra Print Pty Ltd | $68,500 | Income statement, "Tax ready" | Supported |
| 1 Tax withheld | $12,900.00 | Income statement | Supported |
| 10 Gross interest (L) | $415 | ATO pre-fill: $318.77 + $96.40, cents dropped from the total | **Provisional** |
| 10 TFN amounts withheld (M) | $0.00 | ATO pre-fill; Wattle statement agrees | Banksia unconfirmed |
| Allowances, lump sums, reportable fringe benefits, reportable super | $0 | Income statement | Supported |
| Deductions | $0 | Your determination; client answer 8 agrees | Settled |
| M1 Medicare levy reduction or exemption | None | Client answer 9; income above the low-income threshold | Confirm |
| M2 Medicare levy surcharge | $0 | No hospital cover, but income is below the $101,000 single threshold | Supported |
| Private health insurance rebate adjustment | None | Your determination; client answer 6 agrees | Settled |
| HELP or other study loan | None | Client answer 5 | Client's answer only |
| Spouse and dependants | None | Client answer 7 | Client's answer only |

## 4. Tax calculation (provisional, basis A)

| Step | Working | Amount |
|---|---|---:|
| Taxable income | $68,500 + $415 − $0 | $68,915 |
| Tax: $18,201 to $45,000 | $26,800 × 16% | $4,288.00 |
| Tax: above $45,000 | $23,915 × 30% | $7,174.50 |
| **Tax on taxable income** | | **$11,462.50** |
| Low income tax offset | Nil: income is above $66,667 | $0.00 |
| Medicare levy | $68,915 × 2% | $1,378.30 |
| Medicare levy surcharge | Below $101,000 | $0.00 |
| **Total tax** | | **$12,840.80** |
| Less tax withheld | | −$12,900.00 |
| **Estimated refund** | | **$59.20** |

## 5. Basis and limits

**Your determinations, applied as given:** resident for the full year; full tax-free threshold; no deductions; no private health insurance rebate adjustment.

**Rates:** all from the practice file `practice-rates/2025-26.json`, marked `AGENT_VERIFIED` on 2026-12-24. The file also describes itself as a fictional test fixture "not [signed off] by a real tax agent". That suits this demo, but do not use it for a real client. I did not check the rates against the ATO website.

**Not covered by the documents:**
- Whether the pre-fill is current: the extract has no date.
- Identity details, TFN, address, occupation code and refund bank account.
- Any debts or credits already on the client's ATO account, which could change what is actually paid.

## 6. Questions

**For the client**
1. Do you hold, or did you hold, a Banksia Mutual account in 2025-26? Is it in your name only? Please send the annual interest summary.
2. Did you have any other Wattle Bank account, or receive bonus interest? Your statement shows $281.30, but Wattle reported $318.77 to the ATO.
3. Did you have any other bank accounts, dividends, government payments, crypto or other income?
4. Please correct your answer to questionnaire question 2.

**For you**
1. Which interest figure should be used once the client replies? If the Wattle gap is a reporting error, the client should ask Wattle to correct it, and the file should keep the evidence for departing from the pre-fill.
2. Do you accept full-year Medicare entitlement? It rests only on the client's answer and was not among your determinations.

## 7. Before lodging

- [ ] Wattle Bank difference explained and evidenced
- [ ] Banksia Mutual statement received and ownership confirmed
- [ ] Client's corrected income answer on file
- [ ] Pre-fill refreshed and compared again
- [ ] Calculation rerun with the final interest figure
- [ ] Medicare entitlement confirmed
- [ ] Tax agent review and sign-off
- [ ] Client's signed declaration obtained

## Appendix: draft message to client (not sent)

> Hi,
>
> We're preparing your 2025-26 tax return and need to check your bank interest. You told us you had no income apart from wages, but the ATO's records show interest of $318.77 from Wattle Bank and $96.40 from Banksia Mutual.
>
> Could you please:
> 1. Send the 2025-26 interest summary for your Banksia Mutual account, and tell us if anyone else owns it with you.
> 2. Check whether you had another Wattle Bank account or received bonus interest. The statement you sent shows $281.30, which is $37.47 less than the ATO's figure.
> 3. Tell us about any other accounts or income in the year, even small amounts.
>
> We'll finalise the return once we have your reply.
