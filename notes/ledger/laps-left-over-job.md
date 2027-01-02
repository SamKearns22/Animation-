# Ledger: laps-left-over-job

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 5.5%; 1 chats, 0 rounds, 1 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2027-01-02 | 8a38ea03 | est | opus | auto |  | 5.5 |  | 1 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2027-01-02 8a38ea03 (auto): 160 steps, history 353k at the end; Claude's words (thinking and writing) 36.9%, tool search 30.6%, pictures 12.3%, start-up reading 11.5%, renders 3.1%, whole-file .py read 1.7%, messages and reminders 1.6%, small shell commands (listing, moving, copying) 0.8%, reading notes 0.5%, app tools (chats, files sent) 0.4%, reading chat records 0.3%, tool lookups 0.1%, running checks and tools 0.1%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2027-01-02 8a38ea03 (auto): new writes 35.9%, carried history 25.9%, Claude's words 25.3%, start-up floor 12.9%. Biggest origins: Claude's words 41.4%, result: tool search 29.9%, start-up floor 12.9%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 9% of the film (0.47% of a week over 1 chats: start 0.47, re-learning 0.00; 0.47% a chat; step-1 context re-read is 5% of a chat on average).
- 2027-01-02 8a38ea03: step-1 context 33k; first real work at step 11 (0.47% of a week); read before it: source/blocks_flat.py 24.5k, source/blocks_poses.py 10.4k, source/blocks_sat.py 6.5k, guides/job-packs.md 4k, notes/lap-kit-pics/rig.py 3.3k, source/blocks_seats.py 2.2k
