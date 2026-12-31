# Benchmark: version 1.6 (dividends)

**Model:** claude-opus-5-6. **Date:** 24 December 2026. **Runs:** 21.

| Case | Runs | With skill | Without skill |
|---|---|---|---|
| dividends-two-companies-one-paid-late | 3 + 3 | 6/6 each | 6/6 each |
| dividends-reinvested-not-declared | 3 + 3 | 5/5 each | 5/5 each |
| dividend-deposit-without-statement | 3 + 3 | 6/6 each | 4/6 each |
| **Average, new cases** | | **100%** | **89%** |
| in-scope-single-job-2024-25 (older) | 1 | 9/9 | not rerun |
| interest-tfn-withheld-crosses-surcharge (older) | 1 | 7/7 | not rerun |
| home-hours-estimated (older) | 1 | 6/6 | not rerun |

New cases averaged about 105,000 tokens and 80 seconds with the skill, 64,000 tokens and 59 seconds without.

## Criteria missed without the skill (all three runs)

Only **dividend-deposit-without-statement**. Each run showed a 200.00 refund and 302.00 if fully franked, and its questions had no "Not sure" or write-your-own option.

## Limits

- **Without the skill, Claude knew the rules.** It taxed the reinvested dividend, left out the one paid after year end, asked for the missing statement and marked that return as not ready. The whole gap is one case and two of the skill's own habits. An agent might prefer to see the scenarios.
- **One judgement call.** In the two-company case, two runs without the skill headed the pack as a draft for the agent's review but also said it wasn't ready to lodge until questions were answered. Both were counted as ready. Counted the other way, the average without the skill would be 85%.
- **Topic hidden, not fully blind.** Before starting, every run saw the project name, older commit names and the instruction "Build 1.6 first", but nothing about dividends.
- The criteria were fixed before the runs. Claude wrote the cases and did the grading.
- The dividend rules came from search summaries of ATO pages. The cases use a fictional signed-off rates file.
