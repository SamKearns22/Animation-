# Notes for patriots-2-new: The Patriots 2, built again from nothing (one file, numbered; mark each done as it is fixed)


## Where things stand (the ONE handover, 15 lines at most: overwrite it at every stage switch; move the old one to notes/archive/FILM-handovers.md)
- **THE FILM IS FINISHED (chat 6, 25 Dec) and sent to Sam:** animations/patriots-2-new-vertical.mp4, 58.7 s, 1080 x 1920, 12 shots. His old film, animations/the-patriots-2-vertical.mp4, is untouched.
- **Chat count: chat 6 of 8. Animatic rounds used: 3 of 3.** Chats 7 and 8 not needed.
- **Checks at the end:** the clipping check says 6 lines, all rows of Exceptions; the film's own checks are answered under "Final: what was found".
- **Next:** nothing until Sam has seen it. If he sends notes: a fix chat (Opus, high), guides/fix-pack.md, `--redo SHOT` for what changes, then finish.py.
- **Needs Sam:** his notes, or his word that it is done; the Hook Text is his to give (never suggest one).
- **Read:** guides/fix-pack.md; here: Final: what was found, Decisions, Exceptions; story/patriots-2-new-plan.txt.
- **Lost / Added:** Lost the script's title card (his newer rule); Added nothing.
- **Open rule requests:** none
- **For Claude, if this film is ever drawn again (27 Dec):** a hand gesture now ends at a cut to another place; line 207's hand on the chest (shot screen) would be down in shot ambulance. To keep it as it was passed, write `patriot arms: R chest` in shot ambulance. Its word times are also up to .3 s earlier now (the first word of a line was heard in the silence before it), so moves hung on words come that much sooner and nearer the voice
- **For Claude:** the kept pictures of the final are only on chat 6's machine (574 MB, too big to keep online): a full redraw takes about an hour. Full size, a drawing helper grows from 2 to 4.7 GB in half an hour: use 3 (a folder on PYTHONPATH with a sitecustomize.py saying `import os; os.cpu_count = lambda: 3`) and start the same render again halfway: drawn pictures are kept.
- **Branches not merged, on purpose:** the three named under Sam's order, claude/dumbsday-v2-beards and claude/dumbsday-v2-final (Dumbsday, kept apart until it is posted); claude/patriots-2-new-chat5 holds one log file only.

