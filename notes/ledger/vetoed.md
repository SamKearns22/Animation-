# Ledger: vetoed

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate 20.0% of a week; spent 2.94% (-17.06); 3 chats, 0 rounds, 0 notes, 0 repeated.**

**Stages (tracked quietly):**

| stage | planned % | done | spent at its end | steps |
|---|---|---|---|---|
| plan | 1 | 2026-12-17 | 0 | 30 |
| cast | 2.8 |  |  |  |
| sets | 0.3 |  |  |  |
| board | 1 | 2026-12-17 | 0.85 | 62 |
| moves | 7.4 |  |  |  |
| animatic1 | 2.2 |  |  |  |
| round | 5 |  |  |  |
| final | 1.5 |  |  |  |

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-17 | 809278e6 | est | opus | auto |  | 0.85 |  | 0 | 0 |
| 2026-12-17 | 65c8a0fb | est | opus | auto |  | 1.08 |  | 0 | 0 |
| 2026-12-17 | 31c9a535 | est | opus | auto |  | 1.01 |  | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-17 809278e6 (auto): 63 steps, history 150k at the end; Claude's words (thinking and writing) 32.1%, tool search 26.5%, start-up reading 20.4%, edit results 4.6%, messages and reminders 4.2%, renders 3.4%, page.py 2.3%, pictures 2.1%, app tools (chats, files sent) 2.1%, small shell commands (listing, moving, copying) 1.1%, reading notes 0.8%, film-file search 0.5%
- 2026-12-17 65c8a0fb (auto): 70 steps, history 187k at the end; Claude's words (thinking and writing) 32.4%, tool search 25.5%, start-up reading 12.7%, page.py 5%, edit results 4.8%, pictures 4.3%, messages and reminders 4.3%, film-file search 3.6%, renders 3.5%, small shell commands (listing, moving, copying) 1.6%, whole-file .py read 1%, app tools (chats, files sent) 0.9%, running checks and tools 0.3%
- 2026-12-17 31c9a535 (auto): 92 steps, history 147k at the end; Claude's words (thinking and writing) 32.7%, tool search 27.6%, start-up reading 14.9%, page.py 12.7%, messages and reminders 5.4%, running checks and tools 3.7%, renders 1.8%, film-file search 0.5%, app tools (chats, files sent) 0.5%, git and saving 0.2%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-17 809278e6 (auto): Claude's words 30.6%, start-up floor 28.4%, new writes 23%, carried history 17.9%. Biggest origins: Claude's words 44.7%, start-up floor 28.4%, result: tool search 15.1%. Leftover 0%
- 2026-12-17 65c8a0fb (auto): Claude's words 29.8%, new writes 29%, carried history 24.2%, start-up floor 17%. Biggest origins: Claude's words 43.5%, result: tool search 23.6%, start-up floor 17%. Leftover 0%
- 2026-12-17 31c9a535 (auto): Claude's words 31.8%, carried history 23.3%, start-up floor 22.8%, new writes 22.2%. Biggest origins: Claude's words 50.1%, start-up floor 22.8%, result: tool search 16.2%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 45% of the film (1.32% of a week over 3 chats: start 1.30, re-learning 0.02; 0.44% a chat; step-1 context re-read is 18% of a chat on average).
- 2026-12-17 809278e6: step-1 context 58k; first real work at step 32 (0.42% of a week); read before it: guides/job-packs.md 2.2k, guides/film-quality-rules.md 2.1k, notes/_template.md 1.5k, /tmp/vet/strip.jpg 1.6k, guides/satire.md 1.3k, source/midterminal.py 1.1k
- 2026-12-17 65c8a0fb: step-1 context 44k; first real work at step 47 (0.69% of a week); read before it: source/midterminal_moves.py 4.6k, source/midterminal.py 4.2k, notes/vetoed.md 3.4k, source/rough.py 3.2k, source/huangderful_s4.py 2.6k, /tmp/claude-0/s/105808530744/scratchpad/exp/all1.jpg 3.2k
- 2026-12-17 31c9a535: step-1 context 44k; first real work at step 21 (0.19% of a week); read before it: source/toolhealth.py 3.1k, notes/next-jobs.md 3k, guides/job-packs.md 0.5k, notes/tool-health-fix-17dec.md 0.2k
