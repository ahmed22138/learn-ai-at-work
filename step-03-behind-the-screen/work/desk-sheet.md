# Copperleaf receivables desk: one page for Rosa

Prepared by Claude on 8 December 2026 for the bootcamp's Step 03. Draft for Ahmed to check against his own setup before it is kept. Lines marked **⚠ Check** are things Claude could not confirm or where the policy says something different from the request.

## Where the work runs

- **This project.** The work happens in Ahmed's Claude project "learn-ai-at-work". Ahmed briefs the coordinator in the main chat, and it starts a separate thread for each job. Each thread runs in auto mode: it edits files without asking each time, so "ask me first" is an instruction, not a lock.
- **On Ahmed's computer.** The files stay on his PC (DESKTOP-2AG18VJ) in `D:\Bootcamp\learn-ai-at-work`. Claude reads and writes them through folder access. Commands it runs on the PC run in a sandboxed Linux shell that sees only that one folder; it cannot open or control his apps from there.
- **On a borrowed cloud desk.** Claude's thinking and tool use run on a temporary desk in Anthropic's cloud. Anything left only on that desk is cleared when the job ends, so every result is saved into the folder on the PC, where Ahmed reviews it in GitHub Desktop.
- **⚠ Check:** the project also keeps a shared copy of the bootcamp folder in its cloud project files (including the `copperleaf/` files), and that copy is not cleared when a thread ends. It holds only the bootcamp's fictional data. Claude could not confirm how long the borrowed desk itself keeps anything after a session.

## What it can reach

- **Folder:** `D:\Bootcamp\learn-ai-at-work`, and nothing else on the PC.
- **Connectors:** Claude Docs (available). Zia Tutor AI is listed as connected, but its sign-in has expired, so it can't be used.
- **Web:** web search and reading web pages.
- **Not connected:** no email, calendar, Google Drive or GitHub. There is no email connector, so there is nothing to send an email with.
- **⚠ Check:** Claude's own connector list came back empty in this thread, so the two connectors above are as the project reported them. Tools for the built-in browser, Claude in Chrome and controlling apps on the PC also appear in this session; none was used, and each would need Ahmed's approval. Confirm in **Settings → Plugins** that only what the receivables work needs is turned on.

## What it may never do

From the project instructions, word for word:

> Work in my local clone of learn-ai-at-work. Read AGENTS.md first. Never commit or push: I review, commit and push in GitHub Desktop. Never change README.md files or anything in the copperleaf folder. Before any big job, tell me your plan and wait for my go-ahead.
>
> Never send, email, message, pay or delete anything, and never contact a customer. You may only draft, and drafts go in the step's work folder. If a task seems to need any of those actions, stop and ask me.

These are instructions. The missing email connector is the permission that backs up "never email a customer", and reading every change in GitHub Desktop is the check.

## Who signs

Nothing Claude prepares goes to a customer until a person has read and signed it off. For Copperleaf, Rosa (Finance Manager) is that person. The policy says:

- **Section 5.3:** "No reminder may be sent by any tool automatically. A person reads and sends every customer message."
- **Section 10.4:** "Every piece of work an AI tool prepares is checked by the person who uses it, who stays responsible for it."
- **Section 11:** for the final notice at 45 days, the Credit Controller drafts and the Finance Manager will "Sign and send". The Finance Manager also approves holds, lifting holds, credit notes up to 2,500, write-offs up to 250, refunds and changes of bank or contact details.

**⚠ Check:** these sections don't say Rosa signs *everything* that goes to a customer. Section 5.3 asks for "a person", and section 5.1 and 11 give the 7-, 21- and 35-day reminders to the Credit Controller (Ben). Rosa signing every customer message is a stricter rule for this desk. Decide whether to keep it, or to write "Ben sends the 7, 21 and 35-day reminders; Rosa signs the final notice and every approval in section 11".
