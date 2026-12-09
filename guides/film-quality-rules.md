# The rulebook: every rule once, with the check that holds it

**Contents:** Planning · Building · Checks · Notes, review and sound · Working with Sam: the checks · Working with
Sam, word for word from CLAUDE.md (by the stage each part serves).

Every film follows this page (Yuletide is a separate experiment with its own guides). Each rule says what to do in one
or two lines; its full wording, dates, the film and note that taught it and its check in full are in
`guides/rule-history.md`, read **only when a rule is being changed**. A rule holds only if a check enforces it (the
check column names the tool). When Sam approves a rule, it gets a row here in the same chat with the next free number
(the next is 103), and its full wording and history go in `guides/rule-history.md`. Numbers are never reused or
changed; merged numbers are listed at the end of `guides/rule-history.md`.

## Planning
| # | Rule | Check |
|---|---|---|
| 1 | One plan of the world in metres per film (every place, opening, camera, facing); every shot reads from it; the layout is locked in planning and a later change is named as a cost. | `plan.py` (pre-flight, true-gap check; `HAS`); the layout by hand |
| 3 | Before building a place: 8-10 things that make it recognisable, ticked beside Sam's references (none: stop and ask, never draw from memory); before every animatic each real place is compared point by point with its reference, and anything moving through it stays where the real thing allows. | `benchmark.py` (pre-flight); the film's route check (`traffic_faults`); critique S3, S2 |
| 8 | Rehearse the 3-4 riskiest moves (anything that falls or piles up) as 2-3 s clips before the rest; Showstopper Shots get their implied elements listed for Sam; each of the hardest shots gets a build proposal and waits for his Y. | `preflight.gate_warnings` (the "Rehearsal clips sent:" line) |
| 10 | Plan framing and timing up front: camera distance, who looks where, each beat's hold (about 0.3 s), no diagonal cameras unless the models hold up; written in the board's row (rule 11). | `LOOKS_AT` eyelines; holds: critique M2 |
| 11 | Before any movement, every shot is drawn on one board by the film's own drawing (real camera, cast at marks and true heights, start, key moment, end, the next shot's first frame, button area and thirds), with its row of choices as numbered questions; new people, places and moves get a rough sheet; a framing change gets 2-3 numbered framings, Sam's number, then a new board. A sheet counts as sent only once delivered. | `rough.py board` and `rough.py sent --delivered --board`; `preflight.gates` (`rough.board_gate`); `staging.py`; `rough.py sheet`; kittests `shot_board_every_shot`, `board_gate_refusals`, `staging_stills_milburn_replay` |
| 14 | Pre-flight refuses to run while the brief checklist has a blank "done?" row or no composition sheet was sent; a shot missing anyone in `SHOT_CAST` fails. | `preflight.gates`, `cast_faults` |
| 24 | The estimate, tracked quietly: every brief item KNOWN (catalogue, pose gallery, Passed the critique) or NEW; each new thing priced from the nearest measured past cost (else 'unmeasured'), given a tier (Lead, Support, Glimpse) and a stage; no padding or multipliers; spend is the app's real per-chat cost, filed in three kinds; nothing about cost is shown to Sam. Quality is never cut to fit. | `ledger.py estimate FILM PCT --stages`, `ledger.py stage`, `ledger.py auto` (quiet); kittests `quiet_cost_line`, `cost_rows_reach_the_main_line`; the template's estimate table |
| 26 | Sound at planning: every sound effect listed and asked for in one message, placeholders named in every send; Sam says every swear and I bleep over it (never ask), asterisks or not. | `voices.bleep_check` (kittest `bleeps_every_swear`); where the bleep sits: by the sound |
| 28 | Reuse first (`guides/kit-catalogue.md`); every new build is added to the catalogue when building ends. | `catalogue.py` sheet; updating by hand |
| 38 | Front on by default (each person within about 25 degrees of the lens); a three-quarter view only as a last resort, named in the plan with its shot and reason; characters built in 2D first: front, side and back. | `plan.py` (`SHOT_MARKS`, `THREE_QUARTER_OK`); `posecheck.py` (drawn angle, kittest `drawn_angle_every_film`); `focus.py`; the cast sheet |
| 74 | A new film (screenplay from 5 Dec) first gets a beat sheet per shot, agreed by Sam (`guides/beat-sheet-template.md`, R10), and the acting notes follow it. Before the first animatic, every shot gets acting notes for every person, silent ones too, beat by beat (face, body, what they react to, the word a move lands on), sent to Sam in plain words after his first answers ("Acting notes sent to Sam: DATE"); ask what a line means wherever its tone could go two ways; every talking head acts on the voice. | `handover.acting_sent_faults` (kittest `acting_notes_sent`); `handover.beat_sheet_faults` (kittest `beat_sheet_agreed`); `preflight.gate_warnings`; `preflight.head_life_faults`; `actcheck.py FILM` (kittest `acting_carries_list`); ticked on the check sheet |
| 86 | Learn first: anything new or difficult gets research or a tool before building, proposed with what it makes and its cost, started only on Sam's Y, in its own chat and estimate; a look Sam chose in a test is kept as made and the build compared with it side by side. | by hand: the proposal, its cost and Sam's Y in the notes |

