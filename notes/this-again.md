# Notes for this-again (one file, numbered; mark each done as it is fixed)


## Where things stand (the ONE handover, 15 lines at most: overwrite it at every stage switch; move the old one to notes/archive/FILM-handovers.md)
- **Rules that bite next:** 3, 70, 104. Sam, 2 Jan 11:55: "The laps are finished. Not going for a hook text. Once everything in, go for final render, sonnet chat." That is his clear Y for the final; nothing is left to ask him
- **Done:** everything is in the plan: his notes of rounds 1 and 2, the desert he passed, the louder piano, the finished laps (merged from claude/magical-thompson-api6wc; passed by him there: "That looks so, so much better"). Shots 1 and 8 redrawn small with the laps and looked at
- **Next (Sonnet, low: a routine render from a finished plan):** the final. In the background: `nohup python3 source/this_again.py final source/data/this_again-clean.mp4 > /tmp/final.log 2>&1 &` (no --small, no --span). See frames moving within 2 minutes; tell Sam 25, 50 and 75% in one line each. If it dies, start the same command again: drawn pictures are kept. Then `python3 source/finish.py source/data/this_again-clean.mp4 animations/this-again-vertical.mp4 --film this_again` and look at one sheet: every cut (0, 6.25, 13.75, 21.25, 30.25, 36.25, 45.25, 54.25, 59 s), every subtitle, and the size (1080x1920, 59 s)
- **The final is with** session_01J1JB7Yg3dRCo9F2RBEcFf2 ("This Again… final render"), opened 2 Jan 12:12 UTC; do not open it again. It is the film's main chat now; the chat before it is finished
- **NEW, Sam's Y, 2 Jan 12:21: Trump's redrawn face goes into this final** (references/faces/trump/trace.py on the main line; notes/this-again-oval-job.md, last section). Only the two Oval Office scenes change, and session_01GznaAS9V1vJnciTz5Ut9M1 is drawing both at full size now: `animations/parts/this-again-oval-1.mp4` (from 0 s) and `this-again-oval-8.mp4` (from 54.25 s), on the main line as soon as they are drawn and looked at. **So: let your render run on as it is, redraw nothing; then** `python3 source/splice.py source/data/this_again-clean.mp4 source/data/this_again-clean-face.mp4 0:animations/parts/this-again-oval-1.mp4 54.25:animations/parts/this-again-oval-8.mp4`, **then finish.py on that file.** Do not send Sam the film with the old face. Clips not there yet when yours is done: fetch again, they are minutes away
- **Draw nothing, change nothing:** a fault goes to Sam in one line, with what it is and when
- **Send Sam:** the film in the chat; the caption's credit line, needed by the song's licence: 'Nightfall' by Scott Buckley - released under CC-BY 4.0. www.scottbuckley.com.au ; and one line: "Democrats take Congress tomorrow" is true only if it is posted on 2 January (Washington time); the news was looked at again at midday, 2 Jan: strikes going on, no ceasefire
- **No Hook Text** (his choice). The plan's "trump does nothing while hegseth says it" is meant: he is listless, and Sam passed it
- **Read:** this block only
- **For Claude:** the automatic clipping check cannot read the people of Dubai or the air base: say so on the Checks line; both were looked at by eye. Branch claude/children-kit is another job's, not merged

## Plan extras (rules 24, 26, 28, 100): one row per person, set, prop, pose and move in the brief
KNOWN (its catalogue row) or NEW (drawn alone and looked at before the cast sheet). A prop's cell starts "NEW prop" or "KNOWN prop", one prop a row, reused ones too; once built, a NEW prop's cell names every function that draws it:
"NEW prop, drawn in MODULE.function, ...". "Real size; drawn at": its kind in source/sizes.py (add it after looking it up) and the size it is drawn at, or "1x"; "-" if not a prop. Another size than life needs Sam's own words in the cell.
A film made from its words fills in its props by itself, with their real sizes (`source/proprows.py`, whenever its plan is looked at or it is drawn): write only the rows it cannot know, and answer the ones it marks `?`.
Eyelines, holds, every sound effect and every bleeped word are listed under the table. No prices (Sam, 23 Dec).

