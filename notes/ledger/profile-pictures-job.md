# Ledger: profile-pictures-job

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 1.55%; 2 chats, 0 rounds, 3 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-27 | 9310d52f | est | opus | auto |  | 0.9 |  | 1 | 0 |
| 2026-12-28 | ba87aee1 | est | opus | auto |  | 0.65 |  | 2 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-27 9310d52f (auto): 29 steps, history 217k at the end; Claude's words (thinking and writing) 37.2%, tool search 24.8%, pictures 11.1%, renders 10%, start-up reading 8%, running checks and tools 2.1%, page.py 2%, whole-file .py read 1.6%, reading guides 1.6%, app tools (chats, files sent) 0.7%, messages and reminders 0.5%, small shell commands (listing, moving, copying) 0.4%, tool lookups 0.1%
- 2026-12-28 ba87aee1 (auto): 22 steps, history 151k at the end; Claude's words (thinking and writing) 36.2%, start-up reading 17.7%, pictures 13.1%, tool search 11.2%, renders 9.2%, app tools (chats, files sent) 5.3%, whole-file .py read 3%, page.py 1.6%, small shell commands (listing, moving, copying) 1.6%, messages and reminders 0.9%, reading chat records 0.3%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-27 9310d52f (auto): new writes 44.2%, Claude's words 28%, carried history 18.6%, start-up floor 9.2%. Biggest origins: Claude's words 42.7%, result: tool search 28.1%, result: pictures 13.2%. Leftover 0%
- 2026-12-28 ba87aee1 (auto): new writes 33.4%, Claude's words 32.5%, start-up floor 23.9%, carried history 10.2%. Biggest origins: Claude's words 48.9%, start-up floor 23.9%, result: pictures 12.4%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 48% of the film (0.75% of a week over 2 chats: start 0.74, re-learning 0.01; 0.37% a chat; step-1 context re-read is 7% of a chat on average).
- 2026-12-27 9310d52f: step-1 context 34k; first real work at step 13 (0.42% of a week); read before it: guides/satire.md 3.7k, source/blocks_flat.py 4.2k, guides/kit-catalogue.md 3.2k, source/rustic.py 3.4k, source/house_look.py 3.2k, story/status.md 2.8k
- 2026-12-28 ba87aee1: step-1 context 46k; first real work at step 9 (0.32% of a week); read before it: source/profile_pics.py 2.8k, source/signoff.py 2.3k, /home/user/Animation-/references/blessed/likeness/brand-card.jpg 1.6k, /tmp/work/s1.jpg 1.6k, /tmp/work/refs.jpg 1.6k, notes/ledger/sam/5xleragm.md 0.7k
