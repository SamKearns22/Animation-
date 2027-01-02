# Ledger: this-again

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 23.44%; 9 chats, 0 rounds, 30 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2027-01-02 | 88cb4a5e | est | opus | auto |  | 6.11 |  | 17 | 0 |
| 2027-01-02 | 312c809b | est | opus | auto |  | 1.0 |  | 0 | 0 |
| 2027-01-02 | 72c39615 | est | opus | auto |  | 2.81 |  | 2 | 0 |
| 2027-01-02 | 29074cba | est | opus | auto |  | 2.49 |  | 0 | 0 |
| 2027-01-02 | 629808f2 | est | opus | auto |  | 3.4 |  | 4 | 0 |
| 2027-01-02 | a4a02587 | est | opus | auto |  | 2.86 |  | 0 | 0 |
| 2027-01-02 | c7db4299 | est | sonnet | auto |  | 0.34 |  | 3 | 0 |
| 2027-01-02 | 90813fcd | est | opus | auto |  | 1.64 |  | 1 | 0 |
| 2027-01-02 | c1e8c7da | est | opus | auto |  | 2.79 |  | 3 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2027-01-02 88cb4a5e (auto): 258 steps, history 178k at the end; Claude's words (thinking and writing) 35.1%, start-up reading 21.9%, tool search 15.8%, app tools (chats, files sent) 6.3%, pictures 5.9%, renders 5.3%, messages and reminders 4.1%, film-file search 2%, small shell commands (listing, moving, copying) 1.9%, routine 0.4%, reading guides 0.4%, whole-file .py read 0.2%, reading chat records 0.2%, page.py 0.1%, tool lookups 0.1%, helper results 0.1%
- 2027-01-02 312c809b (auto): 35 steps, history 204k at the end; Claude's words (thinking and writing) 40.4%, renders 20.4%, pictures 12.7%, tool search 9.8%, start-up reading 6.5%, film-file search 4.5%, reading notes 1.3%, reading chat records 1.1%, small shell commands (listing, moving, copying) 1%, page.py 0.8%, messages and reminders 0.6%, app tools (chats, files sent) 0.4%, whole-file .py read 0.2%, reading kit code 0.2%
- 2027-01-02 72c39615 (auto): 85 steps, history 399k at the end; Claude's words (thinking and writing) 44.1%, tool search 15.6%, pictures 14.5%, renders 10%, start-up reading 7.3%, app tools (chats, files sent) 3%, film-file search 2.2%, messages and reminders 1.8%, reading chat records 0.6%, small shell commands (listing, moving, copying) 0.5%, page.py 0.3%, reading notes 0.1%
- 2027-01-02 29074cba (auto): 73 steps, history 387k at the end; Claude's words (thinking and writing) 41.9%, tool search 20.9%, pictures 11.1%, start-up reading 7.9%, renders 6.8%, film-file search 2.6%, whole-file .py read 2.2%, app tools (chats, files sent) 2.1%, small shell commands (listing, moving, copying) 1.7%, messages and reminders 1.3%, running checks and tools 0.5%, reading kit code 0.4%, page.py 0.3%, reading chat records 0.1%
- 2027-01-02 629808f2 (auto): 106 steps, history 496k at the end; Claude's words (thinking and writing) 39.1%, tool search 23.7%, pictures 10.6%, start-up reading 10.3%, film-file search 6.2%, renders 4.3%, messages and reminders 3%, app tools (chats, files sent) 0.8%, routine 0.6%, small shell commands (listing, moving, copying) 0.5%, whole-file .py read 0.4%, page.py 0.3%, reading chat records 0.2%
- 2027-01-02 a4a02587 (auto): 79 steps, history 433k at the end; Claude's words (thinking and writing) 42.8%, tool search 20.7%, renders 10.2%, pictures 7.8%, start-up reading 7.2%, film-file search 2.6%, messages and reminders 2.5%, running checks and tools 1.7%, app tools (chats, files sent) 1.3%, page.py 1.1%, reading notes 0.9%, whole-file .py read 0.7%, reading chat records 0.4%, tool lookups 0.1%, small shell commands (listing, moving, copying) 0.1%
- 2027-01-02 c7db4299 (auto): 48 steps, history 95k at the end; memory lapses (re-paying for the whole chat after a gap) 27.9%, start-up reading 24.2%, Claude's words (thinking and writing) 22.9%, tool search 9.8%, routine 3.3%, messages and reminders 3.1%, pictures 2.8%, app tools (chats, files sent) 2.7%, renders 0.9%, reading chat records 0.8%, small shell commands (listing, moving, copying) 0.8%, film-file search 0.5%, tool lookups 0.1%, reading kit code 0.1%
- 2027-01-02 90813fcd (auto): 63 steps, history 289k at the end; Claude's words (thinking and writing) 37.8%, tool search 24.8%, start-up reading 14.2%, pictures 10.8%, renders 2.9%, messages and reminders 2.7%, whole-file .py read 2.3%, film-file search 2%, reading chat records 0.9%, app tools (chats, files sent) 0.8%, page.py 0.4%, small shell commands (listing, moving, copying) 0.2%, reading notes 0.1%, tool lookups 0.1%
- 2027-01-02 c1e8c7da (auto): 99 steps, history 316k at the end; Claude's words (thinking and writing) 27.7%, memory lapses (re-paying for the whole chat after a gap) 25.3%, tool search 19.3%, start-up reading 8%, pictures 6.7%, renders 5.5%, messages and reminders 3.2%, film-file search 2.5%, page.py 0.8%, app tools (chats, files sent) 0.5%, running checks and tools 0.2%, reading chat records 0.1%, tool lookups 0.1%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2027-01-02 88cb4a5e (auto): carried history 33.7%, new writes 25.1%, start-up floor 22.3%, Claude's words 18.9%. Biggest origins: Claude's words 35.7%, start-up floor 22.3%, result: tool search 16.5%. Leftover 0%
- 2027-01-02 312c809b (auto): new writes 36.9%, Claude's words 34.7%, carried history 19.4%, start-up floor 9%. Biggest origins: Claude's words 55.8%, result: pictures 12.4%, result: tool search 10.2%. Leftover 0%
- 2027-01-02 72c39615 (auto): carried history 34.8%, Claude's words 28.4%, new writes 28.1%, start-up floor 8.7%. Biggest origins: Claude's words 52.8%, result: pictures 15.1%, result: tool search 13.7%. Leftover 0%
- 2027-01-02 29074cba (auto): carried history 33.6%, new writes 30.7%, Claude's words 26.8%, start-up floor 8.9%. Biggest origins: Claude's words 47%, result: tool search 22.1%, result: pictures 11.7%. Leftover 0%
- 2027-01-02 629808f2 (auto): carried history 45.1%, new writes 29.5%, Claude's words 16.9%, start-up floor 8.5%. Biggest origins: result: tool search 33.6%, Claude's words 32.1%, result: pictures 14.1%. Leftover 0%
- 2027-01-02 a4a02587 (auto): carried history 34.2%, new writes 30.3%, Claude's words 27.2%, start-up floor 8.2%. Biggest origins: Claude's words 48.9%, result: tool search 19.3%, result: pictures 10.1%. Leftover 0%
- 2027-01-02 c7db4299 (auto): new writes 47.8%, start-up floor 25.5%, Claude's words 15.1%, carried history 11.7%. Biggest origins: cache re-write 29.4%, start-up floor 25.5%, Claude's words 24.1%. Leftover 0%
- 2027-01-02 90813fcd (auto): carried history 34.5%, new writes 32.1%, Claude's words 20.2%, start-up floor 13.3%. Biggest origins: Claude's words 35.5%, result: tool search 25.4%, result: pictures 14.3%. Leftover 0%
- 2027-01-02 c1e8c7da (auto): new writes 46.2%, carried history 32.3%, Claude's words 13.9%, start-up floor 7.7%. Biggest origins: Claude's words 26.5%, cache re-write 24.2%, result: tool search 22%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 14% of the film (3.20% of a week over 9 chats: start 2.96, re-learning 0.24; 0.36% a chat; step-1 context re-read is 8% of a chat on average).
- 2027-01-02 88cb4a5e: step-1 context 34k; first real work at step 24 (0.94% of a week); read before it: guides/kit-catalogue.md 9k, guides/satire.md 4.5k, guides/job-packs.md 2.7k, guides/film-quality-rules.md 2.4k, notes/ledger/sam/cmfdrzjl.md 2.1k, /tmp/sp.png 1.6k
- 2027-01-02 312c809b: step-1 context 36k; first real work at step 3 (0.07% of a week); read before it: notes/this-again-parts.md 1.8k, source/swarm.py 0.9k, source/blast.py 0.9k, story/this_again-places.txt 0.6k, story/this_again-plan.txt 0.6k, source/practice.py 0.6k
- 2027-01-02 72c39615: step-1 context 36k; first real work at step 12 (0.4% of a week); read before it: notes/this-again-beats.md 3.4k, notes/this-again-parts.md 3.4k, source/places_miami.py 2.7k, source/places_gaza.py 2.2k, /tmp/euro-059.png 1.6k, /tmp/claude-limits/sheet.jpg 1.6k
- 2027-01-02 29074cba: step-1 context 36k; first real work at step 9 (0.34% of a week); read before it: source/drone.py 5.7k, source/places_havana.py 4.4k, notes/this-again-parts.md 3.4k, source/blast.py 3.1k, guides/satire.md 2.4k, source/blocks_folk.py 1.8k
- 2027-01-02 629808f2: step-1 context 36k; first real work at step 2 (0.1% of a week); read before it: notes/this-again-parts.md 1.1k, notes/this-again-beats.md 1.1k, notes/this-again.md 1.1k
- 2027-01-02 a4a02587: step-1 context 36k; first real work at step 2 (0.1% of a week); read before it: notes/this-again-parts.md 1.2k, notes/this-again-beats.md 1.2k
- 2027-01-02 c7db4299: step-1 context 37k; first real work at step 3 (0.06% of a week); read before it: 
- 2027-01-02 90813fcd: step-1 context 46k; first real work at step 21 (0.71% of a week); read before it: source/blocks_face.py 14.8k, notes/this-again.md 4k, notes/auld-lang-syne-trump.md 2.5k, source/blocks_trump.py 2.2k, source/blocks_hegseth.py 2.1k, guides/satire.md 1.9k
- 2027-01-02 c1e8c7da: step-1 context 36k; first real work at step 11 (0.24% of a week); read before it: source/blocks_flat.py 9.5k, source/film_plan.py 4.9k, source/rustic.py 4k, notes/this-again-oval-job.md 3.4k, source/blocks_people.py 1.6k, /tmp/b/f0.png 1.6k
