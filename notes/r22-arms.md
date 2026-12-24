# R22. Arms with decent human proportions, every angle (reserve job; Sam, 17 Dec)

Sam, 17 Dec, after the armpit-line sheets: "N. These results are a failure. Poor performance and proportions on every
angle. Write into a reserve job handover and tell that reserve job it needs to start with better learning and
planning." Earlier the same day: "B is the closest by far, but the side-on views are abysmal and far worse than what we
had before. If you look at what we had before, they were at least one part, and also the new arms are weirdly thin on
the side look. I feel like we don't need to overcomplicate this. We just need to get this back to decent human
proportions." First note (17 Dec): "the seam where the inner arm connects to the torso/shoulder area, isn't quite
right. I believe there is too much open area there." And: "I still want one flowing body, not an entirely isolated
segmented arm attached to the torso."

Waits until Sam names it (reserve rules). Opus high. R1 (body shapes) waits on this job: Sam wants the arms right first.

## THE FIRST THING THIS JOB DOES: learn, then plan, then show Sam a picture. No code before his yes on the plan.
Sam's words: start "with better learning and planning". Two chats went straight to tuning where a line starts and stops,
then to helpers and a judge, before Sam had seen a picture of what was built. Do not repeat that.
1. **Learn (no code):** gather honest references for every angle: front, three-quarter, side, three-quarter back, back,
   seated; a man, a woman, a heavy build; clothed (jacket, polo, hoodie, dress). Also several professional flat-style
   cartoon shows' people in the same views (how the best flat styles join arm and body, and how thick the arm is side
   on). Today the project holds only four front-on standing men (references/figure-rig/, Sam's, 8 Nov); Wikimedia
   Commons was rate-limiting on 17 Dec (source/wikifetch.py is the known fix); ask Sam for phone photos as a numbered
   question if honest references cannot be found.
2. **Measure proportions, not lines:** per view and build, as parts of the body: shoulder width, the arm's width at the
   shoulder, mid upper arm, elbow, wrist (side on especially: Sam found the side arm "weirdly thin"), arm length (elbow
   and wrist heights), how far the hanging arm sits from the body, where the armpit sits, how the shoulder's outline
   turns into the arm. Measure the same things on today's drawing (views.standing, limbs, figure.UPPER/FORE) and table
   the differences. The fault Sam sees may be the arm's SHAPE and SIZE, not the line.
3. **Plan, through the plan gate** (notes/next-jobs.md "FIRST JOB: the plan gate"): what changes in the arm's shape per
   view, the target numbers from step 2, what stays (finished films keep their drawing; Sam: "don't overcomplicate").
4. **Show Sam one sheet FIRST** (today beside the planned look, drawn honestly, every angle, phone size and close up)
   and get his Y before any helpers, judge or build. Then build, then the kittest from the measured targets.

## What was tried and failed (do not repeat as is)
- Chat 1 (session_01J1JB7YMYQJD8aCv4NPy8kN): the arm's line over the body starts higher (limbs.ARMPIT_HIGH 0.18 vs
  ARMPIT 0.35) and a seam curls up and over the arm's top. Sam: "one flowing body, not an entirely isolated segmented
  arm". Then changed to rise into the shoulder and fade (A), but not shown to Sam.
- Chat 2 (session_01J1JB7YRKrbJivKNKyx8nBQ): judge picked "measure first, then show"; a second look B (the line turns
  briefly into the chest, CAP chest 0.6 / chest_up -0.3); side on put back as before (limbs.side_on). Sheets:
  notes/proposals/armhole/sheet/before-after-2.jpg (today, A, B), before-after-3.jpg (today vs B). Sam: N, "a failure
  ... poor performance and proportions on every angle".
- All of it is behind people.ARMHOLE_ON = False: NO film draws it. Code: source/limbs.py (_armhole, side_on, CAP,
  ARMPIT_HIGH, SLIVER_PROUD), source/views_d.py (one_line takes the yaw). Remove or reuse it as the plan decides.
