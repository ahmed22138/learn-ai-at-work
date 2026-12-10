# Step 09: Model choices for Copperleaf jobs

**Checked on:** Thursday, 10 December 2026
**App:** Claude (I don't use ChatGPT for this step)

Models and settings change often. This table is a snapshot of the Claude models that are current today. Before I rely on it, I check that each one actually appears in my own model picker, and I strike out any that don't.

## Models I'm choosing from (current today)

| Model | What it's good for |
| --- | --- |
| Claude Opus 5.5 | The strongest for careful, multi-step reasoning. Slower, and uses more of my limit. |
| Claude Sonnet 5.5 | The everyday workhorse: strong and quick. A good default for most jobs. |
| Claude Haiku 5.5 | The fastest and lightest. Good for short, simple tasks. |

**Effort / thinking:** the "Extended thinking" switch in the Claude app. With it on, Claude reasons before it answers: slower, but more careful.

## My choices

| Job | Claude model | Effort / thinking | Why (one line) |
| --- | --- | --- | --- |
| Matching payments | Claude Opus 5.5 | Extended thinking **on** | Dozens of payments matched to invoices by exact amount, where one wrong match changes the receivables, so accuracy matters more than speed. |
| Month-end report | Claude Opus 5.5 | Extended thinking **on** | A long, multi-step job with totals, aging buckets and policy rules that all have to agree with each other. |
| Drafting a reminder | Claude Sonnet 5.5 | Extended thinking **off** | A short draft from a set stage in policy 5.1, so a quick, strong writer is enough, and I check every draft anyway. |
| Summarising a customer email | Claude Haiku 5.5 | Extended thinking **off** | One short email, quick to read and quick for me to check, so speed wins. |
| Decision note for Amira | Claude Opus 5.5 | Extended thinking **on** | It weighs options and risks for a manager's decision, so it needs the deepest reasoning and a clear argument. |

## Rule of thumb I took from this

- **Numbers, many steps, or a decision someone acts on:** strongest model, thinking on.
- **Short writing from a clear template:** middle model, thinking off.
- **Quick read or summary of one small item:** fastest model, thinking off.
- Whichever model I pick, **I still check the output myself**. A stronger model makes fewer mistakes, but it isn't proof.
