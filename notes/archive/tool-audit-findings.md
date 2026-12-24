# Tool audit, chat 1 (2 Dec): what was found

Evidence only; the plan and Sam's questions are in notes/tool-audit-job.md. Nothing was changed or moved.
Method: the import map of source/ (scripts that start other scripts by file name included); the call index
(~/.claude/touch/index.json, 17,993 names); roots = the two films in work (DWP'd: dwp_screen; Patriots 5: patriots5*,
shoulder_tower) + the chat routine (the hooks in .claude/settings.json and setup.sh, handover, page, catalogue, touch,
branches, plainwords, ledger, propose, watcher, notesteps, humancheck, override, toolhealth, preflight, finish, freeze,
cutmatch, kitfilm, satire_template, people); the finders run on the DWP'd case; git history; the branch scan at 60 days.

## In use
- Code files: 231 of 377 are reached by the two films and the routine; 39 more only by the kit tests.
- Posted films: 42, each with a saved copy (freeze/NAME branches; `freeze.py recut/check` draws from it, never from
  live code). `freeze.py count` today: not risen (20 kit files load a film file; 38 old films reached by the people kit).
- Old-way switches in live code (old way for the listed films, new way for the rest): people.BEFORE_DEFAULTS,
  BEFORE_SEX, BEFORE_SEATED, BEFORE_BODY (lists patriots5, in work), BEFORE_POOL; acting.BEFORE_MOVES_KIT;
  sitting.py ("old films keep moves.seated"); people_turned.FAITHFUL; faces.py's separate mouth channel.

## The DWP'd case, measured
- `catalogue.py find "seated lower body"`: top answer the old row (R7), even with its SUPERSEDED mark; the same row
  still ends "automatic for anyone seated on a lap ... in a new film" (guides/kit-catalogue.md:115).
- `page.py dwpd find "seated person legs on a chair"`: the 5 answers are prepper.py, patriots2.py, series.py (posted
  films) and sitting_b/c; solid_seat.py comes 10th. Posted films' code crowds out the kit.
- Old code still called by a film in work: views.seated_lower <- dwp_screen.Rig._seated_leg (dwp_screen.py:320).
  views.r7_on's own description still calls R7 "the new seated lower body". The touch index counts dwp_screen as
  shared kit, not a film.
- moves.seated (old seated pose): 15 posted-film callers and 11 shared ones (acting.pose, moves.stand_up ...).

## No longer in use (candidates; none moved)
- Tools with no use found (no guide, no note in 7 days, nothing loads them): regress.py (freeze.py does its job),
  assemble.py, lookbook_check.py; round.py (in the catalogue, unused for 7+ days; look.py looks like its successor,
  to confirm); add_title.py, pencil.py (one guide mention each).
- Shared-kit functions with no caller found: 220 (places_rooms 37, places_parts 23, places_site 19, places_outside
  19, ai_tells_lab 15, places_tables 13, moves 12 ...); 38 reached only by posted films; 84 only by kit tests.
  NOT reliable enough to act on: places_rooms.room shows no caller but the places kit picks pieces from tables by
  name. A recorded run (which functions actually run in a full render and the kit tests) must confirm first. A first
  recording on Patriots 5 was started in chat 1 and stopped unfinished (too slow under recording; nothing kept).
- Posted films' own files: 155; 79 of them are used by nothing else (not in the catalogue, not loaded by the kit or
  the tests); the other 76 hold reusable pieces (48 named in the catalogue).
- Notes: notes/next-chat-prompt.md (a start-up message for Open Wounds chat 12, 24 Nov) is stale and read by nothing;
  about 26 notes whose jobs ended by 23 Nov still sit beside the live ones (job-e-measurements, one-route-kit,
  proposal-route, morning-report, cost-diagnosis, job-k-ai-tells, check-repairs, budget-job, real-cost(-answer),
  remakes-final-handover, trim-speedup-handover, framing-research, system-audit-12-nov, system-audit-report,
  cost-fixes, overnight-run, tool-job-universal-handover, job-j-proposals, ranking-list, goals-review-14-nov,
  preflight-audit, house-look, trial_link, trial_lineup ...). Each to be confirmed finished before it moves.
- Catalogue rows for replaced things: the R7 legs (115), the old Patriot head (73); others to list from the switches.
- Guides: guides/archive holds 7 old plans; 4 are named by nothing. The live guides are all still named somewhere.
- GitHub copies: 580 branches; 65 are posted-film saves; 136 hold nothing the main line lacks; the scan at 60 days
  lists 422 with something not on the main line, but the copy's history starts 11 Nov, so older branches mostly show
  old versions of files. Not reachable by accident: the start-up lists only the last 7 days.

