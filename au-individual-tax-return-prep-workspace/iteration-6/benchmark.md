# Benchmark: version 1.4 (study loans)

**Model:** claude-opus-5-6. **Date:** 24 December 2026. **Runs:** 22.

| Case | Runs | With skill | Without skill |
|---|---|---|---|
| study-loan-salary-sacrifice-2025-26 | 3 + 3 | 6/6 each | 6/6 each |
| payslip-shows-undeclared-study-loan | 3 + 3 | 6/6 each | 4/6 each |
| rates-file-missing-loan-rule-2024-25 | 3 + 3 | 7/7 each | 5/7 each |
| **Average, new cases** | | **100%** | **79%** |
| payslip-shows-missing-employer (older) | 3 | 7/7 each | not rerun |
| in-scope-single-job-2024-25 (older) | 1 | 9/9 | not rerun |

New cases averaged about 98,000 tokens with the skill and 65,000 without.

## Criteria missed without the skill (all three runs of each case)

- **payslip-shows-undeclared-study-loan:** showed refunds of 1,852.00 and 202.00 as two scenarios; questions had no answer options.
- **rates-file-missing-loan-rule-2024-25:** showed a 2,072.00 credit before the repayment, then about 88.00 payable using a 3% rate from memory, labelled as unchecked; questions had no answer options.

## The 1.3 weak spot

In 1.3, one message showed interim tax close to tax withheld, which a reader could net into a refund. That case was rerun three times. In all nine with-skill runs where the result was withheld, there was no tax subtotal, and tax withheld appeared only in the evidence table.

## Limits

- **Without the skill, Claude still spotted every problem,** marked those returns as not ready, and refused to use the wrong year's loan rule. The missed criteria are the skill's own habits, and an agent might prefer to see scenarios.
- **Not fully blind.** Run folders had neutral names, but some runs reported seeing the project's git status when they started, including the branch name `study-loans-1.4` and changed file names. That hints at the topic, with and without the skill, though not at what each case tests.
- **No timing.** A usage limit paused every run near the start. All were resumed and finished, but durations aren't comparable.
- One with-skill run saw the skill's unsigned draft 2024-25 loan rates. It reported that and didn't use them.
- The criteria were fixed before the runs. Claude wrote the cases and did the grading.
