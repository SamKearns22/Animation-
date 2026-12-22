# Ledger: process-breakdown

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 3.54%; 2 chats, 0 rounds, 2 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-02 | f0aaa9c8 | app | opus | process |  | 1.08 | 3.95 | 0 | 0 |
| 2026-12-22 | 29cf12ea | est | opus | auto |  | 2.46 |  | 2 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-02 f0aaa9c8 (process): 59 steps, history 197k at the end; Claude's words (thinking and writing) 40.2%, tool search 20.8%, start-up reading 13.9%, app tools (chats, files sent) 5.6%, renders 5.3%, reading chat records 4.6%, running checks and tools 4%, edit results 2.5%, reading notes 1%, messages and reminders 0.9%, start-up and handover tools 0.7%, reading kit code 0.2%, tool lookups 0.1%, git and saving 0.1%
- 2026-12-22 29cf12ea (auto): 60 steps, history 300k at the end; tool search 30.3%, Claude's words (thinking and writing) 26.9%, start-up reading 17.2%, messages and reminders 7.1%, app tools (chats, files sent) 5%, pictures 3.9%, renders 3%, running checks and tools 1.5%, reading guides 1.3%, reading notes 1%, reading chat records 0.9%, small shell commands (listing, moving, copying) 0.8%, page.py 0.6%, whole-file .py read 0.4%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-02 f0aaa9c8 (process): new writes 31.2%, Claude's words 27.5%, carried history 27.3%, start-up floor 14%. Biggest origins: Claude's words 40.5%, result: other 27.8%, result: tool search 15.2%. Leftover 0%
- 2026-12-22 29cf12ea (auto): new writes 44.1%, Claude's words 22.8%, start-up floor 19.8%, carried history 13.4%. Biggest origins: Claude's words 31%, result: tool search 30%, start-up floor 19.8%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 30% of the film (1.07% of a week over 2 chats: start 1.03, re-learning 0.04; 0.54% a chat; step-1 context re-read is 8% of a chat on average); checked against the app on 1 chats: measured 1.09% vs app 1.08% (+1%). Over 0.5% a chat: a warm handover goes to Sam through the proposal route.
- 2026-12-02 f0aaa9c8: step-1 context 41k; first real work at step 10 (0.19% of a week); read before it: guides/film-quality-rules.md 1.6k, guides/job-packs.md 0.6k
- 2026-12-22 29cf12ea: step-1 context 44k; first real work at step 21 (0.84% of a week); read before it: guides/film-quality-rules.md 9.2k, guides/job-packs.md 4.5k, notes/process-breakdown.md 3.6k, notes/ledger/dumbsday.md 2.8k, guides/methods.md 2.2k, guides/preflight.md 2.2k
