# Notes for Auld Lang Syne (one file, numbered; mark each done as it is fixed)


## Where things stand (the ONE handover, 15 lines at most: overwrite it at every stage switch; move the old one to notes/archive/auld-lang-syne-handovers.md)
- **Rules that bite next:** 86, 3, 38
- **Done:** 31 Dec: nine side chats opened, one a group, Opus on Extra, as Sam asked; who draws what: notes/auld-lang-syne-parts.md. Song chosen by Sam: music/auld-lang-syne-vocals.mp3.
- **Who does what:** settled at the top of notes/auld-lang-syne-parts.md. "Auld Lang Syne New Year's version" (session_01GznaAUixTyra7wiC63qXbu) keeps the scene chats and shows Sam their pictures; "Creative commons Auld Lang Syne backing tracks" (session_01GznaARa8ZUURXcUbHdNW2W) does the running order, timing, joining, and asks Sam about the film. Sam's scenes: notes/auld-lang-syne-scenes.md.
- **Front on only (Sam, 31 Dec, 14:00):** "save on usage only draw front on images of characters unless required by the scene"; which scenes need more: notes/auld-lang-syne-parts.md, top.
- **Next:** each scene chat pushes its own small clip, to exact frames (animations/parts/auld-PART.mp4; table at the foot of notes/auld-lang-syne-scenes.md); then `python3 source/auld_lang_syne.py state`, `join out/auld-lang-syne-rough.mp4`, look, and send Sam the rough version; after his yes, full-size clips (auld-PART-full.mp4) and `join OUT full`. The blessed scene is on Sam's other account (notes/auld-lang-syne-blessed.md).
- **Needs Sam:** the ending with Badenoch and Burnham, which he is writing. (Agreed 31 Dec: the order; Jensen's spy is one of Huang-derful's dancers in red; the gang drop into the travellers' boat; the protest is in, Trafalgar Square on New Year's night.)
- **Read:** guides/job-packs.md "Plan"
- **Done, shared:** the song's Scots words are taught to the mouths (source/data/sounds.json, 31 Dec).
- **Lost / Added:** my first places (a pub, a computer hall, a beach) went when Sam's scenes came: notes/auld-lang-syne-scenes.md.
- **Open rule requests:** none
- **For Claude:** parts are auld_PART (story/auld_PART-*.txt, source/blocks_auld_PART.py, source/places_auld_PART.py). Branches named, not merged (other jobs): claude/children-kit, claude/dumbsday-v2-beards, freeze/dumbsday-v2, claude/patriots-2-new-chat5.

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

Decisions made (kept so a long session or a new session never has to rediscover them):
- 
