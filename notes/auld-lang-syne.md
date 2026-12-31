# Notes for Auld Lang Syne (one file, numbered; mark each done as it is fixed)


## Where things stand (the ONE handover, 15 lines at most: overwrite it at every stage switch; move the old one to notes/archive/auld-lang-syne-handovers.md)
- **Rules that bite next:** 86, 3, 38
- **Main chat:** session_01GznaASUifJrhEmmkuGgCJH. Brief and Sam's words: notes/auld-lang-syne-round2.md (wins over every older page).
- **Done at full size (animations/parts/auld-PART-full.mp4), looked at:** moscow, protest, binface, hutt, blessed, musk, ending1.
- **Joined film sent to Sam, 17:06:** `python3 source/auld_lang_syne.py join OUT.mp4 full` (90 seconds to make; 98.0 s long; refuses a wrong length). Nobody has listened to it.
- **Four chats stopped from Sam's side about 16:51 to 17:01, each waiting for Sam's own Y there (never draw round the stop):**
  - trump: the two turned heads from 4.6 s ("really horrible and out of proportion"); full clip of 16:47 in the film as a stand-in.
  - kyiv: one seamless clip, arms round each other at the start; half built on claude/auld-kyiv2 (ba5e4c0), crashes at 1.65 to 1.9 s; 16:47 clip stands in.
  - boats: seamless, natural, dynamic, whole boat at the end, active expressive gang; claude/auld-boats2 (3b83a83), not looked at. Two faults to fix: a gang arm across the woman in green's face at 13.3 s; end closer. Sam must pass the SMALL clip before any full size.
  - ending2: first 12 pictures to match ending1's new last one (the crowd jumps at 87.67 s); its fix is drawn in its own chat, not pushed.
- **Then:** split boats' full size over the free chats with --span --nostamp --nosubs (exact frames, n/12 s), join, look, send.
- **Needs Sam:** post now or wait for the four (asked 17:07 in the main chat). Hook Text is Sam's to give.
- **Read:** guides/job-packs.md "Plan"
- **Open rule requests:** none
- **For Claude:** source/blocks_face.py changed at 16:56 (split lip): don't merge the main line into a chat with kept pictures before it has drawn. Branches named, not merged (other jobs): claude/children-kit, claude/dumbsday-v2-beards, freeze/dumbsday-v2, claude/patriots-2-new-chat5.

## Plan extras (rules 24, 26, 28, 100): one row per person, set, prop, pose and move in the brief
KNOWN (its catalogue row) or NEW (drawn alone and looked at before the cast sheet). A prop's cell starts "NEW prop" or "KNOWN prop", one prop a row, reused ones too; once built, a NEW prop's cell names every function that draws it:
"NEW prop, drawn in MODULE.function, ...". "Real size; drawn at": its kind in source/sizes.py (add it after looking it up) and the size it is drawn at, or "1x"; "-" if not a prop. Another size than life needs Sam's own words in the cell.
A film made from its words fills in its props by itself, with their real sizes (`source/proprows.py`, whenever its plan is looked at or it is drawn): write only the rows it cannot know, and answer the ones it marks `?`.
Eyelines, holds, every sound effect and every bleeped word are listed under the table. No prices (Sam, 23 Dec).

| thing, build or risky move | KNOWN (where) or NEW | real size; drawn at (props) | why (3D? parts the camera sees) | stage |
|---|---|---|---|---|
|   |   |   |   |   |

Shot board sent: (rule 11: `rough.py board FILM OUT.jpg`, send it, then `rough.py sent FILM OUT.jpg --delivered --board`)

## The brief as a checklist: every detail of Sam's brief and notes, ticked before the first animatic
| # | from the brief or a note (copied word for word: wording, asterisk and bleep counts, positions, colours, props) | done? |
|---|------|------|
| 1 | "The Patriot's Gang and small boat people/small boat (Patriot 2 and 5)" | side chat opened 31 Dec |
| 2 | "Trump, Hesgeth and Fiery Ghost Epstein (MidTerminal and First Strike)" | side chat opened 31 Dec |
| 3 | "Met Police and Palestine Protestors including sign old lady (Met protest film whose title I can't remember)" | side chat opened 31 Dec |
| 4 | "Prince Andrew as Jabba and enslaved Eastern European models" | side chat opened 31 Dec |
| 5 | "Nigel Farage and count binface" | side chat opened 31 Dec |
| 6 | "Elon musk, Jensen Huang and Musk's AI Cortana girlfriend" | side chat opened 31 Dec |
| 7 | "Putin and Kim Jon Un looking out over red square" | side chat opened 31 Dec |
| 8 | "Zelensky and Ukrainian Military senior staff in a command bunker." | side chat opened 31 Dec |
| 9 | "Russel brand and Jesus Christ hanging out in his prison cell (Blessed)" | side chat opened 31 Dec |

