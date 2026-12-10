# DRAFT, NOT SENT

**Step 06 test run: with the skill (copperleaf-reminder-drafting)**
Customer: Westgate College Catering (account C019). Invoice: INV-4224.
This is a draft only. Nothing has been sent. Rosa, the Finance Manager, reads it and releases any customer message herself, outside this worker (policy 5.3, 10.4).

## 1. Status checks

| Check | Result | Source |
| --- | --- | --- |
| Invoice still open? | Yes. 3,037.99 invoiced, 0.00 paid, status Open. | copperleaf/invoices.csv |
| Still open in the latest figures? | Yes. 3,037.99 open, 15 days overdue, age band 1-30. | step-02-three-deliverables/work/claude/figures.csv |
| Payment received? | No. Westgate's only payment in week 44 is PAY-9038 (2,838.61), which pays INV-4197 and INV-4256, not INV-4224. The remittance email says the same. | copperleaf/payments-week-44.csv, copperleaf/emails/04-westgate-remittance.md |
| Credited? | No credit shown against INV-4224. | copperleaf/invoices.csv |
| Disputed? | No. No customer email or record mentions a dispute on INV-4224. | copperleaf/emails/ |

Result: INV-4224 is open, unpaid and undisputed, so it can be chased (policy 5.2, 6.2).

## 2. Overdue stage

- Invoice date: 18 September 2026. Terms: 30 days (policy section 2; the old 45-day terms in Appendix A are not used).
- Due date: 18 October 2026.
- Today in the Copperleaf files: 2 November 2026.
- **Days overdue: 15.**
- **Stage (policy 5.1): 7 days, friendly reminder email.** The 21-day stage (second reminder with a statement) is not reached until 8 November 2026.
- **Required action:** friendly reminder email.
- **Responsible role:** Credit Controller (policy 5.1). The Credit Controller checks this draft against the ledger and moves it onto the approved template before anything is sent (5.2).
- Account hold: not due. No invoice is over 60 days and the open balance (4,699.53 in the figures file) is well under the 15,000 limit (section 4).

## 3. Draft reminder email (plain wording, to be moved onto the approved template, policy 5.2)

> **DRAFT, NOT SENT**
>
> **To:** Westgate College Catering, Accounts payable team
> **Subject:** Friendly reminder: invoice INV-4224
>
> Dear Accounts payable team,
>
> We hope you are well. This is a friendly reminder that invoice **INV-4224**, dated 18 September 2026, for **3,037.99**, was due for payment on **18 October 2026** and is still open on our records.
>
> Thank you for your recent payment for INV-4197 and INV-4256, which we have received.
>
> If you have already paid INV-4224, please send us the remittance details so we can match it, and accept our thanks. If there is any query about the invoice, please let us know and we will be glad to help.
>
> Kind regards,
> Credit Controller
> Copperleaf Supply

No contact name is used; the email is addressed to the customer's accounts team (policy 10.2).

## 4. Other open invoices on this account (for the Credit Controller's awareness, not part of this draft)

- INV-4231, 941.00, due 24 October 2026, 9 days overdue: also at the 7-day friendly-reminder stage.
- INV-4266, 720.54, due 15 November 2026: not yet due.

## 5. Files used and what I could not check

Files used: copperleaf/policies/credit-and-collections-policy.md (v4.0, sections 2, 4, 5, 6, 10, 11, Appendix A), copperleaf/invoices.csv, copperleaf/payments-week-44.csv, copperleaf/customers.csv, copperleaf/emails/04-westgate-remittance.md, step-02-three-deliverables/work/claude/figures.csv.

Could not check:
- The live ledger after 2 November 2026; the Credit Controller should check it before sending (5.2).
- Payments after week 44, and any dispute raised by phone or not on file.
- The approved reminder template itself (not in the case files), so the wording above is plain text to be moved onto it.
- The line thanking the customer for PAY-9038 assumes that payment has been applied; it was flagged as needing a person in Step 01. Remove it if that is not confirmed.

**DRAFT, NOT SENT**
