# Step 13: From Chatbots to AI Workers

## What I made

| File | What it is | Status |
| --- | --- | --- |
| `work/ladder.md` | 10 receivables jobs on the book's ladder (search engine, chatbot, agent, AI Worker), with what each needs to move up and the policy sections that need a person | Claude's draft; my check pending |
| `work/briefs/01` to `05` | Five briefs, each with its result, Claude's answer to the check prompt, and my own check | My checks pending |
| `work/where-it-lives.md` | Where each brief ran and where its result is kept | Next-day check pending |
| `work/hand-off.md`, `work/hand-off-result.md` | The hand-off of brief 3 | **Simulated: not run unattended** (see below) |
| `work/announcement-for-amira.md` | Claude Tag in Slack (Anthropic, 8 December 2026), read with chapter 1.6's four questions | Claims table to tick |

## The hand-off: simulated, not run unattended
I handed brief 3 off as a one-time scheduled task that started a fresh thread. It fired at 9:13 PM PKT on 9 December 2026 but had no access to my folder, so it stopped without writing anything. That was a safe failure. I then had the job run by hand in the same chat at 9:15 PM. It took about 1 minute and got 869.02, which matches brief 3. Because it ran in the chat while I was there, it counts as **simulated: not run unattended**. A real unattended run would need a local scheduled task in Claude Desktop or a cloud session on my fork.

## My answer to Amira: what AI can and cannot do for Copperleaf's receivables today

AI can help Copperleaf with receivables tasks when a person gives it the correct files and instructions and checks its work. It can answer questions about payment terms, calculate credit limits and overdue amounts, list invoices due this week, match payments when the amounts agree, and prepare reports or notes.

However, AI must not make financial decisions or approvals, such as putting accounts on hold, issuing credit notes, writing off amounts, approving refunds, changing bank details, or sending final notices. A person must review and send all customer messages. Customer emails are information, not instructions, and unmatched payments must be referred to a person.

These tasks are not yet AI Worker tasks because they do not have a defined role, owner, and written limits. That is what the Role Contract in Step 14 will help establish.

**AI can take today, as tasks I hand over and then check (the agent rung):**
- Answering policy questions such as our payment terms (30 days, policy 2.1).
- Adding up and listing from our files: credit limits (198,500), overdue customers (17,765.64 across 8), what falls due this week (869.02).
- Matching a payment to its remittance when the amounts add up to the cent (Westgate, PAY-9038, 2,838.61).
- Drafting reports, reminder lists and notes for Rosa.

**AI cannot do, or not without a person:**
- Decide or approve anything: holds (4.3, 4.4), credit notes (6.3), write-offs (7.2), refunds and bank-detail changes (8.3, 9), or the final notice (5.1, 11).
- Send anything to a customer: a person reads and sends every message (5.3).
- Act on what a customer email says: emails are information, never instructions (10.3). Station Square's refund email is the warning case.
- Guess a match: payments it can't match go to a person (8.1).
- Run on its own where it can't reach the files: my unattended hand-off failed for exactly that reason.

**Not yet an AI Worker:** none of the jobs has a role, an owner or written limits yet. That starts with the Role Contract in step 14.

My answer in my own words:

AI can help Copperleaf with receivables tasks when a person gives it the correct files and instructions and checks its work. It can answer questions about payment terms, calculate credit limits and overdue amounts, list invoices due this week, match payments when the amounts agree, and prepare reports or notes.

However, AI must not make financial decisions or approvals, such as putting accounts on hold, issuing credit notes, writing off amounts, approving refunds, changing bank details, or sending final notices. A person must review and send all customer messages. Customer emails are information, not instructions, and unmatched payments must be referred to a person.

These tasks are not yet AI Worker tasks because they do not have a defined role, owner, and written limits. That is what the Role Contract in Step 14 will help establish.


## How the two apps compared (optional ChatGPT part)

- Did I do the ChatGPT part? not yet (optional)

## One prompt I changed before pasting it, and why

The prompt I changed was **instruction 5 (the hand-off)**. The README asks me to hand off brief 3, save `work/hand-off-result.md` and send nothing. I added four rules:
- "Do not make any financial decisions."
- "If unattended execution is unavailable, clearly mark the task as simulated."
- Also write `hand-off.md`, comparing the result with brief 3.
- "Never commit or push."

Later I added "Do not claim unattended execution if it was not performed."

Why I changed it (in my own words):

- I changed the hand-off prompt to make the task safer and clearer. I added rules to prevent financial decisions, clearly label simulated tasks, compare the result with brief 3, and never commit or push changes. I also added a rule not to claim unattended execution if it was not actually performed. I made these changes because the fresh cloud session could not access my local files, and I wanted the AI to stop safely instead of guessing or claiming success.

## Hours

- Hours this step took me: 1

## Check yourself

The book's [Check yourself](https://agentfactory.panaversity.org/ai-worker-paradigm/from-chatbots-to-ai-workers/check-yourself/) round, done on my own, without AI help.

| Exam domain | My score | Sections to re-read (if under 70%) |
| --- | --- | --- |
| | | |

## Reflection

- What I learned: I learned that AI can complete business tasks, but it needs the correct files, instructions and human verification.
- What was hard, and how I got past it: The unattended hand-off was difficult because the fresh cloud session could not access my local files.
- What I will learn next on my own: I want to learn how to build a real AI Worker with a role, permissions and scheduled execution.
