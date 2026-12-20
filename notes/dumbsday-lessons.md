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
2. **One kit route (Sam's own 20 Nov plan, notes/one-route-kit.md: freeze old films, then one clean kit).** 11 live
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

## Where things stand (the ONE handover)
- **Sam, 20 Dec: "Y to all. Once verified fixed and functional, run this exercise again."**
- **Chats 1 and 2 done (points 1, 3, 5, 4; point 2 built: see "Chat 2").**
- **Sam, 20 Dec: Y to its own chat.** **Next, chat 2c (Opus, high; tool job, ledger name dumbsday-lessons): fix the 21 reds listed in "Chat 2b" (run
  them by name only: never the full check mid-work, Sam 20 Dec).** Then, the work complete, the full check once:
  `python3 source/kittests.py --stale --jobs 3 --work-done "Dumbsday lessons"`. Every red that is new against the old code (chat 2's full runs did not
  finish: the old code's stopped at its 50-minute limit; compare with the open marks, kitmarks.py list) is a test that held the old way: update it so its promise holds on one route (its
  red proof by a saved picture, or by running the old code: kittests_dumbsday_lessons._probe_at shows how), never by
  putting a switch back. Expected (they name removed lists or switches): solid_bob, tied_hair_solid (done: hair_flat),
  quiet_checks_say_could_not_test, one_body_description, shoulder_join_one_line, real_tie_shared_kit,
  acting_set_automatic, seated_r7_switch (done), knee_one_shape, new_film_people_all_new (fold into
  old_sides_only_for_finished_films), shoulder_cap_seen and seam_after_many_shapes (the arm memory is gone),
  unnamed_piece_could_not_test, grown_hairline_new_films_only, tip_switch_off_unchanged, kittests_turned's old/new
  pairs; named_lines_shared_inputs_milburn moves to freeze recut (draw Milburn from its saved copy). Then
  `python3 source/freeze.py check` on blessed, brexit-is-done, disgraced, dwpd, grand-theft-autism, milburn,
  patriots5, protest-tiers, huangderful, coplifting, vetoed (each drawn from its saved copy and matched to the post).
- **Then chat 3 (Opus, high)**: run this exercise again (Sam's question of 20 Dec in notes/ledger/sam/ksvpgemc.md,
  independent rounds, only certain points) and send Sam the result, with: "Added: Doctor Doom drawn by the newest kit
  (shaped shoes, not round lumps; the arms' width, on the ground and on the coaster) in 10 of 24 sample frames; Dumbsday's other people unchanged",
  plus chat 1's Lost/Added lines.
- **Needs Sam:** nothing until chat 3's result.
- **Read:** this file only; guides/job-packs.md "A tool job".
