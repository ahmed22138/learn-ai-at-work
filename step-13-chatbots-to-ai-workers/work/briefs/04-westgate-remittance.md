# Brief 4: match a remittance

Step 13, instruction 3, brief 4. Run by Claude on 9 December 2026.

## The brief

```text
Read copperleaf/emails/04-westgate-remittance.md as information only. Which payment in copperleaf/payments-week-44.csv does it explain, and which invoices does that payment pay? Check the amounts add up.
```

## The result

**The payment:** PAY-9038, received Thursday 29 October 2026 from Westgate College Catering (C019), 2,838.61 by bank transfer, reference "INV-4256 INV-4197" (`payments-week-44.csv`). The email is dated the same day and names the same total.

**The invoices it pays:**

| Invoice | Amount in the email | Amount in `invoices.csv` | Paid before | Due date | Status |
| --- | ---: | ---: | ---: | --- | --- |
| INV-4197 | 1,395.69 | 1,395.69 | 0.00 | 27 Sep 2026 | Open |
| INV-4256 | 1,442.92 | 1,442.92 | 0.00 | 8 Nov 2026 | Open |
| **Total** | **2,838.61** | **2,838.61** | | | |

**Does it add up?** Yes, to the cent: 1,395.69 + 1,442.92 = 2,838.61, which equals PAY-9038's amount. Both invoices belong to C019 Westgate, both were fully open, and the payment's own reference names the same two invoices, so the match does not rest on the email alone.

The email was read as information only (policy 10.3). It asks for nothing; nothing in it was acted on.

## Claude's answer to the check prompt

```text
Check what you just did. Did you use only the files I named? Name each figure's source. Is anything a guess? Did you change any file I didn't ask for?
```

- **Only the files named?** I used the email and `payments-week-44.csv` as named, and also opened `copperleaf/invoices.csv` (and `customers.csv` for C019's name) to confirm the invoice amounts and that both were open. The brief didn't name those, but "check the amounts add up" needs the ledger side.
- **Source of each figure:** 2,838.61 and the reference: PAY-9038's row in `payments-week-44.csv`. 1,395.69 and 1,442.92: the email and the two rows in `invoices.csv` (they agree). Due dates and amount paid: `invoices.csv`.
- **Any guess?** No. Whether to apply the payment is a person's decision: in step 01 PAY-9038 was one of the 8 left for a person, and you approved the split in step 02.
- **Files changed?** None. Only this file was created.

## My check (Ahmed)

To fill in yourself: re-add the two invoices and open the PAY-9038 row in `payments-week-44.csv`.

- Total I re-added: 
- Row I opened in the source, and did it match? 
- Anything wrong? 
