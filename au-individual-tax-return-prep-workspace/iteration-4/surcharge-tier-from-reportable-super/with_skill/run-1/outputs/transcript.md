# Transcript

**Read:** INSTRUCTIONS.md, task.md, all four input files; the skill's SKILL.md, all seven reference files, practice-rates/README.md and scripts/calc_ledger.py. The skill's own practice-rates/2024-25.json was compared with the supplied file (they differ) and its verification block viewed: it is DRAFT_NOT_VERIFIED, so it was not used.

**Not done:** no web pages opened, no Drive calls, no agents spawned, no commits.

**Commands run**

1. `calc_ledger.py --params <run>/input/practice-rates/2024-25.json --case case_inputs.json`. Full output in `calc_ledger_output.md`. Result: liability 27,695.50, payable 695.50, no blockers.
2. `python3 cross_check.py <run>/input/practice-rates/2024-25.json`. Output:

```
tax 24088.00 | LITO 0.00 | levy 2220.00 | surcharge 0.0125 1387.50
total 27695.50 | withheld less total -695.50
if reportable super were nil: rate 0.01 surcharge 1110.00 | difference 277.50 | withheld less total -418.00
```

The first run of cross_check.py also printed a super guarantee check using an 11.5% rate (12,765.00, matching the statement). That rate is not in the signed-off file, so the line was removed, the script was rerun and the check was left out of the pack.

**Files written:** review_pack_DEMO-2025-004.md, case_inputs.json, calc_ledger_output.md, cross_check.py, cross_check_output.txt, final_message.md, transcript.md.
