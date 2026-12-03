# Ledger: dwpd

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate 15.0% of a week; spent 7.97% (-7.03); 4 chats, 0 rounds, 0 notes, 0 repeated.**

**Stages (tracked quietly):**

| stage | planned % | done | spent at its end | steps |
|---|---|---|---|---|
| cast | 3 |  |  |  |
| sets | 2.5 |  |  |  |
| board | 1 | 2026-12-02 | 4.42 | 105 |
| board (unplanned) | 0 | 2026-12-02 | 4.42 | 0 |
| moves | 3 |  |  |  |
| animatic1 | 1.5 |  |  |  |
| round | 3 |  |  |  |
| final | 1 |  |  |  |

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-11-30 | 587745b5 | est | opus | auto |  | 2.24 |  | 0 | 0 |
| 2026-12-02 | 4f3a9b8b | est | opus | auto |  | 2.18 |  | 0 | 0 |
| 2026-12-02 | 36f3f02f | est | opus | auto |  | 3.46 |  | 0 | 0 |
| 2026-12-03 | uXzMVh7U | app | opus | acting |  | 0.09 | 0.344 | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-11-30 587745b5 (auto): 129 steps, history 251k at the end; Claude's words (thinking and writing) 39.8%, tool search 24.8%, start-up reading 13.7%, pictures 5.6%, renders 5.3%, edit results 3.2%, running checks and tools 2%, small shell commands (listing, moving, copying) 1.7%, messages and reminders 1.7%, page.py 0.8%, reading kit code 0.6%, film-file search 0.4%, helper results 0.2%, app tools (chats, files sent) 0.2%
- 2026-12-02 4f3a9b8b (auto): 165 steps, history 242k at the end; Claude's words (thinking and writing) 33.9%, tool search 23.9%, start-up reading 19.1%, pictures 13.9%, messages and reminders 1.9%, renders 1.8%, page.py 1.6%, app tools (chats, files sent) 1.4%, running checks and tools 1.2%, small shell commands (listing, moving, copying) 1%, film-file search 0.3%
- 2026-12-02 36f3f02f (auto): 140 steps, history 312k at the end; Claude's words (thinking and writing) 37.1%, tool search 18.8%, memory lapses (re-paying for the whole chat after a gap) 14.3%, start-up reading 7.3%, film-file search 4.7%, running checks and tools 4.6%, pictures 3.9%, small shell commands (listing, moving, copying) 2.7%, edit results 2.5%, renders 1.3%, messages and reminders 1.2%, page.py 0.8%, app tools (chats, files sent) 0.4%, reading chat records 0.2%, tool lookups 0.1%
- 2026-12-03 uXzMVh7U (acting): 85 steps, history 173k at the end; Claude's words (thinking and writing) 37.3%, tool search 20.9%, messages and reminders 16.6%, running checks and tools 6.8%, small shell commands (listing, moving, copying) 3.9%, renders 3.8%, pictures 3.3%, film-file search 2.6%, start-up reading 2.2%, edit results 2%, page.py 0.2%, reading chat records 0.2%, app tools (chats, files sent) 0.2%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-11-30 587745b5 (auto): carried history 31.7%, Claude's words 30.2%, new writes 20.1%, start-up floor 18%. Biggest origins: Claude's words 52.4%, start-up floor 18%, result: tool search 15.7%. Leftover 0%
- 2026-12-02 4f3a9b8b (auto): carried history 36.2%, start-up floor 23%, Claude's words 22.2%, new writes 18.5%. Biggest origins: Claude's words 40.8%, start-up floor 23%, result: tool search 19%. Leftover 0%
- 2026-12-02 36f3f02f (auto): new writes 34.7%, carried history 30.8%, Claude's words 25.5%, start-up floor 9%. Biggest origins: Claude's words 45.6%, cache re-write 17.6%, result: tool search 16.9%. Leftover 0%
- 2026-12-03 uXzMVh7U (acting): Claude's words 34.2%, carried history 33.3%, new writes 29.3%, start-up floor 3.2%. Biggest origins: Claude's words 54.2%, messages and reminders 24.2%, result: tool search 9.2%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 20% of the film (1.57% of a week over 4 chats: start 1.49, re-learning 0.08; 0.39% a chat; step-1 context re-read is 14% of a chat on average); checked against the app on 1 chats: measured 1.37% vs app 0.09% (+1422%).
- 2026-11-30 587745b5: step-1 context 53k; first real work at step 17 (0.3% of a week); read before it: source/limbs.py 3.7k, guides/job-packs.md 2.2k, guides/satire.md 1k, guides/figure-rig.md 1k, source/body.py 1k, source/satire_style.py 0.6k
- 2026-12-02 4f3a9b8b: step-1 context 54k; first real work at step 17 (0.21% of a week); read before it: notes/dwpd.md 2.6k, source/dwp_screen.py 2.1k, source/solid_seat.py 2k, /tmp/dw/seated.jpg 1.6k, notes/next-chat-prompt.md 1.4k, source/kittests_faces.py 1.1k
- 2026-12-02 36f3f02f: step-1 context 40k; first real work at step 54 (0.9% of a week); read before it: notes/dwpd.md 4.9k, source/dwp_screen.py 4.4k, source/sets.py 4.1k, source/rough.py 3.2k, source/sitting.py 3k, /home/user/Animation-/references/dwpd/01-jobcentre-desk-claimant.jpg 1.6k
- 2026-12-03 uXzMVh7U: step-1 context 41k; first real work at step 7 (0.08% of a week); read before it: source/kittests_late_nov.py 0.4k, notes/archive/r16-startup-trim-notes.md 0.4k, .claude/settings.json 0.4k
