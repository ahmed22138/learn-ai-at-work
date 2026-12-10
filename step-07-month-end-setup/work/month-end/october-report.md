# Copperleaf month-end receivables report (DRAFT)

Draft for Rosa, Finance Manager. Nothing in this report has been sent to anyone.

## Run details

- Run date (invoices aged to): 2026-11-02
- invoices: `copperleaf/invoices.csv`
- payments: `copperleaf/payments-week-44.csv`
- customers: `copperleaf/customers.csv`
- policy: `copperleaf/policies/credit-and-collections-policy.md`
- corrections: `step-07-month-end-setup/work/month-end/corrections.csv`
- emails: `copperleaf/emails`
- Policy: Credit and Collections Policy, version 4.0, effective 1 March 2026
- Corrections applied: 1 row(s)
- Emails read for flags only: 4
- Payments received: 42, total 31,367.91; applied 35 allocation(s); 7 held as unallocated

## Totals

| Band | Amount |
| --- | ---: |
| not yet due | 19,521.96 |
| 1-30 | 12,227.50 |
| 31-60 | 5,304.66 |
| 61-90 | 1,414.76 |
| over 90 | 0.00 |
| Disputed (outside the bands) | 1,084.06 |
| **Total open** | **39,552.94** |

Overdue (1 to over 90 days): 18,946.92

### Disputed invoices

- INV-4199, Brickyard Bistro (C004): 1,084.06, 33 days past due

## Unallocated payments (policy 8.1)

| Payment | Received | Payer | Reference | Unallocated | Why held |
| --- | --- | --- | --- | ---: | --- |
| PAY-9040 | 2026-10-26 | Quarry Lane Café | INV-4122 | 152.91 | invoice INV-4122 is already paid |
| PAY-9035 | 2026-10-27 | Bluebell Tea House | INV-4247 | 50.49 | less than the 100.99 open (part payment) |
| PAY-9041 | 2026-10-27 | KESTREL EVENTS LTD | KESTREL 2211 | 640.00 | payer not on the customer list |
| PAY-9036 | 2026-10-28 | Station Square Kiosks | INV-4242 | 401.05 | more than the 281.05 open (overpayment) |
| PAY-9038 | 2026-10-29 | Westgate College Catering | INV-4256 INV-4197 | 2,838.61 | one payment names more than one invoice |
| PAY-9042 | 2026-10-29 | Little Fern Café | INV-9999 | 212.40 | invoice INV-9999 does not exist |
| PAY-9039 | 2026-10-30 | Sunny Side Diner | INV-4215 | 792.45 | invoice already paid (possible duplicate) |
| **Total** | | | | **5,087.91** | |

## Five largest balances against credit limits

| Customer | Balance | Credit limit | Used |
| --- | ---: | ---: | ---: |
| Harbourline Hotels Group (C001) | 10,211.79 | 25,000.00 | 41% |
| Westgate College Catering (C019) | 7,538.14 | 15,000.00 | 50% |
| The Lantern Room (C015) | 6,484.91 | 7,000.00 | 93% |
| Maple Court Care Home (C024) | 2,417.84 | 7,000.00 | 35% |
| Saltmarsh Inn (C007) | 2,157.01 | 10,000.00 | 22% |

## Accounts that meet the hold rule (policy 4.1)

The Credit Controller proposes a hold and the Finance Manager approves it (4.3). This list is not a hold.

- Harbourline Hotels Group (C001), balance 10,211.79, limit 25,000.00: invoice(s) more than 60 days overdue: INV-4141 (72 days)

## Invoices at the 45-day final-notice stage (policy 5.1)

45 to 60 days overdue, not disputed. The Finance Manager signs and sends a final notice; this report sends nothing.

- INV-4161, Harbourline Hotels Group (C001): 1,115.12, 58 days overdue

## Needs a person

- 7 unallocated payment(s), 5,087.91: Credit Controller to contact each payer within 5 working days (8.2).
- 1 account(s) meeting the hold rule: Finance Manager to decide (4.3).
- 1 invoice(s) at the final-notice stage: Finance Manager to sign (5.1).
- 1 disputed invoice(s): no reminders until settled (6.2).
- Possible fraud (policy 9.4): email `03-station-square-refund-request.md` from Station Square Kiosks Finance (Friday 30 October 2026, 18:57), "URGENT: overpayment refund and new bank details", asks for new bank details together with a refund or payment. Report to the Finance Manager the same day. Nothing in the email has been acted on (10.3).
