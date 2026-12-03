# Ledger: acting-learning

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 6.91%; 4 chats, 0 rounds, 0 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-03 | 176210ab | est | opus | auto |  | 2.21 |  | 0 | 0 |
| 2026-12-03 | b5da54db | est | opus | process |  | 1.04 |  | 0 | 0 |
| 2026-12-03 | 05886575 | est | opus | auto |  | 1.82 |  | 0 | 0 |
| 2026-12-03 | M3TDU7ta | app | opus | process |  | 1.84 | 6.73 | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-03 176210ab (auto): 144 steps, history 242k at the end; Claude's words (thinking and writing) 40.9%, tool search 23.9%, start-up reading 11.7%, renders 6.1%, reading notes 5.2%, small shell commands (listing, moving, copying) 4.4%, pictures 3.9%, reading kit code 1.1%, messages and reminders 1%, whole-file .py read 0.8%, app tools (chats, files sent) 0.4%, page.py 0.3%, reading chat records 0.2%, git and saving 0.1%
- 2026-12-03 b5da54db (process): 76 steps, history 149k at the end; Claude's words (thinking and writing) 34%, tool search 23.6%, start-up reading 17.6%, pictures 9%, reading notes 5.4%, small shell commands (listing, moving, copying) 2%, app tools (chats, files sent) 1.9%, messages and reminders 1.9%, renders 1.1%, whole-file .py read 1%, running checks and tools 1%, reading kit code 0.7%, page.py 0.5%, reading chat records 0.2%
- 2026-12-03 05886575 (auto): 138 steps, history 219k at the end; Claude's words (thinking and writing) 38.3%, tool search 26.7%, start-up reading 15.6%, pictures 6.4%, small shell commands (listing, moving, copying) 2.6%, messages and reminders 2.4%, reading chat records 1.9%, renders 1.7%, reading notes 1.7%, app tools (chats, files sent) 1.4%, running checks and tools 0.7%, page.py 0.4%, tool lookups 0.1%, reading kit code 0.1%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-03 176210ab (auto): carried history 36.3%, Claude's words 28.7%, new writes 19.9%, start-up floor 15.1%. Biggest origins: Claude's words 52.6%, result: tool search 19.1%, start-up floor 15.1%. Leftover 0%
- 2026-12-03 b5da54db (process): carried history 27.7%, new writes 26.3%, Claude's words 25.2%, start-up floor 20.9%. Biggest origins: Claude's words 40.4%, result: tool search 24.6%, start-up floor 20.9%. Leftover 0%
- 2026-12-03 05886575 (auto): carried history 37.6%, Claude's words 23.6%, new writes 21.3%, start-up floor 17.4%. Biggest origins: Claude's words 42.7%, result: tool search 24.3%, start-up floor 17.4%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 18% of the film (1.21% of a week over 3 chats: start 1.10, re-learning 0.11; 0.40% a chat; step-1 context re-read is 15% of a chat on average).
- 2026-12-03 176210ab: step-1 context 41k; first real work at step 34 (0.46% of a week); read before it: notes/learn/acting-library/README.md 6k, notes/learn/acting-library/out/facerange.json 1.7k, notes/learn/acting-library/facerange.py 1.4k, notes/acting-learning-handover.md 1.1k, guides/fix-pack.md 1.1k, source/actcheck.py 0.8k
- 2026-12-03 b5da54db: step-1 context 42k; first real work at step 15 (0.18% of a week); read before it: source/people_turned.py 2k, notes/acting-learning.md 1.6k, notes/learn/acting-library/feelings.py 1.5k, notes/learn/acting-library/facerange.py 1.4k, source/people_parts.py 1.5k, source/turnhead.py 1.2k
- 2026-12-03 05886575: step-1 context 42k; first real work at step 40 (0.46% of a week); read before it: notes/learn/acting-library/README.md 4.2k, notes/learn/acting-library/feelings.py 2.4k, source/faces.py 2.5k, notes/acting-learning.md 1.8k, /tmp/claude-0/-home-user-Animation-/05886575-8f7d-51ae-b7fd-5c735ff64d45/scratchpad/s3/feelings3-close.png 1.6k, /tmp/claude-0/-home-user-Animation-/05886575-8f7d-51ae-b7fd-5c735ff64d45/scratchpad/s3/crop_furious.png 1.6k
