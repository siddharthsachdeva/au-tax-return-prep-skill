# Bank interest

Interest from an Australian bank, credit union or building society account is in scope. The arithmetic is easy. The mistakes come from missing accounts, guessed joint shares and interest recorded after tax was taken out.

## What to establish

1. **Every account.** Ask about savings, term deposit, bonus-interest and closed accounts, sole or joint. A client's "no other income" isn't enough when any document shows an interest credit. An account that pays no interest needs no entry.
2. **The whole income year.** A statement covering part of the year supports only that part. Ask for the rest; don't extrapolate. Include interest credited or paid from 1 July to 30 June.
3. **Joint or sole.** For a joint account, include only the client's share. The ATO's starting point is half where two people hold the account equally, but holding it jointly doesn't prove that they do. **Ask the agent for the share and its basis. Never assume 50/50**, and don't work the share out yourself from who deposited what.
4. **Tax withheld because no TFN was given.** Statements call it "Commonwealth tax" or "TFN withholding tax".
   - The income is the interest **before** this tax. If the statement shows only the net credit, add the tax back.
   - The tax withheld is a credit, separate from PAYG. Leave out any part already refunded to the client.
   - For a joint account, the client's share applies to both.
5. **ATO pre-fill, if supplied.** Compare it with the bank's evidence. If they differ by $1 or more, show both and ask the agent. Neither wins automatically: pre-fill can be late, incomplete or split equally between joint holders.

## Knock-on effects

Interest adds to taxable income, so it can move the client into a higher bracket, reduce the low income tax offset, raise the Medicare levy, or push them over the **surcharge threshold**. If it does, the days without hospital cover start to matter: read `references/medicare.md`.

Fees or other costs of earning interest are deductions, so they need the agent's approval like any other.

## Still outside scope: flag it

Foreign interest, dividends, managed funds or trusts, bonds and notes, interest from lending money to someone, accounts held for a child or for another person, and any dispute over who owns the money.

## The `interest` block in case_inputs.json

```json
"interest": {
  "all_accounts_confirmed": true,
  "accounts": [
    {
      "description": "Online saver, sole",
      "evidence": "05/statement_a.pdf, page 2",
      "joint": false,
      "gross_interest": "412.60",
      "tfn_withheld": "0.00"
    },
    {
      "description": "Term deposit, joint",
      "evidence": "05/statement_b.pdf, page 1",
      "joint": true,
      "client_share": "0.5",
      "share_agent_confirmed": true,
      "gross_interest": "900.00",
      "tfn_withheld": "0.00",
      "prefill_client_amount": "450.00",
      "prefill_difference_resolved": null
    }
  ]
}
```

- `all_accounts_confirmed`: `true` only when the client or agent has confirmed the list is complete for the year, and no document contradicts it. For a client with no interest, use `true` with an empty `accounts` list.
- `gross_interest` and `tfn_withheld` are for the **whole account**, for the whole year, before the share is applied. `gross_interest` is before any TFN tax was taken out.
- `client_share` is a fraction (`"0.5"` for half). Leave it out for a sole account.
- `prefill_client_amount` is the client's amount as pre-fill shows it. Leave it out if pre-fill wasn't supplied, and say so in the pack. Set `prefill_difference_resolved` to `true` only after the agent decides.
- **Use `null` for anything not established.** The script leaves that account out, names it and withholds the refund figure.

The rates file needs a `gross_interest_rounding` rule when there is interest to add.

## Starting points

- Interest you must declare: https://www.ato.gov.au/individuals-and-families/your-tax-return/instructions-to-complete-your-tax-return/mytax-instructions/2026/income/australian-income-or-losses-from-investments-or-property/interest
- Gross interest, question 10: https://www.ato.gov.au/individuals-and-families/your-tax-return/instructions-to-complete-your-tax-return/paper-tax-return-instructions/2026/income-questions-1-12-individual-tax-return-2026/10-gross-interest-2026
