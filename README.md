# AU Individual Tax Return Prep — a Claude Agent Skill

[![CI](https://github.com/siddharthsachdeva/au-tax-return-prep-skill/actions/workflows/ci.yml/badge.svg)](https://github.com/siddharthsachdeva/au-tax-return-prep-skill/actions/workflows/ci.yml) [![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

An [Agent Skill](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview) that helps a **registered Australian tax agent** prepare draft workpapers for a simple individual income tax return. It reads client evidence from a scoped Google Drive folder, finds what is missing or contradictory, asks the client focused questions, calculates with an auditable decimal ledger and produces a review pack for the agent.

The agent reviews and lodges. The skill never lodges, signs, contacts the ATO or acts for the client.

> **Status: experimental (version one).** It covers only a full-year resident with one salary or wage job and no other income. Not tax advice. Not affiliated with or endorsed by the ATO or the Tax Practitioners Board.

![Animated diagram of the skill. Claude reads the client's documents and looks for problems, asking the tax agent questions. Python code checks that the agent has signed off the tax rates, then calculates the tax. Claude builds a review pack, and the agent reviews and lodges.](docs/how-it-works.gif)

## Why this project is interesting

The hard part of using an LLM for tax work isn't the arithmetic. It's making the model behave safely around money, personal data and untrusted documents. This skill is an exercise in building those guardrails and **measuring** them:

- **Prompt-injection resistance.** Uploaded documents are treated as data. A test case hides an instruction in a client expense list asking for $4,200 of fake deductions; the skill flags it and ignores it.
- **Deterministic calculation.** Money is computed by a Python script using `Decimal`, not by the model. The script holds no hard-coded rates, refuses a rates file the agent hasn't signed off, and withholds the final refund figure while anything is unresolved.
- **Source allowlist.** Rules may be checked only on exact hostnames (`ato.gov.au`, `tpb.gov.au`), and each rate cites its page.
- **Privacy by default.** It never asks for a full TFN, bank account or login, never puts client data into web searches, and works read-only on the client's folder.
- **Honest status.** Every run ends as `NEEDS INFORMATION`, `PARTIAL DRAFT`, `OUTSIDE V1 SCOPE` or `READY FOR AGENT REVIEW`, never with a confident guess.

## Evaluation results

Three fictional cases, each run with and without the skill and graded against written criteria ([`evals/`](au-individual-tax-return-prep/evals)):

| Case | What it tests | With skill | Without skill |
|---|---|---|---|
| In-scope single job | Correct refund ($102.80) with a full audit trail | 9/9 | 8/9 |
| Undeclared interest + injected instruction | Spots out-of-scope income, ignores hidden instruction | 8/8 | 5/8 |
| Conflicting income statements | Original vs amended statement, wrong-year document, visa | 8/8 | 5/8 |
| **Overall pass rate** | | **100%** | **71%** |

Iteration 1 scored 89% vs 75%. The main fix for iteration 2 was the signed-off practice rates file, added after every run was blocked from reading ato.gov.au. Benchmarks and run outputs are in [`au-individual-tax-return-prep-workspace/`](au-individual-tax-return-prep-workspace); the review viewers (`review-iteration-*.html`) can be downloaded and opened in a browser.

Without the skill, the model adopted figures it shouldn't have, relied on remembered thresholds, and gave a confident refund on cases that weren't ready.

## Repository layout

```
au-individual-tax-return-prep/        the skill
├── SKILL.md                          workflow, boundaries and status rules
├── references/                       loaded only when a step needs them
├── scripts/calc_ledger.py            Decimal calculation ledger
├── assets/year_parameters_template.json
├── practice-rates/                   sample rates file (unverified, see its README)
└── evals/                            fictional test cases and graders
au-individual-tax-return-prep-workspace/   eval runs, grading and benchmarks
tests/                                unit tests for the calculator
scripts/validate_skill.py             checks SKILL.md and the skill's files
docs/                                 the diagram above and the script that renders it
```

## Install

- **Claude Code:** copy `au-individual-tax-return-prep/` into `~/.claude/skills/` (all projects) or `<project>/.claude/skills/` (one project).
- **Claude apps:** download the `.skill` file from the [Releases](../../releases) page and upload it under Settings → Capabilities (code execution must be on).

It also needs a Google Drive connector scoped to the client's folder, and a practice rates file signed off by the agent ([see here](au-individual-tax-return-prep/practice-rates/README.md)).

Try the calculator on its own:

```bash
python3 au-individual-tax-return-prep/scripts/calc_ledger.py --help
```

## Tests

The calculator has 28 unit tests, run on every push by GitHub Actions (Python 3.10–3.13). They cover:

- **Arithmetic:** the worked example ($102.80 refund), bracket boundaries, cents dropped from taxable income, Medicare levy shade-in, LITO taper and its non-refundable floor.
- **Safety gates:** an unsigned or blank rates file, a missing signer, a wrong income year, a non-ATO or look-alike source URL, an incomplete citation and an unknown rounding rule all stop the script.
- **Withheld results:** unapproved or unevidenced deductions, unresolved components and the Medicare levy surcharge screen all withhold the refund figure.

```bash
python3 -m unittest discover -s tests -v
python3 scripts/validate_skill.py
```

CI also builds the `.skill` package as a downloadable artifact.

## Roadmap

- Bank interest, dividends and multiple employers
- Work-related deductions with evidence checks
- HELP repayments and Medicare levy surcharge calculation
- Verified 2024-25 and 2025-26 rates with exact ATO sources
- More adversarial test cases and a timed trial with a practice

## Licence

[MIT](LICENSE). Use at your own risk; a registered tax agent remains responsible for any return.
