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

## Where things stand
- The tilt's arithmetic (step 1) tried on the test scene's cameras, five points a shot, 13 of the 14 shots: the same as commons_scene.shot_cam's own to a millionth of a dot (24 Dec). Nothing built.
