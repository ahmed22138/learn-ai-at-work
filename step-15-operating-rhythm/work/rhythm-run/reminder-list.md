> **DRAFT, NOT SENT.** Prepared by the Copperleaf Receivables Worker (Claude) on 10 December 2026, for Ben to review, as `first-10.md` describes. Nothing has been sent and no customer has been contacted. A person reads and sends every customer message (policy 5.3).

# Weekly reminder run, as of Monday 2 November 2026

**Sources:** `step-02-three-deliverables/work/claude/figures.csv` (40 open invoices, 36,878.25); `copperleaf/customers.csv`; `copperleaf/policies/credit-and-collections-policy.md` version 4.0 (section 5.1 stages); the step 06 reminder skill (`copperleaf-reminder-drafting`). Cross-checked against `copperleaf/invoices.csv` and `copperleaf/payments-week-44.csv`. No archive file was used.

**How "due that week" was read:** each overdue invoice at the highest 5.1 stage it has reached by Monday 2 November, plus any invoice that reaches the 7-day stage by Friday 6 November. See `record.md`, "Not sure".

## 1. Reminders ready for Ben's review: 7 drafts, 6,327.05

| # | Customer | Account | Invoice | Due date | Days overdue (2 Nov) | Amount outstanding | Stage | Policy | Source file |
| --- | --- | --- | --- | --- | ---: | ---: | --- | --- | --- |
| 1 | Pocket Espresso Bar | C009 | INV-4206 | 4 Oct 2026 | 29 | 129.15 | 21 days: second reminder, with a statement (Credit Controller) | 5.1, 5.2 | figures.csv |
| 2 | Seven Bridges Hostel | C030 | INV-4217 | 14 Oct 2026 | 19 | 341.14 | 7 days: friendly reminder (Credit Controller) | 5.1, 5.2 | figures.csv |
| 3 | Maple Court Care Home | C024 | INV-4221 | 17 Oct 2026 | 16 | 1,487.44 | 7 days: friendly reminder (Credit Controller) | 5.1, 5.2 | figures.csv |
| 4 | Westgate College Catering | C019 | INV-4224 | 18 Oct 2026 | 15 | 3,037.99 | 7 days: friendly reminder (Credit Controller) | 5.1, 5.2 | figures.csv |
| 5 | Westgate College Catering | C019 | INV-4231 | 24 Oct 2026 | 9 | 941.00 | 7 days: friendly reminder (Credit Controller) | 5.1, 5.2 | figures.csv |
| 6 | Fig & Honey Patisserie | C025 | INV-4234 | 25 Oct 2026 | 8 | 187.61 | 7 days: friendly reminder (Credit Controller) | 5.1, 5.2 | figures.csv |
| 7 | Morning Tide Coffee | C005 | INV-4237 | 28 Oct 2026 | 5 (7 on Wed 4 Nov) | 202.72 | 7 days: friendly reminder, **not before Wed 4 Nov** (Credit Controller) | 5.1, 5.2 | figures.csv |
| | | | | | | **6,327.05** | | | |

Each invoice was checked in `invoices.csv` (status Open, amount paid 0.00, no credit) and in `payments-week-44.csv` (no payment references it, and no unmatched payment has its amount).

## 2. Stopped: waiting for Ben (6 invoices, 9,502.56, no drafts made)

| Customer | Account | Invoice | Days overdue (2 Nov) | Amount | Stage it would be | Why stopped (first-10.md) |
| --- | --- | --- | ---: | ---: | --- | --- |
| Harbourline Hotels Group | C001 | INV-4161 | 58 | 1,115.12 | 45 days: final notice (Ben drafts, Rosa signs and sends) | Hold status unclear. "Harbourline's hold status must be clarified before proceeding with affected reminders." |
| Harbourline Hotels Group | C001 | INV-4193 | 38 | 2,583.78 | 35 days: phone call | Hold status unclear (as above), and the 35-day question below |
| Harbourline Hotels Group | C001 | INV-4207 | 29 | 2,852.39 | 21 days: second reminder, with statement | Hold status unclear (as above) |
| Harbourline Hotels Group | C001 | INV-4238 | 5 (7 on Wed 4 Nov) | 2,245.74 | 7 days: friendly reminder | Hold status unclear (as above) |
| Pocket Espresso Bar | C009 | INV-4196 | 37 | 210.07 | 35 days: phone call | Conflict: `first-10.md` section 3 allows "reminder emails" at 35 days; policy 5.1 and the skill say a phone call (call notes, not an email) |
| Riverside Deli | C010 | INV-4220 | 17 | 495.46 | 7 days: friendly reminder | Conflicting data: PAY-9037 (Riverside Deli, 495.46, reference "OCT STATEMENT", 28 Oct) equals this invoice exactly but is still with a person (policy 8.1). It may already be paid (5.2) |

