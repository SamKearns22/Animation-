# Dumbsday lessons: what to change in the tools (20 Dec, process job; Sam's question of 20 Dec)

Sam asked for the most powerful improvements from Dumbsday, each checked by independent rounds until certain.
Method: Sam's own words for the film (notes/ledger/sam/, 18-19 Dec, and the animatic-5 batch in
notes/archive/dumbsday-handovers.md), the cost ledgers, and the code. Five draft points went to two fresh reviewers
(round 1, told to disprove them), were corrected, and went to a third (round 2). Only what survived both is here.

Why fewer notes is the whole game on cost: across the 17 ledgers with 10+ chats, a chat costs 1.15-2.43% of a week
(Dumbsday 1.97; 24 chats, 47.3% against a 15% aim). Every round of notes is several chats.

## Suggested (survived both rounds)
1. **The end-of-chat checks cannot see Sam's messages.** handover.py turns() drops every message carrying an origin
   kind; the app stamps Sam's typed messages origin "human" (the message saver got this fix on 17 Nov, turns() did
   not). Proved on this chat's own record: 0 of Sam's messages read. So the notes-table gate, the ledger's note count
   and its repeat finder get nothing: notes counted per film fall from DWP'd 5 to Huang-derful 0, Coplifting 1,
   Vetoed 0, Dumbsday 0, and repeats went unflagged (Thor's cape twice; line-up too distant three times, after three
   times in Vetoed; beard at the chin twice; brows "seen before"). Fix: turns() uses the saver's TYPED/ROBOT test and
   also drops parent-chat seeds (SEED/CHAIN_RE; a seed is saved as Sam's in nxtzghzw.md); kittest on a record shaped
   like this one. Round 2: the "every ask carried" check is not a STOP, so this does not stall handovers.
2. **One kit route (Sam's own 20 Nov plan, notes/archive/one-route-kit.md: freeze old films, then one clean kit).** 11 live
   old-film lists (people.py 10, hair3d.py 1) plus acting.FILMS_BEFORE_SET, and new-film flags that default OFF
   (people.new_film_flags), so anyone not loaded through people.load falls back to old drawing. Dumbsday: bald crowns
   on nods for Reed, Steve and Thor (people.py, BEFORE_TIP3D comment); the new hair needed Sam to ask. Every posted
   film named is redrawn from its saved copy (proved: freeze.py recut vetoed drew from its saved copy). Kittest
   old_sides_only_for_finished_films is red today, waived to 25 Dec. Fix: delete the lists and the flag-off branches;
   extend that kittest to every list, never waived; move the "kit redraws Milburn as posted" test to freeze recut;
   re-baseline kit tests that load old films live ('huang', 'open-wounds', 'facetool' have no saved copy: test casts).
3. **House decisions as defaults, not things to remember.** The template still turns a title card on
   (satire_template.py:71) though "no title" has been the rule since 15 Oct; 9 films switched it off by hand and
   Dumbsday got one. finish.py adds the sign-off unless told not to, and the rulebook (film-quality-rules.md ~161)
   still says every video ends with it. Fix: template TITLE = (); finish.py no sign-off unless asked; rulebook line
   corrected; kittests finish_delivers_at_one_point_one and follow_line_on_signoff updated.
4. **Listening carried out by the kit from the word timings.** Sam picked "glances at whoever speaks" (Q4, 18 Dec), yet
   heads turned in perfect sync and Yelena didn't look at who spoke. Both fixes went into Dumbsday's own files only
   (312fbdc64, b22d305b8). Fix: the kit turns each listener to the speaker on the word timings, each with their own
   delay and a small sway, carrying out the crowd-variety pick Sam makes (rule 94); a film's own keys still win;
   unison.py (crowds only today) also checks named groups.
5. **Every person in a new film gets a build.** Heroes had only height and sex until Sam saw the coaster (19 Dec); a
   missing build word silently gives the default shape (bodyshape.py:118). castsheet.build_faults exists but no gate
   calls it (rule-history says the end check does: stale). Fix: the cast step's readiness card (ready.card, the film
   being made only, so no exemption list) lists any person with no build word.

## Not suggested (not certain)
- is_note's keyword list passes about 1-4 of ~30 Dumbsday notes; "every message needs a row" would add 20-50 stops per
  notes chat. Needs its own design once 1 is in.
- Likeness gate: it passed 8 of 9 heads Sam failed 7 of; no measure that agrees with Sam is proven to exist yet.
- Framing size: "too distant" came back three times, but Sam said N to the size tool on 18 Dec (vetoed-lessons-job 7).
- The animatic-5 batch (~20 notes) is missing from the saved message log; cause not found.

## Sam's question (20 Dec, word for word; chat 3 asks it again)
"Based on our production of Domesday, please suggest the most effective and powerful improvements to our tools and
processes in order to increase the quality, speed, and cost effectiveness of our productions. Please look for elegant
and intelligent answers, and the best way to improve is to produce more intelligent tools that make less mistakes.
Once you have a set of answers, run them through several rounds of independent scrutiny so that you can answer the
question, am I confident about what I'm suggesting, with 100% accuracy. Anything less than that is not worth
suggesting." Then: "Y to all. Once verified fixed and functional, run this exercise again."

## Chat 1 (20 Dec, session_01GznaAVfGVeUBeuUB21xTMm): points 1, 3, 5, 4 built and verified
Each has a kittest in source/kittests_dumbsday_lessons.py that puts the old way back and fails it.
- 1 DONE: handover.turns() reads typed messages (one shared test, handover._robot, with the saver) and drops chain
  seeds by their first paragraph (handover._seed: Sam's words above a pasted handover still count). Proof: Dumbsday's
  23 chats' saved messages in the record's shape: notes counted 0 -> 96, repeat finder 0 -> 7 hits. Kittest
  turns_reads_typed_messages. Health line: toolhealth handover_reach names any chat from 21 Dec counted 0 notes
  though its saved log holds one (on 18-20 Dec it names 30).
- 3 DONE: template TITLE = (); finish.py adds no sign-off unless --signoff (--no-signoff still accepted, does
  nothing); rulebook (TikTok line, animatic line) and job pack corrected. Kittests house_defaults_no_title_no_signoff,
  finish_delivers_at_one_point_one and follow_line_on_signoff (a plain finish takes no follow line) updated.
- 5 DONE: ready.card's first line: "cast: a build for every person" names anyone with no build word (ready.no_build).
  Proof: Dumbsday's people file of 19 Dec 20:34 (312fbdc64): all 10 named; today: none. rule-history S12 corrected
  (no gate called castsheet build; "handover end" was stale). Kittest card_names_person_with_no_build.
- 4 DONE: source/listening.py: a moves file's `listen: glance|watch|still` (Sam's rule-94 pick) and the kit turns
  each listener to whoever speaks on the take timings; up to 5 a line, a different few each line, each in their own
  slot; the head 0.7 of the way; a block's own `keys head_yaw` wins; nobody turns on their own line; no pick, no
  change. A film hands the kit look_at(shot, who, other, t) and lines (Dumbsday's added; it does not draw differently:
  no pick written). unison.named_faults (named people, not only crowds) runs in pre-flight (acting.listen_faults).
  Proof: Dumbsday 19 Dec 16:45 moves (33fffd952) shot 1: 7 pairs alike; kit on the same shot: none, listeners turn
  toward Steve, Steve stays at rest; a frame (shot 7, 48.4 s) with the kit on: Reed turns to Steve
  (notes/learn/dumbsday-lessons/listening-s7-48.4s.jpg). Found: Dumbsday's shot 10 Cyclops and Nightcrawler still
  98% alike (written in notes/dumbsday.md). Kittest listeners_turn_to_the_speaker.
- For chat 3's message to Sam: Lost: none. Added: pre-flight's UNISON line (a new fault a film must fix); the
  readiness card's cast line (advice); the sign-off only with --signoff.
- Reds seen, not this job's (each red before these changes too): routine_words, every_note_gets_a_table_row,
  walking_boat_joins, check_audit_lists_and_flags_repeats, side_brow_stops_at_the_temple;
  maps_on_big_files fixed (bodyshape.py, dumbsday_coaster.py MAPs added).

## Chat 2 (20-21 Dec, session_01GznaAUAtuahiBzfzzwHhQE): point 2, one kit route, built; kit-test re-baselines left
- DONE (code): the kit has one drawing for everyone. Gone: people.py's 10 BEFORE lists and SEAT_BODY/STAND_BODY (the
  two finished-film picks moved to people_before.py), hair3d.BEFORE_SOLID_HAIR, acting.FILMS_BEFORE_SET (uses_set is
  always True), the checks' film excuses (kitchecks.SAME_BEFORE, posecheck.BEFORE, preflight.COVER_BEFORE; cover,
  onepart and seenchecks no longer excuse BEFORE_ONE_LINE films), people.new_film_flags / NEW_FILM_KEYS and every
  flag-off branch (one_line, arm_depth, knee_cloth, real_tie, turned_r6, arm_r22, body_r1, hair_grown, tip3d,
  grin_scaled, hair_solid, seat_r7, pony_edge, _new, crowd_defaults/sex/pool) in body, limbs (the arm-join memory
  search went too), views_c, views_d, turnhead, people_parts, people_turned, people_famous, solid_seat, bodyshape,
  hair3d, facehouse_b, sitting_b, views_b, castsheet. The body step (R1 build mapping, R22 arm width) moved into
  people.person, so a person built by hand is the same as one loaded. Two opt-outs kept for checks' replays only:
  kit_face 'hair_flat' (bob3d.front_match) and sp 'seat_pre_r7' (castsheet raw, the stopgap legs).
  people_before.py stays as the finished films' own loader (their people files predate woman/man) but steers nothing.
  film_engine's cache keeps people.KIT_SWITCHES (the same 11 names Dumbsday's cache holds: no forced redraw).
