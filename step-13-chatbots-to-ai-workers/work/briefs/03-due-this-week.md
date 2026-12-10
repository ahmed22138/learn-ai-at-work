# Brief 3: what falls due this week

Step 13, instruction 3, brief 3. Run by Claude on 9 December 2026.

## The brief

```text
From figures.csv, list every open invoice that falls due from Monday 2 to Friday 6 November 2026, with customer, amount and due date, and the total.
```

## The result

Source: `step-02-three-deliverables/work/claude/figures.csv` (the brief says only "figures.csv"; this is the one in the project, the step 02 file).

| Invoice | Customer | Amount open | Due date |
| --- | --- | ---: | --- |
| INV-4247 | C016 Bluebell Tea House | 50.50 | Wednesday 4 November 2026 |
| INV-4251 | C026 Corner Cup Coffee Co. | 818.52 | Friday 6 November 2026 |
| | **Total** | **869.02** | |

50.50 + 818.52 = 869.02. No open invoice falls due on 2, 3 or 5 November.

INV-4247 was 100.99 on the ledger with nothing paid (`copperleaf/invoices.csv`). Bluebell's part payment of 50.49 last week, which you approved in step 02, leaves **50.50** open. INV-4251 is unpaid at its full 818.52.

## Claude's answer to the check prompt

```text
Check what you just did. Did you use only the files I named? Name each figure's source. Is anything a guess? Did you change any file I didn't ask for?
```

- **Only the file named?** Yes for the list and total: only `figures.csv` (step 02). I also opened `copperleaf/invoices.csv` and `payments-week-44.csv` just to explain why INV-4247 shows 50.50; no figure in the table comes from them.
- **Source of each figure:** each row's amount and due date are that invoice's `amount_open` and `due_date` in `figures.csv`; the total is the two added.
- **Any guess?** One assumption: "open" means listed in `figures.csv`, which counts last week's payments as approved in step 02. On the raw ledger alone (`invoices.csv`), INV-4247 would show 100.99 and the total would be 919.51.
- **Files changed?** None. Only this file was created.

## My check (Ahmed)

To fill in yourself: re-add the total and open `figures.csv` to compare one row.

- Total I re-added: 
- Row I opened in the source, and did it match? 
- Anything wrong? 
