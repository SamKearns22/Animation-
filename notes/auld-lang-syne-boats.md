# Auld Lang Syne, the small boat (round two, branch claude/auld-boats2; 31 Dec)

## Where it stands (31 Dec, round two)
- **The scene, 16.9167 s = 203 drawings** (story/auld_boats-plan.txt), song `auld-lang-syne-film` from 19.0833 s. The Patriot and one Muslim man from the dinghy are the scene. Danny Tommo is out everywhere.
  1. `leap` 0 to 2.83 s: the gang's own dark rib lies close behind the dinghy; The Patriot, then two of his men, crouch on her side, spring across and land; a fourth man stays aboard her. The travellers are frightened.
  2. `face` to 8.42 s: close, the two face to face. Fists up, he goes for him twice and stops short (3.5, 4.75 s); the man flinches, hands half up. From 6.3 s he falters, his fists come down (6.5 to 7.7); the man is puzzled, then hopeful.
  3. `hug` to 11.33 s: on "hand" he throws his arms round him; the man's eyes wide; from 9.65 s his arms close round The Patriot too, and he smiles and sings.
  4. `joy` to the end: arms round each other's shoulders, singing, swaying, a look at each other at 13.6 s; the others behind them singing, arms round one another.
- **Small clip:** animations/parts/auld-boats.mp4. **No full-size render has been made.**

## For the film
- Mouths: the gang from "hand" (8.42), the travellers join at "trusty friend" (9.92), everybody "And give a hand of thine". Nobody's mouth moves before 8.42 (`voice: over`). No sound effects.
- source/blocks_auld_boats.py: `jumps` (crouch, spring, land from the side of a boat behind), `starts` (a lunge that stops short, a flinch), `held` (a hug: one's arm laid over the other; a hand come round from behind), `_cap` (`flat: gang coat, cap R G B`: a prayer cap).
- The plan's own check still lists: the leapers "off the deck" at the cut (they stand on the rib: right), and arms round shoulders "6 to 8 cm short" (measured from people standing still; look at the picture).
- source/songs.py `whole`: a length whose samples rounded one short stopped the render; mended for every scene.
- Look at the plan's faults through `source/auld_boats.py` (its `stills` or `final` print them): `film_plan.py faults auld_boats` alone stops with an error.

## Choices made
- The man (`dina`): thirties, short boxed beard, plain white knitted prayer cap, life jacket; played straight. The other travellers as before, never the joke.
- The Patriot keeps his balaclava: his feelings are in his eyes, brows, fists and body.
