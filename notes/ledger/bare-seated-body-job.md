# Ledger: bare-seated-body-job

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 4.92%; 2 chats, 0 rounds, 0 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-02 | 57a452dc | est | opus | auto |  | 2.5 |  | 0 | 0 |
| 2026-12-02 | 406fc753 | est | opus | auto |  | 2.42 |  | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-02 57a452dc (auto): 128 steps, history 281k at the end; Claude's words (thinking and writing) 40.4%, tool search 28.2%, renders 8.4%, start-up reading 7.6%, pictures 7.5%, small shell commands (listing, moving, copying) 2.4%, whole-file .py read 2.1%, reading notes 1.1%, edit results 0.9%, messages and reminders 0.6%, running checks and tools 0.3%, page.py 0.1%, reading kit code 0.1%, app tools (chats, files sent) 0.1%, reading chat records 0.1%
- 2026-12-02 406fc753 (auto): 124 steps, history 230k at the end; messages and reminders 37.6%, Claude's words (thinking and writing) 27.8%, tool search 12.5%, pictures 4.7%, running checks and tools 4.4%, start-up reading 3.8%, renders 3.6%, small shell commands (listing, moving, copying) 3.5%, whole-file .py read 1%, reading chat records 0.5%, app tools (chats, files sent) 0.3%, reading kit code 0.1%, tool lookups 0.1%, reading notes 0.1%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-02 57a452dc (auto): Claude's words 34.5%, carried history 33%, new writes 21%, start-up floor 11.5%. Biggest origins: Claude's words 61%, result: tool search 16.8%, start-up floor 11.5%. Leftover 0%
- 2026-12-02 406fc753 (auto): new writes 41.9%, carried history 30.9%, Claude's words 22.7%, start-up floor 4.6%. Biggest origins: messages and reminders 46.5%, Claude's words 34.4%, result: tool search 7.5%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 17% of the film (0.83% of a week over 2 chats: start 0.79, re-learning 0.04; 0.41% a chat; step-1 context re-read is 10% of a chat on average).
- 2026-12-02 57a452dc: step-1 context 40k; first real work at step 36 (0.51% of a week); read before it: source/solid_seat.py 12.2k, /tmp/claude-0/-home-user-Animation-/57a452dc-4b6c-5b17-a056-a5d2206ec39d/scratchpad/now.png 3.2k, source/dwp_screen.py 2.3k, guides/pose-kits.md 2.1k, /home/user/Animation-/review/dwpd/bare-seated-now.jpg 1.6k, source/views_b.py 1.6k
- 2026-12-02 406fc753: step-1 context 41k; first real work at step 21 (0.28% of a week); read before it: source/dwp_screen.py 5.2k, source/solid_seat.py 2.9k, notes/bare-seated-body-job.md 1.8k, /home/user/Animation-/review/kit/dwpd-screen-seated-five-sides.jpg 1.6k, /tmp/claude-0/gap.png 1.6k, /tmp/claude-0/z.png 1.6k
