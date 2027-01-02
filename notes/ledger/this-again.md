# Ledger: this-again

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 4.04%; 3 chats, 0 rounds, 10 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2027-01-02 | 88cb4a5e | est | opus | auto |  | 1.71 |  | 10 | 0 |
| 2027-01-02 | 312c809b | est | opus | auto |  | 1.0 |  | 0 | 0 |
| 2027-01-02 | 72c39615 | est | opus | auto |  | 1.33 |  | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2027-01-02 88cb4a5e (auto): 49 steps, history 322k at the end; Claude's words (thinking and writing) 37.4%, tool search 22.3%, app tools (chats, files sent) 10.1%, start-up reading 9.4%, renders 7.1%, small shell commands (listing, moving, copying) 5%, messages and reminders 3%, pictures 2.4%, reading guides 1.1%, reading chat records 0.8%, whole-file .py read 0.6%, page.py 0.5%, helper results 0.2%, tool lookups 0.1%, reading notes 0.1%
- 2027-01-02 312c809b (auto): 35 steps, history 204k at the end; Claude's words (thinking and writing) 40.4%, renders 20.4%, pictures 12.7%, tool search 9.8%, start-up reading 6.5%, film-file search 4.5%, reading notes 1.3%, reading chat records 1.1%, small shell commands (listing, moving, copying) 1%, page.py 0.8%, messages and reminders 0.6%, app tools (chats, files sent) 0.4%, whole-file .py read 0.2%, reading kit code 0.2%
- 2027-01-02 72c39615 (auto): 37 steps, history 250k at the end; Claude's words (thinking and writing) 39%, tool search 19%, renders 15.8%, pictures 12.3%, start-up reading 8.1%, film-file search 1.9%, app tools (chats, files sent) 1.5%, messages and reminders 1.1%, reading chat records 0.8%, page.py 0.5%, small shell commands (listing, moving, copying) 0.1%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2027-01-02 88cb4a5e (auto): new writes 37.4%, carried history 29%, Claude's words 23.8%, start-up floor 9.8%. Biggest origins: Claude's words 38.9%, result: tool search 25.1%, result: other 17%. Leftover 0%
- 2027-01-02 312c809b (auto): new writes 36.9%, Claude's words 34.7%, carried history 19.4%, start-up floor 9%. Biggest origins: Claude's words 55.8%, result: pictures 12.4%, result: tool search 10.2%. Leftover 0%
- 2027-01-02 72c39615 (auto): new writes 35.3%, Claude's words 34.6%, carried history 18.8%, start-up floor 11.3%. Biggest origins: Claude's words 54.6%, result: tool search 15.9%, start-up floor 11.3%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 36% of the film (1.44% of a week over 3 chats: start 1.41, re-learning 0.03; 0.48% a chat; step-1 context re-read is 6% of a chat on average).
- 2027-01-02 88cb4a5e: step-1 context 34k; first real work at step 24 (0.94% of a week); read before it: guides/kit-catalogue.md 9k, guides/satire.md 4.5k, guides/job-packs.md 2.7k, notes/ledger/sam/cmfdrzjl.md 2.1k, guides/film-quality-rules.md 2.4k, /tmp/sp.png 1.6k
- 2027-01-02 312c809b: step-1 context 36k; first real work at step 3 (0.07% of a week); read before it: notes/this-again-parts.md 1.8k, source/swarm.py 0.9k, source/blast.py 0.9k, story/this_again-places.txt 0.6k, story/this_again-plan.txt 0.6k, source/practice.py 0.6k
- 2027-01-02 72c39615: step-1 context 36k; first real work at step 12 (0.4% of a week); read before it: notes/this-again-parts.md 3.4k, notes/this-again-beats.md 3.4k, source/places_miami.py 2.7k, source/places_gaza.py 2.2k, /tmp/euro-059.png 1.6k, source/blast.py 1.5k
