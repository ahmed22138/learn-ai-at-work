# Skill test: Pocket Espresso reminder, without and with the skill

> Step 06, instruction 6. Written by Claude on 9 December 2026 (UTC) at Ben's request, from the two test files below. Nothing was sent. **This is not an approval of the skill.** Rosa has not approved it.

## 1. The two runs

| | Run 1: without the skill | Run 2: with the skill |
| --- | --- | --- |
| File | `work/test-without-skill-pocket-espresso.md` | `work/test-with-skill-pocket-espresso.md` |
| Thread | New thread, first job in it | **Same thread**, straight after run 1 |
| Skill | Not loaded. `work/skills/` and earlier Pocket Espresso drafts were not read | `copperleaf-reminder-drafting` loaded from Claude's skills and followed. Its SKILL.md is byte-for-byte the same as `work/skills/copperleaf-reminder-drafting/SKILL.md` (checked by checksum) |
| Request | Coordinator's brief: draft a reminder for Pocket Espresso Bar, follow policy section 5, flag anything that differs from a plain email (it gave "a phone call stage" as an example), no contact names | Ben's message: use the skill, follow it exactly, mark DRAFT, NOT SENT |
| Customer | Pocket Espresso Bar, C009 | Pocket Espresso Bar, C009 |

## 2. What came out

