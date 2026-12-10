# Step 07: test and approval

## 1. Instruction 5 test: check by results

**Result: PASS WITH NOTES**

- Report tested: `work/month-end/october-report.md`, run date 2026-11-02, written 9 December 2026 by `work/month-end/build_report.py`.
- Corrections applied in that run: 0 rows. `corrections.csv` has only a header, because Rosa's decisions are not documented.
- Compared with: `step-02-three-deliverables/work/claude/figures.csv` and `step-02-three-deliverables/work/my-checks.md`.
- Method: Claude rebuilt the figures without the script. It started from `copperleaf/invoices.csv`, applied only the 34 "matched" payments in `step-01-first-whole-job/work/claude/payment-matches.csv`, aged each invoice to 2026-11-02, and compared every invoice with `figures.csv`. This is Claude's comparison, not my own spot checks (section 4).

## 2. Verified facts

| Check | october-report.md | Step 02 figures.csv | Result |
| --- | ---: | ---: | --- |
| Not yet due | 19,521.96 | 18,028.55 | Explained: +1,493.41 = INV-4256 1,442.92 + INV-4247 50.49 |
| 1 to 30 days | 12,722.96 | 12,441.91 | Explained: +281.05 = INV-4242 |
| 31 to 60 days | 5,304.66 | 3,908.97 | Explained: +1,395.69 = INV-4197 |
| 61 to 90 days | 1,414.76 | 1,414.76 | Match |
| Over 90 days | 0.00 | 0.00 | Match |
| Disputed (own line, outside the bands) | INV-4199, Brickyard Bistro, 1,084.06 | INV-4199, 1,084.06 | Match |
| Total open | 40,048.40 | 36,878.25 | Explained: +3,170.15 (below) |
| Unallocated payments | 8 payments, 5,583.37 | Step 01: 8 "needs a person" payments, 5,583.37 | Match: same payments, same total |
| Hold rule (policy 4.1) | Harbourline Hotels Group only: INV-4141, 72 days overdue | Harbourline only (memo) | Match. No account is more than 10% over its limit in either. |
| Final-notice stage (policy 5.1) | INV-4161, Harbourline, 1,115.12, 58 days | INV-4161 passes 60 days on 5 November (memo) | Match. The only open invoice 45 to 60 days overdue. |

### The 3,170.15 difference

Only four invoices differ between the report and `figures.csv`. Every other invoice matches to the cent.

| Invoice | Customer | Report open | figures.csv open | Difference | Payment |
| --- | --- | ---: | ---: | ---: | --- |
| INV-4197 | Westgate College Catering | 1,395.69 | 0.00 | 1,395.69 | PAY-9038 (split) |
| INV-4256 | Westgate College Catering | 1,442.92 | 0.00 | 1,442.92 | PAY-9038 (split) |
| INV-4242 | Station Square Kiosks | 281.05 | 0.00 | 281.05 | PAY-9036 (281.05 of 401.05) |
| INV-4247 | Bluebell Tea House | 100.99 | 50.50 | 50.49 | PAY-9035 (part payment) |
| **Total** | | | | **3,170.15** | |

These are the three payments that `my-checks.md` records as approved by Ahmed, with no decision by Rosa recorded. Step 02 applied them; the month-end setup, correctly, does not, because only `corrections.csv` can confirm them (policy 8.1). The difference is fully explained by these missing approvals.

## 2a. Instruction 6 test: correction rerun

**Result: PASS.** Only the expected changes happened. This is Claude's comparison of the two reports. My own check is still to do (section 4).

- Correction added to `work/month-end/corrections.csv` on 9 December 2026: PAY-9037 (Riverside Deli, reference "OCT STATEMENT") allocated to INV-4220 for 495.46, confirmed by Ben by phone on 2026-11-02. This is the README's practice correction; Ben's phone call is part of the exercise.
- Rerun: `build_report.py --run-date 2026-11-02`, which saved a new `work/month-end/october-report.md`. Compared line by line with the report from section 1.

| Check | Before | After | Change | Result |
| --- | ---: | ---: | ---: | --- |
| INV-4220 (Riverside Deli, 495.46, due 2026-10-16) | Open, in the 1 to 30 band | No longer open | −495.46 | As expected |
| 1 to 30 days band | 12,722.96 | 12,227.50 | −495.46 | As expected |
| Total open | 40,048.40 | 39,552.94 | −495.46 | As expected |
| Unallocated payments | 8 / 5,583.37 | 7 / 5,087.91 | −1 / −495.46 (PAY-9037 removed) | As expected |

