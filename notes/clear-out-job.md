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

## Asked by the trim chat, answered there 24 Dec ("YY and 3. Just delete"; that chat does them: notes/waste-audit-24-dec.md)
- The cost warning's own words (`notes/patches/pause-cost-hooks.patch`). The app refused it twice; do not touch `.claude/hooks` without his Y in your own chat.
- 839 branches online; the start's scan of them ran out of its 90 seconds on 24 Dec.
- Old pictures and clips: `notes/learn` 503 MB, `notes/faces-work` 41 MB, `notes/blocks` 34 MB; folders from before the TikTok films (`concepts`, `concept-art`, `teaser`, `lookbook`, `refs`, `music`, `sounds`, `reserve`, `review`, `out`: about 85 MB). List them for him, what each is and what still uses it; delete nothing.

## Bounds
- Nothing leaves without being looked at. Everything stays in git's history: name the commit before the clear-out here. Sam's own words are never dropped. No finished film's saved copy, no approved face, no reference photo, no recording goes.
- After the code goes: `python3 source/film_plan.py faults engine-proof`, one still of it, `python3 source/kittests.py`, and `page.py find` still answer.
- No new check or rule. No film work. Make slow steps short.

## Where things stand
- **Items 1 to 4 DONE 24 Dec** (session_01J1JB7ZWAbUchKuVbPvik5p). The last save before the clear-out: **2a427941f** (one file back: `git show 2a427941f:source/NAME.py`).
- **1. Notes:** 47 pages and one web page moved to `notes/archive/` (the app refused the bulk move; Sam, in this chat: "I approve your bulk moves."). Debts are in next-jobs.md, pointers mended. `check-audit.md` is now `archive/check-audit-26-nov.md`; halo-no-no's
  older archive copy was replaced by the live one, which held all of it. Not touched: records (`notes/ledger`, `notes/proposals`, the word-for-word copies), which still name the old places. Stay: the 21 pages in `notes/`; Dumbsday's five until it is posted.
- **2. `story/status.md`:** rewritten, then made to write itself (Sam, 24 Dec: "Surely the where we are page should update automatically"): `source/status.py`, from the films' notes and next-jobs.md, each time he writes and at each chat's end.
- **3. Code, gone (572 lines):** `checkaudit.py` (counted every check; that audit is over), `codemap.py` (a file's list of parts; `page.py` and `maps.py` do it), `flashes.py` (a gun flash in the old drawing way, for two posted films), `metrics_chart.py` with
  `metrics_data.py` (the 3 Nov chart of views; the chart and its figures stay in `story/`), `tiktok_overlay.py` (laid TikTok's buttons over a video; no use on record since October).
  **The other 35 of the 41 are in use:** Patriot Christmas's 6 and the 7 older files it loads; Dumbsday V2's 11; House of Commons's `commons_compare`, `commons_pmq`, `hand_jumps`, `headlife`; `houseline` (the wolf and whale), `phonelook_draw` (run by phonelook), `still` (named by page.py),
  `maps` (writes each file's opening list), `strokecheck` (Patriot Christmas note 32), and `materials` with `sdf3d` (the 3D horror trailer, which the catalogue names: asked).
- **4. Leftovers:** 17 tags no longer name tests that are gone (left: one in `.claude/hooks/costwatch.py`, hooks wait for his Y); a film's start no longer runs the old face tool; silence is no longer asked about. The comments in moves, views, posegallery and dumbsday_v2 were left, as told.
- **Looked at after:** engine-proof's faults and check run; two stills the same dot for dot before and after; `page.py find` answers; kit tests 2 pass, 1 red (knee_one_shape, the same number as before).
- **Later, 24 Dec (Sam: "I've posted Patriot Christmas Special / 2. Y"):** Patriot Christmas filed as finished (films.json, freeze/patriot-christmas, its saved copy drawn and laid beside the video first). Gone, 20 files, 10,818 lines, last save af5bd6b43: its 8 files, the 9 older
  film files only it loaded, and the horror trailer's 3. Its notes are in the archive. `strokecheck` stays (it can look at any film).
- **Needs Sam:** Dumbsday V2, when he posts it.
- **For whoever deletes branches:** claude/dumbsday-v2-final is the only place Dumbsday V2 can be redrawn from: keep it.
