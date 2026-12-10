# R19: true sizes in the solid room, every person and thing in the Satire films (Sam, 9 Dec; tool job, Opus high to design, medium to build)

Sam, 9 Dec: "I would have guessed it could use the mathematics of location within the space to understand 1) where
things stand relative to other things and 2) whether they are inappropriately colliding or clipping." Then: "Expand
that job so that all measurements of all objects and characters are appropriate for our Satire films."

Why (R18, notes/r18-clipping-mend.md): the solid room (source/world.py) measures people as rough stand-ins
(clipcheck.person_solids: a hand is a 9 cm ball, a forearm 8 cm thick, a torso 22 cm, one size for every build) and
places each person's depth from the feet with a few cm of slack. So a hand lying flat on a counter measures 3-4 cm
"into" it, the same as the robber's real faults; R18 had to lean on the picture to tell them apart, and 10 harmless
lines are left (her arm on the oven's open door, near the counter top with the tray).

## Plan

- Plan (R19): (1) PEOPLE: every body part's solid sized from the drawing itself, per person and per pose (the outline
  the people kit draws: views/figure widths for hand, forearm, upper arm, torso front-to-back and across, thigh, shin,
  foot, head and neck), in metres from the person's own height on screen; each build (the stocky officer, slim
  employee) gets its own; no fixed radii. Hands flat (a box or slab at real palm thickness, about 3 cm), not balls.
  (2) DEPTH: where each person stands, tightened to the cm: from the feet AND the drawn size of the head together,
  cross-checked, the slack measured and printed. (3) THINGS: every places-kit piece in the Satire films (shop, police,
  office, street, house, car pieces) checked against real-world sizes (counter 90-100 cm high, oven door glass, fridge
  shelves 24 cm apart, door 2.0-2.1 m, chair seat 45 cm ...): a table of each piece's size against the real one, wrong
  ones mended IN the kit so the drawing and the room agree. (4) Then the solid room's TOL becomes a real touch (skin
  meets surface: 0.5 cm), and R18's picture test stays as a second look. (5) Proof both ways, as R18: Coplifting
  4.8-19.5 s falls to the real ones (target 0 for the employee); the robber's known-bad grabs of 8 Dec (old film at
  commit 01616fd) all still caught; one more Satire film's sets measured. Sam sees before/after counts and pictures;
  in for good on his yes. Films are not touched except where (3) finds a wrong-sized piece: that is shown to Sam first.

Gate (Statement One and Right first time):
- S1 quality and cost: the check gets the accuracy Sam asked for; cost kept down by reusing R18's proof scripts, the old film copy and the kit's own outline numbers; process work, aim under 5% of a week, stop and ask at 8%.
- 1 proven methods: sizes read from the people kit's own drawing numbers (the outline is the proven drawing); real-world sizes from published measurements; practised on Coplifting before any other film.
- 2 tools hold the limits: the true sizes go INTO the tool that builds each person's solids (clipcheck.person_solids) and into the places kit pieces, so a wrong size cannot be measured or drawn; no after-the-event filter.
- 3 look as a viewer while building: each sized person drawn with their solids outlined over them at full size where hand meets thing, and at phone size, before it is used.
- 4 views the drawing can carry: no new views; the film's shots are not touched.
- 5 physical: built into the tool: a hand rests on a surface at its real thickness, bodies have their real depth, things their real sizes, so touching, resting and passing through are told apart by plain geometry.
- 6 note given twice: Sam's clipping notes (8 Dec robber, 9 Dec R18) were fixed by reading the picture; the first fix did not hold all the way because the measured sizes were never made true: this job puts them in the tool.
- 7 choices not mistakes: a mistake in a tool (rough sizes give false faults); no artistic choice; any piece resized in a film is shown to Sam first as it may change a look.

## Held (Sam, 9 Dec: "I would have thought you'd have proposed this as a plan first before proceeding")
- The R18 chat opened the R19 chat straight after Sam's "Expand that job", without showing him the plan. The new chat
  was told to stop and wait. The plan went to Sam for Y/N. For a tool fix (rule 2): the chain guard on create_session
  could refuse to open a job's chat until Sam's Y on its plan is recorded; not built (that chat ran out of room); a job
  for Sam to name.

