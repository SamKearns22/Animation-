# Ledger: huangderful

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 5.2%; 3 chats, 0 rounds, 0 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-04 | 33b4dc60 | est | sonnet | auto |  | 1.52 |  | 0 | 0 |
| 2026-12-04 | 8ee2c3c9 | est | opus | auto |  | 2.4 |  | 0 | 0 |
| 2026-12-04 | 6fc5ed0a | est | sonnet | auto |  | 1.28 |  | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-04 33b4dc60 (auto): 140 steps, history 291k at the end; Claude's words (thinking and writing) 41.3%, tool search 18.7%, pictures 12.4%, renders 7.1%, start-up reading 6.9%, small shell commands (listing, moving, copying) 4.2%, reading kit code 2.4%, whole-file .py read 1.9%, app tools (chats, files sent) 1.4%, messages and reminders 1.3%, film-file search 0.8%, page.py 0.7%, routine 0.5%, running checks and tools 0.3%, memory lapses (re-paying for the whole chat after a gap) 0.2%
- 2026-12-04 8ee2c3c9 (auto): 128 steps, history 273k at the end; Claude's words (thinking and writing) 40.6%, tool search 24.4%, start-up reading 11.2%, renders 10.4%, pictures 4.3%, film-file search 1.8%, whole-file .py read 1.8%, running checks and tools 1.3%, app tools (chats, files sent) 1.2%, messages and reminders 1.2%, small shell commands (listing, moving, copying) 0.9%, reading notes 0.6%, routine 0.2%, reading kit code 0.1%
- 2026-12-04 6fc5ed0a (auto): 151 steps, history 261k at the end; Claude's words (thinking and writing) 38.6%, tool search 12.5%, film-file search 12%, pictures 11.8%, start-up reading 10.2%, messages and reminders 3.2%, renders 3.1%, app tools (chats, files sent) 2.9%, small shell commands (listing, moving, copying) 1.8%, running checks and tools 1.6%, edit results 1%, routine 0.5%, page.py 0.4%, reading kit code 0.4%, tool lookups 0.1%, reading film code 0.1%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-04 33b4dc60 (auto): Claude's words 41.5%, carried history 28.6%, new writes 18.3%, start-up floor 11.6%. Biggest origins: Claude's words 69.9%, start-up floor 11.6%, result: tool search 6.7%. Leftover 0%
- 2026-12-04 8ee2c3c9 (auto): carried history 34.2%, Claude's words 30%, new writes 20.9%, start-up floor 14.9%. Biggest origins: Claude's words 54%, result: tool search 20.2%, start-up floor 14.9%. Leftover 0%
- 2026-12-04 6fc5ed0a (auto): Claude's words 34.9%, carried history 31.2%, new writes 18.6%, start-up floor 15.4%. Biggest origins: Claude's words 58.2%, start-up floor 15.4%, result: pictures 8.2%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 12% of the film (0.60% of a week over 3 chats: start 0.60, re-learning 0.00; 0.20% a chat; step-1 context re-read is 12% of a chat on average).
- 2026-12-04 33b4dc60: step-1 context 41k; first real work at step 5 (0.03% of a week); read before it: notes/ledger/sam/wfxtgszu.md 0.3k
- 2026-12-04 8ee2c3c9: step-1 context 42k; first real work at step 31 (0.54% of a week); read before it: source/nvidia_swoop.py 8.8k, source/huangderful.py 3.3k, source/mouths.py 2.4k, guides/acting-set.md 1.9k, source/actingset.py 1.6k, /tmp/claude-0/s/807126270309/scratchpad/t1.png 1.6k
- 2026-12-04 6fc5ed0a: step-1 context 42k; first real work at step 3 (0.03% of a week); read before it: 
