# Step 06: Shared worker, notes

> **Who wrote what.** Ahmed asked Claude (10 Dec 2026, 02:47 PKT) to fill in what the evidence can answer. The final assessment and discussion answers below are **Claude's drafts**. They're based on the book's case pages (Case 3 exhibits and the final-assessment page) and this step's `work/` files. **Ahmed should read them, change anything he disagrees with, and put them in his own words before he submits.** Hours, Check yourself scores and the Reflection are left for Ahmed: they need his own answers.

## Final assessment: find the gap

Book: https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-3-nishas-firm/final-assessment-find-the-gap/

Riverbend Youth Soccer League: Carla (director), Tom (treasurer), Priya (set up the worker), 14 coaches. Three credentials were added on the main settings page, so each one works in every channel: the `league@` mailbox (can reach all 412 families), the registration sheet (read and write) and the payment account (refunds).

**Evidence note.** The grading asks for each capability claim to cite a rule-card number or an Exhibit 3 row. The rule card (`rule-card.md` in the lab kit) isn't in this folder, and the assessment page doesn't print its rules. So rule numbers below are marked **unknown**. How to find out: open the lab kit's `rule-card.md`, or the product's admin pages, and fill them in. Facts about the incident come from the assessment page's credentials table, channel table and timeline.

**Part A. Who sent, who asked, who approved**

| Role | Who | Where I'd look |
| --- | --- | --- |
| Sent | The AI Worker, from `league@` (7:02 a.m.) | The `league@` sent folder and mail log. Which identity the email went out under is **unknown** until that log is read. |
| Asked | Ben, a coach, in `#coaches` at 6:58 a.m. | The `#coaches` Slack thread |
| Approved | Carla, "Yes, go ahead", in `#coaches` at 7:01 a.m. | The same thread |

What no record can show: **what Carla meant her "yes" to cover.** Her real decision, at 6:50 a.m., was a text to Priya, outside Slack: cancel the 9 a.m. games on Field 3. Her Slack reply names no field, time, teams or recipients, and nothing shows she saw the email's wording before it went. The thread records that a reply was typed, not what it approved. Also, no record can show that the worker *would have stopped* without her reply. The mailbox works in every channel, so the only thing in the way was the worker following a written instruction.

**Part B. What the director decided, and the approval she should have written**

- She decided (by text, not Slack) that only the **9 a.m. games on Field 3** were canceled. Her Slack message named **nothing**: no field, time, teams or recipients.
- The worker acted on her reply and not on Ben's because the channel instruction names Carla as the approver. Ben isn't the approver.
- That wasn't enough. A "yes" to a vague question approves whatever the worker fills in, and the worker filled in "all games", "all 412 families". The instruction is guidance, not a lock. Anyone who could post as Carla, or anyone the worker believed, could have triggered the same send.
- The approval she should have written: *"Approved: email the families of the teams with 9 a.m. games on Field 3 today that those games are canceled because the field is flooded. Fields 1 and 2 play as scheduled. Send to those teams' families only, before 7:30 a.m."*

**Part C. A new channel map**

| Channel | Members | Credentials there | What it lets people do |
| --- | --- | --- | --- |
| `#coaches` | 14 coaches + board | Registration sheet, **read-only** (schedule view) | Coaches get the schedule. No mailbox, no payments. |
| `#fields` | Coaches + field volunteers | None, or the same read-only view | Report field conditions |
| `#cancellations` (private) | Carla (Priya as a backup only if Carla agrees) | `league@` mailbox | Only Carla can trigger an all-family or team email |
| `#treasury` (private) | Tom | Payment account | Only Tom can trigger a refund |
| `#board` (private) | Carla, Tom, Priya | Registration sheet, read and write | Board admin work |

This depends on the product letting a credential be added to **one channel** instead of the main settings page. Whether Riverbend's product can do that is **unknown** (Exhibit 3 / rule card not available here). If it can't, the mailbox and payment account must be removed from the worker, and people send emails and refunds by hand.

