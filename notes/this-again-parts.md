# This Again…: who draws what (2 Jan 2027; Sam: "Open as many chats as you need.")

Read this page, then only: your shots in notes/this-again-beats.md (agreed by Sam; shots, order and cameras are locked), your rows in notes/this-again.md, and guides/satire.md "The look". The film: Trump and Hegseth start a war out of boredom the day before the Democrats take over Congress. **Sam wants to post TODAY:** first picture within the hour, no polishing past a clean second look.

| part | its page (you write it) | its files (nobody else edits them) |
|---|---|---|
| A. The two men and the Oval Office | notes/this-again-oval-job.md | source/blocks_trump.py, source/blocks_hegseth.py, source/toys.py, story/this_again-people.txt, the block `# place: oval` |
| B. Tehran in the morning; the desert and the MOAB | notes/this-again-iran-job.md | source/places_tehran.py, source/places_desert.py, blocks `# place: tehran`, `# place: desert` |
| C. The UAE air base and the Shahed swarm | notes/this-again-airbase-job.md | source/places_airbase.py, source/blocks_airbase.py, source/drone.py, block `# place: airbase` |
| D. Tel Aviv's interceptors; the Middle East from high up | notes/this-again-skies-job.md | source/places_telaviv.py, source/places_mideast.py, blocks `# place: telaviv`, `# place: mideast` |
| E. The Dubai street and everybody in it | notes/this-again-dubai-job.md | source/places_dubai.py, source/blocks_dubai.py, block `# place: dubai` |
| Main chat "This Again" | notes/this-again.md, -beats.md, -parts.md | story/this_again-plan.txt, source/this_again.py, the song, the joining, everything said to Sam |

Each part puts its own block in story/this_again-places.txt and touches no other part's block.

## True for every part
- **The newest kits** (Sam, 2 Jan: "Ensure you use the newest kits that contain yesterday's fixes"): start from today's main line, `claude/create-claude-md-oe8z4g`, and use the 1 January pieces where they fit (catalogue rows dated 1 and 2 Jan; `python3 source/catalogue.py find "..."`). Reuse what is built before drawing new: your rows say what is nearest.
- **House style first:** flat 2D, one flat colour a shape, one thin even line; settings and props straight, people with the gentle ripple; no gradient, glow or 3D. Light is hard-edged flat shapes. Blasts, fire, smoke: source/blast.py. Copy First Strike as finished (animations/first-strike-vertical.mp4).
- **From real photos:** links in references/this-again/sources.tsv (its first line fetches them into source/data/this-again-refs, the ONE folder git ignores for them; the rest of source/data is NOT ignored). **Never save a press photo in the project: it is public on GitHub;** add links to that list. News pages first, then source/photofind.py "WORDS" OUT_DIR; not Wikimedia. Real sizes in source/sizes.py after looking them up.
- **The page is tall,** 1080 x 1920. Faces and action inside x 60 to 900, y 310 to 1500. Cameras still unless the beats say otherwise. Look at phone size, then full size.
- **Drawings are functions of time from a seed;** every event's time is a number that can be passed in, because the cuts may shift by a beat. Write the seconds a drawing takes.
- **No blood. No real person but Trump and Hegseth. No logo, airline, shop or brand name. No joke that isn't in the brief.** War is drawn straight, never funny: the joke is the two men.
- Two goes at a critique, no third. A catalogue row for each new thing at the end.
- **Sam hears from the main chat only.** Ask him nothing, send him nothing; choose what is best and write it on your page.
- **Save as you go** to your branch and the main line, merging it first each time. A clash in a shared file: keep both sides.
- **When done:** "For the film" on your page (how to call each piece, its numbers, what it cannot do); one picture of each shot at 1080 x 1920 with the paper look, and a short small practice clip if it moves, in notes/this-again-pics/; push; then ONE short message to the main chat (send_message, session_01J1JB7XhMjKwYrmCmFDrZJL: it is waiting for it): done, the page, the pictures. Then stop.
- Cost: under 2% of a week each. `ledger.py appcost this-again COST_USD`. claude/children-kit is another job's branch: don't merge it.

## The shots (film seconds are a first guess; the song sets the cuts)
The song: bars of 1.5 s, beats every .375 s, from each montage shot's first drawing. Land hits on a beat. It builds from quiet all through shots 2 to 6; the deep bass lands on shot 7's first drawing.

| shot | film seconds | part | what has to fit in the tall frame |
|---|---|---|---|
| 1 | 0 to 5.5 | A | the desk across the lower half; Trump behind it, left of middle, slumped, only his eyes lifting to Hegseth, who sits on its right-hand corner (our right), higher than him, legs hanging, turned a little in; toy missile in one fist, the toy F-16 in the other making wide zooming arcs; his eyes stay on the missile; daylight in the windows; both faces big enough to read |
| 2 | 5.5 to 13 | B | 7.5 s. Central Tehran from a roof's height: a wide road with moving traffic low down, flat roofs and tower blocks, the snowy Alborz, soft gold morning. First strike at 1.5 s, traffic carries on about a second, then brakes; more at 3, 4.5, 5.25, 6, 6.75. Smoke stays. No people seen |
| 3 | 13 to 20.5 | B | 7.5 s. Flat desert, sun barely up, horizon at about a third from the bottom. Still for 1.5 s; flash; a white fireball climbs like a nuclear one (shape: the Central Command video); hard-edged light races over the scrub towards us; then the dust |
| 4 | 20.5 to 29.5 | C | 9 s. Just after sunrise: red alarm lights, runway, hangars, the warehouse near us, parked jets, Patriot launchers and tracer guns, 10 or so crew running. Specks on the sunrise (east) grow into a swarm coming at us; defences open up from 3 s; one drone through the warehouse roof at 6 s, then flame and dust out of its door AND out of the hole in the roof |
| 5 | 29.5 to 35.5 | D | 6 s. Before dawn, from a distance. STAGED FROM SAM'S OWN PHOTO: the "SAM'S OWN for shot 5" row of "References as checklists" in notes/this-again.md. The missiles move: they shoot up, twirl, hook over, and meet what is falling |
| 6 | 35.5 to 47.5 | E | 12 s. A Dubai street, early sun, glass towers, palms; on one side the ramp of an underground car park with a plain sign, SHELTER in English and Arabic. 12 to 16 people of every kind who lives there run to it, side on, as burning bits fall. 0 to 4: the run. At 4.5 a big jagged heavy piece lands on a running man: the piece and its dust hide him (no blood, no legs). 5 to 7.5: the British expat (invented: sunburnt, polo, shorts, flip-flops), nearer us, films it, really shocked. 7.5 to 12: two UAE security men run in straight past the fallen piece, punch him, kick him, he goes down; the phone skids away |
| 7 | 47.5 to 56.5 | D | 9 s. The Middle East from very high up, dawn light, coastlines true (open map data), no words: missiles cross both ways between Iran, and Israel and the US bases in the Gulf, a few, then dozens, then the whole map is arcs, with small flat blasts where they land |
| 8 | 56.5 to 61 | A | exactly shot 1's picture: same pose, toys, light. Trump: one small shrug on "Eh" |

Part B: shot 2's light, smoke and buildings come from Sam's own two photos of 2 Jan: the first two rows of "References as checklists" in notes/this-again.md.

Part C: shot 4's wall, wire, control tower, hangars and smoke come from Sam's own photo of 2 Jan: the "SAM'S OWN for shot 4" row of the same table.
