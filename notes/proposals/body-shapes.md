# Proposal: Every person in the films is drawn on one of a few body shapes

Status: open

## Problem
Every person in our films is drawn on one of only a few body shapes. Sam (23 Nov, Open Wounds): "I do think we
need multiple body shapes in our kit, maybe 6 for male and female." Today, when a film needs a heavy man, a thin
woman, a muscled man or a pear-shaped woman, the shape is either missing (the person gets the house body, a box) or
it is made by hand for that one person, view by view, and has come back to Sam as a note more than once (a woman on
a man's body, twice; a muscled man who lost his bulk; a belly drawn with stray lines; Kemi on the wrong woman's
shape). A shape must read at phone size and full size in every view (front, three-quarter, side, back, and seated),
in that person's own clothes, without Sam having to point it out.

## Facts
- Sam's words: notes/ledger/sam/cc5escrh.md (23 Nov 22:00, above). Earlier notes about bodies: kypxcgfy.md
  (20 Nov, GTA: "The cast sheet you have provided has broken many of our rules on body shape and proportions");
  tecuvrex.md (23 Nov, GTA: "Jason has lost a lot of his bulk ... he's a muscled guy"); Open Wounds note 5 (23 Nov,
  "I'm not sure we have female bodies?") and note 7 (24 Nov, "Kemi Badenoch just does not have that body. Looks good
  for May though!"); Patriots 5 (27 Nov, "strange vertical lines in the belly area"). Job list entry:
  notes/next-jobs.md "R1"; an earlier list to Sam (notes/ledger/sam/azbkjzh6.md, "6. Different body shapes, about six men and six
  women. It would improve every film, but it's the biggest job and depends on the seated body. Medium-high, later.").
- Builds the kit has now (source/body.py FIGS, ~line 626): the house body (no build: every film before 20 Nov),
  'man' (GTA's Jason, 20 Nov: broad chest, waist 0.78 of the shoulders), 'woman' (GTA's Lucia: waist 0.67, hips 0.85),
  'female' (Open Wounds' May, 23 Nov: from sewing-pattern size charts, hips as wide as the shoulders, waist 0.70 at
  225), 'straight' (Kemi, 24 Nov: measured from Sam's three photos of her, notes/learn/kemi-build/measures.json),
  'stout' (Patriots 5, 27 Nov: a belly). Each is a list of half-widths at 4-6 heights as a share of the shoulders.
  Other body settings a cast line can give: height, shoulders, arms N (thickness, 'muscle'), legs K, neck K, hem N
  (jacket length), jacket N (short jacket), head size (source/people.py ~683; BODY_KEYS ~288). A person marked
  `woman` with no build gets 'female' (people.py SEXED ~286).
- A build is not one table: each one is also hand-set in other views and parts, by name. The side view has a
  separate hand-drawn outline per build (source/views_c.py _built_outline ~490-530); the three-quarter view borrows
  part of the side's depth with per-build numbers (views_c.py TURNED_SIDE, TURNED_BUST ~623-632); legs, stance, shoes
  and seated knees have a women's set used only by 'female' and 'straight' (views.py WOMAN_LEGS ~311, WOMAN_LEG,
  WOMAN_SHOE; views_b.py ~86, 434, 457, 496; sitting_b.py ~280-318); the jacket's seat for a short jacket
  (body.py seat_hem, trouser_seat ~660); the house body draws man and woman legs alike. Each new build so far took
  several chats and blind-judge rounds (Kemi's 'straight': Open Wounds chats 6, 7, 9; drawings
  notes/learn/kemi-build/judge/outlines-v3..v8.jpg, eight versions). Cost per build: unchecked (ledger
  notes/ledger/brexit-is-done.md has the chats; the women's-body proposal estimated 3.3-5% of a week for one build
  with its clothes).
- The seated lower body (waist to feet) is drawn differently, from a 3D body: source/solid_seat.py builds a
  MakeHuman body from six build numbers (gender, age, muscle, weight, height, proportions; build() ~88: today only
  woman/man and an age band set them, muscle 0.5, weight 0.55/0.5). R7 finished 5 Dec (notes/r7.md "Chat 17"):
  new films' seated trousers use solid_seat._knee_cloth, checked by knee_faults and kittest knee_one_shape. Whether
  MakeHuman's weight/muscle numbers give a usable heavy or thin seated body in our style: unchecked.
- Clothes: one suit cut for everyone (body.py ~586-600 front, views.torso_view turned), plus jumper, dress, blouse,
  vest/tank, skirt, open collar, a woman's neckline (body.py ~775), short jacket. Whether each outfit follows each
  build in every view: unchecked; the women's-body proposal found the clothes (a man's lapels, a centre strip) mattered
  more than the outline at phone size (notes/learn/womans-build/learn.md "What matters").
- Checks today: castsheet.build_faults (~389) measures each person's torso in four views (front, three, three_back,
  back: SHAPE_VIEWS ~347) and fails a woman whose hip-to-waist reads as a man's (or the reverse), or a woman whose
  build was never measured from her own photos; a blind helper judge (notes/learn/kemi-build/judge.py) calls headless
  outlines man or woman at phone size. Nothing checks heavy/thin/muscled, nor that a person's build matches their
  photos or description for men; nothing checks the side or seated views for build.
