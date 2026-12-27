# Notes for christmas-preach (one file, numbered; mark each done as it is fixed)


## Where things stand (the ONE handover, 15 lines at most: overwrite it at every stage switch; move the old one to notes/archive/FILM-handovers.md)
- **Rules that bite next:** 94 (P, Q, R restless, never in step), 30 and 105 (notes 11, 12), 102 (weight and contact)
- **Done:** the six shots passed by Sam, 25 Dec ("Y proceed full speed to animatic"). Shot 3 movement (points at the sign, two head shakes, her eyes shut and a sigh, his shoulders drop, P Q R shifting foot to foot out of step). Animatic 1 made and sent, 25 Dec: `animations/christmas-preach-vertical.mp4`, 48 s, no sound (no recordings yet), subtitles in, no Hook Text
- **Notes 14 to 17:** he answered with notes 18 and 19 and passed the shadows ("are fixed"); shot 1's arm and shot 5's framing had no note. **Animatic 2** made 25 Dec (note 20): `animations/christmas-preach-vertical.mp4`, still no recordings
- **Next:** (Opus, high) his recordings; the pictures are passed (27 Dec, animatic 6). The mouths are finished and in every film (guides/satire.md; session_01J1JB7ZwowXVkBqt1R1QW5q). Then: his six recordings (`source/audio/christmas-preach-1.m4a` to `-6.m4a`, line order; take the plan's `takes` out), the swear bleeped (film_plan's soundtrack does NOT bleep takes yet: build it there first); animatic 3 with his voice
- **Mouths, done (Sam picked 1, 25 Dec; note 13):** flat cut-outs and a face that acts on the words that matter are in the kit, by themselves: merge the main line and draw shots 1, 2, 4 and 6 again; nothing to change in the plan. Tried on shots 4 and 6: they read as shut teeth and a rage
- **The film's look:** Sam, 26 Dec: "Y and please rerender our latest film in this style": the plan's `look: smooth` line is gone, so the film has the rough paper look; Arceus carries his own rough line (rustic.thing). Animatic 4 is animatic 3 redrawn in it, nothing else changed (animations/christmas-preach-vertical.mp4, 48.8 s, 26 Dec evening; the clipping check's 14 lines are the same ones as animatic 3's); his Y or notes on animatic 3 (notes 21, 22) still count and are still owed
- **The people's look:** stays as it is now (Sam, 26 Dec, notes/look-3d-job.md): nothing to draw again
- **Animatic 5 (27 Dec): note 23 and the new scene, nothing else** (Sam: "Just the shadow flicker and the new scene"; "It's in Pokemon Card Job for Royal Archive chat"). Shot 6 is now 6 ("Fuck you"), 6b (the King and his 18 cards in the Royal Library, his voice over it, mouth shut: plan word `voice: over`), 6c ("not your ..."); same cameras and length as before. MADE and sent 27 Dec: animations/christmas-preach-vertical.mp4, 48.8 s, no sound yet. Clipping: the same 13 queue lines as before, and one new in 6b (his hand on the far edge of the glass case, a few cm under its top: as in the picture he chose). Subtitles with no recording now go by the same guessed word times as the mouths and the cuts (subtitles.pieces `guess`). He passed it but for note 25 ("Otherwise good"). Animatic 6: shots 3 and 4 redrawn for it, nothing else; MADE and sent 27 Dec (animations/christmas-preach-vertical.mp4). Waiting for his Y; then his six recordings. **PACE, Sam's choice (27 Dec): "1.3 definitely better for short video content. Voices pending":** the film now plays 1.3 times faster than the usual 1.1 (`pace: 1.43` in the plan), 37.5 s; animations/christmas-preach-vertical.mp4 is that version. **When his six recordings come:** leave the pace so the whole film stays near 37 to 38 s (length as drawn / 37.5, never over 1.43): if he records briskly the line times shrink by themselves, so the pace comes down and his voice is not rushed twice. Then: takes out of the plan, the swear bleeped (not built yet), animatic with voice
- **Needs Sam:** six recordings (pending, his word 27 Dec); the Hook Text
- **Read:** job-packs "Build", then "Checks and animatic", the film from story/christmas_preach-plan.txt
- **Lost / Added:** changed: the King nearer in shot 5 (told to Sam; the camera is the same). Added: the star's light on his face. Before: a slack rope at the end; the gentle servant's hand held out; shot 4 a little wider than shot 2
- **Checks on animatic 2:** 14 clipping lines, all shot 3, the same as animatic 1's: arms hidden behind people in the packed queue, looked at, nothing seen; shot 5's three servants are not covered by the check. The clean render is source/data/christmas-preach-clean.mp4
- **Open rule requests:** none
- **For Claude:** new plan words, for any film: `points: R at the THING`, `shuffles: some`, `sighs: at TIME`, `turns: in` (body side on, face three-quarter), `lit: .5` (a light on somebody in a dark place), looks `up left` / `up right`; Charles has a look `droll`. Shot 5 hangs on the words of line 5 (`when()`), so his recording moves it. The plan's fault "shot 5, nobody speaks and nothing happens" is not true: it cannot see extra(). `kittests.py` knee_one_shape fails (kemi's crossed knee): it did before this chat too. Branches with other films' work, not merged here (each its own film's job): claude/dumbsday-v2-beards, claude/dumbsday-v2-final, claude/patriots-2-new-chat5 (a log), claude/commons-build-9. Shop: HIS view is staged in `shop side`; the board's shop choices are dead. After 3pm on 25 Dec: pictures of the real 2026 speech's room beside our hall (sam-1 wins). Subtitles show the swear whole until finish.py stars and bleeps it. `off` lines leave the mouth shut; a place's `dark` darkens its people too. The hand at us is `ACCUSE = 1` in blocks_poses