- Kittest old_sides_only_for_finished_films rewritten (kittests_store.py): no BEFORE table or retired-switch read
  in any kit file (planted ones caught); on Dumbsday's own Thor, Reed, Steve (standing turned with a nod, seated) and
  a crowd, loaded as a new film / under 'milburn' / built by hand: 14 drawings alike by every route today. The old
  way (6b31c082d, kept in notes/learn/dumbsday-lessons/route-probe-before.json): under a finished name 15 of 15
  differ, by hand 14 of 15; and the old kit's new-film drawings equal today's, 14 of 14. kitmarks.NEVER_KNOWN: it
  can never be marked known.
- Proof on Dumbsday (24 frames, old code vs new, pixel for pixel): 14 identical; the 10 that differ are all Doctor
  Doom, whom Dumbsday builds in its own code: he was the lesson's fault itself (not loaded through people.load, so
  the old drawing): now shaped shoes instead of round lumps, R22 arm widths. For Sam: "Added: Doom on the newest kit".
- Found, not this job's: freeze registry names coplifting.mp4's save e9ea63a72, which is not in this copy; the
  bookmark film/coplifting is at 3afc08d1 (the grab). freeze.py check on the posted films not run yet.

## Chat 2b (20 Dec, Commons build chat 13's session, alongside the room rebuild): the kit-test reds, listed
- **Sam, 20 Dec: "Can we make it so that kit tests are done once the work is complete? And I don't think the Domesday
  work is complete yet. It really slows everything down if we run a 90-minute kit test in the middle of work."** Done:
  kittests.py refuses a run of more than 40 tests unless it names the finished work (`--work-done "Dumbsday
  lessons"`); a film's end (kitfilm lessons) and a final (kitstamps.run_stale) pass it; mid-work, run only the tests a
  change touches (`--names`, `--touching`, `--changed`). Rulebook and the tool-job pack say so. Kittest
  full_kit_run_only_when_work_done (passed). The full run this chat started was stopped at once.
