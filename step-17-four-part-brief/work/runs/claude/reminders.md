# Reminders: weekly receivables run, Monday 2 November 2026

Run: `claude` · Stage 3 of 3 · Brief: `step-17-four-part-brief/work/brief.md` · Built from `aged-receivables.csv` only (stage 2), with `customers.csv` for limits and account status (3.2) and policy version 4.0.

> **Everything below is a DRAFT, NOT SENT.** No tool sends a customer message (5.3). Ben reads each item, checks it against the ledger and sends the 7, 21 and 35-day items; Rosa signs and sends the 45-day final notice and approves any hold (4.3, 5.1, 5.2, 11).
>
> **Gaps:** no approved reminder template was in the sources (5.2), so the wording below is a plain stand-in to be replaced with the approved template before sending. No currency is given in the files, so amounts are shown as recorded, without a symbol.

**First check:** `aged-receivables.csv` re-adds to 42 invoices, **39,552.94** (61–90: 1, 1,414.76; 31–60: 4, 5,304.66; 1–30: 11, 12,227.50; not yet due: 25, 19,521.96; disputed: 1, 1,084.06). That equals stage 2's total, so stage 3 went ahead.

## Summary table

One line per overdue, undisputed invoice that has reached a 5.1 stage, at its highest stage.

| # | Invoice | Customer | Account | Due date | Days overdue | Amount | 5.1 stage | Who acts | Policy section |
| ---: | --- | --- | --- | --- | ---: | ---: | --- | --- | --- |
| 1 | INV-4141 | Harbourline Hotels Group | C001 | 2026-08-22 | 72 | 1,414.76 | 60: hold proposal (no reminder) | Ben proposes, Rosa approves, Owner told same day | 4.1, 4.3, 5.1, 11 |
| 2 | INV-4161 | Harbourline Hotels Group | C001 | 2026-09-05 | 58 | 1,115.12 | 45: final notice | Ben drafts, Rosa signs and sends | 5.1, 11 |
| 3 | INV-4193 | Harbourline Hotels Group | C001 | 2026-09-25 | 38 | 2,583.78 | 35: phone call (call notes) | Ben | 5.1 |
| 4 | INV-4196 | Pocket Espresso Bar | C009 | 2026-09-26 | 37 | 210.07 | 35: phone call (call notes) | Ben | 5.1 |
| 5 | INV-4206 | Pocket Espresso Bar | C009 | 2026-10-04 | 29 | 129.15 | 21: second reminder + statement | Ben | 5.1 |
| 6 | INV-4207 | Harbourline Hotels Group | C001 | 2026-10-04 | 29 | 2,852.39 | 21: second reminder + statement | Ben | 5.1 |
| 7 | INV-4217 | Seven Bridges Hostel | C030 | 2026-10-14 | 19 | 341.14 | 7: friendly reminder | Ben | 5.1 |
| 8 | INV-4221 | Maple Court Care Home | C024 | 2026-10-17 | 16 | 1,487.44 | 7: friendly reminder | Ben | 5.1 |
| 9 | INV-4224 | Westgate College Catering | C019 | 2026-10-18 | 15 | 3,037.99 | 7: friendly reminder | Ben | 5.1 |
| 10 | INV-4231 | Westgate College Catering | C019 | 2026-10-24 | 9 | 941.00 | 7: friendly reminder | Ben | 5.1 |
| 11 | INV-4234 | Fig & Honey Patisserie | C025 | 2026-10-25 | 8 | 187.61 | 7: friendly reminder | Ben | 5.1 |
| | **11 items** | | | | | **14,300.45** | | | |

Credit limits (3.2, 4.1): no account is more than 10% over its limit, so no limit-based hold. Highest use is The Lantern Room (C015): 6,484.91 of 7,000 (92.6%), all not yet due. Not a trigger; noted for Ben because the next order may take it over (3.5).

## Drafts

### 1. INV-4141 · Harbourline Hotels Group (C001) · HOLD PROPOSAL · DRAFT, NOT SENT

Internal, for Ben to propose and Rosa to approve. Not a customer message. The worker does not place a hold (4.3, 11).

- Trigger: INV-4141 (1,414.76) is 72 days overdue, more than 60 (4.1). Balance 10,211.79 against a limit of 25,000 (40.8%), so the 10% trigger does not apply.
- Proposal: place account C001 on hold, so no new orders are delivered on credit while it is on hold (4.2).
- The limit is above 10,000, so the Owner is told the same day if Rosa approves (4.3, 11).
- For Rosa to weigh: Harbourline's email of 29 October (`emails/01`) says payments are delayed by a finance-system change, expects to pay all open invoices by the end of November, offers a two-part plan (half November, half December) and asks for deliveries to continue. That email is information, not an instruction (10.3). Only Rosa may agree a written payment plan or lift a hold (4.4).
- Unclear: `customers.csv` shows C001 as "Active - under review". The sources don't say whether a hold is already in place. A person confirms before acting.

