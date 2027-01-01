# Ledger: auld-lang-syne

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 1.55%; 2 chats, 0 rounds, 3 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-31 | 569af328 | est | sonnet | auto |  | 0.57 |  | 2 | 0 |
| 2027-01-01 | 0b9ee4b8 | est | opus | auto |  | 0.98 |  | 1 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-31 569af328 (auto): 44 steps, history 122k at the end; memory lapses (re-paying for the whole chat after a gap) 45.7%, start-up reading 20.8%, Claude's words (thinking and writing) 12.7%, tool search 8.6%, reading chat records 5.4%, messages and reminders 2.1%, renders 1.7%, film-file search 0.9%, app tools (chats, files sent) 0.7%, small shell commands (listing, moving, copying) 0.7%, pictures 0.5%, reading kit code 0.2%, tool lookups 0.1%
- 2027-01-01 0b9ee4b8 (auto): 33 steps, history 256k at the end; Claude's words (thinking and writing) 34.8%, tool search 20%, start-up reading 18.1%, pictures 14.6%, reading kit code 2.8%, renders 2.3%, film-file search 1.8%, reading guides 1.8%, reading notes 1.4%, messages and reminders 1.1%, page.py 0.7%, whole-file .py read 0.4%, app tools (chats, files sent) 0.2%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-31 569af328 (auto): new writes 60.1%, start-up floor 19.7%, carried history 12.7%, Claude's words 7.4%. Biggest origins: cache re-write 43.2%, start-up floor 19.7%, Claude's words 12%. Leftover 0%
- 2027-01-01 0b9ee4b8 (auto): new writes 49.6%, carried history 19.2%, Claude's words 17.5%, start-up floor 13.6%. Biggest origins: result: tool search 27.7%, Claude's words 26.1%, result: pictures 23%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 58% of the film (0.91% of a week over 2 chats: start 0.89, re-learning 0.02; 0.45% a chat; step-1 context re-read is 10% of a chat on average).
- 2026-12-31 569af328: step-1 context 34k; first real work at step 9 (0.2% of a week); read before it: notes/auld-lang-syne-handover.md 3.6k, notes/ledger/auld-lang-syne-round2.md 2.7k, notes/auld-lang-syne.md 1k, notes/auld-lang-syne-boats.md 1k
- 2027-01-01 0b9ee4b8: step-1 context 34k; first real work at step 25 (0.69% of a week); read before it: /root/.claude/projects/-home-user-Animation-/0b9ee4b8-69d7-57c3-8d80-f3b34f9f409d/tool-results/blqwhj7ne.txt 4.8k, guides/satire.md 4.5k, notes/auld-lang-syne-round2.md 4.2k, /root/.claude/projects/-home-user-Animation-/0b9ee4b8-69d7-57c3-8d80-f3b34f9f409d/tool-results/bk94p1chy.txt 3.7k, notes/auld-lang-syne-boats.md 1.9k, notes/auld-lang-syne-trump.md 1.9k
