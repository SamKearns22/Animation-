# Helper A: armpit line

## Leak
Partial. The problem file points to the chat's trial: a sleeve seam curving over the arm's top. The kittest `armpit_line_starts_high` already locks that trial in, because it requires the seam to start above the shoulder joint.

## Results
- Sam (17 Dec) said there is too much open area where the inner arm meets the shoulder. He also asked for "one flowing body, not an entirely isolated segmented arm" (source: problem file, coordinator).
- The arm's line over the body starts 0.41–0.48 of the upper arm below the joint, front, three-quarter and side (problem file; `source/kittests_drawing.py`).
- On a reference photo (`references/figure-rig/standing-rest-1.jpg`) the armpit sits about 0.3 below the joint. This is by eye only, not measured.
- The 0.35 value was never taken from a body. It is where the 4 Dec fade "first read as a line" (`source/limbs.py`, lines 292–293).
- Four earlier fixes at this join: the rule 81 seam, the 4 Dec V, "a chunk missing" (8 Dec), note 14 (`source/limbs.py`, problem file).
- The trial's seam breaks rule 41 ("no line, cap, notch or step at the join") and rule 101 (one flowing body) (`guides/film-quality-rules.md`).
- Sam praised the flow: "like our arms flow into the shoulders" (`notes/next-jobs.md` 284).
- Costs: unchecked.
- Gap: no armpit measured for three-quarter, side, seated or wide builds.

## The real decision
Where a hanging arm's inner line begins, and its shape, so the arm grows out of one body: in the kit every new film loads, every view and build. Bigger lever: the hang, which R1 owns.

## Root cause
The height is not anatomical: each fix tuned a hiding zone until the last fault stopped showing. 0.35, picked to remove the V, made the shoulder a slab. The trial only moved the number ("still leaves a block"), then added a seam: the segmented arm Sam rejects.

## Approaches weighed
1. **Seam over the arm's top (trial):** a sewn-on sleeve; breaks Sam's note and rule 41. Rejected.
2. **Body-anchored armpit.** The inner line starts at the armpit height measured on photos for each view. It is one solid stroke that tapers upward and ends in a short turn toward the chest. Side on, the front edge rises as the shoulder's curve and lifts off before the outline. No line crosses the arm's top.
3. **Reframe: hang the arm beside the body** from its width: R1's job; misses the front view.
4. **Rebuild the upper body as one shape:** risks the praised flow; not yet called for.
5. **Learn first:** measure on photos before any change.

**Chosen:** 5, then 2. Approach 3 stays separate, in R1.

## Proposal
**Learn (changes nothing, about 1% of a week, unchecked):**
- On front, side, three-quarter and seated photos (man, woman, heavy build), mark joint, armpit, elbow and fold shape.
- Record today's gap at the same views; send Sam one photo-and-drawing sheet, phone and full size.

**Change 1, one yes (about 4% of a week once, unchecked; it serves every film):**
- Use the body-anchored armpit as the default in `limbs` for all new films. Finished films keep their drawing.
- Drop the ARMHOLE switch, the fixed ARMPIT fractions and `_armhole`.
- Enforce it with the rewritten kittest `armpit_line_starts_high`:
  - the line starts within 0.05 of the photo height in each view, for both builds;
  - no ink crosses the arm's top (the one-body test);
  - `shoulder_join_one_line` still passes (no V);
  - no notch or cap.
- Numbers to beat:
  - the line's start moves from 0.41–0.48 to the photo height ±0.05;
  - no repeat armpit note on the next film.

**Change 2, separate yes:** trim the far-shoulder rag in three-quarter, with its own kittest. Target: zero rags on the R1 sheets.

**Sam would notice:** the arm starts at the armpit; the shoulder stays one seamless curve.

## Sam test
- Q1: measure, then build into the kit with a test.
- Q2: every view, both builds, photos.
- Q3: root cause found; kit default and kittest act in every chat; next film's notes show it.
- Q4: five approaches; seam and rebuild rejected with reasons.
- Q5: Sam sees the sheet first; each change undoes alone; finished films untouched.
- Q6: sources named; estimates unchecked.
- Q7: measures anatomy, not another nudge.
- Q8: no switch or trial; default, reviewed at film's end.

## Lost / Added
- Lost: the seam over the arm's top, the ARMHOLE switch, the fixed ARMPIT fractions.
- Added: armpit heights measured for each view, a short armpit fold, a one-body kittest, a photo sheet.

## Unchecked
- The armpit height on photos.
- Whether side, three-quarter and seated reference photos exist.
- All costs.
- Whether a kittest for note 14 exists.
