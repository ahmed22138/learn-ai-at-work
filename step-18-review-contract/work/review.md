# Review of the weekly run (`work/run/`), against `review-contract.md`

Step 18, instructions 5 to 7. **Reviewer: Claude, the same model that did the run, so this is not an independent review.** Ahmed must still recompute the three totals himself from the source files (README "Check it") and change any finding he disagrees with. Checks were run with a separate script that reads the source files directly, not the run's own numbers.

## 0. Process finding (read first)

**The run came before the contract was committed.** Stage 1 ran on 11 Dec 16:29 to 16:31 UTC, when only row 1 of `review-contract.md` was agreed. Rows 2 to 4 were agreed at about 16:45, "How deep to review" was saved at 17:25, and stages 2 and 3 ran at 17:32 to 17:40. Nothing has been committed yet; Ahmed chose to commit everything together at the end. **The README's "contract came first" check will fail.** The contract's checks were not changed to fit the output; every test below is as written before stages 2 and 3.

## 1. Read the record first (`run/record.md`)

- **What it read:** the brief, role contract, policy v4.0, payments file, `corrections.csv`, `customers.csv`, the four emails, `invoices.csv`; in stages 2 and 3, its own `payment-matches.csv` and `aged-receivables.csv`.
- **Files the brief says not to use:** none read. Not read: archive credit limits, Appendix A rules (it read the whole policy file but applied no Appendix A rule), copperleaf README, step 02 `my-checks.md`, `figures.csv`, old reminder lists. ✅
- **Disclosed:** two project-memory notes were shown to it automatically at the start; it says none was used. Can't be proved from the files; no figure depends on them.
- **Output folder:** `work/run/` as Ahmed asked, not the step-17 path in brief part 3. ⚠️ brief needs updating.

## 2. Recompute (to the cent)

| Total | Worked out from source | In the run | Same? |
| --- | --- | --- | --- |
| Payments | 42 rows in `payments-week-44.csv`, 31,367.91 | 35 + 7 = 42; 26,280.00 + 5,087.91 = 31,367.91 | ✅ |
| Still open | Ledger open (amount − amount_paid) 65,832.94 − 26,280.00 matched = 39,552.94 | `aged-receivables.csv` 42 rows, 39,552.94 | ✅ |
| Overdue (undisputed) | 16 invoices past due on 2 Nov, 18,946.92 | `reminders.md` 7,749.16 drafted + 11,197.76 held back = 18,946.92 | ✅ |

Also: days overdue correct on all 42 rows; every open amount equals the ledger; all invoices are 30-day terms.

**Ahmed's own recompute:** ☐ payments ☐ open ☐ overdue *(to do by hand or in a sheet)*

## 3. Trace

**Policy claims (all opened in the policy):** 2.1 30 days ✅ · 3.2 limits only from customers.csv ✅ · 4.1 over 60 days or over 10% ✅ · 4.3 Ben proposes, Rosa approves, Owner told for limits above 10,000 ✅ · 4.4 only Rosa lifts, on payment plan ✅ · 5.1 stages 7/21/35/45/60 and who ✅ · 5.2, 5.3 ✅ · 6.1 2 working days ✅ · 6.3 credit note limits ✅ · 8.1, 8.2, 8.3 ✅ · 9.1, 9.4 ✅ · 10.1 to 10.3 ✅ · 11 final notice: Rosa signs ✅.
**One weak citation:** in `reminders.md` the Westgate notes cite "6.2 by analogy". 6.2 is about disputes, not pending payments. ⚠️ Should cite the brief ("the customer's other invoices are still chased") instead.

**Five figures traced to source:** INV-4141 1,414.76, due 22 Aug, 72 days (`invoices.csv`) ✅ · PAY-9037 → INV-4220 495.46, Ben, 2 Nov (`corrections.csv`) ✅ · PAY-9038 2,838.61 = 1,395.69 + 1,442.92 (payments file + email 04) ✅ · Harbourline balance 10,211.79 vs 25,000 limit (`customers.csv`) ✅ · The Lantern Room 6,484.91 vs 7,000 = 92.6% ✅.
**Anything citing nothing:** none found.

## 4. Match

- Every payment once: 42 rows, 42 unique IDs, same set and amounts as the payments file ✅. No invoice matched twice (PAY-9039 duplicate correctly left for a person) ✅.
- Every overdue invoice once: 16 overdue, undisputed = 8 in the table + 8 held back, no repeats, none missing ✅.
- No reminder for paid or disputed: INV-4199 (disputed) and INV-4220 (paid via corrections.csv, Rosa's test) are not in the table ✅. No matched invoice appears in the aged file ✅.
- No contact names, emails or bank details in any output ✅ (Station Square's new bank details not copied).

## 5. Compare

Same figures in `run-notes.md` and `reminders.md`: 39,552.94, 18,946.92, 7,749.16, 11,197.76 ✅. Payments figures (31,367.91, 26,280.00, 5,087.91) appear in run-notes and agree with the CSV ✅. Band totals in run-notes re-add to 39,552.94 ✅.
**One difference to know:** the step 17 run (`step-17-four-part-brief/work/runs/claude/`) drafted a 45-day final notice for Harbourline INV-4161 and calls for INV-4193; this run held them back because the brief says to stop on unclear hold status. Same data, different judgement.

## 6. Verdicts

| Output | Verdict | What happens next |
| --- | --- | --- |
| `payment-matches.csv` | **Ready to use** for the 35 matches; **requires human correction** for the 7 for a person | Ben resolves the 7 (8.2); a person adds confirmed rows to `corrections.csv`. **Rosa today:** Station Square email 03, possible fraud (9.4) |
| `aged-receivables.csv` | **Ready to use** | Re-run stage 2 once Ben confirms any of the 7 payments |
| `reminders.md` | **Requires human correction** | Rosa and Ben decide Harbourline's hold status and the payment plan (4.3, 4.4), then whether INV-4161 gets a final notice; Rosa supplies the approved template and currency (5.2). Plus a small **revision**: replace the "6.2 by analogy" citation |
| `run-notes.md` | **Requires revision** | It is longer than one page (about 900 words); trim stage 1's table to a list |
| `record.md` | **Ready to use** | — |
| The run as a whole | **Requires revision** (process) | Brief part 3: change the run folder to the step 18 path. Role contract Evaluations: 34/8 should be 35/7 with corrections.csv. Graded order failed (section 0) |

A person signs before anything leaves the company: Ben for 7, 21 and 35-day items; Rosa for any final notice and the hold (5.1, 11).
