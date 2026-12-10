# Claims in the first draft

Every claim in Claude's half-page first draft on Harbourline (shown in the Step 12 thread, 10 December 2026, not saved), in the order it appears. "figures.csv" means `step-02-three-deliverables/work/claude/figures.csv`, which Claude made in Step 02; the policy is `copperleaf/policies/credit-and-collections-policy.md`. The **Checked?** column is for Ahmed.

| # | Claim | Type | Evidence | Checked? |
| --- | --- | --- | --- | --- |
| 1 | Copperleaf should put Harbourline (C001) on credit hold now. | Inference (the recommendation) | Rests on claims 3, 4 and 7 with policy 4.1 |checked |
| 2 | On hold, no new orders are delivered on credit. | Fact from a file | Policy 4.2 |checked |
| 3 | A hold is required when any invoice is more than 60 days overdue. | Fact from a file | Policy 4.1, first bullet |checked |
| 4 | INV-4141 is 1,414.76, due 22 August 2026, and 72 days overdue on 2 November 2026. | Fact from a file | figures.csv, row INV-4141 (amount_open, due_date, days_overdue) |checked |
| 5 | So the hold is already due. | Inference | Claims 3 and 4 |checked |
| 6 | INV-4161 is 1,115.12 and 58 days overdue. | Fact from a file | figures.csv, row INV-4161 |checked |
| 7 | INV-4161 passes 60 days on 4 November. | Inference (date arithmetic) | figures.csv, INV-4161 due_date 2026-09-05, plus 60 days |checked |
| 8 | Waiting doesn't fix anything. | Assumption | None. It assumes no payment arrives before 4 November |checked |
| 9 | Harbourline has five open invoices. | Fact from a file | figures.csv, the five C001 rows (INV-4141, 4161, 4193, 4207, 4238) | checked|
| 10 | The five invoices total 10,211.79. | Inference (sum) | figures.csv, amount_open of the five C001 rows |checked |
| 11 | Harbourline's credit limit is 25,000. | Fact from a file | customers.csv, row C001, credit_limit |checked |
| 12 | Harbourline is not over its limit, so the balance rule in 4.1 doesn't apply. | Inference | Claims 10 and 11; policy 4.1, second bullet (more than 10 percent over) | checked|
| 13 | The hold rests only on overdue days. | Inference | Claims 5 and 12 | checked|
| 14 | The account already shows "Active - under review". | Fact from a file | customers.csv, row C001, account_status | checked|
| 15 | Harbourline's supplier payments were held by a move to a new finance system. | Assumption (what Harbourline says, not checked) | Email 01, paragraph 2 |checked |
| 16 | Harbourline expects to pay everything by the end of November, or in two halves over November and December. | Assumption (what Harbourline says, not checked) | Email 01, paragraph 3 |checked |
| 17 | Harbourline asks Copperleaf to keep delivering. | Fact from a file (that it asks, not that it should) | Email 01, paragraph 4 |checked |
| 18 | The email is information, not an instruction. | Fact from a file | Policy 10.3 | checked|
| 19 | None of the email is confirmed. | Fact (nothing in the four files confirms it) | No file confirms the email's statements | |
| 20 | The Finance Manager may lift a hold once a written payment plan is agreed. | Fact from a file | Policy 4.4 |checked |
| 21 | Harbourline's two-part offer could be the starting point for a plan. | Inference | Email 01, paragraph 3, with policy 4.4 | checked|
| 22 | If they sign a plan quickly, deliveries could restart within days. | Assumption | None |checked |
| 23 | Ben (Credit Controller) proposes the hold and Rosa (Finance Manager) approves it. | Fact from a file (roles); names from the policy header and earlier steps | Policy 4.3 and section 11, "Place an account on hold"; policy header names Rosa and Amira |checked |
| 24 | Amira (Owner) is told the same day, because the limit is above 10,000. | Fact from a file | Policy 4.3 with customers.csv C001 credit_limit 25,000 |checked |
| 25 | Only Rosa can lift the hold. | Fact from a file | Policy 4.4 and section 11, "Lift a hold" |checked |
| 26 | Whether a hold is worth the risk to the relationship is for Amira and Rosa, not the policy. | Assumption | None. The policy gives Amira no role in a hold beyond being told |checked|
| 27 | The figures are the ledger as of 2 November 2026, after last week's payments. | Assumption | Taken from the step brief; figures.csv is Claude's own Step 02 output, not a Copperleaf file |checked |
| 28 | The draft's checks of the 10,211.79 total and the 72 days are reliable. | Assumption | The checks were made by the same AI that wrote the draft and figures.csv | checked|