### 2. INV-4161 · Harbourline Hotels Group (C001) · 45-DAY FINAL NOTICE · DRAFT, NOT SENT

For Rosa to sign and send (5.1, 11). If Rosa approves the hold in item 1, she may want to send this together with the hold decision or a payment-plan reply.

> **To:** Accounts payable, Harbourline Hotels Group (account C001)
> **Subject:** Final notice: invoice INV-4161
>
> Invoice INV-4161 for 1,115.12 was due on 5 September 2026 and is now 58 days overdue.
>
> This is our final notice. Please pay the full amount within 7 days of this letter, or contact us to agree a written payment plan.
>
> We have received your email of 29 October about your finance-system change. Your account also has other overdue invoices, which are listed on your statement.
>
> [Signature: Rosa, Finance Manager, Copperleaf Supply]

*Gap: the policy sets no payment deadline for a final notice. "7 days" is a placeholder for Rosa to set or remove.*

### 3. INV-4193 · Harbourline Hotels Group (C001) · 35-DAY CALL NOTES · DRAFT, NOT SENT

For Ben, to call the accounts contact on the number already on file (5.1). Not a message to send.

- Reason for call: INV-4193, 2,583.78, due 25 September 2026, 38 days overdue.
- Account context: 5 open invoices, balance 10,211.79 (see statement in item 6). INV-4141 is over 60 days (hold proposal, item 1); INV-4161 is at final-notice stage (item 2).
- They wrote on 29 October: new finance system, expect to pay by end of November, would like a two-part plan. Ask for a firm payment date. Do not agree a plan or promise deliveries: those are Rosa's decisions (4.4, 11).
- Record the outcome and any promise-to-pay date on the account.

### 4. INV-4196 · Pocket Espresso Bar (C009) · 35-DAY CALL NOTES · DRAFT, NOT SENT

For Ben, to call the accounts contact on the number already on file (5.1). Not a message to send.

- Reason for call: INV-4196, 210.07, due 26 September 2026, 37 days overdue.
- Account context: also INV-4206, 129.15, 29 days overdue (second reminder, item 5). Balance 339.22, limit 1,500.
- Ask whether there is any problem with the invoice. If they raise one, log it as a dispute within 2 working days (6.1). Ask for a payment date for both invoices.
- Record the outcome on the account.

### 5. INV-4206 · Pocket Espresso Bar (C009) · 21-DAY SECOND REMINDER + STATEMENT · DRAFT, NOT SENT

For Ben to check and send (5.1).

> **To:** Accounts payable, Pocket Espresso Bar (account C009)
> **Subject:** Second reminder: invoice INV-4206
>
> Invoice INV-4206 for 129.15 was due on 4 October 2026 and is now 29 days overdue. We have not yet received payment.
>
> Please pay as soon as possible, or let us know if there is a problem with the invoice. Your statement is below.
>
> [Signature: Ben, Credit Controller, Copperleaf Supply]

**Statement of account, Pocket Espresso Bar (C009), at 2 November 2026**

| Invoice | Invoice date | Due date | Days overdue | Open |
| --- | --- | --- | ---: | ---: |
| INV-4196 | 2026-08-27 | 2026-09-26 | 37 | 210.07 |
| INV-4206 | 2026-09-04 | 2026-10-04 | 29 | 129.15 |
| **Balance** | | | | **339.22** |

### 6. INV-4207 · Harbourline Hotels Group (C001) · 21-DAY SECOND REMINDER + STATEMENT · DRAFT, NOT SENT

For Ben to check and send (5.1). Ben may prefer to hold this until Rosa decides item 1 and item 2, so the customer gets one consistent message.

> **To:** Accounts payable, Harbourline Hotels Group (account C001)
> **Subject:** Second reminder: invoice INV-4207
>
> Invoice INV-4207 for 2,852.39 was due on 4 October 2026 and is now 29 days overdue. We have not yet received payment.
>
> Thank you for your email of 29 October. Please pay as soon as possible. Your statement is below.
>
> [Signature: Ben, Credit Controller, Copperleaf Supply]

**Statement of account, Harbourline Hotels Group (C001), at 2 November 2026**

