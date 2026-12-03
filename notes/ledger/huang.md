# Ledger: huang

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 6.75%; 3 chats, 0 rounds, 1 notes, 1 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-03 | 9e3c9fac | est | opus | cast |  | 3.08 |  | 1 | 1 |
| 2026-12-03 | f4ffcb2a | app | opus | cast |  | 2.34 | 8.57 | 0 | 0 |
| 2026-12-03 | 105f9f64 | est | opus | auto |  | 1.33 |  | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-03 f4ffcb2a (cast): 156 steps, history 288k at the end; Claude's words (thinking and writing) 40.9%, tool search 26.9%, start-up reading 12.2%, pictures 7.9%, edit results 3.2%, messages and reminders 2.4%, film-file search 2.3%, page.py 1.1%, small shell commands (listing, moving, copying) 1%, whole-file .py read 0.8%, app tools (chats, files sent) 0.4%, reading kit code 0.3%, renders 0.1%, reading notes 0.1%, tool lookups 0.1%, reading chat records 0.1%
- 2026-12-03 105f9f64 (auto): 90 steps, history 191k at the end; Claude's words (thinking and writing) 36.5%, tool search 33.8%, start-up reading 11.7%, pictures 7.7%, renders 3.5%, edit results 2.6%, page.py 1.4%, messages and reminders 0.9%, whole-file .py read 0.7%, small shell commands (listing, moving, copying) 0.7%, film-file search 0.4%, reading kit code 0.1%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-03 f4ffcb2a (cast): carried history 40.2%, Claude's words 26.1%, new writes 19.1%, start-up floor 14.6%. Biggest origins: Claude's words 49%, result: tool search 21.5%, start-up floor 14.6%. Leftover 0%
- 2026-12-03 105f9f64 (auto): Claude's words 32%, carried history 27.2%, new writes 24.6%, start-up floor 16.2%. Biggest origins: Claude's words 50.5%, result: tool search 20.2%, start-up floor 16.2%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 14% of the film (0.95% of a week over 2 chats: start 0.91, re-learning 0.04; 0.48% a chat; step-1 context re-read is 13% of a chat on average); checked against the app on 1 chats: measured 2.82% vs app 2.34% (+21%).
- 2026-12-03 f4ffcb2a: step-1 context 41k; first real work at step 21 (0.43% of a week); read before it: source/bob3d.py 6k, source/facehouse_c.py 4.6k, source/facehouse_b.py 3.3k, guides/job-packs.md 1.9k, /home/user/Animation-/review/huang/huang-cast-v1.jpg 1.6k, /home/user/Animation-/references/faces/huang/03-threequarter-whitehouse2025.jpg 1.6k
- 2026-12-03 105f9f64: step-1 context 41k; first real work at step 39 (0.48% of a week); read before it: source/hair3d.py 5.6k, notes/huang.md 2.2k, source/facehouse_c.py 2.2k, /home/user/Animation-/references/faces/huang/01-front-stanford2026.jpg 1.6k, /home/user/Animation-/references/faces/huang/03-threequarter-whitehouse2025.jpg 1.6k, /home/user/Animation-/review/huang/huang-cast-v4.jpg 1.6k

## Repeated notes (what would have caught them)
- hair built from flat pieces per view (the bob's mistake again) | rule 97: one solid haircut, every view cut from it
