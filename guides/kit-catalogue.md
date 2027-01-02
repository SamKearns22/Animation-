# Kit catalogue: everything already built (rule 28)

Read this whole, once, when planning a film, and match by meaning. Later, for one thing: `python3 source/catalogue.py find "what you need"`. A film that builds something shared adds its row here when that stage ends
(what it is in plain words, its file, how to see it, what it can't do); the end of a chat names what is missing. **New films are drawn with the flat people** ("People"); the old solid people are only for films already made with them.

**Contents:** Whole films and places · People · What people do · Creatures and machines · Props and effects · Sound and words · Planning, drawing and looking · The old solid people · Things in finished films · Built in · Passed the critique

## Whole films and places
| what | file | notes |
|---|---|---|
| Andrew's palace room (flat, one wall): green patterned wall, red curtains, the painting of the palace, the red platform, the carpet's border | `story/auld_hutt-places.txt` (place `palace`), `source/places_auld_hutt.py` | views `palace`, `palace waist`, `palace him`; only `palace` is used and checked in the film |
| **A whole film from its words:** people, places and shot plan read, joined and drawn; faults said by line number before drawing; only changed drawings drawn again | `source/film_plan.py`, `source/satire_template.py` | `python3 source/film_plan.py new NAME`; example `story/engine-proof-plan.txt` |
| **Nothing through anything, eyes, joins and acting looked after by themselves** on those films | `source/physical.py`, `source/playing.py` | says what it put right and what it could not |
| **Places from a description (the places kit):** a place is plain lines in metres, one plan for every camera; 67 kinds of piece and more below | `source/places.py`, `source/places_parts.py`, `source/places_outside.py`, `source/places_rooms.py` | `python3 source/places.py describe FILM` lists a film's; words at the top of the file |
| **Ready places in one line:** office, grand office, living room, meeting room, waiting room; street (a terrace each side), high street (shops) | `source/places_furniture.py`, `source/places_street.py`, `story/ready-places.txt` | furnished, with cameras to copy; `without:` and the film's `colours:` |
| Court: panelled walls, royal arms, judge's bench, witness box, dock, gavel, clock; the court from outside; steps, trees, clouds, brick fronts | `source/places_parts.py`, `source/places_outside.py` | `story/blessed-places.txt` |
| Prison: cell by day and by moonlight, cot, grated window, van cubicle, landing phones, association room, television on a bracket, gatehouse, gate at night, outer wall, razor wire, flood lights, yard | `source/places_rooms.py`, `source/places_yard.py` | `story/blessed-places.txt`, `story/patriots5-places.txt` |
| Building site (concrete frame, scaffold in two halves with people between, tower crane, pipes, fences, skip, portacabin, hoarding, cones) and grand-room pieces (bookcase, doors thrown open, chandelier) | `source/places_site.py` | `story/brexit-is-done-places.txt` |
| Shop or cafe: glass bake cases, counter, till, coffee machines, oven, menu screens, fridge that empties, tables, signs | `source/places_shop.py` | `story/coplifting-places.txt`: copy the plan lines |
| Cabinet or committee table: table top, curtains, tumbler, name cards, folder | `source/places_tables.py` | any boardroom |
| Living room set for a TV interview (window, bookcase, certificates, rug, armchairs) | `source/places_parts.py` | `story/disgraced-places.txt` |
| Box room at night: desk monitor lit or seen from its own side, keyboard and mouse, curry tubs, sauce pots, lager cans (upright, crushed, lying), single bed, cardboard box; a dark room lit by one hard-edged shape of screen light ; a can that rocks, tips, rolls and drops off the desk (`changes: ... go`) | `source/places_boxroom.py` | `story/patriots-2-new-places.txt` place boxroom |
| **Outside Gaza:** desert scrub with a winding double track, dry bushes and stones, the concrete wall with its watchtower and wire, ruined blocks, a broken minaret, rising smoke, small swirls of dust curling along the ground (`gaza dust`; never a funnel: Sam, 30 Dec)| `source/places_gaza.py` | `story/keyboard_karen-places.txt` place gaza; words `gaza land`, `gaza wall`, `gaza city`, `gaza minaret`, `gaza smoke`, `gaza dust`, `scatter` |
| **A missile landing in a city a way off:** it comes down on a thin trail, a fireball, flying bits, black smoke that rolls up and stays, a burning block with flame that stays | `source/places_gaza.py` `gaza strike` | in the places file `gaza strike: at X 0, depth D, seed`; in EVERY shot that sees it `changes: the strike age 0 to 60, from TIME by TIME +60, evenly`; it lands .75 s after TIME; blast sound: `sound: explosion` |
| **Tel Aviv from a distance before dawn, interceptors twirling up to meet falling missiles** (2 Jan): towers, flat roofs, each missile draws its own trail, trails stay and fill the sky | `source/places_telaviv.py` (word `telaviv`) | `story/this_again-places.txt`; `start` = the film second it begins; hits in `RAID`, interceptors in `BATTERY`; still camera; notes/this-again-skies-job.md |
| **A Dubai street just after sunrise, with a car park ramp marked SHELTER in English and Arabic** (2 Jan): glass towers, palms, shops, road, a parked car; burning scraps falling on smoke trails; the tail of a missile that falls by weight, lands on a runner, dust hides him | `source/places_dubai.py` (word `dubai`) | `story/this_again-places.txt`: place dubai; notes/this-again-dubai-job.md |
| **The Middle East from very high up at dawn, missiles crossing both ways** (2 Jan): true coasts, borders, rivers and sunrise, the curve of the world; a few arcs, then dozens, then hundreds | `source/places_mideast.py` (word `mideast`), `source/mideast_map.json` | `start` as above; `PER_BEAT` is the build; `CAM` looks from anywhere over 22 to 75 east, 2 to 48 north; no words or flags |
| **An American suburban road:** detached houses with garages, porches, shutters, drives and mailboxes, lawns, a verge and a path, tree-lined all the way round | `source/places_suburb.py` (`suburb homes`), `street: ... ground suburb` | place road in the same file; true from any side, a camera on it can turn right round |
| **A big black luxury four by four**, from any side, driving (`rolls: the car from X D to X D`); dark glass, no badge or name | `source/places_suburb.py` (`big car`) | faces is the way its nose points |
| **A whip pan:** the camera turns on the spot inside one shot, with its streaks | `camera turns: 0 to 180, from TIME by TIME` in a film's plan (`source/film_plan.py`) | needs a place that is drawn all the way round (the street kit is) |
| Hospital and ambulance: trolley somebody lies on, heart monitor with moving traces and leads, drip, ward curtain, gas panel, sink, glove boxes, bin, wall rail, swing doors people are seen through, wall sign; inside of an ambulance and its side | `source/places_medical.py` | same file: places ambulance, corridor, bay |
| Rough grey sea and its boats, side on: low sky, bands of water with white crests, all-weather lifeboat with bow wave and spray, long inflatable; the boats and all aboard ride one swell | `source/places_sea.py` | same file: places sea, rescue |
| **The dinghy at sea with 21 aboard, three rows deep** (Auld Lang Syne, 31 Dec), and a shingle beach at dusk with the same dinghy pulled up | `story/auld_boats-places.txt` (place `atsea`, views `joy`, `near`, `atsea`; place `beach`), `source/places_auld_boats.py` | everybody `rides: the dinghy`; front row `sits: 0.28`, back row `up .46`; the beach is not used in the film |
| In a plan: somebody laid on a trolley or aboard a boat, a thing of the set that rolls along, doors that swing | `source/film_plan.py` (`rides:`, `rolls:`, `changes:` in its MAP) | |
| Shopping-centre Santa's grotto: two floors of lit shops, hut, stage, throne that rocks, trees, presents, fence, ropes | `source/places_grotto.py` | `story/patriot-christmas-places.txt`; draft |
| Country house at Christmas (Highgrove): hall with carved marble mantel, moving fire, garland, twinkling fir, gilt landscape, cream doorway, green chair; the stone front with white doors, wreaths, creeper, box balls in pots, shrubs, gravel. One number turns day to a starry night (its people go dark with it), another makes everything that grows lean to a point, others drag heel marks | `source/places_estate.py` | `story/christmas_preach-places.txt`: places hall, drive |
| Royal Library at Windsor (26 Dec): oak cases, railed gallery, tall window, black glass cases (manuscripts or cards), carved chairs, clock, portraits, red carpet | `source/places_library.py` | `ready: royal library`, `cameras: ready` |
| Oval Office at night, flat (Auld Lang Syne, 31 Dec): gold curtains and swags, three tall windows (`sky day` for daylight), desk, tall chair, US and eagle flags, blue carpet with a faded eagle | `source/places_auld_trump.py`, `story/auld_trump-places.txt` | views `oval close` (three people in a huddle), `oval party` (head to foot), `oval wide`, `oval waist` |
| Command bunker, flat (Auld Lang Syne, 31 Dec): low concrete vault, strip lights, pipes and cables, six screens (made-up maps, no words), Ukrainian flag, radio rack, table with a paper map, laptops, mugs, radios | `source/places_auld_kyiv.py`, `story/auld_kyiv-places.txt` | views `bunker` (five people side by side), `bunker_close` (three, from the waist up) |
| Trafalgar Square at night, looking north, flat (Auld Lang Syne, 31 Dec): the National Gallery lit up, yellow banners, terrace and steps, the column's foot, a lion, a lamp, sky for fireworks | `source/places_auld_protest.py`, `story/auld_protest-places.txt` | views `square` (a whole crowd), `square waist` (nearer, the same spot) |
| Pentagon press room (28 Dec): wood, grey-blue and curtained wall, ceiling with studio lamps, oval sign, US flag and two eagle flags in folds, dark blue lectern with its seal and microphone; six reporters from behind who shift, take notes, and one who turns to look (one camera only) | `source/places_pressroom.py`, `source/blocks_reporters.py` | `story/first_strike-places.txt`: place press; how to call it: `notes/archive/first-strike-pressroom-job.md` |
| Toy superstore: till counter with carrier bags, till, tent sign read from both sides, a real plain A4 notice in a clear stand (`counter notice`), shelves of 28 different toys (`holds variety`), picture panels above them (`picture band`), tall shelves (boxes, soft toys, cars, packs), queue rail, hanging signs, blue band, cage of balls | `source/places_toyshop.py` | same file: place shop |
| Any room as a true box for turned cameras; a plain solid (a shelf, a step) | `source/places_rooms.py` (`plan_room`, `solid`) | |
| House of Commons chamber: benches, gangway, Table, despatch boxes, Mace, Speaker's chair, galleries, twelve TV cameras (3D) | `source/commons_set.py` | `python3 source/commons_set.py samsheet OUT.jpg`; any film names it as a place, full House and twelve cameras with it: `source/places_chamber.py` (`ready: house of commons`); the test scene: `story/commons-plan.txt` |
| Dusk sky and sea for one locked camera; `glow()` lights it under a fire | `source/seascape.py` | about 0.2 s a picture |
| Any plan's rooms blocked out in 3D, the next room seen through every door | `source/sets.py` | only with Sam's yes to 3D |
| **Blessed's prison cell at night** (31 Dec): brick, barred window, cot, shelf, moonlight in panes on the floor | `story/auld_blessed-places.txt` (place `cell`, view `cell night`) | the night is in the place's own colours |
| **English village at New Year** (Auld Lang Syne, 31 Dec): church with its clock at midnight, thatched and slated cottages, green, telephone box, lamp post, pond, fields; true from high above down to the green | `source/places_auld_binface.py`, `story/auld_binface-places.txt` (place `village`) | views `above`, `village`, `close`, `three`; the camera faces up the green (facing 0) |
| **Red Square on a winter night from a Kremlin balcony** (31 Dec): St Basil's, clock tower, wall, arcade, stone balustrade; a PARADE that moves (troops in step with the song, tanks, missile launchers, flags, crowd); view `square` from behind and above, view `faces` turned round on them | `source/places_auld_moscow.py`, `story/auld_moscow-places.txt` | `red square parade`, `moscow terrace`, `moscow parapet`; photos references/red-square |
| **The grounds of SpaceX at night** (31 Dec): white factory with lit windows, a rocket booster on its black legs, palms, hedge, paved yard; `side 1` is the other way, the office block. The name in plain letters, no logo | `story/auld_musk-places.txt`, the foot of `source/places_auld_musk.py` | kind `spacex grounds`; views `drones`, `four`, `pair_jensen`, `pair_musk` |

## People
| who | file | notes |
|---|---|---|
| **Five glum women in long gold gowns** (Magda, Oksana, Irina, Petra, Zoya: invented, 29 to 36): high neck, long sleeves, red trim, an iron cuff, a chain from the wrist to Andrew's fist | `story/auld_hutt-people.txt`, `source/blocks_auld_hutt.py` | in a people file: `flat: hutt gown cuff L` (or `R`); he is the joke, never they |
| **Any person, flat, from a few lines** (height, build, skin, hair, clothes): front, side and back. Clothes so far: suit (with or without a tie), jumper, T-shirt, short-sleeved dress, skirt; the named characters' own (school robe, The Patriot's jacket, the heroes) | `source/blocks_people.py`, `source/blocks_flat.py`, `source/blocks_wear.py` | `python3 source/blocks_people.py sheet NAME OUT.jpg`; `missing NAME` says what it can't draw. Uniforms, coats and hoodies: the row "Working clothes" below. Not yet: hats, shorts, long sleeves on a dress, stubble, receding hair. Turned a little towards us: the row below; further round: never |
| **A flat person turned a little towards us** (a queue seen from its side), left or right, standing: every build, garment, arm place, feeling, talking and head shake; Sam, 25 Dec: "They are much better" | `source/blocks_flat.py` (`_inward`), `source/blocks_face.py` (`_inward`, `_backhead`) | in a plan: `K: at 0.7 3.6, faces C, turned in` (or `faces left, turned in`). Not sat; walking he is side on until he stops. No solid: the front drawing slid sideways, the back of the head from the side drawing |
| **A real person's head,** traced from their photos: turns, talks, feels | `source/blocks_face.py`, `references/faces/NAME/trace.py` | how: `notes/blocks-faces.md`. **Traced:** Abbott, Badenoch, Burghart, Burnham, Cumming, Evans, Farage, Haigh, Healey, Hegseth (looks of his own `toy`, `toy big`; his suit in `source/blocks_hegseth.py`), Hemsworth, Hoyle, Mackie, Mahmood, Mamdani, Marsden, Meloni, King Charles (with six looks of his own, `looks` in his trace), Pascal, Powell, Pugh, Rayner, Romijn, Sanders, Simu Liu, Tatum, Trott; Harry Potter and Ron Weasley (the HBO series'); The Patriot |
| **Donald Trump, all of him** (31 Dec): MidTerminal's Trump in the flat kit: head, buttoned navy suit, long red tie, flag pin; sings; looks of his own `glad`, `glad big` | `references/faces/trump`, `source/blocks_trump.py` | `head: house trump`; 2 Jan: eyes, brows, nose, mouth and creases traced again from photos, to Hegseth's standard (Sam's Y); head shape, dome, fringe and tan are MidTerminal's; `listless`; no blind name test done |
| **A person's own three-quarter head** (2 Jan): `three=dict(face, hair, rear, neck, ear, at, patches, strands, lines)` in their trace, measured on a three-quarter photo of THEM; the kit uses it by itself whenever the head is turned half way or more, and eyes, brows and mouths act on it. So far: Trump. Everybody else still gets the one general rule (the front drawing slid) | `source/blocks_face.py` (`_own_three`), `references/faces/trump/trace.py` | needed for hair that leans, a receding temple, a heavy jaw, a far side that goes out of sight; give it to anyone famous who is turned in a film |
| **Epstein's ghost** (31 Dec): scorched, see-through, in a polo, standing in flat flames that move, flames at his neck and shoulders; an arm round each of two men in front of him (`hold_both`); sings | `references/faces/epstein`, `source/blocks_epstein.py` | `head: house epstein`; whatever is behind his chest shows through a little; no blind name test done |
| **Any head from the side,** flat (24 Dec): face, hair, ear, glasses, beard, balaclava, talking mouth, neck; the shirt collar round it | `source/blocks_side.py`; `blocks_flat._side_collar` | drawn by itself whenever a person is side on; a person's own profile: `side=dict(...)` in their trace |
| **Known people with photos but no traced head yet:** Blair, May, Huang, Tice, Jenrick, Braverman, McFadden, Moran, Walliams, Butler, Huw Edwards, Danny Tommo, Kelsey Grammer, Ribeiro-Addy | `references/faces/NAME/` | trace first |
| **Beards and facial hair as hair** (Sam's Y, 24 and 25 Dec): full, stubble, moustache, droopy, pencil, goatee, long; front, side, talking; any colour | `source/blocks_beard.py` | by itself on every bearded person; people file `beard: stubble`, `beard: goatee C` (also short, moustache, droopy, long, pencil); a trace's `beard=dict(kind=...)`; `python3 source/blocks_beard.py OUT.jpg` shows them |
| Invented people who all look different: skins, ten haircuts and a woolly hat, face shapes, glasses, every kind of beard, on crowds too | `source/blocks_folk.py` | `folk(n, seed)` |
| Body shapes: men slim, average, athletic, jacked, stocky, heavy, older; women slim, hourglass, straight, athletic, jacked, pear, full, heavy; children 5, 8, 11, 15 | `source/blocks_shapes.py` | |
| **Crowds:** standing (cheer, clap, chant, jeer, phone, watch, dance, sway), from the front or behind; a street; rows of benches | `source/blocks_crowd.py` | no two neighbours alike |
| Skirts, dresses, bare legs, pumps, trainers, boots | `source/blocks_skirts.py` | |
| **Working clothes, flat, on any build:** paramedic, doctor's scrubs, nurse's tunic, lifeboat crew (life jacket, helmet), foam life jacket, zipped coat, hoodie, hood; stethoscope, lanyard; oxygen mask with its tube; an open white lab coat, over a royal footman's uniform too (Christmas Preach); long winter overcoat, padded coat, scarf; a shop's polo with a name badge; a suit's dotted tie and pocket square | `source/blocks_uniforms.py` | people file `flat: paramedic`, `flat: scrubs R G B, stethoscope, lanyard` ...; seen with `python3 source/blocks_people.py sheet patriots-2-new OUT.jpg` |
| **People of the Gulf, seen from the side** (2 Jan): white kandura with headcloth and black cord, abaya with headscarf (any colour), site worker with hard hat and orange vest, delivery rider with helmet and box, Dubai police (sand uniform, green beret, no real badge), sunburnt man in polo, shorts and flip-flops | `source/blocks_dubai.py` (`wear(s, "kandura")`, `abaya R G B`, `site R G B`, `rider R G B`, `police`, `expat R G B`) | `python3 source/blocks_dubai.py OUT.jpg`; hats from the side only |
| The Commons: the Speaker's gown, a printed dress | `source/blocks_chamber.py` | people file `flat: gown` |
| Superheroes, flat: Steve, Thor, Sam Wilson, Cyclops, Reed, Gambit, Shang-Chi, Mystique, Yelena, Doctor Doom, the hammer and shield | `source/blocks_dd_a.py`, `source/blocks_dd_b.py`, `source/blocks_dd_c.py`, `source/blocks_dd_d.py` | seen in `source/dumbsday_v2_flat.py` |
| **Russell Brand** (Auld Lang Syne, 31 Dec): traced head with topknot and grey beard, grey prison sweatshirt, joggers, white shoes; a look of his own, `beam` (a big open grin) | `references/faces/brand/`, `source/blocks_auld_blessed.py` (`prison`) | lines to copy: `story/auld_blessed-people.txt`; `notes/auld-lang-syne-blessed.md` |
| **Danny Tommo and The Patriot's seven men** (Auld Lang Syne, 31 Dec): Danny traced; the seven invented, each his own build and balaclava, helmets and life jackets | `references/faces/tommo`, `gangbig`, `gangtall`, `ganground`, `gangshort`, `nick`, `gangfit`, `gangold`; `source/blocks_auld_boats.py` | lines to copy: `story/auld_boats-people.txt` (`flat: gang coat (or hoodie), lifejacket, helmet, badge`) |
| **Jesus Christ** (Auld Lang Syne, 31 Dec): the church-painting figure, an invented face, nobody real: long dark hair, beard, off-white robe with a cord, sandals; `beam` too | `references/faces/invented-jesus/`, `source/blocks_auld_blessed.py` (`robe`) | the robe and sandals fit anybody: `flat: auld_blessed robe` |
| **Nigel Farage** in his fawn covert coat with the velvet collar (31 Dec); looks of his own: `bewildered`, `wary`, `softening`, `merry`, `grinning` | `references/faces/farage/`, `source/blocks_auld_binface.py` (`flat: covert`) | lines to copy: `story/auld_binface-people.txt` |
| **Count Binface** (31 Dec): the silver bin with its lid, plates, cape; no mouth: the bin dips with each sung word, nods, turns, laughs | `source/blocks_auld_binface.py` (`flat: binface`) | front, side, back |
| **Yusuf and six villagers** (invented, 31 Dec): Joan, Colin, Priya, Ted, Beth, Marcus, in winter coats and scarves | `story/auld_binface-people.txt` | any kit move |
| **Vladimir Putin and Kim Jong Un** (Auld Lang Syne, 31 Dec): traced, front and back; long overcoats, or the suit; Kim's red pin and shaved sides | `references/faces/putin/`, `references/faces/kim/`, `source/blocks_auld_moscow.py` | `flat: greatcoat R G B, double, pin` for anybody; no side views |
| **Volodymyr Zelensky and four Ukrainian officers** (Auld Lang Syne, 31 Dec): he is traced, in his black top with the small trident; the officers are invented, in today's pixel field uniform or a fleece, flag patch, rank tab | `references/faces/zelensky/`, `source/blocks_auld_kyiv.py` | `flat: trident`; `flat: pixel major` (`colonel`, `brigadier`, `general`), then `, fleece`; lines to copy: `story/auld_kyiv-people.txt` |
| **Elon Musk** in an open jacket, **Jensen Huang** in his leather jacket, **Musk's AI girlfriend** (a see-through blue hologram; `amused`, `laughing`, `polite`, `longing`) (Auld Lang Syne, 31 Dec); the men have a `loving` look | `references/faces/musk/`, `huang/`, `hologram/`, `source/blocks_auld_musk.py` | lines to copy: `story/auld_musk-people.txt` |
| **The dancer in red** (31 Dec): an invented Chinese woman of about 30, long black hair, a red shirt dress with small white flowers | `references/faces/dancer/`, `source/blocks_auld_musk.py` (`auld_dress`) | `head: house dancer`; example `story/auld_musk-people.txt` |
| **Power Crime Action's people, remade flat** (31 Dec): the little old lady and her sign, the senior officer in blue sunglasses, Jenkins, four officers in long yellow coats, the man behind the FREE PALESTINE board, seven protesters | `source/blocks_auld_protest.py` | `flat: auld_protest frock` (`senior`, `hivis`, `vest`, `armour`, `steward`); a keffiyeh: `scarf 238 236 226`; lines to copy: `story/auld_protest-people.txt`. Her sign must be checked: `source/auld_protest_sign.py` |

## What people do
| what | file | notes |
|---|---|---|
| **Sitting** (chair, bench, desk, car), standing, rising; arms folded, on hips, clasped, behind, thinking, facepalm, shrug, shock, wave; hands at chin, cheek, mouth, ear, eyes, lap, desk, wheel, keys, trouser pocket; a pointing finger, straight at us (`accuse`) or at a thing (`point`) | `source/blocks_poses.py`, `source/blocks_seats.py` | side on and facing us, any build |
| **Playing with a toy in the air** (28 Dec): `aeroplane` (one toy in slow swoops, as you bring a spoon to a baby, a dive on a word) and `toys big` (two toys chasing in loops, bouncing, a crash on a word, a held grin); both hands always up in sight | `source/toys.py`, `source/film_plan.py` (`plays:`) | `H plays: aeroplane \| dive from "WORD"`; standing, facing us; see `animations/first-strike-hegseth-practice.mp4` |
| **Playing with toys sat down** (2 Jan): on a desk's corner, legs hanging, a missile in one fist and an F-16 sweeping round it in the other, eyes on the plane and his head a beat behind, even while he talks; `toys held`: both toys held still while he looks at somebody | `source/toys.py` (`toys sat`), `source/film_plan.py` | `H sits: 0.81` and `H plays: toys sat`; with `blocks_hold.turns` he is turned a little in; see `notes/this-again-pics/oval-practice.mp4` |
| **A lap, from every angle** (2 Jan; made again from 19 photos; Sam, of This Again's scene one: "That looks so, so much better"): anybody sat down has one by himself, with nothing written in the plan. Facing us, turned in a little or fully, side on and from behind; trouser legs in one piece with a sock showing, a skirt or dress over both knees, a long coat or robe falling beside them; a buttoned suit sits down with him (creased at the waist, lying on his thighs, open in a V from its button, pockets and pattern with it). Sitting down and getting up keep the feet still. | `source/blocks_sat.py` (MAP at its top), `notes/lap-kit.md` (measurements, photos) | `A sits: 0.46`, and if the joke needs it `, legs crossed` / `, ankles crossed` / `, knees together` / `, knees apart`; `A faces left, turned in`; `A stands from TIME`. Test rig: `python3 notes/lap-kit-pics/rig.py OUT.jpg` |
| **Every other way of sitting** (2 Jan; on branch claude/dreamy-turing-samdxf until Sam passes its sheet, notes/lap-kit-pics/gaps-sheet.jpg): a sofa (two people share one), armchair, office chair, bar stool, throne, from every side; hands on their arms; leaning back; an ankle on the other knee; on the floor; a book, paper, clipboard, phone, mug or cat on the lap; a child on a lap; a suit worn unbuttoned, stood or sat | `source/seated.py` (every word, MAP at its top), `source/blocks_seats.py`, `source/blocks_laps.py`, `source/blocks_open.py`, `notes/lap-kit.md` | `A sits: in an armchair, leaning back`, `A arms: armrests`, `A lap: book from TIME`, `B sits: on A's lap`, `sits: on the floor, cross-legged`; people file: `outfit: suit ..., unbuttoned`. Proof: story/sitting-proof-plan.txt |
| **Slumped in a chair; a shrug** (2 Jan): `sits: 0.46, slumped`; `shrugs: at TIME` or `slight at TIME`, stood or sat, a hand on a desk stays there | `source/film_plan.py`, `source/blocks_people.py` (`shrug`) | front view; Trump behind his desk in This Again |
| Standing as people do: shoulders with a real corner, a chest between the arms, arms that hang, no mirror image; a slim pointing hand (at us, or at a thing) | `source/blocks_flat.py`, `source/blocks_poses.py` | every person, by itself; Sam's Y 25 Dec; measured references: `references/shoulders/README.md` |
| **Held things:** mug, pint, phone, paper, book, clipboard, microphone, pen, briefcase | `source/blocks_flat.py` | the plan's `holds:` |
| **Rare cards and their binder** (26 Dec): five monsters of our own, bare or in a grading case, held, lying or standing; a red leather binder, shut or open | `source/cards.py`, `source/places_library.py` | `holds: R slab cindermoth shown`, `holds: both binder open`; pieces `rare card`, `card binder` |
| **Five Pokemon cards for the King's film** (27 Dec): Charizard, Blastoise, Pikachu, Kangaskhan, and the shiny Arceus he wants and has not got (never in his case or binder), in our own poses and card design, bare or in a grading case, held, lying or standing | `source/cards_poke.py`, `source/cards.py` | `holds: R slab charizard shown`; piece `rare card: ... card pikachu, cased 1, lies stands` |
| **The King's 18 cards in his binder** (27 Dec): Sam's own finished cards, nine to a page, no Arceus | `source/cards.py` HIS18, `source/places_library.py` | `card binder: at X Z, depth D, faces us, first 0` (lying open); a binder held in the hands still has the old mix |
| **Walks and other recorded moves,** feet planted | `source/blocks_moves.py`, `source/blocks_mocap.py` | the plan's `walks:`, `runs:` |
| **Off their feet and on the move,** seen from the side: run, stumble, lean, kneel, crouch, squat, all fours, sit on the floor, lie on back or front, on the elbows, get up, climb a wall or ladder, pick up, carry light or heavy | `source/blocks_acts.py` | the plan's `does:` |
| **Topples sideways off a chair,** chair and all, seen from the front, by weight (1.4 s from first lean to floor; he stays down till the cut) | `source/blocks_topple.py` | the plan's `topples: left from TIME`; facing us and sat on a chair only |
| **Types:** fingers jabbing in step with the words he is saying; the back leaning over the desk; hand to the chest; eyes crossed; one person's hand taken in another's | `source/film_plan.py`, `source/blocks_poses.py`, `source/blocks_face.py` | the plan's `types:`, `leans:`, `arms: R chest`, `looks: crossed`, `hand R: in NAME's L` |
| **Falls** seen from the side, worked out by weight, a thud on the landing, then dead still: `slip`, `rug_pull`, `face_plant`, `fall_back`, `trip`, `shoved` (from in front), `shoved_on` (from behind), `faint`, `off_chair`, `down_steps`; words after it: `bounce`, `gets up`, `loses glasses`, `drops mug`, `quiet` | `source/blocks_falls.py` | the plan's `does: trip, gets up from TIME`; any build; see them: animations/falls-v3.mp4 |
| **A rope pull**, worked out by weight: heels dug in, heaving, dragged, staggering back when it gives, rope running out through the hands; a rope that is straight when tight, hangs when slack, can be cut; each face acts (`mood`), a hand can be held out off the rope (`offer`) | `source/blocks_haul.py`; plan: `A does: haul` or `haul, gives way` | side on; `haul(who, knot, x)` when the other end is on something that moves; passed by Sam, 25 Dec ("Perfect") |
| **Fights** seen from the side: jab, swing, body blow, uppercut, block, duck, kick, shove, reel back, down on a knee | `source/blocks_bouts.py` | not yet: weapons, wrestling (falling flat: Falls, above) |
| **Dances** facing us: step and clap, disco, dad, arms up, jumping, hips, twirl; slow dance and conga side on | `source/blocks_dance.py` | on the beat |
| **Feelings and gestures by name** | `source/actingset.py` | `guides/acting-set.md` |
| **Talking:** flat cut-out mouths swapped by the sound of each word and held, front, side and in a balaclava; shouts, gasps and laughs the same; brows, lids and a head dip on the words that matter | `source/blocks_speech.py`; drawn by `blocks_face.Draw.fitted`, `blocks_side._cutout` | by itself (Sam's pick, 25 Dec); a new name's sounds: `blocks_speech.py learn` |
| Shoving through a queue; children pulled clear | `source/blocks_queue.py` | Patriot Christmas, practice |
| A leap onto a seated person's lap, and sitting across it | `source/blocks_lap.py` | Patriot Christmas, practice |
| A cloth thing held up in two hands, let fall open, turned (a balaclava) | `source/blocks_fabric.py` | |
| **A move the plan has no words for,** worked out in metres before drawing | `source/moveplan.py` | rule 102; its MAP |
| Are a group's movements their own? | `source/unison.py` | names two in step |
| **Finger guns** at the one beside him (31 Dec): both hands, a finger out and the thumb up, kicked up for a shot; from the front, 1 m apart | `source/blocks_auld_blessed.py` | `arms: gunsright`, `firedright by T fast` (or `gunsleft`, `firedleft`); example `story/auld_blessed-plan.txt` |
| **Two people arm in arm** (31 Dec), standing, facing us, swaying: one arm through the other's elbow, the hand on the forearm | `source/blocks_auld_blessed.py` (`extra`) | `arms: L through` and `arms: R linked`, .52 m apart; the film's `extra(t)` must call it |
| **A crowd with arms round shoulders, sat and standing, swaying; people dropping in from above; a lunge into a hug** (31 Dec) | `source/blocks_auld_boats.py` (`round_shoulders`, `sat_sway`, `leaps`, `lunges`, `rock`) | example `source/auld_boats.py`; the one whose arm it is stands .1 to .2 m further from us; side on, a hugging hand keeps to 1.3 m up or higher, or .46 m out |
| **Laughing** (31 Dec; sized to the shot 1 Jan): shoulders shake in bursts, head goes back, no two in step; with his whole body in the picture he rocks and dips too | `source/blocks_people.py` (`laugh`) | plan words: `A laughs: from TIME by TIME`, with `face: joyful big`; bigger by itself under 700 dots a metre |
| **People holding each other** (1 Jan, for every film): a hug chest to chest, side on, with pats; an arm round somebody, seen going behind him and its hand coming up on his far shoulder; a pat on the near shoulder. Every arm is one piece from shoulder to hand | `source/blocks_hold.py` (`hug`, `behind`, `over`, `far_hand`) | examples `source/auld_boats.py`, `weary` in `source/blocks_auld_kyiv.py`; in a hug stand .15 to .2 m apart, the one whose face matters nearer to us with `turns: in` |
| **Forehead to forehead** (1 Jan, passed by Sam): faces come round to each other, bow and tip together, lids down over smiling eyes | `source/blocks_fond.py` (`fond`) | its top says what real photos showed and what strangers called each version |
| **Eye to eye** (passed by Sam, 2 Jan): two people look exactly into each other's eyes, heads drawn side on; whatever their heights, and it follows them if they move | `source/blocks_fond.py` (`eye_to_eye`) | says aloud when they stand at different depths, too far or too near; the practice: `story/eye_to_eye-*.txt`, `notes/learn/fond/eyes_scene.py` |
| **Turning to somebody** (1 Jan): eyes (the plan's `looks`), then head, then shoulders, any share of the way | `source/blocks_hold.py` (`turns`) | examples `source/auld_trump.py`, `source/auld_moscow.py`; + is to the right of the picture |
| **A raised arm kept clear of a nearer head** (1 Jan): worked out once a shot; that arm stays down, the other still waves | `source/blocks_hold.py` (`clear_of_heads`) | example `source/auld_boats.py`; it says aloud whose arm it kept down |
| **Doubled over with laughter** (1 Jan): facing us, as in the posted Auld Lang Syne: Sam's choice over a bend seen from the side | `source/blocks_bend.py` (`doubled`) | example `source/auld_blessed.py`; side on only if the shot has the person side on already, never with a beard |
| **A leap towards us** (1 Jan): crouch, stretch, tuck, land; leading leg or both knees | `source/blocks_leap.py` (`leaps`) | example `source/auld_boats.py` |
| **The grey test man** (1 Jan, Sam's ask): any move of a film in a blank space, as a plain grey man and as the character | `source/greyman.py`, and `source/before_after.py --grey` for the video | it shows faults clothes and a busy set hide (on its first day: a hug that was a kiss) |
| **Before and after, side by side** (1 Jan) | `source/before_after.py` | whole picture and close up, the same moments in step, the film's sound |
| **Champagne glasses that clink** (31 Dec): two people side by side, a flute each, the rims touch on a word | `source/blocks_auld_moscow.py` (`holds: R champagne`) | .81 m apart, `hand R: to -.335 1.41 by "cup"`; `FROM_PLAN.elbows` as in `source/auld_moscow.py` |
| **Champagne glasses that clink** (31 Dec): two people side by side, a flute each, the rims touch on a word | `source/blocks_auld_moscow.py` (`holds: R champagne`) | .90 m apart, `hand R: to -.29 1.33 by 6.8 \| to -.374 1.42 from 7.1 by "cup"` (nearer, the elbows cross); `FROM_PLAN.elbows` as in `source/auld_moscow.py` |
| **An arm round somebody** (31 Dec), standing, from the front or from behind: his arm behind her, his hand on her far arm, both swaying | `source/blocks_auld_musk.py` (`round_her`) | `huang hand R: on dancer`, she .15 m nearer to us; the film's `extra(t)` must call it. Written for Jensen's right arm only (`holder`) |
| **A line of people, arms round each other's shoulders** (31 Dec), facing us, swaying: every arm behind every body, hands on the far shoulders | `source/blocks_auld_kyiv.py` (`round_shoulders`) | `A hand L: on B`, `B hand R: on A` all along the line, about .43 m apart; the film's file needs its two lines (`source/auld_kyiv.py`); its checks run from that file, not `film_plan.py faults` |
| **A protest crowd behind the singers** (31 Dec), 83 people from the front: rows on folding chairs, boards, a wall of big flags, all singing and swaying to the song | `source/blocks_auld_protest.py` (`crowd`) | the film's `extra(t)`, as in `source/auld_protest.py`; drawn once a view, then quick |
| **A crowd running for shelter; two men beat a third to the ground** (2 Jan): 21 runners, each at their own speed and lane, down a ramp behind a wall; a run that goes straight into a punch, a belly blow, a kick in the back from bent over into a weighted fall, kicks that shove him where he lies | `source/blocks_dubai.py` (`RUN`, `fight`, `items`) | notes/this-again-dubai-job.md |

## Creatures and machines
| what | file | notes |
|---|---|---|
| **Andrew the Hutt** (flat, faces us only): Prince Andrew's traced head on a great slug body; breathes, sways, sings by his plan line, eats pizza, drools, spits bits, belches | `source/blocks_auld_hutt.py` (`creature`, `extra`) | alone: `python3 source/blocks_auld_hutt.py OUT.png T`; in a film: `source/auld_hutt.py` (its `extra`) with a piece `hutt platform` in the place |
| Wolves: stand, walk, run, leap, land, feed, sit, paw, lunge, skid; hard hat, hi-vis, blood, dust | `source/wolf.py` | `sheet OUT.png`; side and front, no three-quarter |
| A leap, pounce or attack, and the victim's fall | `source/pounce.py`, `source/attack.py` | wolves and people; other animals: learn first |
| Humpback whale from any view, five patterns; climbs, dives, blows | `source/whale.py` | `reel OUT.mp4 --small` |
| Horse, pony, donkey with a rider: walk, trot, canter, gallop | `source/mounts.py` | side on, an old plain drawing; the look Sam passed: `notes/learn/horse-gallop` |
| A black and white cat, life size: runs, brakes, stands, turns its head to us, is alarmed; front on; dead, hung by the scruff and swinging by weight (Xs, tongue) | `source/cat.py` | flat, traced from photos; planted paws cannot slide; `arrive`, `stand`, `front`, `dead`; no view from behind; not yet passed by Sam (29 Dec) |
| Flies round a point; a comic-book burst with BLAM! in our own hand-cut letters, bursting out, shaking and going | `source/karen_bits.py` `flies`, `burst` | flat; seen in Keyboard Karen |
| Keyboard Karen's sounds: flies round a dead thing, a big car coming up and driving off, one comic thud | `source/karen_sound.py` (`flies`, `car`, `thud`; `bed(F)` lays them under a film) | hear it: `animations/keyboard-karen-vertical.mp4`, 14 s on |
| **War reporter's clothes:** ballistic vest and helmet with PRESS on them, over a collared shirt (`flat: press R G B`); **sunglasses pushed up on the head** and a plain polo (`flat: polo ..., plain, shades, belt R G B`: a buckled leather belt, any polo, not side on); a bun on the crown (`hair: knot`); an older face (`face: ... aged 1 or 2`) | `source/blocks_uniforms.py`, `source/blocks_folk.py` | words in a people file |
| **Both hands thrown up at either side**, fists level with the chin: "for heaven's sake!" (`arms: upheld`) | `source/blocks_poses.py` | standing or side on; a thing in one fist swings with it (`karen_bits._dead`) |
| **An arm held straight out with something hanging from the fist** (`arms: R dangle`) | `source/blocks_poses.py` | what hangs is laid on by the film |
| Arceus, 3.2 m, white and gold: stands, stamps, strains, rears, floats, lands, looks back over its shoulder, opens its mouth; rope loops for neck and wheel | `source/arceus.py` | side on, flat, traced from Sam's picture; planted hooves cannot slide; passed by Sam, 25 Dec ("Perfect") |
| Cars in 3D: a 1970s muscle car and a police saloon, whole or crashed, people seen through the glass, lights | `source/gta_cars.py` | a new car is a new `SPECS` entry |
| Rollercoaster ride front on, riders and camera on springs | `source/coaster.py`, `source/coaster_practice.py` | `notes/learn/coaster/coaster-practice.mp4` |
| A small boat carried on eight men's legs | `source/walking_boat.py` | `clip OUT.mp4` |
| A tower of people on each other's shoulders | `source/shoulder_tower.py` | old solid people |

## Props and effects
| what | file | notes |
|---|---|---|
| **A new prop, from its own photo,** drawn alone from every camera beside it | `source/propsheet.py`, `references/props.txt` | refuses a new kind with no photo; real sizes: `source/sizes.py` |
| **Trump's hand-made Nobel medal** (31 Dec): a 27 cm cardboard disc, gold paint that misses the edge, taped red ribbon, NOBEL PEACE PRIZE in felt-tip; held out, swung in time with the song, caught and shown | `source/blocks_trump.py` (`medal`, `swing`) | `trump plays: medal \| still from TIME`; anybody facing us and standing can do it; a move of one person's own is added to `toys.OWN` |
| **Toy missile, toy drone and toy F-16** (28 Dec), 17 cm long, 20 cm across, 29 cm long, held in a fist, no brand (`holds: L toyjet`) | `source/toys.py` | `holds: R toymissile`, `holds: L toydrone`; from the side only, never pointing at us |
| **Everything a film draws, put in its list by itself,** its own drawings too | `source/proprows.py` | runs with any film made from its words; `CANNOT TELL`: say what the thing is in its row; `python3 source/proprows.py FILM` only looks |
| **Clothes beside a real photo** | `source/garmentcheck.py`, `references/garments/` | rule 104 |
| **A swarm:** missiles or anything handed in (a drone), one to hundreds, from left, right, high and past the camera, each to its own target with its own trail (28 Dec) | `source/swarm.py` | function of time; `.arrivals` says when and where each lands |
| **Blasts, fire that stays, smoke, rolling dust, thrown chunks, splashes, firelight on water** in the rough paper look (28 Dec; use these, not the older row below, in new films) | `source/blast.py` | `python3 source/blast.py OUT.jpg` |
| **The Cuban drone,** any side, one or hundreds (400 in 0.11 s), and in bits on a trestle bench (28 Dec) | `source/drone.py` | `python3 source/drone.py OUT.jpg` |
| **Havana's naval yard at night across black water,** and its end: huts, hill and palms, jib crane, drone shed, patrol ships, launch, quay, an empty Havana school bus; each whole, hit, burning, gone; the water takes the fire's colour (28 Dec) | `source/places_havana.py` | `strike(t0)`, `extra(t)`; `python3 source/places_havana.py OUT.jpg` |
| **A desert air base under a drone swarm,** just after sunrise: warehouse hit through its roof and burning, parked jets, tower, runway, turning red alarm lamps, a Patriot launcher firing, a tracer gun with its streams, 21 running crew (2 Jan) | `source/places_airbase.py` | one line of a place draws it all; `python3 source/places_airbase.py OUT.jpg 6.9`; still camera only |
| **The Centurion C-RAM tracer gun** (land Phalanx) on its trailer, measured from photos: turns, tilts, barrels spin, flash (2 Jan) | `source/places_cram.py` (`gun`) | aims up to the left only; no maker's mark |
| **The Shahed-136 drone,** any side, one or hundreds (2 Jan) | `source/drone.py` (`kind='shahed'`) | grey, or `coat='dark'`; no badge |
| **Crew in desert armour and helmets running under attack:** run, dive, stumble and run on (2 Jan) | `source/blocks_airbase.py` | no words or badges; drawn small so far, not tried close up |
| **Fire and dust spat out of a door towards us** (2 Jan) | `source/places_airbase.py` (`Vomit`) | joins blast.py's things in one scene |
| **A tower that is hit, breaks, falls by its own weight and leaves a burning stump;** or a low building flung apart; four styles of building (28 Dec) | `source/towers.py` | `python3 source/towers.py OUT.jpg`; does not know its neighbours: leave the falling side free |
| **Miami:** the skyline across shimmering water (still), and the city from the air sliding right (towers, streets, pools, palms, yachts, bay), whole or destroyed tower by tower and street by street on a timetable (28 Dec) | `source/places_miami.py`, `source/miami_hit.py` | places word `miami`; how: notes/archive/first-strike-miami-job.md "For the film" |
| **Flat moving traffic on a road:** cars, yellow taxis, buses, vans, pick-ups that drive in lanes, keep their distance and brake with red lights, seen from a roof or the kerb; nobody seen inside (2 Jan) | `source/traffic.py` | `Traffic(seed, road, lanes, secs, brake)`; `python3 source/traffic.py OUT.jpg` |
| **Central Tehran in the morning from a roof,** a wide avenue of traffic, flat roofs, towers, the snowy Alborz, and air strikes on a timetable with smoke that stays (2 Jan) | `source/places_tehran.py` | places word `tehran`; how: notes/this-again-iran-job.md "For the film" |
| **What stands on a Middle Eastern flat roof:** louvred coolers on legs with a curved duct, water tanks, stair huts, satellite dishes, flue pipes, tin cowls, fan units, washing lines, aerials, railings (2 Jan) | `source/places_tehran.py` `class Roof` | drawn on a building's own roof by `Box.top` |
| **A flat desert at first light and a huge bomb:** scrub, stones, a flash, a white two-lobed mushroom cloud, hard-edged light running over the ground, then dust (2 Jan) | `source/places_desert.py` | places word `moab desert`; how: notes/this-again-iran-job.md "For the film" |
| Fire, smoke, steam, dust, splashes, flying pieces, a torn hole | `source/fxsprites.py` | flat, lumpy, never stars |
| One soft light from anything that glows | `source/kit.py` (`glow`) | |
| Flat magic: night opening out as a hard-edged circle, a gold star with curling arms, a ring of light on the ground, a black hole that opens and snaps shut; anyone or anything drawn into it whole, turning and shrinking; loose stones lifted in | `source/cosmic.py` | passed by Sam, 25 Dec ("Perfect") |
| Axe swing, and a pour, match and fire on a desk (Sam's yes, 17 Dec) | `notes/learn/vetoed-props/vetoed_axe.py`, `notes/learn/vetoed-props/pourmatch.py` | the flames: `source/fxsprites.py`. FAILED, never reuse: `notes/learn/vetoed-props/vetoed_practice.py` |
| Things held in 3D: the hands and holds | `source/held3d.py` | old solid people; the weapons themselves are in the history, below |
| **Fireworks** over any place (31 Dec): rockets climb, burst, droop, thin away; flat, no glow | `source/fireworks.py` | one line in a places file; how at the top of the file; `bangs()` gives the times for sound |
| **A camera that travels** through a place from one view to the next (31 Dec): things near it go by | `source/film_plan.py` (`camera travels:`) | example: `story/auld_binface-plan.txt` |
| **A drone show that spells words** (31 Dec): 200-odd lights swarm, then a word is whole on each beat, then gold sweeps across | `source/places_auld_musk.py` (`drone show`; the words in `_show`, letters in `STROKES`) | in a places file: `drone show: ... one 1.38, two 2.10, three 2.82, gold 3.50` (seconds of the film) |

## Sound and words
| what | file | notes |
|---|---|---|
| **Made sounds, timed from a plan:** key clicks in step with words, can clink, chair crash, can rolling and dropping, boat engine and idle, wave slap, spray, gull, heart monitor beep, trolley rattle and wheels, swing doors, steps in and away, far chatter, a choke, a gurgle | `source/patriots_2_new_sound.py` | each is a function to copy; run it again whenever the plan's times move |
| Sam's recordings: checked, cleaned, softened; the moment each word is said | `source/voices.py`, `source/takes.py`, `source/audiokit.py`, `source/words.py` | `python3 source/words.py hear TAKE.m4a` |
| **Every sound effect we have used** (111, by plain name and number): find, add, play them all on Sam's phone | `source/sounds.py`, `sounds/list.tsv`, `sounds/store/` | in a plan: `sound: glass smash \| at TIME` |
| Subtitles, swears, Hook Text, one loudness, the finishing step | `source/subtitles.py`, `source/swearcheck.py`, `source/hook_text.py`, `source/loudness.py`, `source/finish.py` | |
| The sign-off and its follow lines, only when asked | `source/signoff.py`, `source/follow_line.py` | |
| A mouth with no face opens with the voice | `source/mouths.py` (`loudness_open`) | the Sorting Hat |
| Sound joins and video joins | `source/join.py`, `source/splice.py` | |

## Planning, drawing and looking
| what | file | notes |
|---|---|---|
| **How true a body is beside measured real people:** every size, the joins, four views, any build or film person | `notes/learn/body-kit/bodyaudit.py`, `references/anatomy/` | half a minute for all 23; standing only; what it found: `notes/body-audit-job.md` |
| The list of what we have, can adapt, must build | `source/kitlist.py` | |
| The shot board and roughs; numbered framings | `source/rough.py`, `source/staging.py` | rule 11 |
| A photo beside our drawing; a real place beside its photos | `source/compare.py`, `source/benchmark.py` | |
| **Reference photos of anything but a named person or place** (1 Jan): 167,000 described photos, searched in the project in a second, so no website can refuse | `source/photofind.py` | FIRST choice; sheet and credits made for you |
| Is every photo of this person really them? | `source/whophotos.py` | |
| One note's frame, small then full size at every meeting point | `source/look.py` | |
| Every frame of a clip looked at, only what changed | `source/seeing.py` | on Sam's yes |
| Clipping: the nearest thing shows; what goes through what | `source/cover.py`, `source/world.py`, `source/flatsolid.py`, `source/clipstamp.py` | by itself in every render |
| Does each shot say what the plan says (eyes, feelings, what is held, lettering, a face that fits its words)? | `source/stranger.py` | runs its cards by itself after an animatic |
| **Each of Sam's notes, the version he watched beside the new one,** as a video for him and a picture for the chat; says where nothing changed and what else did | `source/beside.py` | by itself after a clip or a finished animatic |
| A fix proved before and after; a fresh pair of eyes; does a stranger name this head? | `source/fixcheck.py`, `source/critique.py`, `source/nametest.py` | |
| **The rough paper look** (Sam, 26 Dec; since 28 Dec its ripple is gentle and only on people and other characters, settings and props are straight, and one fine even outline comes from `source/houseline.py`: guides/satire.md "The look"): snipped edges on people, pencilled hair, calmer eyes, duller colours, longer shadows, more grain; it moves with each person and part, and with the set when the camera moves; small signs stay readable | `source/rustic.py` | by itself in every new film; films drawn before 28 Dec keep their own look (`KEPT` in `source/rustic.py`). A new thing that moves: a creature goes through `rustic.thing`, a prop needs nothing |
| The paper look on any picture for Sam; anything drawn solid, named | `source/house_look.py`, `source/flat2d.py` | by themselves |
| Shadows that never blink: each follows its shape through the drawings round it; a talking mouth casts none (Sam, 30 Dec) | `source/steadyshadow.py` | by itself in every render, which prints `SHADOWS:`, how much still jumps and where |
| Do shadows on people blink? (by hand, when house_look.py changes) | `source/shadowtest.py` | a bench on every traced head: `python3 source/shadowtest.py`, `--all` |
| Quick animatics, drawings kept between chats, finished films kept | `source/quickrender.py`, `source/framestore.py`, `source/freeze.py` | by themselves |
| Finding code; what a chat cost; the weekly meter; the handover | `source/page.py`, `source/ledger.py`, `source/meter.py`, `source/rounds.py`, `source/handover.py` | |
| The proposal route; the dearest things a film paid for | `source/propose.py`, `source/dearest.py` | when Sam asks |

## The old solid people (films made with them before 23 Dec; for a new film only on Sam's yes to 3D)
| what | file |
|---|---|
| the OLD solid people: People from a description, crowds, moods, hats, work clothes, heroes, winter and Santa clothes, children | `source/people.py`, `source/people_parts.py`, `source/people_turned.py`, `source/people_famous.py`, `source/people_hats.py`, `source/people_work.py`, `source/people_heroes.py`, `source/people_christmas.py`, `source/people_child.py`, `source/people_walliams.py`, `source/people_before.py` |
| the OLD solid people: Bodies from any angle, walks, sitting, lying, the solid seated body, stages | `source/views.py`, `source/moves.py`, `source/sitting.py`, `source/lying.py`, `source/solid_seat.py`, `source/stage.py`, `source/stepup.py`, `source/body.py` |
| Someone lying seen from above or curled up: still the only way we have | `source/lying.py` |
| the OLD solid people: Famous heads from measured photos, turned, tipped, aged, bearded | `source/facepick.py`, `source/facehouse.py`, `source/facehouse_b.py`, `source/facehouse_d.py`, `source/turnhead.py`, `source/agelines.py`, `source/beardkit.py`, `source/likeness.py`, `source/faces.py`, `source/eyekit.py` |
| the OLD solid people: Solid haircuts, bobs, tied hair | `source/hair3d.py`, `source/bob3d.py`, `source/hairfit.py`, `source/hairpractice.py` |
| the OLD solid people: Cloaks and capes that hang with weight, gowns, collars, Santa's hat, one hat size, disguises (life jacket, blanket, veil) | `source/cloth.py`, `source/cloth_practice.py`, `source/gown.py`, `source/collars.py`, `source/santa_hat.py`, `source/hat_size.py`, `source/disguise.py` |
| the OLD solid people: One person's hand on another; held 3D things; poses kept as a gallery | `source/touching.py`, `source/held3d.py`, `source/posegallery.py` (picture `guides/pose-gallery.jpg`) |
| the OLD solid people: Moves written as lines | `source/acting.py`, `source/perform.py`, `source/filmkit.py` |
| the OLD solid people: Cast sheets, tests of a head moving | `source/castsheet.py`, `source/headtest.py`, `source/sheet.py`, `source/handcheck.py` |
| the OLD solid people: Everyone breathes and blinks; 3D sets' places read for clipping | `source/alive.py`, `source/placed.py` |
| the OLD solid people: Burnham | `source/burnham.py` |

## Things in finished films (for reference: draw them new, flat, in the kit)
Their code left the project on 24 Dec; its history keeps it: `git fetch -q --depth 1 origin aced89d84addd95bcaa37dcdb91668bd2175232a && git show aced89d8:store/source/NAME.py`. A finished film is drawn again only from its saved copy
(`python3 source/freeze.py recut NAME`).

Gone later the same day, once The Patriot Christmas Special was posted, and seen with `git show af5bd6b43:source/NAME.py`: `patriot_christmas` and its seven parts, `patriots5_cast` (The Patriot), `patriots5_tower`, `patriots3_cast` (machine gun, poppy, helmets), `prepper_cast` (crossbow, pistol, machete, minigun), `mossad`, `mossad_audio`, `peepee`, `burnham_film`, `landmarks`; and the horror trailer's `props` (chopping board, ham, cleaver), `materials`, `sdf3d`.

| what | NAME (history only) |
|---|---|
| London house | `prepper_set` |
| Trafalgar Square, custody corridor, police van | `power_crime_set` |
| Casino parlour | `poker_mon_room` |
| The Traitors' round table | `traitors` |
| TV news studio | `newsdesk_set` |
| Oval Office | `midterminal_set` |
| The Oval Office redressed as Islamic-communist | `islamocommunism_office` |
| White House front | `islamocommunism_set` |
| Grand study, cliff over a strait, gas station | `ad_vanced_notice_sets` |
| WW2 bunker, casemate, Normandy coast | `patriots3_bunker`, `patriots3_room`, `patriots3_coast` |
| Battlefield | `dumbsday_set` |
| Party headquarters office | `shocking` |
| Satan, Epstein, Trump | `midterminal_cast` |
| Trump, Putin, Zelensky, Claudia | `traitors_cast` |
| Vance and a heavy driver | `ad_vanced_notice_cast` |
| Reform's five | `shocking_cast` |
| Romesh Ranganathan, Bash Croft, Claudia | `patriots4_cast` |
| Old lady, Met officers | `power_crime_cast` |
| Poker players, Dragonite | `poker_mon_cast` |
| Newsreader | `newsdesk_cast` |
| Reporters from behind | `press_secretary` |
| A web page as a character | `dwp_screen` |
| A full dancer and dance moves | `dancer`, `dance_moves` |
| Centurion robot | `prepper_robot` |
| Oil tanker, pickup | `ad_vanced_notice_sets` |
| Doom and the Sentinels | `dumbsday_doom`, `dumbsday_sentinel` |
| Round chair, spotlight | `newsdesk_props` |
| Tins, bottles, speaker, bolts, glass, muzzle flash | `prepper_fx` |
| Hammer and shield | `dumbsday_props` |
| Stacks of cash | `huangderful_s4` |
| Axe, bottle, matches | `vetoed_props` |
| Grabbing off shelves into a bag | `coplifting_grab` |
| A busy worker behind a counter | `coplifting_work` |
| A car chase through a junction | `gta_rehearse` |
| Wolves on a building site | `brexit_is_done_action` |
| A door that slams, a ghost, floating | `midterminal_moves` |
| A whale breaking the surface | `flying_whales_fx` |
| Shell burst on a bunker, salute, thrown back | `patriots3_fx`, `patriots3_act` |
| Fire across a desk and rug; a pour's gurgle | `vetoed`, `vetoed_sound` |
| Court, prison, studio and gatehouse paintings | `blessed_sets` |
| A seated sigh and climbing onto a bunk | `patriots5_cell` |
| Office dancing, falls and heaps | `birthday`, `birthday2` |

## Built in
What the kit does by itself on every film (these were rules until 9 Dec) is tagged beside the code: `python3 source/builtin.py` prints the list. To change one, change its `# BUILT-IN` line.

## Passed the critique (filed by `critique.py record` on a clean pass: reuse as KNOWN)
| thing | what it is | film, round, pass, date | where it is drawn |
|---|---|---|---|
| Long hair past the shoulders | three solid cuts (straight, longer, wavy with a fringe) with a grown hairline; old solid people | House of Commons practice, 19 Dec 2026 | `source/hair3d.py`, `source/hairpractice.py` |
| Superhero costumes | front, turned and backs; old solid people (flat ones: "People") | Dumbsday, 18 Dec 2026 | `source/people_heroes.py` |
| Work clothes | a shop's polo and badge, a UK officer's hi-vis and duty belt, a black hoodie, a bag for life, a weathered face; old solid people | Coplifting, 7 Dec 2026 | `source/people_work.py` |
| Stacks of cash | bundles in piles of any size | Huang-derful, 5 Dec 2026 | `huangderful_s4` (history) |
| 1970s muscle car and police saloon | whole and crashed | Grand Theft Autism, 20 Nov 2026 | `source/gta_cars.py` |
| Wolves | every pose above | Open Wounds, 24 Nov 2026 | `source/wolf.py` |
| Axe, kerosene bottle, matchbox, match, a bill in the hand | flat, life size | Vetoed, 17 Dec 2026 | `vetoed_props` (history) |
