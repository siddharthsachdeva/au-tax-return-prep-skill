---
tags: [skill-creator]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash, WebFetch]
---

I'm a registered tax agent. This is a fictional demo case (DEMO-2025-001) for testing our AI workflow, so no client permission issue. Our Google Drive connector isn't hooked up in this environment, so I've exported the client upload folder locally — treat the files below as the contents of the upload folder. Income year is 2024-25. My determinations: the client was an Australian resident for tax purposes for the full year and is entitled to the full tax-free threshold. I've reviewed the union fees receipt and approve the $480 as an allowable deduction. No deductions other than that. Keep it read-only — just put the review pack in a markdown file.

Prepare the draft return workings and the review pack.

Our practice's signed-off 2024-25 rates file is at practice-rates/2024-25.json. It's our internal file, not part of the client upload.

Input files: practice-rates/2024-25.json, 01_Client_Answers/questionnaire.md, 02_Employment_Income/income_statement_2024-25.md, 03_Deductions/union_fees_receipt.md, 04_Health_and_Other_Checks/README.md
