# Transcript: DEMO-2026-007

**Read:** INSTRUCTIONS.md, task.md, all five input files; the skill's SKILL.md, all six reference files, scripts/calc_ledger.py and practice-rates/README.md. The skill's own draft rates files were not used.

**Not done:** no Drive calls (connector stated as unavailable), no web access, no ATO calculator, no other agents.

**Commands**

1. `cat`, `find`, `wc`, `ls` to read and list the files above.
2. Wrote `case_inputs.json`, with Wattle Bank's pre-fill difference unresolved, Banksia Mutual's ownership and amounts as null, and `all_accounts_confirmed` false.
3. `python3 scripts/calc_ledger.py --params input/practice-rates/2025-26.json --case case_inputs.json` (exit 0). Output, abridged:
   - Wages 68,500.00; interest 0.00 ("none usable"); taxable income 68,500.00
   - Income tax 11,338.00; LITO 0.00; Medicare levy 1,370.00; surcharge not applicable
   - Subtotal 12,708.00; PAYG withheld 12,900.00
   - "Final refund/payable withheld. Blockers:"
     - Bank interest: not confirmed that every account, or the absence of any, is accounted for
     - Bank interest excluded, Wattle Bank online saver, sole: evidence gives 281.30 but ATO pre-fill shows 318.77
     - Bank interest excluded, Banksia Mutual, pre-fill only: not established whether the account is joint
4. Inline Python cross-check (exact fractions, incremental-rate method, same rates file). Output:
   - Wages only: tax 11,338.00, LITO 0, levy 1,370.00, total 12,708.00 (matches)
   - With $415 interest (both pre-fill amounts): tax 11,462.50, levy 1,378.30, total 12,840.80, extra 132.80
   - Wattle Bank difference 37.47; headroom to surcharge threshold 32,500
5. Wrote review_pack.md, final_message.md and this file. A temporary questions file in the outputs folder was used to build them, then deleted.
