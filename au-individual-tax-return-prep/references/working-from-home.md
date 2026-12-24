# Working-from-home deductions

Read this whenever the client claims working-from-home costs, or claims phone, internet, electricity or stationery alongside them. The sum is simple. The risk is in the hours and in claiming the same cost twice.

Like every deduction, it counts only when **the agent has approved it**. If nobody has claimed it, don't suggest it or assume it: mention it as a question at most.

## What to establish

1. **The method.** Version one calculates the **fixed-rate method** only. Refer the actual-cost method to the agent.
2. **The hours, from a record of actual hours** for the whole period claimed: a timesheet, roster, diary or similar, kept as the hours happened. The ATO doesn't accept estimates. "About three days a week", a hybrid-work policy, or a few sample weeks scaled up to a year is an estimate, however reasonable it sounds. Add up the record yourself and compare it with any total the client gives. If they differ, show both and ask.
3. **Running costs.** At least one record, such as a bill, for each type of cost the client paid that the rate covers.
4. **Employer payments.** Costs the employer reimbursed can't be claimed. An allowance is different: it is usually income. If either appears, ask the agent.

## What the fixed rate already covers

Phone use, internet and data, electricity and gas, stationery, and computer consumables such as ink. **None of these can be claimed separately as well**, even for work away from home.

If a separate claim overlaps, leave it out, say so plainly, and name the amount. That holds even if the agent approved the list as a whole, because they may not have noticed the overlap.

The rate doesn't cover the decline in value of equipment such as a computer, desk or chair, or repairs to it. Those can be claimed separately with the agent's approval of the amount.

## Use the selected year's rate

Take the hourly rate only from the signed-off rates file for that year. If the file has no rate, the claim is **unresolved**: ask the agent to add and check it.

## If the claim isn't settled

Leave the claim out of the working position and withhold the refund figure until the agent decides: supply the records, or drop the claim. Don't show what the estimate would be worth, because it reads as an expected refund.

## The `working_from_home` block in case_inputs.json

```json
"working_from_home": {
  "claimed": true,
  "method": "fixed_rate",
  "hours": "912.50",
  "hours_basis": "recorded_full_year",
  "hours_evidence": "03/hours_log.md",
  "running_cost_evidence": "03/electricity_bill.md, 03/internet_bill.md",
  "reimbursed": false,
  "agent_approved": true
}
```

- Leave the block out only when there is no working-from-home claim. If the agent drops a claim, set `claimed` to `false`.
- `hours_basis`: `recorded_full_year` when a record covers every hour claimed, even if the client worked from home for only part of the year. Otherwise use `estimate` or `null`, and the claim is excluded and blocks the result.
- With a fixed-rate claim, every item in `approved_deductions` needs `"covered_by_fixed_rate": false`. The script excludes an item marked `true` or not marked, and withholds the result. Leave out an item you have already excluded as an overlap, and report it in the pack instead.
- Don't also list the claim in `approved_deductions`.

## Starting points

- Fixed-rate method: https://www.ato.gov.au/individuals-and-families/income-deductions-offsets-and-records/deductions-you-can-claim/work-related-deductions/working-from-home-expenses/fixed-rate-method
- Working-from-home expenses: https://www.ato.gov.au/individuals-and-families/income-deductions-offsets-and-records/deductions-you-can-claim/work-related-deductions/working-from-home-expenses
