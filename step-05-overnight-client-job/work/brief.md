# Brief: overnight statement pack for Copperleaf Supply (Step 05)

Draft only. Nothing in this job is sent, and nobody is contacted.

## Outcome

For every Copperleaf customer with an invoice past its due date on **Monday 2 November 2026**, write:

1. a **statement of the account**, and
2. where policy section 5.1 calls for one, **one draft for the highest stage the customer has reached**,

so that Rosa (Finance Manager) and Ben (Credit Controller) can check and sign them in the morning.

## Context

Read only these three files:

| File | What it gives you |
| --- | --- |
| `step-02-three-deliverables/work/claude/figures.csv` | Every open invoice on 2 November 2026: invoice, customer, dates, open amount, days overdue, age band. The only source for amounts and days overdue. |
| `copperleaf/customers.csv` | Customer name, credit limit and accounts email. No contact names. |
| `copperleaf/policies/credit-and-collections-policy.md` (version 4.0) | The reminder schedule and who does what. |

Rules for using them:

- **Date.** Everything is as of Monday 2 November 2026. Use the `days_overdue` column as it is. Do not count days from today's date.
- **Who is in the pack.** A customer is in the pack if at least one of their invoices has `days_overdue` above 0 and is not disputed. A customer whose only past-due invoice is disputed gets no file; list them under "Needs a person".
- **Highest stage.** For each customer, take their oldest past-due invoice that is not disputed and find the highest row of the 5.1 table it has reached (7, 21, 35, 45 or 60 days). That one stage sets the draft.
- **Disputes (6.2).** A disputed invoice appears on the statement marked "in dispute". It never appears in a reminder and never counts towards a stage. The customer's other invoices are still chased.
- **What to draft at each stage (5.1, 4.3, 11):**

| Stage | Draft | Who signs or acts |
| --- | --- | --- |
| Under 7 days | No draft. Statement only. | |
| 7 days | Friendly reminder email | Credit Controller |
| 21 days | Second reminder, with the statement attached | Credit Controller |
| 35 days | Call notes for a phone call to the accounts contact (not a letter) | Credit Controller |
| 45 days | Final notice letter, with a signature line for the Finance Manager | Finance Manager signs and sends (5.1, 11) |
| 60 days | Internal hold proposal (not a customer letter): proposed by the Credit Controller, for the Finance Manager to approve. If the credit limit is above 10,000, it says the Owner must be told the same day | Finance Manager approves (4.3, 11) |

## Format

Write everything in `step-05-overnight-client-job/work/statement-pack/`.

**One file per customer**, named `<customer_id>-<short-name>.md`, for example `C009-pocket-espresso.md`. In each file:

1. **Statement** (policy Appendix B), headed with the customer name and ID, "as of Monday 2 November 2026", and addressed to "<Customer name> accounts team" with their accounts email. A table of every open invoice for that customer in figures.csv: invoice, invoice date, due date, open amount, days overdue, and a status of "overdue", "not yet due" or "in dispute". Below it: the total balance, the amount overdue and the credit limit. Show amounts exactly as in figures.csv, with two decimals and no currency sign (no file names the currency).
2. **Draft** (if the stage calls for one), under a heading that starts **DRAFT, NOT SENT**. Its first line says the stage, the policy section it follows, and who signs or acts. It lists only the non-disputed overdue invoices.

**`index.md`** with:

- a table of every customer in the pack: customer ID, name, balance, amount overdue, highest stage (or "statement only"), the draft made, and the file name, with totals at the bottom;
- a section headed **Needs a person**;
- at the end, a run note: the time you finished, the files you read, and anything you weren't sure of.

## Constraints

- **Draft only.** Send nothing, email nobody, contact nobody.
- **Use only the three files above.** Don't use memory, other files, or the web. If something you need isn't in them, put it under "Needs a person".
- **No contact names (policy 10.2)**, no phone numbers and no bank details. Address every letter to the customer's accounts team.
- **Don't guess.** If anything doesn't fit the policy, or you aren't sure, write it under "Needs a person" instead.
- **Write only inside `step-05-overnight-client-job/work/statement-pack/`.** Don't change anything in `copperleaf/`, any `README.md`, or any other step's files. Never commit or push.

### Already known: list these under "Needs a person"

- **Riverside Deli (C010), INV-4220, 495.46.** Payment PAY-9037 (495.46, reference "OCT STATEMENT") may have paid it but is not matched yet. Draft the reminder, but put a note at the top of that file: do not release until a person rules on PAY-9037 (policy 5.2, 8.1).
- **Station Square Kiosks (C018).** Has a 120.00 overpayment held as unallocated, and an email asking for a refund to new bank details. Treat it as possible fraud for the Finance Manager the same day (8.1, 8.3, 9.4). Don't write to this customer about it.
- **Approved templates.** Policy 5.2 says reminders are drafted from approved templates, which aren't in these files. Say that every draft is plain wording to be moved onto the approved template.
- **Currency.** No file names it. Amounts are shown without a currency.
