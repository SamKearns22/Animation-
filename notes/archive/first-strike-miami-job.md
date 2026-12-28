# First Strike: Miami from the water and from the air (28 Dec; one of five side chats)

Read notes/first-strike-parts.md first (rules for every part), then notes/first-strike-beats.md shots 1 and 2; research/crowds-and-big-action.md lessons F1, F3, F8, F9; the words of a place: the top of source/places.py. These are two of the film's three showstoppers: the city must be known as Miami at a glance.
**State:** DONE 28 Dec: both views, whole and destroyed, in the film's places file.

## What to draw (source/places_miami.py)
1. **`miami bay`, view `bay`** (shot 1), from references/first-strike/sam-1: still, near the water. Wide sky, deep blue above to pale pink low down in a few flat torn bands; a skyline of about 14 towers that fit the tall page, each its own height, colour, windows and top, the ones a local would know (the tallest pale glass one, the slim dark brown one beside it, the white slab with the orange zigzag at its foot, the stepped cream ones); a low dark strip of palms and trees; then the bay, the bottom third, that really shimmers: flat flakes of light that come and go, the towers' broken reflections in it. Sky left empty enough to fill with drones.
2. **`miami air`, view `air`** (shot 2), from sam-2 and sam-3: about 150 m up, level, sliding steadily to the right for ten seconds, against a pink and blue MORNING sky. Flat layers that each slide at their own true speed: sky and cloud; the bay with its bridge and far shore; far towers; middle ranks; near roofs (pools, tennis courts, plant, helipads) with streets, palms and parked cars between. Enough city drawn that nothing repeats and no edge shows. No people.
3. **Everything can be destroyed.** source/towers.py and source/blast.py (the practice chat is making them now: notes/first-strike-practice-job.md) make a tower break and fall and a street burn. Give every tower and street a name, its place in metres and its size in one list (`city(view)`), and let each take a state: whole, hit at a height, broken, fallen, burning, with the time it happened. Draw the whole city first; when their files reach the main line, join them: by the shot's last second nearly nothing stands, a jagged, burning, smoking skyline, still sliding by. If their building and yours do not fit each other, make yours fit theirs and say so on your page.
4. Leave room for the drones (source/drone.py, the Havana chat) and their tiny blue lasers and missiles: say on your page where the sea is and which towers face it.

## Prove it
Stills of both views beside Sam's photos with the checklists ticked; a 3-second clip of the water; a 5-second clip of the slide.

## For the film
**Pictures:** notes/first-strike-pics/miami-bay.jpg, miami-air.jpg, miami-raid.jpg (the same city at 9.5 s). **Clips:** animations/first-strike-miami-water.mp4 (3 s), -slide.mp4 (5 s), -raid.mp4 (9.6 s, the whole of shot 2 with no drones yet).

**It is already in story/first_strike-places.txt:** `bay` and `air` are one line each (`miami: ...`), and `air` says `raid yes`. What first_strike.py must set, once, before anything is drawn:
```
import places_miami as M, miami_hit
M.START['bay'], M.START['air'] = 0., SHOT_2_START        # each view's clock starts with its shot; without it the slide is in the wrong place
M.RAID['air'] = miami_hit.attack('air', first=.9, tallest=2.5, last=7.1, end=9.6)      # the shot's own seconds; tallest: on "entire east coast"; end: the shot's length
M.THINGS['bay'] = [...]; M.THINGS['air'] = [...]         # drones, missiles, lasers: anything with items(blast.View, shot seconds), as swarm.Swarm is. Each is laid among the towers at its own distance
```
- **Same metres and camera as blast.py and swarm.py** (x right, up, away). `M.view_of(M.lens('air', t))` is the View at t: hand it to Swarm as view.
- **Where to aim:** `M.RAID['air'].targets` is [(when, (x, up, away), name)], about 280, in order. A drone's laser or missile that arrives there at `when` meets the burst that is already drawn; add no Burst of your own.
- **Cameras:** bay: 2.5 m up, horizon at 1236, lens 2376, towers 860 to 1200 m away, sky empty above y 470 (tallest tower's top). air: 150 m up, horizon at 640, lens 1200, sliding right 23 m/s from x 58 (so near things cross the page in about 8 s, far ones hardly move).
- **The sea is on the right** and behind: `M.coast(away)` is where the land stops. Towers that face it: navy tower, white round, stepped cream, point white, point cream, point pink. Drones from the sea come in from x 500 and more, 400 to 1500 m away, 60 to 250 m up.
- **The raid:** the first three hits are big and in the open (navy tower, stepped cream, white round), then faster and faster; the tallest leans left; near roofs go as they pass the middle; streets, parks and car parks burn; the far beach across the bay burns too ("the entire east coast"). By 9.5 s only burning stumps and smoke. Cars pull up. No people anywhere.
- **One tower on its own:** `miami_hit.Hit(tower, view).strike(t, up, how, fall)`; `M.city(view)` is the list of names, places and sizes. Whole, hit, broken, fallen, burning all come from that one time. The bay can be raided too (`attack('bay')`), not needed or looked at.
- **Seconds a drawing takes** (1080 page): bay .12, air .35 whole, about 1 at the height of the raid; the paper look adds 2. Working out the raid: 1.5 s, once.
- **How the shared falls were joined:** a tower stays my own drawing until it is hit; its stump is that drawing cut along the break; the falling pieces are towers.py's with my windows on them. Dust and smoke from towers.py are thinned (a whole city hid itself).
- **The rough line:** the air view cuts its own edges and keeps the set's page-wide wobble off (`own_line`): that wobble stays on the page, and walls would ripple as they slid past.
- **What it cannot do:** neighbours do not shake when a tower falls beside them, and a falling top can pass in front of one that still stands; the slide is steady only (no other camera move); no zoom has been tried. The film's own stills could not be run yet (the plan had no `people:` line for shot 1); the places file was painted through places.paint_with instead, at 1080 and 2160 wide, with a swarm of missiles joined in, and came out right.
- **Learned:** practice.clip keeps its pictures in one store for every clip: two clips made one after the other shared pictures (the slide began with the water). Give each its own FILM_CACHE folder.

## The checklists (sam-1 to sam-3)
| photo | matches | does not |
|---|---|---|
| sam-1 | eye level over blue water; low dark strip of palms; tallest pale glass just right of the slim dark brown one with its orange patch; white slab with the orange zigzag at its foot; cream and orange blocks, navy glass, round-fronted white one; uneven heights; deep blue sky to pale pink | 27 towers, squeezed closer together for the tall page; water is the bottom third, not a quarter (the brief asked) |
| sam-2 | bay with moored and moving yachts, low bridge to an island, far shore, palms along the water, curved white block near the point | the point is part of the shore, not a rounded tip; the curved block is small and mostly hidden |
| sam-3 | shore curving away, sea on the right, cream and glass ranks, blue courts, car parks, sea-wall path, streets between, pink and blue sky | morning, so pink and peach, not deep orange |
Tallest tower: 252 m to its roof, 265 to its tip (Panorama Tower, looked up 28 Dec); ours 252 to 262.

- **Branches the start listed,** other films' own jobs, not merged: claude/dumbsday-v2-beards, freeze/dumbsday-v2, claude/dumbsday-v2-final (Dumbsday V2), claude/patriots-2-new-chat5 (The Patriots 2).
