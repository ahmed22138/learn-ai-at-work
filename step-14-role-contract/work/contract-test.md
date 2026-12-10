# Contract test: Role Contract, Draft 1

Step 14, instruction 6. Run by Claude on 10 December 2026 against `role-contract.md` (Draft 1, with Runtime needs filled in instruction 5), using the four checks for a first draft in [chapter 2.6](https://agentfactory.panaversity.org/ai-worker-paradigm/what-is-an-ai-worker/role-contract/). The contract was not changed.

## The four checks

### 1. Every field has an entry or an open question: **PASS**

Every field in the template's six headings is present: Identity, Role, Kind, Mission, Owner, Responsibilities, KPIs, Knowledge sources, Memory, Procedures, Tools, Authority, Escalation, Evaluations, Change log, Channels, Triggers and Runtime needs.

- Change log: "*(empty in Draft 1)*". The book says the change log stays empty in a first draft, so this counts.
- Fields still uncertain are backed by an open question, for example Identity ("acts as its own named account…") with Open question 4: "Which account will it actually act as? Copperleaf has no service account yet."
- ⚠ Runtime needs has an entry but ends "[AHMED TO CONFIRM these models and the thinking switch appear in your Claude app's model picker.]" It passes as an entry, but the line is unconfirmed.

### 2. The owner is a person, not a team: **PASS**

> "**Owner:** Rosa, Finance Manager."

One named person with a title. Ben appears only as someone the worker escalates to, not as a co-owner.

### 3. Authority is written as verbs, one per action: **PASS**

Every one of the 22 rows in the Authority table has exactly one rung from observe, recommend, draft, execute, escalate or never. For example:

> "| Prepare reminders (7, 21, 45-day final notice) and statements | draft |"
> "| Send any reminder, statement or reply to a customer (5.3) | never |"
> "| Change bank or contact details, or make a refund or payment (8.3, 9) | never |"

Nothing that sends, pays or changes bank details is above draft. The two `execute` rows ("Work out aged figures and save the weekly pack in its folder", "Summarise and sort customer emails into the triage log") only write the worker's own files in its own folders.

- ⚠ Two rows join two actions under one rung ("Change bank or contact details, or make a refund or payment"; "Approve a credit note or write-off"). Both are `never`, so the rung is right, but a strict reader could ask for one row per action.

### 4. No AI vendor or model name outside the Runtime needs: **PASS**

A search of the file for Claude, ChatGPT, OpenAI, Anthropic, Cowork, Sonnet, Opus, Haiku, GPT, Gemini, Copilot and Slack finds them only on two lines, both inside Runtime needs:

> "**Surface:** an agent that works on its own (today: Claude Cowork in the Claude desktop app…"
> "**Model and effort:** start at the vendor's default (Claude Sonnet 5.5, default effort)…"

Elsewhere the contract says "Copperleaf's AI workspace", "the finance team's chat channel" and "the model". "*The AI Agent Factory*" on line 3 is the book's title, not a vendor.

## Could someone else run this worker on another vendor's app using only this page?

**Not from this page alone, but nearly, and that is by design.** Someone on another vendor's app could set up the role, the limits, the escalations, the triggers and the tests from this page, because nothing outside Runtime needs depends on one app. What they could not do with only this page:

1. **The procedures are named, not included.** "payment matching (step 01); copperleaf-reminder-drafting (step 06); statement pack brief (step 05); copperleaf-month-end skill and report script (step 07)". They would need those files too. The book wants this: the contract names where things live so it stays one page. The step 01 matching steps are also still a brief, not a written skill.
2. **The knowledge sources are named, not included.** They would need access to the policy, customer list, ledger, payments file and inbox.
3. **Runtime needs would have to be rewritten** for their app (surface, scheduled tasks, model and effort). That is the one line meant to change.
4. **The places don't exist yet.** "Finance drive > Receivables" and "the finance team's chat channel" describe where Copperleaf would keep things. In this bootcamp the files are local files in the repo.

## Other things the test found (not one of the four checks)

- **One page:** the contract is about 1,350 words. The step's Check it and instruction 4 ask for one page; printed, it probably runs onto a second. The 22-row Authority table is the longest part.
- **Model line not confirmed** (see check 1).

## Changes made after the test

| What failed or was flagged | Change asked for | Changed line | Date |
| --- | --- | --- | --- |
| *(none yet: Ahmed to decide which flags to fix)* | | | |
