# Ledger: r16-startup-trim

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 0.83%; 1 chats, 0 rounds, 0 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-11-29 | 37924a16 | est | opus | auto |  | 0.83 |  | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-11-29 37924a16 (auto): 50 steps, history 183k at the end; Claude's words (thinking and writing) 31.8%, tool search 30%, start-up reading 27.1%, renders 5.4%, start-up and handover tools 2.7%, app tools (chats, files sent) 1%, reading notes 0.8%, small shell commands (listing, moving, copying) 0.5%, reading chat records 0.3%, messages and reminders 0.3%, tool lookups 0.1%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-11-29 37924a16 (auto): start-up floor 35.2%, Claude's words 28.1%, new writes 22.4%, carried history 14.3%. Biggest origins: Claude's words 41.4%, start-up floor 35.2%, result: tool search 21.3%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 27% of the film (0.22% of a week over 1 chats: start 0.22, re-learning 0.00; 0.22% a chat; step-1 context re-read is 28% of a chat on average).
- 2026-11-29 37924a16: step-1 context 97k; first real work at step 12 (0.22% of a week); read before it: source/stepcost.py 5.1k, notes/r16-startup-trim.md 2.4k, source/kittests.py 0.8k, source/kittests_body.py 0.8k, source/dearest.py 0.7k, guides/job-packs.md 0.1k