| thing, build or risky move | KNOWN (where) or NEW | real size; drawn at (props) | why (3D? parts the camera sees) | stage |
|---|---|---|---|---|
| press flag, 2 of them | set piece, drawn in places_pressroom.press_flag | press flag; 1x | photo references/first-strike/sam-7-hegseth-podium-pointing.jpg; put in by film_plan | drawn |
| the tall chair | set piece, drawn in places_auld_trump.oval_chair | oval chair; 1x | photo references/midterminal/oval-1-desk-gold.jpg; put in by film_plan | drawn |
| the desk | set piece, drawn in places_auld_trump.oval_desk | oval desk; 1x | photo references/midterminal/oval-1-desk-gold.jpg; put in by film_plan | drawn |

Shot board sent: (rule 11: `rough.py board FILM OUT.jpg`, send it, then `rough.py sent FILM OUT.jpg --delivered --board`)

## The brief as a checklist: every detail of Sam's brief and notes, ticked before the first animatic
| # | from the brief or a note (copied word for word: wording, asterisk and bleep counts, positions, colours, props) | done? |
|---|------|------|
| 1 | Film Title: This Again… |      |
| 2 | The satire: Trump is nonchalantly starting massive conflicts due to the timing of the blue wave |      |
| 3 | SHOT 1. Trump sits at the White House desk, a little slumped, eyes up at Hegseth |      |
| 4 | SHOT 1. Hegseth sits on the right side of the desk playing with his toys from First Strike |      |
| 5 | SHOT 1. Hegseth’s concentration is on the movements of the missile whilst he manoeuvres the plane in zooming, sweeping arcs. |      |
| 6 | SHOT 1, line 1, Hegseth: "Hey, Democrats get in tomorrow. What do you want to do today?" |      |
| 7 | Cut to this montage with the piano music in the background (Nightfall: "Nightfall is great.") |      |
| 8 | SHOT 2. Air strikes falling amongst the centre of Tehran. It is morning. Traffic moves amongst the city. We don’t see any casualties. |      |
| 9 | SHOT 3. A flat desert expanse, Iran, the sun’s light barely touching the world. There is a bright flash as the MOAB hits in the distance. |      |
| 10 | SHOT 3. A white flame, almost like a nuclear fireball, rises into the air, illuminating the scrub and the wasteland. |      |
| 11 | SHOT 4. An airbase in UAE in red alert as swarms of shahed drones appear on the east horizon and barrel towards it. |      |
| 12 | SHOT 4. Anti air defences light up, people run about |      |
| 13 | SHOT 4. a warehouse is struck and explodes, vomiting flame and dust from its hangar mouth and the hole in the roof the drone created. |      |
| 14 | SHOT 5. A distance shot of Tel Aviv as iron drone missiles shoot, twirling, into the air, to intercept falling Iranian missiles. ("iron drone": Iron Dome) |      |
| 15 | SHOT 6. Citizens in Dubai run into an inner-city bomb shelter as debris falls from the sky. |      |
| 16 | SHOT 6. A sharp and heavy piece of debris crushes a running man |      |
| 17 | SHOT 6. a British expat films the whole thing, shocked, on his phone. |      |
| 18 | SHOT 6. Security forces enter the scene and punch and kick him to the ground. |      |
| 19 | SHOT 6. (The satire: you are not allowed to film the war in Saudi Arabia) (Dubai is in the UAE: asked Sam) |      |
| 20 | SHOT 7. A zoomed out expanse of the Middle East as missiles are exchanged between US bases and Israel, and Iran. |      |
| 21 | SHOT 7. The music culminates with urgency. |      |
| 22 | SHOT 8. Back to the White House. Nothing has changed. |      |
| 23 | SHOT 8, line 2, Trump: "Eh. Let’s just have a normal day." |      |
| 24 | Open as many chats as you need. |      |
| 25 | Research the references extensively for these scenes from today's images of the Iran-US conflict and from the initial 2026 conflict. |      |
| 26 | Ensure you use the newest kits that contain yesterday's fixes |      |

