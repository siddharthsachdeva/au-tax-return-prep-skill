# Agent review pack: DEMO-2025-004

## 1. Header
- **Income year:** 2024-25 (1 July 2024 to 30 June 2025; finished, so not a projection)
- **Status: PARTIAL DRAFT.** Tax, Medicare levy and surcharge are calculated. One item is open: the private health insurance rebate on the client's extras policy. The final refund/payable figure is withheld until it is settled.
- **Write mode:** READ_ONLY. Client files were not changed.
- **Folder:** local export of the upload folder, because no Google Drive connector was available. Drive permissions, file IDs and version history were not verified.
- **Data:** fictional demo case, confirmed by the agent.

| Result so far | Amount |
|---|---|
| Tax + Medicare levy + surcharge | $27,695.50 |
| PAYG withheld | $27,000.00 |
| Final refund/payable | **Withheld** (rebate open) |

If the rebate adjustment turns out to be nil, the result would be **$695.50 payable**. This is a scenario, not the final figure.

## 2. Confirmed facts and scope check

| Condition | Position | Source |
|---|---|---|
| One employer | Yes | Client answer Q1; one income statement |
| No other income | None, including 0% bank interest | Client answers Q2, Q10 |
| Full-year tax resident | Yes | Agent determination |
| Full tax-free threshold | Yes | Agent determination |
| Adult | Age 34 at 30 June 2025 | Client answer Q4 |
| Deductions | None | Agent confirmation; client answer Q8 |
| Medicare entitlement | Whole year, no exemption claimed | Client answer Q9 |
| Spouse/dependants | None | Client answer Q7 |
| Hospital cover | None all year (extras-only) | Client answer Q6 |
| Study/training loan | None, never had one | Client answer Q5 |

The client also mentioned being a permanent resident. That was not used to decide tax residency or Medicare.

The case is within version-one scope.

## 3. Evidence table

Files: `02_Employment_Income/income_statement_2024-25.md` (IS) and `01_Client_Answers/questionnaire.md` (Q). `04_Health_and_Other_Checks/README.md` holds no documents. No `03_Deductions` folder was supplied.

| Item | Amount | Reference | Fact status | Agent approval of tax treatment |
|---|---|---|---|---|
| Gross salary/wages | $111,000.00 | IS, "Gross payments" row; marked "Tax ready" | Sighted | Pending review |
| Tax withheld | $27,000.00 | IS, "Total tax withheld" row | Sighted | Pending review |
| Reportable employer super contributions | $6,000.00 | IS, row of that name | Sighted | Pending review. Not taxable income; used for the surcharge tier only |
| Reportable fringe benefits | $0.00 | IS, row of that name | Sighted | Pending review |
| Allowances, lump sums, ETPs | $0.00 each | IS, separate rows | Sighted | Pending review |
| Superannuation guarantee | $12,765.00 | IS, "info only" row | Sighted | Not used in any calculation |
| Deductions | None | Task instruction; Q8 | Agent-reported | Confirmed none |
| Days without hospital cover | 365 | Q6 | Client answer only; no insurer statement | Pending review |
| Investment losses, family trust amounts | None | Q10 | Client answer | Pending review |
| Private health rebate received as reduced premiums | Not known | No document | **Missing** | Pending |

## 4. Calculation ledger and sources

| # | Line | Formula | Result | Rounding | Source |
|---|---|---|---|---|---|
| 1 | Gross salary/wages | As stated | $111,000.00 | As stated | IS |
| 2 | Less: deductions | None | $0.00 | None | Agent |
| 3 | **Taxable income** | 111,000 − 0 | **$111,000.00** | Whole dollars, cents dropped | R1 |
| 4 | Income tax | 0.16 × (45,000 − 18,200) + 0.30 × (111,000 − 45,000) | $24,088.00 | Nearest cent | R2 |
| 5 | Less: low income tax offset | Fully phased out at this income | $0.00 | Nearest cent | R3 |
| 6 | Medicare levy | Lower of 0.02 × 111,000 and 0.10 × (111,000 − 27,222) | $2,220.00 | Nearest cent | R4 |
| 6a | Medicare levy surcharge | 0.0125 × 111,000 × 365/365 | $1,387.50 | Nearest cent | R5 |
| 7a | Study/training loan | Verified not applicable | - | - | Q5 |
| 7b | Private health insurance rebate | **Unresolved** | - | - | Section 5 |
| | **Subtotal of calculated lines** | 24,088.00 + 2,220.00 + 1,387.50 | **$27,695.50** | | |
| 8 | Total estimated liability | Withheld: 7b open | - | | |
| 9 | PAYG withheld | As stated | $27,000.00 | As stated | IS |
| 10 | Refund/payable | Withheld: 7b open | - | | |

