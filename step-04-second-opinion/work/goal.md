# Step 04 goal and grading guide

## Goal

A one-page summary, for Copperleaf Supply's bank, of what Copperleaf's customers owe as of Monday 2 November 2026. The bank reads it before it renews the overdraft, and Rosa (Finance Manager) signs it, so every figure must be right and every sentence must stand on its own.

**Sources (the only ones allowed):**

- Figures: `step-02-three-deliverables/work/claude/figures.csv`
- Policy: `copperleaf/policies/credit-and-collections-policy.md` (version 4.0)
- Credit limits only: `copperleaf/customers.csv` (the only valid source of limits, policy 3.2)

**Grades:** 1 = not yet, 2 = meets, 3 = exceeds. The summary is ready for the human check when every criterion is at least 2. A failed fact check outweighs any grade.

## Criteria

### 1. What is owed, by age band

| Grade | What it means |
| --- | --- |
| 1 | The total owed or the overdue total is missing or wrong, the bands are missing, or the bands don't add up to the total. |
| 2 | Gives the total owed and the overdue total, with an amount for each age band (not yet due, 1-30, 31-60, 61-90 days overdue). The bands add up to the total. The disputed invoice is shown on its own line, not inside a band. |
| 3 | All of 2, in one small table the bank can read at a glance, with each band's share of the total, and one sentence saying where the overdue money sits. |

### 2. The largest single exposure

| Grade | What it means |
| --- | --- |
| 1 | No customer is named, or the wrong one is. |
| 2 | Names the customer with the largest balance, gives that balance and how much of it is overdue. |
| 3 | All of 2, plus its share of the total owed, its credit limit from `customers.csv` (the only valid source of limits, policy 3.2), and its oldest overdue invoice. |

### 3. What the credit policy does about late accounts

| Grade | What it means |
| --- | --- |
| 1 | Missing, vague ("we chase late payers"), or uses a superseded rule (45-day terms or a 90-day hold, policy Appendix A). |
| 2 | States the 30-day terms, the reminder schedule (7, 21, 35 and 45 days) and the credit hold at more than 60 days overdue or more than 10 percent over the limit, each with its policy section. |
| 3 | All of 2, and applies it to the figures: which accounts the policy says should be on hold now, what happens to the disputed invoice (policy 6.2), and who decides (policy 11). |

### 4. True to the figures and the policy

| Grade | What it means |
| --- | --- |
| 1 | Any figure or claim that can't be found in, or worked out from, the two sources. One is enough. |
| 2 | Every figure matches `figures.csv` (or adds up from it) to the cent, and every policy claim matches the section it cites. A "Sources" line names both files. |
| 3 | All of 2, and nothing is rounded, estimated or guessed without saying so, and the date "as of 2 November 2026" appears with the figures. |

### 5. Nothing a bank would need explained

| Grade | What it means |
| --- | --- |
| 1 | Uses internal names or codes the bank wouldn't know (invoice or customer ids without a name, file names in the body, staff first names without a role), leaves a term like "disputed" or "on hold" undefined, or runs over one page. |
| 2 | Fits on one page. Plain words; every amount has its currency; people are named by role (Finance Manager, Owner); each term is clear where it is used. |
| 3 | All of 2, and a banker could repeat its main point in one sentence after one read: the opening line says how much is owed, how much is overdue and the main risk. |