## Part 2 (2 Dec, after Sam's change: "be able to redraw the last 5 films ... ensure that all future films are not touching old ideas and old code")
- Last 5 posted (by save date): disgraced (Huwbris, 30 Nov), brexit-is-done (Open Wounds, 27 Nov), grand-theft-autism
  (23 Nov), halo-no-no (19 Nov re-release), milburn (18 Nov). The 37 before them: rebuild with new tools if ever needed.
- Whole history now fetched (unshallow): 24 Sep onwards, 8,288 commits.
- Recorded runs (sys.monitoring, every function that ran; scratch only): full-length frames every 1.5 s of patriots5,
  brexit_is_done, gta_film (1 frame refused by today's figure check), halo_no_no, milburn, disgraced; dwp_screen seated
  and talk; people sheet dwpd. Of 198 shared files: 49 run in a film in work, 32 only in the last 5, 117 in none.
- The 117 split three ways (judged from each file's own description):
  - chat tools and checks, run as commands not while drawing (keep): actcheck audit branches camfeel castjudge
    castsheet catalogue checkaudit checkcards checkreplay checkverdicts codemap costbreak costline critique cutmatch
    dearest eyesread blankcheck finish fn follow_line freeze handover hook_text hookcheck hookran join kitfilm kitinputs
    kitstamps ledger linecheck look mainline maps movesize musiccheck notesteps override page paperlook passcheck
    plainwords planning plan posecheck posegallery preflight propose readtime report rough ruleproofs satire_template
    seeing seenchecks sentences setcheck sheet signoff staging stepcost still toolhealth touch viewchecks voices
    waitcheck waivers watcher whophotos
  - build-time tools for a new cast (keep): agelines beardkit nametest wikifetch
  - not used by any recent film (attic candidates): the Yuletide 3D pencil style (cache character checks clothes
    graphite hair hat materials mh_lab rig sdf3d props lookbook_check), the pencil styles (pencil pencil_cartoon),
    the first flat-cartoon polish (kit, landmarks, perform, reel, stage), one-offs and finished test benches
    (add_title assemble ai_tells_lab bench_blender critbench ll_looks metrics_chart metrics_data ow_room_plan
    pose_test tiktok_overlay arm3d_film head3d_film held3d), replaced tools (regress -> freeze; round -> look, to
    confirm). To check before sorting: mounts (the only horse), sizes, compare, housestyle.
- Old sides of the six old-or-new switches (people.BEFORE_DEFAULTS, BEFORE_SEX, BEFORE_SEATED, BEFORE_BODY,
  BEFORE_POOL; acting.BEFORE_MOVES_KIT) and people_turned.FAITHFUL: with posted films redrawn from saved copies, only
  films in work need them; Patriots 5 is the one in work on an old side (BEFORE_BODY).
- List of ready-made pieces: 136 lines; 62 point into older films' own code (sets, people, props, creatures), 4 into
  recent films', 69 into the shared kit (2 marked old: R7 legs, the old Patriot head; more follow from the switches).
- Notes: proposals 923 files in 130 proposals; learn 254 (lessons the checks keep: stay); ledger 490 (cost records:
  stay, not searched for tools); 60 loose notes, about 26 from finished jobs.
- Guides: guides/yuletide (6, the old 3D style) and guides/figure-rig.md (the Oct flat-cartoon body system) are old;
  satire.md, best-practice.md, preflight.md, reference-pack.md mix old and current advice and need a section-by-section
  read (about 1,800 lines; not done yet).
- Other folders: references (732; famous faces stay, per-film photos of older films to the attic), concepts and
  lookbook (old looks: attic), animations (posted videos: stay, not code), prompts/research/review/tests/profile/teaser:
  small, sorted in the build.

## Chat 2 (2-3 Dec): what was done, in full
- Done: claude/bare-seated-body-kit merged. THE ONE LIST: notes/archive/tool-audit-list.md (A-H, the stages); Sam's plain
  version sent as a file (notes/tool-audit-list-plain.md). Main finding: the template still loads mossad, mossad_audio,
  burnham_film; voices/signoff, people, places, limbs, gta/milburn load old films' code (list B, 88 files).
- Stage 1 done: 55 older-film files + regress.py -> store/source/; 13 kit list rows + 8 catalogue entries ->
  store/guides/kit-catalogue-stored.md; store/REGISTER.md. Proof: kit tests before and after the move the same: 301 pass, the same 13 fail (already failing on the
  main line before the move: acting_at_milburn_standard, checks_follow_the_drawing, claude_md_sentences_never_lost,
  disgraced_animatic3_beats, early_move_size, head_moves_not_comic, head_moves_sized_from_distance,
  huw_closed_mouth_level, movers_never_meet_head_on, nod_reads_on_screen, side_by_side_out_of_reach,
  turned_heads_for_anyone, window_seen_through: not this job; name them to Sam); DWP'd sheet, seated test and
  people sheet 0 pixels differ; last 5 freeze check ok (GTA 'LOOK' at 0.4 = a fast chase frame; ok at 0.25 and
  0.7); freeze count not risen. 'posted' dates added to the films' record (last 5 + Halo No-No).
- Stage 2 begun (3 Dec): the template no longer loads mossad.py (it drew nothing) nor mossad_audio.py; the template,
  voices.py and signoff.py take sound from audiokit.py (the rest of mossad_audio + burnham_film.load copied word for
  word). Hidden fault found and fixed: subtitles.draw took the picture's scale from burnham.py, so captions came out
  half size at the top once Burnham was not loaded (now: the picture's own scale). Kittests (kittests_store.py):
  audiokit_same_as_mossad_audio, new_film_kit_loads_no_old_film, caption_scale_without_old_film. Proof: template's 4
  frames + cast sheet identical; DWP'd identical; the 11 tests reaching the change pass but places_from_a_description,
  which fails the same way on the unchanged copy after 7 others in one run (test order; already broken).
- Next (chat 3, Opus high): the rest of stage 2 = list B's other borrowed pieces (limbs -> peepee/cryminister; people
  -> Blessed's cast/sets; places -> Remakes/Blessed sets; ed.INK; subtitles -> press_secretary; the kittests' old-film
  test subjects), each lifted pixel for pixel with a kittest; then B and the switches' old sides -> store. Then stage 3,
  then the guards. The 13 + 1 already-failing kit tests: name to Sam; not this job.
- Named, not this job (logs only): claude/wizardly-fermi-27yl91 claude/optimistic-hopper-u0w6tg claude/r16-floor-all
  claude/r16-floor-deny claude/trusting-babbage-a1n892 claude/festive-archimedes-c2uemp claude/lucid-archimedes-z91suc
  claude/jolly-ramanujan-2lcl2o claude/upbeat-dirac-w16tn9. Needs Sam: nothing now (he may stop any part of the list).
- Open rule requests: Sam's last-5 change, into the rulebook with its check when the guards are built.
- Sam's 3:30am restart reminder (2 Dec): the timer was lost when the chat's computer restarted; Sam restarted at 05:30.
- For Claude: bite 86, 13, 19; the import map + list scripts are re-made in a few steps from list A/B's method line.


## Chat 3 (3 Dec): what was done, in full
- Lifted into kit files, word for word (each with a kittest in kittests_store.py; each proven the same to the pixel):
  - `setparts.py` (new): Remakes' and Blessed's set helpers (mix, dk, Level, blob, wob, quad, leaf_marks, clump, sign,
    gavel_block, gavel). The places kit (places, places_outside/_parts/_rooms/_tables) now loads it. The gavel no longer
    reads Blessed's own GAVEL_LIFT (only Blessed's film set it; the kit's `lifted` param is the kit's way). Proof: 58
    set pictures (every view of the 5 described films, all layers, two moments) identical. Kittest
    setparts_same_as_the_films.
  - `limbs.py`: the October tryouts that drew The Patriots 3 and Cry Minister (still, animatic, parts, cryminister)
    cut out to store/source/limbs_trials.py; the kit part untouched.
  - `audiokit.syllable_beats` (from press_secretary._syllable_beats): subtitles.py loads no film. Kittest
    syllable_beats_same_as_press_secretary (31 beats on two real takes).
  - Sound for the posted films' own files (milburn, milburn_voice, patriots5): audiokit instead of mossad_audio /
    burnham_film (already proven the same by audiokit_same_as_mossad_audio). Ink colour for gta_cars, gta_rehearse,
    milburn_forest, milburn_props, milburn_sets: ink.INK instead of ed.INK (the same value).
  - `testpeople.py` (new): plain test people (Poker Mon's P1, LADY, MAGNATE; Ad-Vanced Notice's Vance; Bingo Bingo's
    Zack) for lying.py and mounts.py. Proof: 20 lying panels, 4 horse frames identical. Kittest
    testpeople_same_as_the_films.
  - lying_flat's Job I sheet (`sheet`): it drew Vance through Ad-Vanced Notice's cast file, whose loading swaps in that
    film's own torso, arm and head drawing (views.arm, torso_view, head_view, person, TURNED_HEADS; turnhead.PEOPLE);
    with plain kit Vance it lost his own turned head and beard. So it went to the store whole
    (store/source/lying_flat_sheet.py: draws the identical picture); the lying drawing in lying_flat.py untouched.
  - `seascape.py` (new): Flying Whales' sea (paint and all it needs, whale.Cam); `fxsprites.py` (new): its fire,
    smoke, lumps and pieces sprites (whale.Sprite). gta_opener and gta_rehearse load them; gta_shots58's unused
    Prepper cast dropped (its only effect on load was an arm hook that passes everyone else through). Proof: 13 GTA
    frames (opening and chase) identical. Kittest seascape_and_fxsprites_same_as_flying_whales. Kit list rows for the
    sea and the effects now point at the kit files.
  - `flashes.py` (new): Prepper's flash and tracer with the pen they drew through (burnham's, at the full-size scale;
    a film at another scale passes `pen=`). milburn_forest loads it. Proof: 8 gunfire frames identical. Kittest
    flashes_same_as_prepper.
