# DRAFT, NOT SENT

> **DRAFT, NOT SENT.** Prepared by Claude using the `copperleaf-reminder-drafting` skill (Step 06, instruction 6 "with the skill" test). Nothing has been sent, and Claude will not send it or contact the customer. Rosa, Finance Manager, reads the draft and releases it herself, outside this worker (skill step 6; policy 5.3, 10.3).

- **Customer:** Pocket Espresso Bar, account C009 (credit limit 1,500, terms 30 days, Active)
- **Today (Copperleaf files):** Monday 2 November 2026
- **Requested by:** Ben (Credit Controller), in the project thread

## Step 1: Open and not disputed?

| Invoice | Invoice date | Due date (30 days) | Amount | Paid | Open | invoices.csv | figures.csv | Payment in week 44? | Dispute? |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| INV-4196 | 27 Aug 2026 | 26 Sep 2026 | 210.07 | 0.00 | 210.07 | Open | 210.07, 37 days | None found | None found |
| INV-4206 | 4 Sep 2026 | 4 Oct 2026 | 129.15 | 0.00 | 129.15 | Open | 129.15, 29 days | None found | None found |

Both invoices are still open, so both are chased (policy 6.2). INV-4106 and INV-4198 on this account are fully paid and are not included.

## Steps 2 and 3: Days overdue and stage (section 5.1)

| Invoice | Days overdue | Highest stage reached | Action | Who acts (5.1) |
| --- | --- | --- | --- | --- |
| INV-4196 | 37 | **35 days: phone call** | Call the customer's accounts contact. **Call notes below, not an email.** | Credit Controller |
| INV-4206 | 29 | **21 days: second reminder, with a statement** | Email below, with the statement of the account | Credit Controller |

Next stages: INV-4196 reaches the 45-day final notice (signed by the Finance Manager) on 10 Nov 2026 and the 60-day hold on 25 Nov 2026. INV-4206 reaches the 35-day call on 8 Nov 2026 and the 45-day final notice on 18 Nov 2026. No invoice is over 60 days and the balance (339.22) is under the limit, so no hold is due (section 4.1).

---

## Draft A: Call notes for INV-4196 (35-day stage, Credit Controller)

*Plain wording; move onto the approved call template before use (5.2).*

- **Who to call:** Pocket Espresso Bar's accounts payable team, on the number already on file (account C009). No contact name in this draft (10.2).
- **Purpose:** Invoice INV-4196, 210.07, due 26 September 2026, now 37 days overdue.
- **Points to cover:**
  1. Confirm they have received INV-4196 and ask whether there is any query on it.
  2. Ask when payment of 210.07 will be made, and ask them to quote INV-4196 as the reference.
  3. Mention that INV-4206 (129.15, due 4 October 2026) is also overdue, and that a second reminder with a statement is being sent for it.
  4. If they say it has already been paid, ask for the payment date and reference so it can be matched.
  5. If they raise a dispute, log it within 2 working days with the reason and evidence (6.1), and stop chasing INV-4196 (6.2).
- **Record after the call:** date, what was agreed, promised payment date.
- **Do not** accept any change of bank or contact details on the call (section 9).

---

## Draft B: Second reminder email for INV-4206 (21-day stage, Credit Controller)

*Plain wording; move onto the approved second-reminder template before sending (5.2).*

**To:** Accounts payable team, Pocket Espresso Bar (account C009)
**Subject:** Second reminder: invoice INV-4206, 129.15, due 4 October 2026

Dear Accounts team,

We hope all is well. Our records show that invoice **INV-4206** for **129.15**, due on **4 October 2026**, has not yet been paid and is now 29 days overdue.

Our payment terms are 30 days from the invoice date. We would be grateful if you could arrange payment as soon as possible, quoting INV-4206 as the reference.

A statement of your account is below for your reference.

**Statement of account, C009, as at 2 November 2026**

| Date | Invoice | Due date | Amount | Paid | Open |
| --- | --- | --- | --- | --- | --- |
| 3 Jul 2026 | INV-4106 | 2 Aug 2026 | 288.01 | 288.01 | 0.00 |
| 27 Aug 2026 | INV-4196 | 26 Sep 2026 | 210.07 | 0.00 | 210.07 |
| 28 Aug 2026 | INV-4198 | 27 Sep 2026 | 240.98 | 240.98 | 0.00 |
| 4 Sep 2026 | INV-4206 | 4 Oct 2026 | 129.15 | 0.00 | 129.15 |
| | | | | **Balance owed** | **339.22** |

If you have already paid, thank you, and please send us the payment date and reference so we can match it. If you have any query about this invoice, please let us know and we will look into it straight away.

Kind regards,

Accounts Receivable
Copperleaf Supply

---

## Before you hand it over

**Files used:**
- `copperleaf/policies/credit-and-collections-policy.md` (v4.0: sections 2, 4, 5, 6, 9, 10, 11, Appendix A)
- `copperleaf/invoices.csv`
- `copperleaf/payments-week-44.csv` (searched for C009, the name, both invoice numbers and the amounts 210.07, 129.15, 339.22: no match)
- `copperleaf/customers.csv` (C009 terms, limit, status, contact role; the email address was not copied here)
- `copperleaf/emails/` (no dispute or message from this customer)
- `step-02-three-deliverables/work/claude/figures.csv` (agrees: 210.07 at 37 days, 129.15 at 29 days)

**Could not check:**
- Whether the earlier 7-day and 21-day reminders were actually sent for INV-4196, or the 7-day one for INV-4206. There is no sent log in the files. If INV-4206's 7-day reminder never went out, Draft B should be softened to a first reminder.
- Any payment received after week 44, or credit notes, which are not in these files. Re-check the live ledger before release (5.2).
- The customer's phone number on file, which is not in the files given to the AI (by design, 10.1 and 10.2).

**Notes for the reviewer:**
- The skill drafts one invoice at a time. Ben asked for the account, so this file holds one draft per open invoice, each at its own stage.
- Policy 5.1 names the Credit Controller for both actions here. The project rule, and the skill, say Rosa releases every customer message. Rosa should confirm how the two fit.
- Fair-test note: this ran in the same thread as the "without the skill" test (`test-without-skill-pocket-espresso.md`), so Claude already knew this account. The skill was loaded and followed, but this isn't a clean fresh-thread comparison.
