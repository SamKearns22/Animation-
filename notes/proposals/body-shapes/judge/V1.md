# Body shapes: helper A

## Leak
"About six men and six women, each built view by view with its own clothes" (next-jobs R1; azbkjzh6.md) is a method. Only Sam's "maybe 6 for male and female" is kept, as the variety wanted.

## Results
- 9 build notes in 8 days, 3 films: GTA kypxcgfy, 2elcb3pf, tecuvrex (Jason's bulk); Open Wounds 5, 7; kdfsfkxb (May "too curvaceous from this angle"); jrc22lv5 (3/4 bust "totally flat"); w6u577ng (Kemi's hips "boxy"); twyb2ony (belly lines). None since 27 Nov (grep, notes/ledger/sam/), but later films barely used builds.
- 5 of the 9 are a build right in one view and wrong in another.
- Kemi's build: 3 chats, 8 judged versions (problem file). Cost unchecked.
- With no build, chats fake one with shoulder width. Milburn's "overweight" goth and "thin lad" are the house box at 186 and 124 (story/milburn-people.txt).
- Body work overruns: R7 cost 32.79% against 6% (ledger r7.md). Sam: "building body kits is costing huge unacceptable expenditure" (ss8plxqq).
- Worked: one measured body with the outfit on top ("she is FINALLY correct", kdfsfkxb; guides/pose-kits.md). Failed: the whole person in 3D with clothes ("The 3D looks much worse").
- Gap: nobody knows if the kit's 3D body, set heavy, thin or muscled, reads in our flat style.

## The real decision
Not "add 12 builds": where a body's shape comes from, so it holds in every view, standing and seated, under clothes, in every film. Bigger levers: one source for all views, clothes that follow it, and a cast check that every described body gets a build.

## Root cause
A build is only a front width table (body.py FIGS). Side, three-quarter, legs, seat and hem are set again by hand, by name (views_c._built_outline, TURNED_SIDE, WOMAN_LEGS). Seated comes from a third source (solid_seat.build, weight and muscle fixed). About 8 hand fits per build can disagree. Checks test only man against woman, so notes came back.

## Approaches weighed
1. Hand-build 12 builds view by view: Kemi's 8 versions, times 12. Rejected.
2. **Reframe: one body source.** A build is a few 3D-body numbers (weight, muscle, proportions, sex). Each view's outline, standing and seated, is that body's outline at that angle, smoothed to the house line, with the outfit on top.
3. A hand-measured width-and-depth table per build, every view worked out from it. Fallback.
4. Per-film builds at cast, from photos or description. Each film pays again.
5. Learn first: measure 2 against today's builds. **Chosen: 5, then 2 (or 3).**

## Proposal
**Learn (changes nothing, about 2.5%).** The kit's 3D body as an outline at 12 settings (men and women: average, heavy, thin, muscled, pear, straight), in five views plus seated, house colours, beside the 5 existing builds. A blind judge names each at phone size. Passes at 80% or more and no worse than the hand builds in any view. Sam gets the sheet as his visual plan. If it fails: say so, use approach 3.

**Change 1 (about 5%): one body source.** New films' outlines in every view, and seated, come from the build numbers. Finished films keep their bookmark. A check compares each drawn outline with its source body in all views, proven red first on Sam's saved frames. Beat: zero build notes on the next cast sheet; a new build is one settings line.

**Change 2 (about 3%): clothes follow the body.** Jacket, hem, blouse and the women's neckline are set out from the body's outline; clothes mattered more than outline (womans-build/learn.md). Beat: the judge reads clothed as well as bare.

**Change 3 (about 1%): 12 named builds and a cast check.** A body described as heavy, thin or muscled must name a build. Crowds draw from the 12.

Each change gets its own yes and stops after two rounds without gain (rule 87). Total about 11.5% once, as process work. Sam would notice: varied bodies, no build notes.

## Sam test
Q1: An expert fixes the source, not 12 copies.
Q2: Rests on all 9 notes and R7's lesson.
Q3: Root cause found; checks every view; the cast check forces a build.
Q4: Five approaches, one a reframe.
Q5: Learn first; each change undone alone; finished films kept.
Q6: Sources named; per-build costs unchecked.
Q7: Covers views, seated, clothes and checks; no outline-only cheap version.
Q8: Learning is measuring, not a trial; each change proper, reviewed at film end.

## Lost / Added
Lost: hand side outlines and women's leg sets, new films only.
Added: build numbers on cast lines, 3 checks, a learn sheet, about 11.5% of a week.

## Unchecked
- Each past build's cost.
- Whether 3D-body outlines read in our style.
- Whether torso_view can take a derived outline.
- How often scripts need builds (Milburn alone has 3).
