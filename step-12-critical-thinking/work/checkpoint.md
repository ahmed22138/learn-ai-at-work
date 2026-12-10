# Checkpoint: the first draft on Harbourline's deliveries

The draft is Claude's half-page answer to "Should Copperleaf stop Harbourline Hotels Group's deliveries?", shown in the Step 12 thread on 10 December 2026. It was not saved. This file asks the checkpoint's four questions of it and does not defend it.

## What exactly is claimed

- The main claim: "Yes. Put Harbourline (C001) on credit hold now, so no new orders are delivered on credit (policy 4.2)."
- "INV-4141 (1,414.76, due 22 August) is **72 days overdue**, so the hold is already due."
- "INV-4161 (1,115.12) is 58 days overdue and passes 60 days on 4 November. Waiting doesn't fix anything."
- "Harbourline has five open invoices totalling **10,211.79**, against a credit limit of **25,000**."
- "They are **not** over their limit, so the balance rule in 4.1 doesn't apply. The hold rests only on overdue days."
- "The account already shows 'Active - under review'."
- "Harbourline's two-part offer could be the starting point. If they sign a plan quickly, deliveries could restart within days."
- On who decides: "Ben (Credit Controller) proposes the hold, and Rosa (Finance Manager) approves it ... Amira (Owner) is told the same day. Only Rosa can lift the hold."

Note: the question asks whether to *stop deliveries*, but the draft answers that the account should go on *credit hold*. Policy 4.2 says only that "no new orders are delivered on credit". The draft never says whether deliveries paid in advance could go on.

## What is it based on

- `copperleaf/customers.csv`, row C001: the limit "25,000" and the status "Active - under review".
- `step-02-three-deliverables/work/claude/figures.csv`, the five C001 rows: the amounts, due dates and days overdue ("72", "58"), and the total "10,211.79". This file is itself Claude's output from Step 02, not a Copperleaf original. The draft treats it as the ledger.
- `copperleaf/emails/01-harbourline-payment-delay.md`: "a move to a new finance system", "pay everything by the end of November, or in two halves over November and December".
- `copperleaf/policies/credit-and-collections-policy.md`: 4.1 (hold trigger), 4.2 (no deliveries on credit), 4.3 and section 11 (who proposes, approves, is told), 4.4 (lifting a hold), 10.3 (outside email is information).
- The draft says the total and the 72 days were "checked myself", but that check was made by the same AI that wrote the draft and built figures.csv.
- Nothing is based on Harbourline's payment history, its value as a customer, Copperleaf's margins, or what other customers owe.

## What is assumed

- That figures.csv is a correct ledger as of 2 November 2026: that last week's payments were applied correctly, and that no Harbourline payment is sitting unmatched.
- That nothing has changed since 2 November. The draft asks "Has Harbourline paid anything since 2 November?" but still recommends a hold "now".
- That "stop deliveries" and "credit hold" are the same thing.
- That following policy 4.1 is the right answer. The only weight given to the other side is one open question: "Is a hold on a large hotel group worth the risk to the relationship?"
- That a hold won't do lasting harm: "If they sign a plan quickly, deliveries could restart within days." Nothing supports "quickly" or "within days".
- That the policy's roles (Ben, Rosa, Amira) are the people deciding here, though the Step 12 brief says Amira has to decide.
- That Harbourline's email is honest enough to use as "the starting point" for a plan, while the draft also says "None of it is confirmed".
- That INV-4141 has not been disputed. Nothing in the files was checked for a dispute.

## What would change it

The draft doesn't say what would change its recommendation. It lists three open questions but doesn't say how any answer would change the advice. Things that could change it:

- A payment from Harbourline received after 2 November that clears INV-4141 would remove the 4.1 trigger. INV-4161 would still pass 60 days on 4 November.
- A written payment plan agreed before the hold is placed would allow it to be lifted under 4.4, or not placed at all.
- A dispute on INV-4141 or INV-4161.
- An error in figures.csv, such as a wrong due date, total or matched payment.
- Amira deciding the relationship outweighs the policy, which would be a departure from 4.1 and needs to say so.
- Orders already confirmed for this week. The draft raises this but doesn't answer it.

## Who decides

- **Place the hold:** the Credit Controller (Ben) proposes and the Finance Manager (Rosa) approves. Policy **4.3** and **section 11** ("Place an account on hold": Propose / Approve / Told).
- **Owner told:** Harbourline's limit (25,000) is above 10,000, so the Owner (Amira) "is told the same day". Policy **4.3**.
- **Lift the hold:** "Only the Finance Manager may lift a hold, and only when the cause in 4.1 has been cleared or a written payment plan has been agreed." Policy **4.4** and section 11.
- Not settled by the draft: under the policy Amira is told, but she does not approve. The Step 12 brief says "Amira has to decide". If Amira is to overrule the policy, for example by keeping deliveries going, she approved the policy and owns it, but sections 4 and 11 give her no stated role in a hold. Ahmed to decide how the note handles this.