- Cast files using a build (story/*-people.txt, 11 files): GTA (Jason 'man', Lucia 'woman'), DWP'd (one 'woman'),
  Huangderful (seven 'woman', one 'stout'), Open Wounds (Kemi 'straight'; May via `woman`). Everyone else: house body.
  Crowds (people.crowd_person ~249-280) pick woman or man; build variety in crowds: unchecked.
- Standing rules that bite: every fix goes in the shared kit for all films; finished films must draw exactly as they
  were (kittest finished_films_keep_their_bookmark); no rule without a check that has caught a saved example; Sam's
  approved shots never change; quality is never cut to fit the 15%-of-a-week budget (CLAUDE.md Statement One); say
  plainly what cannot be done yet and what must be learned first (Statement Two); no searching for photos of a real
  person's body without Sam's say (womans-build.md Problem: Sam did not want to google a politician's body), though
  he sent his own photos of Kemi.
- Next film: not named (notes/next-jobs.md "Where things stand"). R6 (half-turn heads) is the next job after this.

## Record
notes/next-jobs.md
notes/proposals/womans-build.md
notes/learn/womans-build/
notes/learn/kemi-build/
notes/r7.md
notes/ledger/sam/
notes/ledger/brexit-is-done.md
notes/brexit-is-done.md
source/body.py
source/views.py
source/views_b.py
source/views_c.py
source/sitting_b.py
source/solid_seat.py
source/people.py
source/people_parts.py
source/castsheet.py
story/
guides/film-quality-rules.md
guides/kit-catalogue.md

## Verdict (the judge, word for word)
<!-- verdict-hash: 22d16f655f71261c -->
Who wrote which (hidden from the judge): V1 = helper A, V2 = chat, V3 = helper B. Picked: V3 (helper B). Critiqued: 8 found, 5 fixed, 3 named.

## Leak
yes: the Facts lay out the root cause (each build hand-set by name in several views and parts) and point at the 3D body's unused weight and muscle numbers, so all three versions reach the same one-body-source answer; the Facts also quote the old job line "about six men and six women ... built view by view", which is a method. One fact is wrong in the problem file: the two GTA sources are swapped (tecuvrex.md is the 20 Nov cast-sheet note; kypxcgfy.md is the 23 Nov "lost his bulk" note). V3 caught this.
## Scores
| version | quality | notes | cost | risk | undo | total |
|---|---|---|---|---|---|---|
| V1 | 4 | 4 | 4 | 4 | 4 | 20 |
| V2 | 3 | 3 | 3 | 2 | 3 | 14 |
| V3 | 4 | 5 | 4 | 4 | 4 | 21 |
## Sam test
Q1: Yes. An expert fixes the one place a body's shape comes from, not twelve hand copies, and measures before building; the added step of proving the checker on Sam's saved notes first is what an expert would insist on.
Q2: Rests on the whole record (nine body notes across three films, Kemi's 16 judged sheets, R7's 32.79% against 6%, the women's-build finding that clothes matter most), and the learn sheet tests all twelve target shapes in every view, standing, walking and seated, clothed.
Q3: Root cause shown in the code (no side or turned outline for 'man'; 'woman' and 'stout' on men's legs; silent fallback to the box). Enforced by kit tests (no new branch on a build name; every view draws the described shape) and a cast check proven on saved cases, not by a chat choosing to read a rule.
Q4: Five approaches weighed (twelve hand builds, one 3D-body source, one hand-measured table, per-film builds, learn first); the 3D source is chosen only if the sheet proves it, else the hand-measured table.
Q5: The yes now is only to the learn sheet, which changes nothing. Each later change has its own yes and is undone alone; finished films are locked by the bookmark test. Risk named: body work has overrun five-fold before, and the seated body is being changed in a parallel chat now.
Q6: Facts checked against the ledger and code (sources named); per-build past cost, all estimates, and whether the 3D body reads flat are marked unchecked.
Q7: Sized to every view, seated, clothes and checks; no outline-only cheap version. Cost stated honestly (about 10-12% of a week once, process work).
Q8: The learn sheet is a measurement, not a trial; each change is made properly and reviewed when Sam declares the next film complete.
## Pick
V3
## Why
V3 and V1 propose the same sound thing (one body description every view reads, learn first, clothes from it, a check). V3 wins on facts (it caught the problem file's swapped sources; its code claims all check out: 'man' has no side or turned outline, 'woman' and 'stout' use men's legs, 'woman' hips 0.80, 16 Kemi sheets, body notes repeat 20% vs 11%), on measuring the root cause (a code count of views that fall back to the box, and today's builds judged in their own clothes), and on enforcement (a kit test that bans new by-name branches; a check that must catch Jason, Kemi and the Milburn goth). V2 is the right idea but sizes and bundles every change before any learning, gives no pass bars, and builds a hand-measured body that R7 showed patches badly view by view.
Taken from V1: the learn sheet covers all twelve target shapes (not only three weight levels per sex) beside the five existing builds, with an explicit bar (right in every view and no worse than the hand builds); the hand-measured width-and-depth table as the named fallback; the sheet is Sam's visual plan (his 17 Dec ask); rule 87's two-rounds stop; crowds drawn from the twelve. Taken from V2: the twelve chosen from anonymous size charts (no photos of real people); cut changes per shape (heavy man's pulled button, muscled sleeves, pear skirt). Option 2 for Sam is V2's hand-measured route, the only genuinely different alternative.
## Faults in the pick
- F1 [fixed] V3's learn sliced the 3D body only at three weight/muscle levels per sex, missing pear, straight, apple and older shapes; now all twelve, shape dials included.
- F2 [fixed] The blind judge is unproven on heavy versus muscled (and the pose-kit guide says no blind judges before Sam unless he asks); the judge is first proven on Sam's saved notes (Jason's lost bulk, Kemi's wrong shape, May too curvaceous) before its scores count, and Sam sees the sheet itself.
- F3 [fixed] Standing and moving poses on the 3D body are "not yet proven" (pose-kits guide); the sheet adds a walking pose.
- F4 [fixed] The seated body is being changed now (R7 crossed legs, a parallel chat); Change 1 starts only after that work is merged.
- F5 [fixed] No fallback if the 3D outline fails to read; V1's hand-measured table is named.
- F6 [named] All costs are estimates; body work overran five-fold before (R7). Each change carries a cost line and stops at rule 87.
- F7 [named] Dresses, skirts and vests over the 3D body are unproven (pose-kits guide); Change 2 must show them on the sheet before use.
- F8 [named] Sam returned this job to reserves on 6 Dec to save usage; the timing of Changes 1-3 is his.
## Final version
**Learn (changes nothing, about 2%; this is Sam's visual plan).** Twelve target bodies from anonymous size charts: men slim, average, broad, muscled, heavy, older soft; women slim, hourglass, straight, pear, full, heavy. One sheet, phone and full size: each body made from the kit's 3D body (weight, muscle, proportions, sex), drawn in the house outline with its clothes on top, in front, three-quarter, side, back, seated and one walking pose, beside the five existing builds in their own clothes. Plus a code count of every view that silently falls back to the box. A separate judge, first proven on Sam's saved body notes, names each body. Bar: each shape reads in every view and no view is worse than today's hand builds. If it fails: say so plainly; use a hand-measured width-and-depth table per body instead.
**Change 1 (about 4.5%, own yes, after R7's seated work is merged): one description.** Every view, the legs and the seated body read one function; the five existing builds move in unchanged (bookmark test). Kit test: no new branch on a build name. Bar: right in at least 5 of 6 views per preset; nothing falls back to the box.
**Change 2 (about 3%, own yes): clothes from the description.** Suit, jumper, dress, blouse, skirt, short jacket cut from the outline; cut changes per shape where the sheet shows they matter. Bar: reads as well clothed as bare.
**Change 3 (about 1%, own yes): twelve presets and a cast check.** A cast line describing a body ("overweight", "muscled") must name a shape; crowds draw a mix. Proven red on Jason, Kemi and the Milburn goth.
Each change stops after two rounds without gain. About 10.5% of a week once, process work; afterwards a new body costs one cast line.
## For Sam
### Option 1: One body recipe, tested on a sheet first
Problem: Each person's body shape is drawn by hand separately in every view, so a shape right from the front goes wrong from the side or seated, and anyone not hand-made gets the plain box body.
1. Make one picture sheet (your plan to see): twelve bodies, six men and six women, made from the 3D body we already use for sitting, drawn flat in our style with clothes on, from every side, seated and walking, beside today's bodies. Nothing in the films changes.
2. A separate checker, first tested on your old body notes, names each body; you see the sheet and say Y or N.
3. If Y: every view takes its shape from one body recipe (its own Y).
4. Then the clothes are cut to follow that body (its own Y).
5. Then the twelve become ready-made choices, and a cast list that says "overweight" or "muscled" must pick one (its own Y).
Why: Fixing the one place a shape comes from stops the same body note coming back, and a new body then costs one line.
You'd notice: Varied, believable bodies in every film and no more "she's on a man's body" notes.
Other option: Measure each body by hand as a table of widths and depths (Option 2).
Lost: About 2% of a week for the sheet; about 10.5% in all if every step gets your Y.
Added: Twelve ready-made bodies; a check on every cast list.
### Option 2: One body recipe, measured by hand
Problem: The same as Option 1.
1. Choose the twelve bodies from clothing size charts.
2. Write each as a table of widths and depths, and work every view out from that table.
3. Cut the clothes to the table and add the same cast check.
Why: It avoids relying on the 3D body, which has not yet been shown to look right standing in our style.
You'd notice: The same goal, but hand tables have patched badly view by view before.
Other option: Option 1.
Lost: About 6-10% of a week (a guess), spent before anything is tested.
Added: Twelve hand-measured bodies.
