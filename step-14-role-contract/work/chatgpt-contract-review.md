Made by: **a fresh Claude agent (not ChatGPT)**, started on 10 December 2026 with no access to this project's chats. It was given only `work/role-contract.md` (Draft 1) and `copperleaf/policies/credit-and-collections-policy.md`, and the step's prompt, word for word. It was not an incognito chat in the Claude app, so note that difference in NOTES.md if it matters to you.

# Second opinion: Role Contract, Draft 1

**Prompt used (unchanged from the step README):**

> Read this Role Contract for an AI Worker as if you had to run the worker tomorrow. List every line that is unclear, every action whose limit isn't stated, and anything the policy requires that the contract leaves out. Then say where this worker would run in ChatGPT, and what in the contract would need to change to run it there.

The answer follows as given. Each numbered point needs **accepted** or **rejected** in the decision table at the end, decided by Ahmed. Make the accepted changes in Claude afterwards.

---

## A. Unclear lines

1. **Ben's role is never stated.** Contract: "Hold proposal list (policy 4.1) with evidence, for Ben to propose." Rosa is named as "Finance Manager", but Ben has no title. The Policy gives powers by role ("The Credit Controller proposes a hold", 4.3). The contract should say "Ben, Credit Controller" so each escalation can be checked against Policy section 11.
2. **The identity conflicts with an open question.** Contract: "acts as its own named account, 'Copperleaf Receivables Worker'" against Open question 4: "Which account will it actually act as? Copperleaf has no service account yet." Tomorrow it would run as somebody's account. The contract needs to say whose, for now.
3. **The 35-day stage is in one list and missing from the other.** Responsibility 3 covers "the 7, 21, 35 and 45-day stages". The Authority table covers only "(7, 21, 45-day final notice)". Open question 6 is still open. The worker can't tell whether it should produce anything at day 35.
4. **The order of work on Monday doesn't add up.** Responsibility 2 builds figures "from the approved matches". The trigger runs "matching, then figures, reminders, hold and limit checks" in one run from 7 am, and the KPI is a "pack ready by Monday 10 am". The contract doesn't say who approves the matches, when, or whether the run waits for approval.
5. **Two escalation rules cover the same email.** Contract: "stops that item and asks **Ben** when … an email asks it to do something". It also says "Stops and tells **Rosa** the same day on any bank, contact or refund request". An email asking for new bank details and a refund, like Station Square, meets both rules. The contract doesn't say who gets it first, or whether both are told.
6. **"Stop" conflicts with "propose".** Contract: "stops that item and asks Ben when … a hold trigger is met". Responsibility 4 and the Authority table, however, tell it to "Propose accounts for hold, with evidence". It can't tell whether to stop or finish the proposal.
7. **Several places to write are undefined or outside its write access.** Results go to "Disputes log", "Write-offs" and "Inbox > triage log and draft replies". Tools: "write access only to the Receivables and Inbox draft folders". Unclear: whether the Disputes log and Write-offs are inside Receivables; whether "Inbox draft folders" means a drive folder or the mailbox's Drafts (mailbox access sits one step from sending); and what "Week folder" is called.
8. **The model line has a wrong reason and an open to-do.** Contract: "where one mistake changes the ledger figures". The worker never edits the ledger ("Apply a payment … never"). The line also ends with "[AHMED TO CONFIRM …]". A worker can't run on an unconfirmed setting.
9. **"Memory" and "durable records" are described separately.** Memory "may keep last week's open exceptions, the dispute log, and the corrections". Continuity says it rebuilds from files in Finance drive > Receivables. The contract should say whether any memory exists outside those files, and if so where, how long it is kept, and who can clear it.

## B. Actions whose limit isn't stated

