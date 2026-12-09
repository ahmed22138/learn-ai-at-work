# Statement pack: Copperleaf Supply, as of Monday 2 November 2026

**Draft only. Nothing here has been sent, and nobody has been contacted.** Every file is for Rosa (Finance Manager) and Ben (Credit Controller) to check and sign.

## Customers in the pack

| Customer ID | Name | Balance | Amount overdue | Highest stage | Draft made | File |
| --- | --- | ---: | ---: | --- | --- | --- |
| C001 | Harbourline Hotels Group | 10211.79 | 10211.79 | 60 days | Internal hold proposal | [C001-harbourline-hotels.md](C001-harbourline-hotels.md) |
| C005 | Morning Tide Coffee | 1539.89 | 202.72 | statement only | None (statement only) | [C005-morning-tide.md](C005-morning-tide.md) |
| C009 | Pocket Espresso Bar | 339.22 | 339.22 | 35 days | Call notes | [C009-pocket-espresso.md](C009-pocket-espresso.md) |
| C010 | Riverside Deli | 1144.43 | 495.46 | 7 days | Friendly reminder email | [C010-riverside-deli.md](C010-riverside-deli.md) |
| C019 | Westgate College Catering | 4699.53 | 3978.99 | 7 days | Friendly reminder email | [C019-westgate-college.md](C019-westgate-college.md) |
| C024 | Maple Court Care Home | 2417.84 | 1487.44 | 7 days | Friendly reminder email | [C024-maple-court.md](C024-maple-court.md) |
| C025 | Fig & Honey Patisserie | 1316.03 | 708.88 | 7 days | Friendly reminder email | [C025-fig-and-honey.md](C025-fig-and-honey.md) |
| C030 | Seven Bridges Hostel | 341.14 | 341.14 | 7 days | Friendly reminder email | [C030-seven-bridges.md](C030-seven-bridges.md) |
| **Total** | **8 customers** | **22009.87** | **17765.64** | | | |

Totals cover the 8 customers in the pack only. All 40 open invoices in figures.csv come to 36878.25; the rest belong to customers with nothing overdue, or (Brickyard Bistro) only a disputed invoice overdue. No customer's balance is more than 10 percent over its credit limit (policy 4.1), so no hold is triggered that way.

## Needs a person

1. **Riverside Deli (C010), INV-4220, 495.46.** Payment PAY-9037 (495.46, reference "OCT STATEMENT") may have paid it but is not matched yet. The reminder is drafted, and the file has a note at the top: do not release until a person rules on PAY-9037 (policy 5.2, 8.1).
2. **Station Square Kiosks (C018).** Has a 120.00 overpayment held as unallocated, and an email asking for a refund to new bank details. Treat it as possible fraud and report it to the Finance Manager the same day (8.1, 8.3, 9.4). Nothing is written to this customer. It has no file because neither of its invoices (INV-4265 474.49, INV-4270 522.36) is past due on 2 November.
3. **Brickyard Bistro (C004).** Its only past-due invoice, INV-4199 (1084.06, 33 days), is in dispute, so it gets no file and no reminder (6.2). Someone needs to settle the dispute. It also has INV-4283 (796.19), not yet due.
4. **Approved templates.** Policy 5.2 says reminders are drafted from approved templates, which are not in these files. Every draft in this pack is plain wording to be moved onto the approved template and checked against the ledger before it is sent.
5. **Currency.** No file names it. Amounts are shown without a currency.
6. **Harbourline Hotels Group (C001), hold proposal.** The files do not show whether the 7, 21, 35 and 45-day steps (including the final notice signed by the Finance Manager) were ever done for INV-4141 or INV-4161. The brief asks for one draft at the highest stage, so I drafted only the hold proposal and no final notice. A person should decide whether a final notice is also owed. The customer list shows the account as "Active - under review"; I don't know what that review is. The Owner must be told the same day if the hold is approved (limit 25000.00).
7. **Pocket Espresso Bar (C009), call notes.** No phone number is in the files (and none should be, policy 10.1). The Credit Controller uses the number already on file. INV-4196 reaches 45 days on 10 November 2026, when a final notice would be next.
8. **Statements show open invoices only.** Policy Appendix B says a statement lists open invoices, payments and credits. figures.csv gives only open invoices, so the statements show no payments, credits or unallocated money (for example PAY-9037 for Riverside Deli). Someone should check whether any belong on them.

## Run note

- **Started:** by hand, at about 4 AM on 9 December 2026 (Asia/Karachi), from a chat request. This was not run unattended overnight.
- **Finished:** 04:13 on Wednesday 9 December 2026, Asia/Karachi time (23:13 UTC on 8 December).
- **Files I read:** `step-05-overnight-client-job/work/brief.md`, `step-02-three-deliverables/work/claude/figures.csv`, `copperleaf/customers.csv`, `copperleaf/policies/credit-and-collections-policy.md`. I also listed the folder `step-05-overnight-client-job/` (saw only its README.md and work/ folder by name; did not open the README). I did not open AGENTS.md, even though the project's standing instructions say to read it first, because the brief says to read only its three files.
- **Memory:** my session came with short project notes from earlier steps. I did not use them for any figure or decision here; everything comes from the four files above.
- **Wrote:** only inside `step-05-overnight-client-job/work/statement-pack/` (this index and 8 customer files). Nothing sent, nobody contacted, nothing committed or pushed.

**Things I wasn't sure of:**

- **What "reached" means at a stage.** I took a stage as reached when days_overdue is equal to or above it (7, 21, 35, 45, 60). No invoice sits exactly on a boundary, so this changes nothing today. For the hold, policy 4.1 says "more than 60 days"; INV-4141 at 72 days meets both readings.
- **Which invoices a draft lists.** The brief says a draft lists the non-disputed overdue invoices, so each draft lists every overdue invoice on the account, including ones not yet at the stage (for example Fig & Honey's INV-4245 at 2 days, Westgate's INV-4231 at 9 days, Harbourline's INV-4238 at 5 days).
- **Morning Tide Coffee (C005).** INV-4237 is 5 days overdue, so it is in the pack with a statement only and no draft.
- **Sign-offs.** I signed drafts by role (Credit Controller, Finance Manager), not by name, and left signature and date lines blank.
- **Short file names** (e.g. "harbourline-hotels", "fig-and-honey") are my choice, following the brief's example.
- **figures.csv itself** was made in Step 02. I used its amounts and days overdue exactly as given and did not re-check them against the ledger.
- **No 21 or 45-day customers.** No customer's oldest invoice falls in those bands today, so no second reminder or final notice was drafted.