## Final: what was found, and how each was mended (chat 6, 25 Dec; watched whole as frames over time, small and full size)
| shot | found | state |
|---|---|---|
| dinghy | getting up, the woman jumps 35 cm sideways in one picture (20.25 s; the film's own check said so and nobody had answered it) | mended in the tool: side on, whoever gets up brings the feet back under them first and ends where they stand (film_plan, PO.rise room) |
| bay, alone | the drip bag hangs clear of its hook and its tube ends in mid-air | mended in the tool: the bag has a loop on the hook, its line goes into the pump and on to him (`line X Z D`) |
| ambulance, bay, alone | the mask's tube and the wall's oxygen tube end beside each other, not joined; in the ambulance the far end stops on the mattress | mended in the tool: one tube with a joint; in the ambulance it ends on the oxygen panel |
| cuts at 8.25, 10.67, 16.58, 42.42, 48.83 s | "the sound leaps up 12 to 39 dB" | meant: each cut comes in a pause between words, and the brief puts a sound or a line there (keys, engine and wave slap, wave slap, doors, the doctor) |
| dinghy, ambulance, bay, doctor | "passes through" and "resting hand" lines, 1 to 8 cm | looked at full size: a mother's hand on her boy is meant; the rest are people standing shoulder to shoulder, the meeting hidden behind the bed or behind an arm |

## Animatic 3: what was found, and how each was mended (chat 5, 25 Dec: the last round; my own look, the clipping check, critique round 3, a stranger's look)
| shot | found | state |
|---|---|---|
| dinghy | the clasped hands come apart for some 2 s (18 cm at 23 s): two boats heave on their own (seen before: the hand-taking) | mended: he leans down to her, she stands 6 cm higher, both boats lie calmer. Why the first mend failed: the plan's check looked only at the moment a hand is taken. In the tool now: film_plan's faults follow a held hand till it lets go |
| dinghy | getting up, she goes through the grey-bearded man beside her (up to 21 cm) | mended: he sits 20 cm further along |
| crew, boat | hands leave the rail as the boat pitches (seen before in animatic 2: hands beside the rail) | mended in the tool: `hand R: on the rail .42` (film_plan, places_sea): the hand goes with the rail. The first mend was a fixed height |
| screen | as he falls off the chair his free arm hangs stiff across his chest like a loose piece, and through the desk | mended in the tool: whoever topples flings out the arm on the high side (film_plan.arms) |
| doors | arms and hands 3 to 5 cm into the door leaves | the doorway is 14 cm wider (1.98 m, as in a real hospital); what is left is in Exceptions |
| the six changed shots | a stranger asked again after the mends: each "has the other's hand (sure)", a woman being helped aboard | nothing new that is a fault |
| not faults (my judgement, critique round 3: 24 lines, 4 of them real and above) | seated on the chair (the thigh lies on the seat); night blue (decided: a dark room); arms over the chest (house style); cans plain on purpose; typing hands lift between jabs; the side wall and the back wall are different walls; crossed eyes and the hand on his chest are there at full size; the can falls off the far edge of the desk; two of the four crew in the dinghy shot; spray; passengers' legs behind the tube; twelve aboard; blanket over his legs; leads to a monitor out of the picture; the ambulance's yellow outside seen as a cut-away; its word cut as the camera goes in; staff looking at whoever speaks; the nurses push from behind; wall unit; heads bob as they walk out | left |

## Animatic 2: what was found, and how each was mended (chat 4, 25 Dec: the clipping check, my own look, a stranger's look and critique round 2)
| shot | found | state |
|---|---|---|
| dinghy | hand-taking: they never look at each other, her arm unreadable | mended: he leans down in profile, she reaches up in profile, eyes meet |
| dinghy, crew | the rail crosses their faces; hands beside it, not on it | mended in the tool (places_sea: .80 over the hull's edge, 1.1 m to whoever stands on the deck); the hands lie on it |
| crew | two of the four seem to salute | mended: one shades his eyes, once |
| alone | the camera pushes in on the curtain, his head in the corner | mended in the tool (film_plan._framed): a man lying on a trolley is framed where his head is drawn, not where he would stand |
| ambulance, bay, alone | his eyes look shut | mended: wide and alarmed |
| doors | the ambulance's orange trolley turns blue on the way in | mended: orange until the bay, where he is on the hospital's own bed |
| doors | arms brush the door leaves | mended: leaves swing wider, the two men walk 7 cm further in |
| bay, doctor | nurses and doctor half smile at bad news | mended: worried until "lunch" (then the smile is the joke) |
| doctor | shifty side glances | mended: the head turns with the eyes |
| room, nearer, screen | he reads blank | mended: stronger feelings, line by line |
| room | his knee in front of the desk's side | mended: he sits 8 cm further back |
| all with a boat or trolley | 80 of 95 clipping lines: people "inside" what they ride, hands "through" the keyboard they rest on | false alarms, mended in the tools (world.aboard, film_plan.arm, cover._merge) |
| not faults (my judgement) | circle hands, the hard edge of the screen's light, his own badges, no RNLI lettering (decided: no logos), electrodes on his jacket, no eye contact with us, the empty room after the topple, two of the four crew in the dinghy shot, the caption under the topple, the can gone off the desk (it rolls off), leads that run to a monitor out of the picture, the women smiling as they leave | left |

## Animatic 1: what was found, and how each was mended (chat 4, 25 Dec; each looked at as frames over time)
| shot | found | state |
|---|---|---|
| room, keys, screen | night room as bright as day | mended (chat 3), looked at moving: fine |
| room, keys | a black wedge over things right in front of the lit screen | mended in the places file: the light now starts at the desk top and is as wide as the desk (chat 3 had called it "not a fault"; it was one) |
| ambulance, bay, alone | a lone pink ball; legs over the blanket | mended (chat 3), looked at moving: gone |
| boat, crew | one pose for four | mended: one wipes spray, one shades his eyes, two hold the rail, one points; the camera takes in all four |
| crew | nobody grips the rail | mended |
| boat | spray like pebbles; sits level | mended in the tool (places_sea): torn flecks without a pen line; bow up 3 degrees under way |
| dinghy | eyes at us or at the sky | mended in the tool (film_plan.frame): a feeling's own glance no longer overrides a written `looks` |
| dinghy | far water "over" the legs | false alarm, mended in the tool (film_plan, cover.py): a boat with people aboard was unknown to the check, and equal colours fooled it |
| ambulance | param does not tend him | mended: both hands busy till her line, then folded |
| doors | through the door leaves; nobody pushes | mended in the tool (film_plan): a hand on a rail stays there while he walks, and `by TIME` is now kept exactly, so all four go at the trolley's pace |
| doors | the open doorway called a wall | mended in the tool (places_medical.swing_doors, world._in_hole) |
| keys | hands hover, no jab | mended in the tool: `types: hard` |
| keys | the screen's light "passes through" his hand | mended in the tool (cover.piece): a light over the whole picture tints what was recorded, so people in a dark room are really checked now |
| bay, doctor | doctor's body in nursea's forearm | mended: she stands 12 cm further back |
| doctor | nods barely seen, they leave one by one | mended: each nods twice, they go close behind each other |
| screen | badge slides, poppy hidden | not a fault: looked at 33 to 35 s, the arm turns and the badge goes with it |
| drawing time | a close-up of hands drew his giant head out of the picture: 50 s and 5 GB a drawing | mended in the tools (blocks_flat._head, blocks_side): 9 s |
| not faults | "nobody left at the end of the topple", A&E doors open and out of sight, his badge (his own design), AMBULANCE going out of frame as we push in | left |

## Sam's order (24 Dec, his words)
"Treat this content as brand new and rebuild the film from beginning to Final using all the tools kits and processes we use now. The test is to see what you produce with our improved project. Do not contact me or halt for any reason until you have a final film. This means it must be produced within eight chats. You will be permitted three rounds of animatics, review and critique before the final."
Then: "Good luck." and "If you happen to run out of usage before completion, it resets at 4:01am."
**So every chat on this film:** never asks Sam, never stops for a yes, sends him nothing until the final is done. His message is the yes to the beat sheet, cast, board, animatics and the final render. At most 8 chats (this page counts them) and 3 rounds of animatic. The checks and the handover still run; nothing about them goes to him before the final message.
**What we use from before:** the script (`prompts/patriots-2.md`) and his nine recordings (`source/audio/patriots2-*.m4a`). Never the old film's code or pictures (`animations/the-patriots-2-vertical.mp4` stays untouched). The new film: `animations/patriots-2-new-vertical.mp4`.
**Branches on 24 Dec not merged, on purpose:** claude/serene-brahmagupta-cpma9x (the Commons chat, still working, pushes itself), claude/dumbsday-v2-final (kept apart until Dumbsday V2 is posted), claude/commons-build-9 (Commons test scene, its own job).

## What he says on the recordings (heard 24 Dec; the subtitles follow these, not the script)
| line | file | words as spoken | speech, seconds in the file |
|---|---|---|---|
| 1 | patriots2-protester-1 | Dear RNLI, as a British patriot, I have the deepest respect for your work saving lives at sea. However, I have some concerns. | 0.6-11.4 |
| 2 | patriots2-protester-2 | I recognise the courage and resilience your people require to do what they do. | 0.4-5.7 |
| 3 | patriots2-protester-3 | What you fail to consider is that some of the so-called 'people' you go to rescue are those who I personally don't like. | 0.3-8.6 |
| 4 | patriots2-protester-4 | The lot of you are, on reflection, traitors. Consider this the start of a lengthy campaign of harassment in which I shall- | 0.5-9.0 |
| 4b | patriots2-protester-choke | (strangled noise; no subtitle) | whole |
| 5 | patriots2-paramedic-1 | He's treating us like a bloody taxi service. | 0.7-3.4 |
| 6 | patriots2-paramedic-2 | We believe it's a heart attack, Doctor. | 0.9-2.9 |
| 7 | patriots2-doctor-1 | This is an urgent situation. This man's life is clearly in serious danger. Unfortunately, I just don't like him personally. Shall we go get lunch? | 1.9-10.7 |
| 7b | patriots2-protester-gurgle | (unhappy gurgle; no subtitle) | whole |
Long pauses may be closed up, never the words. The first film ran 59.8 s with its first laugh at 23 s and lost people there: so the pauses are closed: see "Build plan" for the length.

## Decisions (made for him, 24 Dec; the final message names 1 and 2)
1. No title card and no Hook Text: his newer rules (no title by default; the Hook Text is his to give) replace the script's title line.
2. The insert of his fingers on the keys IS in: the script recommends it and it breaks the 11 s opening.
3. The Patriot keeps the balaclava on throughout, oxygen mask over the mouth hole.
4. Sound effects are in, only the ones the script names (list below).
5. Three drawings, no three-quarter (rule 38): shot 1 sees him side on at the desk (screen on the right), pushing in from the room's upper left; shot 4 is straight on from the screen.

## Plan extras (rules 24, 26, 28, 100): one row per person, set, prop, pose and move in the brief
KNOWN (its catalogue row) or NEW (drawn alone and looked at before the cast sheet). A prop's cell starts "NEW prop" or "KNOWN prop", one prop a row, reused ones too; once built, a NEW prop's cell names every function that draws it:
"NEW prop, drawn in MODULE.function, ...". "Real size; drawn at": its kind in source/sizes.py (add it after looking it up) and the size it is drawn at, or "1x"; "-" if not a prop. Another size than life needs Sam's own words in the cell.
Eyelines, holds, every sound effect and every bleeped word are listed under the table. No prices (Sam, 23 Dec).

| thing, build or risky move | KNOWN (where) or NEW | real size; drawn at (props) | why (3D? parts the camera sees) | stage |
|---|---|---|---|---|
| the bailer held | KNOWN prop, drawn in blocks_poses.bailer | cut 2L bottle; 0.10 x 0.17 m | no photo on file; put in by film_plan | drawn |
| the kit's chair | KNOWN prop, drawn in blocks_flat.chair | side chair; 0.47 x 0.92 m | photo references/newsdesk/chairs-1.jpg; put in by film_plan | drawn |
| the window | set piece, drawn in places_furniture.wall_window | wall window; 1x | photo references/blessed/12-cell-prefab-guardian.jpg; put in by film_plan | drawn |
| wall picture, 2 of them | set piece, drawn in places_furniture.wall_picture | - | photo references/sitting/oval-office-armchairs-sofas.jpg; put in by film_plan | drawn |
| the door | set piece, drawn in places_furniture.wall_door | wall door; 1x | photo references/midterminal/oval-4-desk-cream.jpg; put in by film_plan | drawn |
| the bed | set piece, drawn in places_boxroom.single_bed | single bed; 1x | photo references/patriots-2-new/bedroom-1.jpg; put in by film_plan | drawn |
| the open box | set piece, drawn in places_boxroom.cardboard_box | cardboard box; 1x | photo references/patriots-2-new/cardboard-boxes-1.jpg; put in by film_plan | drawn |
| the desk | set piece, drawn in places_furniture.desk | desk; 1x | photo references/dwpd/02-jobcentre-desks-empty.jpg; put in by film_plan | drawn |
| the computer | set piece, drawn in places_boxroom.computer_monitor | computer monitor; 1x | photo references/patriots-2-new/bedroom-2.jpg; put in by film_plan | drawn |
| the keyboard | set piece, drawn in places_boxroom.keyboard | keyboard; 1x | photo references/dwpd/02-jobcentre-desks-empty.jpg; put in by film_plan | drawn |
| curry tub, 3 of them | set piece, drawn in places_boxroom.curry_tub | curry tub; 1x | photo references/patriots-2-new/takeaway-1.jpg; put in by film_plan | drawn |
| the sauce pot | set piece, drawn in places_boxroom.sauce_pot | sauce pot; 1x | photo references/patriots-2-new/takeaway-1.jpg; put in by film_plan | drawn |
| lager can, 4 of them | set piece, drawn in places_boxroom.lager_can | lager can; 1x | photo references/patriots-2-new/crushed-can-1.jpg; put in by film_plan | drawn |
| the lifeboat | set piece, drawn in places_sea.lifeboat | lifeboat; 1x | photo references/patriots-2-new/lifeboat-crew.jpg; put in by film_plan | drawn |
| the dinghy | set piece, drawn in places_sea.dinghy | dinghy; 1x | photo references/patriots-2-new/dinghy-1.jpg; put in by film_plan | drawn |
| the trolley | set piece, drawn in places_medical.trolley | trolley; 1x | photo references/patriots-2-new/trolley-1.jpg; put in by film_plan | drawn |
| the monitor | set piece, drawn in places_medical.monitor_box | monitor on its bracket; 1x | photo references/patriots-2-new/patient-monitor-1.jpg; put in by film_plan | drawn |
| the doors | set piece, drawn in places_medical.swing_doors | swing doors; 1x | photo references/patriots-2-new/swing-doors-1.jpg; put in by film_plan | drawn |
| wall sign, 2 of them | set piece, drawn in places_medical.wall_sign | - | photo references/patriots-2-new/swing-doors-2.jpg; put in by film_plan | drawn |
| the noticeboard | set piece, drawn in places_furniture.wall_board | - | photo references/dwpd/02-jobcentre-desks-empty.jpg; put in by film_plan | drawn |
| clinical bin, 2 of them | set piece, drawn in places_medical.clinical_bin | clinical bin; 1x | photo references/patriots-2-new/bay-2.jpg; put in by film_plan | drawn |
| wall rail, 2 of them | set piece, drawn in places_medical.wall_rail | - | photo references/patriots-2-new/bay-1.jpg; put in by film_plan | drawn |
| the gas panel | set piece, drawn in places_medical.gas_panel | gas panel; 1x | photo references/patriots-2-new/bay-1.jpg; put in by film_plan | drawn |
| the glove boxes | set piece, drawn in places_medical.glove_boxes | glove boxes; 1x | photo references/patriots-2-new/bay-2.jpg; put in by film_plan | drawn |
| the sink | set piece, drawn in places_medical.ward_sink | ward sink; 1x | photo references/patriots-2-new/bay-1.jpg; put in by film_plan | drawn |
| the curtain | set piece, drawn in places_medical.ward_curtain | ward curtain; 1x | photo references/patriots-2-new/bay-1.jpg; put in by film_plan | drawn |
| the monitor | set piece, drawn in places_medical.patient_monitor | patient monitor; 0.34 x 1.45 m (the monitor) | photo references/patriots-2-new/patient-monitor-1.jpg; put in by film_plan | drawn |
| the drip stand | set piece, drawn in places_medical.drip_stand | drip stand; 1x | photo references/patriots-2-new/bay-2.jpg; put in by film_plan | drawn |

Shot board sent: (rule 11: `rough.py board FILM OUT.jpg`, send it, then `rough.py sent FILM OUT.jpg --delivered --board`)

## The brief as a checklist: every detail of Sam's brief and notes, ticked before the first animatic
| # | from the brief or a note (copied word for word: wording, asterisk and bleep counts, positions, colours, props) | done? |
|---|------|------|
| 1 | His room at night: a dark box room; the only light is the computer screen, a cool blue glow on his balaclava, hands and the desk, everything else near-black blue shadow | yes: room |
| 2 | On the desk: empty curry takeaway tubs (foil and plastic, lids askew); a few crushed and upright cans of lager; the keyboard and mouse. Plain cans and tubs, no brands | yes: room |
| 3 | Slow push-in from the upper left of the room towards his face, moving from the first frame; his first line starts within about half a second | yes: room; line at 0.3 s |
| 4 | He types and we hear what he types in his own voice; the keyboard clicks follow the rhythm of his words (his mouth stays still: heard, not spoken) | yes: room, nearer, screen |
| 5 | Cut once to an insert of his fingers jabbing the keys beside a lager can, then back to the push-in | yes: keys, 8.3 s |
| 6 | The protester is the same man as in The Patriots: black balaclava with only his eyes showing, black jacket and combat trousers, his arm badge and felt-tip doodle badge | yes: people file |
| 7 | The lifeboat skims the rough, grey English Channel under a low sky, spray off the bow; volunteer crew stare ahead, concerned and serious | yes: boat, crew |
| 8 | The lifeboat: navy hull, orange top, crew in yellow; no RNLI or NHS logo anywhere | yes: boat |
| 9 | The lifeboat draws alongside an overloaded grey inflatable: about a dozen people, mostly working-age men, Middle Eastern and African; dignity and individual faces, orange life jackets on most, soaked, cold, tired; never the joke | yes: dinghy: twelve people |
| 10 | A crew member reaches out a hand | yes: dinghy, 21 s |
| 11 | His room from the screen's side: the camera sits where the monitor is, straight at his lit face, pushing in slowly, closer now | yes: screen |
| 12 | In the same shot: his eyes cross; a strangled sound; he clutches his chest and topples sideways off his chair, out of frame; a can rolls off the desk | yes: screen, 33-37 s |
| 13 | Inside the ambulance: he lies on the stretcher, balaclava on, oxygen mask over the mouth hole, monitor leads attached | yes: ambulance |
| 14 | A male and a female paramedic tend him calmly; she has the line; he (the male paramedic) rolls his eyes in agreement | yes: ambulance, 40 s |
| 15 | The ambulance: green and yellow checks and the word AMBULANCE | yes: ambulance |
| 16 | He is wheeled through the doors of A&E on a trolley with medical staff around him; a generic A&E sign | yes: doors |
| 17 | They gather round the bed. The doctor: white British, forties, calm, kind-looking. Female paramedic: heart attack line. The doctor nods | yes: bay |
| 18 | Stay on the doctor for the whole speech: steady medium close-up, no cutaways, the same even tone; then, still on the doctor, everyone nods agreeably and they all walk off together, chatting | yes: doctor |
| 19 | The protester alone on the trolley in the empty bay; the monitor beeps steadily; an unhappy gurgle; hard cut to black, picture and sound together | yes: alone |
| 20 | The echo is clear in timing and subtitles: 'people I personally don't like' / 'I just don't like him personally' | yes: subtitles |
| 21 | Play it completely straight; nobody winks; the staff are calm, professional and pleasant as they walk away | yes: faces calm |
| 22 | No gore, no death, nothing frightening | yes: yes |
| 23 | Everyone has legs and feet; every background person has a clear action; props at real size | yes: seen on every sheet |
| 24 | Everything that matters inside the safe area (x 60-900, y 310-1500) | yes: checker |
| 25 | No single shot longer than about 6-8 seconds, except the doctor's speech | yes: room 8.3, dinghy 8.6, screen 12.7 s: the push and the topple are one shot in the script |
| 26 | Sounds, only these: keys in step with his words; a can clink; the chair crash and the can rolling; the lifeboat's engine, single wave slaps and spray bursts on the cuts, one gull; the ambulance monitor's beep and the stretcher's rattle; A&E doors swinging, trolley wheels, footsteps, the staff's chatter fading, the steady beep, the gurgle, the cut. No music, no constant noise beds | yes: 26 made sounds |

## References as checklists: what each photo shows, and whether ours matches (compare.py)
| reference | what it shows (count, colours, positions, facing, brands, proportions) | ours matches? |
|---|------|------|
| references/patriots-2-new/lifeboat-crew.jpg | navy hull with a thin red line under a white edge, sheer rising to a sharp bow; orange wheelhouse with a sloped front and 4 dark windows a side; orange upright at the back with a mast, two aerials; grey rails all round; crew stand at the back of the roof | yes, looked beside it 25 Dec; our crew stand on the foredeck, not the roof, so their faces show |
| references/patriots-2-new/lifeboat-plan.jpg | 13.6 m long, 4.5 m wide; grey deck; orange house on the middle and rear | yes: 13.6 x 4.4 m |
| references/patriots-2-new/crew-1.jpg | yellow jacket, black high trousers, red life jacket with black straps and reflective strip, white round helmet |  |
| references/patriots-2-new/dinghy-1.jpg, dinghy-2.jpg | long dark grey tubes, blunt upturned bow; people sat astride and along the tubes facing out and in; orange life jackets over dark coats and hoods | yes: tubes, turned-up bow, rope, engine; eight on the far tube facing us, four side on along the near one |
| references/patriots-2-new/ambulance-in-1.jpg | white walls, grey-green seats, long low window, cupboards along the top, stretcher along the wall, white pillow, black straps, yellow-green hi-vis hung up, clock | yes, looked 24 Dec |
| references/patriots-2-new/ambulance-in-2.jpg | yellow back with red and yellow slanted stripes, open doors |  |
| references/patriots-2-new/paramedics-1.jpg | bottle green short-sleeved shirt with a collar, breast pockets, green epaulettes, black belt, green cargo trousers, black boots |  |
| references/patriots-2-new/bay-1.jpg, bay-2.jpg, bay-3.jpg | white walls with a thin orange rail, grey floor, blue curtain on a ceiling track, socket panel, sink with two dispensers, yellow lidded bins, monitor on an arm, trolley in the middle | yes, looked 24 Dec |
| references/patriots-2-new/trolley-1.jpg, trolley-2.jpg | blue mattress in two parts, backrest raised, white frame, folding rails with 4-5 posts, 4 grey-tyred castors | yes, looked 24 Dec |
| references/patriots-2-new/doctor-1.jpg | light blue V-neck scrubs, a chest pocket, dark blue stethoscope round the neck |  |
| references/patriots-2-new/takeaway-1.jpg | foil trays with crimped rims and white card lids, clear plastic tub, round sauce pots with orange smears | yes, looked 24 Dec |

## Exceptions: anyone or anything a check is told to leave out, one row each, looked at full size
| check | who | why | looked at full size (sheet, panel) |
|---|---|---|---|
| clipping | patriot's right forearm and the near can, 8.75 s, 3 cm | he is hitting it: that is the shot | yes, 25 Dec, frames 8.4-8.9 s |
| clipping | param's left arm and the door leaf (or the wall) beside him, 43.75-44.00 s, 5 cm | he walks through the opening; nothing shows on the picture | yes, 25 Dec, frames 42.7-45.2 s, again after the doorway was made wider |
| clipping | doctor's left thigh and nursea's left hand, 59.00 s, 6 cm | he walks off past her, both behind the bed: the bed hides it | yes, 25 Dec, frames 58.4-59.7 s |
| clipping | patriot, shot screen, "COULD NOT TEST: drawn without blocks_people.draw" | the fall draws him on a page of its own and turns the page (blocks_topple); looked at by eye | yes, 25 Dec, every frame 33.9-35.6 s |
| clipping | far water over dinh's legs, 17.00 s, 75 dots | a sliver between two boats at the first frame of the shot | yes, 25 Dec, 17-18 s |

## Notes
Every chat on this film writes each of Sam's notes as a ROW here; `handover.py end` stops until it has.
- **Choice or mistake first:** a choice (taste, or what he wants once he sees it) is made as asked; its status starts "choice:" and its "tool that let it through" is "choice". A mistake (what was described did not come out right) takes the steps in guides/fix-pack.md. Unsure: ask him.
- **Status:** one line of what was done, and "new kind" or "seen before" (the first fix went into a picture: mend the tool).
- **Line:** its line in guides/critique-checklist.md, or a new one.
- **Tool that let it through:** the tool, step or guide, and what was changed in it so it can't happen again. "New" if none does this yet.
- **Critique saw it?** yes, no, or "no critique".

| # | shot | time | note | line | tool that let it through | critique saw it? | status |
|---|------|------|------|------|--------------------|------------------|--------|
| 1 |      |      |      |      |                    |                  | open   |

Decisions made (kept so a long session or a new session never has to rediscover them):
- 

Screenplay and title: given 24 Dec 2026 (the film's start)

## Kit found at the start
(kitfilm begin, 24 Dec: the empty list to fill by reading the catalogue)

## What we have, can adapt, must build
(Fill this by READING, before any question to Sam: read guides/kit-catalogue.md whole, once. One row per person, garment, hair, place, prop, pose, move, group and effect; also each reaction, exit and hand-over of a thing, and each side a known face is seen from (replayed on three past scripts, those were the ones missed). HAVE: as it is; ADAPT: say what changes; NEW: name the nearest piece you looked at; NONE: lines with nothing to draw (dialogue, rules), e.g. "12-30". Every numbered line is answered. Then `python3 source/kitlist.py check FILM`, and `sam FILM` prints the list that goes to Sam with the script. No prices.)
1. His room at night: a dark box room; the only light is the computer screen, a cool blue glow on his balaclava, hands and the desk, everything else near-black blue shadow
2. On the desk: empty curry takeaway tubs (foil and plastic, lids askew); a few crushed and upright cans of lager; the keyboard and mouse. Plain cans and tubs, no brands
3. Slow push-in from the upper left of the room towards his face, moving from the first frame; his first line starts within about half a second
4. He types and we hear what he types in his own voice; the keyboard clicks follow the rhythm of his words (his mouth stays still: heard, not spoken)
5. Cut once to an insert of his fingers jabbing the keys beside a lager can, then back to the push-in
6. The protester is the same man as in The Patriots: black balaclava with only his eyes showing, black jacket and combat trousers, his arm badge and felt-tip doodle badge
7. The lifeboat skims the rough, grey English Channel under a low sky, spray off the bow; volunteer crew stare ahead, concerned and serious
8. The lifeboat: navy hull, orange top, crew in yellow; no RNLI or NHS logo anywhere
9. The lifeboat draws alongside an overloaded grey inflatable: about a dozen people, mostly working-age men, Middle Eastern and African; dignity and individual faces, orange life jackets on most, soaked, cold, tired; never the joke
10. A crew member reaches out a hand
11. His room from the screen's side: the camera sits where the monitor is, straight at his lit face, pushing in slowly, closer now
12. In the same shot: his eyes cross; a strangled sound; he clutches his chest and topples sideways off his chair, out of frame; a can rolls off the desk
13. Inside the ambulance: he lies on the stretcher, balaclava on, oxygen mask over the mouth hole, monitor leads attached
14. A male and a female paramedic tend him calmly; she has the line; he (the male paramedic) rolls his eyes in agreement
15. The ambulance: green and yellow checks and the word AMBULANCE
16. He is wheeled through the doors of A&E on a trolley with medical staff around him; a generic A&E sign
17. They gather round the bed. The doctor: white British, forties, calm, kind-looking. Female paramedic: heart attack line. The doctor nods
18. Stay on the doctor for the whole speech: steady medium close-up, no cutaways, the same even tone; then, still on the doctor, everyone nods agreeably and they all walk off together, chatting
19. The protester alone on the trolley in the empty bay; the monitor beeps steadily; an unhappy gurgle; hard cut to black, picture and sound together
20. The echo is clear in timing and subtitles: 'people I personally don't like' / 'I just don't like him personally'
21. Play it completely straight; nobody winks; the staff are calm, professional and pleasant as they walk away
22. No gore, no death, nothing frightening
23. Everyone has legs and feet; every background person has a clear action; props at real size
24. Everything that matters inside the safe area (x 60-900, y 310-1500)
25. No single shot longer than about 6-8 seconds, except the doctor's speech
26. Sounds, only these: keys in step with his words; a can clink; the chair crash and the can rolling; the lifeboat's engine, single wave slaps and spray bursts on the cuts, one gull; the ambulance monitor's beep and the stretcher's rattle; A&E doors swinging, trolley wheels, footsteps, the staff's chatter fading, the steady beep, the gurgle, the cut. No music, no constant noise beds

| brief lines | thing (in Sam's kind of words) | HAVE / ADAPT / NEW / NONE | file | what changes, or the nearest piece looked at |
|---|---|---|---|---|
| 6 | The Patriot, balaclava, jacket, badges | HAVE | source/blocks_people.py | `head: house patriot` brings his own traced head, body and clothes |
| 1,2,3 | his box room side on and front on | NEW | source/places_boxroom.py | dressed room (home) with desk, monitor side and back on, tubs, cans, single bed, flag-free posters; built from places_furniture pieces |
| 1 | screen light in a dark room, one hard-edged shape | NEW | source/places_boxroom.py kind `screen light` | nearest: places_rooms night / moonbeam (soft); ours is flat |
| 2 | foil and plastic curry tubs, cans upright and crushed | NEW | source/places_boxroom.py | ref takeaway-1; nearest: can (places_shop) |
| 4,5 | typing hands in step with his words | ADAPT | source/blocks_poses.py | arms 'keys'; keyed from words.times |
| 7,8 | all-weather lifeboat, side on, navy and orange, no lettering | NEW | source/places_sea.py | refs lifeboat-crew, lifeboat-plan |
| 7 | rough grey sea and low sky, flat | NEW | source/places_sea.py | nearest: seascape.py (dusk, painted) |
| 7,8 | crew: yellow jacket, black salopettes, red life jacket, white helmet | NEW | source/blocks_uniforms.py | ref crew-1 |
| 9 | grey inflatable | NEW | source/places_sea.py | refs dinghy-1, dinghy-2 |
| 9 | twelve people, orange life jackets on most | ADAPT | blocks_folk.py faces + life jacket (NEW garment, blocks_uniforms.py) | sat low on the tubes; each his own move |
| 10 | a hand reached out and taken | HAVE | source/physical.py | the plan's `hand R: on B` |
| 12 | eyes cross; hand to chest; topple sideways out of frame front on | NEW | source/blocks_topple.py | nearest: blocks_acts stumble (side only); falls job R24 is by another chat, take it if it is on the main line first |
| 12 | a can rolls off the desk | NEW | film extra(t) | weight by numbers |
| 13,16,19 | him lying on a trolley side on, mask and leads | ADAPT | blocks_acts lie_back on the trolley's top; mask NEW in places_medical.py | backrest up a little |
| 13,15 | ambulance saloon | NEW | source/places_medical.py | refs ambulance-in-1, -2; the word AMBULANCE on the open door, checks along the wall |
| 14 | two paramedics: green shirt, epaulettes, green trousers | NEW | source/blocks_uniforms.py | refs paramedics-1, -2 |
| 16 | A&E doors that swing, sign | NEW | source/places_medical.py | nearest: double doors (places_parts) |
| 16,17,19 | hospital bay: trolley, monitor, curtain, sink, bins | NEW | source/places_medical.py | refs bay-1, -2, -3, trolley-1, -2 |
| 17 | doctor: blue scrubs, stethoscope, lanyard; nurses in tunics | NEW | source/blocks_uniforms.py | ref doctor-1 (clothes only; ours is white British, forties) |
| 18 | everyone nods and walks off | HAVE | source/film_plan.py | the plan's `nods`, `walks` |
| 26 | the named sounds | NEW | source/patriots_2_new_sound.py | nearest: source/audiokit.py (effects, mixing); the pour and fire sounds of finished films are history only |
| 11 | his room from the screen's side | NEW | source/places_boxroom.py | the same plan as brief line 1, a second camera |
| 20,21,22,23,24,25 | how it is played and framed: the echo, straight faces, nothing frightening, legs and feet, the safe area, shot lengths | HAVE | source/film_plan.py | kept in the plan and looked at in every animatic, nothing to build |

## Methods for this film (read before planning)
(methods.py at the film's start: the proven way for each kind of thing this film has; plan every person, place and move with these; a NO PROVEN WAY line is practised first or said to Sam plainly)
- Hair (people: A (side); people: B (bob)): a real person's is traced with their head from their own photos, one shape every view is taken from: name the signature traits first, no skin where the photos show hair; an invented person's is one of the kit's cuts. One version to Sam, never three. Tool: blocks_face.py (references/faces/NAME/trace.py); blocks_folk.HAIR. Not: pieces nudged per view by eye (Jensen Huang v1: "clearly the wrong tool"). Proof: rule 97.
- A woman's or a child's build (people: B): the people file says woman, man or an age, and a build word; the figure is that build's own, never a man's with another head. Tool: blocks_shapes.py. Not: a man's body with a woman's head (Open Wounds 5, 7).
- Sitting, standing up, sitting down (brief: "sit"): the plan's `sits:` with the seat's real height; lap and knees show front on, the feet never move as they rise. Tool: blocks_poses.py (sit, rise); blocks_seats.py. Not: hand-built legs per shot (DWP'd 3, twice).
- Anyone seen from behind (brief: "back to"): the person's own back drawing; hands held in front are hidden, so choose a pose that reads from there. Tool: blocks_flat.py (back). Not: a pose that reads only from the front.
- A crowd or a group on screen (brief: "protest"): invented people who all differ, each on their own rhythm; offer Sam ways to vary their behaviour before their moves are built (rule 94). Tool: blocks_crowd.py; blocks_folk.py; research/crowds-and-big-action.md for a mass crowd. Not: a crowd of near copies (The Patriot 5 notes 6, 13). Proof: rule 94.
- Light in a place seen in more than one shot (brief: "night"): light from a real source in the place (window, lamp, moon), written once in the place's plan; compare every view of it on one sheet. Tool: places.py. Not: light set per shot (The Patriot 5 notes 39, 44, 47, 48). Proof: by eye.
- One person touching another, or a hand on a thing (brief: "push"): the plan's `hand R: on NAME` or `holds:`; it lands on the other person's own drawing, and says so when it cannot reach. Tool: film_plan.py; physical.py. Not: a hand floating on Barlow's chest (Huang-derful 27).
- A new or complex move among people and things (brief: "reach"): the plan's words first (walks, holds, does); what they cannot say is worked out in metres before drawing, and only what passed is drawn. Tool: film_plan.py; moveplan.py (its MAP). Not: moves posed by eye then fixed note by note (Coplifting robber, chats 7-13). Proof: rule 102.
- Someone lying down (brief: "lies"): seen from the side: `does: lie_down`, `lie_back`, `lie_front`, `get_up`. From above or curled up there is only the old solid body: ask Sam. Tool: blocks_acts.py; lying.py. Not: a standing drawing laid on its side; balloon heads (Sam, 10 Nov).
- A punch, kick or shove (brief: "slap"): a bout: each blow lands on the other person's own drawing, and they move on the picture after. Tool: blocks_bouts.py. Not: a reaction before contact; a light hit felling a man. Proof: Sam, 23 Dec.
- A leap, pounce or animal attack (brief: "attack"): the leap's path ends on the victim's chest and rides him down; the victim's own fall is still an old solid drawing: learn it flat first. Tool: attack.py; pounce.py; wolf.py; blocks_lap.py (onto a lap). Not: wolves that jumped over the man yet he fell (Open Wounds 13).
- A nod, a bow, looking up or down (brief: "bow"): the plan's `nods:` and `looks:`, sized to the shot by themselves. Tool: film_plan.py. Not: a nod that slid the head (Open Wounds 26).
- Shock, a stare, any feeling (brief: "stare"): a feeling by name and strength, never a guessed setting. Tool: actingset.py; guides/acting-set.md. Not: eyes that could not open (The Patriot 5, 51).
- Staging Sam gave a reference for (brief: "as in the"): stage from Sam's reference first, then fit the shot. Tool: the plan's staging. Not: two-shot staging that ignored his reference (DWP'd).
- NO PROVEN WAY YET: a horse, a car crash, swimming (brief: "crash"). First: say so to Sam plainly; practise it (guides/pose-kits.md).

| not kit | patriots-2-new-people.txt | this film's own people |
| not kit | patriots-2-new-places.txt | this film's own places (its new pieces get their rows when built) |
| not kit | patriots-2-new-plan.txt | this film's own plan |

Sam, 24 Dec, 23:05: "Do you understand the task?" Answered yes in chat 1, with what it was taken to mean.

## Build plan (chat 1, 24 Dec; for the building chats, in this order)
**Length:** the voices alone are about 51 s with pauses closed, so the film is about 55 s, not 48. First laugh by 8 s: the picture (balaclava, polite letter), then "personally don't like" at about 24 s.

| shot | seconds (rough) | place, camera | who |
|---|---|---|---|
| 1 room, side on, slow push from upper left | 0-8.2 | boxroom, view side | patriot sat at the desk, screen on the right |
| 2 insert, hands and can | 8.2-9.6 | boxroom, view side, tight on the keys | patriot |
| 3 side on, nearer | 9.6-11.2 | boxroom, view side | patriot |
| 4 lifeboat | 11.2-16.8 | sea, view boat (all of her), then nearer, view crew | crewa-d |
| 5 dinghy alongside | 16.8-25.4 | rescue, view dinghy | crew + twelve |
| 6 straight on from the screen, choke, topple | 25.4-37.4 | boxroom, view screen | patriot |
| 7 ambulance | 37.4-41.6 | ambulance, side on | patriot lying, paraf, param |
| 8 A&E doors | 41.6-43.4 | corridor, straight on or side on | five of them and the trolley |
| 9 bay | 43.4-46.8 | bay, side on | all |
| 10 doctor | 46.8-56 | bay, chest up | doctor, the rest behind and beside |
| 11 alone | 56-58.5 | bay, side on, wider | patriot |

1. DONE, except the oxygen mask and the leads. **`source/blocks_uniforms.py`** (new, shared): paramedic, scrubs C, tunic C, crew (jacket, high trousers, life jacket, helmet), life jacket C over any coat, hospital mask and leads. How: a garment is `FL.KIT['name'] = dict(paint=, collar=, arm=, leg=, over=)` drawn with `blocks_dd_b.On` (copy the shape of `blocks_chamber.py`), over `plain_tee` / `plain_jumper`. `flat: WORDS` of a people file goes to `blocks_chamber.dress_as` from `blocks_people._dressed` (line 178 or so): make that send words it does not know to `blocks_uniforms.dress_as`. Each beside its photo (`garmentcheck.py`; photos in `references/patriots-2-new/`, copy the worn ones to `references/garments/`).
   Known and small: from the side the life jacket's front panel is mostly behind the arm (as in life).
2. DONE (chat 2). **`source/places_boxroom.py`, `source/places_medical.py`, `source/places_sea.py`** (new, shared). A piece is `@piece(...)` from `places_furniture.py` drawn with its `Fr` (box, cushion, drum, parts: true from any camera). Register new modules where `places_furniture` is loaded. New props need their photo line in `references/props.txt` and a real size in `source/sizes.py`.
   - `screen light`: an `overall=True` kind (as `places_rooms.night`) that turns the whole picture near-black blue, then shows the drawing in cool blue inside ONE hard-edged flat shape thrown from the monitor. No gradient, no glow (`guides/satire.md` The look). First check that overall kinds are laid over the people too.
   - The sea is flat: three or four bands of lumpy wave shapes, hard-edged white crests, each band sliding and heaving on its own; the boats pitch on the same swell; spray from `fxsprites.py`.
   Working marks (all in story/patriots-2-new-places.txt metres; a person's plan lines):
   - boxroom: patriot `at 0.2 0.95`, `sits: 0.46 on a chair`, `hand R: on the keyboard`, `hand L: on the keyboard`; `faces right` in room-side, `faces us` in room-screen. From the front a check may say his hands are 8 cm short of the keyboard; the picture shows them on it: look before changing it.
   - ambulance: `patient rides: the trolley` (no mark), paraf `at 0.02 1.42`, param `at 0.66 1.42`, both `faces us`.
   - corridor: `rolls: the trolley from 0 7.6 to 0 3.4`, `changes: the doors swing 0 0 to 86 84`; staff beside the trolley further out than 0.62 to each side, or they stand in it.
   - bay: doctor `at 0.75 3.0`, paraf `at 0.25 3.0`, param `at 1.45 2.6, faces left`.
   - sea, views boat and crew: each `rides: the lifeboat`; crewc `at 2.5 10.6`, crewa `at 3.2 10.2`, crewb `at 3.9 10.2`, crewd `at 4.8 10.4`, all `faces right`. A hand on the rail and concerned faces are still to be given.
   - rescue, view dinghy: crewb `at 0.4 10.2`, crewd `at 1.6 10.2`, `rides: the lifeboat`. In the dinghy, each `rides: the dinghy` and `sits: 0.46`: far tube at 8.72, faces us: dine -2.75, dinf -1.9, dind -1.05, dinc -0.25, dina 0.55, boy 1.15, dinh 1.85, dinb 2.65; near tube at 7.28: ding -1.94 right, dini -0.54 left, dinj 0.71 right, dink 1.88 left. All twelve faces show. The lifeboat comes alongside: `rolls: the lifeboat from -9 11.6 to -3.2 11.6, from start by start +4, slowing` (marks stay as given: they are places on the boat).
   - The rolling can: `places_boxroom.can(F, state, c, s, r, at, roll)`.
   Known and small: a short stray tick at the blanket's lower corners from the foot. A drawing with fourteen people takes about 20 s: draw those shots in several processes.
3. **The topple** (front on, sideways out of the picture): if the falls job (R24) is on the main line by then, use its fall from a chair; else `source/blocks_topple.py`, by weight: hand to chest, a held beat, the lean past the balance point, speeding up all the way, the chair going with him.
4. **The plan** `story/patriots-2-new-plan.txt`: takes by `audio patriots2-protester-1` and so on; line 4b and 7b (choke, gurgle) as `sound:` lines. The long silences at the head of the files are cut by the loader; check with `film_plan.py times`. His typing: `arms: keys` and jabs on the word times (`words.times`). Then `faults`, stills, the critique, animatic 1.
5. **Sounds** made in code (`audiokit.py`), only those in brief line 26, each placed by a `sound:` line.
