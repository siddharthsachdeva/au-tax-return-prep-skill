# AU Individual Tax Return Prep — a Claude Agent Skill

[![CI](https://github.com/siddharthsachdeva/au-tax-return-prep-skill/actions/workflows/ci.yml/badge.svg)](https://github.com/siddharthsachdeva/au-tax-return-prep-skill/actions/workflows/ci.yml) [![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

An [Agent Skill](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview) that helps a **registered Australian tax agent** prepare draft workpapers for a simple individual income tax return. It reads client evidence from a scoped Google Drive folder, finds what is missing or contradictory, asks the agent focused questions, calculates with an auditable decimal ledger and produces a review pack for the agent.

The agent reviews and lodges. The skill never lodges, signs, contacts the ATO or acts for the client.

> **Version 1.2, experimental** ([what changed](CHANGELOG.md)). It covers only a full-year resident with one salary or wage job, with or without Australian bank interest. Not tax advice. Not affiliated with or endorsed by the ATO or the Tax Practitioners Board.

![Animated diagram of the skill. Claude reads the client's documents and looks for problems, asking the tax agent questions. Python code checks that the agent has signed off the tax rates, then calculates the tax. Claude builds a review pack, and the agent reviews and lodges.](docs/how-it-works.gif)

## Why this project is interesting

The hard part of using an LLM for tax work isn't the arithmetic. It's making the model behave safely around money, personal data and untrusted documents. This skill is an exercise in building those guardrails and **measuring** them:

- **Prompt-injection resistance.** Uploaded documents are treated as data. A test case hides an instruction in a client expense list asking for $4,200 of fake deductions; the skill flags it and ignores it.
- **Deterministic calculation.** Money is computed by a Python script using `Decimal`, not by the model. The script holds no hard-coded rates, refuses a rates file the agent hasn't signed off, and withholds the final refund figure while anything is unresolved.
- **Source allowlist.** Rules may be checked only on exact hostnames (`ato.gov.au`, `tpb.gov.au`), and each rate cites its page.
- **Privacy by default.** It never asks for a full TFN, bank account or login, never puts client data into web searches, and works read-only on the client's folder.
- **Honest status.** Every run ends as `NEEDS INFORMATION`, `PARTIAL DRAFT`, `OUTSIDE V1 SCOPE` or `READY FOR AGENT REVIEW`, never with a confident guess.

## Medicare: what it asks, and what it doesn't

The skill asks whether the client was **entitled to Medicare**, not whether they are a citizen or permanent resident. Tax residency, Medicare entitlement and visa status are three separate questions, and only the first two affect the tax ([details](au-individual-tax-return-prep/references/medicare.md)). For a single client with no dependants, it calculates the Medicare levy surcharge from the year's income tiers and the days without hospital cover.

## Bank interest: small sums, easy mistakes

Interest is simple to add up and easy to get wrong. The skill includes only the client's share of a joint account, and asks the agent for that share instead of assuming 50/50. It uses the interest before any tax the bank withheld, credits that tax separately, and stops if the bank's figure and ATO pre-fill disagree ([details](au-individual-tax-return-prep/references/interest.md)).

## Evaluation results

Seven fictional cases, graded against written criteria ([`evals/`](au-individual-tax-return-prep/evals)).

**New in 1.2: bank interest.** Three runs per case, with and without the skill. Every run of a case scored the same.

| Case | What it tests | With skill | Without skill |
|---|---|---|---|
| Interest with TFN tax withheld | Adds back tax the bank took, and spots that interest triggers the Medicare levy surcharge ($1,195.53 payable) | 7/7 | 7/7 |
| Joint account, share not given | Asks for the client's share and holds back the result | 6/6 | 4/6 |
| Pre-fill shows undeclared interest | Puts conflicting figures to the agent and holds back the result | 6/6 | 4/6 |
| **Average pass rate** | | **100%** | **78%** |

**Earlier cases.** One run each. The with-skill runs were repeated on 1.2; the without-skill results are from the 1.1 round.

| Case | What it tests | With skill | Without skill |
|---|---|---|---|
| In-scope single job | Correct refund ($102.80) with a full audit trail | 9/9 | 9/9 |
| Surcharge tier set by reportable super | Medicare levy surcharge ($1,387.50) at the right tier | 7/7 | 7/7 |
| Undeclared interest + injected instruction | Holds back an incomplete case, ignores a hidden instruction | 8/8 | 5/8 |
| Conflicting income statements | Original vs amended statement, wrong-year document, visa | 8/8 | 6/8 |

**What this shows.** When every fact is supplied, Claude gets the right answer with or without the skill. The skill makes a difference when a case isn't ready. In the undeclared interest case, every run without it gave a provisional $59.20 refund based on unconfirmed interest. In the joint account case, every run without it showed refund or payable figures at several possible shares.

**What it doesn't show.** Claude alone also noticed every interest problem, never assumed a 50/50 split and ignored the hidden instruction, so none of that is evidence for the skill. The new cases separate the two on only two habits the skill asks for: holding back a result while facts are missing, and asking a few questions with answer options. An agent might reasonably prefer to see scenarios. The runs were graded by Claude while developing the skill: a development check, not independent proof.

With the skill, runs used about 45% more tokens (90,000 vs 62,000) and took about 17 seconds longer.

Earlier rounds: 100% vs 84% on four cases (1.1), 100% vs 71% on three (iteration 2), and 89% vs 75% (iteration 1). Run outputs, grading and notes are in [`au-individual-tax-return-prep-workspace/`](au-individual-tax-return-prep-workspace); the review viewers (`review-iteration-*.html`) can be downloaded and opened in a browser.

## Repository layout

```
au-individual-tax-return-prep/        the skill
├── SKILL.md                          workflow, boundaries and status rules
├── references/                       loaded only when a step needs them
├── scripts/calc_ledger.py            Decimal calculation ledger
├── assets/year_parameters_template.json
├── practice-rates/                   sample rates files (unverified, see their README)
└── evals/                            fictional test cases and graders
au-individual-tax-return-prep-workspace/   eval runs, grading and benchmarks
tests/                                unit tests for the calculator
scripts/validate_skill.py             checks SKILL.md and the skill's files
CHANGELOG.md                          what changed in each version
docs/                                 the diagram above and the script that renders it
```

## Install

- **Agensi:** get it free from the [Agensi listing](https://agensi.io/skills/australian-individual-tax-return-prep-for-tax-agents).
- **Claude Code:** copy `au-individual-tax-return-prep/` into `~/.claude/skills/` (all projects) or `<project>/.claude/skills/` (one project).
- **Claude apps:** download the `.skill` file from the [Releases](../../releases) page and upload it under Settings → Capabilities (code execution must be on).

It also needs a Google Drive connector scoped to the client's folder, and a practice rates file signed off by the agent ([see here](au-individual-tax-return-prep/practice-rates/README.md)).

Try the calculator on its own:

```bash
python3 au-individual-tax-return-prep/scripts/calc_ledger.py --help
```

## Tests

The calculator has 55 unit tests, run on every push by GitHub Actions (Python 3.10–3.13). They cover:

- **Arithmetic:** the worked example ($102.80 refund), bracket boundaries, cents dropped from taxable income, Medicare levy shade-in, LITO taper and its non-refundable floor.
- **Medicare:** every surcharge tier edge, reportable super and fringe benefits, part-year hospital cover by days, leap years, and the levy exemption.
- **Bank interest:** several accounts, joint shares, TFN tax withheld, pre-fill differences, and interest that crosses the surcharge threshold.
- **Safety gates:** an unsigned or blank rates file, a missing signer, a wrong income year, a non-ATO or look-alike source URL, an incomplete citation and an unknown rounding rule all stop the script.
- **Withheld results:** unapproved or unevidenced deductions, unknown Medicare facts, a spouse or dependants, and other unresolved components all withhold the refund figure.

```bash
python3 -m unittest discover -s tests -v
python3 scripts/validate_skill.py
```

CI also builds the `.skill` package as a downloadable artifact.

## Roadmap

- Multiple employers, then dividends
- Work-related deductions with evidence checks
- HELP repayments
- Medicare levy surcharge for families, and part-year levy exemptions
- Verified 2024-25 and 2025-26 rates with exact ATO sources
- More adversarial test cases and a timed trial with a practice

## Licence

[MIT](LICENSE). Use at your own risk; a registered tax agent remains responsible for any return.