## Sam's steer (9 Dec): "it matters less to me whether it is real size or not, what matters is that you can navigate the objects appropriately and accurately"
- So: step (3) changes. No resizing of things to real-world sizes (the 40 cm cake cabinets stay as drawn). Instead
  every thing's measured shape must match the thing AS DRAWN (its openings, depth, edges), and every person's parts
  as drawn, so moving round, reaching into and touching things is judged accurately. Real-world sizes only as a guide
  where a drawing gives no depth. Waits for Sam's Y on this changed plan.

## Sam, 9 Dec: "Consider a more elegant solution." Proposed (waits for his Y): ONE set of numbers for drawing and checking
- The solid room stops estimating anything back from the picture. It reads the numbers the frame is drawn FROM: each
  person's place in the plan (the film's staging, not the soles), each limb's drawn thickness (the people kit's own
  outline widths), each piece's panels (already recorded as drawn, places kit). Drawing and check then agree by
  construction; nothing to size or tune.
- The movers (walks, reaches, grabs: world.route, coplifting_grab, moves) plan with the same shapes, so a hand is put
  ON a surface or INTO an opening and a wrong touch cannot be drawn; the check stays as a backstop.
- Proof both ways as R18. The child chat (session_01U3pKQyaCcjmgJoyikDSNrp, branch claude/r19-true-sizes) holds work
  that partly fits (sizes read off the people kit's drawing); it waits.
- **Sam's Y, 9 Dec** (to the one-set-of-numbers plan; relayed by the R18 chat sNN8wons). Built in
  session_01U3pKQyaCcjmgJoyikDSNrp, branch claude/r19-true-sizes.

## Built (session_01U3pKQyaCcjmgJoyikDSNrp; on the main line only on Sam's yes)
- source/truesize.py: each person drawn ONCE off the picture by the people kit (front, arms out; side, arms forward)
  and measured: limbs from the kit's own width numbers (kit_widths: limbs._arm_spine, views_b.leg's 48/38/27,
  WOMAN_LEG, arm_w, leg_k), the drawn read-out kept beside them as a cross-check (within 6% for all five Coplifting
  people); the head from the drawn top of the hair to the chin (the old solid was a 10 cm ball at the chin, so the top
  of every head went unchecked), the torso across and front to back per build, the hand's breadth and length, the
  shoe. Only a hand's thickness is a real size (3 cm open, 5 cm fist): a flat drawing gives none.
- clipcheck.person_solids uses them (_true_solids; TRUE_SIZES[0] False rebuilds the old stand-ins for a before/after);
  hands are flat slabs, lying palm down unless the forearm hangs or is raised.
- world.py: solids built after the frame is drawn (_build_solids); TOL 1.5 -> 0.5 cm; a film may hand over its
  staging (sp['_plan_at'] = camera metres across, away) and is then read as is; DEPTH line: feet vs drawn size
  (Coplifting: 0 cm, all five people, every frame: its people are drawn straight from their staging, so it needs no
  change); openings: places_shop.HOLE marks the holding oven's lit inside as its doorway, cut out of its front
  (_in_hole: THROUGH, SEEN, unseen()).
- truesize.on_surface(point, normal, shape): the arm_to target that puts a hand ON a surface at its checked thickness,
  for the movers. Not yet used by any film's moves (that changes pictures: Sam's look first).
