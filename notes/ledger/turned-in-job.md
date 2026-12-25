# Ledger: turned-in-job

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 2.62%; 1 chats, 0 rounds, 1 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-25 | e1970b9f | est | opus | auto |  | 2.62 |  | 1 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-25 e1970b9f (auto): 61 steps, history 382k at the end; Claude's words (thinking and writing) 29.6%, memory lapses (re-paying for the whole chat after a gap) 23.4%, tool search 21.9%, pictures 10.8%, start-up reading 5.3%, renders 4.8%, messages and reminders 1.5%, reading guides 0.8%, page.py 0.6%, reading chat records 0.4%, whole-file .py read 0.3%, app tools (chats, files sent) 0.3%, small shell commands (listing, moving, copying) 0.3%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-25 e1970b9f (auto): new writes 51.9%, carried history 25.6%, Claude's words 17.4%, start-up floor 5.2%. Biggest origins: Claude's words 29.3%, result: tool search 27.5%, cache re-write 23.1%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 17% of the film (0.44% of a week over 1 chats: start 0.44, re-learning 0.00; 0.44% a chat; step-1 context re-read is 4% of a chat on average).
- 2026-12-25 e1970b9f: step-1 context 35k; first real work at step 12 (0.44% of a week); read before it: source/blocks_flat.py 29.1k, source/blocks_face.py 8.2k, source/blocks_uniforms.py 4.3k, source/blocks_people.py 3.7k, source/blocks_side.py 2.8k, guides/satire.md 2k