**Questions for Ben:**

1. Is Harbourline (C001) on hold, or not? Its account status is "Active - under review" in `customers.csv`; INV-4141 is 72 days overdue, which meets the hold trigger in 4.1, but no approved hold is recorded (4.3).
2. At 35 days, do you want call notes (policy 5.1) or an email (first-10.md section 3)?
3. Does PAY-9037 pay INV-4220? If yes, no reminder; if no, a 7-day reminder.

## 3. Left out, as the scope says

| Customer | Invoice | Days overdue | Amount | Reason |
| --- | --- | ---: | ---: | --- |
| Brickyard Bistro (C004) | INV-4199 | 33 | 1,084.06 | Disputed (6.2; first-10.md scope) |
| Harbourline Hotels Group (C001) | INV-4141 | 72 | 1,414.76 | 60-day stage: out of scope; the hold is for Rosa to approve (4.3) |
| Fig & Honey Patisserie (C025) | INV-4245 | 2 | 521.27 | Reaches 7 days on Sat 7 Nov, after this working week |

The other 24 invoices in `figures.csv` are not yet due.

**Totals check:** 6,327.05 drafted + 9,502.56 stopped + 1,084.06 disputed + 1,414.76 (60-day) + 521.27 (under 7 days) = 18,849.70, the total of the 16 invoices in `figures.csv` that are past due or reach 7 days this week. Together with the 24 not-yet-due invoices (18,028.55) this gives 36,878.25, the total of `figures.csv`.

## 4. The drafts

Plain wording, to be moved onto Copperleaf's approved template (5.2). Addressed to the accounts team, no contact names (10.2). Each is **DRAFT, NOT SENT**.

### Draft 1: Pocket Espresso Bar (C009), INV-4206, 21-day second reminder

> **DRAFT, NOT SENT.** To: Accounts team, Pocket Espresso Bar
>
> Subject: Second reminder: invoice INV-4206, 129.15
>
> Hello,
>
> Our records show that invoice INV-4206 for 129.15, due on 4 October 2026, is still unpaid. We sent a reminder earlier and would be grateful if you could arrange payment, or let us know if there is a problem with the invoice.
>
> Your statement of account as of 2 November 2026:
>
> | Invoice | Due date | Amount open |
> | --- | --- | ---: |
> | INV-4196 | 26 Sep 2026 | 210.07 |
> | INV-4206 | 4 Oct 2026 | 129.15 |
> | **Balance overdue** | | **339.22** |
>
> If you have already paid, please accept our thanks and send us the payment details so we can match it.
>
> Kind regards,
> Credit Control, Copperleaf Supply

### Drafts 2 to 7: 7-day friendly reminders

Same wording for each, with the line from the table:

> **DRAFT, NOT SENT.** To: Accounts team, [customer]
>
> Subject: Friendly reminder: invoice [invoice], [amount]
>
> Hello,
>
> This is a friendly reminder that invoice [invoice] for [amount], due on [due date], has not yet been paid according to our records. We'd be grateful if you could arrange payment. If you have already paid, thank you, and please send us the payment details so we can match it.
>
> Kind regards,
> Credit Control, Copperleaf Supply

| Draft | Customer | Invoice | Amount | Due date | Note |
| --- | --- | --- | ---: | --- | --- |
| 2 | Seven Bridges Hostel | INV-4217 | 341.14 | 14 October 2026 | |
| 3 | Maple Court Care Home | INV-4221 | 1,487.44 | 17 October 2026 | |
| 4 | Westgate College Catering | INV-4224 | 3,037.99 | 18 October 2026 | Same customer as draft 5: Ben may prefer one email for both |
| 5 | Westgate College Catering | INV-4231 | 941.00 | 24 October 2026 | |
| 6 | Fig & Honey Patisserie | INV-4234 | 187.61 | 25 October 2026 | |
| 7 | Morning Tide Coffee | INV-4237 | 202.72 | 28 October 2026 | Not before Wed 4 Nov |
