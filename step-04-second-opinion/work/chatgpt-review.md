# Second opinion on bank-summary.md

**Who reviewed:** Claude, in the "Step 04 reviewer" thread, 8 December 2026 (22:19 UTC). **Not independent:** this thread graded Round 1 and corrected the summary's figures, so it is not a fresh reviewer. For a truly independent second opinion, paste the prompt into ChatGPT or a fresh Claude chat and add that answer below.

**Prompt used:** "You are a second reviewer, independent of the AI that wrote and graded this. Read goal.md and bank-summary.md. List anything that is wrong, unclear, missing or not supported by figures.csv or the policy. For each point, quote the line, say what is wrong and how sure you are. Don't rewrite the summary."

**Version reviewed:** bank-summary.md as of 22:13 UTC (total owed 36,878.25).

## Points

### 1. Currency placeholder (wrong or missing, sure)
> "All amounts are in [CURRENCY: to be confirmed by the Finance Manager]."

A bank can't receive a page with a placeholder on it. Criterion 5 asks for a currency on every amount.

**Decision:** Suggested by Claude, Ahmed to confirm: **accepted.** Ahmed names the currency, then the writer replaces the placeholder.

### 2. Policy hold vs actual hold (unclear, fairly sure)
> "so under section 4.1 its account meets the condition for a credit hold" / "Harbourline is the only account the policy puts on hold now"

This says the policy calls for a hold. It doesn't say whether Harbourline is actually on hold. customers.csv shows it as "Active - under review", which suggests it isn't. Neither source says a hold was proposed or approved. A banker will ask.

**Decision:** Suggested by Claude, Ahmed to confirm: **accepted.** Add one plain line: the policy condition is met, and whether the hold has been approved is for the Finance Manager to confirm.

### 3. No sign-off line (missing, less sure)
goal.md says Rosa (Finance Manager) signs the summary, but the page has no place for a name, role and date. No criterion asks for one.

**Decision:** Suggested by Claude, Ahmed to confirm: **accepted.** Add a line at the bottom: Signed: ________, Finance Manager, date ________.

### 4. "Overdue" leaves out the disputed invoice (unclear, fairly sure)
> "Of that, 17,765.64 (48.2%) is overdue and 1,084.06 is in dispute."

The disputed invoice is 33 days past due but isn't counted as overdue. A banker may read "overdue" as everything past due, which would be 18,849.70.

**Decision:** Suggested by Claude, Ahmed to confirm: **accepted.** Add "plus a disputed invoice of 1,084.06, also past its due date" to the opening line.

### 5. The figures are net of payments, but the page doesn't say so (unclear, medium)
figures.csv already subtracts payments received up to 2 November, including three that were approved by hand. The page doesn't say the amounts are after payments received.

**Decision:** Suggested by Claude, Ahmed to confirm: **accepted.** Add "after payments received up to 2 November 2026" under the title.

### 6. "On the books" (unclear, low)
> "the oldest overdue invoice on the books"

The source covers open invoices only. "The oldest open overdue invoice" is the exact claim.

**Decision:** Suggested by Claude, Ahmed to confirm: **accepted.** Change "on the books" to "among open invoices".

### 7. File paths in the Sources line (unclear, medium)
> "Sources: `step-02-three-deliverables/work/claude/figures.csv` ..."

A bank won't know these paths, and criterion 5 counts file names as internal names. On the other side, it is a footer, and criterion 4 asks for a Sources line naming the files.

**Decision:** Suggested by Claude, Ahmed to confirm: **rejected.** Criterion 4 requires a Sources line that names both files, and it is a footer, not the body.

### 8. One page (check, low)
About 626 words plus a table. It should fit on one page, but it's tight. Check it in print preview.

**Decision:** Suggested by Claude, Ahmed to confirm: **checked, not a problem.** About 626 words plus one table fits on one page (check in print preview to be sure).

## Checked, no issue found
- Every amount and percentage matches figures.csv and customers.csv.
- The bands add up to 36,878.25.
- Every policy claim matches its cited section (2.1, 4.1 to 4.4, 5.1, 5.3, 6.2, 11).
- No superseded rule is used.