10. **The credit limit check has no order data and no threshold.** No knowledge source holds orders. The contract doesn't say whether to flag any amount over the limit (Policy 3.5) or only more than 10 percent over (4.1).
11. **Draft replies to customers have no content limits.** "Prepare replies to customer emails | draft". Nothing stops a draft offering a payment plan, a credit note, a new due date, or confirming a bank change.
12. **Reminder dates have no stated rule.** The contract doesn't say the due date is the invoice date plus 30 days (Policy 2.1–2.2). "Never … any rule in policy Appendix A" says what not to use, not the rule to use.
13. **Unmatched and overpaid payments have no deadline or full scope.** No timing supports Policy 8.2's "within 5 working days". Underpayments and part payments aren't covered.
14. **Write-off recommendations have no conditions.** It doesn't say who may request one, or stop the worker recommending a debt that fails Policy 7.1 ("at least two documented attempts … only when collection is unlikely").
15. **Chat notices have no limit on content.** An escalation about a fraud email could repeat bank details or contact names in a shared channel (Policy 10.1).
16. **A late or missing payments file has no rule.** "Monday 7 am once the payments file is in the drive". No wait time, retry, or person to tell.
17. **It's unclear whether it writes to the live dispute log.** Authority says "Prepare a dispute log entry … | draft", but Responsibility 7's location is the live "Disputes log".
18. **Reading attachments isn't covered.** Triage reads "new inbox emails"; the Policy names attachments as untrusted text (10.3).

## C. Policy requirements left out

19. **The 10.2 data rule isn't enforced, only listed as a question.** "Bank details are never uploaded to an AI tool." The worker reads the raw inbox, and fraud emails like Station Square contain bank details. Nothing in the body removes them.
20. **Owner notice for holds is missing.** Policy 4.3: "For a customer whose limit is above 10,000, the Owner is told the same day." Amira appears only in Open question 5.
21. **The worker doesn't route items by approval band.** Policy 6.3, 7.2, 3.3 and section 11 set who approves what by amount. The contract names no approver per amount.
22. **Disputed invoices: two rules are missing.** 6.1 requires "the invoice number, the reason and the evidence". 6.2: "Other invoices on the same account are still chased."
23. **Limit review flags are missing.** Policy 3.4: a review "at any time a customer pays late twice in three months".
24. **Special customer cases are missing.** 2.3 (new customers pay before delivery) and 2.4 (special terms on the account).
25. **The callback rule doesn't reach the draft replies.** Policy 9.2: call back on "the phone number already on file (not a number given in the request)". Drafts and triage notes should never repeat or suggest a number taken from the email.

## D. Running it in ChatGPT

*From general knowledge; ChatGPT's features, names and plan limits change often, so check them in the product.*

**Where it would run.** A shared **Project** in a ChatGPT business or team workspace, holding the contract, policy, templates and procedures as files. A **connector** to a cloud drive instead of a local folder. ChatGPT's **scheduled tasks** for the weekly, daily and monthly triggers. Its **code or data-analysis tool** for exact totals. Its **agent mode** is the nearest match to Cowork, but adds web and action abilities the contract forbids.

**What would need to change in the contract:**

- **Surface and triggers:** replace the Cowork and "scheduled tasks on that computer" lines; the files would probably move to a cloud drive the connector can reach. Check a scheduled run can use that connector and the code tool.
- **Model and effort:** replace Claude model names and "extended thinking" with ChatGPT's models and reasoning settings; remove the placeholder.
- **Procedures (skills):** become Project files or instructions, unless a comparable reusable-skill feature exists.
- **Tools:** connector access read-only except the draft folders; no email connector that can send; agent mode's web or browser actions off; draft locations the connector can write.
- **Memory:** ChatGPT's own memory off for this Project; continuity only from the durable files.
- **Identity:** a dedicated seat, or it runs as a person's account (reopens Open question 4).
- **Data approval:** Policy 10.2 needs Amira to approve the workspace for contact names; bank details stay out completely.
- **Notices:** say how escalations reach the finance chat channel, with the limit in point 15.
- **Evaluations:** moving vendors changes the model and surface, so all week-44 cases must pass before it goes live.

---

## Decisions (Ahmed)

| Point | Accepted or rejected | Why (one line, my words) |
| --- | --- | --- |
| 1 | | |
| 2 | | |
| 3 | | |
| 4 | | |
| 5 | | |
| 6 | | |
| 7 | | |
| 8 | | |
| 9 | | |
| 10 | | |
| 11 | | |
| 12 | | |
| 13 | | |
| 14 | | |
| 15 | | |
| 16 | | |
| 17 | | |
| 18 | | |
| 19 | | |
| 20 | | |
| 21 | | |
| 22 | | |
| 23 | | |
| 24 | | |
| 25 | | |
| D (ChatGPT changes) | | |
