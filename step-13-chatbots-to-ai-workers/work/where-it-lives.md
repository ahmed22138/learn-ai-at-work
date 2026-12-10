# Where the work ran and where it lives

Step 13, instruction 4. Written by Claude on 9 December 2026 (about 8:15 PM Pakistan time), in the Claude project thread "Write Step 13 ladder of receivables jobs".

## How this thread works (applies to all five briefs)

The work happened in three places at once:

- **The thinking ran somewhere else:** Claude (the model) runs on Anthropic's servers, and this thread's session runs in a cloud container, not on my computer.
- **The file work ran on this computer:** every file was read and written through the Claude desktop app's folder access to `D:\Bootcamp\learn-ai-at-work`. Claude's commands (reading the CSVs, adding up figures with a short script, writing the files) ran in a small Linux workspace that the desktop app runs on my computer, with only that folder connected.
- **The conversation is kept in Claude:** my prompts and Claude's replies are stored in this thread on claude.ai, not in my folder.

## The five briefs

| Brief | Where the work ran | Where the result is kept now |
| --- | --- | --- |
| 1. Credit limits total | Thinking on Anthropic's servers; the sum was worked out by a short script in the Linux workspace on this computer, reading `copperleaf/customers.csv` | A file in my folder: `work/briefs/01-credit-limit-total.md`. The one-line answer (198,500) is also in this chat |
| 2. Overdue sheet for Ben | Same; a script on this computer read `figures.csv` and built the spreadsheet | Files in my folder: `work/briefs/02-overdue.xlsx` and `02-overdue.md`. Not a download: it was written straight into the folder |
| 3. Due this week | Same; a filter on this computer read `figures.csv` (and `invoices.csv`, `payments-week-44.csv` to explain one figure) | A file in my folder: `work/briefs/03-due-this-week.md`, and a summary in this chat |
| 4. Westgate remittance | Same; read the email, `payments-week-44.csv` and `invoices.csv` on this computer | A file in my folder: `work/briefs/04-westgate-remittance.md`, and a summary in this chat |
| 5. Note for Rosa | Written by Claude from files `01` to `04` | A file in my folder: `work/briefs/05-note-for-rosa.md`. Not sent to anyone |

Each brief's answer to the check prompt was saved in its file too. For brief 5 the check prompt was also answered in this chat, and the same answers are in the file.

**Not in my folder:** the helper script Claude wrote for brief 2 (`b2.py`) is in the Linux workspace's own home folder, outside `D:\Bootcamp\learn-ai-at-work`. I can't see it, and it goes when the session ends. Only its result, the spreadsheet, was kept.

**Not on GitHub yet:** none of these files is committed, so for now they exist only on this computer. They reach my fork when I commit and push in GitHub Desktop.

## What would be lost if I deleted this thread

- **Kept:** all seven files (`work/ladder.md` and the six in `work/briefs/`), because they are in my folder on this computer. The Copperleaf files and step 02's `figures.csv` they came from are also still there.
- **Lost:** the conversation itself: the prompts as I sent them (brief 1 was sent twice), Claude's replies and summaries, and my choice on the question card to send the briefs one by one rather than run 2 to 5 from the README. Anything I only read in the chat and didn't copy into a file or `NOTES.md` would be gone.
- **Kept somewhere else:** the project's own memory notes, which Claude keeps for the whole project, would keep a short summary of what was done, but not the conversation.

## Next-day check (to fill in tomorrow)

In the main chat, ask for a fresh thread and give it only: `What did we find in the five briefs yesterday?`

- Date and time of the check: 
- What the fresh thread could tell me, and where it got it from (the files, or project memory?): 
- What it could not tell me: 
- So what survived: the files, the chat, or both? 
