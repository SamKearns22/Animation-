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


