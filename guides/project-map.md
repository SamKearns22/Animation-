# Where everything is (made by `python3 source/projectmap.py`; never edited by hand)

Open the one file named; its first lines (MAP) list what is in it. For anything else: `python3 source/page.py FILM find "plain words"`.

**A new film**
- start one: copy this: `source/satire_template.py`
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
- falls, rolls, running: `source/blocks_acts.py`
- sitting, standing about, holding: `source/blocks_poses.py`
- dancing: `source/blocks_dance.py`
- fights: `source/blocks_bouts.py`
- cloth in the hands: `source/blocks_fabric.py`

**Places and things**
- a place from a few plain lines: `source/places.py`
- a room built in 3D: `source/sets.py`
- the House of Commons: `source/commons_set.py`
- a new prop, from its photo: `source/propsheet.py`

**Clipping**
- who is in front (and nearest shows by itself): `source/cover.py`
- what goes into what, in metres: `source/world.py`
- a flat person as distances and solids: `source/flatsolid.py`
- nothing sent unchecked: `source/clipstamp.py`

**Other checks**
- before an animatic: `source/preflight.py`
- things that pop: `source/popcheck.py`
- bodies: `source/humancheck.py`
- is this them?: `source/nametest.py`
- a fresh eye: `source/critique.py`

**Sound and finishing**
- Sam's recordings: `source/voices.py`
- sound: `source/audiokit.py`
- subtitles: `source/subtitles.py`
- the finishing step: `source/finish.py`
- finished films, kept: `source/freeze.py`

**Running the project**
- find code by plain words: `source/page.py`
- start and end of a chat: `source/handover.py`
- cost: `source/ledger.py`
- kit tests: `source/kittests.py`
- are the tools still working: `source/toolhealth.py`
- this page: `source/projectmap.py`

**Not code:** the rules `guides/film-quality-rules.md`; the look `guides/satire.md`; what each stage reads `guides/job-packs.md`; every kit piece `guides/kit-catalogue.md`; live jobs `notes/next-jobs.md`; a film's notes `notes/FILM.md`; finished jobs `notes/archive/`.

**What the files are**
- A new film loads: 279 files, 148,888 lines.
- Run by name, or by a test: 70 files, 30,446 lines. Kit tests: 23 files, 19,747 lines.
- Finished films' own, no new film loads them: 75 files, 45,855 lines. Loaded by nothing in use: 51 files, 17,173 lines.
- Searches (the Grep tool, ripgrep) skip those last two and old records (`.ignore`). To search one, name it: a named file or folder is always searched, or add `--no-ignore`.
- Finished films' code a new film still drags in: ad_vanced_notice_cast, blessed, blessed_cast, blessed_checks, blessed_jury, blessed_sets, blessed_walliams, brexit_is_done, brexit_is_done_action, coplifting, coplifting_cast, coplifting_grab, coplifting_work, midterminal_cast, mossad, mossad_audio, patriots5_cast, patriots5_tower, press_secretary, remakes_cast, remakes_creatures, remakes_sets, traitors_cast.
