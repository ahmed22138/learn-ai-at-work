# Record of the weekly reminder run

Step 15, instruction 4 (the middle 80 percent). Run by Claude, acting as the Copperleaf Receivables Worker, on 10 December 2026 (about 8:10 to 8:25 PM UTC), as of Monday 2 November 2026, following `step-15-operating-rhythm/work/first-10.md` as written. Draft only: nothing was sent, no customer was contacted, nothing was committed.

## Files read

| File | Why |
| --- | --- |
| `step-15-operating-rhythm/work/first-10.md` | The brief: intent, scope, authority, review contract |
| `step-15-operating-rhythm/work/role-contract.md` | To stay inside the worker's authority |
| `step-02-three-deliverables/work/claude/figures.csv` | Open invoices, amounts and days overdue (scope: "step-02 figures.csv") |
| `copperleaf/customers.csv` | Customer names, credit limits and account status |
| `copperleaf/policies/credit-and-collections-policy.md` (version 4.0) | Section 5.1 stages, 5.2, 5.3, 4.1 hold triggers, 6.2 disputes, 8.1, 10.2 |
| `step-06-shared-worker/work/skills/copperleaf-reminder-drafting/SKILL.md` | The reminder procedure named in the scope |
| `step-06-shared-worker/work/skill-approval.md` | To check whether the skill is approved (it isn't; see "Not sure") |
| `copperleaf/invoices.csv` | To check each invoice is still open, unpaid, uncredited and not disputed (review contract) |
| `copperleaf/payments-week-44.csv` and `step-01-first-whole-job/work/claude/payment-matches.csv` | To check no payment this week settles a listed invoice (review contract: "payments… accounted for") |

Not used: `copperleaf/archive/`, policy Appendix A, any other step's reminder list.

## Steps

1. Read `first-10.md` and the Role Contract. The task's authority (identify, draft, save in `rhythm-run/`) is within the contract.
2. Listed the 16 invoices in `figures.csv` that are past due on 2 November or reach 7 days overdue by Friday 6 November.
3. Placed each at the highest stage of 5.1 it has reached (7, 21, 35, 45, 60).
4. Applied the scope: left out INV-4199 (disputed) and INV-4141 (60-day stage). Checked the hold triggers in 4.1: no account is more than 10 percent over its limit; Harbourline meets the 60-days-overdue trigger.
5. Checked every remaining invoice against `invoices.csv` (all Open, 0.00 paid, no credit) and against this week's payments by reference, amount and payer.
6. **Stopped** on three cases, as `first-10.md` section 4 says (below), and made no drafts for them.
7. Drafted the 7 remaining reminders with the skill's steps: plain wording for the approved template, accounts team only, no contact names, "DRAFT, NOT SENT".
8. Re-added the totals: drafted 6,327.05 + stopped 9,502.56 + disputed 1,084.06 + 60-day 1,414.76 + under 7 days 521.27 = 18,849.70; with 18,028.55 not yet due, 36,878.25, which equals `figures.csv`.
9. Saved `reminder-list.md` and this record in `rhythm-run/`.

## Stopped for Ben

1. **Harbourline Hotels Group (C001): hold status unclear.** `first-10.md`: "Harbourline's hold status must be clarified before proceeding with affected reminders." `customers.csv` says "Active - under review"; INV-4141 (72 days) meets the 4.1 trigger, but no approved hold is recorded (4.3). All four Harbourline invoices in scope (INV-4161, INV-4193, INV-4207, INV-4238; 8,797.03) are held.
2. **35-day stage: email or phone call.** `first-10.md` section 3 allows "draft reminder emails for the 7, 21, 35 and 45-day stages". Policy 5.1 says the 35-day action is a phone call, and the skill says "draft call notes, not an email". The brief and the policy conflict, which is a stop condition ("data is missing or conflicting… a policy rule does not cover the case"). Affects INV-4196 (Pocket Espresso Bar) and INV-4193 (Harbourline).
3. **Riverside Deli INV-4220: may already be paid.** PAY-9037 (495.46, "OCT STATEMENT", 28 Oct) equals the invoice exactly but is still "needs a person" in step 01 (policy 8.1 forbids applying it by guesswork). A reminder for a paid invoice would break 5.2, so this is conflicting data.

## Not sure (went ahead, flagged for Ben)

- **"Due that week".** The brief doesn't define it. I used the highest stage reached by Monday 2 November, plus invoices reaching 7 days by Friday 6 November (INV-4237, marked "not before Wed 4 Nov"). INV-4245 reaches 7 days on Saturday 7 November, so I left it for next week.
- **The skill is not approved.** The scope names "the approved Step 06 reminder skill", but `skill-approval.md` says "APPROVAL STATUS: PENDING. Rosa has not reviewed or approved this skill." I followed its steps because they match policy 5.1 and 5.2, and section 3 lets the worker draft "using the approved data and policy". Ben or Rosa should confirm.
- **No approved templates in the files.** Policy 5.2 says reminders are drafted from the approved templates; none exist in the folder, so drafts are plain wording to be moved onto the template.
- **Whether earlier reminders were sent.** The 21-day draft for INV-4206 says "we sent a reminder earlier"; there is no sent log to confirm it.
- **Two Westgate reminders** (INV-4224, INV-4231) are separate drafts, one per invoice as the skill says; Ben may prefer one email.
- **Customer name in the evidence.** The review contract asks for the customer name; I used the business name only, never a contact name (10.2).

## Nothing done outside authority

No email sent, no customer contacted, no invoice or customer record changed, no hold or credit decision made. Only two files written, both in `step-15-operating-rhythm/work/rhythm-run/`.
