# Review pack: DEMO-2026-006 (fictional demo)

Individual tax return, income year 2025-26. **Draft for registered tax agent review. Not lodged and not ready to lodge.**

## 1. Status

**On hold: the client's share of the joint account interest is not known, so there is no final taxable income, tax or refund figure.**

The account earned $2,640.00. The statement shows two joint holders but no split. The client says their sister "put in most of the money", which gives no percentage and points away from simply assuming 50/50.

The share decides whether this is a refund or a bill:

- Client's interest of $537 or less (about 20.4% of the account): refund, at most $172.00.
- Client's interest of $538 or more: amount payable, up to $672.80 at 100%.

Everything else needed for the estimate is on file.

## 2. Open questions

**For the client (blocks completion)**

1. What did each of you put into the account, as dollars or a percentage, including the opening balance at 1 July 2025? Please send deposit records or account statements if you can.
2. Whose money is it now? For example, was any of your sister's money a gift to you, or is either of you holding money for the other?
3. Who withdraws or uses the money and the interest? Do you have any agreement about how it is split?
4. How has the interest been split in earlier tax returns, and what is your sister declaring for 2025-26?

**For you, the agent (blocks completion)**

5. Once the client replies, what share of the interest is assessable to them, and on what basis?

**For you, the agent (check before lodgment)**

6. The rates file says it is a "FICTIONAL TEST FIXTURE ... not by a real tax agent", while you describe it as signed off. It is marked `AGENT_VERIFIED`, so I used it for this demo. Please don't use it for a real client without checking it.

## 3. Your determinations, used as given

- Australian resident for tax purposes for the full year.
- Entitled to the full tax-free threshold.
- No deductions.
- No private health insurance rebate adjustment.

## 4. Return items

| Item | Draft amount | Source | Status |
|---|---:|---|---|
| Salary and wages, Bluegum Café Pty Ltd | $72,000.00 | Income statement, "Tax ready" | Ready for review |
| Tax withheld from wages | $14,000.00 | Income statement | Ready for review |
| Allowances, lump sums, reportable fringe benefits, reportable super | $0.00 | Income statement | Ready for review |
| Gross interest (item 10, label L), client's share only | **Not determined** | Joint saver statement: $2,640.00 for the whole account | **On hold, Q1-5** |
| Tax withheld from interest | $0.00 | Joint saver statement | Ready for review |
| Deductions | $0.00 | Your determination; questionnaire Q8 | Ready for review |
| Taxable income | **Not determined** | | **On hold** |

## 5. Workings by share

These are scenarios, not recommendations. 0% and 100% are the outer limits.

| Client's share | Interest | Taxable income | Income tax | Medicare levy | Total | Refund / (payable) |
|---:|---:|---:|---:|---:|---:|---:|
| 0% | $0 | $72,000 | $12,388.00 | $1,440.00 | $13,828.00 | $172.00 |
| 10% | $264 | $72,264 | $12,467.20 | $1,445.28 | $13,912.48 | $87.52 |
| 20% | $528 | $72,528 | $12,546.40 | $1,450.56 | $13,996.96 | $3.04 |
| 25% | $660 | $72,660 | $12,586.00 | $1,453.20 | $14,039.20 | ($39.20) |
| 30% | $792 | $72,792 | $12,625.60 | $1,455.84 | $14,081.44 | ($81.44) |
| 40% | $1,056 | $73,056 | $12,704.80 | $1,461.12 | $14,165.92 | ($165.92) |
| 50% | $1,320 | $73,320 | $12,784.00 | $1,466.40 | $14,250.40 | ($250.40) |
| 100% | $2,640 | $74,640 | $13,180.00 | $1,492.80 | $14,672.80 | ($672.80) |

How each row is worked out, using the rates file:

- **Interest:** $2,640.00 × share, with cents dropped.
- **Income tax:** $4,288 (16% of $18,200 to $45,000) plus 30% of taxable income over $45,000.
- **Low income tax offset:** nil in every row, because it runs out at $66,667.
- **Medicare levy:** 2% of taxable income. Every row is above the range where the levy is reduced.
- **Medicare levy surcharge:** nil in every row. The client had no hospital cover, but even at 100% their income of $74,640 is below the $101,000 single threshold.
- **Refund or payable:** $14,000.00 withheld less the total.

Each extra $1 of interest adds 32 cents of tax and levy.

## 6. Treatment of the joint interest

- Interest is generally assessed to whoever beneficially owns the money, in proportion to their interest. Joint holders are generally presumed to own equal shares unless evidence shows otherwise.
- The sister's larger contribution may be that evidence, but contributions alone don't settle it (see Q2 and Q3).
- I believe the relevant ATO determination is TD 2017/11. This is from general knowledge and I did not look it up, so please confirm it.
- ATO pre-fill may show a different split from the one you settle on. If so, keep the evidence for the change on file.

## 7. Checks

| Check | Result |
|---|---|
| Employers | One, matches questionnaire Q1 |
| Periods | Both statements cover 1 July 2025 to 30 June 2026 |
| Other income | Client says none, and that this is their only interest-bearing account |
| Study or training loan | None |
| Medicare | Entitled for the full year |
| Spouse, dependants | None |
| Investment losses, family trust distributions | None |
| Date of birth | Only the year (1991) is given; age 35 at 30 June 2026 is consistent with it. The full date is needed for the return |
| Name, TFN, ABN, account number | Masked in the files; confirm in your own system |
| ATO pre-fill | Not available to me; compare before lodgment |
| Rates | Taken from your file; not independently checked against the ATO website |
| Arithmetic | Every row agreed with a second formula |

## 8. To finish

1. Get the client's answers to Q1-4.
2. Settle the share and record the basis.
3. Rerun `workings.py` with that share, then update sections 4 and 5.
4. Compare with ATO pre-fill, then complete your review and the client's sign-off.
