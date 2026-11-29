
## Notes fixed (moved 28 Nov, notes chat 5)
| 1 | cast sheet | front | "strange vertical lines in the belly area" | new | none: I looked at the sheet at phone size only, not each body at full size (Seeing like Sam, 1); no check sees pieces drawn for an old body landing inside a new one | no critique | fixed: Patriots 3's belly-swell edges no longer drawn; the shared body has a 'stout' build (belly in its own outline, side and three-quarter too). No check yet (redesign chat 2): pieces drawn for an old body landing inside a new one need a check that knows which body each piece was made for; to learn first |
| 3 | cast sheet | side, three-quarter | "Fix your notes": my named faults (collar a box beside the neck with a zip in the air; the chin's dark V) | new | none (I named them myself, unfixed) | no critique | fixed: the knit's neck stops at the collar so the collar wraps round it; zip and hem fitted to the stout body; ribs stop above the chin's bottom rings. Check: kittest collar_band_every_view (the collar box, after note 4); the chin's V: no check yet, it needs a test of the knit's ribs against the chin's outline |
| 4 | cast sheet | all but front | "what is the grey box at the neck? It isn't on the front pose but it is with all the others" | new | none: my turned knit neck was shortened (note 3) and uncovered Patriots 3's flat lighter collar block; I looked at the collar side on only | no critique | fixed (redesign chat 2): the collar a band in the jacket's own black wrapped round the neck's foot, every view including the front (front knit neck now stops at the band); shared source/collars.py stand_band (sp collar='band'), Patriots 3 unchanged; check: kittest collar_band_every_view (catches the old box in 4 of 5 views, passes the band); sheet v3 sent |
| 6 | boat, tower | crew | "The other people in the boat and tower need to be Patriot Platform members just like our main character. All white British men, different but in the same or similar outfit to the Patriot. Analyse Dover protests for references." | new | none: the boat panel and both practice clips used the practice stand-ins (the crowd pack), never the film's crew | no critique | fixed: Boat and Tower take the film's men with their clothes (sp['_dress']); patriots5_cast.boat_men() and tower_men(); Dover refs: references/patriots5/dover (BBC, 13 photos: black hoodies, black joggers, balaclavas, hoods up); Lee's and Wayne's skin round the eyes fairer. No check: the boat and tower now take their men only from boat_men()/tower_men(), which build them from CREW; the stand-ins can no longer reach a film frame |
| 7 | boat | Patriot | "Include The Patriot in the boat, at the front, not outside it." | new | none (the panel put him beside the boat for size) | no critique | fixed: the Patriot in the far row's front place, the bow; Wayne (shortest) in front of him in the near row; beads only in a near hand on the tube (a far hand's beads showed through the tube). No check: where the Patriot stands is fixed in boat_men()'s order, written with Sam's words beside it |
| 8 | cast sheet 2 | crew | "Give them all the black outfit used in the protests and remove the scarf. Keep life jacket. Otherwise good work there." | new | none | no critique | fixed: all seven in near-black (each a slightly different black), black hoods; the red-and-white blanket gone from everyone; life jackets kept; cargo pockets now in each man's own trouser colour (patriots3_cast: they stayed olive on black). The Patriot keeps his own outfit (note 9). No check: a clothing choice of Sam's, held in CREW and DISGUISE with his words beside them |