- Real-size table dropped (Sam's steer). Kittest solid_room_true_sizes.

## Result (9 Dec, session_01U3pKQyaCcjmgJoyikDSNrp): waits for Sam's yes
- Shop stretch 4.8-19.5 s: 16 -> 21 lines. None is a collision a viewer sees (looked: manager's hanging hand 3 cm
  into the middle case's back glass, 4.8-18.7 s; employee's arm on the oven's open door 2-4 cm; her left hand 2 cm
  into the oven's OUTER corner, gripping its side, 9.8 and 14.2 s; her forearm 3 cm into the back counter's top edge,
  16.3 s; 7 SEEN as before). They are real overlaps in the shared numbers, made by the moves (hands placed by
  views.arm_to with no thickness), and hidden before only because the old body was oversized. Mended where they are
  made: the moves place hands with truesize.on_surface (Sam's Q1), not by quieting the check.
- Old robber film (01616fd, 44.4-51 and 57.8-64.4 s, today's check on the old drawing): every grab moment still
  caught (fridge-door grab 58.6-59.8 s by 10 lines, 44.98, 45.15, 45.8-46.0, 49.2-49.4, 61.6 s), and his head into the
  fridge shelf at 50.23 s, which R18 missed, is now caught (the head now reaches the drawn hair).
- Kittests: solid_room_true_sizes (new) and solid_room_lists_only_seen_touches (R18's, settled: the oven-corner grip
  is the only seen touch at 9.8 s) pass.
- Not done: no film's moves changed yet (Q1); things' panels were already recorded as drawn (places kit), and only the
  oven's opening needed marking in the shop; other films' openings unchecked.

## Sam, 9 Dec, on the four touches sent: "It looks like the hands are resting naturally on the glass. These are all false positives. No visual evidence of a problem"
- Q1 answered N: the moves are not changed. The 21 shop-stretch lines are FALSE (a mistake in the tool, rule 7), and
  the R18 part-2 test (_collides: does the thing's paint cover the limb round the meeting place) let them through. A
  note given twice (rule 6): R18 part 2 fixed it by reading the picture with one layer per person, which cannot tell
  "hand drawn in front of the glass" from "glass drawn over the hand". NEXT (fresh chat, tool job): find why _collides
  passes these four (manager 8.4 s case glass; employee 9.72 s oven door, 16.3 s counter edge, 9.8 s oven corner),
  mend it in the tool, proof both ways again (the robber's grabs still caught). Learning need named in R18: each body
  part painted as its own layer.

## R19 part 2 (Sam's Y, 9 Dec, to "do both: mend the recorder first, then the hand-resting step the default for new films' moves"; plan to Sam first)
- Sam asked: can "seeing by dots" become a proper tool to see any drawn thing; how it runs beside the measured room;
  had he built one before (yes: cover.py 22 Nov, each person split into body, each arm and head as layers;
  seeing.py whereis 26 Nov, each layer one flat colour in drawing order); is it the best solution. Agreed answer:
  the measured room plans the space (who stands where, what touches, reach); the dots record is the check's eyes
  (what shows, what is on top); a fault only where both agree; a disagreement the other way (numbers fine, picture
  wrong) is listed too.
- Steps: (1) find where a person's arm and hand stop being recorded as their own layers (best guess: new films'
  one-line shoulder join, limbs.ONE_LINE / views_d person tap, paints arm and body as one; world.py MAP: LAYER says
  "the people kit paints a person as ONE layer"); (2) mend cover's recorder so each hand and arm is its own dots on
  every frame the solid room looks at; (3) world._collides reads those dots: a touch is listed only where the
  thing's paint covers dots of the limb; (4) proof both ways: Coplifting 4.8-19.5 s's 21 lines (Sam: "all false
  positives") to none; the robber's old grabs (01616fd) all still caught, and the head at 50.23 s; (5) then
  truesize.on_surface the default in the movers (views.arm_to callers in NEW films; finished films untouched).
  Cost aim 2-4% of a week, process. First merge claude/r19-true-sizes (not yet on the main line: in with this job,
  on Sam's one yes).

## Where things stand (10 Dec, session_01U3pKR2m165QyM42i3fWWEk, Opus): R19 part 2 DONE, on the main line (Sam's Y)
- Rules that bite next: 6 (a note given twice: this was R18's), 7 (choices vs mistakes), 102 (moves by numbers).
- Done: touch check reads each limb's own drawn dots (shop 21 -> 0; robber's door crossing and shop-front post caught);
  moveplan.rest_on the default for hands on surfaces in new moves; kittest solid_room_reads_each_limbs_dots. 1.6%.
- Next: back to the chat that opened this job (session_01U3pKQyaCcjmgJoyikDSNrp): Coplifting resumes from there.
- Needs Sam: nothing. Read: guides/job-packs.md "A tool job" only if the check is touched again.
- For Claude: world.limb_dots / on_top / _limb_shows / _limb_over; _collides_solid kept for parts with no layer.

## R19 part 2 built (Sam's Y, 10 Dec; session_01U3pKR2m165QyM42i3fWWEk; on the main line only on Sam's yes)
- Branches the start listed, not this job's and left alone: claude/friendly-wozniak-c9upu6 and claude/epic-mayer-s9x95g
  (only notes/logs/plainwords.log), claude/stoic-einstein-ubj17q (kittests_proposals, plainwords, kittest stamps:
  another chat's work).
- (1) Found: nothing stops recording a person's arm and hand as their own layer. cover._arm records each arm WITH its
  hand alone on a clear layer, at Coplifting too (employee armR/armL, body, head; the manager twice). The fault was
  the reader: world._collides looked at 25 points round the part's SOLID shape, which sits a little off the drawn
  limb, so its side points landed beside the drawn hand, on the glass (8.4 s: 10 of 25 points on glass, none on the
  hand). SEEN had the same fault the other way: _shows asks "does any paint of this person's colour show here", so the
  officer's dark beard passed for the robber's sleeve behind him (5.97 s) and the employee's navy back for her own
  forearm under it (15.3-15.7 s).
- (2)-(3) Mended in world.py (cover needed nothing): limb_dots (the part's own drawn dots near the meeting place, from
  its own layer, edges left out); on_top (the layer painted on top at a dot: last recorded whose dots cover it and
  whose colour is the frame's); _collides now needs the thing's paint over >= 3 and >= 8% of the limb's own dots
  (_collides_solid, the old looks, only for a part with no layer of its own); seen_through needs the part's OWN layer
  on top round its middle (_limb_shows) and its paint over the panel's own paint (_limb_over): the robber's arm by
  the fridge post at 11.5 s and the employee's hand by the tray rim at 15.05 s are drawn BESIDE them, not over.
- (4) Proof both ways (12 a second): Coplifting 4.8-19.5 s 21 -> 0 lines (THROUGH 14 -> 0, SEEN 7 -> 0). Old robber
  film (01616fd, today's world/clipcheck/truesize loaded before its own source, worktree in the scratchpad): still
  caught: the walk through the closed right-hand fridge door at the frame he crosses it, 59.88 s (body into the
  door's post), and 61.63 s (hand vanishing into the shop-front post, 90 of 274 dots covered). No longer listed:
  44.98, 45.15, 45.8-46.0, 49.2-49.4 s (forearm across the top shelf's front while reaching in), 50.23 s (head by the
  shelf), 58.6-59.8 s (arm hanging by the door; 59.38-59.8 SEEN was his own BACK matching his sleeve's colour, 393 of
  400 dots his body; 60.47 s the fridge painted over his forearm, not the forearm showing). In each the limb is drawn
  wholly in front (0 of its dots covered), which Sam's R18 part 2 rule says is not clipping; they read fine to me at
  full size, 50.23 s the least sure (shelf and head close). The R18 and R19 looks caught them by the same
  off-the-limb points that made the shop's false lines. Sam judges them (notes/r19-part2-dropped.jpg; caught:
  notes/r19-part2-robber.jpg; shop: notes/r19-part2-shop.jpg).
- (Withdrawn, Sam 10 Dec: "He isn't 'standing in a fridge'".) I claimed a gap: the robber inside the fridge at
  59.92-60.75 s. Wrong: measured, he stands in the aisle 42 cm past the fridge's far end (body z 5.11 m, fridge ends
  4.69 m), seen through its glass end. I judged by eye from the picture before measuring. Lesson: measure the room
  before naming a fault from a picture.
- (5) moveplan.rest_on(j, side, point, normal, shape='palm'): the default for a hand meeting a surface in new films'
  moves (written into moveplan's ORDER OF WORK, step 5): truesize.on_surface lifts the target half a real hand's
  thickness, moveplan.arm_to solves the elbow. Nothing calls it yet; finished films draw from their saved copies.
- Kittest solid_room_reads_each_limbs_dots (new): 6 hand/forearm touches the old looks listed at 8.4 and 9.8 s all
  clear; the oven painted over her hand's dots caught; rest_on's contact point within 0.01 units. R18's
  solid_room_lists_only_seen_touches and R19's solid_room_true_sizes still pass.
- Sam, 10 Dec: Q1 Y ("there are no problems": the robber moments no longer listed are fine); Q2 Y (onto the main
  line, done); Q3 N (the "inside the fridge" gap was my mistake, above).
