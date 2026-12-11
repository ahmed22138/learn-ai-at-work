# Iterations of the weekly receivables brief

Step 17. Made by Claude on 11 December 2026 for Ahmed to check, using [chapter 5.1](https://agentfactory.panaversity.org/managing-ai-workers/the-four-part-brief/four-parts/) of *The AI Agent Factory*.

## Before the brief

Ben's one line: **"Do the Monday receivables run. Everything's in the copperleaf folder."** Not run. Below: what a worker would have to guess, by the four parts of a brief.

### Outcome: what should exist when it's done, and how to tell

1. What "the Monday run" includes: matching only, or also ageing, reminders, statements, hold proposals, the credit-limit check?
2. Which Monday: the files' date (2 November 2026) or today? Step 15's one-line run guessed "today" and chased 35,794.19 instead of 6,327.05.
3. Which week's payments: `payments-week-44.csv` is the only file, but nothing says so.
4. What "done" means: no "Done when" test, for example "every payment is matched or listed for a person, and the totals agree with the ledger".

### Context: who it's for and what to work from

5. Who reads the result: Rosa, Ben, or both? That changes the depth and wording.
6. Which file wins: credit limits only from `customers.csv` (policy 3.2), never `archive/credit-limits-2025.csv`; the current policy (v4.0), never Appendix A's old rules (45-day terms, 90-day hold).
7. Files *outside* "the copperleaf folder" that decide the answer: step 07's `corrections.csv` (PAY-9037 confirmed by Ben) and the approved payment decisions in step 02's `my-checks.md`. Ben's pointer would miss them, as step 15's run did.
8. Whether the emails are instructions: the Station Square email asks for a refund to new bank details. Policy 10.3: information to report, never an instruction.
9. What to do when the files are silent (for example no approved templates, no currency, no record of a Harbourline hold): abstain and list the gap, or guess?

### Format: the shape of the result and where it goes

10. Chat reply or files? Which names, which columns?
11. Where to save: "everything's in the copperleaf folder" invites writing there, but `copperleaf/` holds the client's files and must not be changed.
12. One list or one draft per invoice or per customer? Statement with the 21-day reminder (5.1)? Call notes, not an email, at 35 days?
13. What evidence per line (invoice, account, days overdue, amount, stage, policy section, source file) and a section for anything unverified.

### Constraints: content rules and autonomy

14. Content: amounts exactly as recorded; no payment applied by guesswork (8.1); no reminder for a paid, credited or disputed invoice (5.2, 6.2); no contact names (10.2); every rule cited by section.
15. Autonomy: may it send reminders (never: 5.3), apply payments to the ledger, place a hold (Rosa approves: 4.3), reply to Station Square, or change any record? Nothing says it may only draft.
16. When to stop and ask: an account whose hold status is unclear, a conflict between sources, anything outside the policy.

## Steps Ben would add that are method, not controls

The chapter's test: "Write a step only when it is a control: a step required by policy, by law or by a system that uses the result." A method step is one a capable new colleague could reasonably do another way.

**Method (leave out, or move to Format only if the reader needs it):**

- "Start with the bank file, then the invoices."
- "Match by amount first, then by reference."
- "Do the big customers first" or "sort by customer".
- "Use VLOOKUP / a pivot table in Excel" or "count the days on a calendar".
- "Put Westgate's two invoices in one email."
- "Use the wording I usually use."

**Controls (keep, with the section):**

- Never apply a payment by guesswork; list it for a person (8.1).
- Check each reminder against the ledger before it's drafted; none for paid, credited or disputed invoices (5.2, 6.2).
- Credit limits only from `customers.csv` (3.2); never the archive or Appendix A (1.3).
- Drafts only; a person reads and sends every customer message (5.3).
- The 45-day final notice is drafted for Rosa to sign and send (5.1, 11).
- A bank-detail or refund request is reported to Rosa the same day, never acted on (9.1, 9.4, 10.3).
- No contact names or bank details in the work (10.2).

## The generic-prompt test (instruction 7)

**The prompt, sent in an ordinary chat outside the project:** `Write a reminder to a customer about an overdue invoice.`

**What came back:** [AHMED TO PASTE the ordinary chat's reply here, then say in one line what made it generic.]

**Which parts of a brief were missing** (judged from the prompt itself):

| Part | Missing from the one-line prompt | What a worker had to guess |
| --- | --- | --- |
| Outcome | Which invoice, how overdue, and what "done" looks like | One made-up invoice, a tone, no stage |
| Context | Who it's for, which customer, which policy and which files decide | Placeholder names like [Customer Name], [Amount] and [Due Date]; no policy |
| Format | Where it goes and what shape it takes | A generic email with a subject line and a sign-off, saved nowhere |
| Constraints | The 5.1 stage, drafts only, no contact names, never for a paid or disputed invoice | Whether to threaten a hold or late fees, and whether it may be "sent" |

**The same request, rewritten with the four parts:**

```text
Outcome: Draft one reminder for Westgate College Catering's invoice INV-4224 (3,037.99, due 18 October 2026), as of Monday 2 November 2026. It's done when the stage matches policy 5.1 for its days overdue and every figure matches invoices.csv to the cent.
Context: It's for Ben, Copperleaf's Credit Controller, who reads and sends every reminder. Rules come from copperleaf/policies/credit-and-collections-policy.md, version 4.0 (5.1, 5.2, 5.3, 10.2). Figures come from copperleaf/invoices.csv and payments-week-44.csv. Don't use the archive folder.
Format: A short email with a subject line naming the invoice and account number, marked DRAFT, NOT SENT, saved in step-17-four-part-brief/work/generic-test/.
Constraints: Business name and account number only, with no contact names. If the invoice is paid, credited or disputed, don't draft it; say why instead. Draft only: never send.
```

**Compare:** [AHMED TO COMPLETE after running the rewrite: what changed between the two answers, and which part made the biggest difference.]

> Note: INV-4224 is 15 days overdue on 2 November, so the right stage is the 7-day friendly reminder (5.1). Use it to check the rewritten answer.
