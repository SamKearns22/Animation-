# Right first time, step 0 and step 1: finished sections (moved from notes/proposals/right-first-time-step0.md)

## (d) done (3 Dec)
- Retired 19: the film-only audits of ten posted films (Ad-Vanced Notice, Islamocommunism, Midterminal, The Patriots 3,
  Poker-mon, Bingo Bingo, Prepper Minister, Protest Tiers, Terfwarts, Traitors), Blessed's own audit and its four
  extra checks (hands touching, furniture, eyes, mouths), Power Crime Action's placard check, the kitchen scene's two
  people checks, the spare shirt-pattern copy in ink.py. Each film's own `check` command still runs its other checks.
- Found while removing (honest correction): Blessed's gates_wide, gates_at, gates_close, gates2_head and blessed_sets.gates
  are drawing pieces (Brand at the prison gates), caught by the name pattern ("gate"); they stay, and go off the list
  with the 8 other non-checks: checkaudit.NOT_CHECKS (13). The check table is rebuilt: 285 rows.
- Kit test move_to_shared_catches_film_fixes replays the three retired Blessed lines as written (RETIRED).
- Kit tests reaching the changed files: run in this chat (results below once read).

## State (3 Dec, this chat)
- Message to Sam sent (counts, order of work, questions 1-3: remove group 1, remove group 2 and take the 8 non-checks
  off the list, start step 1 with joins). (d) waits for his Y.