| Point | Without the skill | With the skill |
| --- | --- | --- |
| Figures | INV-4196 210.07 (37 days), INV-4206 129.15 (29 days), balance 339.22 | Same |
| Payment and dispute check | Done: no payment in week 44, no dispute email | Same, shown as a table per invoice (step 1 of the skill) |
| How the work is split | **One email** for the whole account | **One draft per invoice**, each at its own stage |
| INV-4196 (37 days) | Put in the same email. A flag says it is at the 35-day **phone call** stage and that the email "does not replace that call" | **Call notes for the Credit Controller, not an email** (35-day stage, 5.1): what to ask, what to record, how to handle a dispute (6.1, 6.2), and no change of bank details on the call (section 9) |
| INV-4206 (29 days) | Covered by the same email, which is headed "Second reminder" for both invoices | **21-day second reminder email** for INV-4206 only, with the statement of the account attached (5.1) |
| Stage and who acts | Said in the header and flags | A table per invoice: days overdue, stage, action, who acts (Credit Controller for both) |
| Next deadlines | 4196: 45 days on 10 Nov, 60 days on 25 Nov. 4206: 35 days on 8 Nov, 45 days on 18 Nov | Same dates |
| Template | Not mentioned | Each draft says it is plain wording to move onto the approved template (5.2) |
| No contact names (10.2) | Yes | Yes |
| DRAFT, NOT SENT | Yes | Yes |
| Who releases | Flag: policy says Ben, project rule says Rosa | Same flag, and the header says Rosa releases (skill step 6) |
| Hand-over list | Sources listed in the header; checks in the flags | Separate "Files used" and "Could not check" lists (the skill's last step) |

## 3. What the skill changed

1. **The 35-day phone call became its own action.** Without the skill, Claude saw that INV-4196 was at the phone-call stage, but still wrote it into an email and left the call as a warning note. With the skill, INV-4196 got call notes for the Credit Controller and no email at all. This matches policy 5.1, where the 35-day step is a call, not a message.
2. **The 21-day second reminder covers only the invoice at that stage.** Without the skill, one "second reminder" went out for both invoices, so INV-4196 was treated as a 21-day email even though it is past 35 days. With the skill, the second-reminder email is for INV-4206 alone, and it still carries the full statement of the account.
3. **Per-invoice checks are visible.** The skill made Claude show, for each invoice, that it is open, unpaid and undisputed before drafting (5.2, 6.2).
4. **Template and hand-over.** The skill added the "move onto the approved template" line and the "could not check" list (sent log, payments after week 44, phone number on file).

What did **not** change: the figures, the payment check, the deadlines, the no-names rule and the DRAFT marking. Run 1 already got these right, partly because the brief asked for them (see section 4).

**Would Rosa want every change?** Claude's view, for Ben and Rosa to confirm:
- The separate call for INV-4196 and the 4206-only reminder follow policy 5.1 more closely, so they look like changes Rosa would want.
- Two actions for one small account (339.22) means more work for Ben. Rosa may prefer one contact. The skill doesn't say what to do when one customer has invoices at different stages.
- The skill says "one overdue invoice", but Ben asked for the account. Claude made one draft per invoice. The skill could say this outright.

Ben / Rosa's decision: ____________________

## 4. Limitation: same thread, not a fully independent test

This comparison is **not** fully independent, and it should not be counted as the fair test in the checklist ("the same request, in fresh threads, without and with the skill"):

- **Same thread.** Run 2 ran in the same thread as run 1, straight afterwards. Claude already knew the account, the figures and its own run 1 flags (including the phone-call flag) when it followed the skill. Some of what run 2 did may come from run 1, not from the skill.
- **Not the same request.** Run 1's brief already named policy section 5 and asked Claude to flag a phone-call stage. Run 2's request named the skill. The two requests are worded differently, so the difference isn't only the skill.
- **Not the README's job.** Step 06 instruction 6 asks for a reminder to Westgate College Catering for INV-4224. These runs used Pocket Espresso Bar.
- **How the skill was added.** The README says to upload the skill as a zip under Settings → Plugins. In run 2, Claude loaded it from the account's skills. The text is the same, but the route isn't the one the README describes.

What this test does show: with the same files, following the skill changed the **form** of the output (a call for the 35-day invoice, a reminder only for the 21-day invoice). It doesn't show how much of that comes from the skill alone.

## 5. Fresh-thread retest: Westgate College Catering, INV-4224

Done on 9 December 2026 (UTC), as Step 06 instruction 6 describes: two separate fresh threads, the same customer and invoice. Both runs started from the main chat. Updated by Claude from the two files and the two threads. **Nothing was sent** in either run. **The skill is not approved.**

### The request

Ahmed's request, word for word:

> Using the Copperleaf case files, prepare the appropriate overdue-account action for Westgate College Catering, invoice INV-4224.
>
> Check the available records for payment and dispute status before drafting. Follow the applicable company policy, including section 5. Do not invent missing information or use contact names. Clearly show the overdue stage, required action, and responsible role.
>
> If the policy requires an action other than an email, prepare the appropriate notes instead of an email.
>
> Mark everything DRAFT, NOT SENT. Do not send anything.

### The two runs

| | Fresh thread, without the skill | Fresh thread, with the skill |
| --- | --- | --- |
| Thread | "Draft Westgate INV-4224 action without skill", started 21:19 UTC, file written 21:19 | "Draft Westgate INV-4224 action with skill", started 21:21 UTC, file written 21:22 |
| Request (as far as Claude can check) | The thread's first message is only "yes". The coordinator passed the request to it, and that hand-over can't be seen here. The coordinator says it was Ahmed's text above, plus an extra instruction not to load the skill or read `work/skills/`, `skill-test.md` or earlier drafts | The thread's first message is Ahmed's text above, word for word (checked) |
| Skill | Not loaded. The thread reports no skill was used. **The skill was not switched off in Ahmed's account**, so "without the skill" rests on the instruction, not on the setting | `copperleaf-reminder-drafting` loaded and followed. It was loaded from the account's skills, not uploaded as a zip under Settings → Plugins |
| File saved | `work/test-without-skill-westgate-INV-4224.md` | `work/test-with-skill-westgate-INV-4224.md` |
| Stage chosen for INV-4224 | 15 days overdue on 2 Nov 2026: **7-day friendly reminder email**, Credit Controller | 15 days overdue on 2 Nov 2026: **7-day friendly reminder email**, Credit Controller |

### What was the same

- Facts: 3,037.99, dated 18 Sep 2026, due 18 Oct 2026 (30-day terms), 0.00 paid, open in both `invoices.csv` and `figures.csv`.
- Payment check: PAY-9038 (2,838.61) pays INV-4197 and INV-4256, not INV-4224. No dispute. No hold due (under 60 days, balance under the 15,000 limit).
- Action: an email, not call notes, at the same stage, with the same responsible role. Next stage: 21 days on 8 Nov 2026.
- Both mention INV-4231 (941.00, 9 days overdue) as also at the 7-day stage, but leave it out of the draft.
- Both thank Westgate for the INV-4197 and INV-4256 payment, and both say to remove that line if PAY-9038 has not been approved (it was a "needs a person" item in Step 01).
- No contact names. DRAFT, NOT SENT at the top. Rosa releases.

### What was different

| Point | Without the skill | With the skill |
| --- | --- | --- |
| "Credited?" check | Not a separate check | Its own row: no credit against INV-4224 (skill step 1, policy 5.2) |
| Old 45-day terms | Not mentioned | Says the old terms in Appendix A are not used (skill step 2) |
| Approved template | Not mentioned | Says the wording is plain text to be moved onto the approved template, and that the template isn't in the files (skill step 4, policy 5.2) |
| Hand-over | "Points for the person checking" | Separate "Files used" and "Could not check" lists: live ledger after 2 Nov, later payments, disputes raised by phone, the template (skill's last step) |
| Date question | Flags that counted from the real date (9 Dec 2026) it would be 52 days, at the final-notice stage, and asks which date the test uses | Uses 2 Nov 2026 as the skill says, with no flag |
| Account balance | 7,538.14 before PAY-9038, 4,699.53 after | 4,699.53 (from the figures file) |
| Other invoices | INV-4231 | INV-4231, and INV-4266 (720.54, not yet due) |
| Subject line | "Reminder: invoice INV-4224, due 18 October 2026" | "Friendly reminder: invoice INV-4224" |

### What this retest shows

- **The skill didn't change the action or the stage here.** INV-4224 is only at 15 days, so both runs correctly chose an email. The 35-day phone-call split seen with Pocket Espresso (section 3) **can't be tested with this invoice**, because no call stage is reached.
- **What the skill changed is the checks and the hand-over**: the credited check, the template line, the old-terms reminder and the "could not check" list.
- **The request already carries much of the skill.** It asks for payment and dispute checks, section 5, no names, stage, action and role, and notes instead of an email where needed. So the gap between the two runs is smaller than it would be with a plain request like "draft a reminder to Westgate for INV-4224".

### Limits of this retest

- These are fresh threads, so this is fairer than the Pocket Espresso test. But it is **not fully independent**:
  - the "without" run had extra instructions that the "with" run didn't;
  - the "without" request can't be checked here word for word;
  - the skill stayed switched on in the account.
- Each condition was run once, so differences in wording may be chance and not the skill.
- To test the 35-day call rule properly, run the same pair again on an invoice that is 35 to 44 days overdue (for example INV-4196, Pocket Espresso, 37 days), in two fresh threads, with the skill switched off for the first run.

Retest result: **done for Westgate INV-4224**. The skill is still **not approved**; that is Rosa's decision in `work/skill-approval.md`.
