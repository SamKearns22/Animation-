# Rollercoaster ride, front on: grey practice (Dumbsday practice chat 2, 18 Dec): STOPPED EARLY

**State: stopped on request before any clip.** The Dumbsday likeness chat sent word that Sam asked to stop all
Dumbsday work because usage was running out. No clip was made and Sam has not been asked anything. The next chat
(any account) picks up from "Next steps" below. Seed: parent chat session_01GznaASpZFvFz1FsfcUcLhc, Sam's Y (18 Dec,
Q7 option 1), part (b) of the practice.

## Proven so far
- `rider_test.py` (run from the repo root): grey crowd-pack men (cloth_practice.people()) seated with the kit's own
  seated tools (`sitting.spec_upright` + `sitting.arm_free` hands up, `sitting.realize`), drawn front on with
  `views.person`. Picture: `riders-arms-up.png` (from the left: hands on thighs, then three ways of holding the arms up).
  The 3rd (hands at x 110, y -260, z 20; elbow pole (1, 0.2, -0.3)) reads best; a wider V (x ~260, y ~-300) was
  next to try.
- What the kit needs for this (learned the hard way, takes about 15 s for 4 people):
  - `sp['seat_solid'] = 'body'`, or views refuses "old flat seated legs".
  - `B.SS = 1` and `B.Cam(1.0, 540, 960)` on a 1080 x 1920 canvas (B.Cam's centre is fixed to the frame's).
  - The kit draws an office chair under a seated person: pass `j['chair_draw'] = lambda *a, **k: None` to leave it
    out (the coaster car is drawn instead).
  - Jolt controls on a seated pose: `bob` (body drops), `lift` (off the seat: airtime), `lean` (forward pitch),
    `head_dy`, `nod`, `head_roll` (sideways head tilt that shows front on). `head_lean` shows only in side views.
  - Open mouth (screaming): `sp['mouth'] = 'open' | 'shout' | 'cheer'` (views_d line ~215).
  - views.person's tilt (e, c) never goes below views.ELEV (a camera below the body cannot be drawn), and over
    views.HIGH (40 degrees) needs lying.stand's 3D body. So the camera must stay a little ABOVE each rider.

## The plan (by numbers, not yet built)
- **Camera: a drone flying backwards down the drop ahead of the train** (a solid on a path, sets.Cam). A fixed
  camera at the bottom sees the riders from below at the crest (the kit cannot draw that) and they are tiny far up the
  drop. The drone stays a little above the riders' line (about 15-20 degrees in their own frame), starting ~6 m
  ahead at the crest and closing to ~2.5 m at the bottom, then the train passes under it. It follows the smooth
  track, not the bumps, so bumps shake the train in frame.
- **Track:** crest, a ~12-14 m drop at ~50 degrees, pull-out, flat. Speed from energy (about 3 m/s at the crest,
  about 15 m/s at the bottom). Bumps as small kinks in the track. Near-weightless at the crest (capes and hair float
  up), heavy at the pull-out (riders pressed down, arms sag).
- **Riders' bodies:** spring-and-damper responses to the car's felt forces (car acceleration minus gravity, in the
  car's frame) driving bob, lift, lean, head_dy, nod and head_roll; arms held up, floating up at the crest, sagging at
  the pull-out, pushed back a little by the wind.
- **Cloth:** cloth.Frame per rider (kit x to screen right, kit y to the car's down, kit z to the car's forward); still
  air, real gravity, so the relative wind does the rest. Row 1: two riders with hair locks only (clearest faces).
  Row 2 (seats raised ~0.15 m): red cape and green hooded cloak, so capes stream back into empty space, not into
  anyone's face (cloth does not hit other riders). Low seat back as a Frame box, top about 21 cm below the neck; settle
  the capes in a head wind with the seat back rising from below so they drape OVER it, not trapped behind it.
- **Draw order per frame:** sky, ground and track (world lines), then row 2 (cloth behind, person, cloth in front),
  row 1, then the car nose and lap bars over the lower bodies. Simulate first, then draw 4 at a time
  (cloth_practice.clip's way). Check: cloth.faults, plus moveplan.scan over the body numbers.

## Next steps
1. Build `source/coaster.py` (track, speed, drone camera, rider responses) and `source/coaster_practice.py` (the clip),
   from the plan above and `source/cloth_practice.py`.
2. Make the grey clip here (notes/learn/coaster/coaster-practice.mp4), look at it at phone size and full size.
3. Send Sam the clip and ask pass or fail.
