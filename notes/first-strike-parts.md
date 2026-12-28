# First Strike: who draws what (28 Dec; Sam: "Proceed to open multiple chats to speed up the work.")

Read this page, then your own. The film: a satire of the US strike on a Havana naval yard. What happens in each shot: notes/first-strike-beats.md (agreed by Sam; shots, order and cameras are locked). What we draw and don't: notes/first-strike.md "What we draw".

| part | chat's page | its files (nobody else edits them) |
|---|---|---|
| falling tower, missile swarm, blasts and fire | first-strike-practice-job.md | source/swarm.py, source/blast.py, source/towers.py |
| Pete Hegseth, his clothes, his two toys, his two joys | first-strike-hegseth-job.md | references/faces/hegseth/, source/blocks_hegseth.py, source/toys.py, story/first_strike-people.txt |
| the Pentagon press room and the reporters' backs | first-strike-pressroom-job.md | source/places_pressroom.py, source/blocks_reporters.py, the block `# place: press` in story/first_strike-places.txt |
| Miami, from the water and from the air | first-strike-miami-job.md | source/places_miami.py, the blocks `# place: miami bay` and `# place: miami air` |
| Havana's yard at night, the drone, the school bus | first-strike-havana-job.md | source/places_havana.py, source/drone.py, the block `# place: havana` |
| acting notes, plan, sounds, joining it all, everything said to Sam | the main chat, "First Strike satire screenplay" | notes/first-strike*.md (but your own page is yours), story/first_strike-plan.txt, source/first_strike.py |

## True for every part
- **All drawn from scratch** (Sam, 28 Dec: "I'd build all assets from scratch as you are on a better setting and model for it now."). Do not copy or call an older drawing of the thing. Shared as they are: the engine, places.py's language and its Fr drawing pen, the house way a body, a head and a talking mouth are drawn, rustic.py, practice.py.
- **House style first:** guides/satire.md "The look". Flat 2D, one flat colour a shape, one thin even line, no gradient, no glow, no shading but one hard-edged flat shape, no 3D.
- **From real photos:** Sam's seven are in references/first-strike/ (what each shows is a checklist in notes/first-strike.md "References as checklists": tick yours). Find more where a side is missing (guides/job-packs.md, "Reference photos"); real sizes go in source/sizes.py after looking them up.
- **Drawings are functions of time from a seed,** so any one drawing can be made alone: the engine draws frames out of order. Quick: write the seconds a drawing takes on your page.
- **The page is tall,** 1080 x 1920. Faces, action and captions stay inside x 60 to 900, y 310 to 1500; captions sit at about y 1300 to 1450. Look at everything at phone size, then full size.
- **Rules:** 3, 97, 104 (looked up in guides/film-quality-rules.md). Two goes at a critique, no third. A catalogue row for each new thing at the end.
- **Sam hears from the main chat only.** Ask him nothing and send him nothing unless you are truly stuck on your own drawing; choose what is best and write the choice on your page. He should not have five chats to read.
- **Save as you go:** your branch and the main line (`claude/create-claude-md-oe8z4g`), merging it first each time; touch only your own files. A clash in a shared file: keep both sides.
- **When done:** fill in "For the film" on your page (how to call each piece, its numbers, what it cannot do), save one picture of it at 1080 x 1920 with the paper look in notes/first-strike-pics/, push, then send the main chat ONE short message (send_message, session_01GznaARSSCywqviTcayxCWA): done, the page, the picture. It is waiting for it. Then stop.
- Branches the start lists (Dumbsday V2, The Patriots 2) are other films' jobs: don't merge them.
- **Cost:** aim under 3% of a week each. Ledger: `ledger.py appcost first-strike COST_USD`, under the film.

## The shots, with their cameras' jobs (seconds are a first guess; the voice will set them)
| shot | seconds | place and view | what has to fit in the tall frame |
|---|---|---|---|
| 1 | 0 to 6.5 | `miami bay`, view `bay` | still camera near the water: sky the top third and more (it fills with drones), towers in the middle, glittering water below; drones come from beside the camera and fly away from us |
| 2 | 6.5 to 16 | `miami air`, view `air` | the camera slides steadily to the right for the whole shot, level, about 150 m up; far towers and bay, middle ranks, near roofs and streets, top to bottom; drones come from the sea on the right |
| 3 | 16 to 20.5 | `press`, view `podium` | him front on from the hips up behind the lectern, about 1.5 m of the room across the picture at him; both hands and a toy's whole swoop in the picture; backs of heads along the bottom |
| 4 | 20.5 to 33 | `havana`, view `yard` | still camera across black water: big dark sky (missiles from every side), the yard in the middle, dark water below that takes the fire's colour |
| 5 | 33 to 39 | `press`, view `podium` | exactly shot 3's camera |