## Plan extras (rules 24, 26, 28, 100): one row per person, set, prop, pose and move in the brief
KNOWN (its catalogue row) or NEW (drawn alone and looked at before the cast sheet). A prop's cell starts "NEW prop" or "KNOWN prop", one prop a row, reused ones too; once built, a NEW prop's cell names every function that draws it:
"NEW prop, drawn in MODULE.function, ...". "Real size; drawn at": its kind in source/sizes.py (add it after looking it up) and the size it is drawn at, or "1x"; "-" if not a prop. Another size than life needs Sam's own words in the cell.
Eyelines, holds, every sound effect and every bleeped word are listed under the table. No prices (Sam, 23 Dec).

| thing, build or risky move | KNOWN (where) or NEW | real size; drawn at (props) | why (3D? parts the camera sees) | stage |
|---|---|---|---|---|
| layers (the film's own drawing) | NOT KNOWN YET, drawn in christmas_preach_drive.layers | ? about 0.024 x 0.176 m | shot 5; no photo on file; put in by film_plan | drawn |
| the rope | KNOWN prop, drawn in blocks_haul.draw | hauling rope; 1x | shot 5; no photo on file; put in by film_plan | drawn |
| Arceus | KNOWN prop, drawn in arceus.draw | arceus; 2.56 x 3.28 m | shot 5; photo references/christmas-preach/sam-4-arceus-design.jpg; put in by film_plan | drawn |
| the rug | set piece, drawn in places_furniture.rug | - | photo references/ad-vanced-notice/study-canons-ashby.jpg; put in by film_plan | drawn |
| the doorway | set piece, drawn in places_estate.hall_doorway | hall doorway; 1x | photo references/christmas-preach/sam-1-king-tree-fireplace.jpg; put in by film_plan | drawn |
| the gilt painting | set piece, drawn in places_estate.hall_painting | hall painting; 1x | photo references/christmas-preach/sam-1-king-tree-fireplace.jpg; put in by film_plan | drawn |
| the fireplace | set piece, drawn in places_estate.carved_mantel | carved mantel; 1x | photo references/christmas-preach/sam-1-king-tree-fireplace.jpg; put in by film_plan | drawn |
| the portrait | set piece, drawn in places_furniture.wall_picture | - | photo references/sitting/oval-office-armchairs-sofas.jpg; put in by film_plan | drawn |
| the Christmas tree | set piece, drawn in places_estate.lit_tree | lit tree; 1x | photo references/christmas-preach/sam-1-king-tree-fireplace.jpg; put in by film_plan | drawn |
| the green chair | set piece, drawn in places_estate.hall_chair | hall chair; 1x | photo references/christmas-preach/sam-1-king-tree-fireplace.jpg; put in by film_plan | drawn |
| toy shelves, 14 of them | set piece, drawn in places_toyshop.toy_shelves | toy shelves; 1.30 x 2.30 m (the back shelves, 4) | photo references/places/christmas-preach/shop-02-aisles-roof-signs-swindon-adver.jpg; put in by film_plan | drawn |
| blue fascia, 2 of them | set piece, drawn in places_toyshop.blue_fascia | - | photo references/places/christmas-preach/shop-01-till-counter-schelle-retaildetail.jpg; put in by film_plan | drawn |
| the counter | set piece, drawn in places_toyshop.shop_counter | shop counter; 1x | photo references/places/christmas-preach/shop-01-till-counter-schelle-retaildetail.jpg; put in by film_plan | drawn |
| the till | set piece, drawn in places_toyshop.shop_till | shop till; 1x | photo references/places/christmas-preach/shop-01-till-counter-schelle-retaildetail.jpg; put in by film_plan | drawn |
| the sold out sign | set piece, drawn in places_toyshop.counter_notice | counter notice; 1x | photo references/christmas-preach/shop-notice-target-2021.jpg; put in by film_plan | drawn |
| the right rail | set piece, drawn in places_toyshop.queue_rail | queue rail; 1x | photo references/places/christmas-preach/shop-01-till-counter-schelle-retaildetail.jpg; put in by film_plan | drawn |
| the picture panels on the far wall | set piece, drawn in places_toyshop.picture_band | - | photo references/places/christmas-preach/shop-05-baby-room-swindon-adver.jpg; put in by film_plan | drawn |
| hung stars, 2 of them | set piece, drawn in places_grotto.hung_stars | - | photo references/patriot-christmas/grotto/01-sylvia-park-grotto-rope-trees-1news.jpg; put in by film_plan | drawn |
| the front of the house | set piece, drawn in places_estate.highgrove_front | highgrove front; 1x | photo references/christmas-preach/sam-3-king-drive-front-door.jpg; put in by film_plan | drawn |
| shrub bed, 3 of them | set piece, drawn in places_estate.shrub_bed | shrub bed; 3.40 x 2.10 m (the shrubs on the left), 5.00 x 1.50 m (the shrubs on the right), 1.30 x 0.42 m (the low plant) | photo references/christmas-preach/sam-3-king-drive-front-door.jpg; put in by film_plan | drawn |
| box ball pot, 2 of them | set piece, drawn in places_estate.box_ball_pot | box ball pot; 1x | photo references/christmas-preach/sam-3-king-drive-front-door.jpg; put in by film_plan | drawn |
| oak bookcase, 8 of them | set piece, drawn in places_library.oak_bookcase | - | photo references/props/royal-library-cards/library-windsor-royal-library-arthistoryfestival.jpg; put in by film_plan | drawn |
| library gallery, 3 of them | set piece, drawn in places_library.library_gallery | - | photo references/props/royal-library-cards/library-windsor-royal-library-arthistoryfestival.jpg; put in by film_plan | drawn |
| the tall window | set piece, drawn in places_library.library_window | library window; 1x | photo references/props/royal-library-cards/library-windsor-royal-library-arthistoryfestival.jpg; put in by film_plan | drawn |
| the round portraits | set piece, drawn in places_library.miniatures_panel | miniatures panel; 1x | photo references/props/royal-library-cards/library-windsor-royal-library-arthistoryfestival.jpg; put in by film_plan | drawn |
| the red carpet | set piece, drawn in places_library.library_carpet | - | photo references/props/royal-library-cards/library-windsor-royal-library-arthistoryfestival.jpg; put in by film_plan | drawn |
| ebony case, 2 of them | set piece, drawn in places_library.ebony_case | ebony case; 1x | photo references/props/royal-library-cards/library-windsor-royal-library-arthistoryfestival.jpg; put in by film_plan | drawn |
| the chair by the left cases | set piece, drawn in places_library.library_chair | library chair; 1x | photo references/props/royal-library-cards/library-windsor-royal-library-arthistoryfestival.jpg; put in by film_plan | drawn |
| card binder, 2 of them | set piece, drawn in places_library.card_binder | card binder; 1x | photo references/props/royal-library-cards/binder-open-two-pages-bleedingcool-a.jpg; put in by film_plan | drawn |
| rare card, 5 of them | set piece, drawn in places_library.rare_card | rare card; 1x | photo references/props/royal-library-cards/card-charizard-1st-edition-1999-luxe.jpg; put in by film_plan | drawn |

Shot board sent: (rule 11: `rough.py board FILM OUT.jpg`, send it, then `rough.py sent FILM OUT.jpg --delivered --board`)

## The brief as a checklist: every detail of Sam's brief and notes, ticked before the first animatic
| # | from the brief or a note (copied word for word: wording, asterisk and bleep counts, positions, colours, props) | done? |
|---|------|------|
| 1 | Film Title: Christmas Preach |  |
| 2 | Setting: The King's Christmas Speech 2026 |  |
| 3 | Satire: The King gives an extremely sincere speech to the nation about something completely irrelevant |  |
| 4 | See reference photos for speech framing and location (photos sam-1, sam-2: the King at Highgrove, inside) |  |
| 5 | Find references and text descriptions/transcripts from 2025 Christmas speech for style and delivery |  |
| 6 | Keep cuts choppy between sentences but respectful of the King and his message |  |
| 7 | SHOT 1, Highgrove House. The King: "Good afternoon and a very Merry Christmas." |  |
| 8 | SHOT 2, *zoomed in* "This year, an epidemic of scalpers and smash-and-grab hoodlums have made it near impossible for many of us to obtain Pokemon cards." |  |
| 9 | SHOT 3, *the King second in the queue at a toy store like Smyths* |  |
| 10 | SHOT 3, the cashier is pointing at a sign on the counter that says POKE'MON SOLD OUT |  |
| 11 | SHOT 3, the cashier is explaining the situation with a shake of the head (typed "shame") |  |
| 12 | SHOT 3, the parents before the king look stressed and dejected |  |
| 13 | SHOT 3, the king looks genuinely shitty and annoyed |  |
| 14 | SHOT 3, King: "I am literally the King of England and not even I can obtain the boosters or expansions I need." |  |
| 15 | SHOT 4, *Back to Highgrove, angry, accusing the camera* "I will get my shiny Arceus no matter how much crime you disgusting peasants commit!" |  |
| 16 | SHOT 5, *outside Highgrove, see reference* (photo sam-3: the front door, wreaths, drive) |  |
| 17 | SHOT 5, three servants are trying to control the god Pokemon Arceus on the driveway (photos sam-4, sam-5) |  |
| 18 | SHOT 5, Arceus majestically makes one vanish into a black hole with intense cosmic magic (photo sam-6) |  |
| 19 | SHOT 5, the king looks unimpressed nearby |  |
| 20 | SHOT 5, this is a showstopper scene |  |
| 21 | SHOT 5, "My nerd servants tried to make me feel better by creating a real Arceus using genetic modification and artificial intelligence." |  |
| 22 | SHOT 6, *Highgrove interior, king enraged* "F*** you, I want the card for my royal collection, not your filthy monstrosity." |  |
| 23 | Photos (25 Dec): 1 and 2, king at Highgrove; 3, king on drive at Highgrove; 4 and 5, Arceus; 6, Arceus using cosmic magic |  |

## References as checklists: what each photo shows, and whether ours matches (compare.py)
| reference | what it shows (count, colours, positions, facing, brands, proportions) | ours matches? |
|---|------|------|
| sam-1 (the King, tree, fireplace) | upper body to the hips, camera at chest height, straight on; he stands centre, his right hand resting on a green chair back lower left; charcoal two-button suit, white shirt, pale pink-grey small-patterned tie, white pocket square; white hair combed over; tree behind him on the left: warm white lights, red and gold baubles; right: white carved marble mantel, lit fire, garland with lights, red flowers, a dark bust or urn, gilt-framed painting above; dark warm room, patterned rug |  |
| sam-2 (the King, close) | chest up, straight on, tree right, warm out-of-focus lights; navy suit, blue patterned tie, patterned pocket square. Looks like the 2024 speech (Fitzrovia Chapel), not Highgrove, so used for the framing and the face only |  |
| sam-3 (front door and drive) | pale gravel drive, honey stone house, white double door of six panels, brass knob, two round wreaths of green with oranges on long dark red ribbons, two stone steps, white sash windows, creeper on the wall, two clipped box balls in carved stone pots, shrubs left; the King full length, charcoal suit, his right hand in his pocket, dark brown shoes |  |
| sam-4 (Arceus design) | white four-legged body, long neck, dark grey belly and throat stripes, long swept-back crest with a dark grey underside, two upright ears, dark face with green marks and a red eye with green round it, gold forehead stripe, spikes down the neck, a gold cross-shaped wheel round the middle with four points and green gems, gold pointed hooves, swept tail |  |
| sam-5 (Arceus leaping) | side on, leaping, mouth open; beams of pink, blue and white light |  |
| sam-6 (Arceus, cosmic magic) | teal and purple starry sky, gold starburst above with curling gold arms ending in four-point stars, a glowing white circle of rings and lines on the ground, Arceus floating above it |  |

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
| 1 | 3 | whole | The queue was done how I didn't want it done, all side facing instead of expressive 3/4 | people turned in | `turned in` (source/blocks_flat.py, film_plan.py; the turned-in job): no drawing of a turned person existed | no critique | done: all seven turned in, stronger feelings on each; new kind |
| 2 | 3 | whole | The Pokemon sign is too big and not authentic looking | props at real size, like the real thing | the places chat drew it with no photo of a real notice; now `counter notice`, from a photo of a real shop's (references/props.txt) | no critique | done: plain white A4 sheet in a clear stand, .30 m wide (was .56); new kind |
| 3 | 3 | whole | Too much empty floor and ceiling in shot | framing | the shop's camera was set from across the room; now 5 m away, shelves to the ceiling, feet near the bottom edge | no critique | done; seen before in shot 1 by us (hall ceiling) |
| 4 | 3 | whole | Very tall shelves, please reduce | props at real size | choice: shelves to the ceiling were my answer to note 3; now 2.05 m, with picture panels on the wall above (`picture band`) | no critique | done; new kind |
| 5 | 3 | whole | very products more please (read as: vary the products more) | nothing repeated | `toy shelves` knew four kinds of stock; now `holds variety`: 28 kinds of toy, one or two of each, never the same on the next shelf | no critique | done; new kind |
| 6 | 3 | whole | Sign should be 3/4 too to face crowd | facing | choice: the notice turned 48 degrees towards the queue | no critique | done |
| 7 | all | - | Show me the shots you need approving | - | - | - | six pictures sent, animations/christmas-preach-shot1.jpg to shot6.jpg | Passed 25 Dec
| 8 | 1, 2, 4 | whole | the connecting area between arms, shoulders and torso is still incorrect. Look at the way he stands, the way arms hang, the way the shoulder curve goes into the pocket torso | arms and body one piece | seen before (body-kit rows 6, 7): only the line was mended, never the shapes under it | no critique | DONE: passed by Sam 25 Dec ("Yes better"; the finger: "Y that will do for now"); mended in the tool for everybody (notes/shoulders-job.md) |
| 9 | 4 | the arm up | Pointing finger too penis-like, not pointing straight, unnerving | hands | `R accuse` (blocks_poses), drawn by the King's chat; I sent it on without saying what it looked like | no critique | DONE: passed by Sam 25 Dec ("Yes better"; the finger: "Y that will do for now"); mended in the tool for everybody (notes/shoulders-job.md) Then, on the redrawn hands: "I only want to see the pointing finger", "Single finger as a circle pointing towards camera": done so |
| 10 | 1, 2, 4 | whole | Please find a variety of animation references to check this area and see where we are going wrong with the anatomy. | references first | the body kit's own job (body-kit.md row 7): it looked at two cartoons and only at the seam; the new job measures eight or more | no critique | DONE: ten measured, references/shoulders/README.md; passed 25 Dec |
| 11 | 5 | whole | "The Arceus shot -- it makes no sense for Charles to be in front facing us, he needs to be observing the action with Arceus and reacting appropriately." | staging: the King watches the action | the plan had him `faces us` for the whole shot with only his eyes moving; nobody asked where a real onlooker would look | no critique | drawn 25 Dec (chat 3): `faces right` + `turns: in`, nearer; passed by Sam 25 Dec |
| 12 | 5 | the black hole | "Add an droll eyebrow raise when the gravity magic occurs" | acting: one brow up as the hole opens and the man goes | new: an added beat of his | no critique | drawn 25 Dec (chat 3): his look `droll` as the hole opens, held into daylight; passed by Sam 25 Dec |
| 13 | 1, 2 | whole | "Something has definitely gone wrong with our mouth movements. They have become plastic, loose and inexact. It is likely this is an unexpected result of our upgrades. Obviously, we were doing mouth movements differently (look at Milburn for example) before but this hasn't been picked up on as the kits were upgraded. I think it is interfering with the acting too. Shot 1 and 2 has no discernible facial acting beyond the flapping somewhat 3D puppet mouth. A different chat on Opus Extra needs to investigate this issue and present informed solutions. This isn't quite the 'Film Cow' satire style that's in our MD." | mouths and acting, every film | tool that let it through: source/blocks_speech.py (23 Dec, in place of mouths.py); no look set it beside a passed film | no critique | new kind (the first note was that mouths were too jumpy, Dumbsday); open: its own chat, session_01J1JB7ZwowXVkBqt1R1QW5q, page notes/mouth-job.md; HELD at medium until Sam's word "override" |
| 14 | 1 | 0.58 | "Please describe what you believe this pose conveys in the human world. I am genuinely curious. I have mentioned it appearing in the project during other films" | pose: the arm on the chair, elbow thrust out | the tool put the hand on the thing and pushed the spare arm length out sideways (blocks_people reach, pole outwards); I passed it as "hand on the chair" without looking at the arm | seen before | answered in chat; fixed in the tool, not yet passed: blocks_poses `rest_on`, used by film_plan for any hand on a thing beside somebody standing, front on: the upper arm hangs, the forearm goes out (as photo sam-1) |
| 15 | 5 | whole | "have you noticed that Charles has no hands?" | hands | his near hand was "in his pocket", which side on leaves a bare cuff and no pocket: I had not noticed | no critique | fixed: the arm hangs, the hand shows |
| 16 | 5 | whole | "I believe we want to zoom in on this scene by 10%." | framing (his own ask) | - | - | done: `camera: view 1.1 times at 512 1010`; the three servants moved in 20 to 40 cm so that nobody is cut off |
| 17 | 3 | the King's face | "The shadow twitching from Patriot Christmas (Santa's eyebrows notes) has returned on Charles in the queue scene. I'd like you to investigate and explain what is happening there" | paper look | the paper look (house_look.shapes) finds pieces by their lines: an eye bag, nose or fold whose lines met counted as a piece of paper of its own and cast a shadow; lines a dot apart, none. A half-degree tilt of the head opened and closed them. Counted over 48 drawings: 618 to 830 dots of shadow, up to 212 in one drawing; now 405 to 443 but for the first three drawings | seen before | fixed in the tool (house_look._one_paper, CAST): lines drawn on skin never cut it; a shape only just thick enough casts a faint shadow. Every film |
| 18 | 5 | 41.0 to 42.6 | "Have Charles close his eyes and shake his head as the servant gets sucked into the portal." | acting (his own new idea) | - | - | done: the eyebrow goes up as the hole opens, then eyes shut and a head shake while the man goes in, open again when he is gone. The shake hardly moved on a face turned in (5 dots): the tool counted from the middle of the head, not of the face. Fixed in the tool (blocks_face._from_middle), every film |
| 19 | all | the kits | "The twitching shadows are fixed but can we fix them permanently so it doesn't come back in our kits?" (17 passed) | paper look | the fix of note 17 asked for a skin colour and a closed line: tried on all 45 heads it still blinked on others (the skin inside glasses, a beard, dark skin, a dark place) | - | fixed in the tool (house_look._one_paper): no skin colour, no closed line asked for; a shadow fades, never switches; the same by day and in the dark. All 45 heads, blinking dots at full size by day: 21,978 before 25 Dec, 8,516 after note 17, 1,123 now; heads over 100 dots in any light: 34, 25, 7 (hemsworth, farage, cumming, simu-liu ... still have a little). Bench: source/shadowtest.py (by hand, when house_look changes; not an automatic check: that needs his Y) |
| 20 | all | whole | "Implement all changes and then produce new animatic" | - | - | - | animatic 2: notes 14 to 19 and the mouth chat's way (his pick, 1) |
| 21 | 6 | line 6 | "Change dialogue to 'filthy Jurassic Park monstrosity'" | script (his own new words) | - | - | done: line 6, "not your filthy Jurassic Park monstrosity." His guessed time 6.5 to 7.3 s, so shot 6 is 0.8 s longer until his recording |
| 22 | 1, 2 | whole | "Try and refine the acting in shots 1 and 2" | acting | the plan gave one look to a whole line (warm; grave); the stressed-word beats only trembled on top of it | seen before (13) | done: a look for each thought, his own new looks in references/faces/charles/trace.py (composed, kindly, beaming; troubled, sorrow, disdain, appeal, solemn). Added: a small bow at "Good afternoon", eyes down on "year", aside on "hoodlums", his hand to his heart from "for many of us", a nod on "cards" |
| 23 | 3 | the King's face | "The shadow flicker effect remains to the left of Charles's nose throughout the queue scene" (27 Dec, on animatic 4) | paper look | given before (17, 19). The fix of 19 let a closed-off patch of skin cast its own shadow once it was 30% of the face or more: when nose, fold and eye bag lines met, his cheek was. And the bench (shadowtest) watched only six heads seen square on, never this turned-in face at the animatic's size; the new pencil lines also cut his white hair into slivers that did the same under his hairline | seen before (17, 19) | done in the tool (rustic.LOOK, house_look._one_paper): same colour is one piece of paper whatever its size; lines and slivers belong to the piece they lie on. On his face in this shot, dots that blink, drawing to drawing: 4,782 before; the six bench measures 1,086 to 397. Seen in the film itself (chat of 27 Dec, 13:21): the queue scene drawn alone at the animatic's size, all 101 drawings: 9,220 dots on and round his face with the old setting, 768 now, none beside his nose (at full size, his face alone: 3,288 before, 61 now); what is left is at his hair's edge and where the people round him sway. Clip: animations/christmas-preach-queue-clip.mp4; his face before and now: animations/christmas-preach-queue-face.mp4 |
| 24 | 6 | "I want the card for my royal collection" | "Once this has been done, add it to the scene and show me what it looks like. It would appear during the 'royal collection' line after the fuck you." (27 Dec; the picture: notes/royal-library-cards/charles-binder-full.jpg) | a new scene (his own ask) | - | - | done: shot 6b, 46.4 to 49.6 s of the plan; the open binder draws his 18 cards for every film (cards.HIS18, places_library `card binder`, first 0); the rough look holds a card still so its name reads (rustic.small) |
| 25 | 3, 4 | his arms | "Please have his arms crossed in frustration in the queue, and in the following shot his arm at his side until he points. He is in the 'sincere' pose for too long. Otherwise good." (27 Dec, on animatic 5) | acting: a pose left on | the plan put his hand on his heart in shot 2 and never took it down; an arm place carried on over any cut, to another place too | no critique | done: `arms: folded` in shot 3, `hang` then `accuse` in shot 4. In the tools, every film: a hand gesture (chest, accuse, raise, wave, shrug, out) is down again at a cut to another place unless the plan says so there, and the tool says so (physical.gestures_end); folded arms on somebody turned in end on the other arm, no hand out past his side (blocks_poses `fold_over`: they were never drawn turned in before) |
| 26 | all | whole | "Please create a separate version at 1.3x speed." then "1.3 definitely better for short video content. Voices pending" (27 Dec) | pace (his own choice) | - | - | done: `pace: 1.43`, a new plan word any film can use (finish.py); for every new short film too (his Y, 27 Dec: "Y for now. We can always change it back"): the line is in story/satire-template-plan.txt. The subtitles are now timed for the film's own pace (subtitles.fit): 12 of 27 were up too briefly in the copy he chose, 4 with the guessed line times now. animations/christmas-preach-vertical.mp4 is still the copy he chose; the new subtitle times come in with his voices |
| - | all | the paper | "Can I check we are still using the usual paper colour filter over our videos originally started in the JD Vance film?" | question | - | - | answered: yes, unchanged since 12 Nov (0.70 / 0.45; measured on the films: Milburn .46, this one .43 to .44). The saved animations/ad-vanced-notice-vertical.mp4 has NO paper on it: told him |

