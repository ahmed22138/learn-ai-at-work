# First 10 percent: the weekly reminder run

Step 15, instruction 3. Written before the run, in my own words, using [chapter 3.2](https://agentfactory.panaversity.org/ai-worker-paradigm/the-10-80-10-operating-rhythm/first-10-percent/) of *The AI Agent Factory*. Worker: Copperleaf Receivables Worker (`role-contract.md`, Draft 1).

## 1. Intent: the outcome and why it matters

The AI should prepare an accurate list of payment reminders due that week for Ben to review. This matters because Rosa needs a reliable process, Ben needs to save time, and customers should receive correct and timely reminders based on Copperleaf's policy.

## 2. Scope

The worker should prepare reminders for all eligible Copperleaf customers due that week at the 7, 21, 35 and 45-day stages, using the latest checked figures as of Monday 2 November 2026.

It must exclude disputed invoices, accounts on hold, and the 60-day stage. It must not send reminders or contact customers.

It should use step-02 figures.csv, customers.csv, Copperleaf credit-and-collections policy version 4.0, and the approved Step 06 reminder skill. It must never use archived files or superseded policy versions.

## 3. Authority for this task

The worker may identify eligible customers and draft reminder emails for the 7, 21, 35 and 45-day stages using the approved data and policy. It may save its outputs and supporting evidence in work/rhythm-run/ without waiting for approval.

It must never send emails, contact customers, change invoice or customer records, approve credit decisions, or exceed the authority defined in the Role Contract. If a case is unclear or requires human judgment, it must stop and ask Ben.

## 4. Review contract

**What must be checked.** The worker must check each reminder against the correct overdue stage in policy section 5.1, verify that payments, credits and disputes are accounted for, and ensure all totals match the source figures.

**What evidence comes back.** For every reminder, it must provide the customer name, account number, invoice number, days overdue, amount outstanding, reminder stage, relevant policy section and source file.

**What counts as success.** The run is successful when Ben can verify every reminder against the source data and policy, with no incorrect customers, stages or amounts, and all required drafts or call notes ready for review.

**When the worker must stop and ask.** The worker must stop and ask Ben if data is missing or conflicting, an account's hold status is unclear, a policy rule does not cover the case, or any decision falls outside its authority. Harbourline's hold status must be clarified before proceeding with affected reminders.
