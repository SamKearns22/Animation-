**Chat 2 (17 Dec): the axe is being rebuilt by numbers in axe.py; no clip yet (handover.md says where it stands).**
**REJECTED by Sam, 17 Dec (chat 1): every axe swing clips through his body and head; none of the moveplan, world, seeing or
clipping tools were used. Read handover.md first.**

Kind: practice (Vetoed, Sam's Y 17 Dec: "run these on the side so the rest of the project isn't delayed")

# Vetoed's three new moves, practised (chat 1, 17 Dec)

**Tool:** the default ones, no new kind of drawing: the Oval Office in metres (`midterminal_set`), Trump
(`midterminal_cast.TRUMP`) as the flat person seen through the real camera (`lying.stand`), his hands put on the
prop's grips where the camera sees them (`held3d`), elbows from `moveplan.arm_to` where the kit's own arm check
refuses the plain pose, flames from `midterminal_moves.flames`. Every prop, drop and match is in metres and moves
by plain physics. `practice.py` here: `axe`, `pour`, `match` (clips), `still WHICH T OUT` (one frame).

**Clips (sent to Sam 17 Dec, grey practice: no film checks, no critique):** `axe-practice.mp4` (11 s),
`pour-practice.mp4` (7 s), `match-practice.mp4` (7 s). Every frame passed the kit's figure check (268 + 168 + 168).

**Camera:** straight on at the desk, a little to his left; Trump stands 16 cm behind the desk's back edge (the desk
chair pushed back). Eyes on screen right (the aide) the whole time; his head turned a little that way.

## What was learnt (for the build chat)
1. **The desk hides him in two ways.** He is drawn twice per frame, once with the prop and his arms on it and once
   with his arms hanging and no prop. Where the two differ is the arms and the prop: the desk's front and ends hide
   those; the whole desk hides the rest of him. Without this his hands on the desk top vanished under it.
2. **The axe by numbers.** Strike: of every haft angle, the one that keeps both hands furthest inside their reach
   with the edge on the bill (140 degrees, hands at 85% of the arm). Raise: up past his right shoulder (straight up
   the middle, a hand covered his face for half a second); top: hands over his head, axe cocked back to his right,
   each raise 4 cm lower (he tires). Swing: the haft turns and the hands' middle moves straight, bowed past his right
   cheek, falling faster and faster; the blade is clipped at the desk top in 3D (it stops ON the wood), a little
   bounce on the haft, the screen jolts, a gash stays where it bit, the bill splits in two and its halves part.
   Throw: one hand, down to the floor past the desk's end on a falling arc; it lands flat and skids.
3. **Reach is checked, not hoped.** First try: the strike point 70 cm in front of him, past his 64 cm arm; the far
   hand floated by his shoulder. Now every hold is tested (a hand between 62% and 95% of the arm) and an in-between
   that fails is moved (never turned) to the nearest hold that passes.
4. **The pour.** A 1.5 litre blue jug in one hand (named: crossing his middle it swapped hands). Kerosene runs once
   tipped past 100 degrees: drops leave the mouth at 0.55 m/s plus the hand's own speed and fall at 9.8 m/s2 onto
   the top; each drop that lands spreads into a disk (about 6 cm across over 1.6 s); the patch is dark wood on the
   desk and grey on the bill. Tipped back, the tail of the stream still falls.
5. **The match.** A kitchen matchbox (110 x 65 mm: a pocket box is 10 pixels on a phone) and a kitchen match held by
   its end (held in the middle the head hid inside his fist). Struck along the box's side: a flare, a few sparks,
   then a small steady flame; held up; dropped, it falls (0.26 s) still alight and lands on the wet patch. The fire
   runs out from where it landed at 0.7 m/s across the wet patch only, each 6 cm cell growing to its height in
   about half a second; a faint warm flicker over the room.
6. **Traps in shared code (said, not fixed: other chats own these files).** (a) `sets.py` draws with `body.py`'s
   picture scale, not `burnham`'s: a script setting only `burnham.SS = 1` (as `midterminal_moves.sheet` and `reel`
   do) draws the room's furniture and people at twice the size, off the frame; set `body.SS` too. (b) Facing dead
   square, the kit mirrors his sides in the drawing but `held3d`'s aim does not: a hand reached the wrong way; face
   a hair off square (here 2 degrees). (c) A prop nearer us than his shoulders ('wrap') gets only its hand drawn,
   never the arm: the arm is drawn by the prop first here (`hold_sides`).

## Not done, said plainly
- No aide in these clips, and no paper bullet holes (the film's own shots).
- The axe's head reads best from the swing's three-quarter angle; seen from straight on at the very top it is thin.
- The fire covers only where the kerosene landed (the middle of the desk); "the whole desk on fire" needs a wider
  pour or the fire spreading on to dry wood, a choice for the film.
