# Job: House of Commons becomes a place in the ordinary kits (Opus, xhigh)

## Sam's words
- 24 Dec: "House of Commons should have been built with current kits, not be a seperate invention." And, asked whether to move it to the new tools now or wait for a film to prove them: "Our newest film should have proved them".
- Still his, and locked: the fourteen shots, their cameras, framings, lengths, words and what happens in each; the room painted flat from its measured plan (his Y); every Y in notes/commons.md.

## What is separate today, and what is not (looked at in the code, 24 Dec)
| Part | Today | After |
|---|---|---|
| The people: heads, bodies, poses, clothes, lips | already the current flat kits (`commons_flat.py` uses blocks_people, blocks_poses, blocks_folk, blocks_speech) | the same |
| The room and its twelve cameras | `commons_set.py`, drawn by `commons_scene._zdraw`, a picture and a distance for every dot | a ready place any film can name: `ready: house of commons`, its cameras as views |
| The crowd on the benches | `commons_flat.crowd_job`, cards laid by `lay` | a piece of that place, so a film gets a full House by naming it, with who is speaking told to it |
| Who stands where, when, saying what | typed in `commons_scene.py` (1,044 lines, half of it the old solid people's) | a plan: `story/commons-plan.txt`, read by `film_plan.py` |
| The drawing loop, checks, quick animatic | its own (`commons_flat.film`) | `film_engine.render`, so the plan's rules (`physical.py`, `playing.py`), clipping and the quick animatic reach it |

## The way in (smallest first; prove each before the next)
1. **A tilted camera for every place.** Ten of the twelve cameras look down; the kit has level ones only (`places.LevelCam`). Give it a tilt: for somebody `a` across, `d` away and `z` up, away along the lens = d cos b + (z - up) sin b,
   up the picture = (z - up) cos b - d sin b (b: the tilt, minus is down). `ppm` at chest height. `film_plan.level`, `seen` and `_framed` go through it and nothing else needs to know. No tilt written: the same picture dot for dot as now.
   People are drawn upright as today; camera 2 (41 degrees down) shows the tops of heads, which the flat people cannot do: say so, do not hide it.
2. **The room as one piece.** A kind that lays the kept picture (`commons_flat.room`: rgb, z, tz, the benches' own depths) on the page through the shot's framing and gives its distances to `cover.nearest` (`sets.ZBUF`), so a flat person drawn after it is hidden
   dot by dot by the kit's own way. Then `lay` and `ahead` are not needed. The laps on a bench: `world`/`cover` already know a seat (`own seat`): look before building.
3. **One still:** camera 3, the PM at the box, from a plan of ten lines, beside the same moment of animatic v6. It must look the same or better.
4. **The crowd as a piece,** cards kept as now.
5. **The test scene as a plan,** the same fourteen shots; old and new side by side, a still a shot; then its animatic through the shared render, timed against v6's.
6. **Out:** `commons_scene`'s old people and drawing, `commons_box`, `commons_pmq`, `commons_crowd`'s solid people, `commons_cast`, once nothing loads them (they stay in history).
Anything the plan has no words for (order papers waved, a shout from a bench, a palm on the box): a word in `film_plan.py` for every film, never code for this one.

## Who may change what tonight
- Heads, necks, beards, side views: the "Character head reference model" and "Beards" chats. Falls: its own. Unused files: the "Clear out" chat. This job: `commons_*`, `blocks_chamber.py`, `places.LevelCam`, `film_plan.py`'s camera part. Small commits; merge the main line before each push.

## Bounds
No new check or kit test. No final. No question to Sam unless a shot cannot come out as he approved it. Tell him at steps 3 and 5 with a picture. Cost: aim under 5% of a week; if step 3 is not right by 2%, stop and say what is in the way.

## Where things stand (25 Dec, chat 940eb8a0; overwrite at every handover)
- **Steps 1 to 5 done.** The test scene is an ordinary film: `source/commons.py`, `story/commons-plan.txt`, `story/commons-places.txt` (two lines: `ready: house of commons`, `cameras: ready`). Pictures sent to Sam 25 Dec: animations/commons-as-ordinary-place-pm.jpg (step 3), commons-as-ordinary-place-every-shot.jpg (step 5: all fourteen, before beside now).
- **The place:** `source/places_chamber.py` (its MAP: the room, the full benches, "stands here"), in `story/ready-places.txt`. The plan's metres are people's metres (the room 1/.85 bigger), so nobody is scaled. Distances are across the floor, not along the lens: an upright person has one distance, so benches hide people with no rule of their own.
- **New words any film has:** a camera's `tilt`; `cameras: ready`; `crowd:` (looks at, jeers, some rise, calm); `leans:`; `looks: reading`; `turns: left | right` (head side on); `holds: both paper`; `on the table .16` (how far out the hand lies); `arms:` while a hand lies on a thing goes to the gesture and back with no hop; a page laid in the lap.
- **Level cameras unchanged:** engine-proof and satire-template drawn by old and new code: the same dot for dot, but for ten dots in one picture (blocks_people.draw: the gaps in a hand laid over a thing are closed; the thing's ink used to show through).
- **Differences from v6, all small:** elbows a little wider at the box; the leader of shot 12 stands 6 cm nearer the floor's edge (the step hid the shoes); no shadows.
- **As before, not possible:** people from above (cameras 2 and 8 look down: heads' tops are not drawn).
- **Animatic v7** (animations/drafts/commons-scene-animatic-v7.mp4, 47.9 s, sent 25 Dec) through the shared render: 575 pictures in 19 minutes of drawing, plus 5 minutes of checks. v6's own time was never written down. Captions put on by `finish.burn_subtitles(commons, clean, out)`, not `finish.py`: that speeds a film up by a tenth, and these lengths are locked.
- **It stopped once:** a helper grew to 8 GB and was killed, and the render waited for ever. Cured in `places_chamber._draw_cards` (memory measured flat at .76 GB over five people), not yet run through a whole render. The shared render itself still waits for ever when a helper dies: `film_engine.render` (a Pool never notices).
- **Clipping check:** 43 lines on v7, all from taking the chamber for one solid box; `cover.piece` now knows a piece that lays its own dots (`laid`); looked at again on one picture (39.5 s): none. The solid-room check could not run: `placed.py` line 176 asks a camera for its `middle` and gets a tilted one.
- **Next, step 6 only (a fresh chat):** take out what nothing loads: `commons_flat.py`, `commons_scene.py`, `commons_box.py`, `commons_pmq.py`, `commons_crowd.py`, `commons_cast.py`. Still loading them today: `source/hand_jumps.py` (move it to `film_plan`'s own `state(t)`), `source/gown.py` lines 230 and 298, `source/kittests.py` lines 154 to 156 and the kit tests commons_people_all_their_own, commons_nobody_through_the_bench, commons_hands_never_jump, `source/commons_compare.py`. No new test: those three point at `places_chamber` and the plan, or go if the place makes the fault impossible. `commons_set.py` stays: it is the room.
- For whoever owns the heads: half of a head's 1.3 s (`blocks_face.Face._surface`) is worked out again in every process; kept on disk it would halve the start of every film.