- Moved to the store (store/REGISTER.md rows): cryminister, walker, deck_the_halls, flying_whales_opener/_paths/_rig/
  _sound/_under/_wreck, rap, sam (11 files nothing current reaches, by import or by name), limbs_trials,
  lying_flat_sheet, and 4 Flying Whales kit list rows. Kittests lifted_kit_loads_no_old_film, stored_files_out_of_reach;
  `old_film()` in kittests_store.py loads a film's file from source/ or, once stored, from the store (tests only).
- Proof for the whole chat: freeze count fell (kit files loading a film file 20 -> 8; old films the people kit reaches
  39 -> 34; baseline lowered); last 5 from their saved copies ok (GTA 'LOOK' at 0.4 again, the fast chase frame; ok at
  0.25 and 0.7); DWP'd sheet, seated test and people sheet 0 pixels differ; the full kit tests before and after: see
  "Where things stand".
- Why the rest of B could not move yet (78 files left in source/): (1) the Blessed bench: people.replicate,
  places.replicate/picture, acting's Blessed host compare the kit with Blessed's own frames, and ~10 kit tests use it
  (people_from_a_description, places_from_a_description, moves_from_the_acting_list, rough_of_every_new_thing,
  round_page, facehouse_walliams_kit_person, board_gate_refusals, move_to_shared_catches_film_fixes,
  _moves_same_as_blessed). It holds the Blessed, Remakes, Newsdesk, MidTerminal, Patriots 3/4, Prepper, Traitors,
  Shocking, Ad-Vanced Notice and Press Secretary casts in. It is tied to the switches' old sides: Blessed matches the
  kit only because of BEFORE_DEFAULTS/SEX/SEATED/BODY/POOL/BOB 'blessed'. So the two go together: store the old sides
  and turn the bench tests into saved-picture tests of the kit's own drawing of the 'blessed' description (Lost: the
  live comparison with Blessed's frames; the last scores go in each test's description). (2) The catalogue's picture
  tiles of old films' pieces (prepper, poker_mon, traitors, shocking, newsdesk, power_crime, islamocommunism,
  midterminal, ad_vanced_notice sets/casts). (3) Kit tests using old films as subjects (kittests_drawing: patriots3 x6,
  remakes; kittests_faces: AdVN cast x3, remakes, shocking; kittests_health: midterminal, protest_tiers, blessed;
  kittests_running: terfwarts, ad_vanced_notice, patriots3_cast, AdVN street; kittests_houseline: power_crime, whale;
  kittests_handovers: patriots4_cast, protest_tiers_cast; kittests: burnham, whale). Cheapest honest route: they load
  the stored copy through old_film(); converting each to a kit subject is better where the test is about the kit.
  (4) patriots5_cast wears patriots3_cast's jacket (a 173-line closure on burnham and views: lift with its own pen, as
  flashes did). (5) Stage-3 tools that load B: ai_tells_lab, reel/series, checks (Yuletide 3D), mounts' Zack done.

- From Huang chat 6 (4 Dec): picture tools that make pictures for Sam without the paper look (rule S7, house_look.for_sam).
  castsheet.sheet had none (fixed there, kittest cast_sheet_on_paper); the send gate only catches it at sending. A rough
  search: 137 files in source/ save a picture with no house_look (many are finished films' own code, diagrams or tests).
  Sweep the live picture tools (sheets, boards, stills) so each lays the paper itself.
