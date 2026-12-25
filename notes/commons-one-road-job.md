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

## Where things stand (25 Dec, chat 6365806a; overwrite at every handover)
- **DONE, all six steps.** The test scene is an ordinary film: `source/commons.py`, `story/commons-plan.txt`, `story/commons-places.txt`. The place: `source/places_chamber.py` (its MAP), room drawn by `source/commons_set.py`. Waits only for Sam's word on animatic v7 (animations/drafts/commons-scene-animatic-v7.mp4), then a script.
- **Step 6, out (2,900 lines; last save fc6bc87a5: `git show fc6bc87a5:source/NAME.py`):** commons_flat, commons_scene, commons_box, commons_pmq, commons_crowd, commons_cast; commons_compare (the room beside the TV stills, with the old crowd); the kit test of the old solid crowd (crowd_mix_sits_on_the_bench); three practice scripts in notes/learn/commons-kit. The other three kit tests the page named were already gone.
- **Moved:** `source/hand_jumps.py FILM [LIMIT] [SHOTS]` reads any film's plan. `source/gown.py` takes the Speaker from the people file; nothing loads gown.py now but itself (the old solid gown; blocks_chamber draws the flat one): for whoever clears the old solid people.
- **Proof:** `film_plan.py faults commons` the same lines as before; stills at 4.65, 14.2, 27.15 and 40.55 s the same dot for dot (room and cameras drawn afresh); hand_jumps on shots order, vibes, speaker: none; a short satire_template render through the new helpers, checks and all: clean. Kit tests: 1 passes, knee_one_shape red as it already was on 24 Dec.
- **A killed helper stops the render** (`film_engine.Helpers`, also under the two clipping checks and the what-changed look): tried by killing one: stopped and said so within half a second in a real render, nothing left running. It was a Pool, which never notices.
- **The solid-room check reads a tilted camera** (`world._view`, `world._flat_world`: a places view says its tilt in degrees and its middle's row as `horizon`; placed.py wanted radians and `middle`). Tried at 39.5 and 14.2 s: it runs, finds nothing, and has the hands within 2 to 7 cm of where they are drawn. Not yet run over the whole scene.
- **As before, not possible:** people from above (cameras 2 and 8 look down: heads' tops are not drawn).
- **Captions** by `finish.burn_subtitles(commons, clean, out)`, not `finish.py`: that speeds a film up by a tenth, and these lengths are locked.
- For whoever owns the heads: half of a head's 1.3 s (`blocks_face.Face._surface`) is worked out again in every process; kept on disk it would halve the start of every film.
