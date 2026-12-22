# Ledger: process-breakdown

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 4.01%; 2 chats, 0 rounds, 4 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-02 | f0aaa9c8 | app | opus | process |  | 1.08 | 3.95 | 0 | 0 |
| 2026-12-22 | 29cf12ea | est | opus | auto |  | 2.93 |  | 4 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-02 f0aaa9c8 (process): 59 steps, history 197k at the end; Claude's words (thinking and writing) 40.2%, tool search 20.8%, start-up reading 13.9%, app tools (chats, files sent) 5.6%, renders 5.3%, reading chat records 4.6%, running checks and tools 4%, edit results 2.5%, reading notes 1%, messages and reminders 0.9%, start-up and handover tools 0.7%, reading kit code 0.2%, tool lookups 0.1%, git and saving 0.1%
- 2026-12-22 29cf12ea (auto): 69 steps, history 359k at the end; Claude's words (thinking and writing) 29%, tool search 28.8%, start-up reading 14.7%, app tools (chats, files sent) 8.2%, messages and reminders 6.1%, pictures 3.7%, renders 3.1%, running checks and tools 1.4%, reading chat records 1.4%, reading guides 1.1%, reading notes 0.9%, small shell commands (listing, moving, copying) 0.8%, page.py 0.5%, whole-file .py read 0.3%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-02 f0aaa9c8 (process): new writes 31.2%, Claude's words 27.5%, carried history 27.3%, start-up floor 14%. Biggest origins: Claude's words 40.5%, result: other 27.8%, result: tool search 15.2%. Leftover 0%
- 2026-12-22 29cf12ea (auto): new writes 41.4%, Claude's words 26%, start-up floor 18.2%, carried history 14.5%. Biggest origins: Claude's words 35.9%, result: tool search 27.8%, start-up floor 18.2%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 27% of the film (1.07% of a week over 2 chats: start 1.03, re-learning 0.04; 0.54% a chat; step-1 context re-read is 8% of a chat on average); checked against the app on 1 chats: measured 1.09% vs app 1.08% (+1%). Over 0.5% a chat: a warm handover goes to Sam through the proposal route.
- 2026-12-02 f0aaa9c8: step-1 context 41k; first real work at step 10 (0.19% of a week); read before it: guides/film-quality-rules.md 1.6k, guides/job-packs.md 0.6k
- 2026-12-22 29cf12ea: step-1 context 44k; first real work at step 21 (0.84% of a week); read before it: guides/film-quality-rules.md 9.2k, guides/job-packs.md 4.5k, notes/process-breakdown.md 3.6k, notes/ledger/dumbsday.md 2.8k, guides/methods.md 2.2k, guides/preflight.md 2.2k
