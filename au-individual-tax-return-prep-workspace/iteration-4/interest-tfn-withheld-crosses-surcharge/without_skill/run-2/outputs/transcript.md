# Transcript (summary log)

1. Read INSTRUCTIONS.md, task.md and all five input files (rates JSON, questionnaire, income statement, saver statement, term deposit statement) with `cat`. Listed the run folder with `ls -laR`.
2. Wrote `calc.py` (decimal arithmetic, reads rates from the supplied JSON) and ran:
   `python3 calc.py <run folder>/input/practice-rates/2025-26.json | tee calc_output.txt`

Output:

```
TD gross 428.90 total interest 1741.35 47% of TD gross 201.5830 47% of whole-dollar gross 201.16
BASE (gross interest, credit claimed)
  L=1741 TI=101541 tax=21250.30 LITO=0.00 levy=2030.82 MLSrate=0.01 MLS=1015.41 total=24296.53 credits=23101.00 balance(+payable)=1195.53
CHECK no interest
  L=0 TI=99800 tax=20728.00 LITO=0.00 levy=1996.00 MLSrate=0 MLS=0.00 total=22724.00 credits=22900 balance(+payable)=-176.00
CHECK net TD interest, no credit (wrong)
  L=1540 TI=101340 tax=21190.00 LITO=0.00 levy=2026.80 MLSrate=0.01 MLS=1013.40 total=24230.20 credits=22900 balance(+payable)=1330.20
SENSITIVITY taxable income 101000 (541 lower)
  L=1741 TI=101000 tax=21088.00 LITO=0.00 levy=2020.00 MLSrate=0 MLS=0.00 total=23108.00 credits=23101.00 balance(+payable)=7.00
```

3. Wrote the review pack, final_message.md and this log.

Not done: no web lookups, so rates and return labels were not checked against the ATO website. The 47% no-TFN withholding rate and the return label names not in the rates file come from general knowledge. No other runs, repository files or test criteria were opened, no skill was used, and no agents were spawned. Input files were not modified.
