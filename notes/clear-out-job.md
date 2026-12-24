# Job: clear out what the project no longer uses (Sam's "YY", 24 Dec)

## Sam's words
24 Dec, asked "1. Shall I move the finished jobs' notes into the archive, after opening each one? 2. Shall I go through the 41 unused code files, delete the dead ones and send you a list of what went?": "YY".
Then: "Any other waste information slowing down or confusing the project?" Same day, earlier: "Strip everything away that doesn't serve a direct, consistent, and useful purpose."

## What he said yes to
1. **Notes.** 67 pages stand in `notes/` (156,000 words). A word search says about 26 are finished or posted: coplifting, disgraced, halo-no-no, huangderful, r7, dumbsday-lessons, cost-spike-fix, tool-audit-list, morning-report, one-route-kit, pause-cost-job,
   places-props-job, bare-seated-body-job, old-code-search-job, check-audit-24-dec, checks-one-by-one-job, rules-into-tools-job, vetoed-lessons-job, crowd-pool, pose-test, bob-3d-job and more. **Open each before it moves.** Still live, stay: patriot-christmas, body-kit, commons,
   body-kit-commons, clipping-job, cost-cutting-job, blocks-seeing, blocks-faces (how to draw a new face), known-fixes, next-jobs, `_template`, rules-nothing-keeps, anything a guide, a tool or next-jobs names. Move with `git mv` to `notes/archive/`; an open line or a debt goes to
   next-jobs.md first; then mend every pointer (`grep -rn "notes/NAME" CLAUDE.md guides notes source .claude`). Handover pages of finished films go with them.
2. **`story/status.md` is wrong and is what a chat reads for "where are we":** it still has Coplifting waiting for animatic 6, Vetoed's tie, Disgraced being planned and Huang-derful's final to come, all posted or closed. Rewrite it from next-jobs.md, each film's notes and `source/data/freeze/films.json`: live films and jobs only, 3 lines each.
3. **Code.** 41 files in `source/` that nothing loads (about 14,500 lines): `python3 source/projectmap.py` counts them; its `loads` and `groups` name them. For each: does a guide, a note still live, a hook or a tool run it by hand? What a guide or the catalogue names stays. The rest go in one commit, listed in this page with one plain line each,
   and Sam gets the list ("Lost:"). The House of Commons and Patriot Christmas files stay. Not sure: it stays, and goes to him as a Y/N.
4. **Small leftovers:** `# BUILT-IN` tags naming tests that are gone (`python3 source/builtin.py check`); the film's start running the old face tool (`kitfilm.py` lookups); the `QUESTION FOR SAM` line that offers room tone, which he ended on 10 Dec. Comments in `moves.py`, `views.py`, `posegallery.py`, `dumbsday_v2.py` naming guide
   pages that are gone: only if that file is being changed anyway (a changed drawing file makes kept pictures be drawn again).

## Not yet his yes (asked 24 Dec by the trim chat; his answers come to that chat, which writes them here)
- The cost warning's own words (`notes/patches/pause-cost-hooks.patch`). The app refused it twice; do not touch `.claude/hooks` without his Y in your own chat.
- 839 branches online; the start's scan of them ran out of its 90 seconds on 24 Dec.
- Old pictures and clips: `notes/learn` 503 MB, `notes/faces-work` 41 MB, `notes/blocks` 34 MB; folders from before the TikTok films (`concepts`, `concept-art`, `teaser`, `lookbook`, `refs`, `music`, `sounds`, `reserve`, `review`, `out`: about 85 MB). List them for him, what each is and what still uses it; delete nothing.

## Bounds
- Nothing leaves without being looked at. Everything stays in git's history: name the commit before the clear-out here. Sam's own words are never dropped. No finished film's saved copy, no approved face, no reference photo, no recording goes.
- After the code goes: `python3 source/film_plan.py faults engine-proof`, one still of it, `python3 source/kittests.py`, and `page.py find` still answer.
- No new check or rule. No film work. Make slow steps short.

## Where things stand
- **Next:** Opus, high: items 1 to 4.
- **Read:** this page; `notes/trim-guides-job.md` ("Left for others").
- **Needs Sam:** nothing to start.
