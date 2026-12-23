# Review pack: DEMO-2025-004, individual return 2024-25

**Status: DRAFT, ready for registered tax agent review. Not lodged.**
Fictional demo data. Source files were read only.

## 1. Result

| | Amount |
|---|---:|
| Taxable income | $111,000.00 |
| Total tax, Medicare levy and surcharge | $27,695.50 |
| Less tax withheld | $27,000.00 |
| **Estimated amount payable by client** | **$695.50** |

**Main point for review:** the Medicare levy surcharge applies at **1.25% (tier 2)**, not 1%. The $6,000 of reportable employer super is not taxable, but it counts towards the income that sets the tier. It lifts that income from $111,000 to $117,000, past the $113,000 tier 2 threshold.

## 2. Your determinations and confirmations (used as given)

- Australian resident for tax purposes for the full year.
- Full tax-free threshold.
- No deductions.
- Private health insurance rebate on the extras policy: no adjustment in this return.

## 3. Income and withholding

| Item | Amount | Source | Treatment |
|---|---:|---|---|
| Gross salary, Harbourview Logistics Pty Ltd | $111,000.00 | Income statement, "Tax ready" | Assessable |
| Tax withheld | $27,000.00 | Income statement | Credit |
| Reportable employer super contributions | $6,000.00 | Income statement | Not taxable; counts for the surcharge tier |
| Reportable fringe benefits | $0.00 | Income statement | Nil |
| Allowances, lump sums, termination payments | $0.00 | Income statement | Nil |
| Superannuation guarantee | $12,765.00 | Income statement, information only | Not taxable and not reportable super; excluded from every calculation |
| Other income | $0.00 | Questionnaire Q1, Q2 | Client states none |
| Deductions | $0.00 | Your confirmation; questionnaire Q8 | Nil |

## 4. Workings

Rates are from `practice-rates/2024-25.json`. Reproducible with `calc.py`.

| Step | Working | Amount |
|---|---|---:|
| Taxable income | 111,000 - 0 | $111,000.00 |
| Tax, $18,200 to $45,000 | 26,800 x 16% | $4,288.00 |
| Tax, $45,000 to $111,000 | 66,000 x 30% | $19,800.00 |
| **Gross tax** | | **$24,088.00** |
| Low income tax offset | Income is above the $66,667 cut-out | $0.00 |
| Medicare levy | 111,000 x 2% | $2,220.00 |
| Medicare levy surcharge | 111,000 x 1.25% x 365/365 (section 5) | $1,387.50 |
| **Total** | | **$27,695.50** |
| Less tax withheld | | -$27,000.00 |
| **Payable** | | **$695.50** |

## 5. Medicare levy and surcharge

**Levy.** The client held a Medicare card and was entitled to Medicare all year (Q9), so no exemption is indicated. Being a permanent resident rather than a citizen (Q3) does not by itself change the levy. Income is well above the low-income threshold, so there is no reduction.

**Surcharge: is the client liable?** Yes, for all 365 days. The client had extras-only cover and no hospital cover at any time (Q6). Extras cover does not prevent the surcharge.

**Which tier?** Single, no dependants (Q7).

| Income for surcharge purposes | Amount |
|---|---:|
| Taxable income | $111,000 |
| Reportable fringe benefits | $0 |
| Reportable super contributions | $6,000 |
| Net investment losses and family trust distributions (Q10) | $0 |
| **Total** | **$117,000** |

| Tier (single) | Rate | |
|---|---:|---|
| Over $97,000 to $113,000 | 1% | |
| **Over $113,000 to $151,000** | **1.25%** | **Applies** |
| Over $151,000 | 1.5% | |

**What is the rate charged on?** Taxable income plus reportable fringe benefits: $111,000. The $6,000 sets the tier but is not itself charged.

**Sensitivity.** If the $6,000 turned out not to be reportable super, tier 1 would apply: surcharge $1,110.00, payable $418.00. The classification is worth $277.50.

## 6. Return entries to check

Described by topic; confirm label codes in your software.

| Section | Entry |
|---|---|
| Salary or wages | Gross $111,000; tax withheld $27,000 |
| Income tests: reportable fringe benefits | $0 |
| Income tests: reportable employer super contributions | $6,000 |
| Income tests: investment losses | $0 |
| Medicare levy reduction or exemption | None |
| Medicare levy surcharge: covered by hospital cover for the whole year | No |
| Medicare levy surcharge: days NOT liable | 0 |
| Spouse; dependent children | None; 0 |
| Study or training loan | None |

## 7. Checks

| Check | Result |
|---|---|
| Income statement is finalised ("Tax ready") and covers the full year | Pass |
| Super guarantee equals 11.5% of gross ($12,765.00) | Pass; supports the $6,000 being separate from guarantee contributions |
| Rates file is for 2024-25 and marked AGENT_VERIFIED | Pass, with the caveat below |
| Independent check of rates against ato.gov.au | **Not done.** The two ATO pages tried returned HTTP 403 |

## 8. For you to resolve or confirm

1. **Rates file.** You describe it as signed off, but its own note says it is a fictional test fixture "not by a real tax agent". Some sources in it link only to the ATO home page. This is fine for a demo; do not use it for a real return without verification.
2. **The $6,000 reportable super.** Confirm it with the client or payer (for example, a salary sacrifice arrangement), because it decides the surcharge tier. No supporting document is in the folder.
3. **Hospital cover.** The only evidence is the client's answer; no insurer statement is in the folder. Any days of appropriate hospital cover would reduce the surcharge.
4. **Client statements without documents.** No other income, no spouse or dependants, and full-year Medicare entitlement rest on the questionnaire. Check them against pre-fill.
5. **Lodgment timing.** Check the due date under your lodgment program; late lodgment penalties or interest are not included.

## 9. Point to raise with the client

The bill arises mainly because the surcharge is $1,387.50. The client may want to know that extras cover does not avoid it. Whether to take out hospital cover is their decision; this pack does not recommend a product.
