# Notes for Coplifting (one file, numbered; mark each done as it is fixed)

## Where things stand (the ONE handover, 15 lines at most; the earlier ones: notes/archive/coplifting-handovers.md)
- **Rules that bite next:** 101 (new: no separate body parts), 100, 41, Right first time 1 and 6 (a note twice = the fix went into a picture, not a tool), Statement Two.
- **ACTING PLAN (10 Dec, Sam: "fix the expression acting ... some parts not appropriate or too much"; plan only, waiting for Sam's Y; picture review/coplifting-acting-plan.jpg; a MISTAKE note, so the fix goes in the acting kit, not per frame):** looked at animatic 5 face crops. (1) Manager "Oh look, he's back": wide open happy mouth then a sly low-lidded side-eye: bored's built-in side look + smirk stacked on focus 0.6 and her smile corners kept while talking -> eyes only move, lids/mouth stay flat, small mouth. (2) Manager "Send it to you daily": defeated's sad up-brows + eyes shut -> flat brows, one small breath out. (3) Both cops' sincere faces = pleading up-brows all second half, the listener copying it -> near-blank kind faces; listener neutral. (4) Cop 1 wide toothy grins on talking words (sincere's corners + open mouth) -> cap. (5) a nod/shake on nearly every cop line -> keep only the landing ones (Q2). TOOL: a film-level 'deadpan' setting in acting.py (cap mood strengths, brow lift, smile corners and mouth openness while talking; listeners to the film's neutral) plus face_faults flagging any frame past the cap; kittest. Then redraw (faces only), look at phone size, animatic 6 offer. Estimate ~1.5% of a week.
- **Acting note 2 (Sam Y, 10 Dec) DONE:** the cops' nods/shakes cut to the landing ones in story/coplifting-moves.txt (kept: firm nod "definitely", head shake "scourge", hand to chest, palms up, lean in; the manager's nod "there" and sigh). Cut: shake "nuts", nods "about", "help", "find", "crazy" (r45), "totally", "big", shakes "crazy" (r44) and "absolute". (The acting list table below is older than the 22-line script; the moves file is the source.) NEXT: offer animatic 6 (faces + nods), Sonnet, `coplifting.py final OUT --small` redoing every shot with talking (all faces changed).
- **Acting note 1 (Sam Y, 10 Dec) BUILT, not yet in a clip:** acting.deadpan / DEADPAN (film side 'deadpan': face 0.5 of each passed feeling, listeners 0 = plain, mood's sideways eye drift 0, talking mouth 0.6 via sp['talk_scale'] -> mouths._Scaled); Coplifting's side sets it. Looked (look.py --before, face boxes at 17, 18, 24.6, 28, 40, 47.7): smaller mouth on "Oh look", flatter brows on "daily" and on both cops; her eyes still go to the robber (focus keys, as written). Note hit the 20-step stop. NEXT: a kittest (deadpan halves a feeling, a listener is plain, talk_scale shrinks the mouth), a face_faults line flagging a deadpan film's face past the cap, then a face-close clip of 14-26 s and 36-50 s, then animatic 6 offer. Q2 (cut nods to the landing ones) and Q3 still unanswered by Sam.
- **Done (chat 14, 08 Dec; the older chats' lines are in the archive):** animatic 1 SENT (silent, stand-in timing, no Hook Text: Sam's Override, then he DELETED the Hook Text requirement for animatics; hookcheck.plan_faults is no gate; rule 75 text updated). Coplifting got its own `final` (coplifting.py final OUT --small) and caption_at; preflight takes picture() as well as frame_image(). Sam's notes on animatic 1, fixed and looked at: officers' arms at ease ('rest' not 'belt'); Cop 1's "every day" and "no way" a reserved reaction (startled slight face, tiny head lift, no gasp gesture); Cop 2's eyes straight out (focus 0, was -0.25: at Cop 1's head); manager looks to her RIGHT (focus +0.6: the robber's new side) and her HAIR turns with her face (focus.HAIR 0.06 on hair3d, new-film people only). RULE 101 (Sam: "you simply should not be able to draw bodies and body parts separately ... it shouldn't have to have been a thing you needed to switch on"): views_d._person draws every arm beside the body after it with the one-outline join (limbs._fillet) for all `one_line` people automatically; kittest arms_one_outline_by_default.
- **Robber chat 15 (8 Dec, branch claude/coplifting-chat15, from chat 14's handover), the robber's grabs and the door, DONE, looked at, both clips sent:** (1) he works THREE spots along the fridge (coplifting_grab GRABS now (product, lean, spot depth); plan_time/spot/times; 2.45 -> 3.1 -> 2.95, the last = STAND so the walk out is unchanged) with a sidestep between (coplifting.robber_step: stepup.place, each sole a room point, lead foot then trailing, STEP 0.7 s; STEP_ANKLES + stepup.slides: no planted foot slides). sweep() judged every product from 8 spots: 31 of 70 pass (was 5). The arm: level_pole (elbow out at the hand's height, never folded across), the reach lifts the hand to the shelf's height near the body then thrusts in (LIFT_SHARE/LIFT_FWD), the yank swings the elbow out-and-back (YANK_POLE) then down; loaves: by their top (LOAF_TOP), elbow RISE 0.07 over the basket lip, out up and past the front (LOAF_LIFT/OUT). 18 grabs (drinks, sandwiches, 2 loaves, salads); 46% gone at the exit; plan_offscreen now takes only products within OFF_REACH of a spot he has stood at. (2) door: DOOR_MAX 88 (at 75 the leaf stood 22 cm into the doorway: his swinging right arm went into it). (3) world.py tool fixes: events never compare across a camera cut (a take during camera A read as 'taken looking away'; the appear/vanish lines at cuts gone); SEEN excuses a dot any panel in front explains (two posts in front of him outside, the dot was the other post's). Solid room over 38.2-58.1: robber clean; figure guard 0 of 368. Critique r15-p1 (hunt 1 of the robber rework): step/size lines are the step itself; real: in the walk-out he is small in camera B's wide view, the door push hard to read on a phone (the shot is locked: Sam's call). The employee and manager still show THROUGH lines behind the counter in 38-58 s (not this chat's).
- **Chat 16 (8 Dec, branch claude/coplifting-chat16, merged to the main line): head and neck HALF FIXED.** Done, looked at: (a) the drawing kit now holds every new film's head tip (views_d.neck_nod, NECK_NOD (-3, 5) nod units; the eyes take the rest up to EYE_DEG 30, and world.gaze counts them via face settings' eye_pitch) -> the top-shelf neck is normal, no stretch; (b) the far arm: WHY chat 15's j['behind'] did not take: views_d's 'arm in front of the face' pass (over_head_mask, arm_depth films) ignored 'behind'; it now skips arms the film puts behind, and robber_pose puts the far reaching arm behind -> at 45.85/48.1/48.95 the arm passes behind his head (only the fist shows in front of his nose at the bottle). All 18 grabs re-judged: all ok (LOOK included). Grab clip remade (its solid room and clipping check clean), NOT sent: critique round 15 hunt 1 (r15-p1) found (P11) at the LOW shelves (45.0, 50.6) the chin still sits on the collar, no neck, and (P5) at 48.1 the arm reads as crossing in front of the neck. STUCK: lowering NECK_NOD to 2 barely changes the low shelf: the cause is the THREE-QUARTER head turn towards us there (_look_at_product's HEAD_TURN; setting C.HEAD_TURN=0 did not change the drawing: find what else turns it, maybe CAST.pose or the face's head_yaw) plus lean 6 and the knee dip; side-on (as at the top shelf) the neck shows. UNSTICK (Opus): keep the head side-on at low shelves or lift the head on its neck there, and add a kit measure 'neck shows' (chin-to-collar gap in drawn dots, figure guard) so this is a tool, not a look; then hunt 2, send.
- **NOT FIXED (Sam, 8 Dec, on the chat 15 grab clip, word for word): "So you fixed the grabs but broke the head and neck entirely".** Looked (chat 15, head crops 44.9-50.8 s): (1) looking DOWN at low shelves his head tips so far (nod up to 14 units x NOD_DEG 2.9 = 40 deg, plus the knee dip and lean) that the face sinks into his chest, no neck; (2) looking UP (nod -8 = -23 deg) the neck stretches long and thin; (3) his far (right) arm reaching the top shelf is drawn OVER his face (it is the far side from camera B: it must pass behind the head; j['behind'] |= {'R'} after robber_pose did NOT take: find why). Why it got through: chat 14's _look_at_product (coplifting.py, NOD_RANGE) tips the head to satisfy world.py LOOK (face within 40 deg of the product), and no tool limits how far a head may tip; I looked at the clip for arms in shelves, not the head. This is Sam's chat 9 note ('leaning far too forward with his head') coming back: the chat 10 fix went into a number (LUNGE), not a tool (rule 30 / Right first time 6). FIX (Opus, a fresh chat): (a) a head-tip limit in the drawing kit/figure guard (the neck always shows between chin and collar; tip at most about -3..+5 nod units: tried (-3, 5) in chat 15, better but the low-shelf head still sits in the chest: the knee dip + lean also lower it, so look at bob/lean at the low shelf too); the EYES do the rest of the looking, so world.py LOOK must count the eyes' direction (or allow the head-tip limit), else the low shelves fail it; (b) the far arm behind the head; (c) judge/plan the 18 GRABS again (coplifting_grab.judge / jall), solid room over 38.2-58.1, figure scan, remake the grab clip (coplifting_grab.py rehearse animations/coplifting-rehearsal-grab.mp4 44.4 51.0), look at HEAD crops at full size, critique hunt 2 (round 15), send. The walk-out clip is not affected (no nod).
- **Employee's arms, chat 15 (08 Dec), FIXED IN THE KIT, pictures sent (review/coplifting-worker-arms.jpg), waiting for Sam's word:** (1) a hand reaching AWAY from the lens is drawn before its sleeve (views_b.hand_beyond_cuff, j2['depth'] set by views_d). (2) The "chunk missing" was views_d._neck_restore putting back the ROOM behind her inside its disc over a raised shoulder: now only her skin and body (_own). (3) From behind, an arm reaching in front of her (views_d 'tucked') is drawn after the back with the shoulder join, then her back covers its far part (_cover_far_arm); Sam's "what is this" (a forearm looped across her back) came from a first try that drew it plainly on top. (4) _shoulder_specks removes the dotted leftover of the old shoulder line (runs last in _person). limbs: _near lets a shoulder just outside the body outline join; a second, larger rounding on the neck's side for raised arms. Kittest raised_arms_whole_from_behind. The thin swinging walk arm not changed.
- **Open for Sam:** (0) his view on the walk-out clip sent chat 15; the grab clip: his head/neck note (the line above); animatic 2 shows the new grabs once the head is fixed. (a) he said "N" (read as: do not fix the robber's visibility; 9 grabs between 39 and 58 s hardly show at phone size, the monitor's report) and asked "N"/"No" again later: if he meant something else, ask. (b) No animatic 2 until the employee's arms are right (Sam): arm pictures sent chat 15 (Override: hands 4 cm into the back counter at 16.0 s, unseen; Sam: 'if the viewer can't see it, it's fine').
- **New dialogue (9 Dec, Sam, ill, can't record yet):** 7 lines reworded in `_SCRIPT` (shoplifting; "That's…nuts"; "The one I call you about every day"; "You got any, like, CCTV of this guy?" / "Yeah. Send it to you daily."; "like" in Cop 1's "show that to someone"; "He's literally right there"; "We hate that this is happening to you and we think it…totally sucks"). Same 22 lines, speakers, order, 11 shots; stand-in times move up to 1.2 s, film 53.42 s (was 53.84). NOT yet redrawn or sent: the next animatic must redraw shots from 1 (lines' mouths/timing changed). Old text: git history of source/coplifting.py.
- **Chat 18 (8 Dec), Sam's three screenplay notes DONE (his script choices, done as asked):** (3) "Every day?" .. "Every day for months." CUT: kept whole in reserve/coplifting (README: the lines, every acting block word for word, how to put a scene back; coplifting-cut-scenes.mp4: those 21 s from animatic 2). Script 22 lines, 11 shots (was 19), film 53.8 s (was 75). coplifting.ROWS ties each line to its brief row, so the acting blocks keep their names (moves file: "line N" renumbered) and the beats T are by row. (1)+(2) the walk IN (robber_arrive, arrive_route: world.route from the pavement through the doorway's middle to his first grab spot; the same walk gait at ~1.0 m/s, stride from the speed, ends on a whole cycle): at the window's right end on "That's nuts" (5.73 s), through the door on "What guy?" (11.26 s; the door now swings both ways: he pushes it IN, _door_in), at the fridge 13.0 s, then stands till the grabs (19.4 s). Looked (stills 5.7-15 s): reads well. LIMIT (camera locked): on the pavement the officers' heads hide him except at the window's right end (~0.4 s) and a gap between their heads; he is clear from the doorway on. SHOT_CAST: the robber in every camera B shot from shot 3. Solid room 4.8-19.5 (looked at each robber picture): 1 frame his left foot 2 cm into the fridge's corner post at 11.80 s and 1 frame his hand showing through that 4 cm post at 11.55 s (both tiny, unseen at phone size; fix if Sam sees it: route corner (1.4, 1.9) a little further from the fridge's corner); 8.55 s 'head through the window frame' is false (officer 1's head hides him). The other 145 lines: employee/manager hand touches (the clipping-check job).
- **Chat 19 (8 Dec): animatic 3 SENT on Sam's own typed Override (the 80 hand-touch lines)** (animations/coplifting-animatic3.mp4, 53.8 s, shots 3,5-11 redrawn, 1/2/4 reused; finish.py ran past the clipping gate on Sam's Override for the hand touches). Also in the 80 listed faults, not hand touches: robber armR shows through the fridge's 4 cm post at 39.75 s; officer2's thigh drawn over officer1's hand at 24.5 s (both tiny; the clipping-check job should look). Next: Sam's view, then the Opus clipping-check job.
- **Sam's note after animatic 3 (8 Dec, GIVEN TWICE): "the hair slips when she turns her head again"** Why the first fix failed: focus.HAIR (0.06) only slid the flat front shape; the solid ponytail haircut (hair3d) was always drawn facing straight out, so at her look to the robber (t 13-18 s, shots 5-6, 8, 10) the face slid ~0.1 and the hair almost nothing. FIX MADE, looked at in 12 stills at 14.5-18 s (chat 19: hair now follows the face; 17 deg looked right; 30 deg shows a hair lip past the head; not yet in a clip or sent): people_parts.solid_cut turns the 3D haircut by a real yaw (focus.HAIR_YAW 17 deg x focus x turn; hair3d.front_frame(yaw=)); sign +1 looked right in one test frame (hair's back shows on the far side at t=17). NEXT: look at manager frames 9-18 s at phone size AND full size (hair meeting the head outline, ponytail), then tell Sam; also a kittest that the hair turns with focus. Animatic 3 as sent still has the old hair.
- **Sam's note on animatic 3 (8 Dec): "hand clip noticed at 43 seconds"** = cop 1's raised hand (his left, our right) at 47.2-48.5 s in the file (shot 11, "and I just want you to know"; Sam's player showed ~43 s): the skin hand lies across the POLICE panel and the panel's letters C and E show THROUGH the hand (hand looks see-through / lettering drawn over it); forearm crosses the yellow vest. Looked (stills 47.4-47.7). FIXED chat 19 (found: views_d._neck_restore put the pre-arm picture back inside a disc round the neck's foot, which for the stocky officer reaches his vest panel, so it erased the top half of his hand and left the panel lettering in skin colour; now skin/glove pixels below the collar stay; hand pixels 1172 -> 3332 at 47.7 s; looked at the hand stage pictures; NOT yet in a clip, a kittest for it still to add; older note follows) (was: stuck, 12+ steps; chat 19 narrowed it: the arm is drawn in views_d between the 'mid' and 'head' tap stages; views_b.sleeved_arm draws the sleeve then the hand over it and hand_beyond_cuff is FALSE here (wrist nearer, drop -31 of len 161), yet in the head stage picture the sleeve's cut end covers the hand's lower-left and the hand shows peach C/E-like curls over the panel; so look at B.arm/limbs.arm (the cuff/rim drawn after the hand?) and gesture_hand 'fist' curls vs the panel letters; also a person's depth at the hand vs the vest): why the lettering shows over the hand. People_work.police_torso draws the lettering with the torso; arms are drawn after the body (views_d 'over'), so something draws the hand semi-transparent or redraws the panel after it. To unstick: python3 source/still.py coplifting 47.7 --box 380,1150,780,1450 then trace the layers with the cover.py tap (views_d TAP) for officer1 at 47.7 s. Not in the 80 clipping-check lines (the room check does not test a person's own vest): the clipping-check job should add a test for a hand over its own body's lettering.
- **(Done, was) Next (Sonnet): animatic 3.** `coplifting.py final OUT --small`: every shot after shot 2 moved in time or gained the robber, so expect most frames redrawn (shots 1, 2 and 4 unchanged: --redo 3,5,6,7,8,9,10,11). Then finish.py and send. Open for Sam: the walk-in limit above (say it in one line); the robber's low-shelf chin fault stays open; then the Opus clipping-check job (line above).
- **Read:** the pack "Checks and animatic" and "A round of notes" in guides/job-packs.md; rule 101.
- **Tool fault (chat 15):** plainwords.py flags the plain word 'that' (added from a message Sam did not follow): take it off its list.
- **Open rule requests:** none. **Cost:** this chat about 1.4% of a week by step 176 (amber); film so far about 21% of the 22% plan: cheaper chats only.

## The brief as a checklist (CLAUDE.md, 18 Oct): every detail of Sam's brief and notes, ticked before the first animatic
| # | from the brief or a note (copied word for word) | done? |
|---|------|------|
| 1 | Title: Coplifting | Y (chat 13): the film's TITLE, COPLIFTING |
| 2 | Real event: an epidemic of unchecked shoplifting on British high streets that the police struggle to control | Y: the story (police can't stop a daily shoplifter); no caption claims a statistic |
| 3 | Joke: police attend reports of shoplifting at a Greggs and show a total inability to help | Y: the script word for word; officers answer the report while the robber fills his bag behind them |
| 4 | Joke style: deadpan | Y: every face from the 'slight' moods (bored, sincere, curious); no mugging |
| 5 | Greggs Assistant Manager: white, 45, straw-coloured straight hair, willowy, professional, exasperated but totally used to being robbed | Y: the cast picture Sam passed (chat 3, "These are good"); her navy polo, badge; still at the counter, her right palm on it (chat 13) |
| 6 | Greggs employee: 19, black, female, stressed in the background making coffees, taking trays out the holding oven, attending to her tasks | Y: her round behind the manager: coffee x4, the oven checks, tray out and set down (chat 8; Sam: "All good", head turn fixed chat 9) |
| 7 | Officer 1: male, thirties, white, a bit rotund and thick set. Evasive | Y: the passed cast picture (chat 3) |
| 8 | Officer 2: male, thirties, Middle Eastern, bearded. Also evasive | Y: the passed cast picture (chat 3) |
| 9 | Robber: male, fifties, pale skin, creased lines on his face (years on the street, alcohol), black hoodie, large bag for life, constantly scowling and mean looking | Y: the passed cast picture (stubble added chat 3); faded black hoodie (chat 10), bag for life |
| 10 | Shot style: straight on from different sides of the Greggs counter | Y: two locked cameras straight on, one each side of the counter (Sam locked 07 Dec) |
| 11 | Side A faces the manager and the background employee | Y: camera A: the manager, the employee behind her |
| 12 | Side B faces the seating area, the cops, and the product fridge | Y: camera B: the officers, the seating, the fridge (on the right wall, Sam 7 Dec) |
| 13 | 180 automatically every time the relevant side speaks | Y: a cut every time the other side speaks (19 shots, built from the script) |
| 14 | From 'Oh look, he's back': as we jump back to the cops, the robber grabs sandwiches, drink bottles, baguettes, salad boxes out of the product fridge and dumps them into a bag for life | Y: from "he's back" (shot 15 on) he takes sandwiches, bottles, baguettes and salad boxes into the bag (20 takes; grab clip sent) |
| 15 | The police pay no notice | Y: the officers' eyes stay on the manager all through (focus keys); no look round |
| 16 | The robber finally stops and walks away during the final lines | Y: he lowers the bag after "That's crazy" and walks out of the door during the last lines (walk-out clip sent) |
| 17 | Cop 1: Hey, we heard there was, uh, a robbery. | Y: in the film word for word (checked chat 13); stand-in timing until Sam records |
| 18 | M: Four hours ago. | Y: in the film word for word (checked chat 13); stand-in timing until Sam records |
| 19 | Cop 2: That’s nuts. | Y: in the film word for word (checked chat 13); stand-in timing until Sam records |
| 20 | Cop 1: Tell us about it. | Y: in the film word for word (checked chat 13); stand-in timing until Sam records |
| 21 | M: It’s the usual guy. | Y: in the film word for word (checked chat 13); stand-in timing until Sam records |
| 22 | Cop 1: What guy? | Y: in the film word for word (checked chat 13); stand-in timing until Sam records |
| 23 | Cop 2: Yeah, what guy? | Y: in the film word for word (checked chat 13); stand-in timing until Sam records |
| 24 | M: The one who does this every day. | Y: in the film word for word (checked chat 13); stand-in timing until Sam records |
| 25 | Cop 1: *quietly astounded* Every day? | CUT (Sam, 8 Dec: "jump straight to ... oh look, he's back"); kept in reserve/coplifting |
| 26 | Cop 2: wow, that must…suck! | CUT (Sam, 8 Dec: "jump straight to ... oh look, he's back"); kept in reserve/coplifting |
| 27 | M: Yeah. It does. | CUT (Sam, 8 Dec: "jump straight to ... oh look, he's back"); kept in reserve/coplifting |
| 28 | Cop 1: Huge bummer. | CUT (Sam, 8 Dec: "jump straight to ... oh look, he's back"); kept in reserve/coplifting |
| 29 | Cop 2: So what’s he look like. | CUT (Sam, 8 Dec: "jump straight to ... oh look, he's back"); kept in reserve/coplifting |
| 30 | M: Same as last time I called you. Which was yesterday. | CUT (Sam, 8 Dec: "jump straight to ... oh look, he's back"); kept in reserve/coplifting |
| 31 | Cop 1: Yesterday… | CUT (Sam, 8 Dec: "jump straight to ... oh look, he's back"); kept in reserve/coplifting |
| 32 | Cop 2: No…I would recall that… | CUT (Sam, 8 Dec: "jump straight to ... oh look, he's back"); kept in reserve/coplifting |
| 33 | M: and the day before. | CUT (Sam, 8 Dec: "jump straight to ... oh look, he's back"); kept in reserve/coplifting |
| 34 | Cop 1: No way. | CUT (Sam, 8 Dec: "jump straight to ... oh look, he's back"); kept in reserve/coplifting |
| 35 | M: Every day for months. *eyes drifting* Oh look, he’s back. | Y (8 Dec: "Every day for months." CUT, in reserve/coplifting; the rest kept): 'eyes drifting': her eyes slide off to the robber on "Oh" (moves r35) |
| 36 | Cop 2: You got any CCTV of this guy. | Y: in the film word for word (checked chat 13); stand-in timing until Sam records |
| 37 | M: So much. | Y: in the film word for word (checked chat 13); stand-in timing until Sam records |
| 38 | Cop 1: Damn, you should show that to someone. | Y: in the film word for word (checked chat 13); stand-in timing until Sam records |
| 39 | Cop 2: Could help. | Y: in the film word for word (checked chat 13); stand-in timing until Sam records |
| 40 | Cop 1: Help someone find him. | Y: in the film word for word (checked chat 13); stand-in timing until Sam records |
| 41 | Cop 2: Someone should definitely stop this guy. | Y: in the film word for word (checked chat 13); stand-in timing until Sam records |
| 42 | M: He’s right there. | Y: in the film word for word (checked chat 13); stand-in timing until Sam records |
| 43 | Cop 1: Like, right behind us? | Y: in the film word for word (checked chat 13); stand-in timing until Sam records |
| 44 | Cop 2: That’s crazy. | Y: in the film word for word (checked chat 13); stand-in timing until Sam records |
| 45 | Cop 1: So crazy. | Y: in the film word for word (checked chat 13); stand-in timing until Sam records |
| 46 | Cop 2: God, it is a scourge, you know. An absolute scourge. | Y: in the film word for word (checked chat 13); stand-in timing until Sam records |
| 47 | Cop 1: I hate that this is happening to you and I just want you to know that we think it…super sucks. | Y: in the film word for word (checked chat 13); stand-in timing until Sam records |
| 48 | Cop 2: Big sucks. | Y: in the film word for word (checked chat 13); stand-in timing until Sam records |
| 49 | Planning: the riskiest moves as 2-3 s clips, a "Rehearsal clips sent:" line (rule 8) | Y: rehearsal clips sent: the employee's work, grab, glance, walk-out (chats 8-12) |
| 50 | Planning: the general audit (each body alone; start from the template) |  |
| 51 | Planning: the PLAN of the world in metres, a camera per shot (rule 1) |  |

## Kit found at the start (the full rows: notes/archive/coplifting-notes.md; the methods below carry what to use)

## Methods for this film (read before planning)
(methods.py at the film's start: the proven way for each kind of thing this film has; plan every person, place and move with these; a NO PROVEN WAY line is practised first or said to Sam plainly)
- Hair, short (swept, back, side parting): any real or invented person (brief: "hair"): one solid 3D haircut round the head, every view (front too) cut from it; name the signature traits from the photos first; show Sam three versions pushed by different amounts. Tool: hair3d.py (CUTS, draw); hairfit.cut_points, hairfit.bare_patches; the guard hair3d.flat_hair. Not: flat hair pieces per view nudged by eye (Jensen Huang v1: "clearly the wrong tool"; Open Wounds 2, 3, 4). Proof: rule 97; kittest tipped_hair_kept.
- Sitting (chair, bench, bed, car), standing up, sitting down (brief: "seat"): the sitting kit's measured seats and moves; R7's lower body (lap, knee, bum); every straight edge he sits on named in LEVEL_PIECES so it reads level both sides. Tool: sitting.py (Seat, Desk, pose, stand_up, sit_down); moves.seated; levelcheck.py. Not: hand-built legs per shot (DWP'd 3, twice); the bed's edge stepping down beside him (The Patriot 5, 23). Proof: kittest straight_edges_read_level.
- Anyone seen from behind (or three-quarter behind) (brief: "back to"): the turned head's back view (the neck flares into the shoulders, views.BACK_NECK); the hair's back cut from the same solid haircut; only poses that read from behind (rule 64). Tool: turnhead.py (back view); views.back_neck; hair3d / bob3d; moves.READS_FROM_BEHIND. Not: a long thin stalk of neck (The Patriot 5 shot 6, close behind Danny); a pose that reads only from the front. Proof: kittest back_neck_flares.
- One person touching another, or a hand on a thing (brief: "grab"): the touching tool on the other person's own drawing (or the thing's), never pasted by a film's own code; a touch it can't do yet is said to Sam plainly. Tool: touching.py (Placed, spot, reach, check); figure.HAND grip. Not: a hand floating on Barlow's chest (Huang-derful 27). Proof: rule 98; kittests touching_lands_on_things, touching_lands_or_refuses.

## Shots (from Sam's shot style: a cut every time the other side of the counter speaks; 19 shots)
Camera A (shop floor side, straight on at the counter): the manager behind the counter, the employee working behind her (coffee machine, holding oven), the back wall and menu boards.
Camera B (behind the counter, straight on out): the two cops side by side at the counter, the seating area behind them, the street window and door, the product fridge.
| shot | side | brief lines | robber |
|---|---|---|---|
| 1 | B | 17 | - |
| 2 | A | 18 | - |
| 3 | B | 19-20 | - |
| 4 | A | 21 | - |
| 5 | B | 22-23 | - |
| 6 | A | 24 | - |
| 7 | B | 25-26 | - |
| 8 | A | 27 | - |
| 9 | B | 28-29 | - |
| 10 | A | 30 | - |
| 11 | B | 31-32 | - |
| 12 | A | 33 | - |
| 13 | B | 34 | - |
| 14 | A | 35 (eyes drift past the cops: "Oh look, he's back") | - |
| 15 | B | 36 | grabbing at the fridge, filling the bag |
| 16 | A | 37 | - |
| 17 | B | 38-41 | still grabbing |
| 18 | A | 42 ("He's right there") | - |
| 19 | B | 43-48 | stops after "That's crazy", walks out the door during the last lines |

## Plan extras (rules 24-26, 54, 55)
Unmeasured: none; every row is priced from the nearest past film (Disgraced 20.7%, DWP'd 24.7%, both five-ish invented or real people in one place).

| thing, build or risky move | KNOWN (where) or NEW | why | stage | estimate (% of a week) | measured from | spent |
|---|---|---|---|---|---|---|
| Manager, employee, two cops, robber (invented faces) | KNOWN: people kit (people.py), woman's build, boxed beard | no likeness work | cast | 1.5 | Disgraced cast | |
| Police uniform | KNOWN-ish: Met officers in source/power_crime_cast.py, moved into the people kit | hi-vis over black | cast | 0.5 | Disgraced cast | chat 3 (cast, all rows): 2.0 |
| Black hoodie with hood up | NEW | hood is a new garment, front and side | cast | 1 | Disgraced cast | |
| Greggs uniform, bag for life | NEW | flat parts on the people kit; bag fills up | cast | 1 | Disgraced cast | |
| The Greggs shop: two flat paintings (counter side, seating side) with fridge, coffee machine, holding oven | NEW | one plan in metres, one painting per camera | sets | 4 | DWP'd sets | |
| Shot board | KNOWN: rough.py board | | board | 1 | DWP'd board | |
| Robber grabbing from the fridge into the bag, on a loop; walking out | NEW move (touching tool, hand on a thing); walk KNOWN | rehearsal clip first (rule 8) | moves | 2.5 | DWP'd moves | |
| Employee's work loop (coffee, trays from the oven) | NEW move (touching tool) | rehearsal clip first | moves | 1.5 | DWP'd moves | |
| Talking, the 180 cuts, eyelines | KNOWN: acting kit | | moves | 1 | DWP'd moves | |
| First animatic | | | animatic1 | 1.5 | DWP'd | |
| Notes rounds (two) | | | round | 3.5 | Disgraced | |
| Final | | | final | 1 | Disgraced | |

Total about 20% of a week: over the 15% aim (the shop, the robber's grabbing and the employee's work are all new). Told to Sam.

## Staging picks (made for Sam, said in the plan message)
- Camera A is a clean single on the manager (no cops' shoulders in frame); camera B holds both cops.
- The fridge stands against the side wall behind the cops, so the robber is side-on and his scowl shows.
- The cops never turn round, even on "right behind us?" (deadpan).
- The seating area is empty: no other customers.
- No sound effects or music (voices only), unless Sam asks.

## The acting list (rule 74; written from the agreed beat sheet, 07 Dec; every feeling and gesture from the passed set)
Camera A: a single on the manager (her flat face is the joke). Camera B: both officers side by side (their faces and
the robber behind them together are the joke). Slight faces only where the face is over about 100 dots tall on the
phone (checked on the shot board; otherwise "clear", acting-set rule).

| line | who | shot and why | face | body | lands on |
|---|---|---|---|---|---|
| 17 "Hey, we heard there was, uh, a robbery." | Officer 1 | B (shot 1): setup, both officers | curious slight; eyes on her | hands on his belt, still; a small head tilt | "uh" (tilt) |
| 17 (listening) | Officer 2 | B (shot 1) | bored slight; eyes on her | still | - |
| 18 "Four hours ago." | Manager | A (shot 2): the flatness is the joke | bored slight (lids a third down, flat brows); eyes on them | still, hands on the counter | none: no move at all |
| 18 (behind her) | Employee | A (shot 2), background | irritated slight (lips pressed: stressed) | the work loop: coffee machine, trays from the oven; never looks up | - |
| 19 "That's nuts." | Officer 2 | B (shot 3) | sincere slight | a small head shake | "nuts" |
| 20 "Tell us about it." | Officer 1 | B (shot 3) | sincere slight, eyes on Officer 2 then her | a slow nod, agreeing | "about" |
| 21 "It's the usual guy." | Manager | A (shot 4) | bored slight | still; one slow blink | "usual" (blink) |
| 22 "What guy?" | Officer 1 | B (shot 5) | curious slight | head tilt | "guy" |
| 23 "Yeah, what guy?" | Officer 2 | B (shot 5) | curious slight | the same head tilt, a beat after Officer 1's | "what" |
| 24 "The one who does this every day." | Manager | A (shot 6) | bored slight, eyes steady on them | still | "every day" (slow blink) |
| 25 "Every day?" | Officer 1 | B (shot 7) | startled slight (brows up, a blink, small widening of the eyes), settles | head pulls back a touch | "day" |
| 26 "Wow, that must... suck!" | Officer 2 | B (shot 7) | curious slight while searching, then proud slight | a nod, pleased | "suck" |
| 27 "Yeah. It does." | Manager | A (shot 8) | bored slight | no movement at all | - |
| 28 "Huge bummer." | Officer 1 | B (shot 9) | sincere slight | a small head shake | "bummer" |
| 29 "So what's he look like." | Officer 2 | B (shot 9) | bored slight (lazy), no notebook | thumbs in his vest | - |
| 30 "Same as last time I called you. Which was yesterday." | Manager | A (shot 10) | bored slight; exasperated slight (eyes close for a beat) | still | "yesterday" (eyes close) |
| 31 "Yesterday..." | Officer 1 | B (shot 11) | sheepish slight: eyes slide away from her | a small shift of weight | "Yesterday" |
| 32 "No... I would recall that..." | Officer 2 | B (shot 11) | sheepish slight, eyes away | a small head shake | "recall" |
| 33 "And the day before." | Manager | A (shot 12) | bored slight | still | - |
| 34 "No way." | Officer 1 | B (shot 13) | startled slight (the same as line 25) | head pulls back a touch | "way" |
| 35 "Every day for months. Oh look, he's back." | Manager | A (shot 14) | bored slight; eyes drift past the officers' shoulders to the door and fridge | head stays still: only the eyes move | "Oh" (eyes go) |
| 36 "You got any CCTV of this guy." | Officer 2 | B (shot 15): the robber in plain sight behind them | proud slight | lean in | "CCTV" |
| 36 (behind them) | Robber | B (shot 15) | irritated clear (narrowed lids, brows down: the scowl), never looks at the police | grabbing from the fridge into the bag, unhurried | - |
| 37 "So much." | Manager | A (shot 16) | defeated slight | a sigh first (the breath out), then the line | "So" |
| 38 "Damn, you should show that to someone." | Officer 1 | B (shot 17), robber still grabbing | sincere slight | palms up | "someone" |
| 39 "Could help." | Officer 2 | B (shot 17) | sincere slight | a nod | "help" |
| 40 "Help someone find him." | Officer 1 | B (shot 17) | sincere slight | a nod | "find" |
| 41 "Someone should definitely stop this guy." | Officer 2 | B (shot 17) | sincere clear | a firm nod | "definitely" |
| 42 "He's right there." | Manager | A (shot 18) | bored slight; eyes on the robber, not on them | a small nod towards him | "there" |
| 43 "Like, right behind us?" | Officer 1 | B (shot 19) | curious slight; eyes stay on her | no head turn (deadpan, staging pick) | "behind" |
| 44 "That's crazy." | Officer 2 | B (shot 19) | curious slight | a small head shake | "crazy" |
| 44-48 (behind them) | Robber | B (shot 19) | irritated clear | stops grabbing after "That's crazy", lifts the full bag, walks out of the door behind them | "That's crazy" (stops) |
| 45 "So crazy." | Officer 1 | B (shot 19) | sincere slight | a nod | "crazy" |
| 46 "God, it is a scourge, you know. An absolute scourge." | Officer 2 | B (shot 19) | sincere clear | a slow head shake | "scourge" (both) |
| 47 "I hate that this is happening to you, and I just want you to know that we think it... super sucks." | Officer 1 | B (shot 19) | sincere clear | hand to chest | "know" (hand), "super" |
| 48 "Big sucks." | Officer 2 | B (shot 19) | sincere clear | a nod | "Big" |
| every B shot (listening) | the other officer | B (shots 1, 3, 5, 7, 9, 11, 13, 15, 17, 19) | the speaker's feeling, one strength lower | still, small breathing only | - |

Questions before writing it: none needed; the agreed beat sheet settled every line's tone (resigned manager; kind, useless officers).
Acting notes sent to Sam: 07 Dec


(Sam's answers to the plan, 07 Dec: moved to notes/archive/coplifting-notes.md in chat 5.)

Cost line (recorded every handover; shown to Sam only on a problem): film so far 19.5% of a week (2026-12-07)
