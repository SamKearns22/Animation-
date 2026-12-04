# Ledger: huang

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 14.76%; 7 chats, 0 rounds, 2 notes, 2 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-03 | 9e3c9fac | est | opus | cast |  | 3.08 |  | 1 | 1 |
| 2026-12-03 | f4ffcb2a | app | opus | cast |  | 2.34 | 8.57 | 0 | 0 |
| 2026-12-03 | ewMPRzyX | app | opus | cast |  | 1.69 | 6.17 | 0 | 0 |
| 2026-12-03 | 105f9f64 | est | opus | cast |  | 2.49 |  | 1 | 1 |
| 2026-12-03 | yi7wjqx5 | app | opus | cast |  | 2.09 | 7.64 | 0 | 0 |
| 2026-12-03 | 926beee2 | est | opus | auto |  | 1.64 |  | 0 | 0 |
| 2026-12-04 | 031942b6 | est | opus | auto |  | 1.43 |  | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-03 f4ffcb2a (cast): 156 steps, history 288k at the end; Claude's words (thinking and writing) 40.9%, tool search 26.9%, start-up reading 12.2%, pictures 7.9%, edit results 3.2%, messages and reminders 2.4%, film-file search 2.3%, page.py 1.1%, small shell commands (listing, moving, copying) 1%, whole-file .py read 0.8%, app tools (chats, files sent) 0.4%, reading kit code 0.3%, renders 0.1%, reading notes 0.1%, tool lookups 0.1%, reading chat records 0.1%
- 2026-12-03 ewMPRzyX (cast): 147 steps, history 256k at the end; Claude's words (thinking and writing) 39.8%, tool search 28%, start-up reading 11.4%, pictures 9.4%, renders 5.3%, messages and reminders 1.7%, edit results 1.5%, page.py 0.9%, small shell commands (listing, moving, copying) 0.8%, film-file search 0.4%, whole-file .py read 0.4%, reading kit code 0.2%, tool lookups 0.1%, reading chat records 0.1%, app tools (chats, files sent) 0.1%
- 2026-12-03 yi7wjqx5 (cast): 121 steps, history 269k at the end; Claude's words (thinking and writing) 34%, tool search 30.7%, messages and reminders 20.8%, start-up reading 4.9%, pictures 3.7%, film-file search 1.9%, renders 1.7%, app tools (chats, files sent) 1%, reading notes 0.6%, small shell commands (listing, moving, copying) 0.4%, tool lookups 0.2%, reading chat records 0.1%
- 2026-12-03 926beee2 (auto): 127 steps, history 203k at the end; Claude's words (thinking and writing) 37.4%, tool search 30%, start-up reading 14.4%, pictures 8.4%, whole-file .py read 2.6%, messages and reminders 2%, reading kit code 1.5%, reading notes 1.3%, page.py 0.8%, small shell commands (listing, moving, copying) 0.5%, app tools (chats, files sent) 0.4%, film-file search 0.3%, renders 0.3%, reading chat records 0.1%
- 2026-12-04 031942b6 (auto): 117 steps, history 161k at the end; messages and reminders 31.2%, Claude's words (thinking and writing) 30.2%, tool search 17.7%, renders 6.3%, start-up reading 5.4%, pictures 3.2%, film-file search 1.6%, page.py 1.6%, small shell commands (listing, moving, copying) 0.9%, reading kit code 0.5%, running checks and tools 0.5%, app tools (chats, files sent) 0.4%, reading notes 0.4%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-03 f4ffcb2a (cast): carried history 40.2%, Claude's words 26.1%, new writes 19.1%, start-up floor 14.6%. Biggest origins: Claude's words 49%, result: tool search 21.5%, start-up floor 14.6%. Leftover 0%
- 2026-12-03 ewMPRzyX (cast): carried history 37.7%, Claude's words 27.5%, new writes 20.3%, start-up floor 14.4%. Biggest origins: Claude's words 50.2%, result: tool search 18.8%, start-up floor 14.4%. Leftover 0%
- 2026-12-03 yi7wjqx5 (cast): new writes 32.4%, Claude's words 31.9%, carried history 28.7%, start-up floor 7%. Biggest origins: Claude's words 49%, messages and reminders 30%, result: tool search 7.6%. Leftover 0%
- 2026-12-03 926beee2 (auto): carried history 35.2%, Claude's words 25.6%, new writes 21.6%, start-up floor 17.6%. Biggest origins: Claude's words 45.6%, result: tool search 23.4%, start-up floor 17.6%. Leftover 0%
- 2026-12-04 031942b6 (auto): carried history 37.5%, new writes 31.1%, Claude's words 24.5%, start-up floor 6.9%. Biggest origins: messages and reminders 39.7%, Claude's words 38.4%, result: tool search 8.2%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 20% of the film (3.01% of a week over 5 chats: start 2.77, re-learning 0.24; 0.60% a chat; step-1 context re-read is 13% of a chat on average); checked against the app on 3 chats: measured 7.90% vs app 6.12% (+29%). Over 0.5% a chat: a warm handover goes to Sam through the proposal route.
- 2026-12-03 f4ffcb2a: step-1 context 41k; first real work at step 21 (0.43% of a week); read before it: source/bob3d.py 6k, source/facehouse_c.py 4.6k, source/facehouse_b.py 3.3k, guides/job-packs.md 1.9k, /home/user/Animation-/review/huang/huang-cast-v1.jpg 1.6k, /home/user/Animation-/references/faces/huang/03-threequarter-whitehouse2025.jpg 1.6k
- 2026-12-03 ewMPRzyX: step-1 context 41k; first real work at step 39 (0.48% of a week); read before it: source/hair3d.py 5.6k, notes/huang.md 2.2k, source/facehouse_c.py 2.2k, /home/user/Animation-/references/faces/huang/01-front-stanford2026.jpg 1.6k, /home/user/Animation-/references/faces/huang/03-threequarter-whitehouse2025.jpg 1.6k, /home/user/Animation-/review/huang/huang-cast-v4.jpg 1.6k
- 2026-12-03 yi7wjqx5: step-1 context 42k; first real work at step 24 (0.39% of a week); read before it: source/hair3d.py 7k, notes/huang.md 2.8k, source/hairfit.py 2.6k, /tmp/claude-0/s/222391831184/scratchpad/v5.jpg 1.6k, guides/fix-pack.md 1.5k, /tmp/claude-0/s/222391831184/scratchpad/photos.jpg 1.6k
- 2026-12-03 926beee2: step-1 context 41k; first real work at step 103 (1.29% of a week); read before it: source/hair3d.py 4.6k, source/hairfit.py 3.4k, source/kittests_bob.py 3.4k, /tmp/claude-0/s/996023842513/scratchpad/ev.png 4.8k, /tmp/claude-0/s/996023842513/scratchpad/edge90.png 3.2k, notes/huang.md 2.4k
- 2026-12-04 031942b6: step-1 context 42k; first real work at step 19 (0.18% of a week); read before it: source/castsheet.py 2.4k, notes/huang.md 1.9k, /home/user/Animation-/animations/huang-cast-v6.jpg 1.6k, /home/user/Animation-/animations/huang-hair-three-versions.jpg 1.6k, guides/job-packs.md 1.2k, source/humancheck.py 0.3k

## Repeated notes (what would have caught them)
- hair built from flat pieces per view (the bob's mistake again) | rule 97: one solid haircut, every view cut from it
- hair: parting and sweep not reading, an old lady's cut | a check on the hair's direction, the parting's gap and side width, not only its outline
