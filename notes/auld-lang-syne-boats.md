# Auld Lang Syne, shot 5, the small boat (branch claude/auld-boats; finished 31 Dec on the second account)

## Where it stands (31 Dec)
- **The scene, 12.0000 s = 144 drawings** (story/auld_boats-plan.txt), all in the travellers' own dinghy at sea, never the beach:
  1. `land` 0 to 2.0 s: twelve travellers sat in the boat; Danny, The Patriot and the seven men drop in from above, one after another, fists up, scowling; the boat dips under each of them; the travellers are frightened.
  2. `threat` to 3.33 s: closer. The Patriot from the left and Danny from the right, fists up; the father holds his boy.
  3. `hug` to 5.25 s: on the word "hand" they throw themselves on the father and the grey-haired man and hug them; the others' arms go round the rest; shock turns to smiles, one after another.
  4. `joy` to 12 s: the whole boat, 21 people in three rows, arms round shoulders, singing and swaying to the beat, a slow push in.
- **Picture:** notes/auld-lang-syne-pics/boats-group.jpg (about 9.3 s, 1080 x 1920). **Small clip:** animations/parts/auld-boats.mp4.
- **Views:** front on, but The Patriot and Danny side on while they land, threaten and hug.

## For the film
- Seconds a drawing, on its own: about 13 to 26 at 1080 x 1920. **No full-size render has been made.**
- The first 3.33 s nobody's mouth moves (`voice: over`): the song's "And here's" plays over the gang landing. The gang sing from "a hand", the travellers join at "my trusty friend", everybody sings "And give a hand of thine".
- The clip has no sound effects (no thuds): the song's chat lays the one track.
- The leaps, the lunge, the boat's dips, the sway of people sat down and the arms round shoulders in a crowd are in source/blocks_auld_boats.py ("the crowded boat"), called from source/auld_boats.py. So look at the plan's faults through `source/auld_boats.py` (its `stills` or `final` print them): `film_plan.py faults auld_boats` alone stops with an error, because two people each with an arm round the other wait for each other.
- Still drawn and unused here: the shingle beach at dusk (place `beach`), and the first pictures boats-near, -people, -atsea.

## Choices made
- Two helmets, four life jackets on the gang; no religious dress (not in the brief); PP badge on the gang's left sleeve. The travellers are ordinary, frightened, then happy: never the joke.
- They drop from above with no boat of their own in sight: "landing suddenly" is the joke, played straight.
