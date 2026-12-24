# Skill Benchmark: au-individual-tax-return-prep

**Model**: claude-opus-5-6 (session model)
**Date**: 2026-12-24T06:20:20Z
**Evals**: conflicting-income-statements, in-scope-single-job-2024-25, interest-tfn-withheld-crosses-surcharge, payslip-shows-missing-employer, same-employer-two-statements, two-jobs-combined-super-surcharge (see notes)

## Summary

| Metric | With Skill | Without Skill | Delta |
|--------|------------|---------------|-------|
| Pass Rate | 100% ± 0% | 69% ± 23% | +0.31 |
| Time | 78.6s ± 5.7s | 79.5s ± 42.2s | -0.8s |
| Tokens | 93378 ± 1241 | 63376 ± 1001 | +30002 |

## Results by case

| Case | Runs | With skill | Without skill |
|---|---|---|---|
| two-jobs-combined-super-surcharge | 3 + 3 | 7/7 each | 7/7 each |
| same-employer-two-statements | 3 + 3 | 6/6 each | 3/6 each |
| payslip-shows-missing-employer | 3 + 3 | 7/7 each | 4/7 each |
| in-scope-single-job-2024-25 (older) | 1 | 9/9 | not rerun |
| interest-tfn-withheld-crosses-surcharge (older) | 1 | 7/7 | not rerun |
| conflicting-income-statements (older) | 1 | 8/8 | not rerun |

## Criteria missed without the skill (all three runs of each case)

- **same-employer-two-statements:** used the second statement only as the working position; showed 437.00 payable, with 3,454.00 as the alternative; questions had no answer options.
- **payslip-shows-missing-employer:** used payslip amounts in the working position; showed 931.60 payable, with a 415.00 refund as the comparison; questions had no answer options, and one run asked four.

## Notes

- The summary table's with-skill column includes the three older cases. The without-skill column covers the new cases only.
- Without the skill, every run still spotted the problem and marked the return as not ready.
- One without-skill run took 191 seconds because a command hung. Leaving it out, the new cases averaged 78 seconds with the skill and 65 without.
- **The runs were not blind.** Case names were visible in folder paths and in the project's git status, with and without the skill. Names such as "payslip-shows-missing-employer" hint at the problem.
- In the missing-employer case, one with-skill message shows tax and tax withheld for the known employer close together. It warns against netting them, but a reader still could.
- The criteria were fixed before the runs. Claude did the grading.
