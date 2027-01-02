# Ledger: this-again

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 11.08%; 6 chats, 0 rounds, 12 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2027-01-02 | 88cb4a5e | est | opus | auto |  | 2.9 |  | 11 | 0 |
| 2027-01-02 | 312c809b | est | opus | auto |  | 1.0 |  | 0 | 0 |
| 2027-01-02 | 72c39615 | est | opus | auto |  | 1.33 |  | 0 | 0 |
| 2027-01-02 | 29074cba | est | opus | auto |  | 1.77 |  | 0 | 0 |
| 2027-01-02 | 629808f2 | est | opus | auto |  | 2.06 |  | 1 | 0 |
| 2027-01-02 | a4a02587 | est | opus | auto |  | 2.02 |  | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2027-01-02 88cb4a5e (auto): 104 steps, history 158k at the end; Claude's words (thinking and writing) 35.5%, tool search 18.8%, start-up reading 17.3%, app tools (chats, files sent) 8.7%, renders 5.3%, pictures 4.2%, small shell commands (listing, moving, copying) 3.6%, messages and reminders 2.9%, film-file search 1.3%, reading guides 0.9%, reading chat records 0.5%, whole-file .py read 0.4%, page.py 0.3%, routine 0.1%, tool lookups 0.1%, helper results 0.1%
- 2027-01-02 312c809b (auto): 35 steps, history 204k at the end; Claude's words (thinking and writing) 40.4%, renders 20.4%, pictures 12.7%, tool search 9.8%, start-up reading 6.5%, film-file search 4.5%, reading notes 1.3%, reading chat records 1.1%, small shell commands (listing, moving, copying) 1%, page.py 0.8%, messages and reminders 0.6%, app tools (chats, files sent) 0.4%, whole-file .py read 0.2%, reading kit code 0.2%
- 2027-01-02 72c39615 (auto): 37 steps, history 250k at the end; Claude's words (thinking and writing) 39%, tool search 19%, renders 15.8%, pictures 12.3%, start-up reading 8.1%, film-file search 1.9%, app tools (chats, files sent) 1.5%, messages and reminders 1.1%, reading chat records 0.8%, page.py 0.5%, small shell commands (listing, moving, copying) 0.1%
- 2027-01-02 29074cba (auto): 55 steps, history 308k at the end; Claude's words (thinking and writing) 40.3%, tool search 22.1%, start-up reading 9.7%, renders 9%, pictures 8.3%, film-file search 3.3%, whole-file .py read 2.7%, app tools (chats, files sent) 1.8%, messages and reminders 1.2%, running checks and tools 0.6%, reading kit code 0.5%, page.py 0.4%, reading chat records 0.1%
- 2027-01-02 629808f2 (auto): 69 steps, history 375k at the end; Claude's words (thinking and writing) 36.6%, tool search 26%, start-up reading 12.2%, pictures 9%, film-file search 7.3%, renders 4%, messages and reminders 2.4%, routine 1%, whole-file .py read 0.4%, page.py 0.4%, app tools (chats, files sent) 0.4%, reading chat records 0.2%, small shell commands (listing, moving, copying) 0.1%
- 2027-01-02 a4a02587 (auto): 60 steps, history 339k at the end; Claude's words (thinking and writing) 41.1%, tool search 21.9%, renders 9.1%, start-up reading 8.6%, pictures 8.1%, film-file search 2.8%, messages and reminders 2.2%, running checks and tools 2.1%, app tools (chats, files sent) 1.3%, reading notes 1%, whole-file .py read 0.6%, reading chat records 0.5%, page.py 0.4%, tool lookups 0.1%, small shell commands (listing, moving, copying) 0.1%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2027-01-02 88cb4a5e (auto): carried history 32.2%, new writes 30.3%, Claude's words 20.2%, start-up floor 17.2%. Biggest origins: Claude's words 35.4%, result: tool search 21.5%, start-up floor 17.2%. Leftover 0%
- 2027-01-02 312c809b (auto): new writes 36.9%, Claude's words 34.7%, carried history 19.4%, start-up floor 9%. Biggest origins: Claude's words 55.8%, result: pictures 12.4%, result: tool search 10.2%. Leftover 0%
- 2027-01-02 72c39615 (auto): new writes 35.3%, Claude's words 34.6%, carried history 18.8%, start-up floor 11.3%. Biggest origins: Claude's words 54.6%, result: tool search 15.9%, start-up floor 11.3%. Leftover 0%
- 2027-01-02 29074cba (auto): new writes 33.6%, carried history 30.4%, Claude's words 25.5%, start-up floor 10.5%. Biggest origins: Claude's words 43.7%, result: tool search 25.4%, start-up floor 10.5%. Leftover 0%
- 2027-01-02 629808f2 (auto): new writes 35.9%, carried history 35.6%, Claude's words 18.1%, start-up floor 10.4%. Biggest origins: result: tool search 36.2%, Claude's words 31.1%, result: pictures 11%. Leftover 0%
- 2027-01-02 a4a02587 (auto): new writes 32.7%, carried history 30.4%, Claude's words 27.1%, start-up floor 9.8%. Biggest origins: Claude's words 47%, result: tool search 20.7%, start-up floor 9.8%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 19% of the film (2.06% of a week over 6 chats: start 1.95, re-learning 0.11; 0.34% a chat; step-1 context re-read is 6% of a chat on average).
- 2027-01-02 88cb4a5e: step-1 context 34k; first real work at step 24 (0.94% of a week); read before it: guides/kit-catalogue.md 9k, guides/satire.md 4.5k, guides/job-packs.md 2.7k, guides/film-quality-rules.md 2.4k, notes/ledger/sam/cmfdrzjl.md 2.1k, /tmp/sp.png 1.6k
- 2027-01-02 312c809b: step-1 context 36k; first real work at step 3 (0.07% of a week); read before it: notes/this-again-parts.md 1.8k, source/swarm.py 0.9k, source/blast.py 0.9k, story/this_again-places.txt 0.6k, story/this_again-plan.txt 0.6k, source/practice.py 0.6k
- 2027-01-02 72c39615: step-1 context 36k; first real work at step 12 (0.4% of a week); read before it: notes/this-again-parts.md 3.4k, notes/this-again-beats.md 3.4k, source/places_miami.py 2.7k, source/places_gaza.py 2.2k, /tmp/euro-059.png 1.6k, source/blast.py 1.5k
- 2027-01-02 29074cba: step-1 context 36k; first real work at step 9 (0.34% of a week); read before it: source/drone.py 5.7k, source/places_havana.py 4.4k, notes/this-again-parts.md 3.4k, source/blast.py 3.1k, guides/satire.md 2.4k, source/blocks_folk.py 1.8k
- 2027-01-02 629808f2: step-1 context 36k; first real work at step 2 (0.1% of a week); read before it: notes/this-again-parts.md 1.1k, notes/this-again-beats.md 1.1k, notes/this-again.md 1.1k
- 2027-01-02 a4a02587: step-1 context 36k; first real work at step 2 (0.1% of a week); read before it: notes/this-again-parts.md 1.2k, notes/this-again-beats.md 1.2k