## References as checklists: what each photo shows, and whether ours matches (compare.py)
| reference | what it shows (count, colours, positions, facing, brands, proportions) | ours matches? |
|---|------|------|
| **SAM'S OWN for shot 4** (2 Jan, "Drone strike on Qatar US base"; a press photo, so not saved here). What an air base looks like from outside its wall. Places are shares of the picture, across then down | Pale day sky, thin cloud. NEAR: a wall of plain grey concrete slabs right across the bottom (.78 to 1 down), coils of razor wire along its top on dark posts that lean outward, dry weeds at its foot. Then dry yellow-brown ground, a pale runway straight across (.64 to .68), three small white vehicles on it. FAR SIDE: a long low line of sand-coloured sheds and arched hangars (.28 to .85 across, .56 to .62 down), dark open mouths on a few; a tall round sand-coloured control tower with a green glass top (.21, .47 to .6); two red and white lattice masts (.72, .74) and thinner poles. SMOKE: one dark grey column from behind the sheds (.33, .57), lumpy, leaning to the right and widening to its top (.66, .1). NOT COPIED: the hills and the grassy field. The Gulf bases are flat sand, and the hills suggest this photo was taken somewhere else (perhaps northern Iraq: not checked) | |
| **SAM'S OWN for shot 2, photo 1** (2 Jan, "Missiles hitting central Tehran"; press photos, so not saved here). The MORNING LIGHT and the far smoke. Places are shares of the picture, across then down | Early morning: pale cream-yellow sky, everything below it cool blue-grey, far city lost in haze (the mountains barely there). SMOKE: one huge slate-blue bank, far wider than tall, from .13 to .98 across, its top at .12 down, rising in lumps and LEANING over to the left, thinning to a low roll on the right; its foot is hidden behind buildings. BUILDINGS: a tall pale tower with dark upright stripes of windows, .31 to .47 across, top at .63, a thin mast on it up to .33; a row of matching grey-beige blocks of flats, .60 to .97, tops about .63, many small windows; in front, a jumble of low white and pale flat roofs with tanks, dishes and huts; one lit orange strip at the far left (.0 to .1, .72) | |
| **SAM'S OWN for shot 2, photo 2** (same message). The STRIKE: shape of the cloud, and the buildings of the centre | Flat pale yellow-grey sky. SMOKE: a thick brown-grey mushroom of hard lumpy balls in two lobes, .52 to .84 across, top at .04 down, a narrower neck at about .5; beside its foot, lower and paler, a tan cloud of dust (.37 to .52, .48 to .78). It stands about as tall as the tallest tower. BUILDINGS: a dark blue-black glass tower on the left, .10 to .36, top at .34, flat roof with a dark sign band and three thin masts (a real bank's name: draw the band BLANK, no name or logo); pale grey windowless slabs on the right (.65 to .93, top .62) with a few tall dark slots; a darker block behind them with a reddish flat top; beige and brown blocks of 8 to 12 floors in front, each a different height, rows of small windows, air units; a red and white crane arm at the far right (.93, .72). Streets cannot be seen from here: the traffic in the brief needs our camera higher or a road let in low down | |
| **SAM'S OWN for shot 3** (2 Jan, "Explosion over desert", sent in the Iran chat; not saved here). Places are shares of the picture, across then down | Black and white, like a 1950s test. CLOUD .28 to .77 across, top .09 down, foot on the horizon at .64: a cauliflower cap in two big lobes, the right one taller, white crowns and grey folds; under it ragged streaks hang and draw in to a neck; a white-hot fire at its foot, low dust either side. Low pale hills far off both sides. GROUND: flat, many round wispy bushes of every size, dark stones scattered, thicker towards the horizon. NOT COPIED: the small tower in front of the fire | Yes: source/places_desert.py, notes/this-again-pics/desert.jpg |
| **SAM'S OWN for shot 5** (2 Jan, "Tel Aviv Iron Dome 2026 war"; a press photo, so not saved here: this project is public). STAGE THE SHOT FROM THIS ONE, before telaviv-today in sources.tsv. Places are shares of the picture, across then down | Night, sky near black at the top, grey-blue lower, one faint low cloud on the left; the city fills only the bottom 30%. Roofs: low flats to .82 down, hundreds of small warm windows. Towers: three tall dark ones at the left (.04, .18, .23 across, tops at .66 to .69) with crane lights, a cluster from .35 to .60, a brightly lit group at .85 to .97. THE LAUNCH: one point at .81 across, .86 down; a thick white-hot stalk leaning up and to the left, brown smoke beside it, which fans at about .62 down into 8 or so thin lines; some carry on up left, some hook right over and run off level to the right at .38 to .48 down. THE HIT: one starry white-orange burst at .44, .28, with about ten orange dots round it. FALLING: short thick white streaks at top left (.12, .10 to .19; .11 to .17, .06 to .14), three side by side at .29 (.19 to .33); one long bright slant across the top right (.52, 0 to 1, .12). LONG THIN LINES: from the left edge (0, .31) sagging to (.53, .46); an almost upright one (.31, .15 down to .35, .77); a wandering curl (.46, .58 to .68, .74). Lines are thin, white to pale gold, never the same curve twice | |
|   |      |      |