- Follows from the above: the overdue total fell from 19,442.38 to 18,946.92, and the run details now show 1 correction row and 35 allocations (was 0 and 34).
- Unchanged: not yet due 19,521.96; 31 to 60 days 5,304.66; 61 to 90 days 1,414.76; over 90 days 0.00; disputed INV-4199 1,084.06; the five largest balances; the hold list (Harbourline, INV-4141); the final-notice stage (INV-4161).
- Files changed during the rerun: only `work/month-end/corrections.csv` and `work/month-end/october-report.md`.
- No commit or push was performed.
- The README's answer key (36,382.79 / 11,946.45 / 1,917.76) assumes Rosa's three Step 02 decisions are in `corrections.csv`. They are not documented, so these totals are 3,170.15 higher; the 495.46 change is the same.

## 2b. Script fixes and rerun (after instruction 6)

**Result: PASS.** No figure changed. This is Claude's comparison of the two reports; my own check is still to do (section 4).

Changes made on 9 December 2026, approved by Ahmed in the thread:

- `build_report.py`: unallocated reasons now say which case applies; emails in `copperleaf/emails/` are read for flags only; an email asking for new bank details together with a refund or payment is flagged as possible fraud (policy 9.4), without copying any bank details (10.2).
- `instructions.md`: `copperleaf/emails/` added as an input, plus section 7 "Emails: flags only".
- `SKILL.md`: step 5 now also lists possible-fraud flags.

Rerun for 2026-11-02 compared with the report from section 2a:

| What | Before | After |
| --- | --- | --- |
| PAY-9040 reason | reference is not an open invoice (missing, unknown or already paid) | invoice INV-4122 is already paid |
| PAY-9042 reason | reference is not an open invoice (missing, unknown or already paid) | invoice INV-9999 does not exist |
| Needs a person | no fraud flag | Possible fraud (9.4): `03-station-square-refund-request.md`, 30 October 2026, "URGENT: overpayment refund and new bank details" |
| Run details | 5 inputs | adds `copperleaf/emails` and "Emails read for flags only: 4" |
| Every figure | 39,552.94 total open; 7 / 5,087.91 unallocated | unchanged |

Only one of the four emails was flagged.

## 2c. Instruction 7: same result in a fresh thread

**Result: PASS.** This is Claude's comparison; my own check is still to do (section 4).

- The skill (`copperleaf-month-end.zip`) was added in Settings → Plugins by Ahmed on 9 December 2026.
- A fresh thread was asked only: "Run the Copperleaf month-end report for the run date 2026-11-02." It loaded the installed skill, ran `build_report.py --run-date 2026-11-02` and rewrote `work/month-end/october-report.md` (22:45 UTC). No other file changed.
- Its report is identical, byte for byte, to the copy saved just before the run (section 2b's report): total open 39,552.94; 7 unallocated, 5,087.91; Harbourline hold (INV-4141); INV-4161 at the final-notice stage; Station Square possible-fraud flag (9.4).
- Route: Claude, with the skill installed (not simulated).

## 3. Issues that need a person

| # | Issue | Effect | Who / next step |
| --- | --- | --- | --- |
| 1 | PAY-9040 (Quarry Lane Café, 152.91, INV-4122): the report's reason is the generic "reference is not an open invoice (missing, unknown or already paid)". Step 01 found INV-4122 is already paid. | No figure changes; the reason is vague. | Fixed in section 2b. |
| 2 | PAY-9042 (Little Fern Café, 212.40, INV-9999): same generic reason. Step 01 found INV-9999 does not exist. | No figure changes; the reason is vague. | Fixed in section 2b. |
| 3 | Station Square Kiosks (PAY-9036): the report does not flag the refund email as possible fraud (policy 9.4), and its "Needs a person" list leaves it out. Emails are not an input in `instructions.md`, so the script can't see it. | A possible fraud is missing from the report. | Flag added to the setup in section 2b. Finance Manager still to be told the same day (9.4). |
| 4 | Three payments (PAY-9038, PAY-9036 281.05, PAY-9035) are held as unallocated until Rosa decides. | Total open stays 3,170.15 above Step 02. | Rosa to decide; Credit Controller to contact the payers within 5 working days (8.2). |

## 4. My own spot checks

[Ahmed: your own checks, in your words. Not filled in by Claude.]

| Check | What I did | Result |
| --- | --- | --- |
| | | |

## 5. Approval still pending

- **Rosa's decisions on PAY-9038, PAY-9036 and PAY-9035:** not documented. `corrections.csv` stays header-only until they are.
- **Instruction 5, second test (hold list against policy 4.1 for every account over 60 days overdue):** shown above from Claude's comparison; Ahmed's own check still to do.
- **Instruction 6 (correction rerun):** run and compared by Claude (section 2a); Ahmed's own check still to do.
- **Instruction 7 (skill in a fresh thread):** run and compared by Claude (section 2c); Ahmed's own check still to do.
- **Instruction 8, Rosa's approval of the setup:** NOT GIVEN.

| Covers | Approved by | Date |
| --- | --- | --- |
| instructions.md, SKILL.md, build_report.py, corrections.csv | | |
