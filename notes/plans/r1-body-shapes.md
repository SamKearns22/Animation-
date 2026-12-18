# R1 body shapes: the visual plan (17 Dec, session_01J1JB7XWKTYM7UkNqmiFtWR)

Sam, 17 Dec: "Create a visual plan for 2 in a separate chat." A plan only: nothing goes into the kit until Sam's Y.

## What Sam sees
The sheet, four phone pages (notes/proposals/body-shapes/sheet/): p1 men, p2 women (each beside today's one build,
in grey), p3 a heavy man and a pear woman front, turned, side and seated, p4 tall and short. Drawn by today's kit with
each shape's description patched in at run time (notes/proposals/body-shapes/trial/: `R1_OUT=DIR python3
notes/proposals/body-shapes/trial/sheet.py`); source/ is untouched.

The twelve: men Slim, Average, Athletic, Stocky, Heavy, Older; women Slim, Hourglass (today's woman, 'female'),
Straight (Kemi's, 'straight'), Pear, Full, Heavy. Tall and short are not shapes: height is already its own setting,
so any shape can be any height (p4). Old 'man', 'woman', 'stout' map to Average, Hourglass-near and Heavy.

## What the trial showed (looked at phone size and full size, 17 Dec)
- Front: all twelve read apart at phone size once the arms hang clear of the body's widest point. With today's arm
  hang (fixed, set by name for two women's builds only) the arms covered waist, hips and belly and the shapes looked
  alike. The arm hang worked out from the description fixed that in the trial (trial/shapes.py `standing`).
- Turned: the heavy man holds; the pear woman's hips are lost (the turned outline scales the house outline, it does
  not know her hip depth).
- Side: a depth table per shape works, but the near arm hangs over the belly; the pear's seat barely shows.
- Seated: the seated torso and legs ignore the shape (the heavy man sits at average width; legs thin). The 3D
  seated body's weight number (patched 0.95) did not visibly thicken the legs in our style: unchecked further.
- Men's legs never follow a shape (only women's thighs take a width); the heavy man's jacket is a flat wide box.

## Plan: one body description, every view drawn from it
Each shape is ONE short description in one place: shoulder width; front half-widths at 4-6 heights; side depths
(chest, waist, belly, upper back, small of back, seat); arm and leg thickness; the seated 3D body's weight and muscle.
Every view, the arm hang, the legs, the seated body and the clothes read from it; no view code picks by a build's name
(today a build is hand-set in about eight places: views_c._built_outline, TURNED_SIDE/BUST, WOMAN_LEGS, WOMAN_LEG,
standing's arm hang, sitting_b's knees, seat_hem, solid_seat.build). Finished films keep their bookmark.

Steps, each shown to Sam before the next (process work, its own Y each; two rounds without gain = stop, rule 87):
1. Learn (about 2.5%): the three faults above, each practised on the trial before the kit: the turned and side
   outline from width AND depth (each height an oval, turned), the near arm clear of belly/bust/hips side on; men's
   legs from leg thickness; the seated torso from the front widths and whether the 3D body's weight reads in our
   style (if not: thighs from the description's leg width instead). Sheet again: all twelve in five views + seated.
2. One description in the kit (about 3%): the eight hand-set places read it; old build names map to it.
3. Clothes over the shape (about 1.5%): the jacket falls from the widest point (a heavy man's jacket curves under the
   belly, a pear's flares at the hip), suit, jumper, dress, blouse.
4. Checks and crowds (about 1.5%): the size check in every view (below); a person described heavy, thin or muscled
   must name a shape; crowds draw from the twelve.
Total about 8.5-10% of a week, once, over about four chats (helpers: A 11.5%, B 9.5%; Kemi's one build alone took
three chats and eight versions). R7 overran five times its estimate, so each step is priced again before it starts.

Tests it adds: kittest one_body_description (no view branches on a build name; each of the twelve drawn front,
turned both ways, side, back and seated with no fault); the size check, castsheet.build_faults extended to measure
each shape's width and depth against its description in every view, counted only after it catches the saved faults
(Jason's lost bulk, Kemi on May's shape, the belly lines); the blind judge names each shape at phone size in at least
4 of 5 views; finished_films_keep_their_bookmark unchanged.

Gate (Statement One and Right first time):
- S1 Statement One: quality first (every view, seated, clothed, no shape note from Sam); kept cheap by reusing today's draw path and the trial already built, learning on the trial before touching the kit, and one description instead of twelve hand builds (each was 3.3-5% of a film's week).
- 1 proven methods: front widths are proven (five builds today, trial p1-p2); turned, side, seated and men's legs are NOT proven, so step 1 practises them first and says so plainly if one cannot be done.
- 2 the tools hold the limits: the fix goes into the drawing tools themselves: every view, the arm hang, legs, seat and clothes read the one description, so a shape cannot be drawn one way front and another turned; checks are only the backstop.
- 3 look as a viewer while building: each step ends with the twelve at phone size (as p1-p3 were checked today), then full size where arm meets body and jacket meets trousers.
- 4 views the drawing can carry: front, three-quarter both ways, side, back and seated, the five views the kit already draws; no new angle.
- 5 physical things behave physically: the arm hangs around the body's widest point (built into the standing pose from the description), clothes fall from the widest point, a heavy body sits wider on the seat.
- 6 a note given twice: yes (a woman on a man's body twice; a muscled man losing bulk; Kemi's shape): each fix went into one person's table or one view by name, not a shared tool; one description fixes the cause.
- 7 choices are not mistakes: which twelve shapes, and how heavy or slim each reads, are Sam's choices, asked as questions; only a shape that does not come out as described changes a tool.

## On hold for the arms (Sam, 17 Dec)
R1 continues only after the whole-arm analysis and armpit fix (chat session_01J1JB7YMYQJD8aCv4NPy8kN) are done and Sam is happy with the arms.

## Proposal route (17 Dec)
Helpers A and B ran fresh; the blind judge picked helper B's version: shapes taken from the 3D sitting body, tested on
a sheet first (notes/proposals/body-shapes.md verdict; Critiqued: 8 found, 5 fixed, 3 named). Option 2 was hand-written
tables. This chat's trial is the hand-table route and already reads front on; the 3D body is unproven standing in our
style (Sam on the whole 3D person: "The 3D looks much worse"). So Sam is asked: test both on the learn sheet and keep
the one the blind judge reads better (my pick), or either alone, or back to reserves.

## Redrawn with the new arms (17 Dec, session_01GznaAVCHXB1sacCytrVCiE, Opus high)
R22 done, so R1 reopened (Sam: "Open the body shapes reserve job"). The trial redrawn by today's kit: every shape now
wears the R22 arm ('arm_r22' on, checked for all twelve and today's two). Pages: notes/proposals/body-shapes/sheet-new-arms/
p1-p4 (the 17 Dec first sheet kept in sheet/). Looked at phone size (all four pages) and full size (shoulders and arms
of athletic, heavy, stocky, heavy woman, pear).
- Fixed on the sheet (trial only): the athletic's muscle swell (people 'arms N muscle' = arm_bulge 0.28) was tuned on
  the old thin arm and doubled up on the R22 arm (balloon biceps, club forearms). Trial sets 0.14 on the R22 arm
  (shapes.MUSCLE_R22). For step 2: the kit's swell must be re-set for the R22 arm (Jason-style 'muscle' in new films).
- Left for step 1 (named on p3): the heavy man front on, shoulders and splayed arms make a stiff box (the square box
  shoulders R22 left to this job); tiny jacket-line stubs at his waist where the arm meets the body (full size only).
- Asked Sam again: Q1 twelve as drawn Y/N; Q2 route (1 test both, my pick; 2 3D body; 3 written tables; 4 reserves);
  Q3 height stays its own setting Y/N.
- Sam, 17 Dec: "1. Y but I would call 'Athletic' something like 'Jacked' as he is really very bulky. 2. I thought you
  already did build them. 3. Y. 4. The male should have a more reasonable athletic body and the female should have an
  athletic and jacked body too." Done on the sheet (same chat): the old Athletic man renamed Jacked (id m_athletic);
  new m_fit (Athletic man: V taper, arms 31, no swell), w_fit (Athletic woman: shoulders 142, narrow waist), w_jacked
  (Jacked woman: shoulders 164, arms 34 muscle, swell 0.14). Now 15 shapes: men 7, women 8. Pages redrawn
  (sheet-new-arms/ p1-p4; p4's man is now the Athletic m_fit). Looked at phone size and full size (joins clean).
- Q2 answered plainly: the shapes exist only on the practice sheet (the kit patched while it draws); films cannot
  use them yet. Route: my pick 1 (Sam asked me to choose for him). Asked: Y/N go ahead with the build, step by step
  (about 8.5-10% of a week over about four chats; step 1 learn first, about 2.5%).
- Sam, 17 Dec (after a 5 h gap): "Y" to building the shapes into the kit, step by step (route 1). Step 1 (learn,
  about 2.5%) opened as a fresh chat, Opus high, from this handover.

## Step 1 learn (17 Dec, session_01GznaAVCHXB1sacCytrVCiE chat 3, Opus high; trial only, source/ untouched)
Code: notes/proposals/body-shapes/trial/learn.py (patched in while drawing), learn_sheet.py, draw.py (the sheet's
helpers, split from sheet.py). Sheet: notes/proposals/body-shapes/learn/s1-s5 (all 15: front, turned, side, turned
away, back, seated), seat-test-1/2 (route test), seat-key.txt. Looked at phone size (s1-s5) and full size (arm/body
joins: heavy man, stocky man, pear, jacked woman; front, turned, seated).
- Arms go round the body (any pose): each arm tested along its length against the body's oval at that height (front
  half width, front depth, back depth from the description; may rest into it 0.55 of its half width, as the house
  man's does). Hanging: the whole arm swings out from the shoulder until it rests on the body. Placed hand (seated):
  the elbow swings round the shoulder-hand line; if the belly covers the hand, it slides along the thigh to the knee.
  The heavy man's stiff box and splay are gone (arms rest on the belly); this replaces the first sheet's fixed splay.
- Side on: the heavy man's belly now shows ahead of the arm: the man's side template has a round belly (deepest at
  350, the hem tucked under, 0.9) and the heavy description's belly 1.56 -> 1.8, waist 1.42 -> 1.5 (a look choice: Sam
  may say less).
- Turned: each edge from the oval's reach at 45 degrees (width AND depth) over the house body's. Measured: it was
  already close to the front-width scaling (pear hips 1.48 of the waist turned); the "lost hips" were the arms over
  them and thin thighs, both fixed above.
- Men's legs: hip joints and feet move out so the thigh's outer edge sits under the hem as the house man's does (0.81
  of the hem's half width); thickness from 'legs' (heavy 28 units out, stocky 22, others 0-9).
- Seated (route 1): T = the solid seated body's legs thickened about their bones by 'legs', hips and seat by the
  description; M = the 3D body's own weight and muscle numbers. Measured: the 3D weight moves the thighs about 10%
  from thinnest to heaviest (the shapes need 30-45%). Blind judge (fresh, unlabelled, seat-test pages): T 3 (heavy
  man, pear, heavy woman), M 1 (jacked man: its muscle number reads), same 2 (slim man, slim woman). Kept: T, with
  the 3D muscle number tried on the jacked shapes in step 2.
- Muscle swell on the R22 arm: 0.14 (shapes.MUSCLE_R22) holds on jacked man and woman at full size; step 2 sets the
  kit's 'arms N muscle' to it for new films.
- Not fixed, named: seated front, the heavy man's arms still lie over his belly's sides (reads heavy; the jacket shows
  past them below); seated front, the pear's narrow waist shows the chair back through the gap by the arm (true to
  life, reads as a dark fleck at full size); a small bump on the far shoulder's top, turned (heavy man, jacked woman:
  the kit's own, there before this step).
- Step 2 price: about 3.5% of a week (one description read by the eight hand-set places, the arm and leg tools above
  moved into the kit behind the new-film switch, old build names mapped, finished films' bookmark kept; the arm tool
  touches every pose, so a bit over the 3% planned). Step 1 itself: about the 2.5% planned.
- Sam, 18 Dec: "Y" to step 2. Opened as a fresh chat (Opus high) from this handover.

## Step 2 build (18 Dec, session_01GznaAVZxzyzyfEdjSgj7gV chat 4, Opus high; in the kit, new films only)
- ONE description per shape: source/bodyshape.py SHAPES (the fifteen, plus the five older builds man, woman, female,
  straight, stout word for word). Read by: body.FIGS/FIG_HEM/WOMEN_FIGS and seat_hem; views_c's side outline
  (side_points) and turned outline (old builds: TURNED_* tables now made from the descriptions; new shapes:
  turned_oval, width and depth); views.WOMAN_LEGS (every description with a woman's legs); standing's arm hang
  (the description's arm_hang); sitting_b's knees (through WOMAN_LEGS); solid_seat.build and rest (route T:
  seat_scale/seat_rest; the jacked shapes' own 3D muscle). The old comments by name: notes/archive/body-figs.md.
- Moved in from learn.py: arms round the body in any pose (clear_arms; a placed hand keeps its place, a hand on the
  body is the pose's, only a seated hand on the thigh slides to the knee), men's legs out to the hem (legs_out),
  turned oval, seated table. Run from views_d.person (fit_pose) only for a person with the switch 'body_r1'.
- Switch: people.NEW_FILM_KEYS + 'body_r1'; BEFORE_BODY_R1 = every film cast before (all 13). 'arms N muscle' on the
  R22 arm: 0.14 (new films). Body line: `build slim|average|athletic|jacked|stocky|heavy|older` (man),
  `slim|hourglass|straight|athletic|jacked|pear|full|heavy` (woman); the shape gives shoulders, arms, legs unless
  the line says them. In a new film 'female' is drawn as the Hourglass and 'straight' as the Straight (bodyshape.MAPPED).
- Fixed on the way: model_body cached the seated 3D body by build only, so every woman sat on the first one's body
  (step 1's seated pictures: jagged jacket hems and chair "flaps" by the pear and heavy woman); now keyed by the
  shape's seat too. Kit sheet: the seated pear and heavy woman read a little slimmer at the hips than step 1's.
- Proven: pixel lock of 196 drawings of nine finished films (6 views + seated) identical before and after;
  kittest one_body_description; sheet notes/proposals/body-shapes/kit/k1-k5 (kit_sheet.py, nothing patched),
  close-1/2 (arm meets body, full size), muscle.jpg (jacked seated: the 3D muscle number barely shows; kept on).
- Still named, not fixed: heavy man's seated arms over his belly sides; the chair showing by the pear's seated waist;
  far shoulder bump turned (the kit's own). Crowds and the size check are step 4; clothes over the shape step 3.
- Sam, 18 Dec: "Y" to step 3. Opened as a fresh chat (Opus high) from this handover.
