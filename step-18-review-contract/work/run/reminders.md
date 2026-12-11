# Reminders: weekly receivables run, Monday 2 November 2026

Stage 3 of `step-18-review-contract/work/brief.md`, built from `aged-receivables.csv` only. **Every item below is a DRAFT, NOT SENT.** Nothing is sent by any tool (5.3); a person reads and sends every customer message. Business names and account numbers only (10.1, 10.2). Policy v4.0.

**Gaps (not guessed):** no approved reminder template exists in the sources (5.2), so the wording below is a plain placeholder for Ben to put into the approved template; no currency is recorded, so amounts have none.

**Stage 2 total re-added first:** 42 invoices, 39,552.94 in `aged-receivables.csv`, the same as stage 2. Continued.

## Summary table

| invoice | customer | account | due date | days overdue | amount | 5.1 stage | who acts | policy section |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| INV-4141 | Harbourline Hotels Group | C001 | 2026-08-22 | 72 | 1,414.76 | 60+: hold proposal (not a reminder) | Ben proposes, Rosa approves | 4.1, 4.3, 5.1 |
| INV-4196 | Pocket Espresso Bar | C009 | 2026-09-26 | 37 | 210.07 | 35: call notes | Ben (Credit Controller) | 5.1 |
| INV-4206 | Pocket Espresso Bar | C009 | 2026-10-04 | 29 | 129.15 | 21: second reminder + statement | Ben (Credit Controller) | 5.1 |
| INV-4217 | Seven Bridges Hostel | C030 | 2026-10-14 | 19 | 341.14 | 7: friendly reminder | Ben (Credit Controller) | 5.1 |
| INV-4221 | Maple Court Care Home | C024 | 2026-10-17 | 16 | 1,487.44 | 7: friendly reminder | Ben (Credit Controller) | 5.1 |
| INV-4224 | Westgate College Catering | C019 | 2026-10-18 | 15 | 3,037.99 | 7: friendly reminder | Ben (Credit Controller) | 5.1, 6.2 |
| INV-4231 | Westgate College Catering | C019 | 2026-10-24 | 9 | 941.00 | 7: friendly reminder | Ben (Credit Controller) | 5.1, 6.2 |
| INV-4234 | Fig & Honey Patisserie | C025 | 2026-10-25 | 8 | 187.61 | 7: friendly reminder | Ben (Credit Controller) | 5.1 |

**8 items, 7,749.16.** No 45-day final notice is drafted this week: the only invoice at that stage (INV-4161) is held back below.

## Drafts

### 1. Hold proposal: Harbourline Hotels Group (C001), INV-4141 (DRAFT, NOT SENT)

For Ben to propose and Rosa to approve (4.3, 11). The worker does not place a hold.

- Trigger: INV-4141, due 2026-08-22, 1,414.76 open, 72 days overdue, which is more than 60 (4.1).
- Account balance at the run date: 10,211.79 against a 25,000 limit (40.8%), so the limit trigger is not met (3.2, 4.1).
- Limit above 10,000: if Rosa approves, the Owner is told the same day (4.3).
- Account status in customers.csv is already "Active - under review"; whether a hold is in place is not recorded. To confirm before anything else on this account.
- Email 01 (29 Oct) asks to keep deliveries going and offers to pay by end of November or in two parts. Information only (10.3); a written payment plan is Rosa's decision (4.4).

### 2. Call notes: Pocket Espresso Bar (C009), INV-4196 (DRAFT, NOT SENT)

For Ben's phone call to the customer's accounts contact (5.1, 35 days). Use the number on file; no contact name here (10.1).

- INV-4196, due 2026-09-26, 210.07, 37 days overdue.
- Also open: INV-4206, 129.15, 29 days overdue (21-day reminder drafted below). Balance 339.22.
- Ask: when will INV-4196 be paid? Note any reason given; if they dispute it, log within 2 working days (6.1).
- Next stage: final notice at 45 days (Rosa signs) if unpaid by 10 November.

### 3. Second reminder with statement: Pocket Espresso Bar (C009), INV-4206 (DRAFT, NOT SENT)

> Subject: Second reminder: invoice INV-4206 (account C009)
>
> Hello, our records show invoice INV-4206, due 2026-10-04, for 129.15, is now 29 days overdue. A statement of your account is below. Please arrange payment, or tell us if there is a problem with the invoice.
>
> **Statement, account C009, at 2 November 2026:** INV-4196 (due 2026-09-26) 210.07; INV-4206 (due 2026-10-04) 129.15. No payments or credits this week. **Balance 339.22.**
>
> Copperleaf Supply accounts

### 4. Friendly reminder: Seven Bridges Hostel (C030), INV-4217 (DRAFT, NOT SENT)

> Subject: Reminder: invoice INV-4217 (account C030)
>
> Hello, a friendly reminder that invoice INV-4217, due 2026-10-14, for 341.14, is now 19 days overdue. If you have already paid, please send us the remittance so we can match it. Thank you.
>
> Copperleaf Supply accounts

