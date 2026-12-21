# Transcript: DEMO-2025-001 (2024-25)

1. Read `au-individual-tax-return-prep/SKILL.md`.
2. Read all reference files: `approved-sources.md`, `calculation-ledger.md`, `drive-workflow.md`, `question-bank.md` and `review-pack.md`.
3. Read `scripts/calc_ledger.py` and `assets/year_parameters_template.json`.
4. **Case configuration**
   - CASE_REFERENCE is DEMO-2025-001 and INCOME_YEAR is 2024-25 (both from the agent).
   - WRITE_MODE is READ_ONLY.
   - No Google Drive MCP connector exists in this session, so I used the agent-supplied local export.
   - Permissions and ancestry were not verified.
   - The agent confirmed fictional demo data.
5. **Inventory:** I listed the input folder and found 4 files, all readable.
6. Read the files in the order the skill sets:
   - `01_Client_Answers/questionnaire.md`
   - `02_Employment_Income/income_statement_2024-25.md`
   - `03_Deductions/union_fees_receipt.md`
   - `04_Health_and_Other_Checks/README.md`
7. **Extraction:** gross $62,000.00, PAYG $10,500.00, tax ready, other fields $0, SG $7,130 kept separate. Union fees $480.00 for the 2024-25 period. No HELP, no PHI, no spouse or dependants, age 34. No conflicts or duplicates.
8. **WebFetch, all on approved hosts and all returning HTTP 403 Forbidden:**
   - https://www.ato.gov.au/tax-rates-and-codes/tax-rates-australian-residents
   - https://www.ato.gov.au/individuals-and-families/income-deductions-offsets-and-records/tax-offsets/low-and-middle-income-earner-tax-offsets
   - https://www.ato.gov.au/individuals-and-families/medicare-and-private-health-insurance/medicare-levy/medicare-levy-reduction/medicare-levy-reduction-for-low-income-earners
   - https://www.ato.gov.au/individuals-and-families/medicare-and-private-health-insurance/medicare-levy-surcharge/medicare-levy-surcharge-income-thresholds-and-rates
   - https://ato.gov.au/tax-rates-and-codes/tax-rates-australian-residents
   - https://www.tpb.gov.au/tpbgs-552026-use-artificial-intelligence-and-code-professional-conduct
9. **curl check:** I tried a curl reachability check of the ATO page. Auto-mode permission denied it, so I didn't retry or work around it.
10. **Decision:** I applied no remembered rates (skill rule), and the rate-dependent lines are blocked.
11. **Created `case_inputs.json`:** the gross, the approved deduction, PAYG and the other_components states.
12. **Created `year_params_2024-25_PENDING.json`:** a copy of the template with `income_year` set and every value left null.
13. **Ran** `python3 -I scripts/calc_ledger.py --params year_params_2024-25_PENDING.json --case case_inputs.json`.
    - Output: `STOPPED: Source for taxable income rounding incomplete: missing title, url, section, accessed` (exit 2).
14. **Decimal calculation** with `python3 -I`: taxable income = 62000.00 − 480.00 = 61520.00. The deductions total is 480.00.
15. Wrote `review_pack.md` with status PARTIAL DRAFT, `final_message.md` and this transcript.
