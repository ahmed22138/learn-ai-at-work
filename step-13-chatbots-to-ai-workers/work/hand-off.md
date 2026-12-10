# Hand-off: brief 3 ("what falls due this week")

Step 13, instruction 5. Written by Claude on 9 December 2026 for Ahmed to check.

> **Result: simulated: not run unattended.** The unattended run failed. The result in `hand-off-result.md` was run by hand in this chat.

## What happened, in order (times in PKT, UTC+5)

| Time | What | Where it ran | Outcome |
| --- | --- | --- | --- |
| 9:10 PM | Handed off as a **one-time scheduled task** for 9:25 PM. It was set to start a **fresh thread** in the project, with a complete written instruction, no chat context, and rules to save only `hand-off-result.md`, send nothing and decide nothing | Claude's cloud (a new project thread) | — |
| 9:13 PM | The scheduled task **fired early**, at 9:13 instead of 9:25 | A fresh cloud thread with **no access to my computer's folder** | **Failed safely.** It could not open `figures.csv`, so it stopped without inventing a result, wrote no file and changed nothing, as the instruction said. It took about 12 seconds |
| 9:14 PM | A retry was scheduled for 9:35 PM, set to fire into this same thread (which can reach the folder) | — | **Cancelled at 9:15 PM** before it ran, because I asked for the job to be done now instead |
| 9:15 PM | **Run by hand** in this chat | Thinking on Anthropic's servers; the file work ran on my computer through the Claude desktop app's folder access | **Done.** About 1 minute from start to file saved. Result: 869.02 |

So: **handed off, yes; ran unattended, no.** The only result that exists was made in this chat while I was here, in the same thread that did brief 3. It is not independent of brief 3.

## How the result compares with brief 3

| | Brief 3 (`briefs/03-due-this-week.md`) | Hand-off (`hand-off-result.md`) | Match? |
| --- | --- | --- | --- |
| INV-4247, Bluebell Tea House, due 4 Nov | 50.50 | 50.50 | ✅ |
| INV-4251, Corner Cup Coffee Co., due 6 Nov | 818.52 | 818.52 | ✅ |
| Total | 869.02 | 869.02 | ✅ |

They match exactly, and they match the step README's answer key (869.02). A match is expected, because the same thread ran both from the same file. It does not prove that an unattended run would get the same answer.

## What I learned from the failed run

- **Where the work runs decides what it can reach.** The fresh cloud thread had the instruction but not my folder, so the job could not run, even though the instruction was complete.
- **Stopping was the right failure.** The instruction told it to stop and not invent anything, and it did. The missing result file was the signal.
- **For a real unattended run next time:** use a scheduled task that runs **on my computer** (a local scheduled task in Claude Desktop, which can reach the folder) or a **cloud session on my GitHub fork**. A fresh cloud thread can't reach a local folder.

## My check (Ahmed)

- Did I open `hand-off-result.md` and re-add the total? 
- Did it send anything or change any file other than the two hand-off files? (check **Changes** in GitHub Desktop) 
- Do I count this as simulated in NOTES.md? 
