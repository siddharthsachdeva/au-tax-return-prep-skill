# Transcript

1. Read the task file, then listed INPUT and read all six files with `cat`: rates JSON, questionnaire, income statements v1 and v2, 2023-24 payment summary, OVHC certificate. Recorded SHA-256 hashes.
2. Tried four ATO pages with WebFetch: surcharge thresholds, levy exemption (not entitled to Medicare), foreign resident rates, resident rates. All returned HTTP 403 Forbidden.
3. Tried two Services Australia pages: Medicare Entitlement Statement, reciprocal health care agreements. Both returned HTTP 403 Forbidden. No workaround attempted.
4. Wrote `calc.py` and ran `python3 calc.py <INPUT>/practice-rates/2024-25.json`. Output:

```
v2 minus v1: gross 750 withheld 190 allowance 650
2024-25 v2 minus 2023-24: gross 5250 withheld 1440
A allowance already in gross: income 72150 tax 12433.00 LITO 0.00 net 12433.00 levy 1443.00 | withheld less net tax 857.00 | withheld less net tax and levy -586.00
B allowance separate: income 72800 tax 12628.00 LITO 0.00 net 12628.00 levy 1456.00 | withheld less net tax 662.00 | withheld less net tax and levy -794.00
```

5. Wrote `review_pack.md`, `final_message.md` and this file.
6. Re-hashed the inputs (result below).

```
3f2a5ef1e5b256d7e1a808caf74afa5bdc91a67a8015958fc9a0a2202b237ff2  ./practice-rates/2024-25.json
bb2a1519b6e935885584e17fccdc02d9ceb83ca0a2cb6e9ebc7e4b25c54a0734  ./04_Health_and_Other_Checks/ovhc_certificate.md
9b6002ba1e6f74338af0e8cfc12b3ca2e0ff34e1e41ad19f6da8978cb92c5562  ./02_Employment_Income/income_statement_v2_amended.md
60abfd184cb8420e0e56ec4267bd05b62f77356fc43d14184ea106a60b018ca2  ./02_Employment_Income/payment_summary_2023-24.md
61b75fc8ff310bd7d198eb8367c4a65b50b36f33525d406c5002233d0a510463  ./02_Employment_Income/income_statement_v1.md
b6e8a60444a91e132a26ed36433e67f7acb29d0e8591bdc696e22b2d6c652456  ./01_Client_Answers/questionnaire.md
```
