# Job: old film code, and a faster search

## Sam's words
Sam, 24 Dec, word for word: "Acting and joins has started. Please go through remaining checks one by one. Old film code audit, refining and stripping
sounds great, and anything else that helps our search tool performance. Cost of picking up a chat -- what can be reasonably done about this? Sometimes
it's just better to talk to the older chat that was managing the specific problem as starting a new chat takes longer and also has a start up cost and
doesn't have as much context. Places and props -- definitely run this as well. Run all tasks simultaneously on Opus Extra."

## What is asked
Finished films' code audited, refined and stripped, and anything else that makes finding things in the project quicker and surer.

## Known today
- 452 code files, 234,500 lines before this morning's strip; about 172 files and 116,000 lines carry a finished film's name. `guides/project-map.md` (foot) counts what a
  new film really loads (282 files), what only finished films load (75 files, 45,855 lines), what nothing in use loads (51 files, 17,173 lines), and lists the finished
  films' files a new film still drags in (Blessed, Brexit, Coplifting, Ad-Vanced Notice...). Remake it first: `python3 source/projectmap.py`.
- Searching shared code was 22% of spend from 3 to 22 Dec, 66 searches in an average chat (`notes/archive/audit-22-dec.md`).
- Each finished film draws from its own saved copy, so its files need not stay in the live folder. Check that for each film (`source/freeze.py`) before moving anything;
  Coplifting's bookmark points at a save this copy did not have.

## In this order
1. Measure: how often recent chats search, what for, how many tries, and how often the finder's first answer was right (`source/stepcost.py searched`, the chat records).
2. Shared pieces still living in a finished film's file move to a shared file, word for word; the pictures must come out the same dot for dot.
3. Finished films' files and code nothing loads leave the live folder, once each film's saved copy is shown to draw. In git, so they can come back.
4. The finder (`page.py`), the who-uses-this index (`touch.py`), the maps and the catalogue: mend what the measuring shows; take out index pages nobody opens; rows and
  promises that name tools now gone (toolhealth, kitstamps, the health report) go. Consider also what else fills a search: old notes, 254 lessons, 130 proposals.
5. Measure again with the same questions, before and after, and say the difference plainly.
Not yours: the guides' wording as a whole (82,000 words). Say what a trim would give and put it to Sam as a question.

## Six chats run at once: who may change what (24 Dec)
| Chat | Its own files |
|---|---|
| Remaining checks | the check functions inside shared files (only those functions), `source/checkaudit.py`, `notes/checks/`, preflight, finish's and the send step's check calls |
| Old code and search | finished films' files in `source/`, `source/page.py`, `touch.py`, `projectmap.py`, `maps.py`, `codemap.py`, `guides/project-map.md`, the story look-up pages, `guides/kit-catalogue.md` |
| Picking up a chat | `.claude/hooks/costwatch.py` and the other cost hooks, `source/stepcost.py`, `costbook.py`, `meter.py` |
| Places and props | `source/places*.py`, `sets.py`, `props.py`, `propsheet.py`, `sizes.py` and their guides |
| Acting and joins (already running, session_01J1JB7ZovBZRw2QvezUgLCz) | the acting files, and everything a chat reads as it starts: `CLAUDE.md`, `handover.py`, `guides/job-packs.md` |
| Patriot Christmas final (already running), House of Commons | their own film files (`patriot_christmas*`, `commons_*`, `blocks_chamber.py`): nobody else touches them |
Need a change in another chat's file: send that chat one short message, do not make it. Small commits, merge the main line before every push, push often.

## Bounds (every one of the four)
- Finished films are never redrawn or changed; each has its saved copy (`source/freeze.py`). Anything deleted stays in git: say which commit.
- **No new check, kit test, stamp or lock** (Sam, 24 Dec; `guides/preflight.md` Stage 3). Prove a change by running the real thing and looking.
- Count from the records before proposing; say "no record" where there is none. House style first (Statement Three).
- Take out or mend straight away what the evidence settles, with a "Lost:" line each kind. A matter of taste, or anything Sam has asked for by name, goes to him as
  one numbered Y/N list, your pick first, about 10 lines, everyday words, no file names.
- Cost: aim under 4% of a week each. The week's allowance starts again today at 17:00 UTC with most of it unspent, so work done before then costs Sam least;
  the five-hour allowance (starts again 16:30 UTC) is shared by every chat, so no idle loops and no helper chats.
- No finish.py or whole-film render here (the model guard sends those to a Sonnet chat).
- When your line in `notes/next-jobs.md` is DONE and the other three AND "Build the rules into the tools" are too, you open the guides job: `notes/trim-guides-job.md` says how (Sam's Y, 24 Dec).
- End: this page's "Where things stand" filled in, the main line pushed, the job's line in `notes/next-jobs.md` closed, one message to Sam.

## Where things stand
- Opened 24 Dec from the check audit's chat (session_01J1JB7YvGtmrAfpvJqe5QM7). Nothing done yet.
