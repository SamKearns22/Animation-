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
- Done: claude/bare-seated-body-kit merged. THE ONE LIST: notes/tool-audit-list.md (A-H, the stages); Sam's plain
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

