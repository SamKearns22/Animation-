# Full audit, 22 Dec 2026 (Sam's ask: "a full audit of our Satire film project, its kits, tools, and processes"; then "All our used tools please")

**A report only: nothing was changed. Nothing below is agreed until Sam answers the questions.** Sam's plain-words copy
(every tool, one line each): https://claude.ai/artifact/8Xhx7jMqKchGX7xdxDioYb . This file is the technical side for the
chat that does the work. Costs are % of one account's week, +-20% (502 of 715 ledger rows are estimates).

**Scope (Sam, 22 Dec): "Rewrite the plan to improve all future films we make in this style, not ones that already exist. Then
comprehensively list the improvements you'd make to every last process, tool and kit."** Finished films are never redrawn, re-edited or used
as a test. The plan, with 199 numbered improvements (Sam may drop any by number):
https://claude.ai/artifact/15NXUFCq3NCfiRsRZjTJ9i . The first link above is now only the evidence.

## Sam's answers (22 Dec)
Y: the six steps in order; fingers in new films; the old bodies out of the kit once the new one is passed; one-page rules, Lost and Added first.
N: any Fable test ("we must use Opus to improve our tools"). Kept of seven new ideas: 200 verdict book, 201 test scene, 202 stretched drawings,
203 building side by side. Steps 1 to 4 are being built as a trial first: notes/archive/building-blocks.md. Steps 5 and 6 wait for Sam's decision on the results.

