# Final 10 percent: review of the weekly reminder run

Step 15, instruction 5. **Draft prepared by Claude on 11 December 2026 for Ahmed to check and finish.** It reviews `rhythm-run/reminder-list.md` against the review contract in `first-10.md` section 4, using `rhythm-run/record.md` as the guide. The approval line at the end is Ahmed's.

## 1. The review contract, check by check

| Review contract check (first-10.md) | Result | Evidence |
| --- | --- | --- |
| Each reminder checked against the correct overdue stage in policy 5.1 | **Pass** | 7 drafts: INV-4206 at 29 days = 21-day stage; INV-4217 (19), INV-4221 (16), INV-4224 (15), INV-4231 (9), INV-4234 (8) = 7-day stage; INV-4237 (5, reaches 7 on Wed 4 Nov) = 7-day, marked "not before Wed 4 Nov" |
| Payments, credits and disputes accounted for | **Pass** | All 7 are Open with 0.00 paid in `invoices.csv`; no week-44 payment references them. Disputed INV-4199 left out (6.2). INV-4220 stopped because PAY-9037 may pay it |
| All totals match the source figures | **Pass** | 6,327.05 drafted + 9,502.56 stopped + 1,084.06 disputed + 1,414.76 (60-day) + 521.27 (under 7 days) + 18,028.55 not yet due = 36,878.25 = `figures.csv` |
| Evidence for every reminder (customer, account, invoice, days overdue, amount, stage, policy section, source file) | **Pass** | All eight fields in the table in `reminder-list.md` section 1 |
| Success: Ben can verify every reminder, no wrong customer, stage or amount, all drafts or call notes ready | **Not met yet** | The 7 drafts are verifiable, but 6 invoices (9,502.56) have no draft or call notes because the run stopped on them |
| Stop and ask Ben when data is missing or conflicting, hold status unclear, rule doesn't cover it, or outside authority | **Pass: the stops worked** | Stopped on Harbourline (hold unclear), INV-4196 (35-day email vs call), INV-4220 (maybe paid) |

## 2. Problems, where each came from, and the fix in that place

| # | Problem | Came from | Fix, in that place |
| --- | --- | --- | --- |
| 1 | Harbourline's 4 invoices (8,797.03) stopped: is the account on hold? | **Inputs** (`customers.csv` says "Active - under review"; no record of Rosa's hold decision) and **the first 10** (scope says "exclude accounts on hold" without saying where hold status is recorded) | Inputs: Rosa decides the Harbourline hold and it is recorded. First 10: add to Scope where hold status comes from (for example the account status in `customers.csv`) |
| 2 | INV-4196 (and Harbourline INV-4193) stopped: 35-day stage as email or call? | **The first 10** (Authority says "draft reminder emails for the 7, 21, 35 and 45-day stages"; policy 5.1 says phone call) and **the contract** (its Authority table has no 35-day row) | First 10: change Authority to "call notes for the 35-day stage". Contract: add a 35-day call-notes row in the next draft |
| 3 | INV-4220 (495.46) stopped: may be paid by PAY-9037 | **The first 10** (Scope didn't list `step-07…/work/month-end/corrections.csv`, which already records Ben's phone confirmation, 2 Nov 2026, that PAY-9037 pays INV-4220; found in step 16) and **inputs** (step 01 still says "needs a person") | First 10: add `corrections.csv` to Scope's files. The stop was safe, and the right outcome is no reminder for INV-4220, because it's paid |
| 4 | Scope calls the step 06 skill "approved", but `skill-approval.md` says PENDING | **Inputs / setup** (Rosa hasn't approved the skill) and **the first 10** (wording) | Setup: Rosa reviews and approves the skill; until then the brief says "the step 06 skill (approval pending)" |
| 5 | "Due that week" was undefined; the worker had to choose a reading | **The first 10** (Intent and Scope) | First 10: define it, for example "the highest 5.1 stage reached by Monday, plus invoices reaching 7 days by Friday" |
| 6 | No approved templates in the files (policy 5.2) | **Inputs** | Rosa supplies the approved templates; until then drafts are plain wording, as now |
| 7 | The 21-day draft says "We sent a reminder earlier" with no sent log to prove it | **The worker, in the middle** (an assumption in its wording) | Skill: never say an earlier reminder was sent unless a sent log shows it. Inputs: keep a sent log |

None of these was patched in the output: the drafts were left as they are.

## 3. My own checks (Ahmed)

Three reminder stages I worked out myself against policy 5.1:

| Invoice | Due date | Days overdue on 2 Nov (my count) | Stage (my answer) | Matches the run? |
| --- | --- | --- | --- | --- |
| [AHMED TO COMPLETE] | | | | |
| | | | | |
| | | | | |

## 4. Approval

[AHMED TO COMPLETE: "Approved" or "Returned with the fixes above", by Ahmed, with the date. Claude's suggestion: returned, because problems 1 to 3 leave 9,502.56 of reminders undone.]
