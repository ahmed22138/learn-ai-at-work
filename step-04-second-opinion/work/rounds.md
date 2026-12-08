# Step 04 rounds

## Round 1

Reviewer: Claude, in a separate reviewer thread (not the thread that wrote the summary). Graded on 8 December 2026 against `goal.md`. The summary was not edited.

**Result: not ready for the human check.** Criterion 5 is at 1 (no currency on any amount). The fact check found no wrong figure.

| # | Criterion | Grade |
| --- | --- | :---: |
| 1 | What is owed, by age band | 3 |
| 2 | The largest single exposure | 2 |
| 3 | What the credit policy does about late accounts | 2 |
| 4 | True to the figures and the policy | 3 |
| 5 | Nothing a bank would need explained | **1** |

### 1. What is owed, by age band: 3

- Earns 2: total and overdue total are both there: "Copperleaf's customers owe 40,048.40 in total. Of that, 19,442.38 (48.5%) is overdue". Every band has an amount, and the disputed invoice has its own line: "In dispute (kept out of the age bands) | 1,084.06". The five lines add to 40,048.40 exactly.
- Earns 3: one small table with a share for each band, and one sentence on where the overdue money sits: "Most of the overdue money (12,722.96, about two thirds of it) is less than 31 days late." The rounding is declared: "Shares are rounded to one decimal place, so they add to 99.9%."

### 2. The largest single exposure: 2

- Earns 2: "Harbourline Hotels Group owes 10,211.79 across five invoices ... All of it is overdue".
- Also has the share ("25.5% of everything owed") and the oldest overdue invoice ("one invoice of 1,414.76 is 72 days late").
- Misses 3: no credit limit. `customers.csv` gives Harbourline a limit of 25,000, so its balance is 40.8% of its limit. Note: `goal.md` lists only figures.csv and the policy as allowed sources, but this criterion asks for `customers.csv`. The writer followed the source list. The goal needs to say which rule wins (see the note at the end).

### 3. What the credit policy does about late accounts: 2

- Earns 2: terms "30 days from the invoice date (section 2.1)"; reminders "at 7 days ... 21 days ... 35 days ... 45 days (section 5.1)"; hold "when any invoice is more than 60 days overdue or the balance is more than 10% over the customer's credit limit (sections 4.1 and 4.2)". No superseded rule (no 45-day terms, no 90-day hold).
- Part of 3 is there: "Harbourline Hotels Group is the only customer with an invoice more than 60 days overdue, so under section 4.1 its account meets the condition for a credit hold, which the Finance Manager approves." The disputed-invoice rule is stated: "reminders stop on a disputed invoice until it is settled; the customer's other invoices are still chased (section 6.2)."
- Misses 3:
  - Only the 60-day test is applied. The 10%-over-limit test is not, so the summary can't say which accounts should be on hold now. (Checked against `customers.csv`: no customer is more than 10% over its limit. The closest is The Lantern Room, 6,484.91 against a 7,000 limit.)
  - "Who decides" cites section 4.3, not section 11. It also leaves out that the Owner is told the same day, because Harbourline's limit (25,000) is above 10,000 (sections 4.3 and 11).
  - The 6.2 rule is stated but not applied to the actual invoice: the disputed invoice is Brickyard Bistro's. Brickyard's other invoice (796.19) is not yet due.

### 4. True to the figures and the policy: 3

- Earns 2: every figure checks to the cent (table below). Every policy claim matches the section it cites. There is a Sources line naming both files.
- Earns 3: rounding is declared ("rounded to one decimal place", "about two thirds"), nothing is estimated, and the date is in the title: "what customers owe, as of Monday 2 November 2026".

### 5. Nothing a bank would need explained: 1

- Loses 2: no amount has a currency. "40,048.40", "19,442.38", "10,211.79" and every table figure are bare numbers. The goal asks for "every amount has its currency". Neither allowed source names a currency. `copperleaf/README.md` says amounts are in "Copperleaf's local currency", so the currency is a choice for Ahmed or Rosa, not something to guess.
- What already passes: about 520 words plus one table, so it fits on one page. People are named by role ("the Finance Manager", "The Credit Controller"). There are no invoice or customer ids. "In dispute" and "on hold" are both explained where they are used. The opening line already meets the 3 test: it gives the total, the overdue amount and the main risk.
- Borderline: the Sources line gives file paths ("`step-02-three-deliverables/work/claude/figures.csv`"). It is below the body, and criterion 4 asks for it, so I did not mark it down. But a bank won't know these paths. "Copperleaf's open-invoice list as of 2 November 2026" would read better.

