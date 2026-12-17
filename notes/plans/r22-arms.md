# R22 arms: what was learned, and the plan (17 Dec, session_01GznaARbA5H3z63tPwGhoef)

Sam, 17 Dec: start "with better learning and planning". This chat learned and measured. Nothing went into the kit.
Sheet sent to Sam: notes/proposals/r22/sheet/arm-today-vs-real.jpg (draw_sheet.py). It shows our man, woman and heavy
man (sleeves painted red, body blue) beside the measured 3D human (MakeHuman, CC0) at the same shoulder width, in five
views.

## Sources (learning, step 1)
- The measured 3D body (MakeHuman: built from body-measurement statistics) with its arms hanging. Man, woman, heavy man
  and heavy woman, from the front, turned, side on, turned away and the back (notes/proposals/r22/measured/,
  mh_views.py). Cross-checked against published adult averages: shoulders across the deltoids 48 cm for the man and
  42 cm for the woman (published averages are about 49-50 and 42-43). The jagged edge where the arm meets the body at
  the top comes from how the 3D model labels the arm, not from the body.
- Professional flat-style turnaround sheets (four stock vector sheets, looked at only and not kept, because they
  carry watermarks): a jacket, a shirt with a tank top, a T-shirt and a long-sleeved top, each seen from five sides.
- Not found: clothed photos. Wikimedia still refuses (429, the known fault). The next step tries the web page reader
  (known fix 2) before asking Sam for phone photos.

## Measurements (step 2; notes/proposals/r22/measure.py, measures.json)
Each number is a share of the outer shoulder width seen from the front (SW).

| What | Real body | Ours today |
|---|---|---|
| Side on: the arm's top (shoulder muscle) | 0.28 SW wide, its widest part, about 1.6 x the elbow; covers most of the body's depth at the shoulder | not drawn: the top half of the arm fades into the body's colour (limbs.ARMPIT fade 0.35-0.5, the join's zone); the arm appears from halfway down the upper arm |
| Front: the shoulder | the arm's round top IS the shoulder; one curve from the neck over the shoulder into the arm's outer edge | a square corner on a box body (the heavy man is a plain rectangle); the arm is a strip down its side |
| Front: upper arm mid | 0.17-0.18 | 0.12-0.14 (its top faded into the body) |
| Elbow | 0.16-0.17 | man 0.16, woman 0.15, heavy 0.17: about right |
| Forearm (upper third) | 0.16-0.17: as wide as the elbow, then narrows in its lower half | man 0.14, woman 0.13: 15-25% thin; ours narrows steadily all the way from the shoulder |
| Wrist | 0.09-0.11 | right (the circle hand) |
| Armpit (front: where a gap opens between arm and body, below the shoulder joint) | man 0.32, woman 0.35, heavy 0.44 (the arm rests on the body) | man 0.58 (stuck to the body down to the elbow), woman 0.45 |
| Arm length (forearm against upper arm) | about 0.8 (published averages) | 0.81: right, kept |

What the flat-style sheets agree on: side on, the arm is drawn whole from the top of the shoulder and is widest there.
Front on, the shoulder's outline runs straight on into the arm's outer edge, and the inner edge meets the body at the
armpit. With sleeves the same colour as the body, one inner line runs from the armpit down. There is no seam over the
top (this is Sam's "one flowing body"). Sleeves are as wide as a real arm or wider (clothes hang loose), and a jacket
sleeve stays almost the same width down to the cuff.

Why chats 1-2 failed: they moved where the arm's line starts over a body that has no shoulder. The arm's top half is
painted out on purpose (the fade). So the real fault is the arm's SHAPE: no shoulder cap, a thin top, a thin forearm,
and side on no top at all.

## Plan: one whole arm, from the top of the shoulder to the wrist, sized from the measured body
- The arm is drawn whole in every view, in the sleeve's colour, from the top of the shoulder down; the fade is gone.
  Its round top makes the shoulder's corner: the body's outline runs from the neck over that round top into the arm's
  outer edge as one line. Its inner edge meets the body at the armpit (front: man 0.32, woman 0.35, heavy 0.44 SW
  below the joint). There is never a line across the arm's top.
- Widths per view from the table: side on and turned, the top is about 1.6 x the elbow. The forearm stays as wide as
  the elbow for its top half. Clothes add their looseness: shirt or polo about +10%, jacket or hoodie about +20%
  (garment-pattern ease; checked on clothed photos before the build). A jacket sleeve stays nearly even to the cuff.
- Side on: the arm covers most of the body's depth at the shoulder; the body shows in front of it and behind it.
- Heavy builds: the arm rests on the body's side and hangs from the body's width, not from a name (arm analysis point
  4, shared with R1).
- Kept: arm length, the circle hands (Sam, 17 Dec: "Keep our circle hands though, that's part of the art style"), the back view's build (already a separate arm), every finished film's drawing (the people
  switch: new films only). Chats 1-2's armpit-line code (ARMHOLE, its kittest) is removed in the build.
- Steps, each shown to Sam before the next: (a) a trial sheet of the planned look (code outside the kit, as R1's trial
  did): three builds, five views, seated, clothed (suit, polo, hoodie, dress), at phone size and close up, beside
  today's. About 2% of a week. (b) Build into the kit behind the new-film switch, about 3%. (c) The kittest from the
  measured targets: arm widths per view within 10% of the table, the arm present from the shoulder's top side on, the
  armpit height, no line over the top. About 1%. Total about 6%, process work.

Gate (Statement One and Right first time):
- S1 Statement One: quality first (Sam's proportions note, every angle); kept cheap by reusing the measured 3D body and the measuring scripts from this chat, and by showing a trial sheet before any build, helpers or judge.
- 1 proven methods: real proportions come from the measured 3D body (proven on hands and arms in GTA, arm3d_film) and the house's own arm drawing (limbs); the whole arm drawn side on is NOT proven in the house look, so step (a) practises it on the trial sheet first and says plainly if it cannot be done.
- 2 tools hold the limits: the widths and the armpit height go into the arm drawing itself (limbs and views read one table per build and view), so no person can be drawn with a thin or missing arm top; the kittest is only the backstop.
- 3 look as a viewer: the trial sheet is looked at phone size and full size where the arm meets the shoulder, for every build and view, before Sam sees it.
- 4 views the drawing can carry: the five views and seated, which the kit already draws; no new angle.
- 5 physical: the arm hangs from the shoulder under its own weight and rests against the body's side on heavy builds (hang set from the body's width).
- 6 note given twice: yes (the armpit note, then "a failure ... proportions on every angle"): the first two fixes moved a line over the body, never the arm's shape, and were shown only after building; this plan fixes the shape from measurements and shows Sam a picture first.
- 7 choices not mistakes: the proportions are a mistake (what Sam described did not come out right), so the tool changes; how stylised the arm looks (rounder or plainer) is Sam's choice on the trial sheet.