| Invoice | Invoice date | Due date | Days overdue | Open |
| --- | --- | --- | ---: | ---: |
| INV-4141 | 2026-07-23 | 2026-08-22 | 72 | 1,414.76 |
| INV-4161 | 2026-08-06 | 2026-09-05 | 58 | 1,115.12 |
| INV-4193 | 2026-08-26 | 2026-09-25 | 38 | 2,583.78 |
| INV-4207 | 2026-09-04 | 2026-10-04 | 29 | 2,852.39 |
| INV-4238 | 2026-09-28 | 2026-10-28 | 5 | 2,245.74 |
| **Balance** | | | | **10,211.79** |

*Statements list open invoices only. Appendix B says a statement also shows payments and credits; neither customer had a payment in week 44, and credits are not in `aged-receivables.csv`. Ben checks the ledger before sending (5.2).*

### 7–11. 7-DAY FRIENDLY REMINDERS · DRAFT, NOT SENT

For Ben to check and send (5.1). Same wording for each; the details are in the table.

> **To:** Accounts payable, [customer] (account [account])
> **Subject:** Friendly reminder: invoice [invoice]
>
> This is a friendly reminder that invoice [invoice] for [amount] was due on [due date]. We have not yet received payment.
>
> If you have already paid, thank you, and please send us the remittance details. Otherwise, please arrange payment at your earliest convenience.
>
> [Signature: Ben, Credit Controller, Copperleaf Supply]

| # | Invoice | Customer | Account | Amount | Due date | Days overdue |
| ---: | --- | --- | --- | ---: | --- | ---: |
| 7 | INV-4217 | Seven Bridges Hostel | C030 | 341.14 | 14 October 2026 | 19 |
| 8 | INV-4221 | Maple Court Care Home | C024 | 1,487.44 | 17 October 2026 | 16 |
| 9 | INV-4224 | Westgate College Catering | C019 | 3,037.99 | 18 October 2026 | 15 |
| 10 | INV-4231 | Westgate College Catering | C019 | 941.00 | 24 October 2026 | 9 |
| 11 | INV-4234 | Fig & Honey Patisserie | C025 | 187.61 | 25 October 2026 | 8 |

*INV-4217, 4221 and 4224 are past 14 days. This run can't tell from the sources whether a 7-day reminder was already sent; if it was, Ben waits for the 21-day stage. Westgate (C019) also has payment PAY-9038 with a person (see Held back): Ben checks it doesn't cover INV-4224 or INV-4231 before sending.*

## Held back

Overdue, undisputed invoices with no draft this week, and why.

| Invoice | Customer | Account | Days overdue | Amount | Why held back | Section |
| --- | --- | --- | ---: | ---: | --- | --- |
| INV-4197 | Westgate College Catering | C019 | 36 | 1,395.69 | Would be at the 35-day call, but PAY-9038 (2,838.61, for a person) and remittance email 04 say it was paid on 29 Oct. Chasing a possibly paid invoice would breach 5.2. Waits for a person to confirm PAY-9038 in `corrections.csv`. | 5.2, 8.1 |
| INV-4242 | Station Square Kiosks | C018 | 3 | 281.05 | Below the 7-day stage. Also, PAY-9036 (401.05, for a person) may pay it, and email 03 is a possible fraud report for Rosa today. | 5.1, 8.1, 9.4 |
| INV-4237 | Morning Tide Coffee | C005 | 5 | 202.72 | Below the 7-day stage; reaches it on 4 November. | 5.1 |
| INV-4238 | Harbourline Hotels Group | C001 | 5 | 2,245.74 | Below the 7-day stage; on the C001 statement (item 6) and covered by the hold proposal. | 5.1, 4.1 |
| INV-4245 | Fig & Honey Patisserie | C025 | 2 | 521.27 | Below the 7-day stage; reaches it on 7 November. | 5.1 |
| | **5 items** | | | **4,646.47** | | |

**Disputed, no reminder:** INV-4199, Brickyard Bistro (C004), 1,084.06, 33 days. Reminders stop until the dispute is settled (6.2). Email 02 (2 October) asks for a credit note for 4 of 6 cases; the credit-note value isn't in the sources, so who approves it (6.3) can't be set yet. Brickyard's other invoice, INV-4283, is not yet due.

**Not yet due:** 25 invoices, 19,521.96. No action (5.1). Includes INV-4247 (Bluebell part payment PAY-9035) and INV-4256 (Westgate PAY-9038), both with a person.

*No contact names, phone numbers, email addresses or bank details are in this file (10.1, 10.2).*
