# Ledger: birthday2

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 3.58%; 2 chats, 0 rounds, 0 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-23 | 2ecb37ac | est | opus | auto |  | 3.47 |  | 0 | 0 |
| 2026-12-23 | 3749fbaa | est | sonnet | auto |  | 0.11 |  | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-23 2ecb37ac (auto): 69 steps, history 281k at the end; Claude's words (thinking and writing) 34.1%, tool search 18.3%, renders 14.4%, pictures 12.5%, start-up reading 7.5%, messages and reminders 3%, film-file search 2.6%, small shell commands (listing, moving, copying) 2%, app tools (chats, files sent) 1.5%, page.py 1.3%, whole-file .py read 0.9%, running checks and tools 0.6%, reading notes 0.4%, reading chat records 0.4%, routine 0.2%, reading kit code 0.1%
- 2026-12-23 3749fbaa (auto): 12 steps, history 75k at the end; start-up reading 71.1%, Claude's words (thinking and writing) 11.9%, tool search 5.3%, small shell commands (listing, moving, copying) 3.6%, app tools (chats, files sent) 3.3%, messages and reminders 3.3%, routine 1.1%, tool lookups 0.4%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-23 2ecb37ac (auto): Claude's words 40.7%, new writes 32.2%, carried history 14.3%, start-up floor 12.8%. Biggest origins: Claude's words 58%, result: tool search 13.6%, start-up floor 12.8%. Leftover 0%
- 2026-12-23 3749fbaa (auto): start-up floor 74.4%, new writes 13.7%, Claude's words 9.6%, carried history 2.2%. Biggest origins: start-up floor 74.4%, Claude's words 12.4%, result: other 8.7%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 14% of the film (0.51% of a week over 2 chats: start 0.51, re-learning 0.00; 0.26% a chat; step-1 context re-read is 11% of a chat on average).
- 2026-12-23 2ecb37ac: step-1 context 60k; first real work at step 10 (0.43% of a week); read before it: source/birthday.py 12.8k, notes/learn/horse-gallop/gallop.py 9.1k, guides/job-packs.md 2.7k, notes/birthday2-prompt.md 2.3k, source/moveplan.py 1.8k, /tmp/w/old.jpg 1.6k
- 2026-12-23 3749fbaa: step-1 context 60k; first real work at step 3 (0.08% of a week); read before it: 
