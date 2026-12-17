# Job for an Opus planning chat: the existing checks assemble what they need, from the screenplay and planning stage
(Sam, 17 Dec, after Vetoed's vanishing bottle; NOT a new rule: "I want the existing tools and checks to assemble what
they need in order to work the first time. None of these tools should be opt-in, they should be built from the
screenplay and planning stage ... plan an elegant solution whereby all this is ready to go at key early stages of a
Build. It is madness that the clipping checks and the solid rooms and items check were not filled in for this movie,
totally unacceptable.")

## What happened (Vetoed, 17 Dec)
- The kerosene bottle vanished at 32.08 s: people_at cut the pour's items off at fire + 2.0 s. No check read it.
- Pre-flight: the solid-room check "cannot read this set"; the collision and pop-in test needs scene(t) (Vetoed has
  people_at); the clipping check did not run; keep-clear (Hook Text/captions) had no KEEP_CLEAR; probe_marks
  (permanent marks) is used by no film; PROP_SIZES, ALLOWED, CONTACTS, MOMENTUM, PUSHES, LEVEL_PIECES, PLACE_VIEWS are
  empty or absent on Vetoed. 4 frames (17.08-17.5 s) came out as a wide room view in the parallel final render only.
- A first answer exists: source/permanence.py (reads people_at, no opt-in). It is the model, not the whole answer.

## What Sam wants
Every check is filled in automatically from the screenplay, the plan and the building tools, at the key early stages
of a Build (screenplay, plan of the world, model sheets/blocking, first animatic), so that each is ready and working
the first time. No film lists things by hand; no check depends on a film opting in or declaring HAS. Rule 93 still
stands (checks advise, never lock): nothing is skipped in silence. No new rule is wanted.

## Brief for the planner
1. Inventory every check in pre-flight, finish.py, the world/cover/clipcheck/setcheck/audit/hookcheck/kitchecks
   families: what input each needs, who fills it today, and why it was empty for Vetoed.
2. Propose ONE elegant mechanism (e.g. a single scene record written by the planning and building tools as things
   are placed: people, props, solids, marks, effects, cameras, clear zones, and read from the screenplay's beats) that
   all checks read; say at which Build stage each part is filled, and how a stage proves it is filled before the next.
3. Show how Vetoed would have been covered (the bottle, the solid room, clipping, keep-clear) with no extra work from
   the film.
4. Order the work in small safe steps that never touch an approved film's drawing; say what each step costs.
5. Report to Sam in plain words (CLAUDE.md "Speaking to Sam"), numbered questions, your pick first.
