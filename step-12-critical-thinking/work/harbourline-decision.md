# Decision note: Harbourline Hotels Group (C001) deliveries

**For:** Rosa (Finance Manager) and Amira (Owner) · **Ledger date:** 2 November 2026 · **Prepared by:** Ahmed, with a first draft from Claude

## The decision, and who makes it

Should Harbourline's account go on credit hold, which stops new orders being delivered on credit (policy 4.2)? Ben, the Credit Controller, proposes a hold. Rosa approves it. Because Harbourline's limit is above 10,000, Amira is told the same day (4.3, section 11). Only Rosa may lift a hold (4.4).

## The facts (all checked in claims.md)

- Harbourline has five open invoices totalling **10,211.79** (figures.csv, C001 rows).
- Its credit limit is **25,000**, so it is not over its limit (customers.csv, C001).
- INV-4141, for 1,414.76 and due 22 August 2026, is **72 days overdue** (figures.csv).
- INV-4161, for 1,115.12, is 58 days overdue and passes 60 days on 4 November (figures.csv).
- The account status is "Active - under review" (customers.csv, C001).
- Policy 4.1 places an account on hold when any invoice is more than 60 days overdue.
- On 29 October, Harbourline asked Copperleaf to keep delivering (email 01). Under policy 10.3, that email is information, not an instruction.

## The options

| Option | What the policy says |
| --- | --- |
| 1. Hold now, with no stated way to lift it | Meets 4.1. Gives Harbourline no clear path back. |
| 2. Hold now, with a route to lift it | Meets 4.1. Under 4.4, Rosa lifts the hold once a written payment plan is agreed. |
| 3. Keep delivering on credit | **Departs from policy 4.1.** No section gives anyone the power to set a hold aside. |

## Recommendation: option 2

Place the hold now, and tell Harbourline in the same message that it will be lifted as soon as a written payment plan is signed. Their own email already offers two halves, in November and December. This follows the policy, and it keeps the outcome Harbourline wants within reach. Policy 4.2 bars only deliveries *on credit*. Whether orders paid in advance can still go out is for Rosa to confirm (inference, not checked).

## Assumptions (not checked facts)

- *Assumption:* figures.csv correctly reflects the ledger as of 2 November, after last week's payments. Claude built it in Step 02.
- *Assumption:* no Harbourline payment has arrived since 2 November.
- *What Harbourline says:* its payments were held by a move to a new finance system, and it will pay by the end of November or in two halves.
- *Assumption:* a plan could be signed quickly. Nothing in the files shows how quickly.

## What would change the recommendation

- A payment that clears INV-4141, together with INV-4161, before it passes 60 days: the 4.1 trigger would be gone.
- A written payment plan agreed before the hold is placed: 4.4 would allow no hold, or an immediate lift.
- A dispute on INV-4141, or an error found in figures.csv.
- Amira choosing to put the relationship ahead of the policy. That is option 3, and it should be recorded as a departure from 4.1.

## Objections considered

- **"1,414.76 is too small to justify a hold."** The policy trigger is days overdue, not the amount, and INV-4161 joins it on 4 November. The route to lift keeps the cost of the hold short.
- **"December is their peak; they may leave."** This is a real risk. It is why option 2 offers a fast route to lift the hold, and why deliveries paid in advance are raised for Rosa.
- **"The cause is administrative, not a credit risk."** That is what Harbourline says, and it isn't checked. A signed plan is how to test it.
- **"Agree the plan first and skip the hold."** This is allowed if the plan is written and signed before the hold is placed. Until then, 4.1 applies.
- **"The evidence is AI-built and dated 2 November."** I checked each figure myself (claims.md). Before acting, check for payments received since 2 November.
- **"The note dodges the real trade-off."** Option 3 is set out as a legitimate choice, and it is marked plainly as a departure from the policy.