## Exceptions: anyone or anything a check is told to leave out, one row each, looked at full size
| check | who | why | looked at full size (sheet, panel) |
|---|---|---|---|

## Notes
Every chat on this film writes each of Sam's notes as a ROW here; `handover.py end` stops until it has.
- **Choice or mistake first:** a choice (taste, or what he wants once he sees it) is made as asked; its status starts "choice:" and its "tool that let it through" is "choice". A mistake (what was described did not come out right) takes the steps in guides/fix-pack.md. Unsure: ask him.
- **Shot and time:** the shots by name or number, his seconds as he gave them (his phone's clock; write "corner" after a time read off the picture). `beside.py` finds each moment from these two cells.
- **Status:** one line of what was done, and "new kind" or "seen before" (the first fix went into a picture: mend the tool).
- **Line:** its line in guides/critique-checklist.md, or a new one.
- **Tool that let it through:** the tool, step or guide, and what was changed in it so it can't happen again. "New" if none does this yet.
- **Critique saw it?** yes, no, or "no critique".

| # | shot | time | note | line | tool that let it through | critique saw it? | status |
|---|------|------|------|------|--------------------|------------------|--------|
| 1 | 1, 8 | all | "Trump 3/4 face doesn't look right in terms of proportions. I think our current 3/4 kit doesn't adapt to the individual" (2 Jan, with a photo, to the Oval Office chat) | likeness, turned head | blocks_face: one rule slid everybody's front drawing; a person can now have their own three-quarter drawing, measured on their photo | no critique | done for Trump, new kind. Hegseth's stays as it is: asked whether to redo it, Sam said "Actually his turned face looks amazing here" (2 Jan) |

## Facts checked, 2 Jan 2027 (look again on the day it is posted)
- US and Israel struck Iran again on the evening of 1 Jan (early 2 Jan in Tehran): PBS/AP, NBC. AP calls the timing "no coincidence": Democrats take over Congress the next day, 3 Jan. So line 1's "tomorrow" is true only if posted on 2 Jan.
- **Real people are dying:** 49 or more killed in Iran (Iranian state-linked media, by CNN's live page, 2 Jan). In Feb a girls' school in Minab was hit. No casualties are drawn in Tehran (his brief).
- A MOAB really was dropped on 1 Jan, on an Iranian island (Central Command, with video; Farsi Island, says CNN). His brief puts it in a desert: kept.
- Iran hit back at Israel and the Gulf before dawn on 2 Jan: explosions over Dubai, interceptions over Tel Aviv.
- **Filming:** it is the UAE's law, not Saudi Arabia's. A British tourist of 60 was charged in Dubai in March 2026 for filming missiles (ITV, LBC); 21 people charged together.
- Debris killed a driver in Al Barsha, Dubai, 7 March 2026. Dubai has no public bomb shelters: people ran to underground car parks (The National).

**Sam's answers, 2 Jan:** 1 "Y" (my pick: Hegseth sits on the CORNER OF THE DESK, higher than Trump) · 2 "Make it UAE" (Dubai stays; the place, signs, uniforms and the ban are the UAE's; nothing says Saudi Arabia) · 3 "1" (debris and dust hide the crushed man, no blood, no legs) · 4 "Y" (piano alone, no explosion sounds) · 5 "Y" (the beats, and security running past the crushed man)

**Slip, 2 Jan:** five press photos (euro-059, tehran-march, tehran-today, tehran-today2, theprint-011) went into the public project in commit 4bc2419eb, because this chat's page wrongly said git ignored source/data. Taken out of the current version and the folder ignored the same hour; they are still in the history (commit 4bc2419eb), and clearing that rewrites the main line: **Sam, 2 Jan: "N. It's public record now." The history stays as it is; do not ask again.** None of his own photos went in.

Decisions made (kept so a long session or a new session never has to rediscover them):
- **What we draw (decided at the start, 2 Jan):** satire of two public figures starting a war out of spite over an election. Trump and Hegseth are our own flat drawings; everybody else is invented. The dead are never the joke: the joke is the two men's boredom.
- **All five places at one moment, which is true:** about sunrise in Iran it is just after sunrise in the UAE and still dark in Tel Aviv.
- **The song is cut:** source/audio/this-again-nightfall.m4a, 51.0 s, 1:28.03 to 2:19.03 of the mix without solo strings; its first instant is shot 2's first drawing, 42.0 s in is shot 7's; the last 6 s rise by 2 dB; it stops dead on shot 8.
- **Side chats, 2 Jan:** A session_01J1JB7Zk2XMiMSnR9nBmnGp · B session_01J1JB7Voy3UEujua8vCoC2F · C session_01J1JB7WMg3AF8Z6qtHWcZzN · D session_01J1JB7XqbLpq7eKs6KZNTjA · E session_01J1JB7WbJ5YnbXdrQNiR3u5
- **Part D in, 2 Jan 09:11** (shots 5 and 7; notes/this-again-skies-job.md): looked at on one sheet, good; clips with the music sent to Sam.
- **Part B in, 2 Jan 09:15** (shots 2 and 3; notes/this-again-iran-job.md): desert good, clip with music sent to Sam; Tehran mended 09:18 (its missiles are seen falling), clip sent to Sam.
- **Part C in, 2 Jan 09:20** (shot 4; notes/this-again-airbase-job.md): looked at frame by frame, good; the tower, masts and wall of Sam's own photo are in (09:25); clip with music sent to Sam.
- **Part A in, 2 Jan 09:23** (shots 1 and 8; notes/this-again-oval-job.md): good; silent practice clip sent to Sam.
- **ROUND 2, Sam's notes on the second animatic (2 Jan, his words), all done by the main chat the same hour:** "Can we make H's plane movements wider and more gradual, and his head movements slower to compensate" (source/toys.py, `toys_sat`: one arc in 3.5 s, not 1.55, 64 cm across, not 52; the head turns at a third of its speed). "start with Trump looking up at him. He starts currently looking at the camera" (plan: `trump looks: at hegseth` all through). "Fix Trump's collar and tie" (blocks_flat `_inward`: the collar slid by a full turn's numbers on a man turned only a little, so the knot left the tie: mended for everybody; `knot=1.45` in Trump's look). Shots 1 and 8 redrawn for the third animatic.
- **Found by me before the final (2 Jan):** as the plane came across him his arm was pulled out straight, so its upper half was lost in his chest and the shoulder was left a stump (1.3 to 2 s, 4.8 to 5.5 s; in the third animatic too). Mended in the tool: `SHOULDER, REACH` in source/toys.py, and `toys.py check` now measures it on every drawing. The swoop is 69 cm wide (64 before).
- **ROUND 2, the rest (2 Jan, his words):** "Could you make the piano a bit louder?" (choice: `gain 1.35` on the plan's music line, about 2.6 dB; its loudest part is now the loudest thing in the film; it never plays under a voice). "Can you make the desert explosion scene more of a showstopper scene?" (asked in chat B, drawn there: notes/this-again-iran-job.md, Round 2; shot 3 redrawn into the film; then again with the version he passed there, "Y, send it for animatic 3", where the buildings break apart behind the fire: a first copy of the third animatic, 11:43, had the one before it and was replaced within minutes). Found by me: two subtitles on top of each other for one frame at 4.83 s, in the second animatic too: the stretch had been drawn with its subtitles in and finish.py laid its own; film_plan now says so as it renders.
- **Second animatic sent to Sam, 2 Jan 11:21** (animations/this-again-vertical.mp4, 59 s): his voice and every note of round 1 in. Clipping: shots 1 to 5, 7 and 8 no real faults (the air base crew cannot be tested); **Dubai's people cannot be tested at all** (drawn as part of the place): looked at drawing by drawing. Made in stretches (`--span`, joined; the soundtrack laid once, whole).
- **Still open:** his Y or notes; his Hook Text; **the lap** (his other account, notes/lap-kit-job.md: when he says it is done, merge and redraw shots 1 and 8 only, nothing in the plan changes); "tomorrow" in line 1 is true only on 2 Jan: posted later it needs his "today" take; the news re-checked before posting; the Nightfall credit line for the caption (music/README.md).
- **The final:** only after his clear Y. `python3 source/this_again.py final source/data/this_again-clean.mp4`, then finish.py; watch the memory lines (the helpers are now replaced when they hold too much).
- **ROUND 1, Sam's notes on the first animatic (2 Jan, his words) and who has each:**
  - Chat A, shot 1: "Currently Hesgeth needs a lap. Currently his torso just meets his legs in a flat way. I think our sitting kits know how to do this? Have Hesgeth more focussed on his toys in this scene, following the plane around with his eyes, and he can be looking at Trump in the final scene."
  - Chat B, shot 3: "please add a shadowy installation in the distance that is consumed by the explosion." Shot 2: "The buildings in Tehran have a lot of rudimentary cuboids on top of them: they should become something more tangible."
  - Chat C, shot 4: "the air defence vehicle that is firing hard rounds need more work. Currently just made of rudimentary shapes. Look for reference? Everything else here is good."
  - Chat E, shot 6: "Shave a few seconds off the front as people are running in. Have the person with the phone step back urgently before it lands, give him a real shocked expression. Have him lower the phone slightly a second before he is hit by security. Security's sequence is really good but there are jumps in the frames so it needs smoothening out. Once he is on the ground, he is hovering slightly off it. Security shouldn't do little jumps backwards once he's on the ground, they should go straight to kicking him. Give him a black eye from the first punch. Ensure the kicks are well aimed and don't clip behind him."
  - Me: **his recording is in, "Changed the words slightly":** "Hey, Democrats take Congress tomorrow. Anything you want to do today?" / "Eh, I don't know. Let's just have a normal day." (Sam, 2 Jan: the first word is "Eh"). Trimmed to source/audio/this-again-1 and -2; as sent: this-again-hegseth-as-sent, -trump-as-sent. Dubai is 9 s now, so the piano starts two bars later in the piece (`skip 3`) and the bass still lands on the Middle East. Film 59 s. The sound tool levels voices first and lays music over them after, so the piano keeps its build.
- **First animatic sent to Sam, 2 Jan 10:16** (animations/this-again-vertical.mp4; no voices, made-up mouth timing). Clipping: the whole film checked; the 11 real faults were all Trump in the desk top, mended and shots 1 and 8 redrawn clean and spliced in; 23 lines say the air base's crew could not be tested (looked at by eye). The stranger understood every shot.
- **In the next pass by themselves** (on the main line, newer than the animatic): desert bushes (b6934fb), air base alarm lamps (dc169b7). Next pass: Sam's takes in, then `python3 source/this_again.py final source/data/this_again-clean.mp4 --small`, about 25 minutes with its checks.
- **Asked Sam with it:** the recording, the animatic Y or N, his Hook Text, his notes.
- **Part E in, 2 Jan 09:34** (shot 6; notes/this-again-dubai-job.md): looked at blow by blow, good; clip with music sent to Sam.
- **The film is joined** (story/this_again-plan.txt), all eight shots; `faults` clean. Every time hangs on the end of line 1, so the recording moves the cuts, the song (`music:`) and each scene's `start` by itself: nobody moves a `start` by hand now. `pace: 1`, as the cuts are on the music: tell Sam with the animatic.
- **The cut (first guess, seconds):** 1 Oval 5.5 · 2 Tehran 7.5 · 3 desert 7.5 · 4 air base 9 · 5 Tel Aviv 6 · 6 Dubai 12 (the five = 42.0, the song's build from 1:28.03) · 7 Middle East 9 (lands on the bass, 2:10.03) · 8 Oval 4.5, silence. About 61 s. Every cut in the montage is on a bar (1.5 s).
- 

Screenplay and title: given 02 Jan 2027 (the film's start)

## Kit found at the start
(kitfilm begin, 02 Jan: the empty list to fill by reading the catalogue)

## What we have, can adapt, must build
(Fill this by READING, before any question to Sam: read guides/kit-catalogue.md whole, once. One row per person, garment, hair, place, prop, pose, move, group and effect; also each reaction, exit and hand-over of a thing, and each side a known face is seen from (replayed on three past scripts, those were the ones missed). HAVE: as it is; ADAPT: say what changes; NEW: name the nearest piece you looked at; NONE: lines with nothing to draw (dialogue, rules), e.g. "12-30". Every numbered line is answered. Then `python3 source/kitlist.py check FILM`, and `sam FILM` prints the list that goes to Sam with the script. No prices.)
1. Film Title: This Again…
2. The satire: Trump is nonchalantly starting massive conflicts due to the timing of the blue wave
3. SHOT 1. Trump sits at the White House desk, a little slumped, eyes up at Hegseth
4. SHOT 1. Hegseth sits on the right side of the desk playing with his toys from First Strike
5. SHOT 1. Hegseth’s concentration is on the movements of the missile whilst he manoeuvres the plane in zooming, sweeping arcs.
6. SHOT 1, line 1, Hegseth: "Hey, Democrats get in tomorrow. What do you want to do today?"
7. Cut to this montage with the piano music in the background (Nightfall: "Nightfall is great.")
8. SHOT 2. Air strikes falling amongst the centre of Tehran. It is morning. Traffic moves amongst the city. We don’t see any casualties.
9. SHOT 3. A flat desert expanse, Iran, the sun’s light barely touching the world. There is a bright flash as the MOAB hits in the distance.
10. SHOT 3. A white flame, almost like a nuclear fireball, rises into the air, illuminating the scrub and the wasteland.
11. SHOT 4. An airbase in UAE in red alert as swarms of shahed drones appear on the east horizon and barrel towards it.
12. SHOT 4. Anti air defences light up, people run about
13. SHOT 4. a warehouse is struck and explodes, vomiting flame and dust from its hangar mouth and the hole in the roof the drone created.
14. SHOT 5. A distance shot of Tel Aviv as iron drone missiles shoot, twirling, into the air, to intercept falling Iranian missiles. ("iron drone": Iron Dome)
15. SHOT 6. Citizens in Dubai run into an inner-city bomb shelter as debris falls from the sky.
16. SHOT 6. A sharp and heavy piece of debris crushes a running man
17. SHOT 6. a British expat films the whole thing, shocked, on his phone.
18. SHOT 6. Security forces enter the scene and punch and kick him to the ground.
19. SHOT 6. (The satire: you are not allowed to film the war in Saudi Arabia) (Dubai is in the UAE: asked Sam)
20. SHOT 7. A zoomed out expanse of the Middle East as missiles are exchanged between US bases and Israel, and Iran.
21. SHOT 7. The music culminates with urgency.
22. SHOT 8. Back to the White House. Nothing has changed.
23. SHOT 8, line 2, Trump: "Eh. Let’s just have a normal day."
24. Open as many chats as you need.
25. Research the references extensively for these scenes from today's images of the Iran-US conflict and from the initial 2026 conflict.
26. Ensure you use the newest kits that contain yesterday's fixes

| brief lines | thing (in Sam's kind of words) | HAVE / ADAPT / NEW / NONE | file | what changes, or the nearest piece looked at |
|---|---|---|---|---|
| 3, 22, 23 | Trump, sat slumped at the desk, eyes up; says his line | ADAPT | references/faces/trump, source/blocks_trump.py, source/blocks_seats.py | his head, suit and tie are built; he has only stood so far: sitting, slumped, behind the desk |
| 4, 5, 6 | Hegseth with the toy missile and toy F-16, zooming, sweeping arcs, eyes on the missile | ADAPT | source/blocks_hegseth.py, source/toys.py (`plays: toys near`) | built standing and facing us; now sat on the corner of the desk, one hand sweeps the plane, his eyes follow the missile |
| 3, 22 | The Oval Office by day | HAVE | story/auld_trump-places.txt (`oval office`, `sky day`), source/places_auld_trump.py | a new view that holds the desk and both men; exactly the same view in shots 1 and 8 |
| 7, 21 | Nightfall, cut to the film | ADAPT | music/README.md; the mix without solo strings | from 1:28.03: 42.0 s of build, the bass lands at 2:10.03; bars of 1.5 s (160 beats a minute, measured) |
| 8 | Central Tehran in the morning: flat roofs, tower blocks, the snowy Alborz behind, a wide road with moving traffic | NEW | nearest: source/places_miami.py (a city from the air) | places_tehran.py; flat cars, buses, yellow taxis that drive in lanes |
| 8 | Air strikes landing in the city, smoke that stays | ADAPT | source/places_gaza.py `gaza strike`, source/blast.py, source/towers.py | more of them, timed to the piano; no people seen |
| 9, 10 | The Iranian desert at first light; the MOAB: flash, white fireball, rising cap, light running over the scrub, then the shock wave's dust | NEW | nearest: source/blast.py, `gaza land` in source/places_gaza.py | places_desert.py; the light is hard-edged flat shapes, no glow |
| 11, 12, 13 | A UAE air base: runway, hangars, warehouse, parked jets, red alarm lights, launchers, people running | NEW | nearest: source/places_havana.py (a yard struck) | places_airbase.py; hangar hit through the roof, flame and dust out of the door |
| 11 | A swarm of Shahed drones from the east horizon | ADAPT | source/swarm.py, source/drone.py | the Cuban drone is a delta like it: checked against Shahed photos; black against the sunrise |
| 12 | Anti-air defences: Patriot launchers, tracer guns | NEW | nearest: the parade's missile launchers in source/places_auld_moscow.py | in places_airbase.py |
| 12 | Air force ground crew and soldiers in desert uniform, running | ADAPT | source/blocks_folk.py, source/blocks_auld_kyiv.py (`pixel`), the plan's `runs:` | desert colours, ear defenders, helmets |
| 14 | Tel Aviv from a distance, before dawn: towers, sea, interceptors corkscrewing up to meet falling missiles | NEW | nearest: source/places_miami.py, source/swarm.py | places_telaviv.py; staged from Sam's own photo (2 Jan), written out under "References as checklists" |
| 15 | A Dubai street with the shelter's entrance, glass towers, palms | NEW | nearest: source/places_street.py | places_dubai.py |
| 15 | Citizens running to the shelter: every kind of person who lives in Dubai | ADAPT | source/blocks_folk.py, source/blocks_acts.py (`runs:`), source/blocks_crowd.py | new clothes: white kandura, abaya, a delivery rider, office and site workers; side on |
| 16 | Burning debris falling; a sharp, heavy piece lands on a running man | NEW | nearest: source/blast.py (thrown chunks), source/blocks_falls.py | the piece, its fall by weight, the landing and dust |
| 17 | The British expat filming, shocked | ADAPT | source/blocks_folk.py, source/blocks_flat.py (phone), guides/acting-set.md (shock) | an invented man: sunburnt, polo, shorts, flip-flops |
| 18 | Dubai security men punch and kick him to the ground | ADAPT | source/blocks_bouts.py, source/blocks_falls.py (`shoved`) | uniforms are new; two on one; side on |
| 20 | The Middle East from very high up, missiles crossing both ways between Iran, Israel and the US bases | NEW | nearest: source/swarm.py (arcs) | places_mideast.py: coastlines traced from open map data, no words |

## Methods for this film (read before planning)
(methods.py at the film's start: the proven way for each kind of thing this film has; plan every person, place and move with these; a NO PROVEN WAY line is practised first or said to Sam plainly)
- Sitting, standing up, sitting down (brief: "sit"): the plan's `sits:` with the seat's real height; lap and knees show front on, the feet never move as they rise. Tool: blocks_poses.py (sit, rise); blocks_seats.py. Not: hand-built legs per shot (DWP'd 3, twice).
- Anyone seen from behind (brief: "back to"): the person's own back drawing; hands held in front are hidden, so choose a pose that reads from there. Tool: blocks_flat.py (back). Not: a pose that reads only from the front.
- Light in a place seen in more than one shot (brief: "sun"): light from a real source in the place (window, lamp, moon), written once in the place's plan; compare every view of it on one sheet. Tool: places.py. Not: light set per shot (The Patriot 5 notes 39, 44, 47, 48). Proof: by eye.
- One person touching another, or a hand on a thing (brief: "touch"): the plan's `hand R: on NAME` or `holds:`; it lands on the other person's own drawing, and says so when it cannot reach. Tool: film_plan.py; physical.py. Not: a hand floating on Barlow's chest (Huang-derful 27).
- A new or complex move among people and things (brief: "open"): the plan's words first (walks, holds, does); what they cannot say is worked out in metres before drawing, and only what passed is drawn. Tool: film_plan.py; moveplan.py (its MAP). Not: moves posed by eye then fixed note by note (Coplifting robber, chats 7-13). Proof: rule 102.
- A punch, kick or shove (brief: "punch"): a bout: each blow lands on the other person's own drawing, and they move on the picture after. Tool: blocks_bouts.py. Not: a reaction before contact; a light hit felling a man. Proof: Sam, 23 Dec.
- Shock, a stare, any feeling (brief: "shock"): a feeling by name and strength, never a guessed setting. Tool: actingset.py; guides/acting-set.md. Not: eyes that could not open (The Patriot 5, 51).
- Staging Sam gave a reference for (brief: "reference"): stage from Sam's reference first, then fit the shot. Tool: the plan's staging. Not: two-shot staging that ignored his reference (DWP'd).
- NO PROVEN WAY YET: somebody falling flat (brief: "falls"). First: its own learning chat; Sam asked for the research and a price first (R24, notes/next-jobs.md).
