# Step 16: Architecture in One Picture

## What I made

| File | What it is |
| --- | --- |
| `work/architecture.md` | The six layers (channels, runtime, memory, KSoR, SSoR, DSoR) for the Receivables Worker today, with a Claude column, plus every copy of the rules, the wipe test, a case-file sketch and the six DSoR checks |
| `work/move-test.md` | What Copperleaf keeps, loses and sets up again if it moves vendor tomorrow (4.6), and what changes when Ben and Rosa use it (4.10) |
| `work/role-contract.md` | Draft 3: KSoR, memory and case files named; change log line (Rosa, pending) |

## Amira's answer: if the AI company changes its product, what does Copperleaf lose?

> **Claude's draft (282 words), from `architecture.md` and `move-test.md`. The README asks for this in my own words: rewrite it before submitting.**

Amira, the short answer: if the AI company changes its product, Copperleaf loses some setup work, not its business, as long as the important things are kept in our own files.

The Receivables Worker has six layers. The top two are rented: the chat where we talk to it (the channel) and the program and model that do the work (the runtime). Those belong to the vendor and will change, so we expect to set them up again: the project, the model, the file access, the schedules and the no-send settings.

The layers that matter are owned, and they are plain files in our own repository: the credit policy, which is the one approved rulebook; the customer list with the credit limits; the Role Contract that says what the worker may and may not do; its procedures and checks; and the record of confirmed payments. If we moved to another vendor tomorrow, all of these would come with us unchanged, and we would re-run the same test cases before trusting it again.

What we would lose today is anything that only lives inside the vendor's app: the project instructions, decisions made only in a chat, and the app's memory. The memory is fine to lose; the work would be slower, not wrong. The instructions and chat decisions are not, so we must copy them into our files now.

Two owned parts are still weak. We have no single case file per matter, so where a payment or dispute stands is spread over several files, and no proper "door" that checks every action. That is why the worker only drafts and recommends today. Fixing those, not choosing a vendor, is what protects us.

My answer, in my own words: [COMPLETE]

## Checked by me

- [ ] Every "where it lives" in `architecture.md` checked against my repo and my apps (including what Claude's and ChatGPT's memory settings show): [COMPLETE]
- [ ] Every "keep" in `move-test.md` checked as a real file in my repo: [COMPLETE]

## One prompt I changed before pasting it, and why

- Which prompt: [COMPLETE]
- Why (in my own words): [COMPLETE]

## Defence

- Link to my recorded project defence: [COMPLETE]

## Hours

- Hours this step took me: [COMPLETE]

## Check yourself

The book's [Check yourself](https://agentfactory.panaversity.org/ai-worker-paradigm/the-architecture-in-one-picture/check-yourself/) round, done on my own, without AI help.

| Exam domain | My score | Sections to re-read (if under 70%) |
| --- | --- | --- |
| [COMPLETE] | | |

## Reflection

- What I learned: [COMPLETE]
- What was hard, and how I got past it: [COMPLETE]
- What I will learn next on my own: [COMPLETE]
