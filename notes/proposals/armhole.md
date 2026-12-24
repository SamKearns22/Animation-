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
notes/archive/arm-analysis.md
notes/next-jobs.md
notes/proposals/armpit-test.jpg
notes/proposals/arm-analysis/before-after.jpg

## Verdict (the judge, word for word)
<!-- verdict-hash: bd0cf4d84b78781e -->
Who wrote which (hidden from the judge): V1 = chat, V2 = helper B, V3 = helper A. Picked: V2 (helper B). Critiqued: 9 found, 4 fixed, 5 named.

## Leak
yes: the problem file frames the fault as "the line begins too low" and lists the chat's own trial (the start height raised) and its before/after picture, which shows the chat's seam curling over the arm's top; the test named "armpit line starts high" already sets that seam as the pass mark. That pulls the helpers towards one number and one shape.
## Scores
| version | quality | notes | cost | risk | undo | total |
|---|---|---|---|---|---|---|
| V1 | 2 | 2 | 4 | 2 | 4 | 14 |
| V2 | 4 | 4 | 4 | 4 | 5 | 21 |
| V3 | 4 | 4 | 3 | 3 | 4 | 18 |
## Sam test
Q1: Yes. An expert sets a measured target the drawing tool must reach and shows Sam the drawn result before the change. They would not tune one more number.
Q2: Yes. It covers every view, both sexes and seated poses on new films, and looks back over six weeks of notes on this join. Its weak point is that the repository has only four photos, all front on and standing (F2).
Q3: Yes, once patched. The cause is that the tests only say what must not appear, never what must. The new test states what must appear, runs on every cast, and the look is built into what every new film loads.
Q4: Yes. Five approaches were weighed. Raising the number alone was tried and failed. The seam goes against Sam's 17 Dec words. Shading changes the house look, so it is offered to Sam as a choice, not chosen for him.
Q5: Low risk. Nothing changes before Sam sees one sheet. Each change gets its own yes and can be undone on its own. Finished films keep their drawing.
Q6: Mostly. I checked Sam's two 17 Dec messages, today's 0.41-0.48, the trial picture, rule 101 and the old wording of rule 41. The costs and most of the seven-note history are still unchecked (F5, F6).
Q7: Yes. The cheap version (move the number) already failed in a picture, and the remedy is sized to "never again on any new film".
Q8: Yes. No switch and no trial. Sam's pick becomes the default for new films, and it is reviewed when he calls the next film complete.
## Pick
V2
## Why
V2 is the only version that shows Sam the new drawing before asking for any yes. It also names the real root cause: every fix since 7 Nov changed how much of the arm's line is erased, and the tests guarded only against faults, never stating the look that must appear. So each fix passed its test and slid into the next note.
V1 builds three changes behind one switch: a higher line, a seam over the arm's top, and the far-shoulder trim. Sam's 12:59 message ("one flowing body, not an entirely isolated segmented arm") is checked in the ledger, and V1's seam works against it. V1's own test text also says "never over the arm's top" while its code draws over it.
V3 has the most concrete design, but it asks for the build's yes after showing Sam only photos beside today's drawing. It also throws away working parts of the built code.
Taken from V3: the fold's exact shape in each view, a target per view and build, keeping the 4 Dec no-V test, and removing the fixed fractions and the switch.
Taken from V1: reuse of its working parts (it finds the arm's line in the finished picture and paints only on the sleeve's own cloth, never over hair or a strap), the from-behind rule (no line there), and the already-built far-shoulder trim as its own yes.
## Faults in the pick
- F1 [fixed] V2 called "one flowing body" an unchecked coordinator quote. It is Sam's own message, 17 Dec 12:59.
- F2 [named] Photos: only four front-on standing photos exist (Sam's, 8 Nov). There are no three-quarter, side, seated or heavy-build photos. If the chat cannot get honest references, it asks Sam for some, as a numbered question.
- F3 [fixed] V2 left the side view vague. V3's shape is used: the front edge rises as the shoulder's curve and lifts off before the outline.
- F4 [fixed] V2 did not say what happens to the built code. The working parts are reused and the over-the-top curve is dropped.
- F5 [named] Costs are unchecked: about 1% and 2% of a week, from one ledger's average.
- F6 [named] Of the seven earlier returns, I checked only "failed four times" (7-8 Nov) and the 4 Dec V.
- F7 [named] The old rule 41 wording allowed "an armpit crease only when the arm is lifted". A short fold on a hanging arm changes rule 101's row, which needs Sam's yes in the same chat.
- F8 [fixed] The rewritten test's description will match what the code draws.
- F9 [named] Wide builds, where the arm hangs over the widest point, stay with the R1 job.
## Final version
**Learn (changes nothing, about 1% of a week, unchecked):**
- Measure the 4 front photos, plus any three-quarter, side and seated photos that can be honestly found or that Sam sends. Also measure 4 professional flat-style cartoons.
- For each view, record where the armpit fold starts below the shoulder joint and how its line ends.
- Draw on one sheet, with two people at phone size and in close crops:
  - today's drawing;
  - (a) the fold: one tapered stroke starting at the measured armpit, turning briefly into the chest and ending open, never crossing the arm's top. Side on, the front edge rises as the shoulder's curve and lifts off before the outline. From behind, nothing is added;
  - (b) the built seam;
  - (c) soft shading on the arm's inner side.
- Send the sheet with one numbered choice, (a) first.

**Change 1 (its own yes, about 2% of a week, unchecked):**
- The pick becomes the default the limb tool draws for every new film. There is no switch and no fixed fractions. Finished films keep their drawing.
- Reuse the built line-finder and the sleeve-cloth mask.
- One rewritten test runs on every cast (woman and man; front, three-quarter and side):
  - the line starts within 0.05 of the measured height;
  - no ink closes across the arm's top;
  - the 4 Dec no-V test still passes;
  - no notch or cap appears.
- Rule 101's row is updated with Sam's yes.
- Number to beat: 0 shoulder-join notes through the next film, against 7 in 6 weeks. This is reviewed when Sam calls that film complete.

**Change 2 (its own yes):** trim the ragged far shoulder in three-quarter (already built), with its own test.
## For Sam
### Option 1: Measure first, then one shoulder for every new film
Problem: Where the inner arm meets the body there is too much empty space, so the shoulder and arm read as one flat slab. Side on, the top of the arm doesn't show at all.
1. Measure where a real armpit sits on photos and on professional flat cartoons, front, turned, side and seated.
2. Send you one picture sheet: today beside three new looks. My pick is a short armpit line that starts where the body's armpit really is and fades into the chest, never drawn across the arm's top.
3. Your pick becomes how every new film draws arms. An automatic test checks it on every person, every time.
4. Separately: tidy the ragged dark scrap on the far shoulder when someone is turned.
Why: every fix since November moved how much line we hide, and each slid into a new fault. This gives the drawing a real target and shows it to you before anything changes.
You'd notice: one sheet and one choice, then the same clean join in every new film.
Other option: switch on the sleeve seam already drawn.
Lost: the sleeve seam, unless you pick it.
Added: one picture sheet, one choice, one automatic test. I may need you to send a few side-on and seated photos.
### Option 2: Switch on the sleeve seam already drawn
Problem: Where the inner arm meets the body there is too much empty space, so the shoulder and arm read as one flat slab. Side on, the top of the arm doesn't show at all.
1. Start the arm's line higher, and curve it up over the top of the arm like a jacket's sleeve seam, stopping before the outline.
2. At the same time, tidy the ragged scrap on the far shoulder.
3. Turn both on for every new film.
Why: it is already built and quick.
You'd notice: a visible sleeve seam on every jacket and top. It may read as an arm stuck on, which you asked us to avoid.
Other option: measure first and show you three looks (option 1).
Lost: nothing.
Added: a seam line on every new film's shoulders, and two changes on one yes.
