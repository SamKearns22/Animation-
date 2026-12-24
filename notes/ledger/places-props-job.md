# Ledger: places-props-job

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 3.56%; 2 chats, 0 rounds, 0 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-24 | a68e450d | est | opus | auto |  | 2.21 |  | 0 | 0 |
| 2026-12-24 | e3ca75d5 | est | opus | auto |  | 1.35 |  | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-24 a68e450d (auto): 57 steps, history 392k at the end; Claude's words (thinking and writing) 36.7%, tool search 31.8%, small shell commands (listing, moving, copying) 6.1%, pictures 5.6%, start-up reading 5.4%, edit results 5%, reading files outside the project (scratch, logs) 4.8%, renders 1.9%, reading chat records 0.7%, app tools (chats, files sent) 0.6%, messages and reminders 0.6%, reading notes 0.4%, whole-file .py read 0.3%
- 2026-12-24 e3ca75d5 (auto): 52 steps, history 263k at the end; Claude's words (thinking and writing) 37%, tool search 24.1%, renders 12.2%, pictures 9.1%, start-up reading 8.2%, app tools (chats, files sent) 2.2%, whole-file .py read 1.8%, reading chat records 1.8%, small shell commands (listing, moving, copying) 1.2%, reading notes 1%, messages and reminders 1%, tool lookups 0.3%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-24 a68e450d (auto): Claude's words 34.9%, new writes 34.4%, carried history 23.5%, start-up floor 7.2%. Biggest origins: Claude's words 49%, result: tool search 25.6%, result: other 8.2%. Leftover 0%
- 2026-12-24 e3ca75d5 (auto): new writes 35.2%, Claude's words 34.4%, carried history 19.4%, start-up floor 11.1%. Biggest origins: Claude's words 50.1%, result: tool search 16.7%, result: pictures 11.5%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 36% of the film (1.30% of a week over 2 chats: start 1.29, re-learning 0.01; 0.65% a chat; step-1 context re-read is 7% of a chat on average). Over 0.5% a chat: a warm handover goes to Sam through the proposal route.
- 2026-12-24 a68e450d: step-1 context 45k; first real work at step 32 (1.15% of a week); read before it: .claude/projects/-home-user-Animation-/a68e450d-3652-5fa1-9013-480923c200d9/tool-results/b7w4440df.txt 11.6k, .claude/projects/-home-user-Animation-/a68e450d-3652-5fa1-9013-480923c200d9/tool-results/bf2mqxb91.txt 11.3k, source/places.py 12.4k, notes/ledger/patriot-christmas.md 2.7k, guides/satire.md 2.2k, notes/archive/audit-22-dec.md 2.1k
- 2026-12-24 e3ca75d5: step-1 context 45k; first real work at step 8 (0.14% of a week); read before it: notes/places-props-job.md 2.6k, story/ready-places.txt 1.8k, notes/learn/places-props/office-before-after.jpg 1.6k, source/propsheet.py 1.3k, notes/learn/places-props/find.py 0.7k, source/wikifetch.py 0.6k
