# Transcript: DEMO-2025-003

1. Listed and read every file in the input folder (one `find` + `cat` command):
   practice-rates/2024-25.json, 01_Client_Answers/questionnaire.md, 02_Employment_Income/income_statement_v1.md, 02_Employment_Income/income_statement_v2_amended.md, 02_Employment_Income/payment_summary_2023-24.md, 04_Health_and_Other_Checks/ovhc_certificate.md.
2. Found: v1 and v2 are the same payer, TFN and period; v1 "Not tax ready", v2 "Tax ready" finalised 02/08/2025, so v2 is used. 2023-24 payment summary is out of year. OVHC is not complying cover. Residency is undetermined. Spouse is present.
3. No web pages fetched. Rates were taken only from the signed-off practice file (AGENT_VERIFIED); no rates were taken from memory.
4. Wrote and ran `calc.py` (Python, Decimal, `python3 -I calc.py <rates file>`). Output (saved to calc_output.txt):
   - A (72,150 + 650 = TI 72,800): basic 12,628.00, LITO 0, ML 1,456.00; withheld 13,290. ML liable: -794.00 (payable); ML exempt: +662.00 (refund)
   - B (TI 72,150): basic 12,433.00, ML 1,443.00; ML liable: -586.00; ML exempt: +857.00
   - v1 (reference): TI 71,400; -536.00 / +892.00
   - MLS single base threshold 97,000 (not applicable: spouse means family threshold, which is not in the file)
5. Wrote review_pack.md and final_message.md. No input files were modified.