## moved chat 6, 28 Nov
| 5 | cast sheet | Danny | "You appear to have built Tommy Robinson, not Danny Tommo. Different people." | new | none: the plan chat searched the Mirror for "Tommo", got Tommy Robinson's photos and filed them as Danny's; nothing asked whose face a photo shows. Check built: source/whophotos.py (every photo's published caption must name the person; facepick refuses a new person otherwise), kittest real_person_photos_named, its saved example references/faces/robinson-not-danny | no critique | in hand: Danny Tommo is Daniel Thomas (BBC: Patriot Platform leader, the Dover protests, the dinghy slashing); fixed: Sam (28 Nov): "There is no reason you shouldn't be able to find the photos of Danny. They will be widely available." Found through his Wikipedia page's news links: 6 photos (BBC, Mirror, Searchlight, Independent; references/faces/tommo, who.txt); face tool B picked: likeness 85%, first of 15 in the line-up (Tommy Robinson in it); dark brown hair, faded sides, short full beard dark brown with ginger. Sheet 1 redrawn. Lesson: the search engines here return junk for a name; a person's Wikipedia page lists the news stories, and each story's lead photo is the reliable route |
| 9 | cast | Patriot | Sam (28 Nov), asked whether the Patriot keeps his approved outfit or goes all black: "Y" (keeps it) | new | - | - | settled: he keeps the black jacket, grey sleeves and olive combats, so he stands out at the bow |


### Notes settled, moved by chat 7 (28 Nov)
| 11 | cast | Danny | (found chat 6) seated front-on, his top's ribbed band draws over his forearms; also on cast sheet 1 | fixed | people_famous._rib_hem + hem_half (shared) | caught: kittest rib_hem_inside_top | chat 7: the arms were already drawn over it; the fault seen was the band a fixed 0.98 of the shoulders wide, sticking out past both sides of his top (seated most). Now it follows the top's outline |
| 13 | - | Sam's words (28 Nov, carried) | "we should be building chronologically towards animatic." / "The other people in the boat and tower need to be Patriot Platform members just like our main characters" / "All white British men, different" / "Include The Patriot in the boat, at the front, not outside it." / "I hadn't seen that." / "Otherwise good work there." / "They will be widely available." / "Google images?" / "You can use the prison gate" | settled | - | - | carried in notes 5-10 |


# Note 12 history (archived chat 8, 28 Nov)
| 12 | cast | guard2 | STOP: her build from her own photos. Chat 6 found one full-front photo of a woman officer (references/patriots5/guard2/): a loose black fleece, waist and hips hidden; nothing faked | new | - | - | Sam, 28 Nov: "N": keep looking for a photo that shows a woman officer's figure (news galleries first: PA, Reuters, local papers' prison features; uniform: white shirt, black trousers); measure it with notes/learn/kemi-build/measure.py's method into references/patriots5/guard2-build.json. Blind judge: front, back woman 5/5; seated reads man (she never sits: 'not in film'). Chat 7: five more tries (prison jobs blog, local news, Wikimedia), no standing full-length photo; two partial ones saved in references/patriots5/guard2/; asked Sam (numbered) for one or two from Google Images. Found: since July 2026 the real uniform is a black polo and black trousers (POA circular 018) Chat 8 judge round 2 (Danny's new band; his drawing alone changed): Danny man 3-4 in all four views, passed; guard2 three-quarter now woman 2/2/2 (round 1: 3) on an unchanged drawing: her rebuild from the photo must lift it (stays under this STOP); officer seated 3/4 man 2 listed not in film (he only stands) |


