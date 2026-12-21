The draft workings and review pack for **DEMO-2025-001 (2024-25)** are in `review_pack.md`. Status: **PARTIAL DRAFT**. I've kept everything read-only and haven't modified the upload folder.

**What's done**
- **Scope:** the case is within version one: one employer, no other income reported, and your full-year residency and tax-free threshold determinations. The client is an adult (34).
- **Income:** gross salary and wages are **$62,000.00** and PAYG withheld is **$10,500.00**. The income statement is marked "Tax ready" for 1 Jul 2024 to 30 Jun 2025. Super guarantee of $7,130 is kept separate and not added to income. Allowances, RFBA, RESC, lump sums and ETPs are all $0.
- **Deductions:** union fees of **$480.00**, receipt sighted and approved by you. No other deductions.
- **Taxable income:** **$61,520.00**, calculated with decimal arithmetic.

**What's blocked**
- **ATO rules:** every approved ATO page (and the TPB page) returned HTTP 403 to my fetch tool, so I couldn't verify any 2024-25 rate, LITO rule, Medicare levy threshold, MLS threshold or rounding rule.
- **Calculation:** I didn't use remembered rates. Income tax, LITO, Medicare levy and the refund estimate are withheld. The ledger script stopped as designed because it had no verified parameters.
- **MLS:** whether the surcharge applies is still open. The client had no private hospital cover, so it turns on the threshold I couldn't check.

**Environment notes**
- No Google Drive connector is available here, so I worked from your local export.
- Folder permissions and ancestry weren't verified.

**Two questions for you**

1. **How should I get the verified 2024-25 rules?** This unblocks the tax, LITO, Medicare and refund lines.
   A. Paste ATO extracts (resident rates, LITO, Medicare levy low-income thresholds, MLS thresholds), each with its URL, income year and access date
   B. Enable access to www.ato.gov.au and I'll re-run
   C. Leave it blocked for now
   D. Not sure
   E. Write my own answer

2. **Can you confirm the client has no study or training loan for 2024-25?** The client says they never had one, but a debt would add a compulsory repayment.
   A. Confirmed: no loan
   B. The client has a loan
   C. Not sure
   D. Write my own answer

Once I have these, I'll fill the parameters file, run the ledger and update the pack. If everything resolves, the status should move to READY FOR AGENT REVIEW.

Files are in `outputs/`:
- `review_pack.md`
- `case_inputs.json`
- `year_params_2024-25_PENDING.json`
- `transcript.md`

This is a draft for your professional review. It isn't a lodgement or correctness guarantee.
