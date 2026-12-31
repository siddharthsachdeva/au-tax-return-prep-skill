# Dividends and franking credits

Dividends from Australian companies are in scope. The sum is simple. The mistakes come from dividends the client never saw as cash, franking credits guessed from a bank deposit, and payments counted in the wrong year.

## What to establish

1. **Every shareholding.** "No dividends" often means "no cash arrived". **Reinvested dividends are income too**, even though the client received shares. If any document shows a holding, a deposit from a company or share registry, or a reinvestment, ask about it.
2. **A dividend statement for each payment** (or the company's annual summary). It shows the unfranked amount, franked amount, franking credit, any TFN tax withheld and the payment date.
   - **A bank deposit isn't enough.** It shows cash received, not the franking. Don't work the credit out from the deposit, even if the client says it was "fully franked": ask for the statement.
   - If the statement gives a dividend without splitting it, ask the agent how to treat it.
3. **The payment date.** A dividend belongs to the year it was paid or credited, not the year the profit was earned or the statement arrived. Leave out a payment dated after 30 June and say so.
4. **Joint or sole.** The client's share applies to the dividend, the franking credit and the tax withheld. The ATO's starting point is equal ownership unless the client can show otherwise. **Ask the agent for the share and its basis. Never assume 50/50.**
5. **ATO pre-fill, if supplied.** Compare the total, including franking credits. If it differs by $1 or more, show both and ask.

When a statement contradicts the client's answer but settles the amount, and the agent has confirmed the list of holdings, use the statement and tell the agent about the difference in the final message.

## How franking credits work

The company has already paid tax on a franked dividend. The credit is **added to income**, then **taken off the bill**, and an individual can be refunded any excess. It must appear in both places. Because it adds to income, it also counts towards the Medicare levy, the surcharge threshold (`references/medicare.md`) and study loan repayment income (`references/study-loans.md`).

**Holding period rule.** The shares must generally be held at risk for at least 45 days (90 for some preference shares). Clients with small franking credits for the year are exempt; the limit is in the rates file. At or above it, the agent must confirm that the rule is met. The limit counts credits from every source, including trusts. The related payments rule applies at any size, so list it as a check for the agent.

**Tax withheld because no TFN was given** comes out of the unfranked part. Include the amount before tax as income, and credit the tax separately from PAYG.

## Still outside scope: flag it

Selling shares (a capital gain or loss, including shares from a reinvestment plan), ETFs, managed funds and other trusts, foreign dividends, dividends from a private company the client controls, shares held for a child, and bonus shares or returns of capital. ETF payments are called distributions: they need the fund's annual tax statement.

Interest on money borrowed to buy shares is a deduction, so it needs the agent's approval like any other.

## The `dividends` block in case_inputs.json

```json
"dividends": {
  "all_holdings_confirmed": true,
  "holding_rules_agent_confirmed": null,
  "dividends": [
    {
      "description": "Company A, final dividend",
      "evidence": "06/statement_a.pdf, page 1",
      "australian_company": true,
      "paid_in_year": true,
      "joint": false,
      "unfranked": "0.00",
      "franked": "700.00",
      "franking_credit": "300.00",
      "tfn_withheld": "0.00"
    }
  ]
}
```

- `all_holdings_confirmed`: `true` only when the client or agent has confirmed the list is complete for the year, and no document contradicts it. For a client with no dividends, use `true` with an empty `dividends` list. **A missing block withholds the result.**
- Amounts are for the **whole holding**, before the share is applied. `unfranked` is before any TFN tax was taken out.
- For a joint holding, add `client_share` (`"0.5"` for half) and `share_agent_confirmed`.
- `holding_rules_agent_confirmed` is needed only when franking credits reach the limit in the rates file.
- `prefill_client_total` is the client's unfranked + franked + franking credit as pre-fill shows it. Leave it out if pre-fill wasn't supplied. Set `prefill_difference_resolved` to `true` only after the agent decides.
- Leave out payments from another income year, and list them in the pack.
- **Use `null` for anything not established.** The script leaves that dividend out, names it and withholds the refund figure. It also rejects a franking credit larger than the franked amount allows.

The rates file needs a `dividends` block when there are dividends to add.

## Starting points

- Dividends, question 11: https://www.ato.gov.au/forms-and-instructions/individual-tax-return-2026-instructions/income-questions-1-12-individual-tax-return-2026/11-dividends-2026
- Dividends you must declare: https://www.ato.gov.au/individuals-and-families/your-tax-return/instructions-to-complete-your-tax-return/mytax-instructions/2026/income/australian-income-or-losses-from-investments-or-property/dividends
- Refund of franking credits: https://www.ato.gov.au/individuals-and-families/investments-and-assets/shares-funds-and-trusts/investing-in-shares/refund-of-franking-credits-for-individuals
- Dividend reinvestment plans: https://www.ato.gov.au/individuals-and-families/investments-and-assets/capital-gains-tax/shares-and-similar-investments/dividend-reinvestment-plans
