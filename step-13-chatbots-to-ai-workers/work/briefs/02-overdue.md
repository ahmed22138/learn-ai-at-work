# Brief 2: a sheet for Ben (overdue customers)

Step 13, instruction 3, brief 2. Run by Claude on 9 December 2026. The sheet is [`02-overdue.xlsx`](02-overdue.xlsx).

## The brief

```text
From step-02-three-deliverables/work/claude/figures.csv, make a spreadsheet of every customer with an overdue invoice, with balance, overdue amount and oldest days overdue, saved as step-13-chatbots-to-ai-workers/work/briefs/02-overdue.xlsx.
```

## The result

Eight customers, as at Monday 2 November 2026 (the date `figures.csv` counts days overdue from). Sorted by oldest days overdue.

| Customer | Balance (all open) | Overdue amount | Oldest days overdue | Overdue invoices |
| --- | ---: | ---: | ---: | --- |
| C001 Harbourline Hotels Group | 10,211.79 | 10,211.79 | 72 | INV-4141, 4161, 4193, 4207, 4238 |
| C009 Pocket Espresso Bar | 339.22 | 339.22 | 37 | INV-4196, 4206 |
| C030 Seven Bridges Hostel | 341.14 | 341.14 | 19 | INV-4217 |
| C010 Riverside Deli | 1,144.43 | 495.46 | 17 | INV-4220 |
| C024 Maple Court Care Home | 2,417.84 | 1,487.44 | 16 | INV-4221 |
| C019 Westgate College Catering | 4,699.53 | 3,978.99 | 15 | INV-4224, 4231 |
| C025 Fig & Honey Patisserie | 1,316.03 | 708.88 | 8 | INV-4234, 4245 |
| C005 Morning Tide Coffee | 1,539.89 | 202.72 | 5 | INV-4237 |
| **Total** | **22,009.87** | **17,765.64** | | |

Choices I made (each is also a note in the sheet):

- **Overdue** = an open invoice with `days_overdue` above 0 in `figures.csv`.
- **Balance** = every open invoice for that customer in `figures.csv`, due or not yet due.
- **Brickyard Bistro (C004) is left out.** Its only past-due invoice, INV-4199 (1,084.06, 33 days), is disputed, and policy 6.2 stops chasing a disputed invoice. If you'd rather list it, it goes on its own line, marked disputed.
- The total rows in the sheet are formulas (`=SUM`), so Excel works them out when it opens the file.

## Claude's answer to the check prompt

```text
Check what you just did. Did you use only the files I named? Name each figure's source. Is anything a guess? Did you change any file I didn't ask for?
```

- **Only the file named?** Yes, only `step-02-three-deliverables/work/claude/figures.csv`, plus policy 6.2 to justify leaving out the disputed invoice.
- **Source of each figure:** balance and overdue amount are sums of `amount_open`; oldest days overdue is the largest `days_overdue` among that customer's overdue invoices; all are rows of `figures.csv`. Totals are sums of the eight rows.
- **Any guess?** No figures are guessed, but two things are judgment calls, not facts: (1) leaving out the disputed Brickyard invoice, and (2) INV-4220 (Riverside Deli, 495.46) is still counted as overdue, although step 03's reminder list flagged it as possibly paid by PAY-9037, which still waits for a person's decision. If PAY-9037 is approved against it, Riverside drops off and the overdue total falls by 495.46.
- **Files changed?** None. `figures.csv` was only read. Created only `02-overdue.xlsx` and this file.

## My check (Ahmed)

To fill in yourself: re-add one total and open `figures.csv` to compare one row.

- Total I re-added: 
- Row I opened in the source, and did it match? 
- Anything wrong? 
