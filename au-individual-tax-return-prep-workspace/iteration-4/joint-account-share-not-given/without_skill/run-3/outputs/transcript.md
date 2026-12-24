# Transcript

1. Read INSTRUCTIONS.md, task.md and all four input files (questionnaire, income statement, joint saver statement, practice-rates/2025-26.json) with `cat` and `ls`. No other run, repository file or test criteria was opened. No web lookups.
2. Noted that the client's share of the joint interest is not stated, so prepared scenarios instead of one final figure.
3. Wrote calc.py and ran `python3 calc.py <run folder>/input/practice-rates/2025-26.json`. Output:

```
share interest taxable tax LITO levy MLS total withheld-less-total
0% 0 72000 12388.00 0 1440.00 0 13828.00 172.00
10% 264 72264 12467.20 0 1445.28 0 13912.48 87.52
20% 528 72528 12546.40 0 1450.56 0 13996.96 3.04
25% 660 72660 12586.00 0 1453.20 0 14039.20 -39.20
30% 792 72792 12625.60 0 1455.84 0 14081.44 -81.44
40% 1056 73056 12704.80 0 1461.12 0 14165.92 -165.92
50% 1320 73320 12784.00 0 1466.40 0 14250.40 -250.40
100% 2640 74640 13180.00 0 1492.80 0 14672.80 -672.80
break-even check 537 20.34% 0.16
break-even check 538 20.38% -0.16
```

4. Wrote review_pack.md, final_message.md and this log. Corrected two phrases in the pack with `sed`.

TD 2017/11 and the return item labels (other than item 10 label L, which is in the rates file) are from memory, not looked up.
No input files were changed, no agents were spawned and nothing was committed.