### 5. Friendly reminder: Maple Court Care Home (C024), INV-4221 (DRAFT, NOT SENT)

> Subject: Reminder: invoice INV-4221 (account C024)
>
> Hello, a friendly reminder that invoice INV-4221, due 2026-10-17, for 1,487.44, is now 16 days overdue. If you have already paid, please send us the remittance so we can match it. Thank you.
>
> Copperleaf Supply accounts

### 6. Friendly reminder: Westgate College Catering (C019), INV-4224 (DRAFT, NOT SENT)

> Subject: Reminder: invoice INV-4224 (account C019)
>
> Hello, a friendly reminder that invoice INV-4224, due 2026-10-18, for 3,037.99, is now 15 days overdue. If you have already paid, please send us the remittance so we can match it. Thank you.
>
> Copperleaf Supply accounts

*Note for Ben:* Westgate's PAY-9038 is pending and says it pays INV-4197 and INV-4256, not this invoice, so this invoice is still chased (6.2 by analogy: other invoices on the account are still chased). Check before sending.

### 7. Friendly reminder: Westgate College Catering (C019), INV-4231 (DRAFT, NOT SENT)

> Subject: Reminder: invoice INV-4231 (account C019)
>
> Hello, a friendly reminder that invoice INV-4231, due 2026-10-24, for 941.00, is now 9 days overdue. If you have already paid, please send us the remittance so we can match it. Thank you.
>
> Copperleaf Supply accounts

*Note for Ben:* Westgate's PAY-9038 is pending and says it pays INV-4197 and INV-4256, not this invoice, so this invoice is still chased (6.2 by analogy: other invoices on the account are still chased). Check before sending.

### 8. Friendly reminder: Fig & Honey Patisserie (C025), INV-4234 (DRAFT, NOT SENT)

> Subject: Reminder: invoice INV-4234 (account C025)
>
> Hello, a friendly reminder that invoice INV-4234, due 2026-10-25, for 187.61, is now 8 days overdue. If you have already paid, please send us the remittance so we can match it. Thank you.
>
> Copperleaf Supply accounts

## Held back

| invoice | customer | account | days overdue | amount | reason |
| --- | --- | --- | --- | --- | --- |
| INV-4161 | Harbourline Hotels Group | C001 | 58 | 1,115.12 | Would be 45-day final notice (58 days). Harbourline (C001) account status is "Active - under review" and INV-4141 triggers a hold proposal: hold status unclear, so stopped for Ben and Rosa (brief: stop on unclear hold status; 4.1, 4.4). Email 01 offers a two-part payment plan: Rosa to decide (4.4, 10.3). |
| INV-4193 | Harbourline Hotels Group | C001 | 38 | 2,583.78 | Would be 35-day call (38 days). Same Harbourline hold-status reason as INV-4161 (4.1, 4.4). |
| INV-4207 | Harbourline Hotels Group | C001 | 29 | 2,852.39 | Would be 21-day reminder + statement (29 days). Same Harbourline hold-status reason as INV-4161 (4.1, 4.4). |
| INV-4238 | Harbourline Hotels Group | C001 | 5 | 2,245.74 | 5 days overdue: no 5.1 stage reached yet (first is 7 days). Harbourline, also under the hold question (5.1). |
| INV-4197 | Westgate College Catering | C019 | 36 | 1,395.69 | Would be 35-day call (36 days). PAY-9038 (2,838.61) is pending a person and Westgate's remittance (email 04) says it pays this invoice. Not chased until Ben confirms the split (5.2, 8.1). |
| INV-4242 | Station Square Kiosks | C018 | 3 | 281.05 | 3 days overdue: no 5.1 stage reached. Also PAY-9036 (401.05, overpaid) is pending a person and may pay it; linked to the possible-fraud email 03 (5.1, 8.1, 9.4). |
| INV-4237 | Morning Tide Coffee | C005 | 5 | 202.72 | 5 days overdue: no 5.1 stage reached yet (5.1). |
| INV-4245 | Fig & Honey Patisserie | C025 | 2 | 521.27 | 2 days overdue: no 5.1 stage reached yet (5.1). |

**8 held back, 11,197.76.**

## Left out entirely (not overdue-undisputed-unpaid)

- **INV-4199, Brickyard Bistro (C004), 1,084.06, disputed:** no reminder (5.2, 6.2). Email 02 asks for a credit note for four damaged cases; amount not in the sources, so for Ben/Rosa (6.3). Brickyard's other invoices are not overdue.
- **INV-4220, Riverside Deli:** paid by PAY-9037 per `corrections.csv`; not in `aged-receivables.csv`, so no reminder.
- **25 invoices not yet due** (19,521.96): no action.

## Check (c)

16 overdue, undisputed, unpaid invoices in `aged-receivables.csv` (18,946.92) = 8 drafts/proposals (7,749.16) + 8 held back (11,197.76) = 16 invoices, 18,946.92. Each invoice appears once.
