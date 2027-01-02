# Ledger: children-job

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 0.32%; 1 chats, 0 rounds, 0 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2027-01-02 | 08e91893 | est | opus | auto |  | 0.32 |  | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2027-01-02 08e91893 (auto): 15 steps, history 96k at the end; start-up reading 33.6%, Claude's words (thinking and writing) 26.2%, tool search 18.7%, pictures 8.9%, renders 5.9%, messages and reminders 3.1%, reading chat records 2.3%, app tools (chats, files sent) 1%, small shell commands (listing, moving, copying) 0.4%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2027-01-02 08e91893 (auto): new writes 41%, start-up floor 33%, Claude's words 17.8%, carried history 8.2%. Biggest origins: start-up floor 33%, Claude's words 25.7%, result: tool search 21.6%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 50% of the film (0.16% of a week over 1 chats: start 0.16, re-learning 0.00; 0.16% a chat; step-1 context re-read is 9% of a chat on average).
- 2027-01-02 08e91893: step-1 context 36k; first real work at step 5 (0.16% of a week); read before it: source/film_plan.py 0.9k, notes/learn/body-kit/kidline.py 0.9k
