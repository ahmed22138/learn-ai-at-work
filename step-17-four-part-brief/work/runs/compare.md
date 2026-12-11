# Step 17: comparing the runs with the checked figures

Prepared by Claude on 11 December 2026 so you can do the **Checked** item. It lays the numbers side by side. The "My check" column is yours to fill in, after you've re-done the figures yourself.

## 1. Fresh run vs Claude's run (instruction 8: "Does it give the same result?")

| Stage | Claude's run (`runs/claude/`) | Fresh run (`runs/fresh/`) | Same? |
| --- | --- | --- | --- |
| 1. Payments | 35 matched, 26,280.00; 7 for a person, 5,087.91 | 35 matched, 26,280.00; 7 for a person, 5,087.91 | Yes. Same payment, invoice, amount and result on all 42 rows |
| 2. Aged | 42 open, 39,552.94; bands 25 / 11 / 4 / 1 / 0 / disputed 1 | Identical file content (every row the same) | Yes |
| 3. Reminders | 11 items, 14,300.45; 5 held back, 4,646.47 | 11 items, 14,300.45; 5 held back, 4,646.47; same invoices at the same stages | Yes |

**What differed** was wording only. For example, the fresh run's reason for PAY-9042 names INV-9999, and its drafts are worded differently. Both runs left the same gaps: no template, no currency, and Harbourline's hold status unclear. The brief left room only in wording, not in figures.

## 2. Stage 1 vs your checked step 1 matches

Step 1 had 34 matched and 8 needing a person (`step-01-first-whole-job/work/claude/payment-matches.csv`). The fresh run agrees on 41 of the 42 payments. The one difference:

| Payment | Step 1 | Step 17 | Why |
| --- | --- | --- | --- |
| PAY-9037 Riverside Deli, 495.46 | Needs a person ("OCT STATEMENT" is not an invoice) | Matched to INV-4220 | `corrections.csv` now records Ben's phone confirmation (2 Nov). The brief makes corrections.csv the only record of confirmed allocations |

| My check | |
| --- | --- |
| I re-checked the 34 exact matches against step 1 | [AHMED TO COMPLETE] |
| I accept PAY-9037 as matched because of corrections.csv | [AHMED TO COMPLETE] |

## 3. Stage 2 vs your checked step 2 total

Your checked step 2 total (`figures.csv`, `step-04-second-opinion/work/fact-check.md`) is **36,878.25** across 40 invoices. Stage 2 gives **39,552.94** across 42 invoices. The difference of 2,674.69 is fully explained by the decision you made in step 17 (option A: approvals outside corrections.csv stay "for a person"):

| Item | Step 2 | Step 17 | Effect on the total |
| --- | --- | --- | ---: |
| PAY-9038 Westgate split: INV-4197 1,395.69 + INV-4256 1,442.92 | Applied (your approval) | Not applied (not in corrections.csv) | +2,838.61 |
| PAY-9036 Station Square: INV-4242 281.05 | Applied (your approval) | Not applied | +281.05 |
| PAY-9035 Bluebell partial: INV-4247 50.49 | Applied (your approval) | Not applied (INV-4247 open at 100.99) | +50.49 |
| PAY-9037 Riverside: INV-4220 495.46 | Not applied | Applied (corrections.csv) | −495.46 |
| **Net** | | | **+2,674.69** |

36,878.25 + 2,674.69 = **39,552.94** ✅. Every other invoice has the same amount, days overdue and band in both files.

| My check | |
| --- | --- |
| I added up 36,878.25 + the four adjustments myself | [AHMED TO COMPLETE] |
| If the three step 2 approvals are real, they should be added to corrections.csv (by me, not the worker) and stage 2 re-run | [AHMED TO DECIDE] |

## 4. Stage 3 vs step 15

Step 15's `final-10.md` drafted 7 reminders (6,327.05) with INV-4141 at the 60-day stage. Stage 3 drafts more because it also covers the 35-day call notes (INV-4193, INV-4196), the 45-day final notice (INV-4161), INV-4207 (21-day) and a hold proposal for INV-4141. It also holds back INV-4197 and INV-4242, whose payments are pending. Every stage was counted from the due date to 2 November (5.1).

| My check | |
| --- | --- |
| I re-counted days overdue for at least five invoices by hand | [AHMED TO COMPLETE] |
