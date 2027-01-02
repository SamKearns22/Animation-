# Notes for this-again (one file, numbered; mark each done as it is fixed)


## Where things stand (the ONE handover, 15 lines at most: overwrite it at every stage switch; move the old one to notes/archive/FILM-handovers.md)
- **Rules that bite next:** (3, by number)
- **Done:**
- **Next:** (stage, model and effort)
- **Needs Sam:** (numbered, my pick first; or "nothing")
- **Read:** (which sections of which guide; nothing else)
- **Lost / Added:** (what fixes took away, what I added)
- **Open rule requests:** (or "none")
- **For Claude:** (code names, files, commands; the film's `MAP` is in its first lines)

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
| 1 |      |      |      |      |                    |                  | open   |

Decisions made (kept so a long session or a new session never has to rediscover them):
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
