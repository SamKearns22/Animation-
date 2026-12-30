# Ledger: body-audit-job

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 6.43%; 2 chats, 0 rounds, 6 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-29 | 5ee9089d | est | opus | auto |  | 5.26 |  | 6 | 0 |
| 2026-12-30 | 2cb87ed1 | est | opus | auto |  | 1.17 |  | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-29 5ee9089d (auto): 154 steps, history 310k at the end; Claude's words (thinking and writing) 36.2%, tool search 24.8%, start-up reading 18.8%, pictures 9.9%, app tools (chats, files sent) 3%, renders 2.5%, whole-file .py read 1.5%, messages and reminders 1.2%, small shell commands (listing, moving, copying) 0.9%, reading notes 0.3%, reading kit code 0.2%, reading files outside the project (scratch, logs) 0.2%, running checks and tools 0.2%, page.py 0.1%, reading chat records 0.1%
- 2026-12-30 2cb87ed1 (auto): 35 steps, history 282k at the end; Claude's words (thinking and writing) 36.8%, tool search 28.4%, start-up reading 14%, pictures 8.8%, app tools (chats, files sent) 4.1%, renders 3%, whole-file .py read 2.6%, reading chat records 1.3%, messages and reminders 1%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-29 5ee9089d (auto): new writes 33.2%, Claude's words 24.8%, carried history 21.2%, start-up floor 20.7%. Biggest origins: Claude's words 39.9%, start-up floor 20.7%, result: tool search 20.4%. Leftover 0%
- 2026-12-30 2cb87ed1 (auto): new writes 42.8%, Claude's words 23.3%, carried history 20.2%, start-up floor 13.6%. Biggest origins: Claude's words 35.8%, result: tool search 31.1%, start-up floor 13.6%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 31% of the film (1.97% of a week over 2 chats: start 1.94, re-learning 0.03; 0.99% a chat; step-1 context re-read is 8% of a chat on average). Over 0.5% a chat: a warm handover goes to Sam through the proposal route.
- 2026-12-29 5ee9089d: step-1 context 49k; first real work at step 37 (1.41% of a week); read before it: source/blocks_flat.py 20.7k, guides/satire.md 4.6k, guides/kit-catalogue.md 4.3k, notes/body-kit.md 4.1k, source/blocks_body.py 3.1k, /home/user/Animation-/notes/learn/body-kit/bodyaudit.py 2.8k
- 2026-12-30 2cb87ed1: step-1 context 53k; first real work at step 15 (0.53% of a week); read before it: source/blocks_face.py 17.2k, source/blocks_folk.py 4.6k, source/blocks_people.py 2.7k, source/blocks_body.py 2k, notes/learn/body-kit/bodyaudit.py 2k, source/blocks_shapes.py 1.6k
