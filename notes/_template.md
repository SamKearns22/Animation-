# Notes for FILM (one file, numbered; mark each done as it is fixed)


## Where things stand (the ONE handover, 15 lines at most: overwrite it at every stage switch; move the old one to notes/archive/FILM-handovers.md)
- **Rules that bite next:** (3, by number from guides/film-quality-rules.md)
- **Done:**
- **Spent against the estimate (rules 24 and 44):** (each build: estimated / spent; name any running over)
- **Next:** (stage, model, and what Sam types in the new chat)
- **Needs Sam:** (numbered, my pick first; or "nothing")
- **Read:** (which sections of which guide; nothing else)
- **Lost / Added:** (what fixes took away, what I added)
- **Open rule requests:** (CLAUDE.md, "Rules are permanent"; or "none")
- **For Claude:** (code names, files, commands; the film's `MAP` is in its first lines: rule 61)

## Plan extras (rules 24-26, 54, 55): ambition estimate as a table, one row per new build and risky move, each with
its own share of a week and, for anything split into parts, how its ending looks and which parts the camera sees
break; eyelines and holds per shot; every sound effect (what, when, needed by); bleeped words (said, or a gap left?)

Every person, set, prop, pose and move in the brief gets a row: KNOWN (its kit-catalogue line, pose-gallery row or
"Passed the critique" row: almost free) or NEW (priced; drawn alone and critiqued before the cast sheet, rule 89).
A prop's cell starts "NEW prop" or "KNOWN prop", one prop per row (Sam's Y, 18 Dec); once built, a NEW prop's cell
names every function that draws it: "NEW prop, drawn in MODULE.function, ..." (rule 100: its sheet beside a photo).
EVERY prop the film draws gets a row, reused ones too (Sam's Y, 18 Dec, Vetoed note 10: the reused pistol drawn 1.8x),
and its "real size; drawn at" cell: the real-size kind (source/sizes.py SIZES; look it up and add it if missing) and the
size it is drawn at, as the code setting that sizes it (MODULE.NAME['key']) or "1x"; "-" on rows that are not props.
Another size than life needs Sam's own words in the cell (Sam: "..."); a KNOWN prop at another size gets the sheet and
look of a new one (propsheet.py status FILM).

First line: how much of the total is unmeasured. Each cost is the nearest measured past cost in `notes/ledger/`
(name the film and row), or 'unmeasured'; no padding, no multipliers. Each row names its stage (cast, sets, board, moves,
animatic1, round, final; board: the shot board of rule 11, ended by `rough.py sent FILM OUT.jpg --delivered --board`; one 'round' row per notes round, priced from past films' real rounds); the stage totals go
into `ledger.py estimate FILM PCT --stages "cast 2, sets 2.5, ..."` and each stage's end runs `ledger.py stage FILM NAME`.

| thing, build or risky move | KNOWN (where) or NEW | real size; drawn at (props) | why (3D? parts the camera sees) | stage | estimate (% of a week) | measured from | spent |
|---|---|---|---|---|---|---|---|
|   |   |   |   |   |   |   |   |

## The world (rule 1): the film's `PLAN` in metres (`python3 source/plan.py FILM sketch OUT.jpg`); places
benchmarked against references in `BENCHMARK` (rule 3, `python3 source/benchmark.py FILM OUT.jpg`)

Rehearsal clips sent: (rule 8: the 3-4 riskiest moves as 2-3 s clips, before building the rest; the date and file,
or "none: why". Pre-flight warns until this line is filled)

Shot board sent: (rule 11: every shot on one board before any move is written: `rough.py board FILM OUT.jpg`, send
it, then `rough.py sent FILM OUT.jpg --delivered --board`, which records it. Pre-flight refuses to run until the record
holds every shot, each with someone in SHOT_CAST, sent before the first move; and while any "done?" box below is blank:
rule 14)

## The brief as a checklist (CLAUDE.md, 18 Oct): every detail of Sam's brief and notes, ticked before the first animatic
| # | from the brief or a note (copied word for word: wording, asterisk and bleep counts, positions, colours, props) | done? |
|---|------|------|
| 1 |      |      |

## References as checklists (guides/satire.md): what each photo shows, and whether ours matches (compare.py sheet)
| reference | what it shows (count, colours, positions, facing, brands, proportions) | ours matches? |
|---|------|------|
|   |      |      |

## Exceptions (rule 13): anyone or anything left out of a check, one row each (a pattern like Journalist* is fine); pre-flight refuses a film setting's exception (HANDS_OK, LINE_OK, any *_OK, ALLOWED_POPS) with no row here; a code comment is never a reason. check: the setting's name, or 'house look', 'lap', 'drawing checks', 'camera feel' (who: the shot)
| check | who | why | looked at full size (sheet, panel) |
|---|---|---|---|

## Notes
Send all notes in ONE message, each with the shot and the time, e.g. "shot 2, 10.3 s, left: the man never looks at the zombie".
Every chat on this film (side chats too: practice, final, a garment) writes each of Sam's notes as a ROW here, with
"should have caught" and "given before" (new kind / seen before / choice) filled; `handover.py end` stops until it has
(Vetoed lessons fix 4, Sam's Y 18 Dec).

Kind first (Sam, 3 Dec): every note is an ARTISTIC CHOICE (taste and direction: Sam's instructions change, or he
only knew what he wanted once he saw it) or a MISTAKE (what was described did not come out right: drawing, body,
movement, acting, anything not matching the screenplay). A choice is made as asked, its status starts "choice:" and
its "should have caught" is "choice": it is never fed back as a problem (no check, no tool, no lesson). Only a
mistake gets the steps below. Not sure which? Ask Sam, as a numbered question, before treating it as a mistake.
Status: one line of what was done (no "Was:"; git keeps the history), "new kind" or "seen before" (a "seen
before" note means a check is missing: add it), and the note's line in `guides/critique-checklist.md` (rule 30):
a new line's id, or an old one and why it missed (line unclear, sheet didn't show it, no critique).
"Should have caught": the check that should have caught the note before Sam saw it (its name as pre-flight prints
it, e.g. AUDIT, SHOT CAST, caption), or "none" when no check could; the handover check refuses a blank one
(check-catches change 2, Sam's Y 20 Nov), so misses are counted without guessing.
"Critique saw it?": yes if the fresh-eye critique of that round had already flagged it, no if it looked and missed
it, "no critique" if none ran (Sam's Y, 26 Nov): after a few films it shows whether the critique sees what Sam sees;
the handover check refuses a blank one.

| # | shot | time | note | line | should have caught | critique saw it? | status |
|---|------|------|------|------|--------------------|------------------|--------|
| 1 |      |      |      |      |                    |                  | open   |

Decisions made (kept so a long session or a new session never has to rediscover them):
- 
