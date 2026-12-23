# Ledger: birthday2-prompt

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 2.97%; 1 chats, 0 rounds, 3 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-22 | b3bf1335 | est | opus | auto |  | 2.97 |  | 3 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-22 b3bf1335 (auto): 62 steps, history 115k at the end; Claude's words (thinking and writing) 22.8%, memory lapses (re-paying for the whole chat after a gap) 22.1%, start-up reading 14.6%, tool search 12.2%, messages and reminders 11.4%, renders 9.5%, pictures 3.4%, app tools (chats, files sent) 1.7%, reading chat records 1.1%, reading notes 0.8%, page.py 0.3%, small shell commands (listing, moving, copying) 0.2%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-22 b3bf1335 (auto): new writes 47.2%, carried history 20.3%, Claude's words 16.3%, start-up floor 16.2%. Biggest origins: Claude's words 25.3%, cache re-write 24.5%, start-up floor 16.2%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 35% of the film (1.04% of a week over 1 chats: start 1.04, re-learning 0.00; 1.04% a chat; step-1 context re-read is 6% of a chat on average). Over 0.5% a chat: a warm handover goes to Sam through the proposal route.
- 2026-12-22 b3bf1335: step-1 context 57k; first real work at step 22 (1.04% of a week); read before it: source/mounts.py 6.4k, notes/commons.md 2.2k, guides/methods.md 1.8k, guides/job-packs.md 1.6k, /tmp/h/old.jpg 1.6k, /tmp/h/look2.jpg 1.7k