| not kit | christmas_preach_drive.py | shot 5 only: this film's creature, ropes and hole laid out on its own drive; the pieces it uses have their rows |

Decisions made (kept so a long session or a new session never has to rediscover them):
- **Sam, 25 Dec, the toy shop (typed in the first chat, seen in its record):** "I can settle this. I want the shot from the side of the queue, counter at the end to the left, everyone turned slightly inwards rather than all pointing to the side, just like the queue in Patriot Christmas." Reference: references/christmas-preach/queue-patriot-christmas-1.jpg, -2.jpg. The turned flat drawing is being made: notes/turned-in-job.md. The question about a side-on head shake is dropped unless the turned one does not read.
- Chat 2, 25 Dec: servants' marks in shot 5 moved from the places page's: G stands behind H, or the two ropes and men covered each other; the hole up and right of Arceus (2.0 across), or it sat on its head. Hall cameras tilted down (too much ceiling); shop camera closer, R seen between the wife and the King.
- First stills of all six shots together, 25 Dec (King still a first pass): everything draws. For the board: shot 3 has too much ceiling and floor, so frame it closer on the queue (the King's face is under 162 dots); K, M, W, Q, R need something that changes in shot 3 and F, G, H in shot 5 (the ropes come from extra()); the 6 s after line 5 is the hole; shot 6 needs the full shout's face from the King chat; no hand is on the green chair yet in shot 1.
- The King chat's people file had F and H the wrong way round (H must be the strongest and the one taken): told it, 25 Dec; check it before the board.
- Sam, 25 Dec: "1. 3 / 2. 2": the three parents behind are restless and shuffling; Arceus takes the servant pulling hardest (H; F is the gentle one, G the frightened one).
- Sam, 25 Dec: "11 / Y to plan": the servant goes in whole, spinning and shrinking; shot 4 through his teeth, the shout kept for shot 6; the beat sheet agreed.
- **Several chats at once** (Sam, 25 Dec: "Permission for multiple chats as long as they work well in conjunction"). Who owns what, so none edits another's files:
  - The film's chat (session_01J1JB7Vwisv6HRQjiZ1jUEh): this page, the beat sheet, `story/christmas_preach-plan.txt`, the board, the animatic. It alone puts the pieces together.
  - The Arceus practice (open now, session_01J1JB7WrmzjX1gA5r1DPKxs): the creature's own new file, the rope pull in `source/blocks_acts.py` and its word in `source/film_plan.py`, the black hole and magic in a new effects file, `notes/arceus-practice-job.md`.
  - The King (opened 25 Dec on Sam's Y): everyone's faces and clothes, `story/christmas_preach-people.txt`; its page `notes/christmas-preach-king.md`.
  - The places (opened 25 Dec on the same Y): the hall, drive and toy shop, `story/christmas_preach-places.txt`; its page `notes/christmas-preach-places.md`.
  - Each chat: merges the main line first, writes only its own page, adds only its own catalogue rows, pushes small and often to the main line, and never messages another unless it is blocked. Anything one needs from another goes in its own page under "For the film".
- Sam's answers, 25 Dec: 1 the King's lines in the shop and on the drive carry on over the picture, his mouth shut, the cashier silent; 2 Y, the showstopper runs about 6 s past the line; 3 servants in a royal footman's uniform with a lab coat over it and glasses; 4 the sign reads POKÉMON SOLD OUT; 5 Y, one worn-out couple in front and three fed-up parents behind, no children; 6 N, no sounds: voices only; 7 Y, the practice clip first.
- Branches named at the start (25 Dec): dumbsday-v2-beards, patriots-2-new-chat5, dumbsday-v2-final and commons-build-9 have work not on the main line; all belong to other films or jobs, left for their own chats.
- The real 2025 speech (Lady Chapel, Westminster Abbey; text printed in full by HELLO!): opens on "The Queen and I", 15-30 words a sentence, calm and warm, paired clauses, lists of three, "I find it enormously encouraging", ends "with these words and my whole heart, I wish you all a most peaceful and very happy Christmas". The delivery to copy: slow, even, sincere, small nods, long pauses.
- The real 2026 speech was filmed in Highgrove's hall (HELLO!, LBC, IBTimes), the first from Highgrove; the front door photo is from the same day's press pictures.

Screenplay and title: given 25 Dec 2026 (the film's start)

## Kit found at the start
(kitfilm begin, 25 Dec: the empty list to fill by reading the catalogue)

## What we have, can adapt, must build
(Fill this by READING, before any question to Sam: read guides/kit-catalogue.md whole, once. One row per person, garment, hair, place, prop, pose, move, group and effect; also each reaction, exit and hand-over of a thing, and each side a known face is seen from (replayed on three past scripts, those were the ones missed). HAVE: as it is; ADAPT: say what changes; NEW: name the nearest piece you looked at; NONE: lines with nothing to draw (dialogue, rules), e.g. "12-30". Every numbered line is answered. Then `python3 source/kitlist.py check FILM`, and `sam FILM` prints the list that goes to Sam with the script. No prices.)
1. Film Title: Christmas Preach
2. Setting: The King's Christmas Speech 2026
3. Satire: The King gives an extremely sincere speech to the nation about something completely irrelevant
4. See reference photos for speech framing and location (photos sam-1, sam-2: the King at Highgrove, inside)
5. Find references and text descriptions/transcripts from 2025 Christmas speech for style and delivery
6. Keep cuts choppy between sentences but respectful of the King and his message
7. SHOT 1, Highgrove House. The King: "Good afternoon and a very Merry Christmas."
8. SHOT 2, *zoomed in* "This year, an epidemic of scalpers and smash-and-grab hoodlums have made it near impossible for many of us to obtain Pokemon cards."
9. SHOT 3, *the King second in the queue at a toy store like Smyths*
10. SHOT 3, the cashier is pointing at a sign on the counter that says POKE'MON SOLD OUT
11. SHOT 3, the cashier is explaining the situation with a shake of the head (typed "shame")
12. SHOT 3, the parents before the king look stressed and dejected
13. SHOT 3, the king looks genuinely shitty and annoyed
14. SHOT 3, King: "I am literally the King of England and not even I can obtain the boosters or expansions I need."
15. SHOT 4, *Back to Highgrove, angry, accusing the camera* "I will get my shiny Arceus no matter how much crime you disgusting peasants commit!"
16. SHOT 5, *outside Highgrove, see reference* (photo sam-3: the front door, wreaths, drive)
17. SHOT 5, three servants are trying to control the god Pokemon Arceus on the driveway (photos sam-4, sam-5)
18. SHOT 5, Arceus majestically makes one vanish into a black hole with intense cosmic magic (photo sam-6)
19. SHOT 5, the king looks unimpressed nearby
20. SHOT 5, this is a showstopper scene
21. SHOT 5, "My nerd servants tried to make me feel better by creating a real Arceus using genetic modification and artificial intelligence."
22. SHOT 6, *Highgrove interior, king enraged* "F*** you, I want the card for my royal collection, not your filthy monstrosity."
23. Photos (25 Dec): 1 and 2, king at Highgrove; 3, king on drive at Highgrove; 4 and 5, Arceus; 6, Arceus using cosmic magic

| brief lines | thing (in Sam's kind of words) | HAVE / ADAPT / NEW / NONE | file | what changes, or the nearest piece looked at |
|---|---|---|---|---|
| 1-6, 23 | none: title, idea, how it should feel | NONE |  |  |
| 7, 8, 13, 15, 19, 22 | the King's head: front (calm, sour, angry, enraged, unimpressed) and side | NEW | source/blocks_face.py | nearest: the traced heads (Farage, Healey); his must be traced from his own photos, with white combed hair; side view for the queue |
| 7, 8, 14, 15, 21, 22 | his mouth matching Sam's recorded voice; starred and bleeped swear | HAVE | source/blocks_speech.py, source/subtitles.py, source/swearcheck.py | by itself |
| 7, 13, 19 | the King's charcoal suit: two buttons, small-patterned tie, white pocket square | ADAPT | source/blocks_wear.py | the kit's suit; add the tie's small pattern and the pocket square |
| 7, 15, 22 | the King standing with one hand on a chair back; pointing at us in anger | ADAPT | source/blocks_poses.py | hand to a chair back at its real height; an accusing point straight at the lens is the one view that breaks, so the arm goes up and across |
| 7, 8, 15, 22 | Highgrove hall: marble fireplace with lit fire, garland, lit tree, gilt painting, green chair, rug | ADAPT | source/places_tables.py, source/places_grotto.py, source/places_furniture.py | all the pieces exist; the mantel gets its carving and garland, the tree the photo's lights and baubles, the room dark and warm |
| 8 | hard cut to a closer framing | HAVE | source/film_plan.py | the plan's camera words |
| 9, 10 | toy shop: counter, till, shelves of toys behind, SOLD OUT sign on the counter | ADAPT | source/places_shop.py, source/places_furniture.py | counter, till and shelves exist; toy boxes on the shelves and the sign are new |
| 10, 11 | the cashier in a shop polo and badge: points at the sign, shakes the head, talks | ADAPT | source/blocks_uniforms.py, source/blocks_folk.py | polo and badge drawn flat (the old one is solid); point, shake and talk exist |
| 9, 12 | the parents in front, and people behind the King: stressed, dejected | HAVE | source/blocks_folk.py, source/actingset.py | invented people, winter coats, slumped |
| 13 | the King in the queue, sour and annoyed, seen from the side or front | ADAPT | source/actingset.py | his own version of the feeling once his head is traced |
| 16 | Highgrove front: honey stone, white double door, two wreaths on red ribbons, steps, creeper, clipped box balls in stone pots, gravel | NEW | source/places_outside.py | nearest: the house fronts and trees there; none is a stone country house |
| 17 | Arceus: white body, gold wheel with green gems, long crest, gold hooves; stands, rears, strains, floats, turns its head | NEW | source/mounts.py | nearest: the horse's legs and gait, the way the wolf and whale are built; drawn flat from Sam's two pictures |
| 17 | three servants with ropes, heels dug in, dragged about on the gravel | NEW | source/blocks_acts.py | nearest: lean, stumble, carry heavy; a pull on a rope with the weight going both ways has never been made |
| 17 | the servants' clothes | NEW | source/blocks_uniforms.py | nearest: the scrubs and coats; what they wear waits for Sam's answer |
| 18 | the cosmic magic: star burst with curling gold arms, circle of rings on the ground, coloured beams, sky going dark | NEW | source/kit.py, source/places_yard.py | nearest: the one soft glow and the night sky; hard-edged flat shapes moving in time |
| 18 | the black hole, and a servant pulled off his feet into it, stretching, then gone | NEW | source/blocks_falls.py | nearest: falls by weight; being drawn into a point has never been made |
| 19, 20 | the King watching beside it, unmoved | ADAPT | source/actingset.py | his deadpan face, one slow blink or look away |
| 21 | the line about the servants over the picture | HAVE | source/voices.py | the plan carries a line over another shot |

## Methods for this film (read before planning)
(methods.py at the film's start: the proven way for each kind of thing this film has; plan every person, place and move with these; a NO PROVEN WAY line is practised first or said to Sam plainly)
- Sitting, standing up, sitting down (brief: "sit"): the plan's `sits:` with the seat's real height; lap and knees show front on, the feet never move as they rise. Tool: blocks_poses.py (sit, rise); blocks_seats.py. Not: hand-built legs per shot (DWP'd 3, twice).
- Anyone seen from behind (brief: "back to"): the person's own back drawing; hands held in front are hidden, so choose a pose that reads from there. Tool: blocks_flat.py (back). Not: a pose that reads only from the front.
- A crowd or a group on screen (brief: "queue"): invented people who all differ, each on their own rhythm; offer Sam ways to vary their behaviour before their moves are built (rule 94). Tool: blocks_crowd.py; blocks_folk.py; research/crowds-and-big-action.md for a mass crowd. Not: a crowd of near copies (The Patriot 5 notes 6, 13). Proof: rule 94.
- One person touching another, or a hand on a thing (brief: "grab"): the plan's `hand R: on NAME` or `holds:`; it lands on the other person's own drawing, and says so when it cannot reach. Tool: film_plan.py; physical.py. Not: a hand floating on Barlow's chest (Huang-derful 27).
- A new or complex move among people and things (brief: "grab"): the plan's words first (walks, holds, does); what they cannot say is worked out in metres before drawing, and only what passed is drawn. Tool: film_plan.py; moveplan.py (its MAP). Not: moves posed by eye then fixed note by note (Coplifting robber, chats 7-13). Proof: rule 102.
- Staging Sam gave a reference for (brief: "reference"): stage from Sam's reference first, then fit the shot. Tool: the plan's staging. Not: two-shot staging that ignored his reference (DWP'd).

## Closer look at animatic 1 (chat 3, 25 Dec; before Sam saw it)
- Pages read: the film, how they move; my own sheets of shots 3, 4, 5 in the picture. Found and mended: the cashier's badge cut in half by her sleeve (blocks_uniforms: turned in, it goes on the other breast); the swear in the subtitles unstarred while there is no take (film_plan's captions now star it themselves).
- The page's numbers: the JUMPs are all cuts, the missing HANDs are behind somebody or in his pocket; none real.
- Clipping, shot 3: 14 lines, P into R up to 14 cm, M's forearm 4 cm and the cashier's 2 cm into the counter: the hidden solid figures, not the drawing; each is behind somebody or the counter. Left as they stand (Sam passed the marks), named to him. Shot 5: F, G, H not tested by the tool; looked at by eye.
- To set beside Sam's own notes on this animatic in notes/blocks-seeing.md, then ask him whether to keep the closer look.
