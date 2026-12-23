# Changelog

"V1 scope" in the skill means the first set of supported cases: one job, no other income. Version 1.1 stays within that scope.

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
