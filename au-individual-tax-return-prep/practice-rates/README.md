# Practice rates files

Both files here are **unverified samples** with the status `DRAFT_NOT_VERIFIED`. The calculator refuses to use them, which is intended.

- `2025-26.json`: drafted from search summaries of ATO pages, not the pages themselves. The taxable income rounding source still points only to the ATO home page.
- `2024-25.json`: drafted mostly from memory. Several sources point only to the ATO home page.

Before using the skill for real work, the practice's registered tax agent must:

1. Check every rate and threshold against the specific ato.gov.au page for that income year.
2. Replace each source with the exact page title, URL, section and date accessed.
3. Set `verification.status` to `AGENT_VERIFIED` and fill in `verified_by` and `verified_on`.

Claude never signs off a rates file itself.
