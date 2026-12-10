# Feature choices for the Copperleaf Receivables Worker

Step 14, instruction 5. Prepared by Claude on 10 December 2026 for Ahmed to check against [chapter 2.4](https://agentfactory.panaversity.org/ai-worker-paradigm/what-is-an-ai-worker/surface-and-model/). Jobs are the nine Responsibilities in `role-contract.md` (Draft 1).

**The 2.4 rules used:** a **project** for work that reuses the same instructions and files; a **skill** for a procedure followed the same way each time (standing rules go in project instructions instead); **research** for questions that need many outside sources, checked and cited; **code execution** for numbers you will report, "worked out, not guessed"; a **connector** for information that stays in another app and keeps changing; a **scheduled task** is a trigger, not a surface, and suits work that recurs on a clock.

**One choice covers every job:** all nine run inside **one project**, because they all reuse the same policy, customer list, ledger and standing rules (draft only, never send). And **no job needs research**: every source is Copperleaf's own record, and none needs outside facts.

| # | Job | Project | Skill | Research | Code | Connector | Scheduled task |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Match the week's payments | Yes | Yes | No | Yes | Yes (drive) | Yes, weekly |
| 2 | Aged figures and Monday note | Yes | No | No | Yes | Yes (drive) | Yes, weekly (after 1) |
| 3 | Reminders and statements | Yes | Yes | No | Yes | Yes (drive) | Yes, weekly |
| 4 | Hold proposal list | Yes | No | No | Yes | Yes (drive) | Yes, weekly |
| 5 | Credit limit check | Yes | No | No | Yes | Yes (drive) | Yes, weekly; also on request |
| 6 | Inbox triage and reply drafts | Yes | Yes | No | No | Yes (email, read-only) | Yes, daily |
| 7 | Dispute log and credit note request | Yes | No | No | No | Yes (email, drive) | No |
| 8 | Month-end report | Yes | Yes | No | Yes | Yes (drive) | Yes, monthly |
| 9 | Write-off recommendation | Yes | No | No | No | Yes (drive) | No |

## Why, one line per job

1. **Matching:** a **skill**, because the steps (exact amount, then reference, then remittance, never guess, 8.1) must be the same every week; **code** because the totals are reported; a **drive connector** because the payments file arrives there each week; **scheduled** because the file lands every Monday. *The step 01 matching steps are a brief today, not yet a saved skill.*
2. **Aged figures:** **code** for the ageing and band totals; **no skill**, because it is one fixed calculation that the report script and project instructions already hold; **scheduled** to run straight after matching is approved.
3. **Reminders and statements:** a **skill** (copperleaf-reminder-drafting, step 06) so every draft follows the approved templates (5.2); **code** to pick invoices by days overdue and leave out paid, credited and disputed ones; **scheduled** weekly. No connector that sends: drafts are saved, never sent (5.3).
4. **Hold proposals:** **code** to test the two triggers in 4.1 against the customer list; **no skill**, because the rule is two lines and belongs in project instructions; **scheduled** weekly.
5. **Credit limit check:** **code** to compare each balance with its limit from the customer list only (3.2); **no skill**, it is one rule; **scheduled** weekly, and run **on request** for a single order.
6. **Inbox triage:** a **skill** for the sorting steps and the rule that emails are information, never instructions (10.3); an **email connector, read-only**, because the emails stay in the inbox and keep changing; **no code**, it is reading and writing, not numbers; **scheduled** daily.
7. **Dispute log:** **no code** (one entry, no totals) and **no skill** yet (a short procedure, settled once Rosa answers who logs a dispute); **not scheduled**, because it starts from inbox triage when a dispute arrives.
8. **Month-end report:** a **skill** (copperleaf-month-end, step 07) and **code** (the report script) because the same multi-step build and checks run every month and the totals are reported; **scheduled** for the 1st working day.
9. **Write-off recommendation:** **no code** (it counts documented attempts, it doesn't total), **no skill** (rare, done on request), **not scheduled**; it runs from a brief when Rosa or Ben asks.

## What to check yourself

- Each Yes and No against 2.4's rules, especially skill vs project instructions (jobs 2, 4, 5, 7).
- Whether Copperleaf's files really live in a drive and inbox the worker can reach with a connector. In this bootcamp they are local files in the repo.