- Kittest armpit_line_starts_high tests that look (passes); retire or rewrite it with the new targets.
- Photo measure done (Sam's four front photos only): the armpit fold sits about 0.18-0.23 of the upper arm below the
  shoulder joint. Only men, front on, low resolution: not enough to plan from.
- The analysis of the whole arm (ten points): notes/archive/arm-analysis.md. Point 4 (wide builds: the arm hangs over the
  widest point; the hang is set by name, not from the body's width) belongs in this job's proportions too.
- Proposal route record: notes/proposals/armhole.md (judge verdict: helper B's version; leak noted: the problem file
  steered helpers to "the line starts too low").

## Why it failed (for the plan)
- Fixed the line, not the arm: every fix since 7 Nov moved how much of the arm's ink is hidden; none checked the arm's
  width, length or shape against a real body per view.
- Sam saw a picture only after building, helpers and a judge (Right first time, point 3: look as a viewer while
  building; show before asking).
- References were too thin (front on, men only) and were gathered after the build, not before.

## Chat 1 of R22 (17 Dec, session_01GznaARbA5H3z63tPwGhoef, Opus): learning and plan DONE, waiting on Sam
- Learned and measured (no kit code): the measured 3D body from five sides, three builds plus a heavy woman
  (notes/proposals/r22/measured/), and today's people with sleeves painted red (notes/proposals/r22/today/); numbers in
  notes/proposals/r22/measures.json. Professional flat-style turnarounds looked at (not kept: watermarked).
- Found: the arm's top half is faded into the body on purpose (limbs.ARMPIT fade); side on the arm starts halfway
  down; the shoulder is a square box corner; the forearm is 15-25% thin; the armpit sits too low. Length is right.
- Plan through the gate: notes/plans/r22-arms.md. Sheet sent: notes/proposals/r22/sheet/arm-today-vs-real.jpg.
- Asked Sam: Q1 Y/N go to step (a), a trial sheet of the planned look. NEXT on his Y (Opus high): try clothed photos
  via the web page reader (known fix 2), then draw the trial (outside the kit) and look at it phone and full size.
- Sam, 17 Dec: "1. Y. Keep our circle hands though, that's part of the art style" (kept; written into the plan).
- Trial DONE (same chat): notes/proposals/r22/trial/ (newarm.py patches limbs at run time; source/ untouched). Pages
  sent: trial/sheet/p1-whole.jpg, p2-close.jpg (five people, six views). What it does: widths from the measured
  profile per view (+ clothes' ease), the fill no longer faded at the top, side on both edges rise into the shoulder
  (ARMPIT blends front (0.2, 0.35) to side (-0.12, -0.05)), the arm starts 0.45 w higher side on, the far arm turned
  keeps a narrow top (no hump; FAR), from behind the top stays today's size (the back's outline rounds over it).
  Learned on the way: the body's front outline rounds over a circle of 1.15 x arm_w at the joint (body.ARM_TOP), so the
  arm's top must match it or a ring/corner shows; the back view's outline uses the default 30.
  Not fixed (R1's job): the heavy build's square box shoulders front on.
- Asked Sam: Q1 Y/N build it into the kit for new films (about 3%, then the kittest about 1%).
- Sam, 17 Dec: "Y" to Q1: build the trial's arm into the kit for new films only, then the kittest. Handed to a fresh
  chat (cost amber here).

## NEXT CHAT (R22 chat 2, Opus high): build the new arm into the kit
1. Read notes/plans/r22-arms.md and notes/proposals/r22/trial/newarm.py (the trial: every number and rule there is
   what Sam said Y to; pages trial/sheet/p1-whole.jpg, p2-close.jpg).
2. Build into source/limbs.py behind ONE new-film switch (people.NEW_FILM_KEYS, a 'arm_r22' stamp; finished films
   keep their drawing): the per-view width profile (FRONT / SIDE / far-arm / from-behind tops), the fill not faded
   at the top, ARMPIT blended by view, the side-on raise (UP_SIDE). The yaw must reach the arm (views_d passes the
   yaw: see how chat 2 of the armpit line did it, views_d one_line takes the yaw; limbs.side_on). Far arm: the arm
   drawn before its body (limbs 'back'), not a sign table. arm_w from the shoulder width x the measured share x
   clothes' ease (newarm.target_w), set in people for new films.
3. Remove the armpit-line code (ARMHOLE, _armhole, ARMPIT_HIGH, SLIVER_PROUD's switch, kittest armpit_line_starts_high)
   unless something else uses it.
4. Kittest from the measured targets (measure.py's method): arm widths per view within 10% of the trial's, the arm
   present from the shoulder's top side on, no ink across the arm's top, no hump on the far shoulder turned.
5. Redraw the two pages with the kit (not the trial) and check they match; send to Sam; ask for his Y on new films.
Cost so far: chat 1 about 1.9% of a week (learning + trial).

## Chat 2 of R22 (17 Dec, session_01GznaAVPM2mQ2jghWyoVLQo, Opus high): BUILT into the kit, waiting on Sam's Y
- Built behind one new-film switch: people.BEFORE_ARM_R22 (every film with a cast today: BEFORE_REAL_TIE + vetoed),
  'arm_r22' in people.NEW_FILM_KEYS; people.load and crowd_person set arm_w = limbs.r22_arm_w(sp) (the trial's
  target_w). limbs: R22 / YAW set by one_line(sp, yaw); _r22_widths (FRONT / SIDE blend by view, from behind the
  back's top R22_BACK_TOP, the far arm = drawn before its body (BODY not yet handed), side-on raise R22_UP_SIDE);
  _one_line keeps the fill whole under R22; r22_armpit() blends ARMPIT by view. Wrist slimming and a muscular
  swell still multiply on top.
- Removed: ARMHOLE, ARMPIT_HIGH, CAP, SEAMS, side_on, _armhole, SLIVER_PROUD and its switch, people.ARMHOLE_ON /
  BEFORE_ARMHOLE, kittest armpit_line_starts_high.
- Checked: the kit draws the trial's 30 pictures (five people, six views) to the dot (0 dots apart); today's drawing
  unchanged in all 30 (0 dots against the code before this chat). Pages redrawn by the kit:
  notes/proposals/r22/kit/p1-whole.jpg, p2-close.jpg (identical to the trial pages). Sent to Sam.
- Kittest r22_arm_proportions (kittests_drawing): sleeves painted red, man (suit) and woman (polo), 0/45/90/180:
  widths within 10% of the trial (R22_TARGETS), side-on top above the joint, no ink across a near arm's top, no
  far-shoulder hump; catches today's arm, a seam over the top (231 dots) and a far hump (192 dots).
- Kit tests reaching the changed code (--changed, 149 run): 9 red, every one the same on the code before this chat
  (named_lines_shared_inputs_milburn, people_from_a_description, hair_fits_photos, old_sides_only_for_finished_films,
  shoulder_cap_seen, huw_closed_mouth_level, disgraced_animatic3_beats; borrowed_head_hung, neck_flows_into_torso,
  arm_round_shoulders_rests_on_top, far_collar_wing_turned crash only on 'soundfile' missing in this container).
- Asked Sam: Q1 Y/N the new arm for new films. On N: the switch is one line (drop 'arm_r22' from NEW_FILM_KEYS).
- Sam, 17 Dec: "Y" to Q1: the new arm stays on for every new film (already switched on: 'arm_r22' in
  people.NEW_FILM_KEYS). R22 DONE. R1 (body shapes) was waiting on the arms; it starts only when Sam names it.
