# Bare seated male lower body: a kit job (Sam, 2 Dec 2026)

Sam's words: "draw the actual body part, draw it without clothes, just draw a model male lower body part sat down
that you can use for any conceivable male character that we can rely on, and that we can just attach at will, and
then we can put it onto that character and paint it the colours of its clothes."

Kind: a pose kit job (process work: costed on its own line, not against any film). Opus, high effort.
Read: CLAUDE.md; guides/job-packs.md "A pose kit job"; guides/pose-kits.md; source/solid_seat.py MAP; this file.

## Where it stands (what DWP'd chat 2 found)
The solid sitting body (source/solid_seat.py: the MakeHuman body posed on the sitting kit's joints) has only ever been
judged under a jacket and a chair back (Tony, Huw: their bottoms are hidden from the side and behind). Drawn bare,
with no clothes, from five sides (review/dwpd/bare-seated-now.jpg, Huw's build, made by /tmp code: solid_seat.pose
with cloth=False, mode 'legs', yaws 0/35/90/145/180) it fails:
- the waist top is a torn, jagged edge;
- the bottom is a flat shelf, not two round buttocks resting on the seat (side and back views);
- in three-quarter the thighs splay apart and look bent downwards; in the side view the thigh arches;
- the far leg goes dark in the turned views (a shade, reads as a different leg).
DWP'd's screen (source/dwp_screen.py, SEAT_SP = Huw's spec, cut_top) needs this: it wears a tucked shirt and no
jacket, so its bottom shows.

## The job
1. Reference: photos of a seated man in tight clothes (or a figure-drawing reference) from front, three-quarter,
   side, back three-quarter, back; seat at knee height, thighs level. Rules on finding photos: the Plan start card.
2. Build ONE bare seated male lower body (waist to feet) that any male character attaches to: a clean rounded waist
   top, two round buttocks resting on the seat, thighs level and together, knees, calves, feet; one outline; one tone
   per leg (no far-leg shade unless the legs are crossed). Recolour by the character's trouser and shoe colours.
   Prefer fixing solid_seat (the pose, the seat press, the waist) over a new tool; posted films must render the same.
3. A measured check that would have caught the five-sides picture above (torn top, flat shelf bottom, splayed
   thighs), and a kittest.
4. Sheet for Sam: bare, five sides, at phone size and close up; then the same in DWP'd's trousers under the screen.
Look as a viewer at full size at every meeting point before sending (CLAUDE.md, Seeing like Sam).
