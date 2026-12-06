## Leak
Mild. Sam's "maybe 6 for male and female" and the job list's "six men, six women, each in every view" frame the answer as a count of hand-made builds; weighed below as one option, not taken as given. Also: the problem file swaps two note files (tecuvrex.md is GTA 20 Nov "broken many of our rules on body shape"; kypxcgfy.md is Jason's lost bulk, 23 Nov).

## Results
- Body-shape notes that reached Sam: 5 in 8 days, 3 films (tecuvrex.md; kypxcgfy.md; Open Wounds notes 5 and 7, notes/brexit-is-done.md row 5 marked "seen before", aq7427vd.md; Patriots 5 belly, twyb2ony.md).
- Over 28 films, body notes repeat twice as often as other notes, 20% against 11% (notes/proposals/model-body-all.md, step 1).
- Kemi's one build took 3 chats and 16 judge sheets (notes/learn/kemi-build/judge/). The cost of each build isn't recorded (unchecked); the estimate was 3.3-5% (womans-build.md). Sam, 25 Nov: "Building body kits is costing huge unacceptable expenditure ... This cannot continue" (notes/r7.md).
- Checked in the code: each build is hand-set by name in up to six places (body.FIGS, FIG_HEM, seat_hem; views_c side outline and TURNED_* tables; views.WOMAN_LEGS). Any place that is missed silently falls back to the house box. 'man' has no side or turned shape (views_c ~501-528, 623). 'woman' isn't in WOMAN_LEGS.
- Huangderful's 7 women all use 'woman', which the learn step measured with a man's hips (0.80 against 1.0; learn.md). With few shapes, chats fall back on the nearest wrong one.
- Crowds: every woman gets 'female' and every man the house box (people.py ~341-346).
- Checks: castsheet.build_faults knows only man or woman. Nothing checks heavy, thin or muscled, the side view or the seated view.
- A whole 3D-drawn body was tried. Sam: "The 3D looks much worse" (model-body-all.md). The 3D seated legs are in use (r7.md).
- Gaps: no cost per build; no list of which body types the films' scripts have asked for.

## The real decision
Should a body shape be one description that every view, the seated legs, the clothes and the checks all read from, so that any person the script needs comes out right the first time in every later film? A fixed set of twelve hand-made shapes is the narrow version. Two bigger levers: the per-view hand work, and checks that are blind to size.

## Root cause
A build isn't one thing. It is a name scattered across views, and each view is solved again by eye. So each new shape costs several chats, and any view that gets missed reverts to the box without warning (Jason's side and turned views; 'stout' on house legs). The checks only know man or woman, so size faults reach Sam. Earlier fixes added one build for one person, the fix-in-a-picture pattern from rule 30, so the next person failed again.

## Approaches weighed
A. Hand-build six men and six women in every view: 12 × 3-5%, and it repeats the root cause.
B. **Reframe:** one measured description (height; shoulder, chest, waist, hip and belly widths and depths; limb thickness). Front, side, three-quarter, back, legs, seat and hem are worked out from it. Named shapes become presets.
C. Get the depths and widths from 3D-body slices (MakeHuman weight and muscle sliders) but keep the drawing flat, avoiding the 3D look Sam rejected.
D. **Learn first:** draw today's shapes and three extremes in five views, both as now and computed; a blind judge reads each at phone size.
E. Status quo: build per film. Already shown to repeat.
Chosen: D, then B, with C as B's source only if D shows it reads right.

## Proposal
**Learn (changes nothing, cap 2%):** a sheet of the five builds plus a heavy man, a thin woman and a muscled man, each in five views (seated included) in the house suit. Each is drawn twice: hand-set as now, and computed from one description (depths from size charts, and from MakeHuman slices). A blind judge names the build and the sex at phone size. A cheap reader lists the body types the past briefs asked for, which sets how many presets the kit really needs.

**Then one change at a time, each its own yes:**
1. **One body description (about 3%).** Every view, the legs, the seat and the hem read from it. Old names map to it. Enforced by a kit test: no view code branches on a build name, and finished films keep their bookmark. To beat: the computed versions read right at least as often as the hand-set ones on every existing build, and each extreme reads right in at least 3 of 5 per view.
2. **Size check (about 1%).** build_faults is extended to the build the cast line states, in all five views (measure plus blind judge). It counts only after it catches Jason's lost bulk, Kemi on May's shape (castsheet ~1048) and the belly.
3. **Presets and crowds (about 2%).** As many as the census shows, Sam's six and six at most. Crowds pick from them. To beat: the judge names each preset in at least 4 of 5 views; no body note on Sam's sheet.
4. **Clothes cut from the description (about 1.5%).** Learn.md ranked clothes above the outline. To beat: the judge reads the build through the suit, jumper and dress.

Total about 9.5% of a week, once, as a reserve job, not inside any film. Today each new build costs an estimated 3.3-5% inside a film's 15%. This pays back after two or three builds.

Sam would notice: one sheet first, then each yes in turn; afterwards, varied people and crowds with no body notes. Each change is reviewed when Sam declares the next film complete.

## Sam test
Q1: Yes. An expert removes the hand work behind the repeats, not just adds more shapes.
Q2: Evidence covers three films, the 28-film count and the code; the census fills the gap in type demand.
Q3: Root cause shown in code; enforced by a kit test and a check proven on saved faults, not by a chat choosing to follow it.
Q4: Five approaches weighed; the chosen one tackles the cause.
Q5: Each step undoes alone; finished films are frozen; nothing is trusted unshown.
Q6: Sources named; gaps listed below.
Q7: Sized for every view, seated and clothed; no cheap per-film patch.
Q8: Each change is made properly or not at all, and reviewed against the next film.

## Lost / Added
Lost: per-view hand tuning; about 9.5% of a week once.
Added: one body description, a size check, presets, varied crowd builds, clothes that follow the build.

## Unchecked
Cost per build; which view showed Jason's loss; whether MakeHuman slices read right in the flat style; how many body types the scripts need; where Patriots 5's 'stout' line lives.