## Building
| # | Rule | Check |
|---|---|---|
| 2 | Doorways and windows show the real next room (from the plan), never a flat colour. | `sets.house`; `sets.portal_faults` |
| 13 | Every check lives in the shared kit and runs on every film and every person; anyone left out has a written reason, looked at full size, in the film's exceptions; everyone is drawn in the film's house look; every face turned to us has a mouth, keeps its design through a turn and keeps its clothes; every set anyone stands in lists its solid things (`SET_FEET`). | `kitchecks.py`; `waivers.gate_faults`, `waivers.unseen_faults`, `waivers.look_faults`; `setcheck.moving_faults`; `kitchecks.mouths`; `preflight.picture_faults` (TURN DESIGN); `people.py sheet` |
| 20 | Held things aim in 3D with the holder's body, never at a fixed screen angle. | `viewchecks.turn_faults` |
| 22 | My set dressing is shown on the cast or composition sheet, clear of every action spot, and in the audit. | `audit.py`; critique S1 |
| 32 | Falling pieces settle broadest side down, never overlap, rest on another piece or land on their end, with shadow only where they touch; a saved drawing records its camera. | `lying.py contact_faults` (bodies); pieces by hand (tilt at landing) |
| 41 | Bodies and hands: poses come from the tested gallery, never from a view its row avoids (a new pose tested from every view and priced); every arm ends in a visible hand, every frame; held things are held as people hold them; arm and body are one outline; no standing bob; a limb at the lens is foreshortened; lying bodies show a neck, arms on their own sides; cast sheets draw arms as the film does. | `handcheck.py` every frame; `views.check_arm3` (kittest `elbow_folded_back_is_a_stop`); `posecheck.py` (kittest `phone_size_poses`); `posegallery.py`, `sitting.py audit`, `lying.py check`; `kittests.py`; critique P3, P5, P6, P8 |
| 90 | The kit tests run only at a film's end (`kitfilm.py lessons FILM`, when Sam asks for its lessons), four at once; none at its start (Sam, 5 Dec: "we're doing it too much with very little benefit"; `kitfilm.AT_START` False), not in every chat; a new tool's own test runs once; when a chat leaves over 20 tests needing a re-run, suggest a full check to Sam. | `kitfilm.py` (`at_start`, `setup_faults`, `major_line`); `handover.py` kit gate; finish.py's kit gate; kittest `kit_tests_per_film`; every red marked real / out of date / known (owner, 7 days) in `kitmarks.py` (Sam's Y, 2 Dec), kittests `kit_reds_marked`, `kittest_red_twice_stops_handover` |
| 91 | Before a new pose, movement against objects or hard view, remind Sam in one plain line what could be learned first (the list in `guides/pose-kits.md`), each with its time and offered as a grey practice clip; he picks; nothing is learned unless he does. | `handover.py start` LEARN-FIRST line; kittest `learn_first` |
| 92 | Every head move in the acting list moves the head at least 22 px on the 1080 x 1920 frame, measured as soon as it is written; 'small', 'slight' or 'curt' still means a move a stranger sees. | `movesize.early` (the quick check) and `movesize.py FILM --new`; kittest `early_move_size` |
| 96 | Milburn's table scenes (Andy, Pat, Milburn) are the minimum for facial and physical acting (Sam, 30 Nov): every person on screen, talking or listening, has a face that acts (brows, lids, the mouth's corners, where they look), changing on the words, and body moves big enough to see; a talking film's acting lives in its moves file, never hand-written in film code. | `acting.face_faults` (in pre-flight; kittest `acting_at_milburn_standard`); `acting.py check FILM`; `movesize.py FILM` |
| 97 | Hair is built ONCE as a solid 3D haircut round the head, and every view (front included) is cut from that one shape; never flat pieces per view nudged by eye (Sam, 3 Dec, Jensen Huang: "you are clearly using the wrong tool for the hair"; "make this our standard way of building hair for the future"). New films and finished pieces keep a frozen copy in the film's own files as well as the shared code. **The whole way is the standard for all hair** (Sam, 3 Dec, Huang chat 5: "This has produced much better results and should be adopted for hair going forward"): name the person's signature hair traits from the photos first, each with a check that catches a generic cut (hairfit.cut_points); no skin where the photos show hair in any view (hairfit.bare_patches); show Sam three versions pushed by different amounts and let him pick (notes/learn/hair-in-satire/lesson.md). | the solid bob's method (`bob3d.py`), made general for every haircut; kittest to follow with the build |
| 98 | One person touching another is placed by the touching tool on the other's own drawing (a hand on a shoulder, an arm round, a handshake, a pat, holding hands, a push), never pasted by a film's own code; a hand that misses its spot or cannot reach is refused, not drawn; a touch the tool cannot do yet is said to Sam plainly with what it would first need to learn (Sam's YY, 5 Dec, Huang-derful note 27). Before a clip goes to Sam, every moment where two people touch is saved full size and looked at, and anything noticed that looks off is written in the notes and settled first. | `touching.check` (TouchFault), `touching.send_faults` in humancheck's send gate (kittest `touching_lands_or_refuses`) |
| 99 | Every picture and clip is clipping-checked before it is sent to Sam, whatever film or job made it (Sam, 5 Dec, Huang-derful: "every time you send me a picture, the clipping checks should be run, as it is our most common problem on new image delivery"). The send step refuses one never checked, changed since its check, with a clipping fault, or with a part the check could not see (each set piece and prop is named for the check; things resting on furniture stand on its measured top, wholly on it); a picture with no scene in it (a chart, a face sheet) is stamped with why. Sam's typed "Override" skips it for that one send. | `clipstamp.py` (the stamp beside each file; `send_faults` in humancheck's send gate; renders stamp themselves; finish.py carries it); `sets.top_face`, `sets.rest_faults`; kittest `clipstamp_send_refused` |
| 100 | Every NEW prop kind (a piece of a place, or an item it draws many of, like one bake or one fridge product) is drawn from its own reference photo, and is looked at alone, close up, from every camera that sees it, beside that photo, before any picture of the film goes to Sam (Sam's Y, 7 Dec, Coplifting: seven rounds of notes on the shop's bakes; asked how to get that accuracy first time). The kit refuses to draw a new kind with no photo; the send step refuses a picture while a new kind in it lacks its sheet drawn from the current code or the look at it. Kinds made before 7 Dec are free. Sam's typed "Override" skips it for that one ask. | `propsheet.need_photo`, `propsheet.send_faults` in `humancheck.sendgate` (kittest `prop_sheet_rule`) |
| 101 | No body part is ever drawn as a separate piece. In every new film each arm beside the body is drawn after it with the one-outline shoulder join (limbs._fillet), automatically for every person, never a setting a film or a move file must remember (Sam, 8 Dec, Coplifting employee: "why aren't they one flowing body? ... It shouldn't have to have been a thing you needed to switch on"). | `views_d._person` (`one_line` people); kittest `arms_one_outline_by_default` |
| 102 | **Moves by numbers** (Sam, 8 Dec, after the Coplifting robber: "this method of animating movement needs to become a principle way of working, especially for complex shots"; "a tool that any film can use to manage animation complexity"). Every new or complex move (reaching, taking, carrying, stepping, opening, pushing, touching another person, moving through a set, anyone passing in front of anyone) is worked out in numbers in the film's solid room before anything is drawn, in the order of `source/moveplan.py`'s MAP: the room as solids in metres; every target tried from every sensible standing spot by the standard tests (reach, figure guard, nothing through, who is in front, face towards it, seen on camera); only what passed is planned and drawn; arms and feet solved from where hands and feet must be, feet pinned to the floor; body limits held in the drawing kit; checked every 12th of a second, finer only round a fault. After any change to a move, every body part is looked at full size where it changed, and anything the eye catches gets a measure. What it cannot see yet (one body's own parts crossing, how a body looks, falling or bending things) is said to Sam plainly. | `moveplan.py` (sweep, judge_with, assign, timeline, arm_to, scan, record); `world.py` LAYER (who is in front) in every clip stamp; `preflight.gate_warnings` (`moves_by_numbers_faults`: a NEW move row with no recorded plan); kittests `moves_by_numbers_plans_like_the_robber`, `layer_check_sees_who_is_in_front`, `moveplan_scan_and_plan_check` |
| 93 | Checks advise, never lock: no check refuses, holds or delays an animatic, clip or final Sam asked for; it prints its concerns and the work goes ahead; on his ask each comes as a circled still with why the drawing went wrong. | `override.advise`; `film_engine.render` (`Concerns (advice only, rule 93)`); kittest `checks_advise_never_lock`; still to build: the circled stills and the why-line |
| 94 | When a film puts a group on screen together, offer Sam a few ways to vary their behaviour before their moves are built; yes or no either way; the notes record "Crowd variety offered to Sam: DATE". | `handover.crowd_offer_faults` (kittest `crowd_variety_offered`) |
| 95 | Every drawn frame is saved the moment it is whole, stamped with the code that drew it; a re-run draws only unstamped, out-of-date or named frames (`--redo-frames`, `--redo SHOT`). Kept between chats too (Sam's Y, 4 Dec): each render's frames are saved online (one `frames/` branch per film and size, replaced each time) and a fresh machine fetches them first. | `film_engine.frame_kept`, `_code_print`, `--redo-frames`, `framestore.py`; kittests `drawn_frames_are_kept`, `frames_kept_between_chats` |
| 96 | A story post is a scene cut from a finished film (named FILM_story, its file animations/FILM-story.mp4): it needs no new checks, no body check record and no critique, because the film passed them, and it carries no sign-off (Sam, 2 Dec); only the Hook Text's place is checked, and the Hook Text is always the diagonal card. Sam's Hook Text is used as he gives it. | `finish.py` (name ending `_story`), `humancheck.send_faults` (file ending `-story.mp4`); kittest `story_post_needs_no_checks` |
| 49 | Every famous head passes the likeness check (60%+, nothing pushed the wrong way, 1st in the line-up) before the cast sheet, from a pack of 3+ straight-on, close, not-smiling photos: silhouette with hair first, measures pushed hard (x5-x8), measured on the clean-shaven twin; beard, age lines and eye shading drawn after the check. | `likeness.py check` (on the clean twin); `likeness.py card`; `nametest.py` optional; kittests `facepick`, `agelines` |
| 50 | Every famous person gets one shot with the face at least 240 px tall (of 1920). | `kitchecks.faces` from the film's `FAMOUS` list (pre-flight; kittest `famous_face_size`) |
| 63 | Running straight at the lens uses the kit's `front_run` gait and `front_run_arms`, never the side-on run or arms out to the side. | `moves.audit` (gait numbers); `handcheck`; critique M3 |
| 65 | A speaker with no face of its own opens its mouth with the voice's loudness, one syllable at a time. | `mouths.loudness_open`; `voices.py` mouth check |
| 77 | Anyone with facial hair: run the beard tool first; Sam confirms its five plain lines (moustache, under the lip, chin, cheeks, colour) before the cast sheet. | `beardkit.py analyse` (its five lines, sent with the empty-face sheet); by hand |
| 78 | Anyone resting on a surface shows the weight (elbow bent slightly, forearm forward and turned a little, nothing below the surface); a limb reaching out ends in a clear shape, never half hidden. | critique P1, P7 (beside `references/body-weight/`); and `kitchecks` rests (the film's `RESTS`) |
| 80 | Anyone seated front on shows knees and lap; rising or sitting never dips the head below its seated height. | `sitting.py` checks (`check_no_sink`, the lap); `waivers.lap_faults`; critique P7 |
| 83 | In a flat painted set no painted object overlaps another unless listed as meant (`SET_BOXES`, `SET_MEANT`); no body or held thing is drawn through furniture or over anyone's head; feet stand on the floor. | `setcheck.py`; people and held things by hand: phone-size stills of every shot with props before each animatic |
| S2 | A hand moves the object, drawn over it; a resting hand keeps 3 cm clear. | `kitchecks` (`TOUCHES`, `FREE_MOVES`) |
| S5 | On every character, the pupil and iris stay inside the eye's outline at any size or glance. | every cast's eyes cut to the outline (`eyekit`); `housestyle.eye_faults`; critique P14 |
| S7 | House look: every drawing laid on paper (grain, soft blotches, soft light), a thin light top edge and soft down-right shadow on each shape, the sign-off on the same paper, captions and Hook Text clean on top; 12 drawings a second on a 24 fps file; laid once by the engine (`house_look.LOOK`). **While building too (Sam, 3 Dec, permanent):** every still, crop, board or clip shown to Sam carries the paper look, so he sees how it changes the drawing and colours: laid on the whole frame first, then cropped (`house_look.for_sam`); the checks still measure the clean drawing. | `film_engine.look_faults` (pre-flight); `paperlook.faults` (finish.py measures the clean render itself: a film that draws its own frames and skips the engine is refused, Sam 30 Nov); kittests `house_look_once_in_pairs`, `paper_look_on_every_render` |
| S8 | Bullet holes and marks only on real surfaces. | `kitchecks.marks` |
| S10 | Riding: `mounts.py`, real pace speeds, the rider's seat matches the pace. | `mounts.check` |
| S12 | Every person is marked woman or man; every woman reads as a woman in every view, standing and seated (hips wider than waist; a blind judge says woman at 3 of 5 or more), each on her own build from her own photos. | `castsheet.py build`; handover end; kittest `womens_builds` |
| L1 | People lying down or seen from high have real depth (one 3D body, one outline, resting on the floor). | `lying.py`; critique P7 |

## Checks (what pre-flight and the tools must do)
| # | Rule | Check |
|---|---|---|
| 5 | One automatic collision test on every frame, swept areas included; everything solid is in it automatically and only listed contacts are allowed (a film lists only what to leave out, with reasons). | `audit.py` (`scene(t)`, `ALLOWED_CONTACTS`; `sets.solids`) |
| 6 | One automatic pop-in test; every group arrives, stops and leaves on screen, never popping. | `audit.py` (`ALLOWED_POPS`); critique M1 |
| 7 | Script and mouth audit: recordings against script and subtitles; a mouth opens once a syllable, shut in silence. | `voices.py --film` |
| 16 | Direction holds across a cut unless the plan says it swaps. | `viewchecks.direction_faults` (`movers(t)`) |
| 17 | Anything nearer the camera hides whatever is behind it, every object against every other, practice clips included; only overlaps the scene means are allowed, each listed with a reason. | `viewchecks.hide_faults`; `viewchecks.layer_faults` |
| 18 | Every joke prop at least 40 px (of 1920) at phone size. | `viewchecks.readability_faults` (`JOKE_PROPS`) |
| 19 | Every check ends PASS, FAULT or COULD NOT TEST, never silent; COULD NOT TEST is listed like a fault, advice only (rule 93, 9 Dec: nothing stops an animatic); each step is one command with a short summary filtered to the faults. | `report.py`; `round.py`; pre-flight (clipcheck: no `solids(t)`/`layers(t)` is COULD NOT TEST) |
| 57 | Nothing flips from in front to behind (or back) between two frames of a shot unless planned (`ORDER_SWAPS`). | `clipcheck.flip_faults` on the film's `draw_order(t)` |
| 58 | Pre-flight runs only the checks for what the film contains (`HAS`: people, rooms, voices, effects, props); each skipped check is named in one line with why. | `preflight.py` |
| 59 | Pre-flight must have run on the code as it is now; every fault left has its own written answer in the film's exceptions list; pre-flight is the ~1 min check and the animatic render runs the picture checks while it draws; a final starts only on the picture-checked stamp; no check is left off, empty or put off without Sam's yes. (Checks advise, never lock: rule 93.) | `film_engine.render`; `preflight.py` (`probe`, `picture_faults`); `waivers.split`; `waivers.py todo FILM`; `finish.py` (`kitstamps.finish_gate`); kittests `render_lock`, `named_lines_each_answered` |
| 62 | Captions on in every animatic and final, in the series style (large white Montserrat Black, black outline and shadow, lower third, at most 5 words and two rows); each on the syllable it starts with (within 0.3 s), on screen at least 0.8 s, at most 220 words a minute; timing always from the script as spoken. | `subtitles.py`; `voices.caption_start_check`; `finish.py`; kittests `subtitles_readable`, `finish_captions_by_default` |
| 66 | A render that is refused, stopped or fails leaves no file: the old output is deleted first. | `film_engine.render`; `kittests.py render_leaves_no_old_file` |
| 67 | One pre-flight per round: every fix, the quick check (`preflight.py NAME OUT --text`) until clean, pre-flight once, then the animatic render, in one background chain; a background job is stopped by its own task stop. | `preflight.py --text`; by hand |
| 70 | Captions, Hook Text and sign-off are added only at the finishing step (`finish.py`), never in the picture render; every animatic and final is delivered at 1.1x with voices at normal pitch, and the caption and Hook Text checks run at that speed. | `finish.py --film NAME`; kittests `finish_delivers_at_one_point_one`, `caption_check_at_delivered_speed` |
| 72 | No pose returns to rest in the last 0.4 s before a cut; no hand passes behind its own wings, cape or body; a turn snaps to the other drawing, never a 2D swivel; every camera move has its feel (measured, or sharp) in the acting list. | the return: `kitchecks.cut_rests`; behind wings or cape: by hand; the turn: critique M3; camera feel: `camfeel.faults` |
| 75 | The Hook Text is Sam's and comes when he gives it (Sam, 8 Dec: no animatic is ever blocked for lack of one). Once there is one, it is placed where it covers nothing important, as the diagonal card (the film's `HOOK`, tilt -7); it pops in at 0.5 s and holds through the opening shot. | `finish.py` with `hookcheck.py`; `hookcheck.plan_faults`; `hook_text.py` |
| 85 | Cost watch: every chat measured after each step. Amber (250k tokens of history or 3% of a week): finish the stage or fix in hand, then hand over. Red (370k or 5%): hand over now unless Sam types 'override'. Every reply on amber or red opens with a 'Cost:' line. | automatic (`.claude/hooks/costwatch.py`; kittest `cost_watch_lines`); `ledger.py auto` |

## Notes, review and sound
| # | Rule | Check |
|---|---|---|
| 29 | Every review copy (clip, animatic) shows the film time and shot in a corner. | `film_engine.render` stamp |
| 30 | The notes table: one line per note, each "new kind" or "seen before" (seen before: find why the first fix failed, tell Sam, add the check); each fault names its line in `guides/critique-checklist.md`; at each film's end every note is sorted FAULT, CHOICE or ASK in one numbered Y/N message. | by hand; end-of-film pass (Stage 5) |
| 37 | Sounds and references go on GitHub; only a file over about 10 MB stays off, listed in the handover's first line. | `ledger.py log` (or `kept`; kittest `sounds_and_references_kept`) |
| 43 | Looks are tested at the shot's own camera; eyes that meet shown one frame each on the check sheet. | `filmkit.eyeline(aim=, drawn=, at=)`, `look_sheet` |
| 47 | A small fix to a finished film is spliced in (`--nostamp`) or trimmed where only silence is lost; a full re-render only when neither can do it and Sam says Y. | `film_engine.render` (`--full-ok`); `kittests.py nostamp` |
| 48 | Look at several frames as ONE labelled sheet (at most 1080 px wide; a crop for a detail); full size only for faces, Hook Text and frames Sam names. Never look at an unchanged picture again. | `sheet.py` (default width) |
| 52 | The sign-off lasts 1 s on every film (Sam, 30 Nov, from Patriots 5; was 1.6 s); every word of the follow line and of every Hook Text starts with a capital (Sam, 4 Dec, `hook_text.title_words`, kittest `every_word_starts_with_a_capital`) and carries the next follow line from `story/follow-lines.md` (top left, tilted to the follow button); ask Sam for a new batch when the list runs out. | `signoff.py`, `follow_line.line_for` (via `finish.py`); kittest `follow_line_on_signoff` |
| 61 | Every new film's code opens with a short `MAP`; a note is answered with `python3 source/page.py FILM show "note words"`; a film file over about 1,000 lines is split. | `preflight.gate_warnings` |
| 87 | Before fixing, restate each note in one line with its fix (a marked still if visible), then fix without waiting unless it reads two ways; a fix that fails twice becomes a still sheet of 2-3 options (framing notes at once); new ideas get their cost first; a fix never changes a shot's length unless asked. | by hand; framing notes: `staging.py` (rule 11) |
| 88 | One check sheet per round of Sam's notes; any re-check after that is in words, with a picture only of what visibly changed. | by hand |
| 89 | Critique before every send: everything new is drawn alone at full size beside its references and critiqued cold (a Glimpse only in its frame at phone size, one 2x crop); a fault found once is fixed in every piece of its kind; two hunts per stage, ONE fresh helper each, no third; every person in a full panel gets a close-up. | `critique.py` (pack, where, a fresh Sonnet helper with `guides/critique-checklist.md`); pre-flight refuses until the last pass is clean or `--faults-named` |
| S3 | No added room tone; the hiss check listens only in the gaps between lines. | `filmkit.hiss_check(voice=)` |
| S4 | ffmpeg joins always at fps=24. | `source/join.py`; kittest `joins_at_24` |
| S9 | One sound per hit, only with it in frame. | `kitchecks.sounds` |
| S11 | Every film's voices get the softer polish, and long loud stretches are evened in the master; off only if Sam asks. | automatic: `mossad_audio.POLISH`; `mossad_audio.py soft NAME` |

## Working with Sam: the checks (the rules are word for word in the next section)
| CLAUDE.md section | Rules (old numbers) | Check |
|---|---|---|
| Messages to me | M1, M2, M3, M4, M5, M7, P5, P16, P17; never "your chats are long"; back-end proposals in fixed fields | `propose.py` (fields, `plain`, `reader` as advice, `blocks`); `plainwords.py`; kittests `plain_check_fields`, `plain_words_one_resend`, `plain_words_film_title`, `never_blame_long_chats`; the rest by hand |
| Asking me before you go on | P2, P3 (rule 14), P4, P7 | by hand; `preflight.cast_faults`; `finish.py` on the animatic's clean render |
| Rules are permanent | P1; the proposal route | `propose.py hook`; `propose.py review` at film end; handover search |
| Models and chats | 31, P14, P10, P8 (rule 74), P9 (rule 19); chats open the next chat | by hand; models: handover.py (start and end) |
| The handover | P6, M6, P15 | by hand |
| Stopped drawings | P17 (15 Nov): an animatic with drawings the figure guard stopped names each one (the error, the seconds, the fix plan) | by hand; the picture checks list them as 'could not be drawn' |
| Drafts kept | P16 (15 Nov): the latest animatic and its clean render kept in `animations/drafts/`, emptied when the film is posted | finish.py saves them; handover.py's DRAFT check |
| Making the films | P13, P11, P12 | P13 automatic (no cost-watch line means it isn't); the rest by hand |
| Process work costed apart; three accounts, one record (Sam, 2 Dec) | process jobs never in a film's 15%; every chat's real cost, stage and account letter | `handover.py end` refuses a chat without the three (`ledger.three_faults`; kittest `chat_cost_three`); `costbook.py` at `kitfilm.py lessons` and weekly from `handover.py start` (kittest `process_numbers_rebuilt`); ratings rechecked by hand |

## Working with Sam, word for word from CLAUDE.md (moved 29 Nov, Sam's Y; CLAUDE.md keeps the one-page core)
Each part is moved word for word, under the stage it serves. The core that every chat reads stays in CLAUDE.md
(Statements One and Two, Fix the drawing, the short Right first time, plain words, the message essentials, the main line).

_For every chat:_

### Right first time (read first, every chat; Sam's Y, 3 Dec; replaces "Seeing like Sam")

Sam, 3 Dec: "Our process has become too based on checking our work afterwards instead of aiming to get it right first
time ... it does not stop notes occurring and hours are wasted on tests that are constantly generating."
**Sam should never have to give a note the tools could have prevented.** (Plan: notes/proposals/right-first-time.md.)

1. **Plan with proven methods.** Before anything is drawn, every person, place and move has a proven tool for its kind
   (the method table); anything without one is practised on a sheet first, or Sam is told plainly it can't be done yet.
2. **The tools hold the limits.** A note that a tool could have prevented is fixed in the tool, so it can no longer
   make that mistake, set by what a viewer sees on a phone from that camera; one test proves it. A check after the
   drawing is added only when no tool can hold it.
3. **Look as a viewer while building.** Each new person, pose, set and move is looked at at phone size, then at full
   size where things meet (hands on objects, feet on the ground, a body against furniture), the moment it is made:
   "Would a stranger believe this without effort?" If the answer isn't an easy yes, it is a fault.
4. **Choose views the drawing can carry** (new shots only; see "Fix the drawing, never the shot"). Our style is flat
   drawings; some camera angles and poses break them (very close, from behind, a limb pointing straight at the lens).
   Such a view is a fault in itself, ruled out before anything is drawn.
5. **Physical things behave physically**, built into the tools. Everything has weight, solidity and cause and effect.
   Nothing passes through anything. What is touched, pushed or struck responds in proportion; what rests on something
   sits on it; marks and objects attached to a surface move and turn with it.
6. **A note given twice means the first fix went into a picture, not a tool.** Find why, and tell Sam.
7. **Choices are not mistakes** (Sam, 3 Dec: "We do not want artistic choices to be 'fixed' as we are just in the
   sandbox of creativity. Mistakes, however, are when what has been described has not come out appropriately or
   accurately ... if you ever are unsure, I think you should ask."). Every note is sorted first: a choice is made
   as asked (status "choice:"), never becomes a check, limit or lesson; a mistake goes through the fix pack. Unsure:
   a numbered question to Sam, never a guess.

### Working with me
Read this again before every message that asks me to decide something. (Sam, 19 Nov. If this isn't followed, the next step is a checker that sends a message back: notes/proposals/plain-check.md, option 1.) **Checked on every message (Sam, 26 Nov).** A checker reads every message before it reaches me and sends it back to be rewritten if it breaks this; every "I don't understand" or "explain" from me saves that message as a new example and its words go on the checker's list. The model is the 26 Nov explanation of the failing tests: "We have small automatic tests that make sure an old mistake you once spotted hasn't come back..." (examples: notes/learn/plain-words/; the checker: built in R8 chat 2, notes/check-audit.md.) The checker is `source/plainwords.py`, run on every reply (kittest `plain_words_every_message`).

### Messages to me
- **Back-end proposals are explained plainly.** Anything I propose that you can't see (a
  check, a tool, a rule, a change to how the films are built): the problem in one or two plain sentences, then what's
  proposed as numbered steps, then why, what you'd notice, and the other option. One "Lost:" / "Added:" line each. This may run over the 10-line limit; never skipped.
- **Never tell me my chats are long (Sam, 26 Nov, permanent):** "You built a chat handover tool to save usage. You
  confirmed today that it is working as intended. Stop telling me chats are long unless you are admitting that your
  own tool is broken." Chat length is never given as a cause of cost or a reason for anything; if it matters, say
  plainly that the handover tool failed, what broke and the fix (checked: the plain-words check stops it; kittest
  `never_blame_long_chats`).
- **No contact sheets in film-making practice (Sam, 7 Dec, permanent):** "'Contact sheet' a useless tool for me
  Personally as I need to see it in motion to make any judgement, delete from standard filmmaking practice." And,
  correcting my first reading: "Not what I said. Sometimes images are useful. The contact sheet you sent was not and I
  don't need to see that particular thing." So: no contact sheet (a grid of a clip's drawings) is ever sent to Sam, and
  no plan, job pack or handover names one as a step. Every other picture or clip for Sam stays exactly as before (no new rule about videos).
  (I cannot play video, so to look at a clip myself I still open its drawings: my own looking, never sent.)

### Rules are permanent
- **No rule without a working check** (Sam's Y, 23 Nov): a rule counts only when its check has caught a saved example
  of its own fault (a still, my words or a message); "by hand" is not a check. A new rule comes with its example or the
  handover is refused; a rule whose check can't be built yet is listed for me with what must be learned first.
- **Every rule and fix is for all films (Sam, 23 Nov):** a fix made because of one film's fault goes into the shared
  tools, template, rulebook or checks so every later film gets it; a fix that can only live in one film's code gets a
  'move to shared' line in that film's notes, and the handover check stops until it is moved or Sam says it stays.
- **"I want a rule" (or "every film", "from now on", "always") means a permanent rule for all films:** reply with the
  exact wording and place; on my yes, write it in that same chat. Each rule is written once: in the rulebook with its
  check, or here if it's about working with me (listed in the rulebook's last table).
- Something new? First improve the check that missed it; then merge overlapping checks; remove a step only if it
  caught nothing in three films, with my Y on a "Lost:" line. It stays if the next film is cheaper or gets fewer notes.
- **The channel is topical, absurdist news-of-the-week satire; every film is new.**
  Never suggest doing less, making it worse, trimming the joke, or repeating old characters, places or material. Reuse
  means the means (rig, hands, poses, house look, checks), never the content.
- **The proposal route, on request only (Sam, 26 Nov):** helpers, blind judge, top two in plain English with
  Lost/Added and Critiqued (`source/propose.py`), run when I ask, or suggested to me for a demanding ask that must be
  got right. No automatic guard (`PROPOSE_GUARD=1` turns it back on).
- **People in tests are the crowd pack or grey (Sam, 26 Nov):** a test scene draws people exactly as the film does
  (`people.install(people.load(FILM))`: the crowd pack's faces, hair, hats) at full size, or a plain grey figure;
  never the old default head (bald, no hat) that a scene without the install falls back to (check `people.head_faults`,
  kittest `crowd_head_installed`).

### Reading little
- **Three layers:** this file; the one pack in `guides/job-packs.md` the handover names (only its sections); a rule,
  kit piece or guide section looked up only when it is named. Long printouts filtered to the faults (rule 19).
- **Notes:** finished notes go to `notes/archive/` at each handover; a film's whole notes file the day I say it's
  posted. A film's notes keep only the brief checklist, the estimate, open notes and Where things stand (under 4,000
  words). **Pictures:** one labelled sheet, full size only where it counts, never an unchanged picture again (rule 48).
  **Code:** a film's code opens with a MAP; read only the lines a note touches (rule 61).
- **Fewer rounds, not cheaper rounds:** before every animatic, moves are checked against the acting list (rule 74).

_For planning and building:_

### Making the films
- **Which film, which guide** (satire film, motion-led, flat people, Yuletide): `guides/job-packs.md`,
  "Film types". **Reuse before building** (`guides/kit-catalogue.md`); build new only where nothing fits, and say so.
- **Reference photos:** the search order is in `guides/job-packs.md`, Plan.
- **Earlier chats can be read** (`list_sessions`, `list_events`): before asking me anything I may have answered
  already, or when a handover is unclear, look in that film's earlier chats first and say what you found.
- **Sound:** voices only, no sound effects unless the script names them or I ask. **I record every voice; never ask
  who voices them.**
- **TikTok** (`guides/tiktok-design.md`): no title by default; Hook Text in TikTok's white-box style. **Every video
  ends with the CranbriJoos sign-off**: the command is in `guides/job-packs.md`, Checks and animatic.
- **My accounts** (CranbriJoos, TikTok first, YouTube Shorts second): `guides/job-packs.md`, Final and posting.
- **Process work is costed apart (Sam, 2 Dec):** work on improving the process between films is costed separately
  and never counts toward a film's 15% of a week. It is filed under its own job (stage "process"), shown on its own
  line in `notes/process-breakdown.md`, and rebuilt weekly with the films' numbers (`source/costbook.py`).
- **Three accounts, one record (Sam, 2 Dec):** I work from three Claude accounts (A, B, C, in the order I began using
  them); only the GitHub project is shared. Before it ends, every chat writes into the cost record its real cost (the
  app's own figure), its stage (never "auto") and its account letter; the first chat on an account asks me which
  letter it is, once. At each film's end and weekly, the process breakdown's numbers are rebuilt, the Low/Medium/High
  ratings rechecked by judgement, and the updated file sent to me in the chat.

_For clips, animatics and finals:_

### Asking me before you go on
- **Before any full render, offer an animatic** (a quick, lower-quality whole film) and wait for my Y or N. **Ask
  before a final render and wait for a clear yes**; "fix this before the final" is not a go-ahead.
- **No quick looks; animatics only (Sam, 29 Nov):** "To be honest you may as well delete quick looks and keep
  animatics, they seem to not be quick." A whole-film look is always the animatic (finish.py, with subtitles); never
  a silent stand-in render of the whole film (kittest `no_quick_looks`). Short movement clips stay as below.
- **Every animatic carries the Hook Text and the CranbriJoos sign-off**, made as the final is (`finish.py` on its
  clean render); a check sheet, when I ask for one, shows the Hook Text frame.
- **The Hook Text is mine (Sam, 27 Nov):** "You never need to suggest hook texts to me. Leave that blank until I
  provide it." Never offer a wording; if none is given by the first animatic, ask for it (checked: the plain-words
  check stops a suggested one; kittest `hook_text_never_suggested`).
- **Frame-by-frame line checks only when I ask (Sam, 26 Nov):** "please no longer do this automatically. Please suggest
  when you think it's needed." Suggest one in a line when it's needed; run it only on my word.
- **Checks are advised, not automatic (Sam, 26 Nov):** "sometimes I just need an animatic or a clip to see how
  something moves. It doesn't have to be perfect." Before a clip or animatic, one line names the checks I'd run, why
  now and how long; they run on my Y or when I ask. Finals keep their checks. **Practice clips** (`Kind: practice` in
  the job's notes, results in `notes/learn/`): no kit tests, body check or critique; sent as made. The body check runs
  only when asked (`BODYCHECK=1`); kit tests at a major film's start (when I give the screenplay and title) and end (when I ask for the film's lessons) only (kittest `practice_mode`, `kit_tests_per_film`).
  **Always test anything we build** (its own kit test, run once).
  **The solid room (Sam, 8 Dec: "Build and implement"; replaces the movement monitor, deleted on Sam's "1", 8 Dec):**
  `source/world.py` reads every drawing's own measurements (each places panel, each person's solids, each product)
  and checks THROUGH (a part or product passing into a panel or person), SEEN (a part showing through a solid panel),
  ITEMS (two products in one hand; a taken product still on its shelf), LOOK (the face turned to what the hand takes),
  SIZE (each take, put, appear or vanish changes the picture at phone size; the movement monitor's one kept test), LAYER
  (where two people cross on screen, the one nearer the lens is drawn in front; rule 102).
  It knows no film and needs no list: the takes come from its own record of the products. It runs inside every clip
  stamp (clipstamp.py; advice only, rule 93: a fault is listed under the clip or animatic, which still goes) and each check says RAN or DID NOT RUN.
- **No check sheet before an animatic unless I ask**: render the animatic and send it; my notes come on the animatic itself.
  **No animatic while a shot is missing anyone the brief puts in it**: say so instead.
- **"Override" skips everything between me and that one ask (Sam's pick, 23 Nov):** when my own latest message has
  the word, every check, guard and step in the way is skipped for that ask only (e.g. an unchecked animatic at 99%
  usage; the checks run again later), each skip logged and named to me ("Checks: skipped by Override: …"). Never
  skipped: my locked shots, deleting work, saving. Only my typed word counts (`source/override.py`; kittest
  `override_word`).
- **"Just go" (or any override) skips waiting for my yes, never the checks or the hand-over:** every fault is fixed
  or named first; at red the chat opens the next one, which carries on without asking.
- **Unattended runs stop after one animatic:** render, send, wait; never stack rounds I haven't seen.
- **Notes on movement get a short clip** of just those seconds (`final OUT --small --span T0 T1`); clips need no yes;
  a full animatic once the clips look right.
- **A question about the film is answered, not acted on**: reply with the answer and the plan (what I'd
  change and how), then wait for his Y before changing anything.
- **"Hold" means collect, don't act:** reply to each note with how you understood it and how you'll fix it, change
  nothing, do it all when I say go. **"Hold responses until all my notes are through": no replies at all** until then.
- **Critique-fix rounds:** after each batch of notes, up to three rounds on your own (render, critique, fix), each with
  a sheet or clip and a two-line summary; stop early for a taste call or anything that removes something I've seen.
- **The brief is a checklist:** every detail of my brief and notes goes in the film's notes as a list, ticked against
  the film before the first animatic.

### Files
Every file **under 50 MB**, aiming for a few MB per animation; tell me the size. Only the **finished version** goes on
GitHub, in `animations/` with a clear name; drafts stay off, **except the latest animatic and its clean render**, kept in
`animations/drafts/` (finish.py saves them; push them; emptied when the film is posted). **MP4** by default; a GIF only if I ask. The tools install
at session start (`.claude/hooks/setup.sh`).

_For the end of every chat (the handover and the next chat):_

### Models and chats
- **Models by stage:** planning (brief, staging, questions) and building anything new: **Opus, high effort**. A round
  of my notes (deciding, fixing, clips) and building from a clear plan or sound: **Opus, medium effort**. Routine work
  (checks, check sheet, animatic, filing, final render, sending, saving), status questions: **Sonnet**.
- **Chats open the next chat themselves (create_session), with no count:** each gets the
  handover's model, effort and its place ("chat 3"); first it checks it can save to GitHub, else it stops and tells me.
  **The Animation- project is always attached** (`source_url` of the repo, revision the main line), and the reply must
  list it before I'm told the chat is working; a chat without it adds it before any work and says so.
  **The chain stops only at a question for me, a failed save, or a chat that pushed no new work
  on its job. I never start a chat or type a prompt unless it failed to save.** When a chat ends on a question
  for me, my answer comes back to that chat, which (or the chat it opens, if it is on amber or red) carries straight on;
  the chain then goes on. A chat on the wrong model for its next stage opens one on the right model, never
  carries on, up or down: an Opus fix ends by opening the Sonnet chat for the animatic, finish.py and sending.
  **Chat size:** a chat aims at about 100 steps, up to 150 to finish a stage, and never hands over mid-fix. No chat
  ends under about 40 steps, except notes after more than an hour's gap or a whole routine stage on Sonnet.
  No scheduled check-ins unless I ask.
- **One wait per render (Sam's Y, 29 Nov):** one long wait ends when the render does; a wait that times out is restarted without a message; a status line only if something changed (checked: `source/waitcheck.py`, kittest `one_wait_per_render`). Never check on it repeatedly. **Push notifications** when a render or long job finishes,
  fails or needs me, and at every stage end. Say how long each render will take and took.

### Fresh chats and the handover
- **A fresh chat for every round and every cost warning;** switching a long chat's model
  re-pays its whole history (for Sonnet, I say "hand over to Sonnet"). **The cost watch
  (rule 85):** amber, finish the step and hand over; red, hand over at once unless I type 'override'. Back after more
  than an hour to a chat on amber or red: the reply is the handover only.
- **The handover** is the film's ONE "Where things stand" (old ones to `notes/archive/NAME-handovers.md`), **15 lines at
  most**, in order: Rules that bite next (3, by number); Done; Next (model and effort, a stage not listed above gets your pick and one line why; what it does); Needs Sam; Read
  (the pack in `guides/job-packs.md`, and any extra sections); Open rule requests (searched for in the film's notes); a "For Claude" line for code names.
  Update `story/status.md` (3 lines), commit and push. **The handover check:** `python3 source/handover.py end
  --film NAME` before every handover; first thing in a chat, `handover.py start PARENT_SESSION --film NAME`; every
  fault it lists is fixed, written in the notes or answered first. **The 3 lines at the bottom** of every message to me say what's
  done and what's next, never a request to start a chat or type anything unless the chain has stopped for good (no save).
