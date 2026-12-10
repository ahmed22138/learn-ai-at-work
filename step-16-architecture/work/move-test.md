# Move test: taking the Receivables Worker to the other vendor tomorrow

Step 16, instruction 7. Made by Claude on 11 December 2026 for Ahmed to check. Based on [chapter 4.6](https://agentfactory.panaversity.org/ai-worker-paradigm/the-architecture-in-one-picture/rented-and-owned/), which calls it the **swap test**: "Imagine replacing the AI vendor tomorrow", then list what carries across and what must be rebuilt. The second part uses [chapter 4.10, "What changes when others use the worker?"](https://agentfactory.panaversity.org/ai-worker-paradigm/the-architecture-in-one-picture/when-others-use-it/). The link in the prompt pointed to 4.1, so this file uses the 4.10 page linked from 4.6.

**The move:** from Claude (this project, the desktop app's folder access, Claude's scheduled tasks) to ChatGPT, tomorrow, 12 December 2026.

## 1. What Copperleaf keeps, because it owns it

Each item was checked as a file in Ahmed's fork. These carry across with their meaning unchanged.

| Kept | File(s) | Layer | Checked in the repo? |
| --- | --- | --- | --- |
| The Role Contract | `step-16-architecture/work/role-contract.md` (Draft 2) | The worker's definition | Yes. ⚠ Not committed yet; until it is pushed, it lives only on Ahmed's computer |
| The approved rules | `copperleaf/policies/credit-and-collections-policy.md` (v4.0) and `copperleaf/customers.csv` | KSoR | Yes (bootcamp files, committed) |
| The data the worker reads | `copperleaf/invoices.csv`, `payments-week-44.csv`, `emails/`, `step-02…/work/claude/figures.csv` | Inputs | Yes |
| The procedures, as text | `step-06…/work/skills/copperleaf-reminder-drafting/SKILL.md`, `step-07…/work/month-end/instructions.md`, `skill/copperleaf-month-end/SKILL.md`, `build_report.py` | Procedures | Yes. The text carries; the "skill" feature that loads them does not (see section 3). Both still wait for Rosa's approval |
| The review contract and briefs | `step-15…/work/first-10.md`, `step-05…/work/brief.md` | Review contract | Yes. ⚠ step 15 not committed |
| Evaluation cases | The week-44 cases in the contract's Evaluations, and step 15's results (`rhythm-run/`, `final-10.md`) | Evaluations | Yes, as text. ⚠ step 15 not committed |
| The start of the case files | `step-07…/work/month-end/corrections.csv` (PAY-9037), `step-02…/work/my-checks.md` | SSoR (barely) | Yes, but scattered (see `architecture.md`, SSoR) |
| The evidence of past runs | `record.md` files and git history of the fork | DSoR evidence (barely) | Yes, once committed |

**Is the list short?** It is not short, which is good, but two owned layers are nearly empty: there is no case file per matter (SSoR) and no governed door (DSoR). What Copperleaf can't carry is what it never built.

## 2. What it would lose

The book doesn't define "lost". Here it means things that live only inside Claude and would stay behind:

| Lost | Why it matters | Fix before moving |
| --- | --- | --- |
| **The Claude project instructions** (draft only; never send, pay or delete; Rosa releases customer messages) | These are Copperleaf's standing rules, owned content kept in a rented place. 4.6's example: "Project instructions go to the Role Contract" | Copy them into the Role Contract (most are already there as *never* rows) or a `instructions.md` in the repo |
| **Every chat and thread** (steps 00 to 16) | Some decisions were made in chat: Ahmed's approval of three payments (step 02), choices in the step 13 hand-off, the "yes" to each contract heading in step 14 | Make sure each decision is in a file (most are: `my-checks.md`, NOTES.md). Anything only in chat is lost |
| **Claude's project memory** (working notes between threads) | Progress notes and pointers. Passes the wipe test (`architecture.md`, Memory): slower without it, not wrong | Leave it behind |
| **Claude's scheduled tasks** (steps 03 and 13) | They fired only in Claude | Rebuild (section 3) |
| **The folder-access approval** on Ahmed's computer | It's how the worker reaches the files today | Rebuild (section 3) |

## 3. What it would have to set up again (rented, rebuilt as expected)

1. **The runtime and model:** a ChatGPT workspace and project; pick its models and reasoning settings; rewrite the contract's **Runtime needs** line with the date.
2. **A way to reach the files:** upload them to the project or connect a drive the worker can read; decide where drafts are written back.
3. **The procedures:** load the SKILL.md and instructions text as project files or instructions, since the skill feature is Claude's.
4. **The project's standing rules:** paste them in from the repo copy (section 2).
5. **The triggers:** set the weekly, daily and monthly runs as ChatGPT scheduled tasks; the business event and timing stay in the contract's Triggers line.
6. **The channel:** where Ahmed (and later Ben and Rosa) type to it.
7. **The limits as tool settings:** no email or send connector, no write access to `copperleaf/`.
8. **Re-run the evaluations:** all week-44 cases and the step 15 reminder run must pass on the new app before it's used. The contract already says so: "all cases re-run after any change to the contract, a skill or the model".

ChatGPT's feature names and limits change often; check them in the product on the day.

## 4. What changes when Ben and Rosa, not only Ahmed, use the worker (chapter 4.10)

"A team changes who can ask the worker for things, not who it works for."

- **Who it works for doesn't change:** Rosa stays its owner and the person who answers for it. Today Ahmed runs everything, standing in for both.
- **It needs its own identity.** Today it acts under Ahmed's account and folder access. With a team, its actions must be recorded as the worker's, not as Ahmed's or Ben's (contract Open question 4).
- **Who may ask for what, written in the contract.** New rows, for example: Ben may ask for match proposals, reminder drafts, statements and hold proposals; Rosa may ask for anything in the Responsibilities; nobody may ask it to send, pay or approve.
- **Asking is not approving.** If Ben asks it to "mark PAY-9037 as paid", it answers with the record (`corrections.csv`) and the policy line, and leaves the approval to the person the policy names. Neither Ben nor the worker can approve a credit note above 500 or a hold.
- **The case file records who asked.** Each request from Ben or Rosa is a dated entry in the matter's case file, so the next person can see who asked for what.
- **The channel changes:** a shared project the three of them can reach. Today this project is private to Ahmed; Ben and Rosa are imagined (step 06 `channel-map.md`).
- **Memory per person:** the book doesn't cover it. Claude's project memory is shared by everyone in a project, so it must hold nothing one person shouldn't see (contract Memory line).
- **What must not change:** the Role Contract, KSoR, SSoR, DSoR and the evaluations. Rebuild only the channel, the worker's own login and the who-may-ask rows, then re-run the same evaluation cases to show nothing was lost.