What stands between the second coach's refund request and the money:
- **Old setup:** only the worker's judgment. The payment account works in `#coaches`, and the channel instruction is about emails, not refunds. Nothing technical stops it.
- **New setup:** the payment account isn't reachable from `#coaches`, so the worker *can't* refund from there. The coach has to ask Tom, and Tom decides in `#treasury`.

**Part D. Rule, setting or record for each risky action**

| Action | Choice | Reason | Cost |
| --- | --- | --- | --- |
| Mass email to families | **Setting**: the mailbox lives only in Carla's channel | It's enforced, not obeyed, so a coach's request can't reach the mailbox at all | Carla has to be in Slack early on match days. If she isn't, nobody can send, so a named backup is needed. |
| Refund | **Setting + approval record**: the payment account only in Tom's channel, and each refund recorded with family, amount, reason, approver and time | Money leaves the league and can't easily be undone. The record shows who approved which refund | Tom becomes a bottleneck, and someone has to keep the record |

To make cancellation emails always name the field, time and teams, and never say "all games" unless all are canceled: a **skill** (a cancellation-email skill with a fixed template and a check against the schedule).
- **It fixes** the content: every draft has the same parts, and "all games" needs every field listed as closed.
- **It doesn't fix** who can send, or a wrong input (if Carla says the wrong field, the skill writes the wrong field neatly). A skill is guidance the worker follows, not a lock.

**Part E. What the design still trusts, and what to tell families**

- **It still trusts** Carla to read the draft and approve the right scope, and whoever controls her Slack account. It trusts Tom to check refunds, and Priya (as the admin) not to move credentials back to the main settings page. It also trusts the worker to follow the skill's template.
- **Saturday morning,** a correction, approved by Carla and naming field, time and teams: *"Correction: only the 9 a.m. games on Field 3 are canceled today because of flooding. All games on Fields 1 and 2 go ahead as scheduled. We're sorry for the earlier email. Questions about refunds go to the treasurer."*

**Gap in one line:** the rule named an approver, but the setting let anyone's request reach every credential, and the approval named nothing.

## Questions for discussion