## Evidence, by change
### 1 Seeing (source/sheet.py, look.py, seeing.py, .claude/hooks/limits.py)
- Blind test A, coplifting-animatic1.mp4: 30 of 69 s watched as 256 px tiles, 3 a second, before reading Sam's notes (chat
  1u9a4psz, 8 Dec). 5 of his notes were visible there; caught 1, partly (the stiff arms). Same clip cropped to each person
  at 300-360 px: 3 of the other 4 plain to see (24-27 s the employee's arms; 48.6-50.3 s the manager's features slide while hair and
  ears stay; 28.3-30 s Officer 2 looks at Officer 1's head). Not blind the second time.
- Blind test B, drafts/huang-derful-animatic1.mp4: one whole-film sheet (2 a second) and one sheet of person crops, before
  reading the notes. Caught 3 of 7 later mistakes (notes 49, 53, 61); missed 55, 57, 58, 62.
- notes/seeing-test (26-27 Nov, 14 key notes): plain frames and the four views 1-3; `seeing.py watch` 6, with 17 false alarms.
  Approved 27 Nov; notes/seeing/ holds a record for ONE film since (vetoed).
- limits.py refuses a second picture within 3 steps. Looking is 4.5% of spend since 3 Dec.
- To build: person boxes from the engine (views.person's own record, critique.people_boxes) -> sheets per person per beat; and
  the same person or prop from every shot side by side (would have shown notes 57 and 58).
### 2 Body (views.py VIEWS, body.py, limbs.py, figure.py; solid_seat, sitting*, lying*, leanout, stepup, bench_*, model_body)
- 5 fixed turns; no chest or pelvis turn anywhere in the kit. Seven separate body routes.
- Method that worked: notes/learn/horse-gallop (reference, two blocks on a bending back, planted feet, legs solved, one ink line).
- Ruled out already: model-body-all (25 Nov, Sam: "The 3D looks much worse"). Keep the house drawing; change the skeleton only.
- **It now exists:** source/dancer.py (+ dancer_raster.c) on claude/birthday2-chat1, saved 22 Dec 23:25: chest and hips blocks, planted
  feet, one depth buffer, one ink line, fingers, strands. Seen: references/birthday2/six-moves-beside-real.jpg, all six moves read.
  At 23:30 it had four people in suits, mostly front on; no walk, no sitting, no other clothes. That chat owns it: do not build a second.
- Next for new films: builds, any turn, walk, sit, lie, lean, clothes, the paper look; proved on an invented man and woman.
### 3 Faces (likeness.py MEASURES, facepick.py, facehouse*.py, faces.py, nametest.py)
- 16 measures; facepick.verdict() judges the drawing by the same 16 it was tuned on, so a pass proves nothing. Dumbsday: passed
  8 of 9, Sam failed 7. The raw picks beside the photos (11 looked at) lose hair colour, fringe and sex; the likeness on
  the cast sheets comes from hair, beard and glasses.
- Try: four recognisable things in words; trace hair, jaw, eyes, nose and mouth from the best photo; exaggerate those four; own
  resting expression; beside the photo at phone size until right; nametest with six photos for lesser-known people. UNTESTED.
### 4 Front door and engine (film_engine.py, satire_template.py, places.py, people.py, acting.py)
- Average chat since 3 Dec: 115 steps, 66 searches, 13 looks. Searching shared code 22%, start-up reading 14%.
- Not on film_engine: vetoed, dwp_screen, huangderful, disgraced, commons. Film-only code 1,000-3,800 lines each.
- 425 files, 228,621 lines; 148 film files, 20 test files, about 257 shared, of which 64 (24,000 lines) hardly used.
### 5 Rules
- About 54,000 words in the main guides. Still contradicting: preflight.md Stage 3 and satire.md (a render lock) against rule 93
  (checks advise); methods.md (three hair versions) against 19 Dec (one head); best-practice (sign-off) against 18 Dec; preflight and
  figure-rig (contact sheets) against 7 Dec.
### Checks and tests
- Birthday: 33 lines printed, 10 real faults on a careful look, about 1 line near any of them. 534 timed tests, about 121 machine
  minutes; the slowest 20 take 55%.
### Cost records
- costwatch prices are old (Opus output 25, now 20; re-read 0.18, now 0.20; Sonnet input 3 and output 15, now 2 and 10). The size of a
  week rests on one meter reading (19 Nov). 72% of spend since 3 Dec is filed as stage "auto".
### A start-up fault seen in this chat
- branches.fetch (all branches, 60 s limit) was cut off at 23:05 and left .git/shallow.lock, so every later fetch failed with
  "Another git process seems to be running". toolhealth.py clears such a lock after 10 minutes; nothing else does. Fix: fetch only the
  main line and the branch the handover names, and clear a lock left by our own stopped fetch.

## Order of work (likely cost, % of a week)
1 three looks 1-2 | 2 the bending body for everyone 4-6 | 3 traced faces, two new people 2-3 | 4 library of moves 4-6 | 5 front door and one
engine 5-6 | 6 one-page rules, fewer checks 3-5. A topical film never waits: it uses what is ready.

## Where each numbered improvement lives (plan number: code)
- 1-12 seeing: sheet, seeing (watch), NEW same-thing sheet, NEW sound strip, look, phonelook, compare, seeing (retire 4 views), hooks/limits,
  critique + critbench, castjudge, nametest
- 13-29 faces: wikifetch, whophotos, likeness, facepick, facehouse*, people_parts, turnhead + people_turned, turnhead (tip), eyekit + eyesread,
  glasses in facehouse, beardkit, agelines, mouths + faces, people_famous, disguise + patriots5_cast, lying_flat, casting rule in methods.md
- 30-34 hair: hair3d, hairfit, bob3d + hair3d long and tied, hairpractice, people.crowd_person
- 35-51 bodies: body + views* + limbs + figure -> dancer; bodyshape; people WOMAN_*; hands3d; solid_seat + sitting*; lying*; leanout,
  stepup; patriots5_tower; truesize; posegallery; model_body, mhuman, rig; people_before
- 52-59 clothes: people (real suit), people_work, gown + cloth, NEW coats and skirts, people_heroes, people_hats + santa_hat, collars, garmentcheck
- 60-80 movement: methods, moveplan, moves (gaits, front_run), actingset, moves.word_beat, dance_moves, NEW falls, pounce + attack, touching,
  coplifting_grab, grips + held3d, vetoed props, moveplan.rest_on, crowdpath, unison, listening, filmkit.shifts, figure.anticipate, DRAW_FPS
- 81-89: mounts + learn/horse-gallop, wolf, whale + dwp_screen, gta_cars, walking_boat + coaster, fxsprites + flashes, props
- 90-101 places: places*, commons_set, plan, sizes, benchmark, propsheet, lightcheck, sets
- 102-107 framing: staging, focus, autolook, camfeel, appsafe, cover + world
- 108-118 planning: beat-sheet-template, handover log, planning, ledger estimate, methods, rough, staging, NEW moving board, best-practice 1.4
- 119-132 acting and sound: actingset, acting, NEW blind reading, movesize, headlife, audiokit, voices + takes, words, mouths, musiccheck,
  mossad_audio, subtitles, swearcheck
- 133-150 engine: satire_template, film_engine, house_look + paperlook, houseline + ink, framestore, splice, hook_text (the words are Sam's), finish,
  freeze + frozen, people_before, catalogue, page + touch + fn
- 151-167 checks: preflight, ready, humancheck, handcheck + posecheck, clipcheck, popcheck, blankcheck, permanence, movesize, readtime, unison,
  levelcheck + lightcheck, fixcheck, waivers, kittests*, kitstamps, checkaudit
- 168-180 process: round, fix-pack.md, handover, hooks/chainguard, branches + hooks/setup.sh, ledger auto, propose, override, next-jobs.md
- 181-195: CLAUDE.md, film-quality-rules, job-packs, satire + preflight + figure-rig (contradictions above), hooks/costwatch, ledger, hooks,
  toolhealth, modelguard (194 is now "Opus only"), git history and animations/
- 200-203: source/blocks_look.py (trial), the test scene (trial), blocks_moves smears (trial), three jobs in notes/archive/building-blocks.md
- 196-199: story/metrics.md

## Leave alone
Message saver, finish.py, captions, words.py timing, paper look, drawing speed, kit list search, hair3d, propsheet, places, room plan,
chat-size limits.
