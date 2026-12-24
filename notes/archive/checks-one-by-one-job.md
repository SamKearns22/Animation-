# Job: the remaining checks, one by one

## Sam's words
Sam, 24 Dec, word for word: "Acting and joins has started. Please go through remaining checks one by one. Old film code audit, refining and stripping
sounds great, and anything else that helps our search tool performance. Cost of picking up a chat -- what can be reasonably done about this? Sometimes
it's just better to talk to the older chat that was managing the specific problem as starting a new chat takes longer and also has a start up cost and
doesn't have as much context. Places and props -- definitely run this as well. Run all tasks simultaneously on Opus Extra."

## What is asked
Every check still in the project gets its own verdict, one by one: keep, mend, or take out. Sam's test (24 Dec): "take out every single check that either is invalid, is
not functional, has not caught anything for the last 10 films. Strip everything away that doesn't serve a direct, consistent, and useful purpose."

## Start from
- `notes/archive/check-audit-24-dec.md` (what each group caught, what went this morning, what is left) and `notes/checks/audit.tsv` (every check, made fresh today).
  `python3 notes/checks/callers.py` lists, for each, who calls it; a check only its own test or nobody calls is dead.
- Not yet judged: about 130 check functions inside the drawing kits and finished films' code; the cast sheet's build and front/three-quarter match; the fresh-eye critique
  (no catch record: count from the ledger's round files and the notes' "critique saw it too" column, then say what it costs a film); the kit list, kit reuse, notes and
  catalogue lines at the handover; the cost guards (limits, model guard, chain guard, search reminder, note-step counter), each on what it saved against what it interrupts.
- Four kept only because Sam asked for each this month: swears, a note's own detector (fixcheck), flat 2D, the paper look. Give him their figures; do not take them out unasked.

## Watch for
- A function named like a check may be part of the drawing (it nudges an arm, picks a side): read who uses its answer before judging it. The parts files share names
  (`source/parts.py`), so a plain search can miss a caller.
- After a batch, load the films and kits that use the file, draw one picture and look at it.
- The open real fault: Kemi's knee kinks when she sits with crossed legs (kit test knee_one_shape, since 20 Dec). Mend the drawing if it is small; otherwise price it.
- Rules that name a check now gone: list them for the acting chat (it owns what a chat reads at the start) and mend those in the other guides.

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
- **Your list opens a job** (Sam's Y, 24 Dec): write every rule that no tool keeps unasked, or whose tool says nothing when it can't, to `notes/rules-nothing-keeps.md` (the rule in a line, Sam's words
  and dates, which films he had to repeat it in, the tool nearest to it, what stands in the way). Send Sam the short version. Then open the job in `notes/archive/rules-into-tools-job.md` as it says.
- End: this page's "Where things stand" filled in, the main line pushed, the job's line in `notes/next-jobs.md` closed, one message to Sam.

## Where things stand
- **DONE 24 Dec** (session_01J1JB7VuWRg2XmGJ9meT3wh). One verdict on every check: `notes/checks/verdicts.md`. Rules no tool keeps: `notes/rules-nothing-keeps.md`.
- Out (in git at 49bdd4c): the body check (not run on any film since 26 Nov), the unread text-box record, 11 check tools and about 30 check functions; about 4,000 lines. A short render and
  four stills before and after: the same dot for dot (the one still that differs is the acting chat's eye work, shown by drawing the merged code without this job's edits).
- **Not cut, judged out:** the checks inside the old kit's own files (`verdicts.md`, "Judged OUT, still in the files"). Nothing runs them on a new film.
- **Sam, 24 Dec: "1. Y, unless it can be made to work properly. 2. Choose whichever is cheaper ... 3. Y".** All three done: pop finder off every video, the model guard off (rendering stays
  in the chat that has the film open), the note-step warnings out. The four he asked for by name stay; their counts are in `verdicts.md`.
- Guides still naming a removed check: `guides/pose-gallery.md`, `guides/figure-rig.md`, `guides/critique-checklist.md` ("Tool:" words), `guides/rule-history.md`: for the guides job.
- `notes/checks/callers.py` misses files kept in parts (`source/parts.py`): do not judge a check dead by it alone.