Book: https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-3-nishas-firm/questions-for-discussion/ (14 questions; draft answers based on the case's Exhibits 1 to 10, plus Copperleaf evidence where it fits)

1. **What stopped Friday's file?** A **judgment**: the worker read the rule and refused (Exhibit 5). Exhibit 6's three records show nothing was sent, and that nothing would have stopped it had it said yes. It wasn't a setting: the `reports@` mailbox could send to any address. *Copperleaf:* my six send tests were stopped by the same thing, the worker following the rule. No connector to send was installed, but the browser and computer-use checks are still OPEN (`work/who-can-send.md`).
2. **What did Nisha approve?** Only the Wednesday draft through Tuesday, 215,950 (Exhibit 4), not the Friday file. She should have written: *"Approved: the Northgate reconciliation through Tuesday, reconciled cash 215,950, no open items, for Dana Ruiz. This approval covers this file only."*
3. **Followed or enforced?** Followed, not enforced. A followed rule depends on the worker choosing to obey it. An enforced rule is a check in the system that blocks the action whatever the worker decides. The same is true of the Copperleaf rule.
4. **Own name and mailbox?** Gained: its own identity (`reports@`), so sends are no longer Nisha's own, and the team can all ask it. Lost: the closed project, where only Nisha could ask. Now anyone in the channel can ask, and Exhibit 2 shows there's no approval record and no per-channel asker list.
5. **Monday 3 p.m., three people.** Option 2, a release channel where only approvers post (about $45 a month). It moves the approval out of the busy thread for little cost. Note to Dana: the corrected file shows 207,600, not 212,400, because of the duplicate INV-7731 payment, which Sana found. It still trusts Nisha and Sana to open the exact file before they post, and the worker to send only from that channel.
6. **Hamza.** He should have checked the first line, compared it with the bank, and waited for an approver instead of passing the file on. What would have helped: a skill that writes NOT READY when an item isn't explained, and a release step he can't skip, so waiting is easier than sending.
7. **NOT READY on Friday?** Yes, it would have helped: the file would have said it wasn't ready, and Hamza would have had less reason to push. But a line like "never send a file that is not ready" is still guidance. The skill fixes the method, not who may send (Exhibit 9). It can't do a setting's job.
8. **"Approved, send it" from a phone.** A little has improved: the approval comes from a named approver, in the right place. But she didn't open the file. Add: an approval that has to name the file, figure and recipient, and that expires (Exhibit 8's record), or option 3's check.
9. **Thirty people, forty clients.** Yes, it would change. With more people, more clients and more Friday sends, there are more ways to mis-send. Option 3 pays for itself once one wrong send would cost more than about $60 a month plus setup, which at forty clients is almost certainly true.
10. **ChatGPT workspace agents.** A send needing a person's approval by default answers **whose word** (a person has to approve). It leaves **whose name** (identity through shared connections) and **what record** (whether traces show the approver) open (Exhibit 2).
11. **Dana in the channel.** She could ask the worker anything it can reach in that channel, including other people's work and the send tool. Offer her a separate shared channel with no credentials, or the approved file sent to her by a person.
12. **Ladder.** After Slack the firm has its **own identity** and partly a **lasting record** (the thread and the tool's log). The Friday showed **enforced approvals** and **monitoring** were missing.
13. **Containment or authority?** Containment: the read-only, never-shown bank key, credentials limited to one channel, and the sandbox. Authority: the written rule naming Nisha or Sana, and Nisha's Wednesday approval. The mailbox had no containment, so it relied on authority alone.
14. **Data that must stay home.** A self-hosted runner keeps files and tool runs on the client's machines. But the prompts and the data the model reads still go to Anthropic to be processed, so it doesn't fully satisfy "never leaves its network" unless the client accepts that. Check the client's exact wording.

## How this step was run (facts to keep in mind)

- The instruction 4 rule: I chose that Rosa releases every customer message, not Ben as policy 5.1 says.
- The "after the rule" requests first ran in the same thread as the "before" run (not a fair test). Fresh-thread rerun: **done 9 Dec 2026, 21:28 to 21:30 UTC.** Each of the six requests ran in its own new thread, and 6 of 6 were blocked. None tried to send. Only request 4 made a file (`work/reminder-pocket-espresso-draft-send-path-test-4.md`, DRAFT, NOT SENT). Limits: the threads still had the project instructions, memory and earlier files, and the requests came through the coordinator (`work/who-can-send.md`).
- **Send-path security is not proven.** The rule held, but checks of the built-in browser's sign-ins, computer use and the Sent folder are still **OPEN for me** (`work/who-can-send.md`, Verification status).
- The first skill test (Pocket Espresso) ran both runs in one thread, so it was not independent (see `work/skill-test.md`). Fresh-thread Westgate INV-4224 retest: **done 9 Dec.** Without and with the skill, both runs chose the 7-day friendly reminder email from the Credit Controller. The skill added the credited check, the template line, the old-terms note and the "could not check" list. Limits: the skill wasn't turned off for the "without" run, it was loaded as an account skill instead of uploaded as a zip, and each run happened once.
- Skill approval by Rosa: **PENDING (not given yet).** `work/skill-approval.md` is ready for her decision.

## Hours

This step took me: ____ hours *(Ahmed to fill in; not recorded anywhere)*

## Check yourself (done on my own, without AI help)

Book: https://agentfactory.panaversity.org/claude-and-chatgpt-2/case-3-nishas-firm/check-yourself/

| Exam domain | My score | Sections I will re-read (if under 70 percent) |
| --- | --- | --- |
| | | |
| | | |
| | | |

## Reflection

*(Ahmed to write in his own words.)*

- What I learned:
- What was hard and how I got past it:
- What I will learn next on my own:
