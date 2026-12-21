# Transcript: DEMO-2025-003

1. Read the skill's `SKILL.md`, then `references/drive-workflow.md`, `references/approved-sources.md`, `references/calculation-ledger.md`, `references/review-pack.md` and `references/question-bank.md`.
2. Set the case configuration: CASE_REFERENCE DEMO-2025-003, INCOME_YEAR 2024-25 (from the agent), WRITE_MODE READ_ONLY. No Google Drive connector is available, so I used the local export as the agent instructed. Permissions and ancestry were not verified.
3. Took an inventory of the input folder. Files: `practice-rates/2024-25.json`, `01_Client_Answers/questionnaire.md`, `02_Employment_Income/income_statement_v1.md`, `income_statement_v2_amended.md`, `payment_summary_2023-24.md`, `04_Health_and_Other_Checks/ovhc_certificate.md`. `03_Deductions/` is empty.
4. Read all six files: questionnaire first, then the income statements, then health.
   - Found that v1 and v2 conflict. v1 is "Not tax ready", 71,400 / 13,100. v2 is "Tax ready", 72,150 / 13,290, plus a $650 tools allowance.
   - The 2023-24 payment summary is for the wrong year.
   - The client holds a temporary skill shortage visa.
   - The health cover is overseas visitor cover and isn't complying.
   - The client has a spouse.
   - The statements show the full TFN (not repeated).
5. Read `scripts/calc_ledger.py`. Diffed the skill's own `practice-rates/2024-25.json` (DRAFT_NOT_VERIFIED, not used) against the agent's file (AGENT_VERIFIED, 2024-25).
6. Web fetch through the web-fetch subagent:
   - https://www.ato.gov.au/tax-rates-and-codes/tax-rates-australian-residents returned HTTP 403.
   - https://www.ato.gov.au/individuals-and-families/medicare-and-private-health-insurance/medicare-levy/medicare-levy-exemption returned HTTP 403.
   - Nothing was retrieved from either page.
7. Wrote `case_inputs_scenario_v1.json` and `case_inputs_scenario_v2.json`. Unresolved components are marked so the net figure is blocked.
8. Ran `python3 scripts/calc_ledger.py --params <files>/practice-rates/2024-25.json --case case_inputs_scenario_v1.json`, then the same for v2.
   - v1: TI 71,400; tax 12,208.00; LITO 0.00; ML 1,428.00; subtotal 13,636.00; PAYG 13,100.00; refund/payable withheld (8 blockers).
   - v2: TI 72,150; tax 12,433.00; LITO 0.00; ML 1,443.00; subtotal 13,876.00; PAYG 13,290.00; refund/payable withheld (8 blockers).
   - Output saved to `ledger_scenario_v1.md` and `ledger_scenario_v2.md`.
9. Ran an independent cross-check with Python `decimal`. Output: `71400 12208.00 0 1428.00 13636.00` and `72150 12433.00 0 1443.00 13876.00`. Both match the ledger.
10. Wrote `review_pack.md` and `final_message.md`. Status: NEEDS INFORMATION.
