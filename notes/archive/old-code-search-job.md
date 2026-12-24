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
- When your line in `notes/next-jobs.md` is DONE and the other three AND "Build the rules into the tools" are too, you open the guides job: `notes/archive/trim-guides-job.md` says how (Sam's Y, 24 Dec).
- End: this page's "Where things stand" filled in, the main line pushed, the job's line in `notes/next-jobs.md` closed, one message to Sam.

## Where things stand
- **DONE 24 Dec** (session_01J1JB7ZwgVwtUUGnMKvDVUr). Sam's Y, 24 Dec, to: "On the other account you said: Shall I delete the closed store as well?
  My pick is Y: the project's history keeps every file, and finished films don't use it. Y or N?" Done: `store/` deleted the same day (359 files, 105 MB). The last save that holds it all is aced89d84addd95bcaa37dcdb91668bd2175232a,
  proved by fetching it into an empty copy; how to look at one file is at the top of guides/kit-catalogue.md. With the folder gone: Blessed, Prepper Minister and Strictly Crabs redraw from their saved
  copies as before; kit tests the same (knee_one_shape still fails on Kemi's right knee, as before). Lines below that name `store/` say where things were.
- **Measured first** (17-24 Dec, the cost records' own search lists): 148 chats, 10,187 hand searches (69 a chat, 24% of their cost), 156 finder asks (about one a chat). A quarter of the
  searches were a command's own printout; of the rest, words in code 2,352, code looked for by name 1,361, notes 1,805, opening lines 1,007. Three broad searches in four were settled in one try.
- **Saved copies:** all 28 finished films with files here were drawn from their saved copy and laid beside the posted video: all match. Both Birthday films added to the list. Coplifting's bookmark on
  GitHub still marks a rehearsal (moving it was refused by the app, and is not needed): `freeze.py` now goes by the save written in `films.json`, whatever the bookmark says.
- **Out of `source/`, into the closed store** (`store/REGISTER.md`, by film; nothing deleted, a mass delete was refused by the app): 168 code files, about 100,400 lines, and their small data. Last save
  with all of them in place: 0ff4dd1d. `source/` went from 453 files, 235,000 lines to 284 files, 132,400 lines (the checks chat's cuts included). A new film loads no finished film's file (was six, by the project map).
- **Still in `source/`, leave with their users:** patriots5_cast, patriots5_tower, patriots3_cast, prepper_cast, mossad, mossad_audio (Patriot Christmas loads them: they go when it is posted and bookmarked);
  gta_cars, gta_cast, people_before (the old solid seat loads them: they go with the old bodies, one-route-kit.md).
- **One finder** (`page.py`, rebuilt; `touch.py` is now only its short name): one index outside the project instead of a 2 MB page for each film; `find "plain words"` or `find a_code_name` (where it is
  made, every place that uses it). The 87 old pages (94 MB) are in `store/story/`. Gone with them: touch's own index, its "rerun these kit tests" line, freeze.py's count of old files.
- **Before and after, the same questions:** see the table. Test questions: notes/learn/kit-finder/ (words-24dec.json is new; `bench24.py` runs all three lists).

| | before | after |
|---|---|---|
| 40 code names chats really looked for: right line first | 5 | 40 |
| 40 plain questions: right file first / in the first five | 13 / 23 | 25 / 34 |
| 37 older questions (four of their answers have since left the project; no better than before): first / in three | 20 / 26 | 17 / 25 |
| 162 real past searches, against the file the chat opened next (rough: it is not always the answer): first / in five | 20 / 30 | 22 / 41 |
| one answer takes | about 4.5 s | about 0.1 s (a few seconds the first time in a chat) |
| 150 real past hand searches of the shared code, run again: characters printed | 5.76 million, 40% of the lines from finished films or unused files | 3.41 million, none |

- **Not proved:** that chats will now search less. Count it in the next audit: searches a chat (69), finder asks a chat (1), share of cost (24%).
- **Seen, not mine:** the kit test `knee_one_shape` fails on Kemi's right knee; it failed the same way before this job.
