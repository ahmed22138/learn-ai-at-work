# DRAFT, NOT SENT: Westgate College Catering, INV-4224 (Step 06 skill test, without the skill)

> **DRAFT, NOT SENT.** Prepared by Claude for checking. Nothing has been sent, emailed or messaged. Under the project rule, Rosa (Finance Manager) reads and releases every customer message herself (policy 5.3: a person reads and sends every customer message).

Run: fresh thread, 9 December 2026. No skill loaded. `work/skills/`, `skill-test.md` and earlier drafts in `work/` were not read.

## 1. What the records show

| Check | Source | Finding |
| --- | --- | --- |
| Invoice | `copperleaf/invoices.csv` | INV-4224, customer C019, dated 18 Sep 2026, due 18 Oct 2026 (30-day terms, policy 2.1), amount 3,037.99, paid 0.00, status Open |
| Customer | `copperleaf/customers.csv` | C019 Westgate College Catering, limit 15,000, 30-day terms, Active, contact role "Accounts payable" (no contact name used) |
| Payments | `copperleaf/payments-week-44.csv` | One Westgate payment, PAY-9038 (29 Oct, 2,838.61), referenced to INV-4256 and INV-4197. **Nothing references INV-4224.** |
| Emails | `copperleaf/emails/` | Only Westgate email is `04-westgate-remittance.md` (29 Oct), covering INV-4197 1,395.69 and INV-4256 1,442.92. No dispute, query or promise to pay about INV-4224 |
| Disputes | emails + invoice status | **No dispute on INV-4224.** The only dispute in the files is Brickyard Bistro, INV-4199 |
| Open items | `step-02-three-deliverables/work/claude/figures.csv` | INV-4224 open 3,037.99, 15 days overdue, band 1-30 |

## 2. Overdue stage, action and responsible role

- **As-of date:** Copperleaf's files are set on Monday 2 November 2026. Due 18 Oct 2026, so **15 days overdue** on 2 Nov.
- **Stage (policy 5.1):** past the 7-day point, not yet at 21 days. **Stage: 7 days, friendly reminder.**
- **Required action:** friendly reminder **email** (not a call, not a final notice, not a hold). Section 5.2: drafted, checked against the ledger before sending, and not sent because the invoice is not paid, credited or disputed.
- **Responsible role:** **Credit Controller** (policy 5.1). Project rule on top of that: Rosa, Finance Manager, releases all customer messages.
- **Next stage if still unpaid:** 21 days overdue on **8 Nov 2026**, second reminder with a statement of the account (Credit Controller).
- **Hold check (section 4):** not on hold. No invoice over 60 days overdue. Open balance 7,538.14 before PAY-9038, 4,699.53 if PAY-9038 is applied as the remittance says; both well under the 15,000 limit.

## 3. Draft email

> **DRAFT, NOT SENT. For Credit Controller to check against the ledger; Rosa releases.**

**To:** Westgate College Catering, accounts payable (address on file for C019)
**From:** Copperleaf Supply accounts
**Subject:** Reminder: invoice INV-4224, due 18 October 2026

Hello,

Thank you for your remittance of 29 October for invoices INV-4197 and INV-4256.

Our records show that invoice INV-4224, dated 18 September 2026, for **3,037.99**, was due on 18 October 2026 and is still unpaid. We would be grateful if you could arrange payment, or let us know if there is anything about this invoice we should look into.

If you have already made this payment, please send us the remittance details so we can match it, and accept our thanks.

Kind regards,

Credit Controller
Copperleaf Supply

## 4. Points for the person checking

1. **Date.** The stage uses Copperleaf's world date (2 Nov 2026). Counted from today's real date (9 Dec 2026) it would be 52 days overdue, the final-notice stage (45 days, Finance Manager signs). Confirm which date the test uses.
2. **PAY-9038.** The thank-you line assumes PAY-9038 is applied to INV-4197 and INV-4256 as the remittance says. If that has not been approved, remove the first paragraph.
3. **INV-4231** (941.00, due 24 Oct, 9 days overdue) is also at the 7-day stage. It is left out because the ask was INV-4224 only. The Credit Controller may want to add it.
4. **Roles.** Policy 5.1 says the Credit Controller sends 7-day reminders. The project rule says Rosa releases every customer message. Flagged, not changed.
5. **Nothing invented.** No contact name, phone number or bank detail used (policy 10.1, 10.2). The address is left as "on file".
