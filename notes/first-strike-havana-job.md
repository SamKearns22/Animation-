# First Strike: Havana's yard at night, the drone and the school bus (28 Dec; one of five side chats)

Read notes/first-strike-parts.md first (rules for every part), then notes/first-strike-beats.md shots 1, 2 and 4; the words of a place: the top of source/places.py.
**State:** DONE 28 Dec: the drone, the yard, the bus and the yard's end, all on the main line. Pictures: notes/first-strike-pics/drone-sheet.jpg, havana-yard.jpg (1080 x 1920, asleep), havana-stages.jpg (asleep, half gone, gone, beside Sam's photo).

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
- **In the swarm (tried, 28 Dec: 319 at once, 0.12 s):** shot 1 `swarm.Swarm(3, targets far off and high, when, sides=dict(over=1), view=V, flight=(3., 4.4), size=drone.LONG, weave=1.5, trail=None, thing=drone.flyer(14))`; shot 2 `sides=dict(right=1), flight=(2., 3.), leave=True, thing=drone.flyer(-24)`. They turn, climb and lean along their own paths. `when` counts arrivals, so the first is seen a flight's length (3 to 4.4 s) before its number. Picture: notes/first-strike-pics/drone-swarm.jpg (shot 1's above, shot 2's below).
- Chosen here: the badge is a cream star on brick red (on blue it read as the American air force's); a propeller at the back, which the photos do not show but it could not fly without; one in four is grey, as in the photo.
- Cannot do: break up. A hit one is the blast's job (source/blast.py).

**The yard: `source/places_havana.py`, view `yard` of `# place: havana`** (that block is the one list of what stands where, in metres). Every word is in the MAP at its top.
```
import places_havana as Y
Y.strike(t0)            # once, when the film is loaded: the first missile lands at t0, FILM seconds. Eleven by t0 + 3.0, ninety by t0 + 5.4, 430 by t0 + 13 (long=, count=)
def extra(t):           # in shot 4 only
    return Y.extra(t)   # missiles, blasts, fire and smoke, sliced by distance so they go between the yard's own pieces
```
- Order: the drone shed, the crane (its jib drops), then the rest; all of it is stumps by about t0 + 7, and the missiles go on landing on rubble and in the water until t0 + long. The fires burn on for ever after.
- Each thing breaks when its own missile lands: `Y.HITS`, `Y.state(name, t)`. The bus is hit about t0 + 2.6, so it is seen whole through all of line 4. For sounds, `Y.strike` returns the swarm: `.arrivals` is [(seconds, place, number)].
- Not calling strike leaves the yard asleep. `Y.begin(t0)` is the destruction without missiles.
- The bus: Havana's own Giron school bus, 8.2 m (about 215 dots long), black band lettered TRANSPORTE ESCOLAR. Empty, plain dark glass, and nothing of anybody at any stage.
- Seconds a drawing (2160 page, before the paper): 0.5 asleep, 1.2 at the height of it.
- Chosen here: the blue shed of the photo IS the drone factory; TALLER 3 and ZONA NAVAL in worn paint, ASTILLERO mostly hidden by the bus (plain Spanish for workshop, naval zone, shipyard); two drones hung on the wall over the three on benches, so that "drones" reads on a phone; a lamp at the gate shines on the bus.
- Cannot do: another camera (they are flat cut-outs, for this still view only); a moving bus or ship.
- **For any place that moves by itself (Miami's water too):** places._still cannot see that a piece reads the time under this Python (3.13), and shows its first drawing for ever. Put `still=False` in the piece's @kind or @piece line, as here. Not mended in places.py: it is shared.
- Tried in motion as a practice clip (11 s, 12 a second); not yet through the film's own plan.

## sam-4 and sam-5, ticked
sam-4: cream one-piece wing Y; long thin swept wings Y; blunt body, dark pointed nose Y; open hatch, wires Y; tip fins, round badge Y (our star); a grey one Y (one in four, and on the wall); white foam block on a bench Y.
sam-5: across dark green water Y; long pale quay wall Y; grey patrol ships with masts Y (two, and a rusty launch); tall yellow jib crane, green base, left of the middle, leaning left Y; blue shed Y; two small white gabled sheds, worn lettering, on the left Y; dark hill and palms Y; dark smoke-grey sky Y.
