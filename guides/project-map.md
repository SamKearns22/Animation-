# Where everything is (made by `python3 source/projectmap.py`; never edited by hand)

Open the one file named; its first lines (MAP) list what is in it. For anything else: `python3 source/page.py find "plain words"` (or a code name).

**A new film**
- start one: `film_plan.py new NAME`: `source/film_plan.py`
- what every film shares: `source/film_engine.py`
- its steps, first to last: `source/kitfilm.py`

**People (flat, the house style)**
- put somebody in a picture: `source/blocks_people.py`
- how a flat person is drawn: `source/blocks_flat.py`
- faces: `source/blocks_face.py`
- talking lips: `source/blocks_speech.py`
- clothes: `source/blocks_wear.py`
- invented people: `source/blocks_folk.py`
- crowds: `source/blocks_crowd.py`
- seats and benches: `source/blocks_seats.py`

**Movement**
- recorded moves: `source/blocks_moves.py`
- falling over: `source/blocks_falls.py`
- getting down and up, climbing, running: `source/blocks_acts.py`
- sitting, standing about, holding: `source/blocks_poses.py`
- dancing: `source/blocks_dance.py`
- fights: `source/blocks_bouts.py`
- cloth in the hands: `source/blocks_fabric.py`

**Places and things**
- a place from a few plain lines: `source/places.py`
- a room built in 3D: `source/sets.py`
- the House of Commons: `source/commons_set.py`
- a new prop, from its photo: `source/propsheet.py`
- how big things are: `source/sizes.py`

**Clipping**
- who is in front (and nearest shows by itself): `source/cover.py`
- what goes into what, in metres: `source/world.py`
- a flat person as distances and solids: `source/flatsolid.py`
- nothing sent unchecked: `source/clipstamp.py`

**Other checks**
- before an animatic: `source/preflight.py`
- things that pop: `source/popcheck.py`
- what goes with a file when it is sent: `source/humancheck.py`
- is this them?: `source/nametest.py`
- a fresh eye: `source/critique.py`

**Sound and finishing**
- Sam's recordings: `source/voices.py`
- sound: effects, mixing, loudness: `source/audiokit.py`
- subtitles: `source/subtitles.py`
- the finishing step: `source/finish.py`
- finished films, kept: `source/freeze.py`

**Running the project**
- find code by plain words or by name: `source/page.py`
- start and end of a chat: `source/handover.py`
- what a chat or film cost: `source/ledger.py`
- kit tests: `source/kittests.py`
- this page: `source/projectmap.py`

**Not code:** the rules `guides/film-quality-rules.md`; the look `guides/satire.md`; what each stage reads `guides/job-packs.md`; every kit piece `guides/kit-catalogue.md`; live jobs `notes/next-jobs.md`; a film's notes `notes/FILM.md`; finished jobs `notes/archive/`.

**What the files are**
- A new film loads: 205 files, 106,456 lines.
- Run by name, or by a test: 42 files, 12,647 lines. Kit tests: 1 files, 282 lines.
- Neither (nothing in use loads it; a tool run by hand, or a candidate to delete): 22 files, 6,085 lines.
- Finished films' code is not in `source/`: it was deleted on 24 Dec and is in the project's history (how to look at one file: `guides/kit-catalogue.md`, "Things in finished films"); a film is drawn again only from its saved copy (`python3 source/freeze.py recut NAME`).
