# Notes for first-strike (one file, numbered; mark each done as it is fixed)


## Where things stand (the ONE handover, 15 lines at most: overwrite it at every stage switch; move the old one to notes/archive/first-strike-handovers.md)
- **Rules that bite next:** 30 (a note given twice: tell him why the first fix failed), 97, 96. This is now the film's main chat: it asks Sam about the film. Animatic 1 was sent; animatic 2 is NOT rendered or sent yet: he is waiting for it
- **Done for animatic 2 (saved, seen in stills, not yet in motion):** (a) "history" cut off: his "-ry" is soft, the clean-up pressed it down 10 dB more and a blast covered it; `audiokit.last_word` keeps any take's last word whole (levels measured, not heard). (b) the winged-elbow pose, given before: the rule stood only in guides/figure-rig.md line 23, so every resting hand still flung its elbow out; now in the tools (`blocks_people` reach: `hangs`; `blocks_poses` rest_on; `film_plan.spot` and its placing loop, which keeps the closest try). (c) drones from the first picture (`first_strike_air.In`). (d) his Hook Text in the plan
- **Hook Text:** he typed "HESGETH SAVES AMERICA"; the plan has HEGSETH, the man's real spelling. TELL HIM, he may want his own spelling. Never yet seen on the picture: look at it clear of the subtitles (plan `hook:`, y 1120)
- **To do 1, his words:** "Have you noticed that the buildings in shot 1 are a little wobbly in their lines?" Likely cause (read in the code, not proved): the bay towers are cut by hand in `places_miami.rough()` (lines 246, 255) AND get the page's own wobble (`rustic.SET` 2.2), which `own_line` keeps off only for the `air` view. Tall walls should be straight. Fix it in the tool, compare with shot 2, and check two frames side by side that no edge shimmers
- **To do 2, his words:** "Just noticed that one of the reporters is facing sideways for the whole video. Maybe some shuffling, small movements among them. Maybe he and his colleague look at each other and raise eyebrows at 'neutralised'". He is Bob in `blocks_reporters.py`: in shot 5 he turns .75 s before "terrorists" (`_LOOKS` in first_strike.py) and never turns back. Wanted: he faces Hegseth; at "neutralised" he and Cass (the woman on his right) turn to each other, raise eyebrows, turn back. Cass has no side-on face yet: draw one. Small shuffles for all six in both shots (shot 5's `still` mood is almost frozen). No hands up (his word)
- **To do 3, his words** (picture: notes/first-strike-pics/sam-note-reporter-ann.jpg): "This reporter's neck seam/collar and left arm positioning are not right." She is Ann. Causes read in blocks_reporters.py: `neck()` is painted with the head, after the body, so the bare neck lies ON the cardigan and ends in a flat cut (all six share it: mend it for everyone, the collar goes round in front of the nape); in `pad()` her left hand is a loose cuff and a circle, with no forearm or sleeve joining it to her shoulder. Give both her arms a whole sleeve, elbow hanging, as people hold a pad
- **Then:** `nohup python3 source/first_strike.py final source/data/first-strike-clean.mp4 --small` (about 7 min drawing, 4 min checks; 25/50/75% to Sam), `python3 source/finish.py source/data/first-strike-clean.mp4 animations/first-strike-animatic.mp4 --film first_strike`, look, send with one line per note (history, arm and why it came back, drones, Hook Text, towers, reporters)
- **Checks to be honest about:** the arm change was tried on one other film's desk pose only (satire_template, fine); `last_word` on this film only; `toys.py check` not re-run since; the fresh-viewer look never run; effects measured, never heard
- **What we draw (keep):** satire of a real strike. Both his hands stay in sight above the lectern, toys fly in arcs, never near his mouth or low behind the lectern; no hidden-arm gag nor anything that suggests it; no children drawn; seal and sign are our own
- **Needs Sam:** after animatic 2: 1. Y for the full-size final? 2. finer outlines in every new film (pick: Y)? Neither is answered yet: no final without his clear Y
- **Before he posts:** news check again (the school-trips line is his invention)
- **Next:** a round of his notes. Opus, medium
- **Read:** the notes-round pack in guides/job-packs.md; guides/satire.md "The look"


## Sam's words on 28 Dec, all settled unless a line says otherwise
- On his naval base photo: "The only image of the naval facility that has been struck": used for the yard (shot 4)
- "Proceed to open multiple chats to speed up the work.": done; all five side chats are finished and merged
- "Proportions are much better. Both arms are glued together at the inner elbow. Once fixed provide animatic": elbows mended in the kit, animatic 1 sent
- **Acting, in force:** "I think it would be funnier if Hesgeth was switching between giving his usual serious, cocky, embarrassing speech style, facing the reporters, and then in any breaks between sentences switching to childlike excitement and playing with the toys. When he talks about the operation and strikes, he can keep his usual serious cringe shit-eating expression but emulate the actions with the toys.": `plays: press` in the plan
- On animatic 1: "Brilliant work. Genuinely. 'History' is cut off at the end. See reference. It's that pose you are addicted to again but no human ever uses. Redo those bits and repost.": both mended (Where things stand), NOT yet sent back to him
- "And make the drones come in quicker in scene 1 with hook text 'HESGETH SAVES AMERICA'": both in the plan, NOT yet sent
- The sideways reporter, the wobbly buildings and the note-taker's neck and arm: to do 1, 2 and 3 above, NOT started

## What we draw (decided at the start, 28 Dec; CLAUDE.md "Our films are parody")
- **Drawn:** Pete Hegseth, a public figure, as satire of a real strike (F-35s hit a Havana naval shipyard early on 28 Dec 2026, said to hold attack drones; AP says it was "not clear if Cuba has such a program"). Joke: a man thrilled by the violence he has let loose, justified by a threat he made up. The fantasy attack on Miami is his lie, shown.
- **Not drawn:** the hidden-arm gag in shots 3 and 5 (a sexual picture of a real person, implied or not). Nor any stand-in that still suggests it: BOTH hands stay in sight above the lectern in every podium shot. Sam is told in the first reply, with the nearest thing that fits as question 1. The glee stays. (The crossed eyes went on 28 Dec, his choice: see row 22.)
- **Facts checked 28 Dec:** AP, CBS, CNN. No report of any schoolchildren hurt, or of any casualty figure yet: the school trips line is Sam's invention. Look again before posting.
- The seal and the oval sign are our own simple versions, never a traced logo.

## Plan extras (rules 24, 26, 28, 100): one row per person, set, prop, pose and move in the brief
KNOWN (its catalogue row) or NEW (drawn alone and looked at before the cast sheet). A prop's cell starts "NEW prop" or "KNOWN prop", one prop a row, reused ones too; once built, a NEW prop's cell names every function that draws it:
"NEW prop, drawn in MODULE.function, ...". "Real size; drawn at": its kind in source/sizes.py (add it after looking it up) and the size it is drawn at, or "1x"; "-" if not a prop. Another size than life needs Sam's own words in the cell.
A film made from its words fills in its props by itself, with their real sizes (`source/proprows.py`, whenever its plan is looked at or it is drawn): write only the rows it cannot know, and answer the ones it marks `?`.
Eyelines, holds, every sound effect and every bleeped word are listed under the table. No prices (Sam, 23 Dec).

| thing, build or risky move | KNOWN (where) or NEW | real size; drawn at (props) | why (3D? parts the camera sees) | stage |
|---|---|---|---|---|
| the oval sign | set piece, drawn in places_pressroom.pentagon_sign | pentagon sign; 1x | photo references/first-strike/sam-6-hegseth-podium-both-hands.jpg; put in by film_plan | drawn |
| press flag, 3 of them | set piece, drawn in places_pressroom.press_flag | press flag; 1x | photo references/first-strike/sam-7-hegseth-podium-pointing.jpg; put in by film_plan | drawn |
| the lectern | set piece, drawn in places_pressroom.press_lectern | press lectern; 1x | photo references/first-strike/sam-7-hegseth-podium-pointing.jpg; put in by film_plan | drawn |
| hill | set piece, drawn in places_havana.h_hill | havana hill; 1x | photo references/first-strike/sam-5-havana-shipyard-night.jpg; put in by film_plan | drawn |
| havana ship, 2 of them | set piece, drawn in places_havana.h_ship | havana ship; 1x | photo references/first-strike/sam-5-havana-shipyard-night.jpg; put in by film_plan | drawn |
| works | set piece, drawn in places_havana.h_works | havana works; 1x | photo references/first-strike/sam-5-havana-shipyard-night.jpg; put in by film_plan | drawn |
| havana hut, 2 of them | set piece, drawn in places_havana.h_hut | havana hut; 1x | photo references/first-strike/sam-5-havana-shipyard-night.jpg; put in by film_plan | drawn |
| fence | set piece, drawn in places_havana.h_fence | havana fence; 1x | photo references/first-strike/sam-5-havana-shipyard-night.jpg; put in by film_plan | drawn |
| crane | set piece, drawn in places_havana.h_crane | havana crane; 1x | photo references/first-strike/sam-5-havana-shipyard-night.jpg; put in by film_plan | drawn |
| bus | set piece, drawn in places_havana.h_bus | havana bus; 1x | photo references/first-strike/havana/bus-giron-side-below-windows.jpg; put in by film_plan | drawn |
| quay | set piece, drawn in places_havana.h_quay | havana quay; 1x | photo references/first-strike/sam-5-havana-shipyard-night.jpg; put in by film_plan | drawn |
| launch | set piece, drawn in places_havana.h_launch | havana launch; 1x | photo references/first-strike/sam-5-havana-shipyard-night.jpg; put in by film_plan | drawn |

Shot board sent: 28 Dec, with his cast picture (notes/first-strike-pics/board: hegseth, shot-1, -2, -3, -4-missiles, -5-end); waiting for his Y. (rule 11: `rough.py board FILM OUT.jpg`, send it, then `rough.py sent FILM OUT.jpg --delivered --board`)

## The brief as a checklist: every detail of Sam's brief and notes, ticked before the first animatic
| # | from the brief or a note (copied word for word: wording, asterisk and bleep counts, positions, colours, props) | done? |
|---|------|------|
| 1 | Film Title: First Strike |      |
| 2 | Real event: The US has attacked Cuba on dubious pretences |      |
| 3 | Satire: Hesgeth is disgustingly delighted by the disproportionate violence he has released. |      |
| 4 | SHOT 1. Showstopper scene: We stare over shimmering waters at the coastal edifice of Miami. |      |
| 5 | SHOT 1. Immediately from the camera's side, Cuban attack drones sweep into the view and begin filling the sky and streaking menacingly towards the city. |      |
| 6 | SHOT 1, line 1, the voice of Pete Hesgeth: "The United States was seconds away from a Cuban drone attack" |      |
| 7 | SHOT 2. Showstopper scene: New visual. We sweep horizontally over the skyline of Miami against a pink and blue morning sky. |      |
| 8 | SHOT 2. The Cuban drones are firing tiny blue lasers and missiles into the city. |      |
| 9 | SHOT 2. Skyscrapers are exploding. The streets are bursting into flames. All is total devastation. The city is being levelled. |      |
| 10 | SHOT 2, line 2, Hesgeth (continuing): "that would have levelled the entire east coast. This was the most dangerous moment in our nation's history." |      |
| 11 | SHOT 3. We cut to the Pentagon press room. Hesgeth is gawking in victorious glee towards reporters from the podium. |      |
| 12 | SHOT 3. The hidden-arm gag: his arm behind the podium, moving back and forth violently, implying he is masturbating. NOT DRAWN (see "What we draw"); a stand-in is put to Sam as question 1 |      |
| 13 | SHOT 3. His pupils cross a tiny bit. | replaced by row 22 |
| 14 | SHOT 3, line 3, Hesgeth (at the podium): "Luckily, we have taken action." |      |
| 15 | SHOT 4. Cut to Cuban drone factory and naval in Havana. It is the dark of night. |      |
| 16 | SHOT 4, line 4, Hesgeth (voice over): "This morning, we have stopped the threat of Cuban weapon supremacy." |      |
| 17 | SHOT 4. Showstopper scene: A genuinely hilarious amount of missiles streak in from every aerial direction and pulverise the facility in overwhelming flame and smoke. The missiles just keep coming and coming. |      |
| 18 | SHOT 4, line 5, Hesgeth: "Several school trips were visiting the facility at that time." |      |
| 19 | SHOT 5. (Back to podium. His eyes are even more crossed and his arm is moving at even faster speed). The arm: as row 12 |      |
| 20 | SHOT 5, line 6, Hesgeth: "And we can confirm that those terrorists have been neutralised." |      |
| 21 | All assets built from scratch (Sam, 28 Dec: "I'd build all assets from scratch as you are on a better setting and model for it now."): every person, garment, place, prop, vehicle and effect seen in this film is drawn new; only the engine that joins, talks and lays the paper look is shared |      |
| 22 | Sam, 28 Dec: "Instead of crossed eyes, we will go for increased levels of childlike enthusiasm, big 'playing with toys at Christmas' energy. Big 'here comes the aeroplane' as someone feeds a baby vibes." |      |
| 23 | Sam, 28 Dec: "Y to all except 3, no hands up.": toy missile; school bus at the gate (no children seen); reporters from behind with NO hands up in either podium shot; sounds under the voice; practice first |      |

## References as checklists: what each photo shows, and whether ours matches (compare.py)
| reference | what it shows (count, colours, positions, facing, brands, proportions) | ours matches? |
|---|------|------|
| sam-1-miami-from-the-water.jpg | eye level across a wide blue bay, water the bottom quarter; a low dark-green strip of palms and trees at the shore; about 25 towers, white, cream and glass blue, uneven heights, the tallest just right of the middle (pale blue glass, flat top), a slim dark brown one left of it, a white block with an orange zigzag at its foot; sky deep blue to pale pink low down |  |
| sam-2-miami-from-above-day.jpg | from the air: a rounded green point of land with palms and a curved white block, a low road bridge over the water, towers in ranks behind, moored yachts, cloud |  |
| sam-3-miami-from-above-sunset.jpg | from the air: the shore curving away up the frame, towers cream, orange-lit and glass, blue tennis courts, car parks, a sea-wall path, streets between; sky orange, pink and grey-blue, sea on the right |  |
| sam-4-cuban-drone.jpg | cream one-piece flying wing: long thin swept wings, a blunt body with a dark pointed nose, open hatch in its back with wires, upright fins at the wing tips with a small round badge; a second, grey, behind; on a white foam block on a bench | Y, all of it (first-strike-havana-job.md) |
| sam-5-havana-shipyard-night.jpg | seen across dark green water: a long pale quay wall, grey patrol ships with masts, one tall yellow jib crane on a green base left of the middle, blue-sided shed, two small white gabled sheds with worn lettering on the left, a dark hill and palms, dark smoke-grey sky | Y, all of it (first-strike-havana-job.md) |
| sam-6-hegseth-podium-both-hands.jpg | front on, waist up: dark check suit, white shirt, navy tie with red and white stripes, a flag-striped pocket square, small lapel pin, dark watch and ring; swept-back dark hair greying at the sides, heavy low brows, square jaw, light stubble; blue lectern with a round eagle seal lettered DEPARTMENT OF WAR; oval sign behind, a pale five-sided building on black, THE PENTAGON; wood panel and grey-blue walls | room, sign, lectern, seal, microphone: yes (him: his own chat) |
| sam-7-hegseth-podium-pointing.jpg | from the reporters' seats: blue suit, dark tie, pointing; US flag and two blue and white eagle flags; dark curtains; backs of heads and raised hands along the bottom | flags, curtains, heads: yes; raised hands left out on Sam's word (him: his own chat) |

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
| 1 | 5 | end | "History" is cut off at the end. | sound | audiokit.last_word: a take's last word is kept whole, for every film | no critique | fixed - the end of the word is kept (measured, not heard); new kind |
| 2 | 3, 5 | all | It's that pose you are addicted to again but no human ever uses. | pose | the rule stood only in guides/figure-rig.md; now in blocks_people reach, blocks_poses rest_on and film_plan.spot: a resting arm's elbow hangs | no critique | fixed - seen before: the first fix was a written rule, not the tool |
| 3 | 1 | 0-6 | make the drones come in quicker in scene 1 | choice | choice | no critique | choice: in from the first picture (first_strike_air.In) |
| 4 | 1 | 0-3 | hook text 'HESGETH SAVES AMERICA' | choice | choice | no critique | choice: on the picture, spelt HEGSETH; he is told |
| 5 | 1 | all | the buildings in shot 1 are a little wobbly in their lines | line | places_miami.own_line: the paper wobble was laid over the ruled towers; now kept off all of them. Also the water was painted last and cut near drones off at the shore: now laid at its own distance | no critique | fixed - walls and windows ruled straight; new kind |
| 6 | 5 | all | one of the reporters is facing sideways for the whole video. Maybe some shuffling, small movements among them. Maybe he and his colleague look at each other and raise eyebrows at 'neutralised' | acting | blocks_reporters.glance: a look at a neighbour always ends; pose: 'still' no longer nearly frozen | no critique | fixed - he faces front, he and the woman beside him turn at the word, brows up, turn back; the man in front sinks in his seat; new kind |
| 7 | 3, 5 | all | This reporter's neck seam/collar and left arm positioning are not right. | drawing | blocks_reporters: necks painted before the clothes, collar() goes round in front, _sleeve() starts where it is hidden | no critique | fixed - all six necks; both her arms are whole sleeves; new kind |

Decisions made (kept so a long session or a new session never has to rediscover them):
- 

Screenplay and title: given 28 Dec 2026 (the film's start)

## Kit found at the start
(kitfilm begin, 28 Dec: the empty list to fill by reading the catalogue)

## What we have, can adapt, must build
(Fill this by READING, before any question to Sam: read guides/kit-catalogue.md whole, once. One row per person, garment, hair, place, prop, pose, move, group and effect; also each reaction, exit and hand-over of a thing, and each side a known face is seen from (replayed on three past scripts, those were the ones missed). HAVE: as it is; ADAPT: say what changes; NEW: name the nearest piece you looked at; NONE: lines with nothing to draw (dialogue, rules), e.g. "12-30". Every numbered line is answered. Then `python3 source/kitlist.py check FILM`, and `sam FILM` prints the list that goes to Sam with the script. No prices.)
1. Film Title: First Strike
2. Real event: The US has attacked Cuba on dubious pretences
3. Satire: Hesgeth is disgustingly delighted by the disproportionate violence he has released.
4. SHOT 1. Showstopper scene: We stare over shimmering waters at the coastal edifice of Miami.
5. SHOT 1. Immediately from the camera's side, Cuban attack drones sweep into the view and begin filling the sky and streaking menacingly towards the city.
6. SHOT 1, line 1, the voice of Pete Hesgeth: "The United States was seconds away from a Cuban drone attack"
7. SHOT 2. Showstopper scene: New visual. We sweep horizontally over the skyline of Miami against a pink and blue morning sky.
8. SHOT 2. The Cuban drones are firing tiny blue lasers and missiles into the city.
9. SHOT 2. Skyscrapers are exploding. The streets are bursting into flames. All is total devastation. The city is being levelled.
10. SHOT 2, line 2, Hesgeth (continuing): "that would have levelled the entire east coast. This was the most dangerous moment in our nation's history."
11. SHOT 3. We cut to the Pentagon press room. Hesgeth is gawking in victorious glee towards reporters from the podium.
12. SHOT 3. The hidden-arm gag: his arm behind the podium, moving back and forth violently, implying he is masturbating. NOT DRAWN (see "What we draw"); a stand-in is put to Sam as question 1
13. SHOT 3. His pupils cross a tiny bit.
14. SHOT 3, line 3, Hesgeth (at the podium): "Luckily, we have taken action."
15. SHOT 4. Cut to Cuban drone factory and naval in Havana. It is the dark of night.
16. SHOT 4, line 4, Hesgeth (voice over): "This morning, we have stopped the threat of Cuban weapon supremacy."
17. SHOT 4. Showstopper scene: A genuinely hilarious amount of missiles streak in from every aerial direction and pulverise the facility in overwhelming flame and smoke. The missiles just keep coming and coming.
18. SHOT 4, line 5, Hesgeth: "Several school trips were visiting the facility at that time."
19. SHOT 5. (Back to podium. His eyes are even more crossed and his arm is moving at even faster speed). The arm: as row 12
20. SHOT 5, line 6, Hesgeth: "And we can confirm that those terrorists have been neutralised."
21. All assets built from scratch (Sam, 28 Dec: "I'd build all assets from scratch as you are on a better setting and model for it now."): every person, garment, place, prop, vehicle and effect seen in this film is drawn new; only the engine that joins, talks and lays the paper look is shared

| brief lines | thing (in Sam's kind of words) | HAVE / ADAPT / NEW / NONE | file | what changes, or the nearest piece looked at |
|---|---|---|---|---|
| 1-3 | lines with nothing to draw | NONE | - | title, event, satire |
| 4, 6 | Miami from the water: bay that shimmers, tree line, about 25 towers copied from photo 1 | NEW | - | nearest: places_sea.py (grey rough sea), places_site.py skyline (far grey town); neither used |
| 5, 8 | the Cuban drone, from photo 4: from behind, side on, from below and tiny in the distance | NEW | - | nothing in the kit flies; real wingspan to be looked up for sizes.py |
| 5, 8 | a swarm that enters past the camera and spreads, no two in step | NEW | film_plan.py | the plan has no word for things that fly: teach it one, for every film |
| 7, 9 | Miami from the air, sideways sweep: near roofs and streets, middle towers, far towers, bay, pink and blue morning sky, all as flat layers sliding at their own speeds (no 3D) | NEW | - | nearest: places_street.py; photos 2 and 3 |
| 8 | tiny blue lasers and small missiles from the drones, hitting where they point | NEW | - | nearest: cosmic.py (flat light) |
| 9, 17 | explosions, fire and smoke, flat and lumpy | NEW | - | nearest: fxsprites.py; drawn new on his ask |
| 9 | a tower that is hit, breaks, tips and falls in pieces; streets that catch fire and stay burning | NEW | - | nothing like it; practise first (question 5) |
| 6, 10, 16, 18 | his voice over pictures | HAVE | film_plan.py | plan word `voice: over` |
| 11, 14, 19, 20 | Pete Hegseth: head traced from photos, front on, talking, gleeful; check suit, striped tie, flag pocket square | NEW | - | new trace in references/faces/hegseth; the house way of drawing a body and swapping mouths stays (Sam, 26 Dec) |
| 13 | crossed eyes: taken out by Sam, 28 Dec | NONE | - | see brief row 22 |
| 22 | childlike joy at two strengths: his own looks "toy" and "toy big", eyes that follow the toy | NEW | - | nearest: actingset.py hopeful, proud |
| 12, 19 | the stand-in: a toy missile flown in one raised hand; in shot 5 faster, a toy drone in the other hand | NEW | - | nearest: the plan's `holds:` |
| 11, 19 | the Pentagon press room: lectern with round seal, oval sign, wood panel, grey-blue walls, US flag, two eagle flags, dark curtains | NEW | - | nearest: burnham_c.py lectern; photos 6 and 7 |
| 11, 19 | reporters from behind, along the bottom of the picture, no hands up | NEW | - | nearest: blocks_crowd.py from behind |
| 15, 16 | the Havana drone factory and naval yard at night, seen across the water: quay wall, patrol ships, yellow crane, sheds, hill, palms; drones on benches seen through an open shed door | NEW | - | nearest: places_boxroom.py (night light); photo 5 |
| 17 | missiles from every side, more and more, still coming when there is nothing left | NEW | - | same word of the plan as the drones |
| 18 | a school bus parked at the gate, seen before the first missile (his Y) | NEW | - | nothing in the kit; no child is ever drawn |
| 21 | the engine that joins, talks and lays the paper look | HAVE | film_plan.py | not an asset: shared by every film |

## Methods for this film (read before planning)
(methods.py at the film's start: the proven way for each kind of thing this film has; plan every person, place and move with these; a NO PROVEN WAY line is practised first or said to Sam plainly)
- Anyone seen from behind (brief: "back to"): the person's own back drawing; hands held in front are hidden, so choose a pose that reads from there. Tool: blocks_flat.py (back). Not: a pose that reads only from the front.
- Light in a place seen in more than one shot (brief: "night"): light from a real source in the place (window, lamp, moon), written once in the place's plan; compare every view of it on one sheet. Tool: places.py. Not: light set per shot (The Patriot 5 notes 39, 44, 47, 48). Proof: by eye.
- A leap, pounce or animal attack (brief: "attack"): the leap's path ends on the victim's chest and rides him down; the victim's own fall is still an old solid drawing: learn it flat first. Tool: attack.py; pounce.py; wolf.py; blocks_lap.py (onto a lap). Not: wolves that jumped over the man yet he fell (Open Wounds 13).
- Shock, a stare, any feeling (brief: "stare"): a feeling by name and strength, never a guessed setting. Tool: actingset.py; guides/acting-set.md. Not: eyes that could not open (The Patriot 5, 51).
