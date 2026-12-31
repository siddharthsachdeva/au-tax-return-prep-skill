# Agent review pack

Keep it short and in this order. Use the case reference, never the client's name.

## 1. Header
- Case reference
- Income year (and "projection" if the year hasn't finished)
- Status: **NEEDS INFORMATION**, **PARTIAL DRAFT**, **OUTSIDE V1 SCOPE** or **READY FOR AGENT REVIEW**
- Write mode, and whether folder permissions were verified or only agent-confirmed

## 2. Confirmed facts and scope check
List each scope condition (every employer accounted for, no other income except bank interest and dividends, full-year residency, full tax-free threshold, adult) with its source: *agent determination*, *client answer (file/ref)* or *not yet established*.

## 3. Evidence table

| Item | Amount | Document reference (file ID/link, filename, page/section/cell) | Fact status | Agent approval of tax treatment |
|---|---|---|---|---|

- **Fact status:** sighted, agent-reported, missing or conflicting.
- **Agent approval** is a separate column, because verifying a fact is different from approving its tax treatment.

## 4. Calculation ledger and sources
- The ledger from `calculation-ledger.md`, with inputs, formula, result, rounding and source for each line.
- A rules table: rule | value | ATO page title | URL | year/section | access date | basis. The basis is "agent-supplied: practice rates file, verified by X on Y", "independently fetched", or "not verified".
- The cross-check performed, or a statement that none was performed and why.

- With more than one employer: a line for each statement showing payer, period, gross, tax withheld, reportable amounts and final status, plus the totals.
- With a study loan: the repayment income and what went into it, the year's method (whole income, or only the part above the threshold), and the balance with its evidence.
- With a working-from-home claim: the hours, how they were recorded, the rate, and any separate claim left out because the rate covers it.
- With dividends: a line for each payment showing its date, the unfranked and franked amounts, franking credit, TFN tax withheld and the client's share; any payment left out because it belongs to another year; and the holding period and related payments rules as checks for the agent.
- With bank interest: a line for each account showing the whole-account interest, the client's share and who confirmed it, TFN tax withheld, and the pre-fill comparison (or that pre-fill wasn't supplied).

### When the result is withheld

A reader who sees interim tax next to tax withheld will subtract one from the other, even with a warning. So:
- Show tax withheld **only** in the evidence table (section 3), never in the ledger or beside interim tax.
- Don't add interim lines into a subtotal or "liability so far".
- Leave interim tax lines out of the message to the agent. Say what is missing and what it affects.

## 5. Missing facts, unresolved components and next questions
- Bullet list of gaps and blockers.
- The next **one to three** questions, formatted as in `question-bank.md`.

## 6. Proposed return-field mapping (optional)
Include it only where the correct year's official ATO instructions, or the agent, confirm the label. Cite the instruction source. **Never invent item codes or labels.**

## 7. Review note for the agent
A brief list of what the agent must check before lodgement, for example: residency determination, final/tax-ready status of the income statement, deduction eligibility and substantiation, Medicare and private health facts, study-loan status, any ATO prefill differences, and client identity verification under TPB obligations.

Close with this caveat:

> READY FOR AGENT REVIEW is not a lodgement or correctness guarantee. Any estimate is before unverified ATO account adjustments or debt offsets and is not a promise of the eventual payment.
