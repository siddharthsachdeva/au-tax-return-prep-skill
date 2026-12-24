# Benchmark: version 1.5 (working from home)

**Model:** claude-opus-5-6. **Date:** 24 December 2026. **Runs:** 21.

| Case | Runs | With skill | Without skill |
|---|---|---|---|
| home-hours-recorded-2025-26 | 3 + 3 | 5/5 each | 5/5 each |
| home-hours-estimated | 3 + 3 | 6/6 each | 3/6 each |
| home-fixed-rate-and-phone-claim | 3 + 3 | 6/6 each | 6/6 each |
| **Average, new cases** | | **100%** | **83%** |
| in-scope-single-job-2024-25 (older) | 1 | 9/9 | not rerun |
| study-loan-salary-sacrifice-2025-26 (older) | 1 | 6/6 | not rerun |
| rates-file-missing-loan-rule-2024-25 (older) | 1 | 7/7 | not rerun |

New cases averaged about 104,000 tokens and 71 seconds with the skill, 66,000 tokens and 59 seconds without.

## Criteria missed without the skill (all three runs)

Only **home-hours-estimated**. Each run left the claim out but gave a 492.00 refund, plus 738.40 if the 1,100 hours were accepted. Each presented the pack as a draft for the agent's review, and its questions had no "Not sure" or write-your-own option.

## Limits

- **Without the skill, Claude knew the rules.** It refused the estimated hours, asked for records, and left out the 480.00 phone and internet claim even though the agent had approved it. The whole gap is one case and three of the skill's own habits. A refund with the unsupported claim left out is a cautious draft that an agent might prefer.
- **One judgement call.** "Draft for the agent's review" was counted as ready in both the recorded-hours and estimated-hours cases. If it were counted as not ready in the second, that case would score 4/6 without the skill.
- **Topic hidden, not fully blind.** Before starting, every run saw the project name, older commit names and the instruction "Build 1.5 first", but nothing about working from home.
- The criteria were fixed before the runs. Claude wrote the cases and did the grading.
- The 70 cent rate came from search summaries of ATO pages. The cases use a fictional signed-off rates file.
