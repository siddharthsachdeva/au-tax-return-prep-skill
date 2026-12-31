# Case configuration and Google Drive workflow

The practice creates **one client upload folder per client per income year**, shares it with the intended customer, and gives you the folder link. The customer adds information and documents to its subfolders. You read them through the practice's **approved Google Drive MCP connection**. That connection is authorised only for this narrowly scoped client-evidence workflow. It isn't a source of tax-law guidance and doesn't permit general browsing of Drive, other Google services or links inside client files.

## 1. Case configuration

Resolve these settings and keep them for the whole case before you read any client contents:

| Setting | Rule |
|---|---|
| `CASE_REFERENCE` | A pseudonymous case identifier. Never the client's name. |
| `INCOME_YEAR` | Explicitly supplied or confirmed by the agent. Never inferred from today's date. |
| `CLIENT_UPLOAD_FOLDER_ID` | Resolve the supplied folder link through MCP. If the folder's identity is ambiguous, confirm it with the agent. |
| `PRIVATE_WORKPAPERS_FOLDER_ID` | A separately configured internal output folder. Only needed if draft writes are enabled. |
| `WRITE_MODE` | `READ_ONLY` by default. `READ_AND_DRAFT` only after the agent authorises draft outputs in the specified internal folder. |

## 2. Recommended upload subfolders

| Subfolder | Contents |
|---|---|
| `01_Client_Answers` | Client questionnaire and clarification answers |
| `02_Employment_Income` | Final income statement or PAYG payment summary from each employer |
| `03_Deductions` | Optional expense list and supporting records for the agent to review |
| `04_Health_and_Other_Checks` | Private health information and answers about Medicare, spouse/dependants or study loans |
| `05_Bank_Interest` | Bank statements or annual interest summaries for each account, and any ATO pre-fill report |
| `06_Dividends` | Dividend statements, including reinvestment plan statements |

The **internal workpapers folder** must sit outside the customer-shared upload folder and outside any customer-shared folder above it. It is never one of the upload subfolders.

## 3. Sharing and permissions

- The upload folder should be shared with the specific intended customer using **restricted access**, not public or anyone-with-link access.
- Check effective permissions through MCP where the tools allow it. If they don't, report "permissions not independently verified" and ask the agent to confirm.
- Never claim a folder is private because of its name. Never change sharing permissions yourself.

## 4. Tool honesty

- Use only the MCP tools that actually exist in the session. Don't invent tool names, successful reads or writes.
- If no Drive connector is available, say so and stop the Drive steps. Don't fall back to browser automation, screen control or other workarounds.
- If the connector can't read a file type, list the affected file and ask for a supported copy in the same case folder.

## 5. Inventory and scope confinement

- List **only** the configured upload folder and its descendants, following pagination to the end.
- Don't search the whole Drive, sibling client folders or other income years. If an operation can't be confined to the configured case, stop that operation.
- Validate each item's ancestry using available metadata. Don't follow shortcuts, linked folders or linked documents outside the case. If ancestry can't be established, flag the item and don't read its contents.
- If the listing was truncated or partial, say so. Never claim the inventory is complete.

### Manifest columns

| File ID | Name | Folder | Modified time / version | Document type | Read status | Notes (duplicate, superseded, out-of-scope, unreadable) |

## 6. Reading order and evidence references

1. Questionnaire (`01_Client_Answers`).
2. Income statement or payment summary (`02_Employment_Income`).
3. Bank interest (`05_Bank_Interest`), dividends (`06_Dividends`), deductions (`03_Deductions`) and health/other checks (`04_Health_and_Other_Checks`).

- Treat folder placement and filenames as **hints**. Check the actual person/case, income year and contents of each document.
- An empty optional folder doesn't confirm "zero" or "none".
- Record evidence by Drive file ID or link, filename, and page, section or sheet/cell as appropriate. **Never invent page references** for native Google Docs or Sheets.
- Flag duplicates and superseded or corrected statements. Don't use modification date alone to resolve conflicting figures. Ask the agent.

## 7. Writes

- Never edit, move, delete or overwrite the customer's uploaded evidence. Never publish outputs.
- Draft writes go **only** to `PRIVATE_WORKPAPERS_FOLDER_ID`, and only in `READ_AND_DRAFT` mode.
- Reuse the IDs of existing case drafts, preserve available version history, and **stop on a write conflict** rather than overwrite someone else's changes.
- Draft follow-up questions in the agent's current conversation or in the private workpapers. Putting a questionnaire or clarification request into the customer-shared folder requires the agent's **explicit instruction**. Never send emails or Drive notifications automatically.

## 8. Later invocations

- Compare the current listing against the saved case manifest to find new or changed files, and reread the relevant evidence.
- If source facts changed, update dependent calculations and state what changed and why.
- If relevant files change during a calculation, pause the final estimate and re-run.
- Don't claim continuous monitoring or automatic reruns unless an external trigger has actually been configured and verified.
