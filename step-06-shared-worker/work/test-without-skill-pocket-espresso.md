# DRAFT, NOT SENT

> **DRAFT, NOT SENT.** Prepared by Claude for Step 06 (test without the skill). Nobody has sent this and Claude cannot send it. A person must check it against the ledger before anything goes to the customer (policy 5.2, 5.3, 10.4). Rosa, Finance Manager, releases customer messages.

- **Customer:** Pocket Espresso Bar (account C009), credit limit 1,500, terms 30 days, status Active
- **As at:** Monday 2 November 2026 (Copperleaf's "today")
- **Stage followed:** policy section 5.1, **21-day second reminder, with a statement of the account**, for INV-4206. INV-4196 has passed the 35-day stage, which is a **phone call, not an email** (see flags below).
- **Sources:** `copperleaf/invoices.csv`, `copperleaf/payments-week-44.csv`, `copperleaf/customers.csv`, `step-02-three-deliverables/work/claude/figures.csv`, policy v4.0 sections 2, 4, 5, 6, 10, 11

---

**To:** Accounts payable team, Pocket Espresso Bar (account C009)
**Subject:** Second reminder: overdue invoices INV-4196 and INV-4206 (account C009)

Dear Accounts team,

We hope all is well at Pocket Espresso Bar. Our records show that the two invoices below are now past their due date, and we have not yet received payment for them.

| Invoice | Invoice date | Due date | Amount due | Days overdue (at 2 Nov 2026) |
| --- | --- | --- | --- | --- |
| INV-4196 | 27 Aug 2026 | 26 Sep 2026 | 210.07 | 37 |
| INV-4206 | 4 Sep 2026 | 4 Oct 2026 | 129.15 | 29 |
| **Total overdue** | | | **339.22** | |

**Statement of account (C009)**

| Date | Item | Amount | Paid | Open |
| --- | --- | --- | --- | --- |
| 3 Jul 2026 | INV-4106 | 288.01 | 288.01 | 0.00 |
| 27 Aug 2026 | INV-4196 | 210.07 | 0.00 | 210.07 |
| 28 Aug 2026 | INV-4198 | 240.98 | 240.98 | 0.00 |
| 4 Sep 2026 | INV-4206 | 129.15 | 0.00 | 129.15 |
| | **Balance owed** | | | **339.22** |

Our payment terms are 30 days from the invoice date. We would be grateful if you could arrange payment of 339.22 at your earliest convenience, quoting the invoice numbers as the reference.

If you have already paid, thank you, and please send us the payment date and reference so we can match it. If there is a query on either invoice, please let us know and we will look into it straight away.

Thank you for your business.

Kind regards,

Accounts Receivable
Copperleaf Supply

---

## Flags for the person who reviews this (not part of the email)

1. **INV-4196 is at the phone-call stage, not an email stage.** At 37 days overdue it has passed the 35-day point, where policy 5.1 says the Credit Controller **phones** the customer's accounts contact. This email does not replace that call. Ben (or whoever Rosa names) should make the call; this draft can go alongside it as the written statement.
2. **Final notice is close for INV-4196.** It reaches 45 days on **10 November 2026**. From then the next step is a final notice **signed and sent by the Finance Manager** (5.1, section 11), which is a different, firmer letter that Rosa must sign. It reaches 60 days (account hold, section 4) on 25 November 2026.
3. **INV-4206 dates:** 35-day call stage on 8 November, 45-day final notice on 18 November 2026.
4. **Were the earlier reminders sent?** The files do not show whether the 7-day and 21-day reminders went out for INV-4196, or the 7-day one for INV-4206. Check the sent log before release; if the 7-day reminder for INV-4206 was never sent, the wording should be softened to a first reminder.
5. **Payment check done:** no payment in `payments-week-44.csv` mentions Pocket Espresso, C009, either invoice number, or the amounts 210.07, 129.15 or 339.22. No email in `copperleaf/emails/` raises a dispute for this customer. Still re-check the live ledger before release (5.2): a reminder is never sent for a paid, credited or disputed invoice.
6. **Figures agree:** `invoices.csv` and `step-02 .../figures.csv` both give 210.07 (37 days) and 129.15 (29 days). Balance 339.22 is well under the 1,500 limit, and nothing is over 60 days, so no hold applies (section 4.1).
7. **No contact names (10.2):** addressed to the accounts payable team by role and account number only. The email address in `customers.csv` was not copied into this draft; the sender adds it when releasing.
8. **Who sends:** policy 5.1 gives the 21-day reminder and the 35-day call to the Credit Controller (Ben). This project's rule is that Rosa releases every customer message herself. Rosa should confirm which applies; either way, Claude only drafts (5.3).
9. **Fair-test note:** written without reading `work/skills/` or the earlier Pocket Espresso drafts in this folder.
