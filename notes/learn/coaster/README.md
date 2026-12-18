# Rollercoaster ride, front on: grey practice (Dumbsday practice chats 2 and 3, 18 Dec)

**State (chat 3): the grey clip `coaster-practice.mp4` PASSED by Sam, 18 Dec ("Haha that's funny. Love it."); proven method methods.py coaster_ride.** Chat 2 stopped on
request before any clip; chat 3 built it from the plan below. Seed: parent chat session_01GznaASpZFvFz1FsfcUcLhc, Sam's Y (18 Dec,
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

## Built in chat 3
- `source/coaster.py`: the track from the forces it should give (lift 30 degrees at 3 m/s; crest shaped for 0.15 g,
  no tighter than 5 m; 55 degree drop; pull-out at 3.2 g; 17 m crest to bottom; 18.5 m/s = 67 km/h at the bottom),
  the car at any time (place, pitch, speed, felt load, bumps as damped jolts with a little roll), the camera rig ahead
  of the train in the car's smooth frame (4.3 m closing to 2.9 m, about 15 degrees above the riders), the riders'
  springs (body on the cushion, head on the neck, arms) driven by the felt load. `python3 source/coaster.py track`.
- `source/coaster_practice.py`: four grey crowd-pack riders (row 2 raised 0.25 m so their faces clear row 1's heads),
  the car drawn from car-frame boxes, cloth per rider in the world (still air), the track behind with its supports.
  About 2 minutes for a 5 s clip. `python3 source/coaster_practice.py clip OUT.mp4` / `still OUT.png T ...`.
- Found and fixed: the cloak's stretch check counted collar pin to collar pin (the body's shape, not the cloth):
  cloth.faults now skips threads pinned at both ends. At 18 m/s the cloth needs 4x the steps (SUBX).
- Found (limits, said plainly): hair locks on short hair read as spikes or horns from the front, so short hair has
  none (it barely moves at this speed anyway); long hair streaming (Thor) needs his own haircut from the heads chat
  first, then locks wide enough to read as a mass (cloth.locks width=). Raised arms press a hooded cloak: arms close to
  the head squash the hood, wide arms pull the collar; the hooded rider holds his hands a little narrower (hx0 165),
  leaving about 7% stretch (limit 6%) at the shoulder, not visible.

- Screaming with excitement on the house heads: `sp['mouth'] = 'v:O'` (a round gasp over the crest) then `'v:AI'`
  with `sing_smile` (wide open, happy); the old 'open'/'shout' keys barely open a house head's mouth.
- Draw order that holds: sky and ground, the track, then the car's back wall and SIDES (the raised arms are nearer
  than the walls' tops), row 2, row 1's seat back, row 1, then the lap bars and the nose.

## Next steps (chat 2's list, now done up to 3)
1. Build `source/coaster.py` (track, speed, drone camera, rider responses) and `source/coaster_practice.py` (the clip),
   from the plan above and `source/cloth_practice.py`.
2. Make the grey clip here (notes/learn/coaster/coaster-practice.mp4), look at it at phone size and full size.
3. Send Sam the clip and ask pass or fail.
