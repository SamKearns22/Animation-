# Ledger: dwpd

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate 15.0% of a week; spent 25.04% (+10.04); 16 chats, 0 rounds, 5 notes, 1 repeated.**

**Stages (tracked quietly):**

| stage | planned % | done | spent at its end | steps |
|---|---|---|---|---|
| cast | 3 |  |  |  |
| sets | 2.5 |  |  |  |
| board | 1 | 2026-12-02 | 4.42 | 105 |
| board (unplanned) | 0 | 2026-12-02 | 4.42 | 0 |
| board (unplanned) | 0 | 2026-12-04 | 22.91 | 22 |
| board (unplanned) | 0 | 2026-12-04 | 22.93 | 4 |
| board (unplanned) | 0 | 2026-12-04 | 23.84 | 52 |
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
| 2026-12-03 | 470ca0c7 | est | opus | auto |  | 0.58 |  | 0 | 0 |
| 2026-12-03 | Tvg9eJVt | app | opus | moves |  | 2.03 | 7.43 | 0 | 0 |
| 2026-12-03 | 3c8988b0 | est | opus | auto |  | 2.88 |  | 0 | 0 |
| 2026-12-03 | LFmsHEYw | app | opus | moves |  | 1.44 | 5.26 | 0 | 0 |
| 2026-12-03 | bf278eef | est | sonnet | auto |  | 0.69 |  | 0 | 0 |
| 2026-12-03 | 8f3dfd11 | est | sonnet | auto |  | 0.39 |  | 0 | 0 |
| 2026-12-03 | 99ae15ae | est | sonnet | auto |  | 1.41 |  | 0 | 0 |
| 2026-12-03 | be618e6b | est | sonnet | auto |  | 0.15 |  | 0 | 0 |
| 2026-12-04 | d2402730 | est | opus | notes |  | 4.09 |  | 5 | 1 |
| 2026-12-04 | 4b658ece | est | opus | auto |  | 1.73 |  | 0 | 0 |
| 2026-12-04 | 549d0dbc | est | sonnet | auto |  | 1.31 |  | 0 | 0 |
| 2026-12-07 | 68b3cbe6 | est | opus | auto |  | 0.37 |  | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-11-30 587745b5 (auto): 129 steps, history 251k at the end; Claude's words (thinking and writing) 39.8%, tool search 24.8%, start-up reading 13.7%, pictures 5.6%, renders 5.3%, edit results 3.2%, running checks and tools 2%, small shell commands (listing, moving, copying) 1.7%, messages and reminders 1.7%, page.py 0.8%, reading kit code 0.6%, film-file search 0.4%, helper results 0.2%, app tools (chats, files sent) 0.2%
- 2026-12-02 4f3a9b8b (auto): 165 steps, history 242k at the end; Claude's words (thinking and writing) 33.9%, tool search 23.9%, start-up reading 19.1%, pictures 13.9%, messages and reminders 1.9%, renders 1.8%, page.py 1.6%, app tools (chats, files sent) 1.4%, running checks and tools 1.2%, small shell commands (listing, moving, copying) 1%, film-file search 0.3%
- 2026-12-02 36f3f02f (auto): 140 steps, history 312k at the end; Claude's words (thinking and writing) 37.1%, tool search 18.8%, memory lapses (re-paying for the whole chat after a gap) 14.3%, start-up reading 7.3%, film-file search 4.7%, running checks and tools 4.6%, pictures 3.9%, small shell commands (listing, moving, copying) 2.7%, edit results 2.5%, renders 1.3%, messages and reminders 1.2%, page.py 0.8%, app tools (chats, files sent) 0.4%, reading chat records 0.2%, tool lookups 0.1%
- 2026-12-03 uXzMVh7U (acting): 137 steps, history 232k at the end; Claude's words (thinking and writing) 40.8%, tool search 19%, messages and reminders 15.3%, running checks and tools 5.5%, small shell commands (listing, moving, copying) 4.4%, pictures 3.8%, renders 3.4%, film-file search 2.5%, start-up reading 1.4%, edit results 1.2%, app tools (chats, files sent) 0.9%, whole-file .py read 0.8%, reading kit code 0.5%, reading chat records 0.2%, page.py 0.1%, reading notes 0.1%
- 2026-12-03 470ca0c7 (auto): 51 steps, history 107k at the end; start-up reading 37.5%, Claude's words (thinking and writing) 28.6%, tool search 21%, renders 4.1%, film-file search 3.6%, running checks and tools 1.1%, app tools (chats, files sent) 0.8%, messages and reminders 0.8%, reading kit code 0.7%, small shell commands (listing, moving, copying) 0.6%, reading chat records 0.5%, tool lookups 0.4%, git and saving 0.3%
- 2026-12-03 Tvg9eJVt (moves): 125 steps, history 235k at the end; Claude's words (thinking and writing) 38.7%, tool search 29.1%, start-up reading 13.9%, pictures 4.3%, reading kit code 4.2%, film-file search 3.9%, small shell commands (listing, moving, copying) 3%, messages and reminders 1.5%, page.py 0.5%, app tools (chats, files sent) 0.4%, running checks and tools 0.4%
- 2026-12-03 3c8988b0 (auto): 135 steps, history 312k at the end; Claude's words (thinking and writing) 41.9%, tool search 26.8%, start-up reading 7.5%, film-file search 6.8%, small shell commands (listing, moving, copying) 3.3%, pictures 3%, whole-file .py read 2.9%, renders 2.6%, running checks and tools 1.4%, messages and reminders 1.4%, page.py 0.8%, edit results 0.8%, app tools (chats, files sent) 0.6%, reading chat records 0.2%, tool lookups 0.1%
- 2026-12-03 LFmsHEYw (moves): 133 steps, history 214k at the end; Claude's words (thinking and writing) 38.3%, start-up reading 14.6%, tool search 13.6%, film-file search 7.9%, pictures 5.7%, reading chat records 4.2%, small shell commands (listing, moving, copying) 3.5%, messages and reminders 2.6%, whole-file .py read 2%, renders 2%, running checks and tools 1.8%, reading kit code 1.4%, app tools (chats, files sent) 1.3%, page.py 0.5%, tool lookups 0.3%, reading notes 0.2%, git and saving 0.1%
- 2026-12-03 bf278eef (auto): 77 steps, history 178k at the end; Claude's words (thinking and writing) 36.5%, tool search 17%, start-up reading 13.8%, renders 11.9%, film-file search 5.7%, pictures 5.2%, whole-file .py read 3.2%, messages and reminders 2.4%, app tools (chats, files sent) 1.7%, reading notes 1.4%, running checks and tools 0.5%, small shell commands (listing, moving, copying) 0.4%, reading kit code 0.3%, page.py 0.1%
- 2026-12-03 8f3dfd11 (auto): 65 steps, history 130k at the end; start-up reading 36.3%, Claude's words (thinking and writing) 26.7%, tool search 12.1%, film-file search 10.5%, pictures 10.1%, messages and reminders 3%, page.py 1.1%, small shell commands (listing, moving, copying) 0.2%
- 2026-12-03 99ae15ae (auto): 179 steps, history 254k at the end; Claude's words (thinking and writing) 39%, tool search 14.8%, film-file search 14.1%, start-up reading 14.1%, renders 5%, pictures 4.7%, messages and reminders 2.8%, small shell commands (listing, moving, copying) 2.4%, running checks and tools 1.3%, routine 1.1%, reading kit code 0.4%, app tools (chats, files sent) 0.3%, reading notes 0.1%
- 2026-12-03 be618e6b (auto): 18 steps, history 83k at the end; start-up reading 52.4%, Claude's words (thinking and writing) 20.8%, tool search 9.6%, renders 6.4%, film-file search 5.1%, app tools (chats, files sent) 4.4%, routine 0.8%, messages and reminders 0.5%
- 2026-12-04 d2402730 (notes): 181 steps, history 279k at the end; messages and reminders 27.8%, Claude's words (thinking and writing) 24.5%, memory lapses (re-paying for the whole chat after a gap) 13.4%, tool search 8.2%, film-file search 6.9%, start-up reading 6.9%, renders 5.2%, pictures 3.4%, small shell commands (listing, moving, copying) 2%, whole-file .py read 0.6%, running checks and tools 0.5%, page.py 0.4%, reading kit code 0.1%, app tools (chats, files sent) 0.1%
- 2026-12-04 4b658ece (auto): 132 steps, history 201k at the end; Claude's words (thinking and writing) 38.3%, tool search 14.7%, start-up reading 13.4%, film-file search 11.8%, renders 9.5%, pictures 5.8%, page.py 2.3%, messages and reminders 2%, edit results 0.9%, app tools (chats, files sent) 0.7%, reading notes 0.2%, routine 0.1%, tool lookups 0.1%, reading chat records 0.1%, git and saving 0.1%
- 2026-12-04 549d0dbc (auto): 181 steps, history 219k at the end; Claude's words (thinking and writing) 36.6%, tool search 21%, start-up reading 18.2%, pictures 7.5%, messages and reminders 5.1%, film-file search 5%, renders 4%, app tools (chats, files sent) 1.3%, routine 0.7%, small shell commands (listing, moving, copying) 0.2%, helper results 0.2%, running checks and tools 0.1%
- 2026-12-07 68b3cbe6 (auto): 24 steps, history 92k at the end; memory lapses (re-paying for the whole chat after a gap) 38.8%, Claude's words (thinking and writing) 20.9%, start-up reading 15%, tool search 13.3%, edit results 5.6%, messages and reminders 3.2%, running checks and tools 1.4%, film-file search 1.1%, page.py 0.6%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-11-30 587745b5 (auto): carried history 31.7%, Claude's words 30.2%, new writes 20.1%, start-up floor 18%. Biggest origins: Claude's words 52.4%, start-up floor 18%, result: tool search 15.7%. Leftover 0%
- 2026-12-02 4f3a9b8b (auto): carried history 36.2%, start-up floor 23%, Claude's words 22.2%, new writes 18.5%. Biggest origins: Claude's words 40.8%, start-up floor 23%, result: tool search 19%. Leftover 0%
- 2026-12-02 36f3f02f (auto): new writes 34.7%, carried history 30.8%, Claude's words 25.5%, start-up floor 9%. Biggest origins: Claude's words 45.6%, cache re-write 17.6%, result: tool search 16.9%. Leftover 0%
- 2026-12-03 uXzMVh7U (acting): carried history 43.1%, Claude's words 31.5%, new writes 23.4%, start-up floor 1.9%. Biggest origins: Claude's words 56.4%, messages and reminders 21.2%, result: tool search 9.5%. Leftover 0%
- 2026-12-03 470ca0c7 (auto): start-up floor 45.6%, Claude's words 23.5%, new writes 19.2%, carried history 11.7%. Biggest origins: start-up floor 45.6%, Claude's words 34.7%, result: tool search 14%. Leftover 0%
- 2026-12-03 Tvg9eJVt (moves): carried history 35.8%, Claude's words 26.3%, new writes 20.9%, start-up floor 17.1%. Biggest origins: Claude's words 47.6%, result: tool search 24.7%, start-up floor 17.1%. Leftover 0%
- 2026-12-03 3c8988b0 (auto): carried history 35.9%, Claude's words 33%, new writes 20.5%, start-up floor 10.6%. Biggest origins: Claude's words 58.9%, result: tool search 18.2%, start-up floor 10.6%. Leftover 0%
- 2026-12-03 LFmsHEYw (moves): carried history 35.5%, Claude's words 25.9%, new writes 21.3%, start-up floor 17.3%. Biggest origins: Claude's words 45.3%, start-up floor 17.3%, result: other 9.7%. Leftover 0%
- 2026-12-03 bf278eef (auto): Claude's words 32.5%, carried history 26.7%, new writes 21.6%, start-up floor 19.2%. Biggest origins: Claude's words 50.7%, start-up floor 19.2%, result: pictures 7.4%. Leftover 0%
- 2026-12-03 8f3dfd11 (auto): start-up floor 40.4%, new writes 20.8%, Claude's words 20.4%, carried history 18.4%. Biggest origins: start-up floor 40.4%, Claude's words 29.7%, result: pictures 12.6%. Leftover 0%
- 2026-12-03 99ae15ae (auto): carried history 37.6%, Claude's words 27.8%, start-up floor 18%, new writes 16.5%. Biggest origins: Claude's words 49.6%, start-up floor 18%, result: film-file search 10.9%. Leftover 0%
- 2026-12-03 be618e6b (auto): start-up floor 59.6%, Claude's words 18.3%, new writes 18%, carried history 4.1%. Biggest origins: start-up floor 59.6%, Claude's words 23.7%, result: tool search 8.2%. Leftover 0%
- 2026-12-04 d2402730 (notes): new writes 40.5%, carried history 35%, Claude's words 16.7%, start-up floor 7.8%. Biggest origins: messages and reminders 31.4%, Claude's words 27.7%, cache re-write 15.1%. Leftover 0%
- 2026-12-04 4b658ece (auto): carried history 32.8%, Claude's words 29.1%, new writes 20.1%, start-up floor 18.1%. Biggest origins: Claude's words 51.6%, start-up floor 18.1%, result: film-file search 9.3%. Leftover 0%
- 2026-12-04 549d0dbc (auto): carried history 38.4%, Claude's words 23.8%, start-up floor 21.3%, new writes 16.5%. Biggest origins: Claude's words 42.7%, start-up floor 21.3%, result: tool search 17.7%. Leftover 0%
- 2026-12-07 68b3cbe6 (auto): new writes 60.5%, Claude's words 18.2%, start-up floor 16.9%, carried history 4.4%. Biggest origins: cache re-write 43.8%, Claude's words 23.6%, start-up floor 16.9%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 16% of the film (4.13% of a week over 16 chats: start 3.87, re-learning 0.26; 0.26% a chat; step-1 context re-read is 15% of a chat on average); checked against the app on 3 chats: measured 6.06% vs app 3.56% (+70%).
- 2026-11-30 587745b5: step-1 context 53k; first real work at step 17 (0.3% of a week); read before it: source/limbs.py 3.7k, guides/job-packs.md 2.2k, guides/satire.md 1k, guides/figure-rig.md 1k, source/body.py 1k, source/satire_style.py 0.6k
- 2026-12-02 4f3a9b8b: step-1 context 54k; first real work at step 17 (0.21% of a week); read before it: notes/dwpd.md 2.6k, source/dwp_screen.py 2.1k, source/solid_seat.py 2k, /tmp/dw/seated.jpg 1.6k, notes/next-chat-prompt.md 1.4k, source/kittests_faces.py 1.1k
- 2026-12-02 36f3f02f: step-1 context 40k; first real work at step 54 (0.9% of a week); read before it: notes/dwpd.md 4.9k, source/dwp_screen.py 4.4k, source/sets.py 4.1k, source/rough.py 3.2k, source/sitting.py 3k, /home/user/Animation-/references/dwpd/01-jobcentre-desk-claimant.jpg 1.6k
- 2026-12-03 uXzMVh7U: step-1 context 41k; first real work at step 7 (0.08% of a week); read before it: source/kittests_late_nov.py 0.4k, notes/archive/r16-startup-trim-notes.md 0.4k, .claude/settings.json 0.4k
- 2026-12-03 470ca0c7: step-1 context 56k; first real work at step 25 (0.34% of a week); read before it: source/dwpd.py 1.3k, source/words.py 0.9k, source/brexit_is_done.py 0.9k, .claude/settings.json 0.5k, notes/next-chat-prompt.md 0.1k
- 2026-12-03 Tvg9eJVt: step-1 context 41k; first real work at step 14 (0.26% of a week); read before it: source/dwpd.py 3.4k, source/brexit_is_done.py 2.1k, source/takes.py 1.9k, notes/dwpd.md 1.6k, guides/job-packs.md 1.6k, source/words.py 1k
- 2026-12-03 3c8988b0: step-1 context 41k; first real work at step 30 (0.59% of a week); read before it: source/dwp_screen.py 6k, source/dwpd.py 3.5k, source/sitting_b.py 3.1k, notes/dwpd.md 2.3k, source/dwpd_plan.py 2.1k, /tmp/claude-0/s/054691812519/scratchpad/c8/now_note.png 1.6k
- 2026-12-03 LFmsHEYw: step-1 context 42k; first real work at step 8 (0.09% of a week); read before it: source/handover.py 0.8k
- 2026-12-03 bf278eef: step-1 context 41k; first real work at step 14 (0.22% of a week); read before it: source/dwpd.py 7k, notes/dwpd.md 3k, source/dwpd_note.py 2.7k, source/dwpd_plan.py 1.8k, /tmp/claude-0/s/106777653786/scratchpad/f47.6.jpg 1.6k
- 2026-12-03 8f3dfd11: step-1 context 55k; first real work at step 10 (0.11% of a week); read before it: /tmp/dw/f47.0.jpg 1.6k, /tmp/dw/f49.0.jpg 1.6k, /tmp/dw/f49.6.jpg 1.6k, /tmp/dw/f50.6.jpg 1.6k, /tmp/dw/f50.0.jpg 1.6k, notes/dwp-screen.md 1k
- 2026-12-03 99ae15ae: step-1 context 42k; first real work at step 14 (0.12% of a week); read before it: source/dwpd.py 2.5k, source/actcheck.py 2.2k, source/brexit_is_done.py 1.5k, source/headlife.py 1.4k, source/preflight.py 0.8k
- 2026-12-03 be618e6b: step-1 context 58k; first real work at step 9 (0.1% of a week); read before it: notes/dwpd.md 2.4k, story/dwp-page.md 0.6k, story/dwpd-page.md 0.5k, story/status.md 0.5k, notes/dwp-screen.md 0.2k, source/dwpd.py 0.2k
- 2026-12-04 d2402730: step-1 context 40k; first real work at step 17 (0.23% of a week); read before it: notes/dwpd.md 6.8k, /tmp/f/full475.png 1.6k, notes/ledger/sam/wo9qtdgy.md 1.2k, guides/job-packs.md 1.2k, notes/ledger/sam/su6v4b9o.md 0.3k, notes/next-chat-prompt.md 0.2k
- 2026-12-04 4b658ece: step-1 context 42k; first real work at step 21 (0.21% of a week); read before it: source/dwpd.py 3.8k, source/dwpd_plan.py 1.2k, source/page.py 1.1k, source/handover.py 0.8k, notes/dwpd.md 0.4k
- 2026-12-04 549d0dbc: step-1 context 41k; first real work at step 3 (0.06% of a week); read before it: 
- 2026-12-07 68b3cbe6: step-1 context 52k; first real work at step 6 (0.05% of a week); read before it: guides/film-quality-rules.md 1k, guides/job-packs.md 1k

## Repeated notes (what would have caught them)
- the bin clipping the chair | the clipping check could not see the film's own bin (fixed: cover_name, kittest bin_in_front_of_chair)

## Checks (runs, faults, by kind)
- pre-flight: 1 runs, 26 faults (CAMERA FEEL 5, rule 38 4, script/mouth 4, SHOT CAST 3, caption 3, house style 3, ACTING 1, EFFECT SHAPES 1, S7 1, critique 1)
