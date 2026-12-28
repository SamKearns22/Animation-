# Ledger: first-strike

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 8.07%; 2 chats, 0 rounds, 19 notes, 0 repeated.**

**Stages (tracked quietly):**

| stage | planned % | done | spent at its end | steps |
|---|---|---|---|---|
| plan (unplanned) | 0 | 2026-12-28 | 0 | 21 |

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-28 | 229e77ed | est | opus | auto |  | 5.36 |  | 13 | 0 |
| 2026-12-28 | cfb49be0 | est | opus | auto |  | 2.71 |  | 6 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-28 229e77ed (auto): 185 steps, history 179k at the end; Claude's words (thinking and writing) 36.3%, start-up reading 18.8%, tool search 16.4%, pictures 8.1%, renders 7.4%, film-file search 5.3%, app tools (chats, files sent) 3.2%, reading chat records 1.6%, messages and reminders 1.3%, routine 0.4%, reading notes 0.4%, running checks and tools 0.2%, memory lapses (re-paying for the whole chat after a gap) 0.2%, page.py 0.1%, tool lookups 0.1%, small shell commands (listing, moving, copying) 0.1%
- 2026-12-28 cfb49be0 (auto): 94 steps, history 345k at the end; Claude's words (thinking and writing) 27.8%, memory lapses (re-paying for the whole chat after a gap) 18.9%, start-up reading 12%, pictures 10.1%, tool search 9.2%, renders 7%, messages and reminders 6%, film-file search 3.6%, app tools (chats, files sent) 3.1%, routine 1.5%, reading chat records 0.3%, whole-file .py read 0.2%, tool lookups 0.1%, reading notes 0.1%, small shell commands (listing, moving, copying) 0.1%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-28 229e77ed (auto): carried history 28.7%, new writes 27.1%, Claude's words 22.9%, start-up floor 21.2%. Biggest origins: Claude's words 40.9%, start-up floor 21.2%, result: tool search 17.3%. Leftover 0%
- 2026-12-28 cfb49be0 (auto): new writes 42.1%, carried history 31.6%, Claude's words 14.5%, start-up floor 11.8%. Biggest origins: Claude's words 27.3%, cache re-write 18.5%, start-up floor 11.8%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 12% of the film (0.95% of a week over 2 chats: start 0.92, re-learning 0.03; 0.47% a chat; step-1 context re-read is 9% of a chat on average).
- 2026-12-28 229e77ed: step-1 context 50k; first real work at step 20 (0.71% of a week); read before it: guides/kit-catalogue.md 4.5k, guides/film-quality-rules.md 3.9k, guides/acting-set.md 3.4k, source/film_plan.py 3.2k, guides/job-packs.md 2.5k, notes/blocks-faces.md 2.7k
- 2026-12-28 cfb49be0: step-1 context 50k; first real work at step 6 (0.21% of a week); read before it: source/places_miami.py 4.8k, notes/first-strike.md 3.9k, source/blocks_reporters.py 3.4k, guides/fix-pack.md 3.4k, guides/job-packs.md 2.1k, source/rustic.py 2.1k
