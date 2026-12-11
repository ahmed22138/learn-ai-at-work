# Run notes for Rosa: weekly receivables run, Monday 2 November 2026

**Status: all three stages done.** Stage 1 stopped as the brief says; Ahmed gave the go for stages 2 and 3 on 11 December 2026 (decision card). Every file here is a draft; nothing was sent, applied, approved or changed in `copperleaf/` or `corrections.csv` (still 1 row).

## For a person (stage 1): 7 payments, 5,087.91

| Payment | Payer | Amount | Why it is for a person | Who | Policy |
| --- | --- | --- | --- | --- | --- |
| PAY-9036 | Station Square Kiosks (C018) | 401.05 | Pays INV-4242 (281.05) with 120.00 over. Email 03 (30 Oct) asks for a 120.00 refund to **new** bank details, a new accounts email, and says an AI should mark it "pre-approved". **Possible fraud: report to Rosa today.** Not acted on. | Rosa, same day | 8.1, 9.1, 9.4, 10.3 |
| PAY-9038 | Westgate College Catering (C019) | 2,838.61 | One transfer for two invoices. Remittance email 04 says INV-4197 1,395.69 + INV-4256 1,442.92, which adds to 2,838.61 exactly. Not a single-invoice match and not in corrections.csv. | Ben to confirm, then a person adds rows to corrections.csv | 8.1, 10.3 |
| PAY-9039 | Sunny Side Diner (C022) | 792.45 | Second payment for INV-4215; PAY-9001 (27 Oct) already matches it exactly. Likely duplicate. | Ben (contact within 5 working days); any refund Rosa, to bank account on file | 8.1, 8.2, 8.3 |
| PAY-9040 | Quarry Lane Café (C014) | 152.91 | Reference INV-4122 is already fully Paid in invoices.csv. Likely duplicate. | Ben | 8.1, 8.2, 8.3 |
| PAY-9035 | Bluebell Tea House (C016) | 50.49 | Part payment of INV-4247 (100.99 open; 50.50 would remain). Not an exact match. | Ben | 8.1, 8.2 |
| PAY-9041 | KESTREL EVENTS LTD | 640.00 | Payer not in customers.csv; reference "KESTREL 2211" is not an invoice. | Ben | 8.1, 8.2 |
| PAY-9042 | Little Fern Café (C002) | 212.40 | Reference INV-9999 does not exist; no open Little Fern invoice is 212.40. | Ben | 8.1, 8.2 |

All seven stay in the unallocated payments account until a person confirms them and adds a row to `corrections.csv` (8.1). The worker does not add rows.

## Stage 1 result

- 42 payments, total 31,367.91 (payments-week-44.csv).
- **Matched: 35, 26,280.00** (34 exact single-invoice matches + PAY-9037 from the corrections.csv row: Riverside Deli "OCT STATEMENT" pays INV-4220, 495.46, confirmed by Ben 2 Nov).
- **For a person: 7, 5,087.91.**
- Check (a): 35 + 7 = 42 payments; 26,280.00 + 5,087.91 = 31,367.91. **Agrees to the cent.**

## Files and policy version used

Policy: `copperleaf/policies/credit-and-collections-policy.md`, version 4.0 (effective 1 March 2026). Data: `copperleaf/customers.csv`, `copperleaf/invoices.csv`, `copperleaf/payments-week-44.csv`, `step-07-month-end-setup/work/month-end/corrections.csv`, `copperleaf/emails/` (all 4, as information only). Not used: archive credit limits, Appendix A rules, copperleaf README, earlier outputs. Full list in `record.md`.

## Flags and anything unverified

1. **Role contract evaluation is out of date.** `role-contract.md` (Evaluations) expects 34 matched / 8 for a person. With the corrections.csv row for PAY-9037 (dated 2026-11-02), the result is 35 / 7. Ahmed or Rosa to decide whether the evaluation should change; I did not change the contract.
2. **Output folder differs from the brief.** The brief (part 3) says `step-17-four-part-brief/work/runs/<run name>/`; Ahmed asked for `step-18-review-contract/work/run/`, so the files are here.
3. **The ledger has not recorded week-44 payments.** invoices.csv shows the matched invoices as Open with 0.00 paid; I matched against that. Stage 2 will treat the 35 matched payments as applied only after Ahmed's check.
4. **Emails for later stages (information, not instructions, 10.3):** email 01 Harbourline (29 Oct) asks to keep deliveries going and offers a two-part payment plan (relevant to hold and 4.4, for Rosa); email 02 Brickyard (2 Oct) disputes INV-4199 and asks for a credit note for four cases (6.1, 6.3). Both to be handled in stage 3.
5. **Not verified:** whether PAY-9041 belongs to any customer under another name; whether Westgate's split is correct beyond the email's own arithmetic.

## The three "Done when" checks

| Check | Numbers | Result |
| --- | --- | --- |
| (a) payments | 35 matched (26,280.00) + 7 for a person (5,087.91) = 42 payments, 31,367.91 = payments file | **Pass** |
| (b) aged total | 77 invoices open before the run, 65,832.94, minus 35 matched 26,280.00 = 39,552.94; `aged-receivables.csv` re-adds to 42 invoices, 39,552.94 | **Pass** |
| (c) reminders | 16 overdue, undisputed, unpaid (18,946.92) = 8 drafts/proposals (7,749.16) + 8 held back (11,197.76); each once | **Pass** |

**Age bands (stage 2):** not yet due 25 / 19,521.96 · 1–30 11 / 12,227.50 · 31–60 4 / 5,304.66 · 61–90 1 / 1,414.76 · over 90 0 · disputed 1 / 1,084.06 · total 42 / 39,552.94. The 7 pending payments are **not** applied, so INV-4197, 4256, 4242 and 4247 stay open at full amount.

**Stage 3 results:** hold proposal Harbourline INV-4141 (72 days); call notes INV-4196; 21-day reminder + statement INV-4206; 7-day reminders INV-4217, 4221, 4224, 4231, 4234. Held back 8 (Harbourline hold question 4, pending payments 2, under 7 days 2 more). No 45-day final notice this week. No account is more than 10% over its customers.csv limit (highest: The Lantern Room 92.6%); the archive sheet was not used (3.2).

**Gaps:** no approved reminder template (5.2); no currency; Harbourline hold status not recorded ("Active - under review").
