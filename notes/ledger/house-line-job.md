# Ledger: house-line-job

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 5.72%; 2 chats, 0 rounds, 10 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-28 | cfb49be0 | est | opus | auto |  | 3.52 |  | 10 | 0 |
| 2026-12-28 | a27bfb99 | est | opus | auto |  | 2.2 |  | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-28 cfb49be0 (auto): 123 steps, history 151k at the end; Claude's words (thinking and writing) 27%, start-up reading 19.3%, memory lapses (re-paying for the whole chat after a gap) 14.6%, tool search 12.4%, pictures 8.6%, renders 6.1%, messages and reminders 5.4%, app tools (chats, files sent) 4.4%, routine 1.3%, reading chat records 0.3%, whole-file .py read 0.1%, tool lookups 0.1%, reading notes 0.1%, small shell commands (listing, moving, copying) 0.1%
- 2026-12-28 a27bfb99 (auto): 68 steps, history 122k at the end; Claude's words (thinking and writing) 35.4%, tool search 29.1%, start-up reading 12.6%, renders 12.4%, pictures 5.6%, messages and reminders 2.5%, whole-file .py read 1.4%, reading chat records 0.4%, small shell commands (listing, moving, copying) 0.3%, app tools (chats, files sent) 0.2%, reading kit code 0.1%, running checks and tools 0.1%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-28 cfb49be0 (auto): new writes 36.8%, carried history 30.3%, start-up floor 18.9%, Claude's words 14%. Biggest origins: Claude's words 26.4%, start-up floor 18.9%, result: tool search 15.2%. Leftover 0%
- 2026-12-28 a27bfb99 (auto): new writes 37.7%, Claude's words 25.3%, carried history 22.8%, start-up floor 14.2%. Biggest origins: Claude's words 39.8%, result: tool search 32.8%, start-up floor 14.2%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 10% of the film (0.56% of a week over 2 chats: start 0.51, re-learning 0.05; 0.28% a chat; step-1 context re-read is 9% of a chat on average).
- 2026-12-28 cfb49be0: step-1 context 50k; first real work at step 6 (0.21% of a week); read before it: source/places_miami.py 4.8k, notes/first-strike.md 3.9k, source/blocks_reporters.py 3.4k, guides/fix-pack.md 3.4k, guides/job-packs.md 2.1k, source/rustic.py 2.1k
- 2026-12-28 a27bfb99: step-1 context 50k; first real work at step 8 (0.3% of a week); read before it: source/rustic.py 5.6k, guides/job-packs.md 4k, source/film_plan.py 2k, source/houseline.py 1.9k, source/places_furniture.py 1.9k, notes/first-strike-pics/line-work-compare.jpg 1.8k