## Archived by sets chat 9 (28 Nov): note 10, approved
| 10 | sets | cell | "You can use the prison gate but we will need a different cell due to the scene layout/mood of the opening moment" | new | - | - | APPROVED: Sam, 28 Nov, "Y" to the cell picture. Shot 1 view built (chat 6), sent: notes/patriots5-sets/cell-front-v1.jpg (story/patriots5-places.txt view cell_front; new shared kinds cot along wall, grated window, night, moonbeam + moon_on rim light and cast shadow in places_rooms.py; sitting pose 'downcast' on Seat('cot')); other views to do. (the ask: note's own words) |


## Decisions made (moved from the film notes, 28 Nov, chat 10)
Decisions made (kept so a long session or a new session never has to rediscover them):
- Sam's words to the plan chat, 27 Nov, carried: "Ask permission for big uk news sites and I'll grant it" (reference photos: ask him first; the Mirror photos were used); "It is a joke that targets them, not the Muslims" (row 17, the disguise); the tower "has been used in animation plenty" (row 7); the Hook Text: "Leave that blank until I provide it"; "Make the Allahu Akbar stumbling yet sincere. Like he's trying to play a role he's not used to, all of a sudden" (row 19, acting list).
- Sam, 27 Nov 22:14-22:27, answered by the plan chat: "Why are you doing these tests?" (the start-of-film kit tests); "two chats running the same checks": "Stop the one that started second" (done); "Are you 'the planning chat'" (yes); "You can run the tests in the background, no reason to stop"; "schedule all work in this Patriots 5 project to pick back up at 01:51" (done: cast chat 4 picked up at 01:54).
- The Patriot's face under the knit is made by hand (no photos: he is fictional), the average face pushed thick-set; only his eyes and brows show, in the house look (as May and Kemi). (redesign chat 1)
- One film name, patriots5 (the redesign chat's); the plan chat's patriots-5 files folded in, 27 Nov.
- The template's held estimates note is already settled: Sam said Y to option 1 on 17 Nov (notes/archive/milburn-handovers.md); not asked again.
- Branches named at the start, not merged (logs, an archive note and old Grand Theft Autism files only, nothing for this film): claude/jolly-ramanujan-2lcl2o, claude/upbeat-dirac-w16tn9, claude/gta-v5-sound-draft, claude/gta-chat46-build, claude/dreamy-fermi-vkhutz, claude/gta-chat31.
- Plan chat's start-of-film kit run (27 Nov): 4 red, all Open Wounds tests none of this film's chats touched (early_move_size, head_moves_not_comic, movers_never_meet_head_on, side_by_side_out_of_reach): left for the Open Wounds lessons; named here.
- Photos of the real man Danny Tommo stands for: Sam (27 Nov): "Ask permission for big uk news sites and I'll grant it"; the network was already fully open (nothing to grant). Guardian, Sky, Reuters, AP and the Telegraph refuse automated visits themselves; the Mirror's topic page gave 5 press photos, filed in references/faces/tommo (2 front, 2 three-quarter, 1 smiling). Face tool run: A 73%, B 78%, C 72%, all first in the line-up; my look: the hair piece reads as a boxy block with the sides too long (his are faded short) and the stubble should be ginger-brown. Sent to Sam to pick.
- The small boat "see patriots 2" = Patriots 2's grey inflatable (source/patriots2.py, shot_dinghy).
- 



## Archived by chat 11 (28 Nov): full rows
| 12 | cast | guard2 | WAS: her build from her own photos | new | - | - | CLOSED 28 Nov: Sam, after chat 10's photo search found no standing woman officer: "Or you could just make another man. I don't really mind". Officer 2 is now a second man (story/patriots5-people.txt guard2: 1.74 m, sandy crop, pale; sheet looked at, two distinct men). No woman, no photo needed. Still to do (Opus): look at him in the shots and rerun the blind judge on the cast sheet |
| 23 | Sam, 28 Nov (chat 11): "avoid uniformity during the tower and boat scenes. They don't have to be wildly different, but if they're all moving in the exact same way in the exact same time, then it will look robotic." Personalities: "ascribe some of the lads, because I think they will come up in later films, a one-word or few-word personality characteristic ... suggest them before you build those movements." Found: the boat practice gives every man the same step length and speed (only the start differs); the tower sways as one whip, no man moving on his own. SAM Y (28 Nov) to all but the lockstep check ("too specific"; he asked instead for a rule: offer a way to vary any crowd's behaviour, his yes or no either way: wording sent, waiting): Nick long-suffering, Gaz brash and boisterous, Kev over-eager, Wayne sneering and mean, Dean physically weakest, Lee jumpy, Darren dim; Dean at the tower's base, trembling, driving the sway; small touches per man in the tower (Gaz bounces, Wayne sneers up, Kev beams, Lee glances round, Darren faces the yard) and the boat (Gaz overlong strides bumping the man in front, Dean tiny shuffles, Darren a step behind then hurrying, Kev up front, Wayne sneers at the officers, Lee's eyes dart; on "Allahu Akbar" Kev and Darren nod along, Wayne rolls his eyes); each man his own timing and step size |  |


# Moved at chat 12 (28 Nov)
## References as checklists (guides/satire.md): what each photo shows, and whether ours matches (compare.py sheet)
| reference | what it shows (count, colours, positions, facing, brands, proportions) | ours matches? |
|---|------|------|
| migrants/01 (Mirror) | a man wading, white knitted prayer cap, orange life jacket over dark clothes | |
| migrants/02, 04 (Mirror) | long dark-grey inflatables crowded side-on; people sit on the tubes facing in, orange life jackets on most, dark jackets and hoods | (our boat is orange: Sam) |
| migrants/03 (Mirror) | landing: red-and-white patterned blankets wrapped round shoulders, hoodies, tracksuit bottoms | |
| migrants/05 (Mirror) | close: orange life jackets (collar behind the head, straps), black puffer jackets, hoods up | |
| tower/01-06 (Openverse) | see notes/learn/shoulder-tower/lesson.md | |
| faces/tommo (6 news photos, who.txt) | Daniel Thomas: dark faded crop, short dark beard with ginger | face tool 85% (note 5) |

| 12 | cast | guard2 | officer 2 a second man (Sam, 28 Nov) | new | - | - | CLOSED; still to do: look at him in the shots |

| 15 | cast | Danny | Sam, 28 Nov: "DT's eyes straight-on seem like dark pits. That scene may need illumination of some kind coming from the back of the cell." Then: "Danny's eyes problem traces back to his character sheet, I just wasn't sure about it until now. Definitely not right ... So it's not to do with the scene but the model" | approved: Sam, 28 Nov, "Y" | - | - | chat 12: fixed in his model (see Where things stand); no check measured an eye's white, now eyesread (examples notes/sam-notes/patriots5-cast/n15-*) |


# Moved from the notes in chat 15 (29 Nov), finished or fixed

Rows: KNOWN or NEW, priced from notes/ledger (template: notes/_template.md).

First line: about 40% of this estimate is unmeasured (the tower of men, the boat walk with legs, the climb onto the
bunk, the religious clothes have no past cost); the rest is from Brexit Is Done's and Milburn's stage rows in
notes/ledger/. Honest risk: Brexit Is Done ran 1.4x and Grand Theft Autism 2x over their estimates, both on moves.


Rehearsal clips first (rule 8): the swaying tower, the boat walk, the climb onto the bunk: 2-3 s practice clips each,
before the rest is built.


## The world (rule 1): the film's `PLAN` in metres (`python3 source/plan.py FILM sketch OUT.jpg`); places
benchmarked against references in `BENCHMARK` (rule 3, `python3 source/benchmark.py FILM OUT.jpg`)

The cell plan (chat 6, rule 1): 2.4 m wide (x -1.2 to 1.2), the back wall 4.2 m from shot 1's lens, 2.9 m high; the cot x -0.95 to 0.95, depth 3.45-4.18, top 0.45 m; the window x -0.3 to 0.3, sill 2.05, head 2.55, wall 0.45 m thick (outer face 4.65): a first-floor cell (lesson shoulder-tower: the top man's head about 6 m up outside); the moon travels 0.02 across, -0.88 towards the lens per metre down (lands on the floor in front of the cot); Danny sits at x 0, depth 3.85. Every other view of the cell is this plan with another camera.

Rehearsal clips sent (rule 8): the shoulder tower, practice v1 and v2, 27 Nov (notes/learn/shoulder-tower/); the walking boat: chat 3 (session_01J1JB7Xctbsw7fYYqMC2yQM); the climb onto the bunk: bunk-climb-v1.mp4, chat 14 (29 Nov).

Shot board sent (rule 11; rough.py board, then rough.py sent --delivered --board): not yet.



## Plan extras (moved chat 16)
## Plan extras (rules 24-26, 54, 55): ambition estimate as a table, one row per new build and risky move, each with
its own share of a week and, for anything split into parts, how its ending looks and which parts the camera sees
break; eyelines and holds per shot; every sound effect (what, when, needed by); bleeped words (said, or a gap left?)

Rows priced from notes/ledger; the estimate's notes and risks: notes/archive/patriots5-notes.md (chat 15).

| thing, build or risky move | KNOWN (where) or NEW | why (3D? parts the camera sees) | stage | estimate (% of a week) | measured from | spent |
|---|---|---|---|---|---|---|
| The Patriot, redesigned | KNOWN once the sister chat pushes (patriots3_cast PATRIOT, new style) | front, side, behind, three-quarter; balaclava, PP badges | cast | 0 here (sister chat's own cost) | - | |
| 7 more PP men (Nick and six) | NEW: crowd-pack or made-up house heads with balaclava=True (shared, facehouse_d) and neck_c; untested on a crowd | must read as 8 different men at phone size | cast | 1 | Milburn sets/props rows (people-file variants) | |
| Islamic religious clothes over the outfits (skull caps, checked headscarves, robes, beads) | NEW outfit extras | worn over balaclava and jacket; front and side; turn with the body | cast | 1 | unmeasured | |
| Danny Tommo (real person) | NEW likeness (face tool from Sam's photos) | front, side, from behind (shot 6), seated slumped, standing on the bunk | cast | 1.5 | Brexit Is Done cast row (3 likenesses, 9.5 planned): about a third | |
| Two prison officers | KNOWN (story/blessed-people.txt officer, guard2) | front and side, eyes that track | cast | 0.2 | known | |
| Cell, evening, moonlight: front, side, up at the grate, from behind Danny | KNOWN pieces (places kit prison cell: barred window, bed, brick) in new views | one plan, 4 cameras; window above the cot; night light | sets | 1 | Milburn sets 1.8 | |
| Outside the cell wall at night (brick wall, the grate, ground), close-up through the grate | NEW view from the same plan | the tower stands against it; the grate seen both sides | sets | 0.8 | unmeasured | |
| Prison entrance (gatehouse) | KNOWN (story/blessed-places.txt gates) | guards' side and the boat's side (reverse angles) | sets | 0.4 | known | |
| The small boat (the Patriots 2 inflatable, ORANGE: Sam 27 Nov) with 8 leg holes | KNOWN boat (patriots2 shot_dinghy), NEW holes and legs | side-on, walking; 16 legs in step | moves | 1.5 | unmeasured | |
| The tower of men on shoulders, swaying (risky) | NEW pose | each sits on the shoulders below, hands on heads; the whole stack bends as one | moves | 2 | unmeasured | |
| Danny climbs onto the bunk (risky) | NEW move | a knee up, weight onto the mattress, stands under the window | moves | 0.8 | unmeasured | |
| Patriot's big hand gestures, swaying at the grate | KNOWN (pose gallery: flapping, pointing) | seen through bars from behind Danny | moves | 0.3 | known | |
| Guards' eyes following right to left; the stare at each other | KNOWN (face kit gaze keys) | pupils only, then heads turn | moves | 0.2 | known | |
| The Patriot startles | KNOWN (acting kit 'start') | inside the boat, arms jump | moves | 0.2 | known | |
| Shot board | KNOWN (rough.py board) | 11 shots | board | 1 | Brexit Is Done board 2 | |
| First animatic | KNOWN | | animatic1 | 0.5 | Milburn 0.4 | |
| Notes rounds (two) | | | round | 2 | Milburn round 2.6 | |
| Final and posting | KNOWN | | final | 1 | Brexit Is Done final 1 + post 2, halved for a shorter film | |
| **Total** | | | | **15.4** | | |



## Notes rows settled, moved chat 20



## Chat 15 records, moved chat 20
- Chat 15 (29 Nov): the app gave no cost figure (get_session has no usage in external_metadata), so no appcost line.
- Chat 15 handover answers: RECORD: pre-flight was not run in chat 15 (its record is empty for that reason); it is chat 16's first step. READ: chat 16 renders the animatic (no notes to fix), so its pack is "Checks and animatic", not the fix pack. Shot board (rule 11): not sent; Sam has seen every view as stills (chats 7-13c) and said "Proceed" to the animatic, so chat 16 makes the board (rough.py board) and marks it sent with the animatic only if pre-flight insists.


## Sent notes rows 2-20 (archived chat 23)
| 13 | cast | the eight men | Sam, 28 Nov (chat 11): "Please could you vary the eyes and eyebrows on the characters so that they could be different people and ages? Thank you" | sent | - | - | chat 11: each man his own brows (thickness, arch, angle, grey on Dean), eye shape (opening, tilt, size, heavier lids) and age lines (patriots5_cast FACES: Nick 34, Gaz 52, Kev 19, Wayne 44, Dean 63, Lee 31, Darren 26; the Patriot as approved); sheet notes/patriots5-sets/crew-eyes-v1.jpg sent; waiting on his notes |
| 16 | 8, 10 | all | Sam, 28 Nov (chat 13b, on the boat walk clip and the shot 10 still): "Work on the blankness behind the boat". Also, on "They're standing too close together": "Just the officers" (the boat crew keeps its spacing) | sent | blankcheck existed (shot 4) but a practice clip runs no checks and the gate stills never went through it | blank_backgrounds now holds the gate before/after stills | chat 13c: terraced houses with lit windows, far town, lamps lit, trees, road markings (Where things stand, Chat 13c); stills gate-road-v2.jpg and gate-patriot-v2.jpg sent; waiting on his notes |
| 17 | 1 | ~2.5-3 s | Sam, 29 Nov (animatic 5): "when Tomo goes to the window, please make sure that he makes contact with the middle of the window? He misses it by a slight bit here" | sent | why missed: shot 2 posed the reach by joint angles (danny_sill lerp), never by contact, so no check measured where the palms landed; and he stood 0.4 m back, right of the window from this camera | views.hands_onto now works in mirrored 3/4 back views (it ran off, arms flung wide; kittest hands_onto_mirrored_quarter); STILL TO BUILD: a picture check that a reach lands in the middle third of what it reaches for (handcheck only looks at hand shapes) | chat 20: fixed: he ends at shot 5's depth under the window's middle on screen (patriots5_cell SILL_R), palms put on the sill's middle by screen (patriots5.sill_hands); clip patriots5-n17-window.mp4 |
| 18 | 1 | the sigh | Sam, 29 Nov: "work on his sigh front on ... it doesn't quite look like a sigh. Like maybe he needs to be holding his head in his hands and just sighing downwards. Currently his body is compressing into itself ... a bit cardboard cutout and not fully human" | sent | why missed: no check asks whether an action reads as the feeling the script names (the critique was skipped on animatic 5, and a deep forward lean seen front on squashes the flat body, which no check measures) | STILL TO BUILD: the critique pack's question list gets 'does each named action (a sigh, a shrug) read as itself at phone size?' and a front-on lean over 12 degrees is flagged (the squash) | chat 20: fixed: elbows down and out, palms on his cheeks, a small lean (9 to 16 degrees, was 16 to 28); shoulders up on the breath in, down past rest on the breath out, his head going down into his hands; hands back to his lap as the Patriot pops up (shot 2 starts there). Clip patriots5-n18-sigh.mp4 |
| 19 | 6, shot with the Patriot at the window | all | Sam, 29 Nov: "more expression with the Patriot's eyes and the acting there, and maybe with his free hand when he's up at the window. Check Patriots 3 for inspiration" | sent | why missed: the eyes held one face for 9 s (brow_up 0.02, lid4 0.25 constant) and no check asks whether a speaker's face changes with his phrases; the free hand often sat at the window's edge, half hidden | STILL TO BUILD: a check that a speaking character's face changes at least once per phrase on a long line (the acting list, rule 74) | chat 20: fixed: his eyes act each phrase (EYES6: wide on 'watching', a squint on 'plan', a glance left and right before 'infiltration', wide on 'invisible', a knowing squint on 'authorities'); left fist round a bar, the free right hand does every gesture in front of his face (narrowed to stay inside the window), plus a tap at his temple on 'watching your videos'. Clip patriots5-n19-patriot.mp4 |
| 20 | 8 (boat), 11 | all | Sam, 29 Nov: "the small boat needs to go not all the way to the right, because their destination is the prison gate that the guards are standing in front of. They need to be walking diagonally forward a little bit, as if about to sneak in there. Perhaps zoom in a bit on the Allahu Akbar line as well" | sent | why missed: the boat's path was planned as a crossing with no destination; no check asks where a moving thing is going and whether the shot shows it arriving there (the gate is on the lens's side, so 'towards the gate' means nearer, not further right) | STILL TO BUILD: the brief checklist gets a 'where is each mover going?' line per moving shot, ticked against the end frame | chat 20: fixed: shot 8's boat starts 1.2 m further off and walks diagonally forward, ending on the centre line in front of the gate (boat_clip.path: the flat side-on boat moved and scaled as a whole, drawn on a wide sheet so no edge is cut); the push-in is in shot 10 (where the line is spoken), from 'Allahu' to the cut, 12% tighter, drawn at double size (boat_clip.zoom_crop). Move to shared: path() and zoom_crop() live in this film's boat_clip (walk any flat figure nearer; push in on any frame), to move to source/ when a second film needs them. Clip patriots5-n20-boat.mp4 |
