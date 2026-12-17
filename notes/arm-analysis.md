# Arm analysis (17 Dec, chat session_01J1JB7YMYQJD8aCv4NPy8kN; Sam: "a thorough analysis of the whole arm")

Looked at: Coplifting's officer, manager and robber; Huang-derful's Barlow (suit) and Mei (dress); DWP'd's coach (as a
new-film person); the R1 trial's twelve shapes. Front, three-quarter both ways, side, three-quarter back, back; arms
hanging, raised (hands up), bent (arms folded, hand on hip), pointing; standing and seated; phone size (the R1 sheets)
and full size (zoomed crops). Picture: notes/proposals/arm-analysis/before-after.jpg.

| # | What a viewer sees | Cause in the code | Mistake or choice | Done |
|---|---|---|---|---|
| 1 | The arm's line over the body starts halfway down the upper arm: shoulder and arm one slab (Sam's note) | limbs.ARMPIT (0.35, 0.5) + the join's zone (4 Dec, to stop the V) | Mistake | Fixed behind a switch (limbs._armhole, ARMPIT_HIGH): line from the armpit rising into the shoulder and fading out, never over the arm's top (Sam: "one flowing body") |
| 2 | Side on, the top half of the arm does not show at all (same-colour sleeve) | the same: both edges are over the body, both hidden | Mistake | Fixed by the same line: both edges rise into the shoulder, a wide gap at the top (no closed cap) |
| 3 | Three-quarter: a ragged dark rag on top of the far shoulder | the far arm pokes a few dots past the body; _trim_sliver keeps it when a tiny part stands out over 1.6 line widths | Mistake | Fixed with the same switch (SLIVER_PROUD 3 line widths) |
| 4 | Wide shapes (R1 trial: heavy, full; side on the heavy man): the arm lies over the widest point and hides the waist or belly | views.standing sets the hang by name for two women's builds only, never from the body's width | Mistake, for R1 | Not fixed here: needs R1's shape description (R1 step 1 already plans "near arm clear of the body") |
| 5 | Back view: the line seen is the back's own side, starting near the armpit; no seam | the hanging arm is drawn behind the back from behind (views_d 'tucked') | Correct as drawn | Left as is (a seam there doubled the outline) |
| 6 | Hands are plain circles, a little wider than the wrist; no cuff | satire_style.install_circle_hands | Choice (the house look) | - |
| 7 | Arms folded, three-quarter: the tucked hands show as half-discs beside the upper arms | the pose (posegallery.arms_folded) | Reads as fingers peeking: fine | - |
| 8 | Length: elbow at the waist, wrist near the crotch; taper full at the shoulder to slim at the wrist; soft elbow at rest with a small crease | figure.UPPER 210 / FORE 170; limbs._arm_spine | Right (matches a real body) | - |
| 9 | Raised arms (hands up), pointing: the underarm meets the body cleanly; no seam drawn (the arm is off the body) | limbs._fillet; _armhole finds no line | Right | - |
| 10 | Dark sleeves (the officer's black on yellow): the seam is ink on black, unseen; harmless | - | - | - |

Switch: people.ARMHOLE_ON (False until Sam's Y; then True, and 'armhole' joins people.NEW_FILM_KEYS); films with a cast
before it keep their arms (people.BEFORE_ARMHOLE). Kittest armpit_line_starts_high (today 0.41-0.48 of the upper arm
below the joint; new -0.02 to 0.06; no loose piece); shoulder_join_one_line, far_shoulder_one_line_weight and
new_film_people_all_new still pass. Proposal route: notes/proposals/armhole.md (packed; helpers and judge next chat).