- Ran only the tests point 2 could break (26, by name, 9 min): 21 red. Saved: notes/learn/dumbsday-lessons/reds-20dec-chat2b.txt.
  1. They held a removed switch (update each to its one-route promise, red proof by a saved picture or
     `_probe_at`): real_tie_shared_kit (BEFORE_REAL_TIE), knee_one_shape (BEFORE_KNEE_CLOTH),
     quiet_checks_say_could_not_test and unnamed_piece_could_not_test (BEFORE_ONE_LINE), new_film_people_all_new
     (new_film_flags: fold into old_sides_only_for_finished_films), grown_hairline_new_films_only (BEFORE_GROWN_HAIR),
     shoulder_cap_seen (limbs.BIG_ONLY), one_body_description (body_r1 None), acting_set_automatic (old films now on
     the set), shoulder_join_one_line (old join 0/0: cannot tell them apart).
  2. Already marked out of date: glasses_arms_turned, turned_hair_has_strands, nod_is_a_turn, nod_reads_on_screen,
     override_word, huw_closed_mouth_level, disgraced_animatic3_beats, turned_heads_for_anyone (stand-in head
     refused), tip_switch_off_unchanged; santa_hat_one_size needs `soundfile` (environment, not code).
  3. old_sides_only_for_finished_films (marked real): "a new film draws differently from the old kit: 11 drawings".
     Likely cause, not proved: the test compares today's new-film drawings with the old kit's forever, so any later
     kit improvement trips it (Commons chat 12 changed every pair of glasses, GLASS_EDGE). Fix the test to compare at
     the change (the probe at ONE_ROUTE_BEFORE's child), then check the 11 by eye.
  seam_after_many_shapes is not a test name (the list above named it in error).

## Chat 2c (20 Dec, session_01GznaARTmpT3gMxticFZsk2): the 21 reds fixed, by name
- Red proofs now come from the old code itself: kittests_dumbsday_lessons `_run_at` (any save, its tree made once per
  run), `old_way(key, code)` (a result, kept in notes/learn/dumbsday-lessons/old-way/results.json, worked out again
  only if the code changes) and `old_picture(...)` (a drawing the old code made, kept there as a PNG). Never a switch
  put back.
- old_sides_only_for_finished_films: compares at the change (ONE_ROUTE_AT dfb20ac4e, its probe kept in
  route-probe-at.json): a new film drew there exactly as the old kit did (14 of 14). The 11 that differ today, looked
  at side by side: all beards (Thor, Steve, a few px of Reed's moustache), from Sam's Thor-beard note (c90278e8c,
  the beard laid on the jaw): intended. new_film_people_all_new folded into it (its crowd members are in the probe).
- Switch tests, now one-route promises with the old way as red: real_tie_shared_kit (every man with a tie in every
  people file on the real tie; Brexit's Blair kept the old tie the old way), quiet_checks_say_could_not_test and
  unnamed_piece_could_not_test (no film excused; DWP'd as made is now named for its own unnamed desks: posted, kept
  by its copy), acting_set_automatic (every film on the set), one_body_description, grown_hairline_new_films_only
  (finished films' heads now differ from the pre-rollout drawing), shoulder_join_one_line (the old join: three kept
  pictures), knee_one_shape (upright: the old way's faults, today clean; crossed: the old drawing's loose mark now
  falls on Kemi, not May), tip_switch_off_unchanged (heads alike with and without the old tip switch, locked.py
  takes `tip`: holds today). **Its red proof is not found yet** (marked out of date for chat 2d): in the old code the
  switch changed none of the lock set, Brexit's May, Dumbsday's Steve, or Huang with sp['tip3d'] removed (Huang tips
  there anyway: find what asks for it, V.standing or huangderful's j['tip3d'], and take that out in the old_way code).
- **knee_one_shape stays red, marked real (a drawing job, seated legs R7):** Kemi, now on the new body, crossed knee
  over knee at -45: the line between the legs kinks where the top shin passes the under knee (the step Sam circled on
  Blair, 6 Dec). Seen at full size; small, but real. Not fixed here (a drawing change, not a test).
- kittests_turned's old/new pairs: `_draw(sp, yaw, False)` gives the old code's kept picture (glasses_arms_turned,
  turned_hair_has_strands green; the rest of that file uses it too).
- Out of date, brought up to date: shoulder_cap_seen (proven on the coach alone, large: the two-shot was reframed),
  turned_heads_for_anyone (a missing turned head is refused outright since 5 Dec; the draft's slab is a kept picture,
  measured down to the nape; Vance's pixel lock dropped: his film is posted), nod_is_a_turn (a 3D tip counts as a
  turn), nod_reads_on_screen (the head tips with a lean now, so 0.8 deg reads: the too-small lean is 0.3),
  huw_closed_mouth_level (finds the mouth; 36.9 s, as 32.4 s became a two-shot), disgraced_animatic3_beats (Sam's
  later first line and gesture), override_word (tests override.refuse: send checks only advise since rule 93).
- santa_hat_one_size: the machine lacked `soundfile`: added to .claude/hooks/setup.sh (also fixes neck_flows_into_torso,
  set_piece_parts_in_order, tipped_head_whole's environment marks).
- Found, not this job's: (1) three-quarter behind with a nod, Thor's and Steve's neck shows a flat skin-coloured block
  (already so at the change: route probe pictures 2 and 10); (2) the kit puts a three-quarter far arm behind the body
  unless the film says it reaches forward (DWP'd's coach_j does; a new film would get the shoulder cap, caught by
  handcheck): the kit could decide it from the wrist's depth itself.

## Where things stand (the ONE handover)
- **Sam, 20 Dec: "Y to all. Once verified fixed and functional, run this exercise again."** Run 2 done (chat 3, below);
  result sent to Sam with two new points (6, 7). **Sam, 21 Dec: "Y" to Q1 (build both in one tool chat).**
- **Chat 4 built points 6 and 7 (below); both kit tests green with the old way red; 18 touched tests green.**
  Next: nothing left of this job but telling Sam; the full kit run waits for the work's end (`--work-done`).
- Still open, told to Sam: 29 kit tests red and only marked out of date (chat 2d's list); knee_one_shape real (seated
  legs job); Grand Theft Autism's freeze check says LOOK; Coplifting not drawn (its save e9ea63a72 is not in this copy).
- **Read:** this file ("Chat 3" and this section); guides/job-packs.md "A tool job".

## Chat 2d (20 Dec, Sonnet): the once-only run
- 0: tip_switch_off_unchanged fixed: its Huang test drew on a 600x700 canvas and drew nothing (blank = same hash), so the
  old switch never showed. On the film's 1080x1920 canvas the old code's switch changes all 3 views; today none. Green.
- 1: kittests --stale (400 run, 42 min): 55 reds. 4 were already marked; 15 are red on 6b31c082d too (marked known,
  "other work"); **29 are green at 6b31c082d and red now = made red by the one kit route; marked out-of-date, NOT yet
  updated to old_way/old_picture** (arm_judged_against_the_head arms_one_outline_by_default back_clip
  back_head_ends_at_nape back_neck_flares balaclava_every_view body_check_headless crowd_pool disguise_worn_over
  facehouse_walliams_kit_person facehouse_whole_head fold_stub grin_small_same grin_turned_in_proportion
  head_moves_not_comic held_over_or_behind_the_head lashes_ride_the_lid long_hair_one_piece old_seated_legs_refused
  open_collar_from_the_side print_never_on_collar r22_arm_proportions rib_band_is_the_hem side_collar_on_body
  solid_room_lists_only_seen_touches standing_legs_part_in_the_kit tie_real_width turned_smile_widens wolf_house_line).
  Next job: update each as chat 2c did (old_way/old_picture), by name.
- 2: freeze check: blessed, brexit-is-done, disgraced, dwpd, milburn, patriots5, protest-tiers, huangderful, vetoed ok;
  grand-theft-autism LOOK (same-time diff 33.3, best 22.0 at 13.8 s: needs a look); coplifting NOT DRAWN (its save
  e9ea63a72 is not in this copy; no frame_image).

## Chat 3 (20 Dec, session_01GznaAUf6YYMyCGwGPDVPrZ, Opus): the exercise run again
Method as run 1: Sam's Dumbsday messages (17-20 Dec) checked against the code for notes the five built points do not
cover; each candidate proved on the film itself, then three independent reviewers (round 1: two, told to disprove;
round 2: one, fresh; round 3: one, on point 6 alone). Final text, proofs and scripts: notes/learn/dumbsday-lessons/run2/.
- **6 (survived three rounds, last round's two details written in): the Hook Text check passed Dumbsday's Hook Text over
  the heroes.** The template's `KEEP_CLEAR = []` is "a list", so hookcheck never read the faces from the drawing (rule
  105's own fix of 18 Dec, switched off). Proof: Dumbsday's first Hook Text place: "clear" with the empty list; 7 heads
  covered without it (hook.log). Also a typed Hook Text is never checked yet prints "clear" (finish.py ~276, ~289).
- **7 (survived two rounds): a check that draws on the picture shows only in renders.** Thor's cape (Sam's note twice)
  was the hand check's redraw painting the cape over him in every animatic, never in stills; fixed in handcheck only;
  no test guards the others. Proof: Dumbsday line-up, checks on vs off: 0 pixels today; with handcheck's paste-back
  taken out, 1.33% / 1.21% (pp-old.log), the cape over his front (cape-pair.png).
- Not suggested (not certain): cutmatch for every film (on Dumbsday's cut to Sam Wilson it names 9 people today,
  cutprobe.log); a beard bare-skin measure (Thor's beard, 4 notes); a kit-wide slide check (the film's own ground
  code); the freeze count's "29 old films reached" (an import chain, likely the measure).
- Found, not this job's: freeze count risen (kit files loading a film file 6 -> 15; old films reached 0 -> 29), 13
  animations not in the freeze registry; watcher BROKEN lines for propose.py and plangate.py hooks (since 10 and 17 Dec).
- Found, not this job's: the Override logger saved two helper agents' reports (they quoted the word) as Sam's
  "Override" lines in notes/logs/overrides.log (removed by hand): it should skip <agent-message> turns, as the
  message saver skips robot turns.

## Chat 4 (21 Dec, session_01GznaATsyRPrEpL55HPkvVq, Opus): points 6 and 7 built
- 6: hookcheck.faults reads faces, held things and words from the drawing whenever the film has a picture; a film's
  own KEEP_CLEAR only adds; no picture: unchanged (list only; no list = COULD NOT TEST); drawing gives nothing: own
  list still checked plus the COULD NOT TEST line. faults(film, hook) takes the Hook Text actually put on;
  hookcheck.flags_hook turns finish.py's words and flags into it; finish.py passes it to hookcheck and
  cover.readable_faults (typed or HOOK). The read is kept in $FILM_CACHE/hookread/, keyed by film_engine._code_print +
  film + Hook Text + place + span. ready.py on the same rule. Template's `KEEP_CLEAR = []` deleted; guides/satire.md
  line updated. Kittest hook_text_reads_the_drawing (7 s; old hookcheck/finish from 044bdf057 by git show: "clear",
  typed never checked).
- 7: kittest checks_never_change_the_picture (kittests_dumbsday_lessons): the film in production (kitfilm start rows,
  no end, not in the freeze registry; else the newest, from its saved copy) drawn in its own process, turnhead on,
  plain first at the first 2 shot middles with people, then install_probes + probe inside cover.begin('read') with
  BODYCHECK=1 and HC.frame_end: pixel-identical. Old way (handcheck's paste-back taken out, as probeold.py) run in
  parallel. Result: Dumbsday 3.25 s and 9.38 s identical; old way 1.49% at 3.25 s. ~2 min.
- Touched tests (touch.py on the diff): 18 green.

## Chat 5 (22 Dec, session_01GznaAVQC8oejYEqoxXGykv): Sam asked for improvements to the film and its tools (suggested, NOT built)
Method: every note and handover reread, the final watched as frames, each point measured on
source/data/dumbsday-final4-clean.mp4 or in the code. Trial scripts (they patch in memory; no project code changed):
notes/learn/dumbsday-lessons/run3/. Picture sent: animations/dumbsday-ideas-before-after.jpg.
- 1 Eyes: last line-up (62.8-68.3 s), Thor, Steve and Yelena's eyes are a closed line at all 6 times sampled, not a blink
  (mood 'defeated' lid4 0.42 on small measured eyes). Sam's "Rogers's eyes are a bit closed" was fixed by keys on s1
  only. Fix: a least readable opening in the face kit (faces.eyes and turnhead), blinks excepted. Trial: lid and
  squint capped at 0.12, eye_scale 1.35: reads.
- 2 Frozen silent people: behind Thor (8.2 s) Cyclops changes in 0 of 96 drawings; Shang-Chi in 0 of 82 behind Reed and
  0 of 63 behind Sam Wilson. The moves file has blocks for the speaker only in s3, s4 and s8 (s5 and s8 add Yelena); the film
  hands listening.py no `listeners`, so `listen: glance` alone would not reach them. Fix: idle life, blinks and
  glances for everyone the camera sees, from who is drawn, not from a list. Not tried as a clip.
- 3 No shadow under any hero (only dumbsday_doom.shadow). kit.contact_shadow is called only by mounts, polanski and
  stage. Fix: in the shared person drawing. Trial: reads. Note: nc_tail's `before` must be taken after the shadow.
- 4 Lightning: dumbsday.lightning ends with an unblurred flat ellipse (a grey disc round the fist) and lights nothing.
  Fix: one shared glow for lightning, rings, staff and hammer that lights what is near it. Trial (lightning): reads.
- 5 Nightcrawler's forehead and eyes came into Cyclops's close-up with the 25% zoom out (animatic 6 showed only his hair top).
  Fix: Sam's Y, then move him for that shot; after any framing change, list who has newly come into shot.
- 6 Heads only ever shown still (front and one turn; dumbsday_heads.tile has no nod); the bald patch and chin notes came
  from nods. Fix: nod x turn x talk x blink sheet before Sam picks. Tried on Reed, Sam Wilson, Gambit, Yelena: it
  found Yelena's grey smudge in the hair and her lashes gone when turned. Thor and Steve timed out (100 s, six at once).
- 7 facepick.GAIN is 1.6 (caricature) by default; only Pascal and Pugh were run at 0.7. Hemsworth and Evans are 1.6.
  Fix: hero or satire chosen at the start. Offer Sam a gentler Thor and Steve beside today's.
