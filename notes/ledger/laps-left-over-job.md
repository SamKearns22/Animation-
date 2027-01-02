# Ledger: laps-left-over-job

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 5.77%; 1 chats, 0 rounds, 1 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2027-01-02 | 8a38ea03 | est | opus | auto |  | 5.77 |  | 1 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2027-01-02 8a38ea03 (auto): 171 steps, history 366k at the end; Claude's words (thinking and writing) 37.1%, tool search 30.1%, pictures 12.3%, start-up reading 11.9%, renders 3.1%, messages and reminders 1.8%, whole-file .py read 1.7%, small shell commands (listing, moving, copying) 0.7%, reading notes 0.5%, app tools (chats, files sent) 0.4%, reading chat records 0.3%, tool lookups 0.1%, running checks and tools 0.1%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2027-01-02 8a38ea03 (auto): new writes 34.7%, carried history 27.6%, Claude's words 24.5%, start-up floor 13.2%. Biggest origins: Claude's words 41%, result: tool search 29.7%, start-up floor 13.2%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 8% of the film (0.47% of a week over 1 chats: start 0.47, re-learning 0.00; 0.47% a chat; step-1 context re-read is 6% of a chat on average).
- 2027-01-02 8a38ea03: step-1 context 33k; first real work at step 11 (0.47% of a week); read before it: source/blocks_flat.py 24.5k, source/blocks_poses.py 10.4k, source/blocks_sat.py 6.5k, guides/job-packs.md 4k, notes/lap-kit-pics/rig.py 3.3k, source/blocks_seats.py 2.2k
