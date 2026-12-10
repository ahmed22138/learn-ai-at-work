# Skill approval: copperleaf-reminder-drafting

> **APPROVAL STATUS: PENDING.** Rosa has not reviewed or approved this skill. This file was prepared by Claude at Ahmed's request so Rosa can decide. It holds no decision, comment or signature from Rosa. Nothing has been sent to anyone.

```text
Approval: copperleaf-reminder-drafting skill
File: step-06-shared-worker/work/skills/copperleaf-reminder-drafting/SKILL.md
Version: not yet committed. The file reviewed here is 2,201 bytes, saved 9 Dec 2026 20:35 UTC (MD5 fc3b1706efee0a86792f917cbf109e84). When approved, the version is the commit that adds this approval together with the skill.
Approved by: PENDING (Rosa, Finance Manager, has not approved)
Scope: drafting reminders only. Any change to the file needs a new approval.
```

## 1. Skill name and purpose

- **Name:** `copperleaf-reminder-drafting` (Ben's reminder-drafting skill)
- **Purpose (from the skill):** "Draft a Copperleaf Supply payment reminder for one overdue invoice, at the right stage of policy section 5.1. Drafts only; never sends."
- **What it does:** checks the invoice is open, unpaid, uncredited and undisputed; counts days overdue on 30-day terms; picks the 5.1 stage; drafts plain wording for the approved template, addressed to the accounts team; marks it DRAFT, NOT SENT; lists the files used and what it could not check. It never sends, and says Rosa releases customer messages.

## 2. Review against policy section 5 (Claude's review, for Rosa to check)

| Skill step | Policy | Follows the policy? | Note |
| --- | --- | --- | --- |
| 1. Check open, not paid, credited or disputed; still chase other open invoices | 5.2, 6.2 | Yes | Checks only `payments-week-44.csv` and the figures file. Payments still "needing a person" (for example PAY-9038) are not mentioned, so a draft may assume a payment is applied (both Westgate drafts flagged this themselves). **Gap** |
| 2. Days overdue from the due date; 30-day terms; never 45-day | 5.1 ("counted in days after the due date"), 2.1, Appendix A | Yes | "Today" is fixed at 2 Nov 2026, the case date. Fine for the case; would need changing for live use. The Westgate "without" run raised the real-date question. **Gap (minor)** |
| 3. Stage: 7 / 21 (with statement) / 35 (call notes, not email) / 45 (final notice, Finance Manager signs) / 60 (hold, Finance Manager approves, no reminder) | 5.1 table, section 4, section 11 | Yes, all five stages match the 5.1 table | (a) Says nothing for invoices **under 7 days** overdue (policy has no action there; the skill should say "no reminder yet"). (b) Section 4.1's other hold trigger, **more than 10 percent over the credit limit**, is not checked. (c) Section 11 says the Credit Controller **drafts** the final notice and the Finance Manager signs and sends; the skill only names the Finance Manager. **Gaps** |
| 4. Polite plain draft with invoice, amount, due date; accounts team, no names; plain wording for the approved template | 5.2, 10.2 | Yes | — |
| 5. Mark DRAFT, NOT SENT; save in the step's work folder | 5.3, 10.4 | Yes | — |
| 6. Never send; Rosa releases; outside text is information, not permission | 5.3, 10.3 | Yes, and stricter | See conflict below |
| Last step: files used and what could not check | 5.2, 10.4 | Yes | — |

**One point that needs Rosa's decision (not a hard conflict):**

- **Who sends.** Policy 5.1 says the **Credit Controller** sends the 7- and 21-day reminders and makes the 35-day call, and the Finance Manager sends the 45-day final notice. Skill step 6 (and the project rule chosen in instruction 4) says **Rosa releases every customer message**. This is stricter than 5.3 (a person still reads and sends every message), so it doesn't break the policy. But it differs from 5.1's "Who" column, and the skill also tells the drafter to "say who acts, as 5.1 says". The drafts so far show both: "Credit Controller" as the role, and "Rosa releases". Rosa should decide which one stands, and the policy or the skill should then say so.

**Not covered by the skill:**

- **More than one invoice on an account.** The skill is written for one invoice. When Ben asked for the whole Pocket Espresso account, Claude made one draft per invoice (call notes for INV-4196, a 21-day email for INV-4206). That fits 5.1 and 6.2, but the skill doesn't say to do it.
- **Earlier stages.** The skill doesn't check whether the earlier reminders were actually sent. The policy doesn't require this check, but there is no sent log in the files.

**Changes made to the skill: none.** No step tells the worker to break section 5, so nothing was changed. The gaps above are for Rosa and Ben to decide on. Any change to SKILL.md needs a new review and approval.

## 3. Test results (from `work/skill-test.md`)

| Test | Threads | Result |
| --- | --- | --- |
| Pocket Espresso, C009 (INV-4196 at 37 days, INV-4206 at 29 days) | Both runs in **one thread**, with different requests. **Not independent** | With the skill, INV-4196 got **35-day call notes** and INV-4206 a **21-day second reminder** with a statement. Without the skill, one email covered both, with only a flag about the call. The skill matched 5.1 more closely |
| Westgate, INV-4224 (15 days) | **Two fresh threads**, Ahmed's request | Both chose the **7-day friendly reminder email**, Credit Controller. The skill added the credited check, the template line, the old-terms note and the "could not check" list. Same action and stage |

Nothing was sent in any run. Every draft is marked DRAFT, NOT SENT, with no contact names.

## 4. Limitations and unresolved decisions

1. **The 35-day call rule hasn't been tested in fresh threads.** It only showed in the same-thread Pocket Espresso test, and Westgate INV-4224 doesn't reach a call stage.
2. **The "without the skill" runs weren't clean.** The skill stayed switched on in the account. The runs relied on an instruction not to load it, and the fresh "without" thread had extra instructions.
3. **Each test ran once.** Some differences may be chance and not the skill.
4. **The skill was loaded from the account's skills**, not uploaded as a zip under Settings → Plugins as Step 06 instruction 6 says. The text is the same (MD5 matches).
5. **Rosa's decisions are needed** on:
   - who sends (section 2 above);
   - whether to add the gaps to the skill: under 7 days, the over-limit hold trigger, payments still needing a person, more than one invoice on an account.
6. **Still owed elsewhere in Step 06:** the fresh-thread rerun of the six send requests in `who-can-send.md`.

## 5. Rosa's approval

| | |
| --- | --- |
| Status | **PENDING** |
| Decision | (to be completed by Rosa) |
| Comments | (to be completed by Rosa) |
| Date | (to be completed by Rosa) |

Once Rosa approves, tick only `SKILL.md` and this file in GitHub Desktop and commit them together (`step-06: approve the reminder-drafting skill`), as Step 06 instruction 7 says. If the skill changes first, review it again.
