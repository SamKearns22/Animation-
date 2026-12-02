# Ledger: dwpd

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate 15.0% of a week; spent 7.2% (-7.80); 3 chats, 0 rounds, 0 notes, 0 repeated.**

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
| 2026-12-02 | 36f3f02f | est | opus | auto |  | 2.78 |  | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-11-30 587745b5 (auto): 129 steps, history 251k at the end; Claude's words (thinking and writing) 39.8%, tool search 24.8%, start-up reading 13.7%, pictures 5.6%, renders 5.3%, edit results 3.2%, running checks and tools 2%, small shell commands (listing, moving, copying) 1.7%, messages and reminders 1.7%, page.py 0.8%, reading kit code 0.6%, film-file search 0.4%, helper results 0.2%, app tools (chats, files sent) 0.2%
- 2026-12-02 4f3a9b8b (auto): 165 steps, history 242k at the end; Claude's words (thinking and writing) 33.9%, tool search 23.9%, start-up reading 19.1%, pictures 13.9%, messages and reminders 1.9%, renders 1.8%, page.py 1.6%, app tools (chats, files sent) 1.4%, running checks and tools 1.2%, small shell commands (listing, moving, copying) 1%, film-file search 0.3%
- 2026-12-02 36f3f02f (auto): 136 steps, history 304k at the end; Claude's words (thinking and writing) 41.7%, tool search 23%, start-up reading 8.2%, film-file search 5.8%, running checks and tools 5.7%, pictures 4.6%, small shell commands (listing, moving, copying) 3.4%, edit results 3.1%, renders 1.5%, messages and reminders 1.2%, page.py 0.9%, app tools (chats, files sent) 0.4%, tool lookups 0.2%, reading chat records 0.1%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-11-30 587745b5 (auto): carried history 31.7%, Claude's words 30.2%, new writes 20.1%, start-up floor 18%. Biggest origins: Claude's words 52.4%, start-up floor 18%, result: tool search 15.7%. Leftover 0%
- 2026-12-02 4f3a9b8b (auto): carried history 36.2%, start-up floor 23%, Claude's words 22.2%, new writes 18.5%. Biggest origins: Claude's words 40.8%, start-up floor 23%, result: tool search 19%. Leftover 0%
- 2026-12-02 36f3f02f (auto): carried history 36.9%, Claude's words 31.4%, new writes 20.8%, start-up floor 10.9%. Biggest origins: Claude's words 55.7%, result: tool search 20.6%, start-up floor 10.9%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 21% of the film (1.49% of a week over 3 chats: start 1.41, re-learning 0.08; 0.50% a chat; step-1 context re-read is 15% of a chat on average).
- 2026-11-30 587745b5: step-1 context 53k; first real work at step 17 (0.3% of a week); read before it: source/limbs.py 3.7k, guides/job-packs.md 2.2k, guides/satire.md 1k, guides/figure-rig.md 1k, source/body.py 1k, source/satire_style.py 0.6k
- 2026-12-02 4f3a9b8b: step-1 context 54k; first real work at step 17 (0.21% of a week); read before it: notes/dwpd.md 2.6k, source/dwp_screen.py 2.1k, source/solid_seat.py 2k, /tmp/dw/seated.jpg 1.6k, notes/next-chat-prompt.md 1.4k, source/kittests_faces.py 1.1k
- 2026-12-02 36f3f02f: step-1 context 40k; first real work at step 54 (0.9% of a week); read before it: notes/dwpd.md 4.9k, source/dwp_screen.py 4.4k, source/sets.py 4.1k, source/rough.py 3.2k, source/sitting.py 3k, /home/user/Animation-/references/dwpd/01-jobcentre-desk-claimant.jpg 1.6k
