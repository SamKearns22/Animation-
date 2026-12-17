# Proposal: Armpit line: where the inner arm meets the shoulder

Status: open

## Problem
Sam, 17 Dec (a new note, never given before): "In all our models here, including our standard model, I feel that the
seam where the inner arm connects to the torso/shoulder area, isn't quite right. I believe there is too much open area
there." On a new film's people the arm's line over the body begins about halfway down the upper arm, so the shoulder
and the top of the arm read as one flat slab (front, three-quarter, seated). Side on, both of the arm's edges lie over
the body and both are hidden, so the top half of the arm does not show at all. Whatever changes must not bring back the
4 Dec fault (two faded strokes meeting in a V halfway down the upper arm: DWP'd's coach, Huw's far arm), must not draw
a notch or a stuck-on cap in the outline (Ad-Vanced Notice note 14), and finished films keep their drawing.

## Facts
- source/limbs.py ARMPIT (0.35, 0.5) and the join's zone (hidden to 0.3 of the upper arm, fading out by 0.6), set 4 Dec
  (Right first time, limit 1) to stop the V; kittest shoulder_join_one_line holds that.
- Measured today (kittest armpit_line_starts_high, coach and robber, arms hanging): the arm's own line starts 0.41 to
  0.48 of the upper arm below the shoulder joint, front, three-quarter and side.
- Trial 17 Dec, ARMPIT (0.12, 0.26) alone: line higher but "still leaves a block" (notes/proposals/armpit-test.jpg).
- From behind, the arm hangs behind the back (views_d: a hand forward of the body is "tucked"; the back covers the arm's
  inner part), so the line seen is the back's own side, which already runs up near the arm's outer edge.
- The far shoulder in three-quarter: a ragged dark rag on top (the far arm, drawn behind the body, poking a few dots
  past it; limbs._trim_sliver keeps it because a small part stands out more than 1.6 line widths). Seen on Huang-derful's
  Barlow; in today's drawing too.
- Arm length and hang (unchecked against photos, measured on the rig): elbow at the waist, wrist near the crotch, as a
  real body; the hang is set by name for two women's builds only (views.standing), so on the R1 trial's wide shapes the
  arm lies over the widest point.
- Picture of today and the chat's trial: notes/proposals/arm-analysis/before-after.jpg.

## Record
source/limbs.py
source/views.py
source/views_d.py
source/people.py
source/kittests_drawing.py
notes/arm-analysis.md
notes/next-jobs.md
notes/proposals/armpit-test.jpg
notes/proposals/arm-analysis/before-after.jpg
