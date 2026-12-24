# Review pack: DEMO-2026-005, individual return 2025-26

**DRAFT for registered tax agent review. Not lodged, and not advice to the client.** Fictional demo case.

## 1. Result

**Estimated amount payable: $1,195.53**

| | |
|---|---:|
| Taxable income | $101,541 |
| Tax, Medicare levy and surcharge | $24,296.53 |
| Less tax already withheld | $23,101.00 |
| **Payable** | **$1,195.53** |

Three points decide this result:

1. **The Medicare levy surcharge applies.** Interest takes income from $99,800 to $101,541, which is $541 over the $101,000 single threshold. The client had no hospital cover, so 1% applies to the whole $101,541: **$1,015.41**.
2. **The term deposit interest is $428.90, not the $227.90 credited.** The bank deducted $201.00 before paying because it held no TFN. The gross goes in as income and the $201.00 is claimed as a credit.
3. **Without the interest, the client would have had a $176.00 refund.** Expect a question about the $1,371.53 swing. The surcharge is most of it.

## 2. Before you sign off

| # | Item | Why it matters |
|---|---|---|
| 1 | **Rates file sign-off.** You described the file as signed off by the practice. Its own text says "FICTIONAL TEST FIXTURE: signed off for skill testing only, not by a real tax agent". | Fine for this demo. Do not use it for a real return. I used its figures as supplied and did not check them against the ATO website. The source link for taxable income rounding is only the ATO home page. |
| 2 | **Compare with ATO pre-fill when available**: wages, both interest amounts and the $201.00 credit. | Not supplied. The figures rest on the client's documents only. |
| 3 | **Reconfirm there are no deductions.** You have determined nil and the client answered "None" for work-related expenses, so nil is used. | Income is only $541 over the surcharge threshold. If deductions brought taxable income to $101,000 or less, the surcharge would go. At exactly $101,000 the estimate falls to $7.00 payable. Only genuine, substantiated deductions count. |
| 4 | **PAYG instalments:** confirm none were paid. | The questionnaire does not ask. None are included. |
| 5 | **Identity details:** name, TFN and full date of birth. | Masked or incomplete in the files. Needed for lodgment, but not for this calculation. |

## 3. Return entries

| Return item | Entry | Source |
|---|---:|---|
| Residency / tax-free threshold | Resident, full year / full threshold | Your determination |
| 1 Salary or wages: gross | $99,800 | Income statement ("Tax ready") |
| 1 Tax withheld | $22,900.00 | Income statement |
| 10 Gross interest, label L | **$1,741** | Section 4 |
| 10 TFN amounts withheld from gross interest, label M | **$201.00** | Term deposit statement |
| Deductions | $0 | Your determination; questionnaire Q8 |
| **Taxable income** | **$101,541** | $99,800 + $1,741 |
| M1 Medicare levy reduction or exemption | None | Questionnaire Q9 |
| M2 Medicare levy surcharge | Not covered for the whole period; **0** days not liable | Questionnaire Q6 and Q7 |
| Private health insurance policy details | None | Questionnaire Q6 |
| Income tests: reportable fringe benefits, reportable employer super | $0, $0 | Income statement |
| Income tests: investment losses | $0 | Questionnaire Q10 |
| Income tests: dependent children | 0 | Questionnaire Q7 |
| Spouse | None | Questionnaire Q7 |
| Study or training loan | None | Questionnaire Q5 |

## 4. Interest

| Account | Received | Tax withheld | Gross |
|---|---:|---:|---:|
| Wattle Bank online saver | $1,312.45 | $0.00 | $1,312.45 |
| Banksia Mutual term deposit (credited 15/12/2025) | $227.90 | $201.00 | $428.90 |
| **Total** | **$1,540.35** | **$201.00** | **$1,741.35** |

- Cents are dropped once, on the total: **$1,741**.
- **Reasonableness check:** 47% of $428 is $201.16, which matches the $201 withheld. This supports reading $227.90 as the after-tax amount. The 47% no-TFN rate is my general knowledge, not from your rates file.
- 100% of each account is included, because both are in the client's sole name. You confirmed these are the only accounts and that none of the tax withheld has been refunded.

## 5. Tax calculation

| Step | Working | Amount |
|---|---|---:|
| Tax to $45,000 | ($45,000 − $18,200) × 16% | $4,288.00 |
| Tax above $45,000 | ($101,541 − $45,000) × 30% | $16,962.30 |
| **Income tax** | | **$21,250.30** |
| Low income tax offset | Income is above the $66,667 cut-out | $0.00 |
| Medicare levy | $101,541 × 2% | $2,030.82 |
| Medicare levy surcharge | $101,541 × 1%, full year | $1,015.41 |
| **Total** | | **$24,296.53** |
| Less PAYG withheld from wages | | −$22,900.00 |
| Less TFN amounts withheld from interest | | −$201.00 |
| **Payable** | | **$1,195.53** |

**Surcharge test**

- Income for surcharge purposes is $101,541: taxable income plus nil reportable fringe benefits, nil reportable super and nil investment losses.
- That is above $101,000 and not above $118,000, so the rate is 1%.
- The client was single with no dependants and had no hospital cover on any day, so all 365 days count.

## 6. How the result changes

| Scenario | Taxable income | Surcharge | Result |
|---|---:|---:|---:|
| **This draft** | **$101,541** | **$1,015.41** | **$1,195.53 payable** |
| No interest (comparison only) | $99,800 | $0.00 | $176.00 refund |
| Term deposit entered at $227.90 with no credit (**incorrect**) | $101,340 | $1,013.40 | $1,330.20 payable |
| Taxable income of exactly $101,000 | $101,000 | $0.00 | $7.00 payable |

## 7. To raise with the client

- Giving Banksia Mutual their TFN should stop tax being withheld from future interest.
- Hospital cover taken out now cannot remove the 2025-26 surcharge. It could matter for later years if income stays above the threshold.

## 8. Scope

- Prepared from the four client files and the rates file. Source files were not changed.
- `calc.py` reproduces the figures; its results are in `calc_output.txt`.
- This is an estimate. The ATO notice of assessment is final.

**Agent review:** ☐ Section 2 cleared  ☐ Entries agreed to source  ☐ Approved

Name / date: ______________________
