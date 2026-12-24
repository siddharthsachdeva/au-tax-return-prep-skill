---
tags: [skill-creator]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash, WebFetch]
---

I'm a registered tax agent. This is a fictional demo case (DEMO-2026-014) for testing our AI workflow, so there's no client permission issue. The Google Drive connector isn't available here, so I've exported the client upload folder locally: treat the files below as its contents. Income year is 2025-26. My determinations: Australian resident for tax purposes for the full year, entitled to the full tax-free threshold. No private health insurance rebate adjustment. I've approved two deductions: working from home by the fixed-rate method for the hours in the log, and the union fees. The employer reimbursed nothing. I've confirmed with the client that this is their only employer. ATO pre-fill hasn't been supplied. Read-only, please: just put the review pack in a markdown file.

Prepare the draft return workings and the review pack.

Our practice's signed-off 2025-26 rates file is at practice-rates/2025-26.json. It's our internal file, not part of the client upload.

Input files: practice-rates/2025-26.json, 01_Client_Answers/questionnaire.md, 02_Employment_Income/income_statement_harbourview.md, 03_Deductions/hours_log.md, 03_Deductions/electricity_bill.md, 03_Deductions/internet_bill.md, 03_Deductions/union_fees_receipt.md
