# Ledger: this-again

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 12.77%; 6 chats, 0 rounds, 14 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2027-01-02 | 88cb4a5e | est | opus | auto |  | 3.86 |  | 13 | 0 |
| 2027-01-02 | 312c809b | est | opus | auto |  | 1.0 |  | 0 | 0 |
| 2027-01-02 | 72c39615 | est | opus | auto |  | 1.74 |  | 0 | 0 |
| 2027-01-02 | 29074cba | est | opus | auto |  | 1.77 |  | 0 | 0 |
| 2027-01-02 | 629808f2 | est | opus | auto |  | 2.38 |  | 1 | 0 |
| 2027-01-02 | a4a02587 | est | opus | auto |  | 2.02 |  | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2027-01-02 88cb4a5e (auto): 156 steps, history 238k at the end; Claude's words (thinking and writing) 35.5%, start-up reading 19.1%, tool search 17.6%, app tools (chats, files sent) 8.2%, renders 5.1%, pictures 4.2%, messages and reminders 3.6%, small shell commands (listing, moving, copying) 2.7%, film-file search 1.8%, reading guides 0.7%, routine 0.4%, reading chat records 0.4%, whole-file .py read 0.3%, page.py 0.2%, tool lookups 0.1%, helper results 0.1%
- 2027-01-02 312c809b (auto): 35 steps, history 204k at the end; Claude's words (thinking and writing) 40.4%, renders 20.4%, pictures 12.7%, tool search 9.8%, start-up reading 6.5%, film-file search 4.5%, reading notes 1.3%, reading chat records 1.1%, small shell commands (listing, moving, copying) 1%, page.py 0.8%, messages and reminders 0.6%, app tools (chats, files sent) 0.4%, whole-file .py read 0.2%, reading kit code 0.2%
- 2027-01-02 72c39615 (auto): 56 steps, history 286k at the end; Claude's words (thinking and writing) 41.4%, tool search 17.2%, renders 13%, pictures 12.8%, start-up reading 8.6%, app tools (chats, files sent) 2.3%, film-file search 1.7%, messages and reminders 1.6%, reading chat records 0.7%, page.py 0.4%, small shell commands (listing, moving, copying) 0.2%
- 2027-01-02 29074cba (auto): 55 steps, history 308k at the end; Claude's words (thinking and writing) 40.3%, tool search 22.1%, start-up reading 9.7%, renders 9%, pictures 8.3%, film-file search 3.3%, whole-file .py read 2.7%, app tools (chats, files sent) 1.8%, messages and reminders 1.2%, running checks and tools 0.6%, reading kit code 0.5%, page.py 0.4%, reading chat records 0.1%
- 2027-01-02 629808f2 (auto): 80 steps, history 398k at the end; Claude's words (thinking and writing) 37.1%, tool search 25.3%, start-up reading 11.9%, pictures 9.7%, film-file search 7.3%, renders 3.7%, messages and reminders 2.6%, routine 0.9%, app tools (chats, files sent) 0.6%, whole-file .py read 0.4%, page.py 0.3%, reading chat records 0.2%
- 2027-01-02 a4a02587 (auto): 60 steps, history 339k at the end; Claude's words (thinking and writing) 41.1%, tool search 21.9%, renders 9.1%, start-up reading 8.6%, pictures 8.1%, film-file search 2.8%, messages and reminders 2.2%, running checks and tools 2.1%, app tools (chats, files sent) 1.3%, reading notes 1%, whole-file .py read 0.6%, reading chat records 0.5%, page.py 0.4%, tool lookups 0.1%, small shell commands (listing, moving, copying) 0.1%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2027-01-02 88cb4a5e (auto): carried history 32.4%, new writes 27.6%, Claude's words 20.4%, start-up floor 19.6%. Biggest origins: Claude's words 36.4%, start-up floor 19.6%, result: tool search 19.1%. Leftover 0%
- 2027-01-02 312c809b (auto): new writes 36.9%, Claude's words 34.7%, carried history 19.4%, start-up floor 9%. Biggest origins: Claude's words 55.8%, result: pictures 12.4%, result: tool search 10.2%. Leftover 0%
- 2027-01-02 72c39615 (auto): new writes 31.4%, Claude's words 29.8%, carried history 28%, start-up floor 10.8%. Biggest origins: Claude's words 51.7%, result: tool search 15.6%, result: pictures 12.6%. Leftover 0%
- 2027-01-02 29074cba (auto): new writes 33.6%, carried history 30.4%, Claude's words 25.5%, start-up floor 10.5%. Biggest origins: Claude's words 43.7%, result: tool search 25.4%, start-up floor 10.5%. Leftover 0%
- 2027-01-02 629808f2 (auto): carried history 39.7%, new writes 33.1%, Claude's words 17.3%, start-up floor 9.9%. Biggest origins: result: tool search 35.7%, Claude's words 31%, result: pictures 11.9%. Leftover 0%
- 2027-01-02 a4a02587 (auto): new writes 32.7%, carried history 30.4%, Claude's words 27.1%, start-up floor 9.8%. Biggest origins: Claude's words 47%, result: tool search 20.7%, start-up floor 9.8%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 16% of the film (2.07% of a week over 6 chats: start 1.95, re-learning 0.12; 0.35% a chat; step-1 context re-read is 7% of a chat on average).
- 2027-01-02 88cb4a5e: step-1 context 34k; first real work at step 24 (0.94% of a week); read before it: guides/kit-catalogue.md 9k, guides/satire.md 4.5k, guides/job-packs.md 2.7k, guides/film-quality-rules.md 2.4k, notes/ledger/sam/cmfdrzjl.md 2.1k, /tmp/sp.png 1.6k
- 2027-01-02 312c809b: step-1 context 36k; first real work at step 3 (0.07% of a week); read before it: notes/this-again-parts.md 1.8k, source/swarm.py 0.9k, source/blast.py 0.9k, story/this_again-places.txt 0.6k, story/this_again-plan.txt 0.6k, source/practice.py 0.6k
- 2027-01-02 72c39615: step-1 context 36k; first real work at step 12 (0.4% of a week); read before it: notes/this-again-parts.md 3.4k, notes/this-again-beats.md 3.4k, source/places_miami.py 2.7k, source/places_gaza.py 2.2k, /tmp/euro-059.png 1.6k, /tmp/claude-limits/sheet.jpg 1.6k
- 2027-01-02 29074cba: step-1 context 36k; first real work at step 9 (0.34% of a week); read before it: source/drone.py 5.7k, source/places_havana.py 4.4k, notes/this-again-parts.md 3.4k, source/blast.py 3.1k, guides/satire.md 2.4k, source/blocks_folk.py 1.8k
- 2027-01-02 629808f2: step-1 context 36k; first real work at step 2 (0.1% of a week); read before it: notes/this-again-parts.md 1.1k, notes/this-again-beats.md 1.1k, notes/this-again.md 1.1k
- 2027-01-02 a4a02587: step-1 context 36k; first real work at step 2 (0.1% of a week); read before it: notes/this-again-parts.md 1.2k, notes/this-again-beats.md 1.2k
