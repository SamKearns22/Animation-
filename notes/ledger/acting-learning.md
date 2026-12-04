# Ledger: acting-learning

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 17.53%; 9 chats, 0 rounds, 0 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-03 | 176210ab | est | opus | auto |  | 2.21 |  | 0 | 0 |
| 2026-12-03 | b5da54db | est | opus | process |  | 1.04 |  | 0 | 0 |
| 2026-12-03 | 05886575 | est | opus | auto |  | 1.82 |  | 0 | 0 |
| 2026-12-03 | M3TDU7ta | app | opus | process |  | 1.84 | 6.73 | 0 | 0 |
| 2026-12-03 | EyDZNxUV | app | opus | process |  | 2.18 | 7.97 | 0 | 0 |
| 2026-12-03 | xJmC9yVV | app | opus | process |  | 2.64 | 9.67 | 0 | 0 |
| 2026-12-04 | CwrUKPxu | app | opus | process |  | 2.48 | 9.09 | 0 | 0 |
| 2026-12-04 | c2hvHFGT | app | opus | process |  | 2.21 | 8.08 | 0 | 0 |
| 2026-12-04 | 083e0f9d | est | sonnet | auto |  | 1.11 |  | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-03 176210ab (auto): 144 steps, history 242k at the end; Claude's words (thinking and writing) 40.9%, tool search 23.9%, start-up reading 11.7%, renders 6.1%, reading notes 5.2%, small shell commands (listing, moving, copying) 4.4%, pictures 3.9%, reading kit code 1.1%, messages and reminders 1%, whole-file .py read 0.8%, app tools (chats, files sent) 0.4%, page.py 0.3%, reading chat records 0.2%, git and saving 0.1%
- 2026-12-03 b5da54db (process): 76 steps, history 149k at the end; Claude's words (thinking and writing) 34%, tool search 23.6%, start-up reading 17.6%, pictures 9%, reading notes 5.4%, small shell commands (listing, moving, copying) 2%, app tools (chats, files sent) 1.9%, messages and reminders 1.9%, renders 1.1%, whole-file .py read 1%, running checks and tools 1%, reading kit code 0.7%, page.py 0.5%, reading chat records 0.2%
- 2026-12-03 05886575 (auto): 138 steps, history 219k at the end; Claude's words (thinking and writing) 38.3%, tool search 26.7%, start-up reading 15.6%, pictures 6.4%, small shell commands (listing, moving, copying) 2.6%, messages and reminders 2.4%, reading chat records 1.9%, renders 1.7%, reading notes 1.7%, app tools (chats, files sent) 1.4%, running checks and tools 0.7%, page.py 0.4%, tool lookups 0.1%, reading kit code 0.1%
- 2026-12-03 M3TDU7ta (process): 140 steps, history 241k at the end; Claude's words (thinking and writing) 40.4%, tool search 25.2%, start-up reading 11.7%, pictures 8.3%, running checks and tools 6.4%, small shell commands (listing, moving, copying) 2.8%, reading notes 1.1%, reading chat records 1%, page.py 0.8%, renders 0.8%, messages and reminders 0.7%, app tools (chats, files sent) 0.6%, reading kit code 0.2%, tool lookups 0.1%
- 2026-12-03 EyDZNxUV (process): 137 steps, history 268k at the end; messages and reminders 32.2%, Claude's words (thinking and writing) 29%, tool search 20.9%, pictures 6.4%, start-up reading 5.4%, small shell commands (listing, moving, copying) 1.2%, running checks and tools 1.1%, reading chat records 1%, renders 0.8%, whole-file .py read 0.6%, reading notes 0.5%, app tools (chats, files sent) 0.5%, page.py 0.3%, tool lookups 0.1%
- 2026-12-03 xJmC9yVV (process): 131 steps, history 260k at the end; Claude's words (thinking and writing) 30.5%, tool search 19.6%, memory lapses (re-paying for the whole chat after a gap) 18.6%, start-up reading 11.3%, pictures 7.7%, page.py 2.2%, edit results 2.2%, messages and reminders 2.1%, whole-file .py read 1.8%, app tools (chats, files sent) 0.9%, reading chat records 0.9%, small shell commands (listing, moving, copying) 0.8%, reading notes 0.6%, renders 0.4%, film-file search 0.2%, reading kit code 0.2%
- 2026-12-04 CwrUKPxu (process): 168 steps, history 226k at the end; Claude's words (thinking and writing) 38.2%, tool search 23.6%, start-up reading 13.4%, pictures 10.8%, whole-file .py read 2.6%, running checks and tools 2.6%, reading chat records 1.9%, reading kit code 1.4%, small shell commands (listing, moving, copying) 1.2%, messages and reminders 1%, renders 0.8%, edit results 0.8%, app tools (chats, files sent) 0.6%, reading notes 0.6%, page.py 0.4%, film-file search 0.1%, tool lookups 0.1%
- 2026-12-04 c2hvHFGT (process): 167 steps, history 247k at the end; Claude's words (thinking and writing) 34%, tool search 21.1%, memory lapses (re-paying for the whole chat after a gap) 13.9%, start-up reading 11.4%, pictures 8.8%, small shell commands (listing, moving, copying) 2.5%, whole-file .py read 2.3%, renders 1.7%, reading chat records 0.9%, messages and reminders 0.8%, reading notes 0.7%, running checks and tools 0.6%, app tools (chats, files sent) 0.5%, page.py 0.4%, film-file search 0.3%, tool lookups 0.2%
- 2026-12-04 083e0f9d (auto): 121 steps, history 196k at the end; Claude's words (thinking and writing) 34.8%, tool search 32.8%, start-up reading 13.8%, memory lapses (re-paying for the whole chat after a gap) 13%, running checks and tools 1.8%, messages and reminders 1.4%, pictures 1.1%, renders 0.7%, whole-file .py read 0.3%, app tools (chats, files sent) 0.2%, small shell commands (listing, moving, copying) 0.1%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-03 176210ab (auto): carried history 36.3%, Claude's words 28.7%, new writes 19.9%, start-up floor 15.1%. Biggest origins: Claude's words 52.6%, result: tool search 19.1%, start-up floor 15.1%. Leftover 0%
- 2026-12-03 b5da54db (process): carried history 27.7%, new writes 26.3%, Claude's words 25.2%, start-up floor 20.9%. Biggest origins: Claude's words 40.4%, result: tool search 24.6%, start-up floor 20.9%. Leftover 0%
- 2026-12-03 05886575 (auto): carried history 37.6%, Claude's words 23.6%, new writes 21.3%, start-up floor 17.4%. Biggest origins: Claude's words 42.7%, result: tool search 24.3%, start-up floor 17.4%. Leftover 0%
- 2026-12-03 M3TDU7ta (process): carried history 37.9%, Claude's words 27.1%, new writes 20.2%, start-up floor 14.8%. Biggest origins: Claude's words 51.2%, result: tool search 19.9%, start-up floor 14.8%. Leftover 0%
- 2026-12-03 EyDZNxUV (process): carried history 39.6%, new writes 32.1%, Claude's words 21.9%, start-up floor 6.4%. Biggest origins: messages and reminders 38%, Claude's words 34.2%, result: pictures 9.5%. Leftover 0%
- 2026-12-03 xJmC9yVV (process): new writes 39%, carried history 29.9%, Claude's words 19%, start-up floor 12%. Biggest origins: Claude's words 32.4%, cache re-write 19.7%, result: tool search 17.1%. Leftover 0%
- 2026-12-04 CwrUKPxu (process): carried history 36.3%, Claude's words 27.3%, new writes 18.4%, start-up floor 18%. Biggest origins: Claude's words 51.2%, start-up floor 18%, result: tool search 15.6%. Leftover 0%
- 2026-12-04 c2hvHFGT (process): carried history 32.9%, new writes 32.5%, Claude's words 21.1%, start-up floor 13.5%. Biggest origins: Claude's words 40.4%, result: tool search 16.6%, cache re-write 16.5%. Leftover 0%
- 2026-12-04 083e0f9d (auto): new writes 30.6%, carried history 29%, Claude's words 24.1%, start-up floor 16.3%. Biggest origins: Claude's words 41%, result: tool search 23.7%, start-up floor 16.3%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 19% of the film (3.25% of a week over 9 chats: start 2.81, re-learning 0.44; 0.36% a chat; step-1 context re-read is 14% of a chat on average); checked against the app on 5 chats: measured 12.17% vs app 11.35% (+7%).
- 2026-12-03 176210ab: step-1 context 41k; first real work at step 34 (0.46% of a week); read before it: notes/learn/acting-library/README.md 6k, notes/learn/acting-library/out/facerange.json 1.7k, notes/learn/acting-library/facerange.py 1.4k, notes/acting-learning-handover.md 1.1k, guides/fix-pack.md 1.1k, source/actcheck.py 0.8k
- 2026-12-03 b5da54db: step-1 context 42k; first real work at step 15 (0.18% of a week); read before it: source/people_turned.py 2k, notes/acting-learning.md 1.6k, notes/learn/acting-library/feelings.py 1.5k, notes/learn/acting-library/facerange.py 1.4k, source/people_parts.py 1.5k, source/turnhead.py 1.2k
- 2026-12-03 05886575: step-1 context 42k; first real work at step 40 (0.46% of a week); read before it: notes/learn/acting-library/README.md 4.2k, notes/learn/acting-library/feelings.py 2.4k, source/faces.py 2.5k, notes/acting-learning.md 1.8k, /tmp/claude-0/-home-user-Animation-/05886575-8f7d-51ae-b7fd-5c735ff64d45/scratchpad/s3/feelings3-close.png 1.6k, /tmp/claude-0/-home-user-Animation-/05886575-8f7d-51ae-b7fd-5c735ff64d45/scratchpad/s3/crop_furious.png 1.6k
- 2026-12-03 M3TDU7ta: step-1 context 42k; first real work at step 35 (0.52% of a week); read before it: source/turnhead.py 4.5k, notes/learn/acting-library/feelings.py 2.7k, source/people_parts.py 2.4k, notes/acting-learning.md 2k, source/faces.py 1.6k, /tmp/claude-0/-home-user-Animation-/b16a897c-69ad-570e-bf51-eb2cab7b80ec/scratchpad/ov/shout.png 1.6k
- 2026-12-03 EyDZNxUV: step-1 context 42k; first real work at step 7 (0.09% of a week); read before it: notes/acting-learning.md 2.3k, source/handover.py 0.7k
- 2026-12-03 xJmC9yVV: step-1 context 41k; first real work at step 12 (0.11% of a week); read before it: notes/overnight-run.md 1.2k
- 2026-12-04 CwrUKPxu: step-1 context 42k; first real work at step 51 (0.51% of a week); read before it: /tmp/claude-0/s/905683023975/scratchpad/m/before.png 3.2k, source/faces.py 2.3k, source/turnhead.py 1.9k, notes/learn/acting-library/out/turned-corners-down7.png 1.6k, notes/learn/acting-library/photos/sad.jpg 1.6k, /tmp/claude-0/s/905683023975/scratchpad/ref/row.png 1.6k
- 2026-12-04 c2hvHFGT: step-1 context 42k; first real work at step 32 (0.36% of a week); read before it: source/turnhead.py 6.9k, notes/acting-learning.md 3.2k, /tmp/claude-0/s/409456628871/scratchpad/zoom.jpg 3.2k, source/faces.py 2.8k, /tmp/claude-0/s/409456628871/scratchpad/photos_row.jpg 1.6k, source/people_turned.py 1.4k
- 2026-12-04 083e0f9d: step-1 context 41k; first real work at step 11 (0.12% of a week); read before it: notes/learn/acting-library/gestures.py 4.2k, notes/learn/acting-library/feelings.py 4k, notes/learn/acting-library/README.md 3.7k, notes/acting-learning.md 3.4k, source/acting.py 2.1k, notes/learn/acting-library/facerange.py 1.4k
