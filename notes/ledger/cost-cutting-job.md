# Ledger: cost-cutting-job

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 13.22%; 5 chats, 0 rounds, 8 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-23 | d0b11ed4 | est | opus | auto |  | 3.79 |  | 4 | 0 |
| 2026-12-23 | 3b4a709d | est | opus | auto |  | 2.38 |  | 3 | 0 |
| 2026-12-23 | bf07ca8a | est | opus | auto |  | 2.02 |  | 0 | 0 |
| 2026-12-24 | b494eea9 | est | opus | auto |  | 4.12 |  | 0 | 0 |
| 2026-12-24 | c1757fdc | est | opus | auto |  | 0.91 |  | 1 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-23 d0b11ed4 (auto): 68 steps, history 313k at the end; memory lapses (re-paying for the whole chat after a gap) 23.9%, Claude's words (thinking and writing) 22.8%, tool search 19.6%, start-up reading 12.1%, reading chat records 7.6%, messages and reminders 6.7%, reading notes 2.4%, whole-file .py read 2%, app tools (chats, files sent) 1.2%, pictures 0.9%, page.py 0.4%, renders 0.3%, tool lookups 0.1%, small shell commands (listing, moving, copying) 0.1%
- 2026-12-23 3b4a709d (auto): 67 steps, history 108k at the end; tool search 29.2%, Claude's words (thinking and writing) 28.7%, start-up reading 16.9%, messages and reminders 5.6%, memory lapses (re-paying for the whole chat after a gap) 5.1%, renders 4.9%, reading guides 4.3%, reading chat records 2.3%, app tools (chats, files sent) 1.5%, small shell commands (listing, moving, copying) 0.7%, reading notes 0.6%, pictures 0.3%
- 2026-12-23 bf07ca8a (auto): 42 steps, history 287k at the end; tool search 29.8%, Claude's words (thinking and writing) 29%, messages and reminders 15.9%, start-up reading 9.8%, helper results 6.6%, page.py 2.5%, reading chat records 1.7%, running checks and tools 1.6%, whole-file .py read 1.4%, small shell commands (listing, moving, copying) 0.6%, reading notes 0.4%, pictures 0.3%, app tools (chats, files sent) 0.3%, start-up and handover tools 0.1%
- 2026-12-24 b494eea9 (auto): 143 steps, history 345k at the end; Claude's words (thinking and writing) 31.5%, tool search 31.2%, start-up reading 13.5%, messages and reminders 5.8%, renders 4.9%, pictures 4.4%, running checks and tools 3.5%, edit results 2.5%, whole-file .py read 1.2%, page.py 0.7%, small shell commands (listing, moving, copying) 0.4%, reading chat records 0.2%, app tools (chats, files sent) 0.2%, routine 0.1%
- 2026-12-24 c1757fdc (auto): 33 steps, history 229k at the end; Claude's words (thinking and writing) 29.4%, reading chat records 22.9%, start-up reading 22.7%, tool search 20.9%, app tools (chats, files sent) 1.3%, renders 1%, page.py 0.6%, messages and reminders 0.6%, pictures 0.5%, small shell commands (listing, moving, copying) 0.1%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-23 d0b11ed4 (auto): new writes 57.3%, Claude's words 17.9%, start-up floor 13.6%, carried history 11.2%. Biggest origins: cache re-write 26.9%, Claude's words 25.6%, result: tool search 14.7%. Leftover 0%
- 2026-12-23 3b4a709d (auto): new writes 38%, Claude's words 22%, carried history 20.4%, start-up floor 19.6%. Biggest origins: Claude's words 33.2%, result: tool search 24.4%, start-up floor 19.6%. Leftover 0%
- 2026-12-23 bf07ca8a (auto): new writes 36.8%, Claude's words 28.6%, carried history 20.4%, start-up floor 14.1%. Biggest origins: Claude's words 41.8%, messages and reminders 23%, start-up floor 14.1%. Leftover 0%
- 2026-12-24 b494eea9 (auto): new writes 30.5%, Claude's words 26.2%, carried history 26.1%, start-up floor 17.1%. Biggest origins: Claude's words 39.8%, result: tool search 26.7%, start-up floor 17.1%. Leftover 0%
- 2026-12-24 c1757fdc (auto): new writes 44.2%, carried history 20.2%, start-up floor 18.6%, Claude's words 17%. Biggest origins: result: other 32.7%, Claude's words 24.1%, result: tool search 22.8%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 11% of the film (1.48% of a week over 5 chats: start 1.38, re-learning 0.10; 0.30% a chat; step-1 context re-read is 8% of a chat on average).
- 2026-12-23 d0b11ed4: step-1 context 57k; first real work at step None (None% of a week); read before it: source/ledger.py 6.6k, notes/audit-22-dec.md 4.1k, notes/dumbsday.md 4.3k, notes/next-jobs.md 3.8k, source/handover.py 3.5k, guides/film-quality-rules.md 3k
- 2026-12-23 3b4a709d: step-1 context 60k; first real work at step 8 (0.39% of a week); read before it: source/ledger.py 6.7k, .claude/settings.json 3.6k, source/handover.py 2.9k, guides/film-quality-rules.md 2.7k, .claude/hooks/limits.py 2.4k, source/costbook.py 1.9k
- 2026-12-23 bf07ca8a: step-1 context 60k; first real work at step 5 (0.16% of a week); read before it: ../../../.claude/agents/critic.md 1.9k, notes/ledger/meter.tsv 1.9k, .claude/settings.json 1.5k, notes/learn/kit-finder/bench.py 0.2k
- 2026-12-24 b494eea9: step-1 context 61k; first real work at step 9 (0.35% of a week); read before it: source/film_engine.py 7.1k, source/satire_template.py 6.9k, source/blocks_people.py 5.6k, source/blocks_look.py 5.5k, notes/body-kit.md 2.8k, story/satire-template-people.txt 1.9k
- 2026-12-24 c1757fdc: step-1 context 44k; first real work at step 13 (0.48% of a week); read before it: notes/commons.md 2.8k, notes/body-kit-commons.md 2.8k, notes/acting-and-joins-job.md 1.8k, notes/rules-nothing-keeps.md 1.8k, source/handover.py 1.7k, /home/user/Animation-/notes/pause-cost-job.md 1.6k
