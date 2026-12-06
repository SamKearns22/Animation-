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