- Branches the start listed, named, not merged (live chats or log files only): claude/acting-chat6,
  claude/tool-audit-chat4, claude/gifted-cray-7gnb65 (DWP'd), wizardly-fermi, optimistic-hopper, r16-floor-all/deny,
  trusting-babbage, festive-archimedes, lucid-archimedes, jolly-ramanujan, upbeat-dirac.
- Step 1, limit 1 begun (3 Dec, late): body.Pen.part() and body.Pen.ink_edge() added (used by nothing yet, so no film
  changes); kit test one_part_one_outline (old way 1221 ink dots inside the part, as one part 0, outline all round).
  Practice picture: notes/learn/one-part/bob-old-left-new-right.png (the bob's line across the top gone).
  Found after: HAIR is already on the proven method (rule 97, hair3d.py / bob3d.py, Sam 3 Dec: one solid haircut, one
  outline, "no inner lines can exist"). So for hair the fold is: move Huw-style house heads' side hair onto hair3d when
  next used, then retire facehouse_c.skin_edge_ink and its two kit tests (side_hair_one_area, side_hair_edge_inked).
  pen.part() is for CLOTHES and BODY joins on the flat people: the collar and its flap (people_parts.open_collar_three),
  the sleeve over the body and the shoulder cap (limbs._fillet, BIG_ONLY, views j['over']), the ribbed hem
  (people_famous._rib_hem), colour layers over a collar (Kemi's orange), the belly lines and grey neck box (pieces left
  from an old body).
  NEXT (01:41 chat): find where body.torso / views_d draw the torso, collar and sleeves; draw the DWP'd coach (jumper
  over blouse, open collar, far arm over the body) and Huw (open collar, jacket) through pen.part(), old and new side by
  side at phone and full size; then new films only; fold the old fixes one by one.
  (Superseded:  (people_turned / turnhead.hair: find where its
  pieces are inked), then Huw's side hair and collar flap ... (list above).)

- Kit tests reaching the removals (51 run, 3-4 Dec): 47 passed first time; check_cards_cover_every_check had a floor of
  300 checks (now > 200: retiring checks is the aim) and passes; people_from_a_description crashed only because this
  copy had no film bookmarks (freeze.fetch_tags() restores them) and passes; huw_closed_mouth_level marked out-of-date
  (red before this chat; its box must follow his mouth); turned_heads_for_anyone known (Vance, other work).
- Handover (4 Dec, 01:50 UTC). Branches named, not merged (log or settings files only, or other live chats):
  claude/tool-audit-chat4, claude/wizardly-fermi-27yl91, claude/optimistic-hopper-u0w6tg, claude/r16-floor-all,
  claude/r16-floor-deny, claude/trusting-babbage-a1n892, claude/festive-archimedes-c2uemp, claude/lucid-archimedes-z91suc,
  claude/jolly-ramanujan-2lcl2o, claude/upbeat-dirac-w16tn9.
  FREEZE old_films_reached_by_people_kit 35 (baseline 34): the same 35 films at this chat's start (572a742dc) and now
  (freeze.static_loads compared): the rise came from earlier work on the main line, not this chat.
  Cost: app 7.73 USD, process work (ledger appcost right-first-time). Next chat: Opus, high (design and build of limit 1).
- Next chat opened: session_01U3pKR1Aea5VpZZRTgmrktg (step 1, limit 1; Opus high), from the main line.

## State (4 Dec, step 1 limit 1, chat 2: the shoulder join)
- Found by looking first (the coach's close-up and Huw's single, full size): the joins left on these two were at the
  SHOULDER, not the collar. Both of the coach's upper arms had a faint grey V halfway down; Huw's far arm a pale wedge.
  Cause: the arm's join (limbs.arm) faded the arm's line AND the body's edge under it out towards the shoulder, so
  both showed half see-through and met in a V. (The DWP'd notes had seen it, chat 8: "a faint V ... look at full
  size", and left it.) Collars on both are clean now (Huw's flap fix, chat 8 of Huwbris, holds).
- Why pen.part() as written does not fit arms (decided, not guessed): an arm lying in front of the body needs its
  own line below the armpit; a part with one outside line would erase it and the arm would melt into the jumper. So
  the part rule (no line inside a part) is applied INSIDE the existing arm join instead of a new tool: limbs.ONE_LINE.
  Near the shoulder the arm and body are one part: no line of either; from the armpit (limbs.ARMPIT, a third of the
  way down the upper arm) the arm's line comes in as solid ink, thin first; a piece the shoulder's rounding cuts off
  is painted out (limbs._lone_bits). The fill's old fade is kept (a collar or lapel shows through near the shoulder).
- New films only: people.BEFORE_ONE_LINE (every film with a people file before today, DWP'd included: it is in Sam's
  review); people.load stamps 'one_line'; views_d.person and body.person switch it per person (limbs.one_line).
  Huang (a new film, cast stage) takes it. Huwbris and DWP'd frames: 0 dots different. Freeze count 35 (34 saved):
  as at this chat's start.
- Practice sheet: notes/learn/one-part/arms-join-old-left-new-right.png (coach at phone size, both shoulders close,
  Huw's far arm, three-quarter). 32 poses checked old against new (coach and Huw; front, three-quarter, side, back;
  arms at sides, across the chest, raised, forward): the V gone everywhere, no line lost below the armpit.
- Kit test shoulder_join_one_line: faded dots / lone pieces at the coach's joins, old join 2073 / 0, now 0 / 0.
- Kit tests reaching the change (107): 103 green; 4 red, each red on the clean main line too (checked there, 4 Dec)
  or only inside a long batch: huw_closed_mouth_level (marked before), disgraced_animatic3_beats and
  shoulder_cap_seen (marked out-of-date: later rounds moved the frames they replay), places_from_a_description
  (known: green alone and beside the new test, red only late in a 107-test batch).
- Folds: none retired yet. limbs.BIG_ONLY and the memory search, _neck_keep, handcheck.cap_faults guard other faults
  (the round cap across the shoulder top, a set piece drawn inside a person) and still do work; they fold only when
  the torso hands the arm its body directly (next).
- NEXT (step 1, limit 1, chat 3; Opus high): (1) the torso hands its outline to the arms through pen.part() (no
  memory search: retires limbs.BIG_ONLY, DRAW/NEXT and kittest seam_after_many_shapes if it stays green); (2) the
  collar and flap as one part (people_parts.open_collar_three: retire far_collar_flap_no_bleed if the part makes bleed
  impossible); (3) the ribbed hem (people_famous._rib_hem); each with a Lost line to Sam.

- Handover (4 Dec): branches the start listed, named, not merged (log, stamp or settings files only, or other live
  chats): claude/tool-audit-chat4, claude/wizardly-fermi-27yl91, claude/optimistic-hopper-u0w6tg, claude/r16-floor-all,
  claude/r16-floor-deny, claude/trusting-babbage-a1n892, claude/festive-archimedes-c2uemp, claude/lucid-archimedes-z91suc,
  claude/jolly-ramanujan-2lcl2o, claude/upbeat-dirac-w16tn9. FREEZE count 35 (34 saved): unchanged from this chat's
  start, not this chat. Cost: about 7.20 USD (the app gave no figure this time; the chat's own record says 6.88),
  process work (ledger appcost right-first-time). The weekly allowance showed a warning (allowed, nearing its limit).
  Next chat: Opus, high (step 1, limit 1, chat 3: the NEXT list above).




# Moved from the proposal at chat 6 handover (4 Dec)

## Counts (before the split)

| film | a | b | c | d | notes |
|---|---|---|---|---|---|
| The Patriot 5 | 26 | 9 | 14 | 4 | 53 |
| Open Wounds | 14 | 7 | 2 | 3 | 26 |
| Huwbris | 19 | 3 | 12 | 3 | 37 |
| DWP'd | 7 | 6 | 3 | 4 | 20 |
| **all four** | **66 (49%)** | **25 (18%)** | **31 (23%)** | **14 (10%)** | **136** |

Notes given twice or more: The Patriot 5 arms through the head (3 times), light from his face (3), Nick's head (2),
eyes (2); Open Wounds leg gap (2); Huwbris closed lips (repeat of Open Wounds' May), collar (2), the journalist's
face (2). All but the eyes are kind a: each first fix went into a picture, not a tool (new rule point 6).

## The checks (notes/checks/right-first-time-sort.tsv, all 317, grouped)

Sam's two questions per check: useful in the future? can it go into the Right First Time tools?

| outcome | checks | meaning |
|---|---|---|
| INTO THE TOOLS | 169 | Y and Y: its limit moves into the drawing tool (step 1); the check stays as the backup and retires after two silent films |
| KEEP | 116 | Y and N: process Sam asked for (hooks, handover, costs, proposals), the permanent process rules, the look at the finished picture, Shocking Behaviour (never posted) |
| OFF THE LIST | 8 | not checks (drawing pieces and sound tools listed by mistake); the code stays |
| REMOVE | 24 | N and N, in two groups below (waits for Sam's Y) |

Remove 1 (23): checks only for films already posted: Ad-Vanced Notice, Blessed (10), Islamocommunism, Midterminal,
The Patriots 3, Poker-mon, Bingo Bingo, Power Crime Action, Prepper Minister, Protest Tiers, Terfwarts, Traitors,
and the early kitchen practice scene (mother and daughter). Lost: if one of those posted films is ever redrawn, its
own extra checks no longer run; the shared checks still do.
Remove 2 (1): a spare copy of the shirt-pattern drawing nothing calls. Lost: nothing.

Honest reading: most of the 302 silent checks look at faults Sam's notes show do happen (66 tool-preventable notes
in four films). They go by the plan's route: once the tool holds the limit and two films pass silent, the check
retires. Removing them now, before the tool holds the limit, would lose the only guard.

## State (4 Dec, step 1 limit 1, chat 3: the body hands its outline; far shoulder; side collar; ribbed band)
- (1) The body hands its arms its own outline: limbs.hand_body(p, pts), called by each torso just BEFORE it draws
  the body (body.plain_torso, views_c.torso_view three/side/back); limbs.fresh(p) at each drawing's start
  (views_d._person, body._person_flat, lying_flat.draw). NEW FILMS ONLY (limbs.ONE_LINE): measured over the 68 kit
  tests reaching it with the old way drawn and every difference recorded: the two agree everywhere except finished
  films' own cast drawings (prepper_cast: a later big shape, 32 arms; ad_vanced_notice_cast and its lying bodies: an
  arm the memory never joined, 14). So the memory search, limbs.BIG_ONLY and DRAW/NEXT STAY for films before today
  (NOT retired; they retire with those films' live code). seam_after_many_shapes no longer exists (only a comment).
- Found by looking first, then fixed (new films; each is a mistake, not a choice):
  - Far shoulder, three-quarter: the far arm drawn behind poked a sliver past the shoulder, a doubled line 8.5 dots
    against 4.5. hand_body trims a behind-arm's dots less than 1.6 line widths outside the body and not beside a part
    that really stands out (limbs._trim_sliver; recorded in limbs.BEHIND). 15 poses checked old/new: hands untouched;
    a 3-dot tick can remain where an arm emerges past the back (not visible at phone size). Kittest
    far_shoulder_one_line_weight.
  - Open collar from the side: no own drawing, the front one was wrapped round the neck (broken white strips, one at
    the nape). people_parts.collar_side (people.NEW_ONLY); band and collar point drawn as ONE part (pen.part: the
    first real use). Kittest open_collar_from_the_side (pieces: old 3, now 1).
  - Ribbed band (item 3): from the side it stood above the curved hem with plain top below. people_famous._rib_band
    cuts it from the handed body's downward-facing edges (sides and bottom are the body's own line; only the seam and
    ribs drawn; ribs now upright). Kittest rib_band_is_the_hem (plain dots: old 2335, now 0).
- Item (2), the three-quarter collar flap as one part: looked at full size (Huw, the journalist, front and both
  three-quarters): no bleed; its inner lines are real edges (collar points over the shirt front), so pen.part does
  not fit (as the arms). far_collar_flap_no_bleed stays (guards the shared-edge drawing). Nothing changed.
- DWP'd: 20 frames, every shot, 0 dots different from the main line. Practice sheet (paper look):
  notes/learn/one-part/shoulder-collar-band-old-left-new-right.png. Kit tests: 68 reached, 62 green; reds all marked
  before (huw_closed_mouth_level, disgraced_animatic3_beats, shoulder_cap_seen); the 7 nearest re-run green after
  the switch to new films only.
- Handover (4 Dec): branches named, not merged (log, stamp or settings files only, or other live chats): as chat 2's
  list. FREEZE count 35 (34 saved): as at chat 2's start, not this chat. Cost about 8.0 USD, process work. Weekly allowance warning on: step finished, handed over.
- NEXT (chat 4; Opus high): the rest of limit 1's list (Kemi's colour layer over a collar, belly lines and grey neck
  box: pieces from an old body; seated legs views_b._r7_union; solid_seat PINHOLE; lashes 'lid'), one at a time,
  looked at first; then the ONE backup check on the cast sheet (no ink inside a part, no part colour outside).
- Next chat opened: session_01U3pKR1zcMfuTypD44q3JrY (step 1, limit 1, chat 4; Opus high), from the main line. Handover check's LEDGER line names proposal-route (a misreading of this chat's job); logged under right-first-time.

## State (4 Dec, step 1 limit 1, chat 4: prints off the collar; lashes on the lid; the rest looked at)
- Start: on the main line (copy was behind; detached to it). Branches the start listed, named, not merged (log or
  settings files only): claude/wizardly-fermi-27yl91, claude/optimistic-hopper-u0w6tg, claude/r16-floor-all,
  claude/r16-floor-deny, claude/trusting-babbage-a1n892, claude/festive-archimedes-c2uemp, claude/lucid-archimedes-z91suc,
  claude/jolly-ramanujan-2lcl2o, claude/upbeat-dirac-w16tn9.
- (1) Kemi's orange over her collar (Open Wounds cast v2, n6). Looked first (front, three-quarter, side, full size):
  clean now, but only because chat 3 of that film moved her yoke's coordinates. Tool now (new films): body.Pen.cover()
  records every shape the clothes fill AFTER the body's own cloth (the outline handed to the arms, limbs.hand_body):
  shirt, collar, lapels, neckline; a piece laid on the cloth before a print (the open collar, its turned drawings)
  joins the record (people._draw_piece); a print (people.PRINTS: workwear, flowers, palms, unicorn) is drawn on its
  own layer (people_parts.on_layer, also now the patterned blouse's) and kept off the record. By drawing order, not
  colour: Kemi's shirt is exactly her jacket's navy, so the first try (keep off the shirt's colour) wiped her whole
  print (found looking; dropped). On Kemi as a new film: the zip line no longer runs up through her collar points
  (front 177 dots, three-quarter 172); flowers (Milburn's waif) and the unicorn (GTA) 0 dots different. Kittest
  print_never_on_collar (Sam's fault rebuilt, white shirt, yoke pulled in: white dots painted over, front and
  three-quarter: old 6217 / 13302, now 0 / 0).
- (2) The Patriot 5's belly lines and grey neck box: looked (the cast at full size): both already fixed in shared
  tools on 27 Nov (the stout build; collars.stand_band, kittest collar_band_every_view). Nothing changed. Their
  cause (a film's own piece made for an old body landing on a new one) is for the ONE backup check (next).
- (3) Seated legs, views_b._r7_union: it IS the part rule already (every outline wide, then every fill: one outside
  edge). Kept as it is (redrawing it through pen.part would move finished films' dots for no visible gain).
- (4) solid_seat PINHOLE: not a join; the 3D legs' mesh leaves pinholes and it fills them. Stays.
- (5) Lashes: 'lashes: lid' (lashes on the upper lid wherever it is) is now what every new film's lashes do
  (people_parts lid_lash); the fixed-height arc and flicks stay only for films before. Looked: on Lucia (GTA) the old
  arc floats above the eye, more so on a heavy lid; new sits on it. Kittest lashes_ride_the_lid (lash ink far off a
  heavy lid: old 33, now 0). Lost (new films): the separate lash arc above the eye.
- Finished films: every person in every people file (10 files, 275 drawings, five turns) redrawn here and in a clean
  main-line copy: 0 dots different. DWP'd: 24 frames, every shot, 0 dots different.
- Kit tests reaching the change (119; 117 run, 46 min): 109 green; 8 red, all marked: huw_closed_mouth_level,
  disgraced_animatic3_beats, shoulder_cap_seen (out of date, marked before); three known (Vance's turned heads, acting,
  tool audit); far_shoulder_one_line_weight and open_collar_from_the_side red only in the batch: green alone, and red
  on the clean main line too when run after the same nine tests (an earlier test leaves state): marked known.
- Practice sheet (paper look): notes/learn/one-part/print-collar-lashes-old-left-new-right.png (Kemi's fault rebuilt,
  front and three-quarter; Lucia's heavy lids).
- FREEZE count 35 (34 saved): as at chat 2's start, not this chat (finished films 0 dots different, above). Older
  sections (step 0's done list, 3 Dec state, chat 2's state) moved to notes/archive/right-first-time-step0-notes.md.
- NEXT (chat 5; Opus high): the ONE backup check on the cast sheet (no ink inside a part, no part colour outside its
  outline; a piece made for another body), then step 1's limit 2 (arms and hands touching things).

- Next chat opened: session_01U3pKR2oMidB9eDhjXdWmKW (step 1, limit 1, chat 5; Opus high), from the main line, the Animation- project attached. Cost about 7.50 USD, process work.

## State (4 Dec, step 1 limit 1, chat 5: the ONE backup check on the cast sheet)
- Start: on the main line (copy was behind; detached to it; own branch claude/rft-step1-chat5 pushed first). Branches
  the start listed, named, not merged (log or settings files only): claude/wizardly-fermi-27yl91,
  claude/optimistic-hopper-u0w6tg, claude/r16-floor-all, claude/r16-floor-deny, claude/trusting-babbage-a1n892,
  claude/festive-archimedes-c2uemp, claude/lucid-archimedes-z91suc, claude/jolly-ramanujan-2lcl2o.
- Built (the proven method, bench_draw.ink, now for every drawing): source/owners.py, every dot knows what painted
  it (every PIL drawing call replayed on an owner map; a picture laid on another carries its map; a dot painted by
  an unrecorded laying-on (the solid haircut, the masked arm) gets one PIECE owner, named after the code). Recording
  moves 0 dots (Huang, five turns). source/onepart.py, the backup: each person in five turns, two faults:
  LINE INSIDE (a hair shape's own outline with the hair's colour both sides; thin strands and curls under 18 dots
  across are detail) and NO LINE (two outlined shapes from different parts touching with no line, or an unlined
  body shape on skin or hair; not counted: a print on cloth, a darker shade of the skin (Blair's nape crease), the
  face's own details, and any meeting on cloth as dark as the ink, where a line could not show (Huang's T-shirt)).
  Run by castsheet build and the handover's cast-sheet check, NEW FILMS ONLY (people.BEFORE_ONE_LINE not asked).
- Calibrated by looking, every cast (9 films): the new film (Huang) clean in all five turns. On the older casts
  (never asked) it marks the old pen-drawn haircuts' inner lines (the bob's top over its fall: Sam's own note) and
  Lucia's ponytail edge over her crown (posted film; new films draw hair solid, hair3d). Found and dropped on the way
  (false alarms, each looked at full size): one maker draws several real parts (two legs, two shoes, a jacket's two
  fronts), so "same maker" is not one part; a barrister's wig's rolls; prints and camouflage on cloth; Kemi's
  three-quarter neck edge (it has its line: the zoomed crop hid it; a 6-dot gap at the point, too small to see).
- Kit test one_part_backup_sees_sams_faults (Huang clean, 0 dots moved by recording; a hair piece inked all round
  inside Huang's hair caught as a line inside; white showing on Huw's neck in his open collar (Disgraced S1) caught as
  no line; Huw as drawn clean). Kit tests reaching the change: 2, both green.
- NOT SEEN (honest gap, in onepart's MAP): a piece the wrong shape but cleanly inked (the Patriot 5's grey box at the
  neck): that stays the cast sheet's look. The ten old checks are NOT retired yet: the plan retires them after two
  silent films with this backup in place.
- Finished films and DWP'd: no drawing code changed (new files, a test, and the two check calls only): 0 dots moved.
- Picture: notes/learn/one-part/backup-check-what-it-catches.png (paper look; pink rings: what it catches).
- NEXT (chat 6; Opus high): step 1's limit 2, arms and hands touching things (10 mistakes: P5 7, Open Wounds 2, DWP'd
  1: arms through heads, reach by contact, hands on bars, hands rest on arms, mirrored arms, which side of a body,
  paper in the hand). First find the ten notes (notes/archive/patriots5-notes.md has several numbered tables: e.g.
  its row 17 "make contact with the middle of the window", posed by joint angles; brexit-is-done-notes.md; dwpd-notes.md
  "paper pass"), then write "how it folds into what we have" like limit 1's section (the tools today: grips.py,
  handcheck, the reach code), then build one at a time, looked at first. owners.py may help: it can say which piece
  (an arm) lies over a head.

- FREEZE count 35 (34 saved): as at chat 2's start, not this chat (no drawing code changed here).
- Next chat opened: session_01U3pKQyfR91uvioc57zLjHf (step 1, limit 2, chat 6; Opus high), from the main line. Cost about 9.0 USD, process work.

