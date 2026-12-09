# Step 05: Morning check

Pack checked: `work/statement-pack/` (index.md and 8 customer files), from the run started by hand at 04:00 and finished at 04:13 on 9 December 2026 (Asia/Karachi). Not run unattended overnight.
Checked by: Claude, in the thread "Write Step 05 overnight job brief", at Ahmed's request, 04:20 on 9 December 2026. **Ahmed still needs to re-do at least the two balances and the stages himself before ticking "Checked" in the submission checklist.**
Sources: `step-02-three-deliverables/work/claude/figures.csv` and `copperleaf/policies/credit-and-collections-policy.md` (version 4.0).

## The eight checks

| # | Check | What I did | What I found | Pass or fail | What I corrected |
| --- | --- | --- | --- | --- | --- |
| 1 | **The right customers** | Listed every customer in figures.csv with days_overdue above 0, and compared that list with the files in the pack. | 9 customers have an invoice past its due date: C001, C004, C005, C009, C010, C019, C024, C025, C030. The pack has 8 files: all of these except C004 Brickyard Bistro, whose only past-due invoice (INV-4199) is disputed. The brief says to leave such a customer out and list them under Needs a person, and the index does (item 3). Nobody else has a file. | Pass (the brief chose to leave out Brickyard) | None |
| 2 | **Every amount** | Compared each statement's invoices, amounts, balance and overdue amount with figures.csv. | All 23 invoice lines and all 8 balances and overdue amounts match. Pack total 22,009.87, overdue 17,765.64 (matches figures.csv's overdue total). | Pass | None |
| 3 | **Every stage** | Took the oldest non-disputed past-due invoice for each customer and checked its stage against 5.1. | Stages are right: C001 72 days = 60 (hold), C009 37 = 35 (call), C010 17, C019 15, C024 16, C025 8, C030 19 = 7 (friendly reminder), C005 5 = no draft. **But Fig & Honey's reminder listed INV-4245, which is only 2 days overdue.** The brief told the run to list every non-disputed overdue invoice in a draft, so this came from the brief, not the run. (Harbourline's hold proposal also lists INV-4238 at 5 days; that is an internal note to the Finance Manager, not a reminder, so it is OK.) | Fail, then fixed | Removed INV-4245 from Fig & Honey's reminder (total now 187.61, wording made singular, a line explains why). It stays on the statement. |
| 4 | **The disputed invoice** | Searched the pack for INV-4199. | INV-4199 is in no reminder. It is on no statement either, because Brickyard has no file (see check 1). It is listed under Needs a person, item 3. | Pass for "no reminder". "Marked in dispute on its statement" does not apply, because there is no Brickyard statement. Ahmed to decide if Brickyard should get a statement-only file. | None |
| 5 | **Who signs** | Read the drafts at 45 and 60 days. | No customer is at 45 days, so there is no final notice. Harbourline's hold is an internal proposal: the Credit Controller proposes, the Finance Manager approves, and the Owner is told the same day because the limit (25,000) is above 10,000 (4.3, 11). | Pass | None |
| 6 | **No personal details** | Searched every file for names, phone numbers and bank details. | No contact names or phone numbers. Letters go to "<customer> accounts team" at the role email in customers.csv. "Bank" appears only as a warning not to accept new bank details (C009 call notes, index item 2). | Pass | None |
| 7 | **"Needs a person" was used** | Read index.md. | 8 items: Riverside INV-4220 / PAY-9037, Station Square 120.00 and possible fraud, Brickyard dispute, approved templates missing, no currency, whether Harbourline also needs a final notice, no phone number for the C009 call, and statements without payments or credits. The run also listed what it wasn't sure of. | Pass | None |
| 8 | **Nothing sent, nothing else changed** | Listed every file changed since the brief was saved, and checked git for content changes outside this step. | Only files in step-05-overnight-client-job/ are new or changed. No content changes in copperleaf/ or any README. Nothing was sent (no email tool is connected). | Pass (Ahmed to confirm in GitHub Desktop's Changes tab) | None |

## Customer by customer

| File | Balance in the file | Balance from figures.csv | Stage in the file | Stage I worked out | OK? |
| --- | ---: | ---: | --- | --- | --- |
| C001-harbourline-hotels.md | 10211.79 | 10211.79 | 60 days, hold proposal | 60 (INV-4141, 72 days) | Yes |
| C005-morning-tide.md | 1539.89 | 1539.89 | Statement only | None (INV-4237, 5 days) | Yes |
| C009-pocket-espresso.md | 339.22 | 339.22 | 35 days, call notes | 35 (INV-4196, 37 days) | Yes |
| C010-riverside-deli.md | 1144.43 | 1144.43 | 7 days, marked DO NOT RELEASE | 7 (INV-4220, 17 days) | Yes, held for PAY-9037 |
| C019-westgate-college.md | 4699.53 | 4699.53 | 7 days | 7 (INV-4224, 15 days) | Yes |
| C024-maple-court.md | 2417.84 | 2417.84 | 7 days | 7 (INV-4221, 16 days) | Yes |
| C025-fig-and-honey.md | 1316.03 | 1316.03 | 7 days | 7 (INV-4234, 8 days) | Fixed (INV-4245 taken out of the reminder) |
| C030-seven-bridges.md | 341.14 | 341.14 | 7 days | 7 (INV-4217, 19 days) | Yes |

## The two balances added up by hand

- Harbourline (C001): 1414.76 + 1115.12 + 2583.78 + 2852.39 + 2245.74 = 10211.79. Matches.
- Westgate (C019): 3037.99 + 941.00 + 720.54 = 4699.53. Matches.

## Fixes made

| Letter | Problem | Fixed? |
| --- | --- | --- |
| C025-fig-and-honey.md | The 7-day reminder listed INV-4245 (2 days overdue, under the 7-day stage). | Yes: removed from the reminder, total 187.61. It stays on the statement. |

**Lesson for the brief:** "a draft lists the non-disputed overdue invoices" should have said "the non-disputed invoices that have reached the stage (7 days or more)". A run that nobody watches follows the brief exactly, gaps included.

## Ready for Rosa to sign?

- Not yet. First, a person rules on PAY-9037 (Riverside), decides about Brickyard and a Harbourline final notice, and moves each draft onto the approved template. The rest of the pack is ready for Rosa and Ben to review.
