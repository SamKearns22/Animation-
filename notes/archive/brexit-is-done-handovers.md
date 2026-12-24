# Open Wounds: old handovers

## Chat 1 handover (archived chat 2) (the ONE handover, 15 lines at most: overwrite it at every stage switch; move the old one to notes/archive/brexit-is-done-handovers.md)
- **Rules that bite next:** 89 (critique before the sheet goes back), 49 (likeness), 30 (a repeat note: find why the first fix failed).
- **Done (chat 1):** May/Blair faces, hair pieces bob/back, hard hat, specs, workwear; cast sheet v1 sent; Sam's notes saved
  (`notes/sam-notes/brexit-cast-v1/notes.md`, 3 notes + "your fresh eye points are true too"). Sam said Y to the plan.
- **Next (chat 2, Opus medium, notes round):** 1 one shape for each new hair piece in every view (the turned crown clamp at -0.44
  in `_turn_hair0` flattened Blair; turned hair must match the front's height and width); 2 Kemi: orange shoulders and sleeves,
  navy chest only (her photo), turned hat sits flat/wide, glasses run off the face; 3 May's age lines stronger, reads as a woman
  at full height; Blair's side/back hair not a plain cap; the dark dash on the crown in three-quarter heads; 4 the new check:
  front|3/4 pair at one scale, hair and clothes measured in both, fault past 15%, tested on Sam's 3 saved notes; the sheet
  maker refuses a figure touching a tile edge; 5 critique hunts, then cast sheet v2 to Sam with full figures.
- **Needs Sam:** notes on v2; the script; the site; Blair's place.
- **Read:** `guides/job-packs.md` Notes round; `source/facehouse.py` MAP and `_turn_hair0`, `bob_shapes`, `back_shapes`, `turned_hat`.
- **Open rule requests:** none (the new check goes through the proposal route if it becomes a rule).
- **For Claude:** `python3 source/people.py sheet brexit-is-done OUT.jpg`; `facehouse.py turns OUT.jpg may blair`; Sam's sheet
  was assembled by hand in chat 1 (crops of the people sheet): build it in a tool this time.


# Chat 2 handover (moved by chat 3, 23 Nov)
## Where things stand (the ONE handover, 15 lines at most: overwrite it at every stage switch; move the old one to notes/archive/brexit-is-done-handovers.md)
- **Rules that bite next:** 30 (a repeat note: find why the first fix failed), 49 (likeness), 89 (critique before a sheet).
- **Done (chat 2):** Sam's 3 cast notes fixed in the shared tools: one hair shape in every view (hair shell), side/back
  strokes, Kemi's hi-vis as her photo, turned hard hat, far braids, May's age lines and patterned blouse, narrower
  shoulders; `castsheet.py` (sheet + front/3/4 match, tested on Sam's 3 notes); kittest N26 fixed (archived notes name).
  Two critique hunts; 6 left open as named (likeness taste on faces Sam picked; Blair's 3/4 shirt and tie do not turn).
- **Next (chat 3, Opus high: a new build and the plan):** on Sam's Y, a woman's build in the shared body kit (narrower
  shoulders, waist, hips, jacket cut, shoes) for May and Kemi; Kemi's yoke stops at her collar (notes 5-6); then the
  plan from the script ("Open Wounds", brief items 4-12): sets, the wolves from Cry Minister on the new kits, estimate.
- **Needs Sam:** the woman's-build ask was withdrawn (no proposal behind it): chat 3 puts it through the proposal
  route first (`propose.py new womans-build`), then asks Sam; notes on the next sheet.
- **Read:** `guides/job-packs.md` Notes round; `source/castsheet.py` MAP; `source/facehouse.py` `_turn_hair0`, `turned_hat`.
- **Open rule requests:** none (the front/3/4 match may become a rule: proposal route first).
- **For Claude:** `python3 source/castsheet.py sheet brexit-is-done OUT.jpg`; `castsheet.py match brexit-is-done`;
  `castsheet.py selftest`; Blair's 3/4 tie box is the kit's three-quarter suit torso (views.WrapPen 'three').



# Chat 3 handover, with chat 4 lines (archived chat 4, 23 Nov)
## Where things stand (the ONE handover, 15 lines at most: overwrite it at every stage switch; move the old one to notes/archive/brexit-is-done-handovers.md)
- **Rules that bite next:** 30 (note 5 is a repeat of GTA's "Lucia on a man's box body"), 49 (likeness), 89.
- **Done (chat 3):** note 6 fixed (Kemi's orange stops outside her collar, any build); note 5 through the proposal
  route (judged: helper B's, 8 found, 4 fixed, 4 named; sent to Sam as two options); Sam's v2 notes saved with
  pictures; reserve list made (Sam: 6+6 body shapes and today's tool chats, notes/next-jobs.md R1-R6).
- **Chats are named "Open Wounds"** (Sam, 23 Nov); the film's files keep the name brexit-is-done.
- **Chat 4 so far (paused by Sam at 22:24, restart 23:51 UK):** learn step done (notes/learn/womans-build/learn.md:
  as drawn, May and Kemi read as men in all 10 views). Change 1 half built, not yet checked: `woman`/`man` in the body
  line (people.SEXED, BEFORE_SEX; load refuses a new film's person without it), face-tool people now keep their body
  line, crowd women flagged, new build body.FIGS 'female' (old 'woman' kept for GTA) with arms out a little
  (views.standing). Sam's note 7: right for May, wrong for Kemi ("just does not have that body").
- **Next (chat 4 on restart, Opus high):** Kemi's own build, measured from several photos of her (Sam 22:28: "maybe check a few photos"; full-length, standing, the search order in guides/job-packs.md Plan; her likeness, so her photos are right here, unlike the general body's size charts), never guessed (Sam: not 'slimmer' than May),
  then run the kit tests on finished films, the cast-sheet check (fails both n5, passes Lucia and Blair), Change 2
  (neckline first: May's striped blouse reads as a tie), cast sheet v3 to Sam.
- **Two chats from 23:50 (Sam: "continue the character work here and pass off sets and other essential film work to
  another chat"):** chat 4 (this one) keeps the people: May, Kemi, Blair, the woman's body, its check, cast sheet v3.
  The sets chat (Opus high, planning) does the plan for brief items 4-18: the three places (May's dark wood-panelled
  interview room, Kemi's building site under a grey sky, Blair's oak-panelled room), the wolves (a new animal: the
  kit catalogue first), the background action, the blood plan (Q2, still waiting for Sam's Y), the estimate and the
  shot board. It never edits people.py, body.py, views.py, castsheet.py or story/brexit-is-done-people.txt (chat 4's),
  writes its notes in notes/archive/brexit-is-done-sets.md, and pushes only to its own branch; chat 4 merges both onto the
  main line once its checks pass.
- **Kemi's photos (chat 4, 23:52):** one try per source, none full length: Wikimedia (refused: too many requests),
  BTA's AP gallery (pictures load by script), news pictures (Irish News/PA at the lectern, waist up; GB News a face),
  Alamy (pictures load by script). Asked Sam for 2-3 full-length standing photos.
- **Needs Sam:** 2-3 full-length photos of Kemi standing (chat 4); Q2 blood plan (item 18): his Y goes to the sets chat.
- **Read:** `guides/job-packs.md` Build; notes/proposals/womans-build.md "Final version"; notes/sam-notes/brexit-cast-v2/.
- **Open rule requests:** none (the proposal's check becomes a rule only with Sam's Y).
- **For Claude:** `castsheet.py sheet brexit-is-done OUT.jpg`; build switch `body: ..., build woman` (body.FIGS);
  chat 3's try: scratch kemi_torso.py style draw via castsheet.draw(sp, yaw, PP).
## Where things stand (the ONE handover, 15 lines at most: overwrite it at every stage switch; move the old one to notes/archive/brexit-is-done-handovers.md)
- **Newest work: branch `claude/brexit-chat4`** (not on the main line: its people code is not yet tested on finished films). The sets chat (chat 5, session_01U3pKQzpCX39nxRRegF2T7U) works the places, wolves and estimate on its own branch; merge both.
- **Rules that bite next:** 30 (note 5 repeats GTA's Lucia), 49 (likeness: Kemi's build from her photos), 89.
- **Done (chat 4):** learn step (notes/learn/womans-build/learn.md: as drawn, May and Kemi read as men in all 10 views; the cast's body lines never reached face-tool people). Change 1 half built: `woman`/`man` in the body line (people.SEXED, BEFORE_SEX; load refuses a new film's person without it), face-tool people keep their body line, crowd women flagged, body.FIGS 'female' (GTA's 'woman' kept), arms a little out (views.standing). Sam's note 7: right for May, wrong for Kemi.
- **Next (chat 6, Opus high: new build):** Kemi's own build from Sam's full-length photos (he is asked for 2-3; measured, never guessed; not slimmer than May; shown beside the photos); kit tests on finished films (each must draw as before); the cast-sheet check (fails both n5 pictures, passes Lucia as a woman and Blair as a man; wired into handover end, which now lists castsheet as UNWIRED); Change 2 (neckline first: May's striped blouse in a narrow V reads as a tie); cast sheet v3 to Sam; merge chat 5's branch and push the main line.
- **Kemi's photos from Sam (23 Nov ~00:00):** references/brexit-is-done/kemi-full-1-portrait-sam.jpg (standing, front,
  dark blazer, cream dress), -2-seated-sam.jpg (perched on a sofa arm, legs crossed, heels), -3-walking-sam.jpg (white
  wrap top with a peplum, dark trousers). Measure her shoulders, waist, hips and legs from these; never guess.
- **Needs Sam:** Q2 blood (sets chat).
- **Read:** `guides/job-packs.md` Build; notes/learn/womans-build/learn.md; notes/proposals/womans-build.md "Final version"; note 7.
- **Open rule requests:** none.
- **For Claude:** learn drawings: notes/learn/womans-build/draw.py (draw2 style: sp['figure']='female', castsheet._setup); FIGS 'female', FIG_HEM in body.py; views.standing 'female' arms; Kemi's own build likely a second FIGS entry chosen by a `build` word on her body line.


### chat 6 (24 Nov)
- **Newest work: branch `claude/brexit-chat6`** (chat 4's and chat 5's branches merged in; not on the main line: the cast-sheet check refuses the handover, see Next).
- **Rules that bite next:** S12 (women's bodies: new, its check `castsheet.py build`), 30, 89.
- **Done (chat 6):** Kemi's own build `straight`, measured from Sam's 3 photos (notes/learn/kemi-build/measure.py; sheet notes/learn/kemi-build/measure-v1.jpg: bust 0.76, waist 0.74, hip 0.85 of the shoulders, drawn the same; May keeps 'female', approved by Sam). Cast-sheet build check (shape in 4 views, likeness to each woman's photos, the blind judge's record), wired into handover end; catches both n5 and note 7, passes Lucia and Blair (kittest `womens_builds`). Change 2 started: a woman's neckline (wide, shallow, blouse collar out, small lapels), front and three-quarter.
- **Blind judge, 2 rounds (notes/judge/brexit-is-done-cast.json):** Blair man in all 4 views. Round 2 (after the turned edges took the side's bust and seat, views TURNED_SIDE): May woman in all 4 (front, back 5; turned, seated 3). Kemi still fails: woman only 2 front and back ("could also be a man in a plain jacket"), MAN turned (2) and seated (3): "straight body, no waist".
- **Next (chat 7, Opus high: new build):** Kemi reads as a woman in every view WITHOUT changing her measured widths (handover end refuses until then: the judge's STOP lines). What is left to learn: her photos show a woman's straight build reads by clothes and posture (her blazer ends at the hip, the dress shows under it; her arms hang clear of the waist): try learn.md items 4-5 (arms, a jacket ending at the hip, the hi-vis shaped as in badenoch-hardhat-sam.jpg) and the seated torso; redraw (judge.py), a FRESH judge each round, save the record; then cast sheet v3; push the main line once end is clean.
- **Sets (chat 5, notes/archive/brexit-is-done-sets.md):** three places built, wolves catalogued; it opens the wolves build chat once Sam answers.
- **Needs Sam:** Q2 blood, Q8 the four hardest moves, Q9 estimates (all asked by the sets chat).
- **Read:** `guides/job-packs.md` Build; notes/learn/womans-build/learn.md "What matters"; this section.
- **Open rule requests:** none.
- **For Claude:** FIGS 'straight' + WOMEN_FIGS, _womans_neckline/WOMAN_V in body.py; views.torso_view 'three' woman neckline, _built_outline 'straight' side; castsheet.build_faults / judge_faults / build_selftest; handover.castsheet_faults; Kemi's line `build straight`.



## Sets side, chat 5 (moved by chat 8, 24 Nov)
- **Locked by Sam:** the script, who is where, every background action, the three places' briefs, the cut on the lunge; film order; all three in May's screen place and size (24 Nov).
- **Rules that bite next:** 41 (hands on the steel bars), 89 (each new wolf pose critiqued alone), 5 (physics: feet on boards, struck wolves react).
- **Done (chat 5):** sets plan (this file); 6 references; wolves catalogued; three places built as lines with 18 new shared pieces; places rough sent.
- **Next (chat 8, Opus high, new build):** the wolves as kit parts (spruce-up fixes 1-4, then walk, sit, paw, lunge-recoil, skid, hard hat and vest, blood stains per the approved plan), each critiqued alone; no shot staged. Shots then go in film order once the cast is approved (Sam, 24 Nov).
- **Needs Sam:** nothing (Q2 Y, Q8 film order, Q9 N: 24 Nov).
- **Read:** `guides/job-packs.md` Build; this file (wolves, background action, hardest moves).
- **Open rule requests:** none.
- **For Claude:** wolf.py (side, front, side_pose, head_side); places_site.py; preview of the views: the rough's place_tile at full size.

### chat 7 (24 Nov, before Sam's Y)
- **Newest work: branch `claude/brexit-chat7`** (chat 6's and chat 5 sets' at b21275a2 merged in; NOT on the main line: handover end stops on the judge, below).
- **Rules that bite next:** S12 (women's bodies, `castsheet.py build`: shape, likeness, crotch, judges), 30, 89.
- **Done (chat 7):** Kemi on her measured widths (0.76/0.74/0.85, unchanged): jacket to her hip, seat into the thighs, women's legs, turned bust ahead of the arm (each build at its own bust height), back's curve, seated knees together/hands near hips, her slimmer arms (`arms 24`); nubs fixed (neckline, yoke). Note 8 (camel toe) fixed and its check built (castsheet crotch_faults). Notes 10 and 11 (Blair's teeth 'fleshy'; a spike at his smile's corner) fixed, checks castsheet teeth_faults and mouth_spike_faults; both catch Sam's saved pictures, wired into build and handover end. Judges: three fresh a round, middle verdict (castsheet JUDGES); judge sheet blanks all hair. Cast sheet v3 sent: notes/learn/kemi-build/cast-v3.jpg.
- **Judges (notes/judge/brexit-is-done-cast.json):** May and Blair pass every view. Kemi front 3, back 3; turned and seated ON THE LINE: her identical drawing got 3/3/3 in both (v5d) then 2/2/2 (v5e, the record; judges compared her with May's figure: "like 1 but no hair strands"). More curve would go against her photos (note 7): Sam asked (Q1 below).
- **Known faults (fix next):** May turned: the bust bump reads pointed (TURNED_BUST female 28 at 140, SD 42: try wider/softer, keep the judge's 3); Kemi turned: the orange yoke's inner corner hangs as a tab under the near braid (people_parts.workwear_torso yoke, wrapped; on earlier sheets too).
- **Next (Opus high):** Sam's answer to Q1; the two known faults; judges again; kit tests (a full run on the final code: the chat 7 run was still going at handover); handover end clean; push the main line.
- **Needs Sam:** Q1: accept Kemi's turned and seated views as they are (on the line to body-only judges; clearly a woman with her head and braids), Y/N.
- **Read:** `guides/job-packs.md` Build; this section.
- **Open rule requests:** none.
- **For Claude:** views WOMAN_LEGS/WOMAN_LEG(_TURNED)/WOMAN_HIP_OUT/WOMAN_THIGH_IN/_hip_out/_thigh_edges/_seat_into_thighs/_woman_knee/TURNED_BUST(_Y); body.seat_hem/trouser_seat/_top_y; people `jacket 440`, `arms 24`; sitting.spec_upright women's branch; castsheet crotch_line/crotch_faults/teeth_share/teeth_faults/JUDGES; faces.house_mouth grin; judge.py hair blank.



### chat 8/7 handover (moved by chat 9)
## Where things stand (the ONE handover, 15 lines at most: overwrite it at every stage switch; move the old one to notes/archive/brexit-is-done-handovers.md)
- **Newest work: the main line** (chat 7 pushed it: chats 4-8 merged, the wolves kit included).
- **Locked by Sam:** the script, who is where, every background action, the three places' briefs, the cut on the lunge; film order; all three centre right in May's place and size, May a little wider (note 9); the cast as on cast sheet v3 ("Y to Kemi, cast sheet is ready", 24 Nov).
- **Rules that bite next:** S12 (women's bodies, `castsheet.py build`), 41 (hands on the steel bars), 74 (each wolf's beats).
- **Done (chat 7):** the cast approved (notes/learn/kemi-build/cast-v3.jpg): Kemi on her measured build, a woman in every view (front and back to three blind judges, turned and seated by Sam's eye); notes 8 (camel toe), 10 (fleshy teeth), 11 (smile spike) fixed, each with a check catching Sam's picture (castsheet crotch_faults, teeth_faults, mouth_spike_faults); three fresh judges a round (JUDGES); all 139 kit tests passed (finished films unchanged).
- **Known faults, before May's shot:** May turned: the bust bump reads pointed (views.TURNED_BUST female 28 at 140, SD 42: wider and softer; her shot is turned); Kemi turned: the hi-vis yoke's inner corner hangs as a tab under the near braid (people_parts.workwear_torso); 7 closed curves through one point twice in facehouse hair (lines 987, 1042, 1056, 1156, 1385, 1570, 1639, 1651): look for spikes at full size. Any drawing change makes the judge record stale: three fresh judges again (Sam's Y covers only this drawing).
- **Next (chat 9, Opus high: the board and shots, new moves):** the known faults above, then the shots in film order (May, then Kemi with the site action, then Blair), per notes/archive/brexit-is-done-sets.md (shot table, background action, the wolves kit).
- **Needs Sam:** nothing (his eye on the wolves sheet: any note goes to the sets chain).
- **Read:** `guides/job-packs.md` Build; notes/archive/brexit-is-done-sets.md "Where things stand" and the shot table; this section.
- **Open rule requests:** none.
- **For Claude:** views WOMAN_LEG*/TURNED_BUST(_Y)/_seat_into_thighs; body.trouser_seat; people `jacket 440`, `arms 24`; sitting.spec_upright women's branch; castsheet crotch_/teeth_/mouth_spike_faults, JUDGES, judge record `sam_ok`; faces.house_mouth grin; wolf.py (pose, shadow, draw).


# chat 9
## Where things stand (the ONE handover, 15 lines at most: overwrite it at every stage switch; move the old one to notes/archive/brexit-is-done-handovers.md)
- **Newest work: branch `claude/open-wounds-chat9`** (also pushed to the main line if allowed; the next chat merges it first).
- **Locked by Sam:** the script, who is where, every background action, the three places' briefs, the cut on the lunge; film order; all three centre right in May's place and size, May a little wider (note 9); the cast (cast sheet v3 plus chat 9's three small fixes).
- **Rules that bite next:** 41 (hands on the steel bars), 74 (each wolf's beats), 5 (feet on boards, struck wolves react).
- **Done (chat 9):** the three known cast faults fixed: May's turned bust rounder (views.TURNED_BUST female 27, SD 52 at 145); Kemi's hi-vis side strip runs into the waist band (no tab under the braid; front shows orange sides, Added line told to Sam); hair and hat outlines through each point once (Kemi's turned hat nub gone) with check castsheet.hair_spike_faults (catches the old drawing; wired into build and handover end). Two rounds of three fresh blind judges (record v6b): May woman in all 4; Kemi 3/4 and seated 3; Kemi front 2 (Sam's Y on the same drawing), back 2 (Sam: move on from the characters).
- **Sam, 24 Nov (92% of the week used):** "We might have to move on from the characters now, please, as we are running out of space to complete the film!" No more character work: shots only.
- **Next (chat 10, Opus high: the board and shots, new moves):** write source/brexit_is_done.py (copy milburn.py's frame route: people.load, scale_at, person(), places.picture lines from story/brexit-is-done-places.txt), shots in film order (May, then Kemi with the site action, then Blair) per notes/archive/brexit-is-done-sets.md shot table; `rough.py board` once May's shot draws.
- **Needs Sam:** nothing now; the chain is paused at the budget stop (92%).
- **Read:** `guides/job-packs.md` Build; notes/archive/brexit-is-done-sets.md shot table and background action; milburn.py MAP and lines 130-150.
- **Open rule requests:** none.
- **For Claude:** views.TURNED_BUST(_Y,_SD per build); people_parts.workwear_torso `yl`; facehouse.curve (dedupes) over _curve; castsheet.hair_spike_faults(raw=True for the old); judge record sam_ok kemi front/back.


# chat 10 (first handover)
## Where things stand (the ONE handover, 15 lines at most: overwrite it at every stage switch; move the old one to notes/archive/brexit-is-done-handovers.md)
- **Newest work: branch `claude/open-wounds-chat10`** (also pushed to the main line if allowed; the next chat merges it first).
- **Locked by Sam:** the script, who is where, every background action, the three places' briefs, the cut on the lunge; film order; all three in May's place and size on screen (face centre about 62-64% across, eyes on row 700), May about waist up (note 9); the cast (no more character work, Sam 24 Nov).
- **Rules that bite next:** 74 (May's hand gestures and head on her line), 41 (hands on the steel bars, shot 2), 5 (feet on boards, struck wolves react).
- **Done (chat 10):** source/brexit_is_done.py (milburn's frame route; MAP at the top): shot 1 draws: May seated turned screen-left in the slatted room, lens 1450 (wider than the 1800 plan, note 9), her chair shown (the tall frame shows her lap), a dark floor (Added). Board for shot 1 (story/brexit-is-done-board.txt) sent to Sam and recorded. Fixed in the film's code: the drawing scale set before the room paints (frame 1 lost the floor).
- **Next:** on Sam's Y to shot 1's board: Opus high: shot 2 (Kemi in May's place and size, the site, items 6-9 by the background-action table), its board row, then shot 3; May's gestures and lips (moves file) before the animatic. On a note: fix the drawing, never the camera he approved.
- **Needs Sam:** Y or N to shot 1's board (framing, the chair and floor showing).
- **Read:** `guides/job-packs.md` Build; notes/archive/brexit-is-done-sets.md shot table and background action; brexit_is_done.py MAP.
- **Open rule requests:** none.
- **For Claude:** seated(img, who, L, X, d, t, yaw, pose, chair) draws anyone seated through a LevelCam; shot numbers live in dicts (MAY) because the board reads every upper-case number as a beat; board --shots 1 until shot 2 draws (picture raises NotImplementedError past 7.5 s).


# chat 10
## Where things stand (the ONE handover, 15 lines at most: overwrite it at every stage switch; move the old one to notes/archive/brexit-is-done-handovers.md)
- **Newest work: branch `claude/open-wounds-chat10`** (also pushed to the main line if allowed; the next chat merges it first).
- **Locked by Sam:** the script, who is where, every background action, the three places' briefs, the cut on the lunge; film order; all three in May's place and size (head top, eye row 700, chin, face centre about 64% across), May about waist up; the cast (no more character work); the seated bottom and knees are reserve job R7 (Sam, 24 Nov: "list it as a reserve job"), never worked on in this film.
- **Rules that bite next:** 74 (each wolf's and worker's beats; May's gestures), 41 (hands on the steel bars), 5 (feet on boards, struck wolves react).
- **Done (chat 10):** source/brexit_is_done.py draws all three shots (people placed and matched, places from the places file; Kemi's concrete frame moved back to 26 m so the grey sky shows; Blair's doors open on shot time). Board of all three sent to Sam and recorded. Sam's note 12 (seated knees, no bottom): a kit stopgap (views.knee_cap, views.seat_bottom), check castsheet.seated_faults, reserve job R7.
- **Next (Opus high: new moves):** shot 2's background action by the sets file's table (wolf.py kit; workers through standing(); dust and blood as approved), then shot 3's chase and the lunge, then the moves file (May's gestures, lips on stand-in timing, eyes off-frame left for all three: the `look` channel), then the Sonnet chat for the animatic (finish.py with the Hook Text and sign-off). Sam asked for the animatic next: no more boards unless he asks. The JUDGE stop is skipped by Sam's Override (24 Nov) until R7.
- **Needs Sam:** his eye on the board (any note to the next chat); nothing blocks.
- **Read:** `guides/job-packs.md` Build; notes/archive/brexit-is-done-sets.md background action; wolf.py catalogue line; brexit_is_done.py MAP.
- **Open rule requests:** none.
- **For Claude:** rerun `python3 source/kittests.py` first (chat 10's full run was stopped mid-way; people_from_a_description passes after the SEAT_DROP name clash was fixed: the new constants are BOTTOM_*); shots' numbers live in dicts (MAY, KEMI, BLAIR) because the board reads upper-case numbers as beats; places.LevelCam.of(desc, view).



## Where things stood (chat 11) (the ONE handover, 15 lines at most: overwrite it at every stage switch; move the old one to notes/archive/brexit-is-done-handovers.md)
- **Newest work: branch `claude/open-wounds-chat11`** (also pushed to the main line if allowed; the next chat merges it first).
- **Locked by Sam:** the script, who is where, every background action, the three places' briefs, the cut on the lunge; film order; all three in May's place and size (head top, eye row 700, chin, face centre about 64% across), May about waist up; the cast (no more character work); the seated bottom and knees are reserve job R7, never worked on in this film.
- **Rules that bite next:** 74 (the guests' and wolves' beats in shot 3; May's gestures), 5 (people through the doorway, never the wall; the tray lands), 41 (hands on the tray; tubes in hands).
- **Done (chat 11):** shot 2's whole background action by the sets table (source/brexit_is_done_action.py): W1 digs, Wa/Wb leap from the left, knock him down (lying.fall), feed out of step, his hat flies and rolls, the shovel falls flat, scraps, drops that land and soak, a pool; W2 sprints the 9.6 m lift and leaps out of frame left, Wc/Wd chase, skid, snarl, turn, pace back; W3-W5 jab tubes, We/Wf lunge and flinch, Wg circles, W5's swing stops on a standard; Wh sits, Wi paws (grooves stay), Wj/Wk walk across in hats and vests. Shared: places.paint_with (actors among pieces far to near), crowd `hats: hardhat` (people_hats.hardhat), figure.SIDE_ON (a side-on arm is read as side-on). Kit tests: all pass (womens_builds and kit_people_never_generic rerun alone after the mid-run edit).
- **Next (Opus high: new moves):** shot 3's chase and the lunge (room_actors in the action file: the four guests through the doors at 0.4, the tray, Wl-Wo after them, Wp's leap from frame right cut at 9.4 s; guests are crowd `guest` 0-3), then the moves file (May's gestures, lips on stand-in timing, all three looking off-frame left: the `look` channel), then the Sonnet chat for the animatic (finish.py, Hook Text, sign-off). No more boards unless Sam asks.
- **Needs Sam:** nothing blocks.
- **Read:** `guides/job-packs.md` Build; notes/archive/brexit-is-done-sets.md background action (shot 3 table); brexit_is_done_action.py MAP; wolf.py catalogue line.
- **Open rule requests:** none.
- **For Claude:** views.person's returned points are person units from the neck base, unmirrored (action file's `_screen` turns them to pixels; move to shared: views); the site's outer scaffold seed went 3 -> 13 so no barrier hides the bar fight (dressing only); overrides.log recorded chat 10's prompt to this chat as "sam" because it quoted Sam's Override: source/override.py should count only Sam's own typed messages (move to shared fix, next chat checks it first).




# Chat 12 handover (moved by chat 13, 25 Nov)
## Where things stand (the ONE handover, 15 lines at most: overwrite it at every stage switch; move the old one to notes/archive/brexit-is-done-handovers.md)
- **Newest work: branch `claude/bold-maxwell-31au7y`** (also pushed to the main line if allowed; the next chat merges it first).
- **Locked by Sam:** the script, who is where, every background action, the three places' briefs, the cut on the lunge; film order; all three in May's place and size (head top, eye row 700, chin, face centre about 64% across), May about waist up; the cast (no more character work); the seated bottom and knees are reserve job R7, never worked on in this film.
- **Rules that bite next:** 5 (nothing through anything: a runner's back foot near a wolf's jaws; the tray lands), 74 (May's gestures on her words), 89 (the chase's critique pack before the animatic).
- **Done (chat 12):** blind judge round on redrawn outlines (May and Blair clear; Kemi turned/seated woman 2, Sam's Y stands). Shot 3 built: 14 passes (the four through the doors, then back across, staggered), the tray flies on at the butler's swerve, hops and rattles flat, three glasses shatter into pools that stay, four wolves at their heels at the guests' pace, Wp leaps in above-right of Blair's head 9.0-9.33 at 2.3 m. Shared fixes: soft shadows were SOLID BLACK on every frame (ink.glaze; wolf._blend, shot 2 too); crowds made before the kit loads drew the bald stand-in head straight on (people.crowd_person; kittest kit_people_never_generic now catches it, example notes/learn/crowd-front-head/); front-on wolf 1.38x too big (wolf.FRONT_K); places.paint_with `beyond`: people in the corridor clipped to the doorway, behind the swinging leaves.
- **Next (Opus high: new moves):** first watch shot 3 whole at phone size and full size (python3 source/brexit_is_done.py stills OUT 17.5..26.9 every 1/12): legs at the new run stride (0.95 m), every wolf's jaws against the runner ahead, the tray and glasses; then its critique pack (rule 89); then the moves file story/brexit-is-done-moves.txt (May: hands low, one open palm turning up as her photos; lips on stand-in timing via mouths.track; blinks; head life; all three `look` off-frame left), as milburn.py's face_sp/acted; then the Sonnet chat for the animatic.
- **Needs Sam:** nothing blocks.
- **Read:** `guides/job-packs.md` Build; figure-rig 6 (mouths, eyes lead); milburn.py face_sp/acted (lines 195-260) and story/milburn-moves.txt head; brexit_is_done_action.py MAP (shot 3).
- **Open rule requests:** none.
- **For Claude:** 8 old film files still draw see-through fills with Draw(img,'RGBA') on RGBA frames (grep): move to ink.glaze when one is touched. The evening gown reads as a burgundy tunic and trousers front-on (skirt drawn only turned): cast locked, name it to Sam with the animatic, not fixed here. override.py's "sam" logging of a quoted Override (chat 11's note) still unchecked. castsheet._same_outlines (the judge re-asked only when the outlines change, pixel for pixel) runs for this film only, as judge.py is this film's: move to shared.



# Chat 13 handover (moved by chat 14, 25 Nov)
## Where things stand (the ONE handover, 15 lines at most: overwrite it at every stage switch; move the old one to notes/archive/brexit-is-done-handovers.md)
- **Newest work: branch `claude/open-wounds-chat13`** (also pushed to the main line if allowed; the next chat merges it first).
- **Locked by Sam:** the script, who is where, every background action, the three places' briefs, the cut on the lunge; film order; all three in May's place and size (head top, eye row 700, chin, face centre about 64% across), May about waist up; the cast (no more character work); the seated bottom and knees are reserve job R7, never worked on in this film (R7 runs in its own chat since 25 Nov: session_01U3pKR21qH3HD4urog8SVBy; its new lower body is switched OFF for this film).
- **Rules that bite next:** 74 (May's gestures land on her words), 5 (nothing through anything: hands on the chair arms, Kemi's hands), 85 (cost watch).
- **Done (chat 13):** kit tests: the start-up run passed (139); after the fixes, the run, chase, gait and moves tests passed. shot 3 watched whole and fixed: runners sank into a lunge (shared run: a foot is down for at most 0.75 leg of travel, moves.RUN_SWEEP; kittest run_hips_stay_up, example notes/learn/run-lunge/); guests met head-on nose to nose and a wolf ran through a guest and past a hand (now waves: everyone in frame runs the same way, two abreast, the near one leading by 0.45 s, both wolves behind; shared checks moves.head_on and moves.within_reach, kittests movers_never_meet_head_on and side_by_side_out_of_reach, examples notes/learn/chase-meetings/). 14 passes became 11 (no animatic had them). Critique pack r5 (source/data/critique/brexit-is-done/r5-p1): see the line below.
- **Next (Opus high):** first, Sam's Y (25 Nov, chat 13, Q1): "the full kit tests run only when a chat changed a shared tool, and always before an animatic and a final render; a chat that changed only its film's files skips the run and the wait": take it through the proposal route (`source/propose.py new kit-tests-when`, pack, judge, record), then build it in handover.py's start-up/end check with a kittest. Then fix critique r5's faults as one list (`critique.py record` printed them; S4, S1 and panel 1-2 A1 were my strip crops, marked false): (a) the lunge wolf shows only as a brown blob with teeth at the right edge for 2 frames (26.75-26.83): make it read as a wolf leaping at his head in the frames before the locked cut; (b) side-on runners: the far arm's round hand shows on the chest while its arm is hidden (P5); (c) near-lane runners tread on the fallen tray and it never moves (rule 5): it skids or tips, or their feet clear it; (d) the tray reads as a disc and the flutes as specks at phone size, and its flat landing and the pools did not read in the strip: look at full size; (e) can't-tells: wolves long and stretched in run frames, Blair's hair a helmet. P7 (Blair's knee balls, no bottom) is R7, locked: name it to Sam with the animatic. Then `critique.py fixed`. Then the moves file story/brexit-is-done-moves.txt and its film side (acting.py FILMS has only blessed and milburn: add `_brexit`, as `_milburn`): May (hands low, one open palm turning up as her photos; small nods on "referendum" and "wolves"), Kemi (staring at the interviewer, a curt nod on "job"), Blair (the big grin held from 25.0); lips on stand-in timing (mouths.track), blinks (F.blinks), head life (headlife) for all three, all three `look` off-frame left; then the Sonnet chat for the animatic (tick the brief checklist first).
- **Needs Sam:** nothing blocks.
- **Read:** `guides/job-packs.md` Build; acting.py MAP (lines 1-90) and FILMS (840-905); milburn.py face_sp/acted (195-260); brexit_is_done.py seated/standing (88-150).
- **Open rule requests:** none.
- **For Claude:** moves.head_on / within_reach (shared, catalogued) run in kittests on this film's chase: a later film with movers calls them on its own table (moves.chase_movers). 8 old film files still draw see-through fills with Draw(img,'RGBA') (move to ink.glaze when touched). The evening gown reads as tunic and trousers front-on and side-on mid-stride: cast locked, name it to Sam with the animatic. override.py's quoted-Override logging still unchecked. castsheet._same_outlines is this film's only: move to shared. The stills command takes times one by one (the old handover's "17.5..26.9" form fails).



### Chat 14 handover (archived chat 15)
- **Newest work: branch `claude/open-wounds-chat14`** (also pushed to the main line if allowed; the next chat merges it first).
- **Locked by Sam:** the script, who is where, every background action, the three places' briefs, the cut on the lunge; film order; all three in May's place and size, May about waist up; the cast (no more character work); the seated bottom and knees are reserve job R7 (its own chat, switched OFF here).
- **Rules that bite next:** 74 (moves land on their words: check the clip, not just `acting.py check`), 5 (Blair's hands on the chair arms; the kicked tray), 85 (cost watch).
- **Done (chat 14):** kit-tests-when through the proposal route (judge picked a different version from Sam's Y: Q1 to Sam, not built yet). Shot 3 critique r5 fixed as one list: the lunge wolf's head, eye, jaws and paws in frame for 4 of its 5 frames; shared: dark sleeves lifted so a black arm over a black jacket reads (views.sleeve_colour, kittest dark_sleeve_reads), loose floor things kicked along by feet (moves.kicked/trodden, kittest trodden_things_move); tray rim, shine, handles, flute stems. The moves: story/brexit-is-done-moves.txt and the film's side (acting.FILMS 'brexit-is-done'; brexit_is_done.py faces and moves: word_at, TRACK lips, BLINKS, head life on a stand-in loudness, MOODS); acting kit: any sitting-kit pose as a stance, seated gestures keyed from rest (Blessed draws unchanged: kittest moves_from_the_acting_list).
- **Next (Opus high, a new build):** build Sam's acting plan ("Acting plan" below, 25 Nov): every beat of all three lines in the moves file (new hand places, moods per beat, May in motion from the first drawing), `acting.py check`, then a short clip of each line, watched at phone size and at full size (hands on laps/chair arms, nothing through anything), fixed, sent to Sam (clips need no yes). Then the Sonnet chat: tick the brief checklist, the animatic (finish.py on the clean render, Hook Text and sign-off), send it to Sam with the named items: P7 Blair's knees/no bottom (R7, locked), the evening gown reads as tunic and trousers mid-stride (cast locked), Blair's hair a smooth helmet (cast locked), the run's long stretched wolves (the approved shared wolf). Then wait for his notes.
- **Needs Sam:** Q1 (kit tests: the judged version or his own) — does not block the animatic.
- **Read:** `guides/job-packs.md` Build; acting.py MAP (lines 1-90); the Acting plan below; story/brexit-is-done-moves.txt; brexit_is_done.py faces and moves (search 'faces and moves').
- **Open rule requests:** none.
- **For Claude:** stills times are written 01.00 in file names. May's palm: the right hand ('palm up' place, 3.5-6.5 s). The start-up kit run was stopped and rerun on chat 14's final code (notes/logs/kittests-last.log). castsheet._same_outlines still film-only: move to shared.


## Chat 15 handover (archived chat 16)
- **Newest work: branch `claude/brexit-chat15`** (also pushed to the main line if allowed; the next chat merges it first).
- **Locked by Sam:** the script, who is where, every background action, the three places' briefs, the cut on the lunge; film order; all three in May's place and size, May about waist up; the cast (no more character work); the seated bottom and knees are reserve job R7 (its own chat, switched OFF here).
- **Rules that bite next:** 5 (nothing through anything: the fallen worker's limbs on the ground), 89 (a fresh look before anything goes to Sam), 85 (cost watch).
- **Done (chat 15):** Sam's acting plan built in story/brexit-is-done-moves.txt (every beat of all three lines: May in motion from the first drawing, finger, tap, palm, chops, open hands, satisfied smile; Kemi's press, point back over her shoulder at the wolves, chop, pats; Blair's palms, hand to chest, chop, palm flip, shrugs, palms out), a mood per beat (brexit_is_done.py MOODS); 19 hand places moved to the shared library (acting.PLACES); `final` clip command; acting.py check passes; two fresh-look hunts, their acting faults fixed. Kemi's clip sent. kittest seated_r7_switch: Blair's stale fingerprints re-taken (only chat 14's sleeve lift moved him).
- **Next (Opus medium, a fix from a clear list):** shot 2's background workers, first seen moving this chat: the 7 body-check lines in Exceptions (fallen worker 1's arms and neck 8.67-8.92 s, workers 3 and 4's far arms 8.17 and 9.67 s): fix the drawings in brexit_is_done_action.py, render `final OUT --small --span 7.5 17.5` until the body check is clean. Then open the Sonnet chat: tick the brief checklist, the animatic (finish.py on the clean render, Hook Text and sign-off), send with the named items (R7 knees/no bottom, gown, Blair's helmet hair, the stretched run wolves, the critique's left items below).
- **Needs Sam:** "Override" to send May's and Blair's clips (fixed after the second fresh look; the tools allow no third); Q1 (kit tests) still open — neither blocks the animatic.
- **Read:** `guides/job-packs.md` Notes round; brexit_is_done_action.py MAP; the Exceptions rows for shot 2.
- **Open rule requests:** none. Tool gap for the proposal route: a video fixed after hunt 2 cannot pass the send guard (no third hunt allowed); a "verify the fixed frames" look is needed.
- **For Claude:** critique left (named, not acting): R7 knees/May's chair (locked), May/Blair hair (cast locked), shot 3 floor plates and props, the white wolf reads as a rug, wolf scale doorway vs lunge, the doorway frame 1. Kemi points back over her near shoulder (the scaffold wolves) - the critic thought the pack is on her other side; kept: "backwards" is behind her.


### chat 17 (archived by chat 18, 26 Nov)
## Where things stand (the ONE handover, 15 lines at most: overwrite it at every stage switch; move the old one to notes/archive/brexit-is-done-handovers.md)
- **Newest work: the main line** `claude/create-claude-md-oe8z4g` (chat 16 pushed there).
- **Locked by Sam:** the script, who is where, every background action, the three places' briefs, the cut on the lunge; film order; all three in May's place and size, May about waist up; the cast (no more character work); the seated bottom and knees are reserve job R7 (its own chat, switched OFF here).
- **Rules that bite next:** 89 (a fresh look before anything goes to Sam), 74 (moves checked against the acting list before the animatic), 85 (cost watch).
- **Done (chat 17):** animatic sent to Sam under Override (25 Nov): drawn, then held by the picture checks (16 faults: hands on May 1.75/2.83 s, Kemi 9-12.4 s, guests 18-25 s; the 'mirrored' poses = locked camera, to list; Blair's RESTS rows); finish.py added Hook Text, captions (film now has caption_at) and sign-off; file animations/drafts/brexit-is-done-animatic.mp4. Quick pre-flight lists 34 faults (25 depth-order, 2 pop-ins, 2 outlines, 2 bookcases, no PLAN/BENCHMARK/audit). Shared fixes: posecheck surfaces, cover.py error names the time.
- **Next (Sam: finish the seated job R7 first, then run the checks):** R7 chat 7 builds the seated legs; then switch them on here, fix the 16 picture-check faults and the 34 pre-flight faults (Opus medium), render again.
- **Needs Sam:** notes on the animatic; Q1 (kit tests) open.
- **Read:** `guides/job-packs.md` Checks and animatic; the Brief checklist at the top of this file.
- **Open rule requests:** none. Tool gap for the proposal route: a video fixed after hunt 2 cannot pass the send guard (no third hunt allowed); a "verify the fixed frames" look is needed.
- **For Claude:** critique left (named, not acting): R7 knees/May's chair (locked), May/Blair hair (cast locked), shot 3 floor plates and props, the white wolf reads as a rug, wolf scale doorway vs lunge, the doorway frame 1. Kemi points back over her near shoulder (the scaffold wolves) - the critic thought the pack is on her other side; kept: "backwards" is behind her.



## Where things stand (chat 18) (the ONE handover, 15 lines at most: overwrite it at every stage switch; move the old one to notes/archive/brexit-is-done-handovers.md)
- **Newest work: the main line** `claude/create-claude-md-oe8z4g` (chat 18 pushed there and to `claude/vigilant-meitner-mg5lag`).
- **Locked by Sam:** the script, who is where, every background action, the three places' briefs, the cut on the lunge; film order; all three in May's place and size; the cast; every camera and framing; seated legs OFF (R7 chat 9 still open, not yet the default).
- **Rules that bite next:** 41 (every arm ends in a visible hand), 89 (a fresh look before anything goes to Sam), 85 (cost watch).
- **Done (chat 18):** the 03:20 scheduled chat never ran (no project, wrong model); chat 18 took the job. Hands: raised fingers and the over-the-shoulder point are bent on purpose (acting.RAISED, shared); Kemi's near hand no longer hides in her braids (point back mid); Kemi's chop is 'chop wide' (new shared place); the bar men's hands drawn over their tubes (grip_hands); side-on runners open the back elbow (moves.open_back, shared, opt-in): the runner and guests' hidden hands down to single drawings. Mirrored poses listed (THREE_QUARTER_OK + Exceptions rows); Blair's RESTS rows added.
- **Hand faults left (scratch probe: picture checks on a span, 4 workers):** May R in sleeve 4.42, 4.92 (the chops: rising from rest the forearm aims at the lens; the wide chop did not cure May); Kemi R 12.42 (one drawing, rest to chop); runner far hand single drawings 10.75-12.08, worker 3 at 11.67; guests 2/3 hand over each other 18.33-18.67 (out of the doors side by side); guests' far hands single drawings 20.9-24.8; Blair RESTS: elbows float 3 cm (17.83) and sink 1 cm (18.67): fix the armchair pose or the rows' times.
- **Pre-flight (--text) 39:** 25 depth-order lines (worker v. ground/frame at 25-27 m: painting order, to list; the corridor guests 18.25-19.0 look clipped to the doorway by eye, so likely the check not knowing the doorway cut: confirm full size and list); 2 pop-ins (guests through the doors: ALLOWED_POPS with why); 2 outlines (Blair 502,14; May 674,14); 2 bookcases (built-in wall units: list); 5 captions too fast (new: finish.py's caption grouping); no PLAN, BENCHMARK, audit.
- **Next:** chat 19, Opus medium: finish the hand faults and the pre-flight list above, look at every changed frame (rule 89), then open the Sonnet chat: full pre-flight, animatic (final --small, finish.py), send, push.
- **Needs Sam:** notes on the animatic; Q1 (kit tests) open.
- **Read:** `guides/job-packs.md` Checks and animatic; the Brief checklist at the top of this file.
- **Open rule requests:** none. Tool gap: no shared way to run the picture checks on a span (chat 18 used a scratch probe; worth a `preflight.py --span`).
- **For Claude:** probe = preflight.install_probes(film) then preflight.probe(t, film.picture) in a Pool, then preflight.picture_faults(film, name, recs, 12). Freeze count rose to 21 before this chat.


Handover check (chat 18), answered: the four "SENTENCE lost from CLAUDE.md" lines are from other chats' commits (34f49840, 0945cc85); FREEZE 20 to 21 predates this chat; COST: no estimate in the ledger yet (chat 19 sets one); KIT: shared tools changed (acting places, moves.open_back): Sam's kit-check question goes with the animatic (rule 90: the final runs it).

## Chat 15 end check, named
- CLAUDE.md SENTENCE alerts: Sam's own edits (34f49840, 0945cc85), named as chats 1-14 did. COST: no ledger estimate (named since chat 4).
- FINDER: chat 15 built new moves (the acting plan), not a note, so it searched the film's code on purpose.
- Branches not this film's: claude/kit-tests-when-build (the kit-tests-when proposal's own build chat), and the GTA branches (claude/gta-v5-sound-draft, claude/gta-chat46-build, claude/dreamy-fermi-vkhutz, claude/gta-chat31): left to their chats.
- Kit run at start: seated_r7_switch red (Blair's stale fingerprints: only chat 14's sleeve lift moved him; re-taken, passes); finished_films_keep_their_bookmark red from this chat's clip command loading a finished film's sound file (removed; passes).

## Chat 16 end check, named
- CLAUDE.md SENTENCE alerts: Sam's own edits (34f49840, 0945cc85), named as chats 1-15 did. COST: no ledger estimate (named since chat 4).
- Branch claude/r7-chat4: reserve job R7's own chat (the seated bottom and knees, switched OFF here); left to it. Other branches as chat 15 named.
- Shared change: lying.blend (trunk keeps bone lengths) is also used by leanout.py (GTA shot 4, finished): its in-betweens can only get more rigid; kittests lying* and finished_films_keep_their_bookmark pass.

## Chat 17 end check, named
- FINDER: 9 hand searches of film code were to find a crash in the pre-flight (not a note). Branches not this film's (kit-tests-per-film, GTA ones): left for their chats. CLAUDE.md SENTENCE alerts: Sam's own edits, named since chat 1. COST: no ledger estimate (Sam's Q9, N).
- NOTES length: moved at next stage. KIT TEST cost_rows_reach_the_main_line crashes here (not this film's code): for a tool chat. PUSH: sent at this handover.


## Moved from the notes at chat 19 (built; kept for reference)

## Acting plan (Sam, 25 Nov, chat 14: "really fluid acting throughout ... a good acting plan for everyone's lines ... contextually based on the script ... make sure it's implemented")
Stand-in word times (s, film); re-timed on Sam's takes. Every move lands on its word (rule 74), the face leads the hand by a
drawing or two, every gesture has an anticipation and a settle, nobody is ever fully still (idle sway, breathing, blinks).
Hands never pass through anything (rule 5): May's lap and chair, Blair's chair arms. All three talk to the unseen
interviewer off-frame left; the eyes hold on them except where named.
**May (0.0-7.5): the hook is her movement from the first drawing.**
- 0.0-0.6 already in motion: a small breath in, shoulders lift, she shifts forward on the seat and her chin comes up (about to correct someone).
- "Prime" 0.78: head tips a touch, brows lift, a thin patient smile (talking down to the PM).
- "would do well" 1.88: her right forefinger comes up from the lap, a schoolmistress's raised finger, a small side-to-side head shake.
- "remember" 2.25: the finger taps the air once, she leans in, brows up.
- "had" 3.16: the finger opens into a palm; "referendum" 3.53: palm turning up towards the interviewer (photo 1), a small nod.
- "that referendum" 4.62: the same hand chops down twice, firm nods with each (it was decided).
- "British" 5.72: both hands open outward a little (the public); "chose" 6.45: a tiny pause on the face, eyebrows up.
- "wolves" 6.63: said flat and certain: a firm nod, hands settle in the lap, lips press into a tight satisfied smile; holds to the cut with a small brow raise and a blink.
**Kemi (7.5-17.5): deadpan, ramrod straight; the carnage behind her is never acknowledged.**
- 7.5-8.1 before she speaks: a slow blink, a small weight shift, chin set; she never glances back.
- "Andy" 8.1: a little head tilt with disdain (lips tighten); "less" 9.68: the near hand comes up, palm down, pressing.
- "backwards" 11.03: a thumb jerked back over her shoulder (towards the wolves behind her: the joke), eyes still on the interviewer.
- "job" 12.61: a flat hand chops once; the curt nod.
- "reducing" 12.84: the hand pats the air down, level, like a manager giving targets.
- "British" 14.42: the hand opens; "faces" 15.77, "chewed off" 16.22-16.67: delivered in the same flat tone, a brisk single nod on "off"; hands back to her sides; she holds the stare, one blink, to the cut.
**Blair (17.5-26.9): the showman, breezy and charming, then the grin.**
- 17.5-18.0: settles back in the chair, a relaxed smile, head tilted.
- "Well" 18.0: both hands lift off the chair arms, palms open, a little shrug and head tilt.
- "opinion" 18.62: one hand to his chest (sincerity).
- "listen" 19.65: the hand comes forward, the Blair thumb-on-top chop, small; "anything" 20.27: a light shake of the head, a chuckle on the face.
- "Tony" 21.51: hand flat to his chest again, the big grin flashes, brows up.
- "invaded" 22.33: a breezy palm flip outward; "Iraq" 22.95: a shrug, eyebrows up, smile unbroken (no shame).
- "belong" 23.57: both palms open towards the interviewer; "Hague" 24.39: a nod, he leans back, hands return to the chair arms.
- 25.0-26.5: the grin held about 1.5 s (locked), small head life only; he doesn't see the wolf. 26.5: the lunge; cut (locked).
**Built (chat 15):** as above, with three changes found by looking: May's raised finger tipped towards the listener (upright, a lone finger read rude); Kemi gestures with her far hand (the near hand in front of her read as holding her stomach) and points with a finger, not a thumb (our round hands have no thumb); Blair's near hand opens to its own side (in front of the chest the two hands read as one).
**Built where:** story/brexit-is-done-moves.txt (blocks per shot; new hand places named there: finger up, chop, thumb back, pat down, chest, palms out), the film side in acting.FILMS and brexit_is_done.py faces and moves (moods for each beat). Checked: acting.py check (every move lands), a short clip of each line, looked at whole (CLAUDE.md "Notes on movement get a short clip").

## Plan extras (rules 24-26, 54, 55): ambition estimate as a table, one row per new build and risky move, each with
its own share of a week and, for anything split into parts, how its ending looks and which parts the camera sees
break; eyelines and holds per shot; every sound effect (what, when, needed by); bleeped words (said, or a gap left?)

Every person, set, prop, pose and move in the brief gets a row: KNOWN (its kit-catalogue line, pose-gallery row or
"Passed the critique" row: almost free) or NEW (priced; drawn alone and critiqued before the cast sheet, rule 89).

First line: how much of the total is unmeasured. Each cost is the nearest measured past cost in `notes/ledger/`
(name the film and row), or 'unmeasured'; no padding, no multipliers. Each row names its stage (cast, sets, board, moves,
animatic1, round, final; board: the shot board of rule 11, ended by `rough.py sent Open Wounds (working name) OUT.jpg --delivered --board`; one 'round' row per notes round, priced from past films' real rounds); the stage totals go
into `ledger.py estimate Open Wounds (working name) PCT --stages "cast 2, sets 2.5, ..."` and each stage's end runs `ledger.py stage FILM NAME`.

| thing, build or risky move | KNOWN (where) or NEW | why (3D? parts the camera sees) | stage | estimate (% of a week) | measured from | spent |
|---|---|---|---|---|---|---|
|   |   |   |   |   |   |   |

## Where things stand (the ONE handover, 15 lines at most: overwrite it at every stage switch; move the old one to notes/archive/brexit-is-done-handovers.md)
- **Newest work: the main line** `claude/create-claude-md-oe8z4g` (chat 19 pushed there and to its own branch).
- **Locked by Sam:** the script, who is where, every background action, the three places' briefs, the cut on the lunge; film order; all three in May's place and size; the cast; every camera and framing; seated legs OFF (R7 not the default for this film).
- **Rules that bite next:** 89 (the fresh look: the full pre-flight refuses until the critique pass is clean or named), 41 (hands), 85 (cost watch).
- **Done (chat 19):** May's chop is now 'chop raised' (shared place: forearm upright, hand clear of the sleeve); Kemi 12.42 passes; guests 1-3 spaced in the doorway (no hand on another); Blair's resting elbows: the float was the check counting gestures (kitchecks.rests now skips lifted arms, still tests sinking), the sink fixed in the shared acting kit (elbow stays on the armrest mid-gesture); runner and guests' far hands: HANDS_OK rows (real staging); 4 pop-ins: ALLOWED_POPS rows; 34 pre-flight lines answered in Exceptions; PLAN, BENCHMARK and the body audit built (audit: 0 faults); cost estimate 52% (44% spent). New: `preflight.py FILM OUT --span T0 T1` (picture checks on a few seconds); waivers match a depth line whatever its pixel count.
- **Next:** chat 20, Sonnet: the full pre-flight (python3 source/preflight.py brexit-is-done OUT); every new line fixed or answered (waivers.py todo); the critique pass (rule 89); the animatic (final --small, finish.py: Hook Text and sign-off); send it to Sam with the faults named; push the main line and animations/drafts; push notification. Stop after one animatic.
- **Needs Sam:** notes on the animatic; Q1 (kit tests) open.
- **Read:** `guides/job-packs.md` Checks and animatic; the Brief checklist at the top of this file.
- **Open rule requests:** none.
- **End check (chat 19), answered:** branches claude/gta-v5-sound-draft, gta-chat46-build, dreamy-fermi-vkhutz, gta-chat31 are GTA's, left to their chats; the CLAUDE.md SENTENCE lines are Sam's own edits (34f49840, 0945cc85), named since chat 1; FREEZE 20 to 21 predates chat 19; RECORD lines for FILM and patriots2 are the usage text in pre-flight's own help, not runs (chat 19 ran only --span and --text, which save no record).
- **For Claude:** shared changes this chat: acting.PLACES 'chop raised'/'chop raised low', acting._elbows_on_rests, kitchecks.rests 'moving', waivers._norm, preflight --span. Freeze count 21 predates chat 19. The scheduled-chat question (06:40 "investigate why the scheduled job was set up wrong") was answered in chat 18: it had no project attached and the wrong model.


### chat 20 handover
## Where things stand (the ONE handover, 15 lines at most: overwrite it at every stage switch; move the old one to notes/archive/brexit-is-done-handovers.md)
- **Newest work: the main line** `claude/create-claude-md-oe8z4g` (chat 20 pushed there).
- **Locked by Sam:** the script, who is where, every background action, the three places' briefs, the cut on the lunge; film order; all three in May's place and size; the cast; every camera and framing; seated legs OFF.
- **Rules that bite next:** 59 (render lock), 89 (fresh look), 13 (every waived line has its row).
- **Done (chat 20):** full pre-flight clean (34 answered; 6 critique lines named). Fixed in the shared tools: the pass stamp now reads either spelling of a film's name (the render called it brexit_is_done, pre-flight brexit-is-done, so the render refused). Animatic drawn in 12 min: 3 hands lines (May 1.75 s, Kemi 12.42 s, scaffold workers 8.67 s) answered in Exceptions as real, seen full size. CLEAN render saved: animations/drafts/brexit-is-done-clean.mp4 (1.3 MB). Two old unsettled let-throughs settled (staging-stills routed; kit-tests-when false block).
- **STOPPED at finish.py:** it refuses: kit test finished_films_keep_their_bookmark fails because freeze count kit_files_loading_a_film_file is 21 against baseline 20. Predates chat 19; no list of which file. NOT hidden by moving the baseline.
- **Next:** chat 21, Opus medium: find which kit file started loading a film file (freeze.py count --list prints nothing for it) and fix it in the kit, or move the baseline only with Sam's Y; then Sonnet: python3 source/finish.py animations/drafts/brexit-is-done-clean.mp4 animations/drafts/brexit-is-done-animatic.mp4 --film brexit-is-done (no new render needed), send, stop.
- **Needs Sam:** typing "override" lets the animatic be finished now with the freeze check skipped (logged); otherwise it waits for chat 21.
- **Read:** guides/job-packs.md Checks and animatic; source/freeze.py count.
- **End check (chat 20), answered:** the GTA branches are GTA's; the CLAUDE.md SENTENCE lines are Sam's own edits, named since chat 1; FREEZE 20 to 21 is the open stop above; the RECORD line is my `preflight.py --help` (no run, saves nothing).
- **Open rule requests:** none. **For Claude:** kit-tests-when.md verdict is stale (record again); 4 GTA branches left to GTA chats.


## chat 21 handover
- **Newest work: the main line** `claude/create-claude-md-oe8z4g` (chat 21 pushed there).
- **Locked by Sam:** the script, who is where, every background action, the three places' briefs, the cut on the lunge; film order; all three in May's place and size; the cast; every camera and framing; seated legs OFF.
- **Rules that bite next:** 59 (render lock), 89 (fresh look), 13 (every waived line has its row).
- **Done (chat 21):** freeze stop fixed in the kit, baseline untouched: the 21st file was model_body_test.py (the finished model-body investigation, added 25 Nov), which redraws Islamocommunism and holds only that film's pieces; filed on the film side as source/islamocommunism_model_body.py. Freeze count back to 20, no faults.
- **Next:** chat 22, Sonnet: python3 source/finish.py animations/drafts/brexit-is-done-clean.mp4 animations/drafts/brexit-is-done-animatic.mp4 --film brexit-is-done (no new render; clean render 1.3 MB, drawn in 12 min in chat 20); send the animatic to Sam in the chat with any Checks line, its size and the 12 min; push main line and animations/drafts; push notification; stop.
- **Needs Sam:** nothing until the animatic.
- **Read:** guides/job-packs.md Checks and animatic.
- **End check (chat 21), answered:** QUICK CHECK islamocommunism (2 ALLOWED_POPS rows, aoc through the door) is the posted film, its code untouched; it shows only because the renamed test now sits under its name: left to that film, no change. Branches claude/gta-v5-sound-draft, claude/gta-chat46-build, claude/dreamy-fermi-vkhutz, claude/gta-chat31 are GTA's, left to GTA chats. The CLAUDE.md SENTENCE lines are Sam's own edits (named since chat 1).
- **Open rule requests:** none. **For Claude:** kit-tests-when.md verdict is stale (record again); 4 GTA branches left to GTA chats (named chat 20).


## Where things stand (the ONE handover, 15 lines at most: overwrite it at every stage switch; move the old one to notes/archive/brexit-is-done-handovers.md)
- **Newest work: the main line** `claude/create-claude-md-oe8z4g` (chat 22 pushed there).
- **Locked by Sam:** the script, who is where, every background action, the three places' briefs, the cut on the lunge; film order; all three in May's place and size; the cast; every camera and framing; seated legs OFF.
- **Rules that bite next:** 89 (fresh look; the send gate), 59 (render lock), 13.
- **Done (chat 22):** animatic made by finish.py (Hook Text, sign-off; 1.3 MB) and kept in animations/drafts; two tool bugs fixed in finish.py (it deleted its own inputs when they sat in animations/drafts; it did not keep the body-check records). Places kit test failed once inside the full run, passed alone (flaky, not a drawing fault).
- **Blocked:** the send gate refused the animatic: the clean render's body-check record (animations/drafts/*.bodycheck.json) was never pushed by chat 20, so this container has none, and rule 89 also wants a fresh critique. Nothing forged. Sam has NOT seen the animatic.
- **Next:** chat 23, Opus medium: either re-run the body check on the clean render (needs the drawing run again, about 12 min, Sam said no new render so ask or take it as routine under rule 59) or rebuild the record from the clean render's frames if humancheck can; then critique.py pack with a fresh helper, humancheck.py critiqued, finish.py from a copy outside animations/drafts, send, push, stop.
- **Needs Sam:** nothing.
- **Read:** guides/job-packs.md Checks and animatic.
- **End check (chat 22), answered as in chat 21:** branches claude/gta-v5-sound-draft, claude/gta-chat46-build, claude/dreamy-fermi-vkhutz, claude/gta-chat31 are GTA's, left to GTA chats; the CLAUDE.md SENTENCE lines (34f49840, 0945cc85) are Sam's own edits, named since chat 1.
- **Open rule requests:** none. **For Claude:** 4 GTA branches left to GTA chats; kit-tests-when.md verdict stale.



## Chat 24 handover (archived chat 25)
- **Newest work: the main line** `claude/create-claude-md-oe8z4g` (chat 24 pushed there).
- **Locked by Sam:** the script, who is where, every background action, the three places' briefs, the cut on the lunge; film order; all three in May's place and size; the cast; every camera and framing; seated legs OFF.
- **Rules that bite next:** 89 (fresh look; the send gate), 59 (render lock), 13.
- **Done (chat 24, Sonnet):** pre-flight run (film name with hyphens); clean render redrawn, 12m10s. The body check STOPPED it with 6 lines, held as source/data/brexit-is-done-clean.held.mp4 (+ .faults.json): R arm hidden behind the body comes out on the far side (workers 2 at 9.17s; shot 3 guests 1,2,3,4 at 18.42-20.08s); guest 4 at 19.67s forearms crossed (folded=True?). No animatic made, nothing forged, no exceptions written.
- **Next:** chat 25, Opus medium: look at those frames (held clip, .faults.json), fix the drawing of the hidden-arm pose in shot 2/3 crowd figures (no camera or shot change), redraw (Sonnet) with `python3 source/brexit_is_done.py final source/data/brexit-is-done-clean.mp4 --small` (pre-flight first: `python3 source/preflight.py brexit-is-done OUTDIR`, ~2 min), then critic helper, humancheck critiqued, finish.py, send.
- **Needs Sam:** nothing yet; the animatic is later than hoped.
- **Read:** guides/job-packs.md Checks and animatic.
- **Open rule requests:** none. **For Claude:** finish.py should keep the clean render's .bodycheck.json beside it in animations/drafts; preflight takes the hyphen film name; 4 GTA branches left to GTA chats.

## Where things stand (the ONE handover, 15 lines at most: overwrite it at every stage switch; move the old one to notes/archive/brexit-is-done-handovers.md)
- **Newest work: the main line** `claude/create-claude-md-oe8z4g` (chat 25 pushed there).
- **Locked by Sam:** the script, who is where, every background action, the three places' briefs, the cut on the lunge; film order; all three in May's place and size; the cast; every camera and framing; seated legs OFF.
- **Rules that bite next:** 89 (fresh look; the send gate), 59 (render lock), 13.
- **Done (chat 25, Opus):** the 6 body-check lines traced to one drawing fault: a runner's FAR arm (hidden behind the body) was opened at the back of each swing (chat 18's open_back), so its forearm stuck out of the middle of the back, its shoulder hidden (the waitress at 19.08 s, full size). Fixed in the shared kit: `moves.open_back(..., yaw=)` keeps the far arm's own bend; only the near arm opens (every film). HANDS_OK widened to the whole of shot 2 (workers 2) and shot 3 (guests), with their notes rows. Body check on every frame 7.5-26.75 s at full size (232 drawings): no lines. The crossed-forearms line (guest 4, 19.67 s) came from the same arm. Stills 19.08, 21.5, 23.0 s looked at full size: runners read.
- **Next:** chat 26, Sonnet: pre-flight (`python3 source/preflight.py brexit-is-done OUTDIR`, ~2 min), redraw `python3 source/brexit_is_done.py final source/data/brexit-is-done-clean.mp4 --small` (~12 min), critic helper, `humancheck.py critiqued`, finish.py, send the animatic with the Hook Text and sign-off; then stop for Sam's notes.
- **Needs Sam:** nothing; the animatic is next.
- **Read:** guides/job-packs.md Checks and animatic.
- **Open rule requests:** none. **For Claude:** finish.py should keep the clean render's .bodycheck.json beside it in animations/drafts; GTA branches left to GTA chats (named: claude/gta-v5-sound-draft, claude/gta-chat46-build, claude/dreamy-fermi-vkhutz, claude/gta-chat31); Sam told (chat 25) why the redraw took two hand-overs. Chat 25 end check answered: the two drafts' missing body-check records come only from chat 26's redraw; the 'Locked by Sam' and 'Just go' sentences are still in CLAUDE.md (re-wrapped over two lines, lines 20 and 91), so not lost; no pre-flight ran in chat 25 (only stills and a body-check sweep), so no record was due.



## Where things stand (R7 chat 15, 26 Nov, session_01U3pKR2jCSbFoPHuV4dYE3T; Sam: "These fixes were built specifically for Open Wounds ... Implement.")
Rules that bite next: 91 (Learn-First: quote it and what must be learned before each unproven pose), 87, 59 (render lock).
Done: R7's seated body tool (mode 'body': the 3D body under the posted outfit) proven on May, Kemi, Blair sitting upright on the
office chair (notes/archive/r7.md; sheets notes/learn/pose-kit/*-r7c15-before-after.jpg). Rule 91's list for this film is the section above.
Next: chat 27, Opus medium (building from a clear plan): (1) switch Open Wounds' seated people to mode 'body' (people.BEFORE_SEATED /
seat_r7, sheet_solid's spec: seat_solid='body', turned_curves 0, turned_bust 0.6); update kittest seated_r7_switch (Open Wounds now
on, by Sam's word, 26 Nov) and re-run it plus the ten R7 kittests (seated_r7_switch, short_top_hem, shoe_shapes, legs_apart_spread,
jacket_triangle, turned_curves, jacket_under_hem, leg_tone, back_clip, stray_ink); (2) May and Kemi: short clip of each shot
(final OUT --small --span) with the sheet checks (stray_ink, leg_tone) on sampled frames: the lean and nods are rule 91's
"leaning while seated"; (3) Blair's armchair: rule 91, "sitting other seats": reference photo, a sheet of Blair in mode 'body' on
the armchair beside the posted look, checks, before his shot switches; (4) background people (runners, the torn worker, men with
bars) stay on the house drawing (standing/running/arms not proven). Send clips and sheet; then the animatic (Sonnet).
Needs Sam: nothing until the clips and sheet. Read: guides/pose-kits.md; this section, rule 91's above; notes/archive/r7.md Where things stand.
Open rule requests: none. GTA branches (gta-v5-sound-draft, gta-chat46-build, dreamy-fermi-vkhutz, gta-chat31): GTA's, left.
Locked by Sam: the script, who is where, every background action, the three places' briefs, the cut on the lunge; film order; all
three in May's place and size; the cast; every camera and framing (seated legs OFF lifted by Sam, 26 Nov). For Claude: sheet_solid.tile shows the spec; solid_seat.LAST per drawing; body.SEAT_BACK_CORNER test flag.

## Where things stand (chat 27, 26 Nov, session_01U3pKR29EmmteJgw6u577Ng)
Rules that bite next: 91 (Learn-First: quote it first), 87, 59 (render lock).
Done: May (shot 1) on the seated body tool (people.SEAT_BODY, kittest seated_r7_switch updated, ten R7 kittests pass);
a loose fold tick on her back calf found by stray_ink on the clip frames, fixed in the shared drawing (solid_seat FOLD_MIN,
kittest fold_stub; the c15 sheets lose only tiny line hooks). Clip sent: animations/drafts/ow-shot1-may-body.mp4.
Correction: Kemi STANDS in shot 2 (not seated as the last handover said): standing is unproven (rule 91), she stays on the house
drawing; shot 2 needs no clip until standing is learned.
Next: chat 28, Opus high (learning a new seat is building new): Blair's armchair under rule 91: reference photo (Plan pack
search order), Blair in mode 'body' on the armchair (sitting.spec_armrests) beside the posted look, checks, a sheet; then his
shot switches (add 'blair' to people.SEAT_BODY). Then the animatic (Sonnet).
Needs Sam: his look at May's clip.
Read: guides/pose-kits.md; this section and rule 91's above.
Open rule requests: none. GTA branches (gta-v5-sound-draft, gta-chat46-build, dreamy-fermi-vkhutz, gta-chat31): GTA's, left.
Locked by Sam: the script, who is where, every background action, the three places' briefs, the cut on the lunge; film order; all
three in May's place and size; the cast; every camera and framing.
For Claude: people.SEAT_BODY / seat_body / BODY_SPEC; solid_seat._ink fold_min (kittest fold_stub). The pose test chat fixed the same knee tick with opt-in legs_soft: merge to one (move to shared).


## Where things stand (chat 28, 26 Nov, session_01U3pKR2gyjRcVjW35wkF7BD)
Rules that bite next: 91 (Learn-First), 59 (render lock), 30 (a note seen before).
Done (chat 27, parallel): May, Kemi (standing) and Blair (armchair) on the body tool (people.SEAT_BODY, STAND_BODY); the
body drawn over its own box, 3x faster (kittest solid_crop_same). Done (chat 28): Sam's animatic notes 13-18 saved with his voices and wolf growls (sounds/brexit-is-done/). Fixed 13 (the pounce lands on
him, he falls on it, a beat first), 14 (the bar fight), 15 (the corridor and who comes from where), 16 (wolf lines). Clips sent:
animations/drafts/ow-n13-14-site-attack.mp4, ow-n15-room-doors.mp4.
Next: chat 29, Opus medium: Sam's takes set the clock (LINES start/end from the takes, as cryminister._voices; mouths and head
life from the voice), the growl bed under shots 2-3 (note 17); a 10 s clip of each line's lips. Then the strike-lands check (13).
NO animatic: Sam waits for the new body kit across the film (the crowds: workers, guests). Rule 91 changed by Sam: remind him
of the learn-first suggestions in one line; checks only on his word.
Needs Sam: Q1, which Kemi take (Kemi.m4a 8.9 s whole line, or Kemi_2.m4a 5.8 s); no speech-to-text here to tell them apart.
Read: guides/job-packs.md "Notes round"; cryminister.py _voices/soundtrack (lines 136-215, 1593-1610).
Open rule requests: none. GTA branches (gta-v5-sound-draft, gta-chat46-build, dreamy-fermi-vkhutz, gta-chat31): GTA's, left.
Handover check: REFUSED on 11 STOPs, all May's seated cast sheet (no bum, legs one tone, judge record old), from the body-tool work
before this chat (nothing here touches sitting): first job of the body-kit chat. Finder: not used (the fixes were new builds).
Locked by Sam: the script, who is where, every background action, the three places' briefs, the cut on the lunge; film order; all
three in May's place and size; the cast; every camera and framing.
For Claude: legs_soft vs FOLD_MIN: two fixes for one knee tick, merge to one. ACT.LEAD/HIT/REACH/POUNCE, _exchange, _from_passage/PASSAGE_D; places_site double doors corridor/passage; WF.house_ctx.


## Where things stand (chat 29, 26 Nov, session_01J1JB7YdEy33J8jBD92qp7f)
Rules that bite next: 91 (Learn-First), 59 (render lock), 30 (a note seen before: 19 and 22 are kinds seen before).
Done (chat 29): speech-to-text installed (faster-whisper, setup.sh) and built as shared source/words.py (kittest words_from_takes);
Kemi's two files are her line's two halves (both used). Notes 17 (growl bed) and 18 (takes set the clock) fixed: film now 35.5 s.
Captions and lips on heard word times (subtitles.pieces, shared). Clip: animations/drafts/ow-voices-tony-shot3.mp4 (0.9 MB).
Running: chat 30 (session_01J1JB7WGFbaGz6YHKRXnSCz, Opus medium): notes 19-22 (Tony's hands, Tony's house look, Kemi's
face lines, the last pounce) and May's seated cast-sheet STOPs. It was told the new clock (send_message).
Next: when chat 30 finishes it opens the Sonnet animatic chat (Sam: "Once work is finished on both these chats render an
animatic"): finish.py on the clean render (Hook Text, sign-off), sent in the chat. No other chat waits on this one.
Needs Sam: nothing.
Read: guides/job-packs.md "Checks and animatic"; this section.
Open rule requests: none. Branches claude/gta-v5-sound-draft, claude/gta-chat46-build, claude/dreamy-fermi-vkhutz, claude/gta-chat31: GTA's, left.
Finder: not used (chat 29 built the voice clock new; no note's fix). Locked by Sam: the script (now as Sam recorded it), who is where, every background action, the three places' briefs, the cut on
the lunge; film order; all three in May's place and size; the cast; every camera and framing.
For Claude: LINES[i]['words'] (absolute), WD.track/at_word, SHOTS built from PRE/POST/GRIN_AFTER/LUNGE_AFTER_GRIN; ACT.LUNGE_T set
from the 9.4 s reference; CHASE_DELAY (uc) in blair_shot; GROWLS/BED_DIP_DB; `brexit_is_done.py sound`. legs_soft vs FOLD_MIN still to merge.


## Where things stand (chat 30, 26 Nov, session_01J1JB7WGFbaGz6YHKRXnSCz)
Rules that bite next: 91 (Learn-First), 59 (render lock), 30 (19 and 22 were kinds seen before).
Done (chat 29): Sam's takes set the clock (film 35.5 s), growl bed. Done (chat 30): notes 19-22 fixed with a check each (in the
notes table); clips animations/drafts/ow-n19-22-tony.mp4, ow-n21-kemi.mp4. Cast sheet: 40 STOPs to 22 (the tone check now
follows Sam's 26 Nov note 1, one tone for legs side by side; the old bottom spy skips the body kit, the picture judges it).
Next: Sonnet chat (opened by chat 30): the animatic (Sam: "Once work is finished on both these chats render an animatic"):
finish.py on the clean render (Hook Text, sign-off), sent in the chat. Then a body-kit chat (Opus medium): the 22 STOPs left.
Needs Sam: nothing.
Read: guides/job-packs.md "Checks and animatic"; this section.
Open rule requests: none. Branches claude/gta-v5-sound-draft, claude/gta-chat46-build, claude/dreamy-fermi-vkhutz, claude/gta-chat31: GTA's, left.
STOPs left (cast sheet, poses the film never uses): crossed legs one tone (the body kit doesn't shade a crossed under leg),
no bottom front-on and on Blair's long jacket on the office chair. Film poses (May upright -45, Blair armchair -45) pass.
Locked by Sam: the script (as recorded), who is where, every background action, the three places' briefs, the cut on the lunge;
film order; all three in May's place and size; the cast; every camera and framing.
For Claude: ACT.lunger(cut=), LUNGE_CREEP/COIL/LEN, LUNGE_T = the 0.4 s mark chat 29's clock reads; FH.CAST blair neck_up; legs_soft vs FOLD_MIN to merge.


## Where things stand (chat 31, 26 Nov, session_01J1JB7WQi6LkF56PZE9rCCe)
Rules that bite next: 89 (the critique gate), 59 (render lock), 30 (kinds seen before).
Done (chat 31): pre-flight run; it REFUSES the animatic on 3 faults: (1) critique round 27 pass 1: 7 faults open (3 "can't tell"); (2) 13.50 s shot 2:
the frame drawn over the big orange pipe riser (4 of 142 frames); (3) pop-in shot 3: a guest vanishes mid-shot at 33.88-34.12 s away from the edge.
Sam (26 Nov): "1. If the current fresh eye review picked up on them, fix them. If they didn't, leave them. Two. I don't know. You will have to show me a
still of what you're talking about. 3. Guest vanishes. That sounds like something you should fix."
Next: Opus medium chat: (1) fix the review faults the fresh eye named (leave the ones it could not tell); (2) show Sam ONE still of 13.50 s shot 2 (pipe/frame),
plain words, ask Y/N, do not fix before his word; (3) fix the guest's vanishing at ~34 s (draw it leaving through a door or the edge, the beat unchanged);
then pre-flight, and hand to Sonnet for the animatic, finish.py (Hook Text, sign-off), drafts, send. Then the body-kit chat (Opus medium): the 22 cast-sheet STOPs.
Needs Sam: the still of 13.50 s (his Y/N). Read: guides/job-packs.md "Checks and animatic"; python3 source/waivers.py todo brexit-is-done; this section.
Open rule requests: none. Branches claude/gta-*: GTA's, left.
Locked by Sam: the script (as recorded), who is where, every background action, the three places' briefs, the cut on the lunge; film order; all three in May's place and size; the cast; every camera and framing. Do not change timing, lines, mouths, soundtrack.
For Claude: ACT.site_actors / room_actors guests; ALLOWED_POPS needs a why row in Exceptions.



## Where things stand (chat 32, 26 Nov, session_01J1JB7Wb6BUtbWVgVLvbPyy)
Rules that bite next: 89 (the critique gate), 78 (resting hands, now 'thigh'), 30 (kinds seen before).
Done (chat 32): review r27 hunt 1 fixed: lean in was 0.8 DEGREES (now 9, head tipped forward), nods 4.5-5 (were ~1: 4-8 px); hands
rest on the thighs (acting 'lap fwd' y 418); office seat a padded 52-unit cushion; May's 'reasonable'/'firm' faces stronger. New checks,
each catching its saved example: movesize.py (pre-flight MOVE SIZE), kitchecks.rests 'thigh', pop_faults carries a runner on between
samples (the ~34 s guest runs off the left edge at 33.96 s: no fix to the drawing needed). Kit tests nod_reads_on_screen,
hand_rests_on_thigh, pop_carried_off_edge pass. Hunt 2 (r27-p2) recorded: 8 faults; P4 hair/face and P13 costume marked locked (the cast).
Next: Opus medium, the body-kit chat: the 22 cast-sheet STOPs AND hunt 2's open list on May shot 1: P8 torso reads front-on at yaw -45;
P6 raised finger a stub; P2 gestures/chop weak at 4.2 and 6.4 s; P2 no satisfied smile at 8.36 s (mouth locked, face not); P1/P7 near hand
beside the hip, legs one dark mass, thin chair back beside the torso. Then `critique.py fixed`, pre-flight, Sonnet animatic chat.
Sam (26 Nov) on the 13.50 s still: "Leave it" (answered in the notes' answers table; nothing changed). Needs Sam: nothing.
Read: guides/job-packs.md "Checks and animatic"; this section; source/data/critique/brexit-is-done/r27-p2/result.md (git-ignored: list above).
Open rule requests: none. Branches claude/gta-*: GTA's, left.
Locked by Sam: the script (as recorded), who is where, every background action, the three places' briefs, the cut on the lunge; film order; all three in May's place and size; the cast; every camera and framing. Do not change timing, lines, mouths, soundtrack.
For Claude: DRAWN in brexit_is_done (movesize); RESTS May 'thigh' rows; views _drawn['head_at']; sitting office pad.

## Where things stand (chat 33, 26 Nov, session_01J1JB7X6dBPzPZX3g5Ccr38)
Rules that bite next: 89 (the critique gate: skipped by Sam's Y), 30 (a note seen before), 59 (render lock).
Done (chat 33): the cast sheet's bottom check never joins the jacket across the trousers (Blair's dark jacket bridged
to his shoes: his 3/4 seat STOPs were false; saved examples still caught). Sam (26 Nov): "May doesn't look front on" and
"The previous parting line was fine": review r27 hunt 2's P8 (torso) and P1 (legs one mass) are NOT faults; the lifted
leg line tried here was undone. Sam's Y: skip the rest of hunt 2 (gestures, smile, hands, chair) and the remaining seated
cast-sheet STOPs (the tone test predates Sam's note 7, legs one cloth; front views can't show a bottom): go to the animatic.
Pipe at 13.50 s: Sam "Leave it" (answered, nothing changed).
Next: Sonnet, the animatic: render, finish.py (Hook Text, sign-off), save to animations/drafts/, push, send with size and render time.
Needs Sam: nothing.
Read: guides/job-packs.md "Checks and animatic".
Open rule requests: none. Branches claude/gta-*: GTA's, left.
Locked by Sam: the script (as recorded), who is where, every background action, the three places' briefs, the cut on the lunge; film order; all three in May's place and size; the cast; every camera and framing. No change to timing, lines, mouths, soundtrack.
For Claude: castsheet.seated_look tones still ask crossed body-kit legs for two tones (conflicts with Sam's note 7): handover STOPs on it are waived by Sam's Y (chat 33); fix the test to the body kit later.

## Where things stand (chat 34, 26 Nov, session_01J1JB7ZiGN74A5xC2A1weQQ)
Rules that bite next: 59 (render lock: pre-flight must pass or each warning answered), 30 (a note seen before), 89 (critique gate).
Done (chat 34): full pre-flight run (6 m 50 s); render REFUSED by rule 59: 5 pre-flight faults + critique r27 pass 2. Sam's rulings (26 Nov):
 FIX (Y): 1 May's hair (tall quiff vs short rounded grey bob, see reference); 2 'remember' lean-in reads as a lean away; 4 gestures on 'referendum' and the firm chop hang low (no force); 5 'wolves' tight satisfied smile (mouth is an open 'oh'); 6 near hand on the thigh, not the jacket hem; 7 blouse wide plaid between broad lapels, jacket tailored not cardigan.
 3 raised finger: Sam wants a PICTURE of the proposed fix first (hands are plain circles; a finger shows only when pointing); wait for his OK before drawing it into the film.
 8 pupils inside eyes: Sam says they are fine. 9 mouths on 'remember'/'referendum': Sam can't tell until the animatic.
 Not faults (Sam): torso 'not front on', legs one mass.
 Also fix, Sam Y: 4 small head moves (Kemi chin up 9.89 s 3 px, Kemi nod 17.55 s 8 px, Blair preen 28.83 s 12 px, Blair nod 32.48 s 15 px; bar 22 px; the acting list says small/curt nods: make them clear without changing timing) and the shot 1 pan 6.12-6.38 s (stops from 81% of top speed, no ease out: soften the stop only, never where it goes).
 Sam's Y: write the early move-size rule for all films (check each move in the acting list the moment it is written; 'small/curt' wording gets its own line; tested on these four moves): rulebook + its check.
Next: Opus medium: fix the above efficiently (picture for 3 first, to Sam). Then open the SONNET chat: Sam typed 'Once you get to animatic stage, override everything and deliver the animatic': render the animatic with Override (log each skip, 'Checks: skipped by Override: ...'), finish.py (Hook Text, sign-off), save both to animations/drafts/, push, send with size and render time.
Needs Sam: the picture for fault 3 (OK or not).
Read: guides/job-packs.md "Checks and animatic"; story/brexit-is-done-moves.txt; notes/ledger/brexit-is-done/round-27.txt.
Open rule requests: the early move-size check (above).
Locked by Sam: the script (as recorded), who is where, every background action, the three places' briefs, the cut on the lunge; film order; all three in May's place and size; the cast; every camera and framing. No change to timing, lines, mouths, soundtrack.
For Claude: preflight name is the hyphenated 'brexit-is-done' (not brexit_is_done); full pre-flight ~7 min; python3 source/movesize.py brexit-is-done lists the head moves (Sam stopped one run: run it in the background).


## Where things stand (chat 36, 26 Nov, session_01J1JB7YNoonB7shJ4bXB2Vq)
Rules that bite next: 93 (checks advise, never lock; written this chat), 30 (a note seen before), 92 (move size early).
Done (chat 36): animatic rendered under Sam's Override (16 min 23 s) and sent, 2.4 MB, with Hook Text and sign-off (finish.py), in animations/drafts/. Skipped by Override: the render lock (pre-flight not passed), the handover end check and kit-test gate. The picture checks left 6 hands faults (workers 3/4/5 in the site 11-12 s, Kemi's right hand 17.4 s, guests 1-3 in the oak room 26.4 and 29.3 s) + 3 rests, listed in source/data/brexit_is_done-picture-checks.txt; the video was held by the old lock, copied as the clean render. Rule 93 written (checks never lock) and the lock code changed. Fault 3 (May's finger) left as is: no Y found.
Next: Sam's notes on the animatic (OPUS, medium). Still to build for rule 93: circled stills + why-line (on Sam's word), kittest checks_advise_never_lock.
Fault 3 (May's finger): Sam 26 Nov: keep the original; the larger one 'looks like a penis'. Closed. Proposal notes/proposals/answered-faults-return.md awaits Sam's pick.
Read: guides/job-packs.md "Notes round".
Open rule requests: none.
Locked by Sam: the script (as recorded), who is where, every background action, the three places' briefs, the cut on the lunge; film order; all three in May's place and size; the cast; every camera and framing. No change to timing, lines, mouths, soundtrack.
For Claude: preflight name 'brexit-is-done'; branch claude/open-wounds-chat36.



## Where things stand (chat 37, 26 Nov, session_01U3pKR3AXhEjf4GS3ZJpZ4k)
Rules that bite next: 30 (a note seen before: 23.1 and 23.4 were), 92 (move size: now a window, floor 10 px, ceiling 18 a nod), 11 (shot 2 held until Sam's framing number).
Done (chat 37): Sam's notes 23.1-23.4 (Notes table): head moves back to house size + movesize ceiling, kittest head_moves_not_comic; Kemi's backwards point path (acting.PLACES point back / mid / swing); chase drawn far to near in the corridor (places_site._beyond) and cover sees each guest and wolf and skips doorway-vs-wall; shot 2 framings sheet sent; May clip and chase clip sent (body check clean), Kemi before/after sheet sent. Chase order stuck while two overlap (_ranks; kittest chase_order_stuck).
Next: chat 38 (OPUS, medium): Sam's notes 24.1-24.4 (Notes table: May's sharp dip at 4.17 s, the 'wolves' smirk, Blair's sleeve colour, his shirt-and-tie ridge), clips; then on Sam's number for shot 2: build it for real (the site's depths in brexit-is-done-places.txt and the action depths nearer, all four background actions and some grey sky kept in frame; not the preview's enlarging), board, then a Kemi clip (13.5-16 s, the point back); then Sonnet: pre-flight, animatic with Override only if Sam says so, finish.py, send.
Needs Sam: shot 2 framing number; Y/N on check-knows-intent (V3). handover end (chat 37) REFUSED on 24 CAST SHEET stops (seated cross-legs and 'no bum' poses not used in this film; the judge record old): settle first.
Read: guides/job-packs.md "Notes round".
Open rule requests: none.
Locked by Sam: the script (as recorded), who is where, every background action, the three places' briefs, the cut on the lunge; film order; all three in May's place and size; the cast; every camera and framing (shot 2's distance to the site now Sam's to pick, note 23.2). No change to timing, lines, mouths, soundtrack.
For Claude: preflight name 'brexit-is-done'; branch claude/elegant-knuth-xlgo94; staging hold: python3 source/staging.py pick brexit-is-done 2 N "words".

## Where things stand (chat 38, 26 Nov, session_01U3pKR2WHJZY1fpHB58yXS7)
Rules that bite next: 30 (24.2 and 24.4 were seen before: the first fixes never changed the drawing's shape), 11 (shot 2 built only as Sam's framing 2), 93 (checks advise, never lock).
Done (chat 38): Sam's notes 24.1-24.4 fixed in the shared kit, not by new checks (Sam: "not make this mistake in the first place"): acting.HEAD_MIN + headlife eased nods; faces.lips 'smirk' (FACS: one corner up) on May's 'satisfied'; sleeves the jacket's colour (limbs.DARK_RIM edge) and a suit with a tie one cloth; a man's suit front at 3/4 redrawn (views.torso_view). Kittests head_moves_never_snap, suit_one_cloth, smirk_one_corner, dark_sleeve_reads. Clips ow-n24-may.mp4, ow-n24-blair.mp4 sent (Blair's clip was drawn with the one-cloth trousers, since undone). Sam's note 25 (leg gap back): the trouser change undone. Sam (26 Nov): the seated 'no bum' test deleted (castsheet; the body kit draws the bottom); the crossed-leg tone test off for the body kit (Sam's note 7). Reserve job R8 'check audit' added (notes/next-jobs.md). Rule 93 given its proof entry (status next).
Next: chat 39 (OPUS, HIGH: a new way of drawing): note 26 first (Sam: "It's not a nod, it's a head-bob": learn a nod as a pitch, grey practice head, then the cast; Kemi's 7 px nods wait on it), then settle the 2 handover stops left (chat 37's): CAST SHEET CROTCH kemi front (look as a viewer: the line between her legs from the crotch; fix the drawing if it reads as note 8) and JUDGE (draw the outlines again, three fresh judges: castsheet judge_faults says how). Then shot 2 at Sam's framing 2 (picked 26 Nov): the site and all four background actions a third nearer (places file depths and brexit_is_done_action ATTACK, LIFT_D, runner, bars, milling positions), every action and some grey sky in frame; board (rough.py board brexit-is-done OUT.jpg --shots 2), send, rough.py sent --board; a Kemi clip 13.5-16 s (the point back). Then Sonnet: pre-flight, animatic, finish.py, send.
Needs Sam: Y/N on check-knows-intent (V3); his look at the chat 38 clips; Q2 (full kit check now: my pick N) and Q3 (check-knows-intent) unanswered; Q1 answered as note 26. Kemi's nods at 17.55 s (7 px) and 18.64 s (10 px) are now under the floor because HEAD_MIN slows them: kittest head_moves_not_comic fails on them; wait for Sam's word on the floor before resizing.
Read: guides/job-packs.md "Notes round" (stops), "Plan" staging lines (shot 2).
Open rule requests: none. Notes file 4,800 words (over 4,000: 'Sam's words held elsewhere' and Exceptions are what's left; trim at the animatic).
Branches: claude/gta-v5-sound-draft, claude/gta-chat46-build, claude/dreamy-fermi-vkhutz, claude/gta-chat31: GTA's, left.
Locked by Sam: the script (as recorded), who is where, every background action, the three places' briefs, the cut on the lunge; film order; all three in May's place and size; the cast; every camera and framing (shot 2 now framing 2). No change to timing, lines, mouths, soundtrack.
For Claude: preflight name 'brexit-is-done'; main line claude/create-claude-md-oe8z4g; chat 38 branch claude/brexit-chat38; acting.HEAD_MIN, faces.SMIRK_UP, limbs.DARK_RIM/_lit, views.DARK_SLEEVE_LIFT now 0.

## Where things stand (chat 39, 26 Nov, session_01U3pKR1vBToEnKSzkJd6kM8)
Rules that bite next: 11 (shot 2 built only as Sam's framing 2, the site a third closer), 30 (a nod seen twice: 23.1/24.1 were size, 26 the shape), 93 (checks advise, never lock).
Done (chat 39): note 26 fixed in the shared kit, prevention: views.Pitched turns a nodding head in 3D about the point behind and below the ear (learnt: notes/learn/nod, Wikimedia 'Nodding gesture'), each face's own size (face_box), a hard hat tips whole (NOD_SOLID), long edges cut short while nodding (rest drawings pixel-identical); kittest nod_is_a_turn (the old bob fails). Grey practice clip made (notes/learn/nod/practice.py); film clips of May and Blair rendered but not yet looked at or sent; Kemi's clip refused until shot 2's framing-2 board is sent (rule 11). Stops settled: CROTCH kemi front (solid_seat.STAND_LEG_GAP: standing legs part up to the crotch, as Sam's seated "small gap that runs all the way down"); JUDGE: fresh round on outlines-v8 (Kemi front woman 4, was man 2). Shared tool source/wikifetch.py (Sam: "You have solved the Wikimedia problem before": a client name, 6 s apart, thumbnails only).
Next: chat 40 (OPUS, MEDIUM: building from a clear plan): shot 2 at Sam's framing 2: the site and all four background actions a third nearer (places file depths: people attack 7, milling 12, lift 25 and the site's set pieces; brexit_is_done_action ATTACK, LIFT_D, runner, bars, milling positions), every action and some grey sky in frame; board (rough.py board brexit-is-done OUT.jpg --shots 2), send, rough.py sent --board; then the nod clips (final OUT --small --span: May 3.4-5.6, Kemi 17.0-19.2, Blair 26.8-29.4; look as a viewer, send) and a Kemi clip 13.5-16 s. Then Sonnet: pre-flight, animatic, finish.py, send.
Needs Sam: his look at the nod clips (Q1, the 7 px floor, waits on it: movesize may now read Kemi's nods differently); Q2 full kit check now (my pick N). (check-knows-intent: answered, option 1, built under R8.)
Kit tests after the nod (chat 39): NOD_DEG 2.9 keeps Sam's chat 37 sizes (at 4.5 May measured 25 px, comically large). Still failing: head_moves_not_comic (Kemi's nods 6/10/3 px and Blair's preen 7 px under the floor: Q1, Sam's word; and only 5 of the 6 old comic amounts still flag: check which and whether the test or the amounts move), nod_reads_on_screen (rerun), movers_never_meet_head_on (shot 3 wolves and guests at 2.7 s: not the nod; look first).
Judge faults left (castsheet judge_faults, the women's build: note 5, waiting on Sam's pick): May three-quarter woman 2; Kemi three-quarter woman 2; Kemi back man 2 and seated man 3 (neither view is in this film).
Read: guides/job-packs.md "Notes round" (stops), "Plan" staging lines (shot 2).
Open rule requests: none. Notes file over 4,000 words: trim at the animatic.
Branches: claude/gta-v5-sound-draft, claude/gta-chat46-build, claude/dreamy-fermi-vkhutz, claude/gta-chat31: GTA's, left.
Locked by Sam: the script (as recorded), who is where, every background action, the three places' briefs, the cut on the lunge; film order; all three in May's place and size; the cast; every camera and framing (shot 2 now framing 2). No change to timing, lines, mouths, soundtrack.
For Claude: preflight name 'brexit-is-done'; main line claude/create-claude-md-oe8z4g; chat 39 branch claude/brexit-chat39; views.Pitched/face_box/NOD_DEG/NOD_SOLID, solid_seat.STAND_LEG_GAP, source/wikifetch.py; notes/learn/nod/practice.py.



## Where things stand (chat 41, 27 Nov, Sonnet)
Rules that bite next: 30 (Kemi's point seen twice: find why the first fix failed), 5 of Seeing like Sam (a leap is cause and effect), 93 (checks advise, never lock).
Done (chat 41): animatic of the whole film with Hook Text and sign-off sent to Sam and saved in animations/drafts (27 Nov). Sam's notes 27 and 28 are in the Notes table below.
Next: chat 42 (OPUS, medium: a round of notes): fix note 27 (Kemi points to the side, a clean arm) and note 28 (the leaper's leap from the site comes back; shrink the building left of him, he leaps into space earlier); critique; one short clip of just those seconds (13.5-16 s Kemi; the leap's seconds), send it; then open the Sonnet chat for the animatic.
Needs Sam: his look at the clip; nothing else open. The nod size question only if the nods still matter to him.
Handover stops still open (wait on the women's build, note 5): JUDGE May 3/4 woman 2; Kemi 3/4 woman 2, back man 2, seated man 3.
Read: guides/job-packs.md "A round of notes" if present, else "Checks and animatic"; `python3 source/page.py brexit-is-done show "..." --shot 2 --at SECONDS` for each note.
Open rule requests: none.
Locked by Sam: the script, who is where, every background action (the leap stays, he asked for it back), the three places' briefs, the cut on the lunge; film order; all three in May's place and size; the cast; every camera and framing (shot 2 framing 2). No change to timing, lines, mouths, soundtrack.
For Claude: main line claude/create-claude-md-oe8z4g; chat 41 branch claude/open-wounds-chat41; brexit_is_done_action (site_actors, LIFT_END, BAR_X); Kemi's point is in brexit_is_done.py / acting; the leap is the top-lift runner's jump (the building at the runner's left is the scaffold/frame, shrink its width).


## Chat 41 (Sonnet, 27 Nov): animatic done
- Animatic of the whole film (--small, 17 min render, finish.py 38 s, 2.6 MB): animations/drafts/brexit-is-done-animatic.mp4 (+ clean render). Sent to Sam. Nods (May 3.4-5.6, Kemi 17.0-19.2, Blair 26.8-29.4), Kemi's point 13.5-16 and shot 2's nearer framing are his to look at.
- Picture checks left 6 lines unanswered (advice only): HANDS 3.42 s May right arm; 11.08 s and 12.00 s workers; 14.33 s Kemi's point "doesn't read"; 17.42 s Kemi's hand pushed back; 24.00 s guests. Not looked at full size this chat; Sam's eye on the animatic first.
- The 4 blind-judge refusals (May three-quarter woman 2/5; Kemi three-quarter woman 2/5, back man 2/5, seated man 3/5) wait on the women's build (note 5, Sam's pick); not redrawn.
- Critique round 27 pass 2: 8 faults open, not fixed (animatic was asked for first).
- Locked by Sam: the script, who is where, every background action, the three places' briefs, the cut on the lunge; film order; all three in May's place and size; the cast; every camera and framing (shot 2 framing 2). No change to timing, lines, mouths, soundtrack.

