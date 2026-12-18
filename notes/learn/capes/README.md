# Capes and a hooded cloak that hang and swing with weight (Dumbsday practice chat, 18 Dec)

**Passed by Sam: 18 Dec (Y).** Sam's Y (Q7 option 1): practise capes and a cloak as grey clips before any film drawing. Clip:
`capes-practice.mp4` (9 s, front on): a grey man with a red cape walks in three steps and stops; a grey man in a
green hooded cloak floats, bobs, rises 0.35 m and stops; from 5.2 s a gust from the left that dies away.
Stills: `still-stopped.png` (4.2 s, the cape swinging on after the stop), `still-gust.png` (6.3 s).

## The method (tool: source/cloth.py; the clip: source/cloth_practice.py)
Cloth worked out in numbers first, then drawn (rule 102). A grid of weighted points joined by threads, pinned to
the body; gravity, the air (each patch pushed by the wind it meets, relative to its own speed), the cloth's own give
measured against the BODY; every point and thread kept out of the body's solids (head ball, neck, torso, arms,
legs). Drawn through the kit's own view, the part behind the body before the person, the rest after.

## What went wrong on the way (each now inside the tool, not the picture)
1. A flat cut hung as a stiff cone. Fix: the cut is wider than the shoulders and gathered, so it folds by itself.
2. Pins inside the body made the cloth fight it (13% stretch). Fix: pins put on the body's surface (on_body).
3. Threads that pushed apart as hard as they pulled held the cape open. Fix: cloth resists stretching, gives when
   squeezed (SQUEEZE), plus tethers so a heavy cape never stretches like rubber.
4. Stair-stepped edges. Fix: the cloth painted once, each patch cut exactly along its turn-over line and the
   behind/in-front split; edges and folds traced as smooth lines.
5. The cape weighed a fourteenth of its real weight (area summed one strip wide), so a breeze blew it like tissue.
6. Damping against the ground acted like a headwind on a walking man. Fix: measured against the body.
7. A heel slipping between two hem points stretched the thread across it. Fix: threads kept out of the body too.
8. The walk itself: 1.25 m/s at 1.9 steps a second made 0.66 m steps; the kit's legs dropped the hips 11 cm a step
   and threw the cape over his shoulders. Fixed in the clip (0.42 m steps).

## Found in the shared kit (FIXED 18 Dec, front-walk tool job: notes/learn/front-walk/README.md)
- `moves.front_walk` / `gait`: the hips drop about 4 cm in one instant at each heel strike (51 units of bob at a
  0.5 m step, 37 at 0.42 m). A hitch in every kit walk.
- `views.knee_of`: the knee flips its bend mid-stride, jumping 14 cm in a 240th of a second (invisible front on).
  The cloth uses its own always-forward knee (cloth._knee).

## What it cannot do yet (Statement Two)
The cloth does not collide with itself; a hand gripping the cloth is not built; cloth turns with the body in the
kit's five drawn views. Thor-style clasps at the front of the chest are not drawn (the cape is pinned at the
shoulder tops).