## References as checklists: what each photo shows, and whether ours matches (compare.py)
| reference | what it shows (count, colours, positions, facing, brands, proportions) | ours matches? |
|---|------|------|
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
| 1 | whole film | - | "In terms of film subtitles, I would like them to match the Auld Lang Syne track." (31 Dec) | captions in time with the voice | choice: the joining tool (source/auld_lang_syne.py) took each scene's own caption, cut to the scene | no critique | done: one set of subtitles for the whole film, each word as it is sung, over the cuts; the track's saved word times were up to 1.5 s early (mouths too) and were put right by fitting the tune to the recording; every clip is being rendered again on them. New kind |
| 2 | 1, the White House | - | "Tell the White House scene to base its Trump more like our Trump from MidTerminal, just with the new kit." (31 Dec) | likeness: our own earlier character | the parts page's brief said trace from photos, and did not say put him beside our own earlier Trump | no critique | done: in the clip of 15:17, on the main line. New kind |
| 3 | 1, the White House | - | "Close up on the shot." (31 Dec) | framing | choice | no critique | done: in the clip of 15:17, on the main line. New kind |
| 4 | 1, the White House | - | "Epstein in the middle with his hands round them both." (31 Dec) | action | choice | no critique | done: in the clip of 15:17, on the main line. New kind |
| 5 | 9, Trafalgar Square | - | "I want this scene based off the characters and crowd from Power Crime Action." (31 Dec, 14:32, said in that scene's own chat) | likeness: our own earlier film | the brief named the old film, but did not say put the new people beside it | no critique | drawn: the same lady, officer and crowd, picture sent to Sam in that chat 15:08; clip in the rough film 16:05 |
| 6 | 7, Andrew the Hutt | - | "Have Charles looking on at Andy from across the stage and shaking his head in disappointment, just like Christmas Preach" (31 Dec, said in that scene's own chat) | action | choice | no critique | done: he shakes his head twice, in the clip of 14:59 |
| 7 | 1, the White House | - | "Okay. Remove the peace prize. Just have Trump look lovingly at Epstein once during the song." (31 Dec, 14:55) | action | choice | no critique | done: picture sent to Sam 15:14; in the clip of 15:17. The first message was not read for 14 minutes: a busy chat reads messages only between turns, so send a stop with priority now |
| 8 | whole film | - | "I don't want it to repeat the chorus. I'd like it to move through the song from the beginning of the chorus." (31 Dec, 16:03) | music | choice | no critique | the song is cut: chorus, hand verse, first verse, the closing two lines (source/audio/auld-lang-syne-film.m4a) |
| 9 | 1, Putin and Kim | - | "Perfect. Let's start with this scene." (31 Dec, 16:03) | order | choice | no critique | moved first; mouths redrawn to the new words |
| 10 | 2, the White House | - | "I want Trump and Epstein to lovingly look at each other at the same moment." (31 Dec, 16:03) | action | choice | no critique | with its chat (round two) |
| 11 | 8, the bunker | - | "Have everyone look tired and weary, but smiling nonetheless. Start the initial shot closer to them. Move this clip further into the video. Have Zelensky share a weary smile with the female officer next to him. Have the grey haired officer give him a few sincere slaps on the back. Make sure the hand connections and arms are right, some don't look correct." (31 Dec, 16:03) | arms joined right | the parts page asked for arms round shoulders in a line, and the tool draws each body again without its far arms | no critique | moved to eighth; with its chat (round two) |
| 12 | 3, the small boat | - | "Zoom in closer, currently it looks like they jump from the sky. Have them jump from a boat behind them. Don't have Danny Tommo included ... focus primarily on The Patriot and one Muslim man ... a few seconds longer" (31 Dec, 16:03) | feelings readable on a phone | the brief asked for the whole gang and twelve travellers in one frame | no critique | 12 s to 16.9 s; with its chat (round two) |
| 13 | 5, the village | - | "start the shot from overhead, showing the village. Then close up on Farage's face, then the zoom out to show the foreigner and count binface. That leaves in a reveal." (31 Dec, 16:03) | framing | choice | no critique | with its chat (round two) |
| 14 | 6, Andrew the Hutt | - | "Remove the Pikachu badge. Have Charles be telling Andrew off loudly and gesticulating. Instead of pizza, give Andrew a party hat and a party blower ... models need to be a bit more like... well, young models. Maybe some checking their phones, others looking bored with a glass of champagne." (31 Dec, 16:03) | action | choice | no critique | with its chat (round two) |
| 15 | 4, Trafalgar Square | - | "this scene is incomplete and I haven't yet seen it", then 16:07: "Trafalgar clip in -- it's fine." (31 Dec, 16:03) | - | - | no critique | passed; unchanged, on the same sung line |
| 16 | 7, the cell | - | "use the cell from Blessed. Don't do a cut in the middle of the scene. After they both do finger guns, make Jesus do underarm farts and have Russel burst into hysterical laughter." (31 Dec, 16:03) | our own earlier place | the brief named the old film for the men, not for the room | no critique | with its chat (round two) |
| 17 | 9, SpaceX | - | "start with facing them. Shrink Cortana and make her like she is in Halo No-No. Have them all be doing their individual actions in this shot. Then 180 to the drones." (31 Dec, 16:03) | likeness: our own earlier character | the brief named the old film but did not say put her beside it | no critique | with its chat (round two) |
| 18 | 10 and 11, the ending | - | "Andy and Kemi ... run into each other beneath the London eye ... scowl ... smile ... shrug and clink champagne glasses. We zoom out ... London ... skies, space, we see the earth. The beaver from dam flies by the scene. Cut to black. HAPPY NEW YEAR in cranberry lettering." (31 Dec, 16:03) | new scene | choice | no critique | two new chats (round two) |

Decisions made (kept so a long session or a new session never has to rediscover them):
- 