### How the surcharge tier was set
- **Income for surcharge purposes:** taxable income 111,000 + reportable fringe benefits 0 + reportable super 6,000 = **$117,000**.
- **Tier:** $117,000 is above $113,000 and not above $151,000, so the rate is **1.25%**. Salary alone ($111,000) would have pointed to the 1% tier.
- **Charged on:** taxable income + reportable fringe benefits = **$111,000**. The $6,000 of super sets the tier but is not itself charged.

### Rules

| Ref | Rule | Value | ATO page title | URL | Section | Accessed (per file) |
|---|---|---|---|---|---|---|
| R1 | Taxable income rounding | Drop cents | ATO guidance on rounding taxable income (cents ignored) | https://www.ato.gov.au/ (home page only) | 2024-25 | 2026-12-21 |
| R2 | Resident rates | 0% to 18,200; 16% to 45,000; 30% to 135,000; 37% to 190,000; 45% above | Tax rates – Australian residents | https://www.ato.gov.au/tax-rates-and-codes/tax-rates-australian-residents | Resident tax rates 2024–25 | 2026-12-21 |
| R3 | Low income tax offset | 700 max; reduces 5% over 37,500, then 1.5% over 45,000, to 66,667 | Low income tax offset | https://www.ato.gov.au/ (home page only) | 2024-25 | 2026-12-21 |
| R4 | Medicare levy | 2%; nil to 27,222; 10% shade-in | Medicare levy reduction for low-income earners | https://www.ato.gov.au/ (home page only) | 2024-25 single threshold | 2026-12-21 |
| R5 | Surcharge, single | Over 97,000: 1%; over 113,000: 1.25%; over 151,000: 1.5% | Medicare levy surcharge income, thresholds and rates | https://www.ato.gov.au/individuals-and-families/medicare-and-private-health-insurance/medicare-levy-surcharge/medicare-levy-surcharge-income-thresholds-and-rates | 2024-25, singles | 2026-12-21 |

**Basis for every rule:** agent-supplied: practice rates file, verified by "Demo agent (fictional test fixture)" on 2026-12-21. The file describes itself as a test fixture not signed off by a real tax agent, so don't reuse it for real clients.

**Not independently fetched.** I tried the R2 and R5 pages; both refused the request (HTTP 403).

**Cross-check:** a separately written calculation gave the same tax, levy, surcharge and $27,695.50 subtotal. It uses the same rates file, so it checks the arithmetic, not the rates. No ATO calculator was used.

## 5. Open item and next question

**Private health insurance rebate.** The client held an extras policy all year. My understanding, not verified on an ATO page, is that the rebate can apply to extras-only cover and depends on income. If premiums were reduced by more than the client was entitled to, the excess is added to the tax bill; if they paid full premiums, an offset may be due. There is no insurer statement, and the rates file has no rebate rates.

**Q1. What is the rebate position on the extras policy?** *(It decides whether the final figure can be released.)*

- A. I will supply the insurer's statement or ATO prefill details (identifiers masked) and the rebate rates for 2024-25
- B. I have checked it: no rebate adjustment applies
- C. I have worked out the adjustment and will give the amount
- D. Not sure
- E. Write my own answer: ______

## 6. Return-field mapping
Not included: no official 2024-25 label instructions were available to cite.

## 7. Review note for the agent
Before lodgement, check:
- Your residency and tax-free threshold determinations are documented.
- The income statement still matches ATO prefill, including the $6,000 reportable super, which moves the client up a surcharge tier.
- The insurer's statement confirms extras-only cover and no hospital cover for all 365 days.
- No spouse, dependants, investment losses, trust amounts or other surcharge income.
- No study loan and no other income in ATO prefill.
- The rates marked "home page only" have a specific ATO page behind them.
- Client identity verification under TPB obligations.

> READY FOR AGENT REVIEW is not a lodgement or correctness guarantee. Any estimate is before unverified ATO account adjustments or debt offsets and is not a promise of the eventual payment.
