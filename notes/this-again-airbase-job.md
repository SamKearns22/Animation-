# This Again…: shot 4 (the UAE air base and the Shahed swarm), 2 Jan 2027: DONE

## For the film
One line in story/this_again-places.txt (`# place: airbase`, view `airbase`) draws the whole shot, its running crew too: the plan needs no people for it. Camera still.
- **`start 20.5`** in that line is the film second the shot begins: **move it with the cut.** `guns 3` and `strike 6` are seconds after that; moving `strike` moves the Patriots and the explosion with it.
- Files: source/places_airbase.py (the base and everything that happens), source/blocks_airbase.py (the crew; `RUNS` is who runs when and where), source/drone.py (`kind='shahed'`, the Cuban drone is unchanged).
- Tested through places.py at the film's own size (2160 x 3840): 1 to 2 s a drawing, plus about 30 s once to work out the runs. Not yet inside a film plan.

| seconds in | what happens (for the sound too) |
|---|---|
| 0 | red alarm lamps turning, five or six crew in sight, running; a few specks over the sun, more and more of them |
| 3 | the near tracer gun opens up; two more, far off, at 3.375 and 3.75. Drones burst about every .375 s from 3.6 to 9 |
| 3.75, 4.5, 5.25 | a Patriot leaves the launcher on the right; each hits a drone 1.35 s later |
| 6.0 | the drone goes in through the warehouse roof; the hole is seen alone for two drawings |
| 6.19 | flame and dust out of the door, flame and roof sheets out of the same hole |
| 6 to 8.5 | two of the crew dive and stay low, two stumble and run on |
| to 9 and after | the hole, the bent doors, the soot, both fires and the smoke stay; big drones pass over our heads. It can run past 9 s: about 10 s before the runners thin out |

## Pictures (notes/this-again-pics/)
shot4-airbase.jpg (6.9 s in, 1080 x 1920) and shot4-airbase-small.mp4 (9 s, silent).

## What I chose
- The warehouse faces us with its roof sloping towards us, so the roof, the hole and the door are all in one still picture.
- The drones are dark against the sunrise (one of the two in the museum photo is), true size: 3.5 m long.
- Everyone wears plain sand clothes, armour and helmets, or a yellow ground-crew vest: no badge, flag, name or maker's mark anywhere. Jets and launchers are unmarked too.
- Nobody is hit: the fire and dust stop short of everyone.

## Added from Sam's own photo (2 Jan, after the first version; the row "SAM'S OWN for shot 4" in notes/this-again.md)
- Added: a grey concrete wall with razor wire right across the foot of the picture; a long low line of sheds and arched hangars across the runway; two red and white masts; three small white vehicles; a pale runway.
- Changed: the tower is now round with a green glass top; the smoke climbs leaning to the right.
- The alarm lamps (2 Jan, a stranger took their beams for flags): now domed lamps whose red light sweeps round and falls on the roof, wall and ground. Same lamps, places and speed.
- The crew now run a little further from us, so the wall hides none of them. The door, the roof and the hole are clear of it.
- Left out: his hills and grass (flat sand there), and the dry weeds at the wall's foot, which is below the picture.

## Sam's note on the animatic (2 Jan): "the air defence vehicle that is firing hard rounds need more work ... made of rudimentary shapes. Look for reference?"
- Redrawn as a real machine: the **Centurion C-RAM**, the US Army's land version of the Phalanx, on its trailer (source/places_cram.py). Measured off a side-on photo; chart: references/this-again/cram-chart.png.
- It has its white radar drum, camera and radar horn, six barrels in an open steel cradle, ammunition drum, turntable, steps, dark green generator, cabinets, cables, legs, wheels, ladder.
- It swings up before it opens fire, then follows in small quick steps; the barrels spin, the flash flickers, the belt runs, thin smoke drifts off.
- **No empty cases drop:** the real gun takes them back into its drum.
- The far gun on the right is the same machine, small, mostly behind a jet's tail. The far gun on the left stands behind the warehouse: only its tracers show.
- Firing times are the same. Which gun goes after which drone was shared out again, so the near one fires up to the left and is seen from its side; the drones burst when and where they did.
- Why it was poor the first time: I had photos of this gun and drew it from memory of them, in plain boxes, without measuring.
- Also mended: one runner went through the gun's trailer at about 8 s; he now runs in front of it.

## What it cannot do
- Still camera only: a push-in would have to enlarge the finished picture.
- No sound made.
- The crew are about a twentieth of the picture's height: they read as running people, not as faces.
- The uniform is plain sand, not camouflage: a pattern that small would shimmer.

## Mended on the way
- source/places_parts.py did not load the Tehran and desert places, so the film's list of places would not open at all: the two lines are added, and all five places now load together.
