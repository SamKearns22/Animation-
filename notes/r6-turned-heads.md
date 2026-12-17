# R6: turned heads, analysis and plan (17 Dec, session_01J1JB7YD4AmoiTP3NJaNLWR, Opus high; plan only)

Sam, 17 Dec: "Analyse our current and recent kit drawings for 1 in a separate chat and make a plan." Nothing is
built yet: the build waits for Sam's Y.

## What was drawn and looked at
- The kit (people.install, the same route every film uses): 20 people, five views each (front, three-quarter,
  side, three-quarter behind, behind), heads close up and whole figures at phone size (390 points wide).
  Men and women; glasses (Dunmore, juror 2, juror 8, Kemi, Huang); beards (officer 2 boxed, officer 1 and robber
  stubble, inmate 2, Tommo); hair crop, side, bob, long, ponytail, braids, bald, receding, white, black.
- The recent films: Coplifting animatic 8, DWP'd final, Huang-derful final, The Patriot 5. Front on almost
  throughout (the 19 Nov front-on default); turned heads seen: Tommo from behind close up (Patriot 5, 19 s), the
  coach three-quarter (DWP'd), Huang walking (Huang-derful), the employee from behind (Coplifting shot 6).
- Every turned head in the project is drawn by one shared drawing, turnhead (house heads through
  facehouse_c.install_turned, invented people through people_turned). Fixing it there fixes everyone.
- Sheet for Sam: notes/r6/r6-turned-head-faults.jpg. Scripts: notes/r6/heads.py (a row of heads per person, five
  views: `python3 notes/r6/heads.py OUT.jpg film:who ...`), phone.py (whole figures at phone size), faults.py.

## Faults found (most visible first), with the cause in the code
1. **Glasses lose their arms when turned** (invented people: Dunmore, jurors 2 and 8). From the side the lens
   floats in front of the eye with no arm to the ear; three-quarter, no near arm. Cause: two glasses drawings.
   people_parts._glasses (invented people, drawn by people_turned._over in three and side only) draws two ovals and
   a bridge, no arms, each oval from two corner points so it shrinks to a dot side on. facehouse_c.glasses (famous
   heads: Kemi, Huang) draws the arms to the ears and reads right.
2. **A strip of face runs up the far side to the crown** (every person, three-quarter behind). Cause:
   turnhead.hair opens the hair mask to remove "slivers" (MORPH_OPEN); the thin band of front hair carried to the
   far edge is removed with them, so the forehead's skin shows from the crown down, a pasted-on mask edge.
3. **Bald and balding men: a band like a blindfold from behind** (inmate 2, Dunmore; worst with a dark beard,
   where it reads as the beard wrapped round). Cause, shared with 4: from behind the head's outline is still the
   front face's outline carried round, down to chin height, so under the hair's nape row (STYLES 'bald' nape 0.86)
   there is a band of bare "head" before the neck starts.
4. **The neck is long from behind** (every short-haired person; The Patriot 5's Tommo close up). Cause: as 3, the
   back of the head ends at chin height instead of at the nape, and the back collar sits as low as the front's.
   NOTE GIVEN BEFORE: 19 Nov (famous-turned-now.jpg) and Patriot 5 chat 9 ("long and thin"). The Patriot 5 fix
   (views.BACK_NECK, back_neck flare) changed the neck's WIDTH only; its length comes from the head's outline, which
   was never touched. That is why the note came back (rule 30).
5. **Hair goes flat from the side and behind** (May, Huw, Barlow, Tommo; dark hair becomes a black silhouette).
   Cause: turnhead.hair fills the back of the head as one flat colour, cut level at the nape row (v > vb) so the
   bottom is a straight edge; the front piece's strands, sweep and light top are not carried round. Huang-derful's
   fix (DOME_K) narrowed the dome only, for profiles marked 'dome'. Not seen at phone size in a whole figure; seen
   in any head-and-shoulders shot.
6. **White and pale hair loses its outline** (Barlow; also blonde on snow or white walls). Cause:
   turnhead._on_same_hair leaves the ink off wherever the pixel under the edge is within 14 of the hair's colour, so
   it treats pale paper as "more hair". At phone size Barlow's head from behind reads as a white brush.
7. **Small, side on:** closed lips poke out like a beak (most people); a full beard ends in a hard corner below the
   jaw (officer 2); a bob comes forward over the eye's corner (juror 2, Whitcombe); a stray ink hook at the temple of
   long hair (Mei). Causes: turnhead.mouth_frame (the lips' arch at 90 degrees), the beard piece held on the jaw edge,
   the bob's 'shell' carried forward (shell_front).
- Fine (no fault): the far lens at three-quarter (fixed 19 Nov); ears (fixed 14 Dec in solid_cut); braids and the
  hard hat; ponytail; the coach at three-quarter in DWP'd.

## What must be learned first (Statement Two)
- Faults 1, 2, 6 and 7: nothing; the right drawing already exists in the kit or is a plain mistake in the code.
- Faults 3 and 4 (the back of the head and neck): how the head really ends from behind and three-quarter behind:
  where the nape hairline sits against the ear, how much of the jaw's corners show, where the back collar sits
  against the front's. Measured from 6-8 photos (some in references/huangderful/hair-back and notes/learn/back-neck)
  traced into outlines, the way the knees were learned. Without this the fix would be a guess, and the neck note
  would come back a third time.
- Fault 5 (hair from behind): how each haircut looks from the side and behind (crop, side parting, swept, bob, long,
  balding), from the same photo set: the strands' direction, the nape's taper. Can be drawn well once measured.

## Fix plan (two chats, Opus high to learn and build, then medium to check; on Sam's Y)
Every fix goes into the shared turned-head drawing, so every person, man or woman, famous or invented, gets it.
Finished films keep their look (the fix is on for new films; a film opts in), as with the knee fix.
1. Back of the head ends at the nape (faults 3, 4): from behind (100 degrees and more) turnhead's outline below the
   ear row follows the measured back-of-skull shape into the nape, the jaw corners showing only at the sides; the
   neck starts there; the back collar raised to its measured height (views torso, back views). About 2.5% of a week
   (measuring included).
2. One glasses drawing (fault 1): the invented people's glasses use the famous heads' drawing (lenses, bridge, arms
   to the ears; the side lens seen edge on; the arm's end over the ear from three-quarter behind). About 0.8%.
3. The far edge keeps its hair (fault 2): the sliver clean-up in turnhead.hair stops below the hairline, so the
   far edge above the brow stays hair; only crumbs are removed. About 0.6%.
4. Pale hair keeps its outline (fault 6): the ink is left off only where hair meets the same hair, never where it
   meets the background. About 0.3%.
5. Hair keeps its shape and strands turned (fault 5): the front's strand lines and light top carried round the
   head; a soft, tapered nape instead of a level cut; strands on dark hair drawn a shade lighter so they show; each
   haircut's back measured (point above). About 2%.
6. The small side-on faults (fault 7): the lips' arch flattened side on, the beard's corner rounded onto the jaw,
   the bob kept behind the eye, Mei's hook found. About 0.8%.
7. Check: the whole cast set redrawn in five views, close up and at phone size, critique pack (rule 89), Sam's
   sheet. About 0.5%.
Total about 7.5% of a week, process work. This chat (analysis and plan): about 1% of a week.

Tests added (each fails on today's drawing, passes after):
- back_head_ends_at_nape: from behind, no bare head between the hair and the neck; the neck's length from behind
  within the measured share of the face height, for bald, crop and bob people.
- glasses_arms_turned: every glasses wearer at three-quarter and side has an arm from the lens to the ear.
- far_edge_keeps_hair: three-quarter behind, no skin reaches above the hairline on the far edge.
- pale_hair_inked: white and blonde hair keep their ink line on pale and snowy backgrounds.
- turned_hair_has_strands: from side and behind, hair shows strand lines and no straight level bottom edge.
- Kept green: turned_heads_for_anyone (Vance unchanged), back_neck_flares, focus_front_heads, drawn_angle_every_film.

Gate (Statement One and Right first time):
- S1 Statement One: Sam's quality for turned heads in every film at about 7.5% of a week, inside 15%; cheap because each fix goes once into the one shared drawing (reuse: the famous heads' glasses, the measured dome), faults caught by five new tests, and the build chat reads only this file and turnhead.
- 1 proven methods: glasses, the far-edge hair and the pale-hair ink reuse drawings that already work in the kit; the back of the head and the hair from behind are learned first from measured photos traced into outlines (the method that worked for the knees and the dome), and said plainly as not yet drawable until then.
- 2 the tools hold the limits: each fix goes INTO turnhead (outline from behind, hair, ink), people_turned/people_parts (one glasses drawing) and the views torso (back collar), so the fault cannot be drawn; the five kit tests are only the backstop.
- 3 look as a viewer while building: each fix looked at on the five-view sheet at phone size first (whole figures, 390 points wide), then close up where head meets neck, hair meets face and glasses meet ears.
- 4 views the drawing can carry: front, three-quarter, side, three-quarter behind and behind, all already used in films; each holds in the flat style once these faults are fixed; no new view is proposed.
- 5 physical things behave physically: glasses arms rest on the ears; the head ends where the skull meets the neck; hair falls from the crown and tapers at the nape; the collar sits where the shoulders lift it behind.
- 6 a note given twice: yes, the long neck from behind (19 Nov, then Patriot 5 chat 9); the first fix widened the neck but its length comes from the head's outline carried round to chin height, never touched; this plan fixes the outline. The flat hair (Huang-derful) was fixed for the dome's width only.
- 7 choices are not mistakes: all seven are mistakes (what was meant did not come out); no artistic choice is changed; the strength of the hair strands is shown to Sam on the sheet before it is kept.

## Sam's answers (17 Dec: "Y to all")
Y to 1 (the plan), Y to 2 (Coplifting takes the new turned heads; finished films keep their look), Y to 3 (the small side-on fixes).
Then (done): build chat 1 (Opus high, session_01J1JB7ZA7LXrDXp7mXvuLcM, opened 17 Dec): learn the back of the head and hair from behind from photos, then fixes 1-6 in turnhead, people_parts and the views torso, with the five kit tests; chat 2 (Opus medium): the check (point 7) and Sam's sheet.

### Asked (answered above)
1. Y/N: go ahead with the fix plan (two chats, about 7.5% of a week).
2. Y/N: Coplifting takes the new turned heads too (my pick Y: not finished; its walk-out shows the robber turned).
   Finished films keep their look either way.
3. Y/N: include the small side-on fixes (point 6, about 0.8%) (my pick Y).

## Build chat 1 (17 Dec, session_01J1JB7ZA7LXrDXp7mXvuLcM, Opus high): DONE
- Learned first: 12 photos traced and measured, notes/learn/back-head/README.md (refs/ and their licences). The back
  collar sits at the chin (0.94-1.04 of crown to chin; the front's 1.13-1.16); the hair's foot from behind curves,
  lowest at the nape, tucking in to the neck; a balding band runs from the ear's top to the nape; strands fan from
  the crown.
- Built (on for new films and Coplifting: people.NEW_FILM_KEYS 'turned_r6'; every film in people.BEFORE_TURNED_R6
  keeps its drawing, checked by each test drawing the old way too):
  1. Back collar at the chin (faults 3, 4): views.BACK_COLLAR_Y, views.back_rise (the cloth up the neck's foot, the
     neck's outline unchanged), the suit's shirt and jacket collars, the polo band, the hoodie's hood, the zip top and
     the scarf from behind; turnhead.neck_over stops at it.
  2. One glasses drawing (fault 1): people_parts.glasses_turned -> facehouse.glasses (thin=, view=): lenses carried
     round, the bridge, arms to the ears; three-quarter behind the near arm alone (facehouse_c._near_arm). The front
     view is unchanged.
  3. The far edge keeps its hair (fault 2): turnhead.temple_row (from behind the hair reaches down the temple).
  4. Pale hair inked (fault 6): turnhead.SAME_TOL 3, and hair already drawn in this head counts as hair
     (turnhead.PRIOR), so a layered cut (Huw) gets no line between its layers.
  5. Hair turned (fault 5): turnhead.nape_row (NAPE_CURVE: the measured tuck), turnhead.BAND (a bald band where the
     photos put it), turnhead.strands_round (locks on the hair's surface, lighter on dark hair).
  6. Side on (fault 7): the lips' arch flatter (turnhead.SIDE_FLAT), the chin's corner rounded (CHIN_ROUND: the full
     beard no longer ends in a point). Not done: Mei's temple hook (her house hair route, a finished film: left for
     the check chat to find); the bob over the eye (juror 2, Whitcombe) needs nothing for new films: a new film's bob is
     the solid bob (bob3d), which has no such fault.
- Kit tests (kittests_turned.py; each passes new and fails the old drawing): back_head_ends_at_nape,
  glasses_arms_turned, far_edge_keeps_hair, pale_hair_inked, turned_hair_has_strands. Kept green: back_neck_flares,
  focus_front_heads, drawn_angle_every_film. turned_heads_for_anyone was already red before this chat (the same crash:
  'The driver (side)' on the retired stand-in head; marked known, left too long) and is unchanged by this work.
- The wider run (167 tests the change touches): every red was red before this chat on the main line (checked
  there), or needs 'soundfile' (not installed here), except shoulder_join_one_line, red once in the 6-at-once run
  and green alone and in a batch, before and after: the turned head's switch (turnhead.NEW) is now cleared even when
  a head stops on a fault (turnhead.draw wraps draw_head), so no head can leak it into the next test. The check chat
  reruns `kittests.py --changed` once.
- Sheet sent to Sam: notes/r6/r6-before-after.jpg (notes/r6/beforeafter.py). heads.py takes R6=1 / R6=0 to force the
  new or old drawing for a finished film's people.
- Then (done below): chat 2 (Opus medium): the check (point 7): the whole cast set in five views close up and at phone size,
  critique pack (rule 89), Mei's hook; then Sam's look.

## Check chat 2 (17 Dec, session_01J1JB7ZA7LXrDXp7mXvuLcM's follow-on, Opus medium): DONE
- Merged first: claude/great-goldberg-xe0hd0 (one overrides log line).
- Drawn, new drawing forced on (R6=1): 20 people, five views, close up (notes/r6/check/heads-1-coplifting.jpg,
  heads-2..4) and at phone size (phone-1-coplifting.jpg, phone-2..4). Coplifting's five first.
- Found and fixed in the tool (each with a kit test that fails without the fix, passes with it):
  1. Side on, the risen back collar (build fix 1) floated as a navy block behind the neck (the polo: manager,
     employee). The side view's wrap put it past the neck's back edge. people.kit_torso_view: side on, a back piece
     keeps its collar at the neck's foot. Test side_collar_on_body.
  2. Mei's temple hook (fault 7, left by build chat 1): not her house route but people_parts._hair_front's long cap,
     its near edge down the temple inked over the fall. turnhead.line_off_hair inks a hairline only where it meets
     something not this hair (new films). Test long_hair_no_temple_hook. Lin had it too: gone.
  3. Critique (rule 89, pack source/data/critique/r6-turned-heads/r1-p1, recorded): three-quarter behind, the neck's
     line stopped above the collar on the far side where the collar dips, the jaw's edge showing as a step (11 of 20).
     turnhead.collar_ends: each neck edge runs to the collar line at its side. Kept green by the R6 tests.
- STILL OPEN (asked Sam): balding men from behind (Dunmore, inmate 2): the hair ring (turnhead.BAND) still reads as
  a band or wrapped beard (the critique says so too: fault 3 not solved to the eye). It is where the photos put it;
  what reads wrong is its look: thick, solid, darker than a fringe. Proposed: drawn as close-cut hair (thinner,
  a shade toward the skin, short strokes), matched on the front's side patches. About 0.5% of a week.
- Critique points left as not this job: Kemi's hard hat width (famous head, front too); my sheet crops; Mei and Lin
  look alike (cast choice); long dark hair a wide mass from behind (as the old drawing; a long-hair job); beard
  sliver beside the neck three-quarter behind (the far jaw's beard, measured to show there).
- Sam's sheet: notes/r6/r6-check.jpg (notes/r6/check/samsheet.py).
- Wider run (`kittests.py --changed HEAD~6 --jobs 4`, 171 tests): every red was red on the main line before this
  chat (checked in a copy: named_lines_shared_inputs_milburn, people_from_a_description, hair_fits_photos,
  old_sides_only_for_finished_films), already marked, or needs 'soundfile' (not installed here); shoulder_join_one_line
  and body_check_headless red only in the 4-at-once run, green alone, before and after.
- App cost: get_session gave no usage figure for this chat (none in external_metadata), so no appcost line.
Sam, 17 Dec 14:2x (status chat session_01GznaATtJGGe1siSMruP8qZ): "Y" to the balding band fix.
Next: fix chat 3 (Opus medium, opened by the status chat): turnhead.BAND drawn as close-cut hair (thinner, a shade
toward the skin, short strokes), matched on the front's side patches; Dunmore and inmate 2 from behind, close up and
phone size; kit test; sheet to Sam. About 0.5% of a week. Then R6 is done and the head-shake job (next-jobs.md
"Uncanny guards" NEXT) can start.

## Fix chat 3 (17 Dec, session_01GznaATC9muJqSz1Fmx2EeH, opened by status chat session_01GznaATtJGGe1siSMruP8qZ, Opus medium): DONE
- The bald ring from behind (Dunmore, inmate 2), Sam's "Y": drawn as close-cut hair, in the tool (new films and
  Coplifting only; finished films keep their drawing):
  - thinner: turnhead.BAND (0.3, 0.34, 0.46, 0.62): over the ears it ends where the front's side patch ends (0.44
    in people_parts._bare_side), behind 0.34 to 0.62 (was 0.24 to 0.72);
  - a shade toward the skin: turnhead.close_cut (CLOSE_CUT 0.3 of the way from the hair's colour to the skin's);
  - thin ink (CLOSE_LW 1.6, as the front's patches; was 2.4) and short strokes on the hair's surface
    (turnhead.stubble, 150) in place of the long strands (people_turned's 46 dark strokes off for new films);
  - matched from the front: people_parts.bare_patch draws the side patches in the same close-cut colour, thin ink
    and short strokes, for bald and receding men in new films.
- Kit test bald_ring_close_cut: depth down the middle from behind 0.24 / 0.24 (old 0.49 Dunmore, 0.35 inmate 2),
  shade 0.30 (old 0.00), the same colour found in the front's patches. Passes now, fails the old drawing.
  The other seven R6 tests still green.
- Looked at: both men from behind and three-quarter behind, close up and at phone size (the ring reads as short hair).
- Wider run (`kittests.py --changed HEAD --jobs 4`, 132 tests): reds all red before this chat (check chat 2's list:
  hair_fits_photos, the same numbers on the old code; people_from_a_description; shoulder_join_one_line in the
  4-at-once run; 'soundfile' not installed; the already-marked ones).
- Sam's sheet: notes/r6/r6-ring-before-after.jpg (notes/r6/band/samsheet.py; "before" drawn from the code before
  this fix). Sent.
- R6 DONE. Next: the head-shake job (next-jobs.md "Uncanny guards" NEXT) waits for Sam to say go.