### Fact check (against figures.csv, 43 rows, plus the policy)

| Claim in the summary | Worked out from the source | OK? |
| --- | --- | :---: |
| Total owed 40,048.40 | sum of amount_open, 43 invoices | ✓ |
| Not yet due 19,521.96 (48.7%) | 24 invoices, 48.75% | ✓ |
| 1 to 30 days 12,722.96 (31.8%) | 12 invoices, 31.77% | ✓ |
| 31 to 60 days 5,304.66 (13.2%) | 5 invoices, 13.25% | ✓ |
| 61 to 90 days 1,414.76 (3.5%) | INV-4141, 3.53% | ✓ |
| Disputed 1,084.06 (2.7%), 33 days past due | INV-4199, days_overdue 33 | ✓ |
| Overdue 19,442.38 (48.5%) | 12,722.96 + 5,304.66 + 1,414.76; 48.55% | ✓ |
| Shares add to 99.9% | 48.7 + 31.8 + 13.2 + 3.5 + 2.7 | ✓ |
| "about two thirds" of overdue is under 31 days | 12,722.96 / 19,442.38 = 65.4% | ✓ |
| Nothing more than 90 days overdue | max days_overdue is 72 | ✓ |
| Harbourline 10,211.79, five invoices, 25.5% | C001: 5 rows, 25.50% | ✓ |
| Harbourline: 5,098.13 / 3,698.90 / 1,414.76, all overdue | 2,852.39 + 2,245.74; 1,115.12 + 2,583.78; 1,414.76 | ✓ |
| 72 days is the oldest overdue invoice | INV-4141 is the only row over 60 | ✓ |
| No other customer owes more than 7,538.14 | Westgate College Catering 7,538.14 is second | ✓ |
| Only Harbourline has an invoice over 60 days | only INV-4141 | ✓ |
| Policy v4.0, in force since 1 March 2026 | policy header: effective from 1 March 2026 | ✓ |
| 2.1, 5.1, 5.3, 4.1 to 4.4, 6.2 as quoted | each matches its section | ✓ |

All figures are true to `figures.csv`. One caution that the grades don't cover: `figures.csv` applied only the 34 matched payments from step 01. Eight payments still need a person to decide. Two of them may pay INV-4197 (Westgate) and INV-4220 (Riverside Deli). If Ahmed approves any of them, figures.csv and this summary both change.

### The three changes that would most improve it

1. **Give every amount a currency** (criterion 5, 1 to 2). One line under the title would do it, such as "All amounts are in [currency]", or a currency on each figure. Ahmed or Rosa picks the currency, because neither source names one.
2. **Add Harbourline's credit limit and apply the over-limit test** (criteria 2 and 3, 2 to 3). Harbourline's limit is 25,000 (customers.csv, policy 3.2), so it is at 40.8% of its limit. Then say that no account is more than 10% over its limit, so Harbourline is the only account the policy puts on hold now. This first needs `goal.md` to allow `customers.csv` as a source.
3. **Finish the "applied to these figures" paragraph** (criterion 3, 2 to 3). Cite section 11 for who decides: the Credit Controller proposes, the Finance Manager approves, and the Owner is told the same day because Harbourline's limit is above 10,000. Say that the disputed invoice (Brickyard Bistro, 1,084.06) gets no reminders until it is settled, and that Brickyard's other invoice (796.19) is not yet due.

**Note for the goal (not a grade):** `goal.md` says figures.csv and the policy are "the only ones allowed", but criterion 2 (grade 3) needs `customers.csv`, and criterion 3 (grade 3) needs credit limits. Add `copperleaf/customers.csv` (credit limits only) to the allowed sources before round 2. Otherwise the writer can't reach 3 on those criteria without breaking the source rule.
