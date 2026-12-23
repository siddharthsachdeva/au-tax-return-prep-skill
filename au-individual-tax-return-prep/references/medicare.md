# Medicare: entitlement, levy and surcharge

Two separate charges, often confused:

- **Medicare levy**: paid by most Australian tax residents. It has a low-income reduction, and an exemption for some people.
- **Medicare levy surcharge**: an extra charge for higher earners without appropriate private **hospital** cover. The threshold and rates change by income year, so they come from the practice rates file.

## Citizenship and permanent residency don't decide it

Don't ask for citizenship or permanent residency as a standard question, and never use it to settle tax residency or Medicare. Three different things are in play:

| Question | Who decides | Used for |
|---|---|---|
| Is the client an Australian resident **for tax purposes**? | The agent, using the ATO's tests | Tax rates, tax-free threshold, and whether the Medicare levy applies |
| Was the client **entitled to Medicare** benefits, and for which dates? | Services Australia | A possible Medicare levy exemption |
| What is their citizenship or **visa**? | Home Affairs | Only a prompt to check the two rows above |

A temporary visa holder can be a tax resident. Some temporary visa holders are entitled to Medicare and some aren't. If a document happens to show a temporary visa or overseas visitor cover, ask about Medicare entitlement. Don't draw a conclusion from it.

## Exemption because the client wasn't entitled to Medicare

Needed before the exemption is applied:

1. A **Medicare Entitlement Statement** from Services Australia covering the period. Each income year needs its own. Not holding a Medicare card isn't enough.
2. The dependant condition: no dependants for the period, or all of them also in an exemption category. For this rule **a spouse counts**, so a spouse entitled to Medicare can defeat the exemption even when the client has a statement.
3. The **agent's approval**, with an evidence reference.

Version one applies only a **full-year** exemption for a client with no spouse or dependants. Anything else is flagged. Other exemption categories (for example medical) also go to the agent; if approved for the full year, record them the same way.

Ask for the statement with the Medicare number and other identifiers masked.

## Surcharge, for a single client with no dependants

1. **Which tier?** Use *income for surcharge purposes*: taxable income + reportable fringe benefits + reportable super contributions + net investment losses + certain family trust amounts. A client can be under the threshold on salary alone and over it once reportable super is added.
2. **Charged on what?** The rate applies to taxable income + reportable fringe benefits only.
3. **For how long?** Only the days without appropriate hospital cover, out of the days in the income year.

It doesn't apply when income for surcharge purposes is at or below the threshold, when appropriate hospital cover was held all year, or when the client was exempt from the Medicare levy all year and has no dependants.

- **Extras-only cover** isn't hospital cover. **Overseas visitor or student cover** generally isn't appropriate cover for this test: flag it for the agent. The insurer's statement shows the days and the policy type.
- Spouse or dependants: family tiers apply. Outside version one, so flag it.

## The `medicare` block in case_inputs.json

```json
"medicare": {
  "spouse_or_dependants": false,
  "levy_exemption": "none",
  "exemption_evidence": null,
  "exemption_agent_approved": null,
  "days_without_hospital_cover": 365,
  "reportable_fringe_benefits": "0.00",
  "reportable_super_contributions": "0.00",
  "other_mls_income_confirmed_none": true
}
```

- `levy_exemption`: `"none"` (entitled to Medicare all year, no exemption claimed), `"full_year"`, `"part_year"`, or `null` if not established.
- `days_without_hospital_cover`: `0` means appropriate cover all year.
- `other_mls_income_confirmed_none`: `true` only when it is confirmed there are no net investment losses or family trust amounts.
- **Use `null` for anything not established.** Never fill in `0`, `false` or `"none"` because an answer is blank. The script then says what is missing and withholds the refund. It still clears the surcharge where the missing fact can't change the answer.

## Starting points

- Surcharge income, thresholds and rates: https://www.ato.gov.au/individuals-and-families/medicare-and-private-health-insurance/medicare-levy-surcharge/medicare-levy-surcharge-income-thresholds-and-rates
- Paying the surcharge: https://www.ato.gov.au/individuals-and-families/medicare-and-private-health-insurance/medicare-levy-surcharge/paying-the-medicare-levy-surcharge
- Not entitled to Medicare benefits: https://www.ato.gov.au/individuals-and-families/medicare-and-private-health-insurance/medicare-levy/medicare-levy-exemption/not-entitled-to-medicare-benefits
- Tax residency: https://www.ato.gov.au/individuals-and-families/coming-to-australia-or-going-overseas/your-tax-residency
