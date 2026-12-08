# Fact check: bank-summary.md

The human check. Claude filled in "Where it comes from" for the figures. You confirm each one in your spreadsheet and fill in "Confirmed?" yourself. Open figures.csv in your spreadsheet and add up at least the total owed and the overdue total. Open the policy at each section. Remove or fix anything you can't trace.

Version checked: bank-summary.md, total owed 36,878.25.

## Figures

| # | Figure in the summary | Where it comes from | Confirmed? |
| --- | --- | --- | --- |
| 1 | Total owed 36,878.25 | figures.csv: sum of amount_open, all 42 rows | |
| 2 | Overdue 17,765.64 (48.2%) | figures.csv: 1-30 + 31-60 + 61-90 bands; ÷ total | |
| 3 | In dispute 1,084.06 (2.9%), 33 days past due | figures.csv: INV-4199, age_band disputed, days_overdue 33 | |
| 4 | Not yet due 18,028.55 (48.9%) | figures.csv: band total, not yet due (24 rows) | |
| 5 | 1 to 30 days overdue 12,441.91 (33.7%) | figures.csv: band total, 1-30 (11 rows) | |
| 6 | 31 to 60 days overdue 3,908.97 (10.6%) | figures.csv: band total, 31-60 (3 rows) | |
| 7 | 61 to 90 days overdue 1,414.76 (3.8%) | figures.csv: INV-4141 (61-90) | |
| 8 | Shares add to 99.9% | 48.9 + 33.7 + 10.6 + 3.8 + 2.9 | |
| 9 | Nothing more than 90 days overdue | figures.csv: highest days_overdue is 72 | |
| 10 | 12,441.91 is 70.0% of the overdue money | 12,441.91 ÷ 17,765.64 | |
| 11 | Harbourline Hotels Group owes 10,211.79, five invoices, 27.7% of total | figures.csv: customer total, C001 (5 rows); ÷ total | |
| 12 | All of Harbourline's balance is overdue | figures.csv: all 5 C001 rows have days_overdue above 0 | |
| 13 | Harbourline 1 to 30 days: 5,098.13 | figures.csv: C001 INV-4207 2,852.39 + INV-4238 2,245.74 | |
| 14 | Harbourline 31 to 60 days: 3,698.90 | figures.csv: C001 INV-4161 1,115.12 + INV-4193 2,583.78 | |
| 15 | Harbourline invoice of 1,414.76 is 72 days late, the oldest overdue | figures.csv: INV-4141, days_overdue 72 | |
| 16 | Harbourline credit limit 25,000, using 40.8% | customers.csv: C001 credit_limit 25000; 10,211.79 ÷ 25,000 | |
| 17 | No other customer owes more than 6,484.91 | figures.csv: next customer total, The Lantern Room (C015) | |
| 18 | Harbourline is the only customer with an invoice more than 60 days overdue | figures.csv: only INV-4141 is over 60 | |
| 19 | No customer is more than 10% over its credit limit | each customer total vs customers.csv limit (closest: The Lantern Room 6,484.91 vs 7,000) | |
| 20 | Brickyard Bistro's disputed invoice 1,084.06; its only other invoice 796.19, not yet due | figures.csv: C004 rows INV-4199 and INV-4283 | |

## Policy claims

| # | Claim in the summary | Section | Confirmed? |
| --- | --- | --- | --- |
| 21 | Policy is version 4.0, in force since 1 March 2026 | header | |
| 22 | Payment due 30 days from the invoice date | 2.1 | |
| 23 | Reminders at 7, 21 (with statement), 35 (phone call) and 45 days (final notice signed by Finance Manager) | 5.1 | |
| 24 | A person reads and sends every message; none sent automatically | 5.3 | |
| 25 | Hold when any invoice is more than 60 days overdue or the balance is more than 10% over the limit | 4.1 | |
| 26 | On hold means no new orders delivered on credit | 4.2 | |
| 27 | Credit Controller proposes a hold; Finance Manager approves | 4.3, 11 | |
| 28 | Owner told the same day when the limit is above 10,000 | 4.3, 11 | |
| 29 | Only the Finance Manager lifts a hold, once the cause is cleared or a written payment plan agreed | 4.4 | |
| 30 | Reminders stop on a disputed invoice; other invoices still chased | 6.2 | |
| 31 | Credit limits come only from customers.csv | 3.2 | |

## Largest exposure, found yourself

Customer with the largest balance: _36,878.25_  Balance: _17,765.64___  Limit in customers.csv: __17,765.64__

Checked by __Ahmed__, ______
