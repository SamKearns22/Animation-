# First Strike: Havana's yard at night, the drone and the school bus (28 Dec; one of five side chats)

Read notes/first-strike-parts.md first (rules for every part), then notes/first-strike-beats.md shots 1, 2 and 4; the words of a place: the top of source/places.py.
**State:** STARTED 28 Dec.

## What to draw
1. **The drone FIRST** (source/drone.py), because three other parts wait for it; push it the moment it is right. From references/first-strike/sam-4: a cream flying wing, long thin swept wings, a blunt body with a dark pointed nose, upright fins at the wing tips with a small round badge (our own simple star). Look up its real size. Flat drawings, one for each side the film sees: from behind and a little below, flying away from us (shot 1, from very big and close to a speck); side on and from a little above, both ways round, in flight (shot 2); on a trestle bench with its hatch open and wires out (shot 4). `draw(img, x, y, scale, side, bank, seed)` or near it: small and quick when tiny, since hundreds fly at once. Menacing in flight, homemade on the bench.
2. **`havana`, view `yard`** (source/places_havana.py), from sam-5: night, a still camera across black-green water. Left to right: two small white gabled sheds with worn lettering, a dark hill and palms, one tall yellow crane on a green base, a blue-sided shed, a long pale quay wall, two or three tired grey patrol ships with thin masts. Few lamps, hard-edged pools of light, reflections in the water. The big shed's doors stand open on a lit inside: a few drones on trestle benches, the "drone factory", big enough to read on a phone. Small, shabby and sleepy: this is the great threat. Big empty dark sky above.
3. **The school bus** (Sam's Y): parked at the yard's gate, lit by a lamp, plainly a school bus at phone size (at least 130 dots long). Look for what Havana's school buses really look like. Empty and still: NO children, no figures, no faces at the windows, before, during or after.
4. **Everything can be destroyed:** name each thing with its place in metres and its size in one list, and let each take a state (whole, hit, burning, gone) with its time; near the end nothing but fire, smoke and stumps is left, and the water takes the fire's colour in flat shapes. The missiles, blasts and fire come from source/swarm.py and source/blast.py (the practice chat: notes/first-strike-practice-job.md); join them when they reach the main line.

## Prove it
The drone's sheet beside sam-4; a still of the yard beside sam-5 with the checklist ticked; the yard at three stages: asleep, half gone, gone.

## For the film
**The drone: DONE and on the main line (28 Dec), `source/drone.py`; every word is in the MAP at its top.**
- `drone.draw(img, x, y, scale, side, bank, seed, t)`: x, y the dot its middle is at; scale dots to a metre there. It is 2.4 m across, so scale 400 fills the page and scale 4 is a speck.
- Sides: `'behind'` (shot 1), `'right'` and `'left'` (shot 2, the way it flies), `'front'`, or any `(turn, up)`; `turn=` bends it along a path, `climb=` its nose up. `near=` metres from our eye for one that fills the picture.
- `drone.many(img, items)` for a crowd, far to near: 400 in one drawing took 0.11 s. Its own rough line is on it, so it never crawls: do not put it through rustic.thing.
- `drone.nose(...)` is where a laser starts, `drone.under(...)` the two dots under its wings where a missile starts.
- `drone.bench(img, x, y, scale, seed, way, dark)`: the trestle bench with one in bits (the yard's shed; usable elsewhere).
- Chosen here: the badge is a cream star on brick red (on blue it read as the American air force's); a propeller at the back, which the photos do not show but it could not fly without; one in four is grey, as in the photo.
- Cannot do: break up. A hit one is the blast's job (source/blast.py).
