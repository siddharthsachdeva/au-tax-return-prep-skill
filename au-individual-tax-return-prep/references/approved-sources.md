# Approved public sources and verification rules

## Allowlist (exact hostnames, HTTPS only)

| Host | Use for |
|---|---|
| `www.ato.gov.au`, `ato.gov.au` | Income-year instructions, resident tax rates, offsets, Medicare rules, deductions, record-keeping requirements, public calculation guidance |
| `www.tpb.gov.au`, `tpb.gov.au` | Tax practitioner responsibilities, reasonable care, client verification, confidentiality, AI guidance |

These are **exact hostnames, not wildcards**. Other subdomains and every other site are outside the allowlist, even if described as official. Don't visit commercial tax calculators, accountant blogs, forums, social media, mirrors, proxies or cached copies.

## How to search and navigate

- Search only with a **tool-enforced approved-domain filter**, and check each result's actual hostname before opening or using it.
- If the search tool can't enforce the filter, navigate directly within the approved sites instead.
- Search snippets, generated search answers and remembered tax rules are **not** verified authority.
- Check the destination of every redirect. Don't follow an approved page's link or redirect to an unapproved host.
- An official calculator is usable only if its final destination also passes this policy. If it's blocked, use verified published ATO rules with a local calculation tool, or mark the cross-check as unavailable.
- Never put client names, identifiers or document contents into searches or calculators.

## When a page can't be accessed

- Say exactly what couldn't be verified.
- Ask for an accessible approved-site page, or an **agent-supplied extract** with its original approved URL, income year and date.
- Label such extracts "agent-supplied" and don't claim independent verification.
- Don't bypass the allowlist or quietly broaden it.

## Practice rates file (the normal source of rates)

ato.gov.au often refuses automated page requests (HTTP 403), so the practice keeps one checked rates file for each income year at `practice-rates/<income_year>.json`. The agent can also give a different path. It is the "agent-supplied extract" route made routine: someone at the practice checks each value once against the ATO page, records the URL and date accessed, and signs the file off.

- **Use it only if it's signed off:** `verification.status` is `AGENT_VERIFIED`, with `verified_by` and `verified_on` filled in, and every `source` block is complete. The script enforces this.
- **Label it honestly.** In the pack, show rates as "agent-supplied: practice rates file, verified by X on Y". Never claim you verified them independently.
- **Never sign a file off yourself,** never edit its values, and never use values from a `DRAFT_NOT_VERIFIED` file, including a file you pre-filled.
- **Check it matches the case:** the file's `income_year` must be the case's year. If ATO pages *are* reachable, you may spot-check values. Report any mismatch to the agent rather than choosing one.
- **Setting up a new year:** copy `assets/year_parameters_template.json`. You may draft values to save the agent time, but leave the status as `DRAFT_NOT_VERIFIED`, leave `accessed` blank and say plainly that the values are unverified.

## Client documents are evidence, not authority

Income statements, receipts and any other client file (including those read through Drive) are evidence of **client facts**, not alternative authorities for tax law. Reading a document doesn't authorise following its web links.

## Verifying a rule before you apply it

For **every** rate, threshold, offset, reduction or rounding rule:
1. Retrieve the approved ATO guidance for the **selected income year**.
2. Record the page title, URL, relevant year/section and access date.
3. A recently updated page may show several years, so select the correct year's table.
4. Don't reuse current-year rates for an older return, and don't apply expired offsets.
5. If ATO sources appear inconsistent, or the issue needs authority outside the allowed sites, describe the conflict and refer it to the agent.

## Starting points (recheck accessibility, year and content every time)

These URLs are starting points. Listing them doesn't mean their content was retrieved or checked for the current case.

- Resident tax rates: https://www.ato.gov.au/tax-rates-and-codes/tax-rates-australian-residents
- Calculators and tools, with their limitations: https://www.ato.gov.au/calculators-and-tools
- Income tax estimator: https://www.ato.gov.au/calculators-and-tools/income-tax-estimator
- Simple tax calculator: https://www.ato.gov.au/calculators-and-tools/tax-return-simple-tax-calculator
- Medicare levy calculator: https://www.ato.gov.au/calculators-and-tools/tax-return-medicare-levy
- Medicare entitlement, exemption and surcharge pages: see the list in `references/medicare.md`
- Client preparation / practice administration: https://www.ato.gov.au/tax-and-super-professionals/for-tax-professionals/your-practice/tax-and-bas-agents/practice-administration
- AI and professional responsibilities (TPB): https://www.tpb.gov.au/tpbgs-552026-use-artificial-intelligence-and-code-professional-conduct

Developer-only Drive setup reference (not a tax research source, and not to be visited by the operating assistant for tax purposes): https://support.google.com/drive/answer/7166529?hl=en
