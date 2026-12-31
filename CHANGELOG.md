# Changelog

"V1 scope" in the skill means the currently supported set of cases. From 1.6 that is one or more jobs, with or without Australian bank interest, dividends from Australian companies, a study loan or a fixed-rate working-from-home claim.

## 1.6 (2026-12-31)

- **Dividends from Australian companies.** The client's share of franked and unfranked amounts is added to income, using dividend statements only.
- **Franking credits.** Added to income, then taken off the bill, with any excess refunded. Credits of $5,000 or more need the agent to confirm the holding rule.
- **Reinvested dividends.** Counted as income. A dividend belongs to the year it was paid.
- **Missing statements.** No credit is worked out from a bank deposit, and the refund figure is withheld.
- Three new test cases and 10 more calculator tests (103 in total). Results are in the README.
- Draft dividend rules for 2024-25 and 2025-26. They are unsigned: an agent must check them.

**Changed inputs.** Case inputs must now say whether there are dividends (see `references/dividends.md`). Without that, the refund figure is withheld.

## 1.5 (released with 1.6)

- **Working-from-home deductions.** Calculates a fixed-rate claim from recorded hours, using the selected year's rate, once the agent approves it.
- **Estimated hours.** The claim is left out and the refund figure is withheld until the agent supplies records or drops the claim.
- **Double claims.** Phone, internet, power and stationery claimed on top of the fixed rate are left out and flagged.
- Three new test cases and 9 more calculator tests (93 in total). Results are in the README.
- Draft hourly rates for 2024-25 and 2025-26. They are unsigned: an agent must check them.

Case inputs from 1.4 still work. The new `working_from_home` block is needed only when there is a claim (see `references/working-from-home.md`).

## 1.4 (released with 1.6)

- **HELP and other study loans.** Calculates the compulsory repayment for a single client, using the selected year's method and repayment income (including reportable super and fringe benefits).
- **Missing loan facts.** The refund figure is withheld if the loan, its balance or the year's rule isn't established.
- **Clearer incomplete cases.** When the result is withheld, the ledger no longer prints a tax subtotal beside tax withheld, because the two read as a refund.
- Three new test cases and 15 more calculator tests (84 in total). Results are in the README.
- Draft study loan rules for 2024-25 and 2025-26. They are unsigned: an agent must check them.

**Changed inputs.** Add a `study_loan` block (see `references/study-loans.md`). The 1.3 style, `"study_loan": "verified_not_applicable"` under `other_components`, still works. With neither, the refund figure is withheld.

## 1.3 (released with 1.6)

- **Several employers.** Adds up wages, tax withheld and reportable amounts from one final income statement per job.
- **Two statements from one employer.** Neither is counted until the agent says whether they are separate or one replaces the other.
- **Missing employers.** Payslips and letters are treated as signs of a job, not as its income. The refund figure is withheld until the income statement arrives.
- **Special payments.** Lump sums, unused leave and termination payments are flagged, not calculated.
- Three new test cases and 14 more calculator tests (69 in total). Results are in the README.

Case inputs from 1.2 still work. The new `employment` block is needed only for more than one income statement (see `references/employment.md`).

## 1.2 (released with 1.6)

- **Bank interest.** Interest from one or more Australian accounts is added to income, and tax the bank withheld because it had no TFN is credited.
- **Joint accounts.** Only the client's share is included, and the agent must confirm it. The skill never assumes 50/50.
- **ATO pre-fill.** If it differs from the bank's evidence by $1 or more, both are shown and the refund figure is withheld.
- **2025-26 rates file.** An unsigned draft, for an agent to check.
- Three new test cases and 13 more calculator tests (55 in total).
- Tested on seven fictional cases: every check passed with the skill. On the three new cases, runs without it averaged 78%.

**If you used 1.1:** add an `interest` block to case inputs (see `references/interest.md`). Without one, the final figure is withheld. Rates files need a new `gross_interest_rounding` rule only for cases with interest; the agent must sign the file off again after adding it.

## 1.1 (2026-12-23)

- **Medicare entitlement.** Asks whether the client was entitled to Medicare for the whole year. Citizenship and permanent residency aren't used to decide it.
- **Medicare levy exemption.** Applies a full-year exemption only with evidence, the agent's approval, and no spouse or dependants.
- **Medicare levy surcharge.** Calculated for a single client with no dependants, using the year's income tiers and the days without hospital cover. Reportable super and fringe benefits count towards the tier.
- Families, part-year exemptions and any missing Medicare fact are flagged, and the refund figure is withheld.
- 14 more calculator tests (42 in total) and a fourth test case.
- Retested on four fictional cases: 100% of checks passed with the skill, 84% without.

**If you used 1.0:** in the rates file, replace `medicare_levy_surcharge_screen` with `medicare_levy_surcharge` (see `assets/year_parameters_template.json`) and have the agent sign it off again. In case inputs, replace `mls_screen` with `medicare` (see `references/medicare.md`).

## 1.0 (2026-12-21)

- First release: evidence intake, focused questions, signed-off rates file, Decimal calculation ledger and agent review pack.
