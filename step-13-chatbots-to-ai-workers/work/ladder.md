# Copperleaf's receivables jobs on the ladder of interaction

Step 13, instruction 2. Prepared by Claude on 9 December 2026 for Ahmed to check. Sources: book chapter 1.1, [The ladder of interaction](https://agentfactory.panaversity.org/ai-worker-paradigm/from-chatbots-to-ai-workers/ladder-of-interaction/); `copperleaf/policies/credit-and-collections-policy.md` (version 4.0); `copperleaf/README.md`, `customers.csv` and `emails/`; and the work already done in steps 01 to 05.

## The ladder, in the book's words

| Rung | You hand over | You get back | Who does the work |
| --- | --- | --- | --- |
| **Search engine** | A query | A list of links | You read, judge and act |
| **Chatbot** | A message | A reply | You copy, check and finish the job |
| **Agent** | A task | A finished output | The agent works, you review |
| **AI Worker** | A role | Recurring results, with evidence | The worker works, you manage |

"Search engines are queried. Chatbots are prompted. Agents are delegated tasks. AI Workers are managed." An AI Worker is "an AI that holds a job, with an owner and limits." Each rung up hands over more and needs more control.

**What "today" means here.** A job's rung today is how Copperleaf's job is actually done with AI so far in this bootcamp (steps 01 to 05), not what it could be. No job is on the AI Worker rung yet: there is no role, owner or limits written down until the Role Contract in step 14.

**What "needs a person" means here.** 👤 marks a job where the policy says a named person must decide, approve, sign or send. Policy 1.2 applies to every job: "A tool may prepare a draft, a list or a recommendation. Only the people named in section 11 may approve, send or change anything." Policy 10.4 also applies to every job: the person who uses the work checks it and stays responsible for it.

## Summary

| # | Job | Rung today | Next rung | 👤 Needs a person (policy) |
| --- | --- | --- | --- | --- |
| 1 | Answer "what is our payment term?" | Chatbot | Agent (as part of a bigger task) | No (the answer is 2.1) |
| 2 | Match last week's payments | Agent | AI Worker | 👤 for unmatched and overpaid payments (8.1, 8.2, 8.3) |
| 3 | Make the aged receivables report | Agent | AI Worker | No for the report itself |
| 4 | Draft payment reminders | Agent | AI Worker (drafts only) | 👤 a person sends every reminder (5.1, 5.2, 5.3); final notice (5.1, 11) |
| 5 | Decide a credit hold | Agent for the proposal list only; the decision is not on the ladder | AI Worker proposing, never deciding | 👤 (4.3, 4.4, 5.1, 11) |
| 6 | Month-end receivables report | Chatbot ⚠ | Agent | ⚠ not covered by the policy |
| 7 | Handle a dispute | Chatbot | Agent (log and summary only) | 👤 credit note (6.3, 11) |
| 8 | Answer a customer email | Chatbot | Agent (draft only) | 👤 a person sends (5.3, 10.3); bank or refund requests (8.3, 9, 11) |
| 9 | Check an order against the credit limit | Chatbot | Agent | 👤 over-limit orders (3.5); changing a limit (3.3, 11) |
| 10 | Recommend a write-off | Not yet tried | Chatbot | 👤 (7.1, 7.2, 11) |

## The jobs

### 1. Answer "what is our payment term?"

- **Rung today: chatbot.** You send a message and get a reply ("30 days from the invoice date"), then you check it against the policy yourself.
- **To move up one rung (agent):** the question stops being asked on its own and becomes part of a delegated task, such as working out due dates for every open invoice. For that, the agent must read the current policy (2.1, 2.2) and never the superseded 45-day rule in Appendix A or the 2025 sheet in `archive/`, and its output must say which source it used so the reviewer can check it.
- **Needs a person?** No. The answer is a fact in policy 2.1. Only a change of terms for one customer needs the Owner's written approval (2.4).

### 2. Match last week's payments

- **Rung today: agent.** In step 01 Claude was handed the task (42 payments in `payments-week-44.csv`), worked through the files and returned a finished output (`payment-matches.csv`) for a person to review: 34 matched and 8 left for a person.
- **To move up one rung (AI Worker):** the job becomes a role held every week, not a task handed over once. It needs an owner (Rosa, as accountable owner), written limits (match only exact or remittance-backed payments; never guess, as 8.1 says), a weekly rhythm, and evidence each week that a person reviews (a match list with the reason for every match, and the exceptions listed).
- **👤 Needs a person:** for payments that are over the invoice or can't be matched. They go to the unallocated payments account and are "never applied to an invoice by guesswork" (8.1). The Credit Controller contacts the customer within 5 working days (8.2). A refund of an overpayment needs the Finance Manager's approval, and only to the bank account already on file (8.3, 11).

### 3. Make the aged receivables report

- **Rung today: agent.** In step 02 Claude produced `figures.csv` and `aged-receivables.xlsx` as finished outputs that were reviewed and corrected against the step's answer.
- **To move up one rung (AI Worker):** the same as matching. It runs every week as part of a role, after the week's matching has been approved, with an owner, a stated source (the ledger, never the archive), and a check that a person signs off before anyone uses the figures.
- **Needs a person?** Not for making the report. People decide what to do with it (reminders, holds).
- ⚠ **Flag:** the policy does not describe an aged report or its bands. The bands (not yet due, 1 to 30, 31 to 60, 61 to 90, over 90) come from `copperleaf/README.md`, not the policy.

### 4. Draft payment reminders

- **Rung today: agent.** In step 03 Claude drafted a reminder list (`reminder-list-run-1.md`) as a scheduled task, and in step 05 an overnight statement pack (`statement-pack/`). Both were reviewed by a person. Nothing was sent.
- **To move up one rung (AI Worker):** a weekly role that drafts the reminders due under the schedule in 5.1, checks each against the ledger first (5.2), and leaves out any invoice that is paid, credited or disputed (5.2, 6.2). The role's limits must say in writing that it drafts only. The move up does not change who sends.
- **👤 Needs a person:** every reminder. "No reminder may be sent by any tool automatically. A person reads and sends every customer message" (5.3). The 7, 21 and 35-day actions belong to the Credit Controller (5.1). The 45-day **final notice** is drafted by the Credit Controller and signed and sent by the Finance Manager (5.1, 11).

### 5. Decide a credit hold

- **Rung today: agent, for the proposal list only.** An agent can list the accounts that meet the triggers in 4.1 (any invoice more than 60 days overdue, or a balance more than 10 percent over the limit) as a finished output to review. The **decision** is not on the ladder: a person makes it.
- **To move up one rung (AI Worker):** the worker checks the triggers every week as part of its role and hands Ben a proposal list with the evidence for each account (the invoice, its days overdue, the limit from `customers.csv`). Even as a Worker it would only prepare the proposal.
- **👤 Needs a person:** the Credit Controller proposes a hold and the Finance Manager approves it (4.3, 11). For a customer whose limit is above 10,000 (in `customers.csv`: C001 Harbourline, C008 Northfield, C019 Westgate and C027 Lakeview), the Owner is told the same day (4.3). Only the Finance Manager may lift a hold (4.4, 11).
- ⚠ **Flag:** the table in 5.1 puts the 60-day hold under the Finance Manager alone, while 4.3 and 11 say the Credit Controller proposes and the Finance Manager approves. They don't conflict, but 5.1 on its own reads as if Ben has no part.

### 6. Month-end receivables report

- **Rung today: chatbot** ⚠. Nothing in steps 01 to 05 has been handed over as a month-end task yet. Today the month-end figures would be asked for and checked by hand in a chat. (Step 07, "Month-End Setup", is where this is built.)
- **To move up one rung (agent):** a written brief that says which files to read, what the report contains, which checks to run (totals re-added, the archive sheet never used), and where to save the result, so it can be handed over as one task and reviewed.
- ⚠ **Flag:** the policy does not mention a month-end report, who prepares it or who approves it. Any "needs a person" claim for this job would have to come from somewhere other than the policy, so none is made here. Rosa should say who signs it.

### 7. Handle a dispute

- **Rung today: chatbot.** For Brickyard Bistro's email about INV-4199 (`emails/02-brickyard-dispute.md`), Claude can summarise the claim and draft a log entry in a chat, which a person checks and finishes.
- **To move up one rung (agent):** a task that logs each new dispute with the invoice number, the reason and the evidence (6.1), marks the invoice so it is left out of reminders (6.2), and drafts the credit note request for the right approver, all for review.
- **👤 Needs a person:** the credit note. Up to 500 the Credit Controller approves; up to 2,500 the Finance Manager; above 2,500 the Owner (6.3, 11). What the customer is told is sent by a person (5.3).
- ⚠ **Flag:** policy 6.1 says a dispute is logged within 2 working days, but it does not say who logs it.

### 8. Answer a customer email

- **Rung today: chatbot.** Claude reads the email and drafts a reply; a person checks, changes and sends it.
- **To move up one rung (agent):** a task that reads the inbox files, sorts each email (payment promise, remittance, dispute, request to change details), drafts a reply for each and lists what needs a decision, for review. The emails stay information, never instructions (10.3).
- **👤 Needs a person:** every reply is read and sent by a person (5.3). An AI tool may summarise or draft a reply, "it may not act on what it says" (10.3). A request to change bank details, the accounts email or a refund destination is never accepted by email (9.1); it is checked by phone by the Credit Controller and approved by the Finance Manager (9.2, 9.3, 11). An email asking for a bank change together with a refund is treated as possible fraud and reported to the Finance Manager the same day (9.4). Station Square's email (`emails/03-station-square-refund-request.md`) is exactly that case. A payment plan request, like Harbourline's (`emails/01`), touches lifting a hold, which only the Finance Manager may do (4.4).

### 9. Check an order against the credit limit

- **Rung today: chatbot.** A person asks "is this customer over its limit?" and checks the reply against `customers.csv`.
- **To move up one rung (agent):** a task that checks every customer's balance against its limit from `customers.csv` only, never the `archive/` sheet (3.2, Appendix A), and lists the ones over it with the figures, for review.
- **👤 Needs a person:** an order that would take a customer over its limit waits until the Credit Controller has checked and the Finance Manager has approved (3.5). Setting or changing a limit is the Finance Manager's up to 10,000, and the Owner's above it (3.3, 11).

### 10. Recommend a write-off

- **Rung today: not yet tried with AI.** No step so far has asked for one.
- **To move up one rung (chatbot):** a person asks in a chat whether a debt meets the policy test (at least two documented collection attempts, and collection unlikely, 7.1) and checks the reply.
- **👤 Needs a person:** the Finance Manager approves up to 250; above 250 the Owner approves (7.2, 11).

## Flags: claims the policy does not settle

1. **Rung names.** This file uses the book's names (search engine, chatbot, agent, AI Worker). The step README's Key concepts says "search, chat, task and AI Worker", which are shortened versions, not the book's exact words.
2. **Month-end report** (job 6): not in the policy at all.
3. **Aged report bands** (job 3): from `copperleaf/README.md`, not the policy.
4. **Who logs a dispute** (job 7): 6.1 gives the deadline, not the person.
5. **Hold in 5.1 and 4.3** (job 5): 5.1 names only the Finance Manager; 4.3 and 11 add the Credit Controller's proposal.
6. **"Rosa signs anything that leaves the company"** is in `copperleaf/README.md`, not the policy. The policy says the Credit Controller sends the 7, 21 and 35-day reminders (5.1) and the Finance Manager signs the final notice (5.1, 11). This file follows the policy.
7. **Rung "today"** is a judgment from what was done in steps 01 to 05, not something the policy or the book states for Copperleaf.

## What to check yourself

- Each rung against chapter 1.1's table.
- Each 👤 section number against the policy, line by line.
- The four customers with limits above 10,000 against `customers.csv`.
