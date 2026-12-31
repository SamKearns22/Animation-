# Auld Lang Syne: who draws what (31 Dec; Sam: "Open multiple chats on extra to get this done as time is absolutely of the essence")

**READ `notes/auld-lang-syne-scenes.md` TOO: Sam's own scenes (31 Dec, 13:41), written after the briefs below. Where the two differ, the scenes page wins** (Farage is in a village at night, not a pub; Musk is outdoors at SpaceX, not in a computer hall; the gang land in the dinghy at sea, not on a beach).
**Who does what (settled 31 Dec, 13:46):** the chat "Auld Lang Syne New Year's version" (session_01GznaAUixTyra7wiC63qXbu) keeps the side chats (eight here; "blessed" is on Sam's other account: notes/auld-lang-syne-blessed.md): every "done" message goes to it, and it shows Sam the pictures. It asked for them and is waiting, so the line at the foot of your opening message that says not to message it does not apply here. The chat "Creative commons Auld Lang Syne backing tracks" (session_01GznaARa8ZUURXcUbHdNW2W) does the running order, the timing to the song and the joining, and asks Sam everything about the film.

**FRONT ON ONLY (Sam, 31 Dec, 14:00: "save on usage only draw front on images of characters unless required by the scene").** Every person is drawn from the front and nothing else, unless the scene itself shows another view. This replaces "front, side" everywhere below, and rule 38 for this film. What is already drawn stays; nothing is drawn again for this. The only other views the running order needs:
- moscow: both men's BACKS, for the shot from behind over the square; the clink is from the front. No side views.
- boats: sideways only for the few who land and hug; everybody else front on.
- binface: backs only for the villagers on the near side of the ring, small, from the crowd kit; Farage, Binface and the Middle Eastern man front on, heads turned a little for the looks.
- musk: backs only if the drone picture is taken from behind them; Musk's gaze is his head turned a little.
- blessed: front on; turned in only for the finger guns, if they don't read from the front.
- trump, kyiv, hutt, protest: front on only.

Read this page, then fill in your own (`notes/auld-lang-syne-PART.md`, made by you). The film: a New Year's satire. People from our earlier films sing Auld Lang Syne, each group in its own place, to the recording Sam chose (`music/auld-lang-syne-vocals.mp3`, 2:39). The scenes are Sam's, on the scenes page: **you build the people, their place and the poses the scene needs, not shots or jokes of your own.**

Sam's words, 31 Dec: "please build the following on our modern kits". Modern kits = the flat people (`source/blocks_*.py`), the places kit (`source/places*.py`) and a film made from its words (`source/film_plan.py`). Nothing from the old solid people.

| part | Sam's words | its files (nobody else edits them) |
|---|---|---|
| boats | "The Patriot's Gang and small boat people/small boat (Patriot 2 and 5)" | references/faces/tommo |
| trump | "Trump, Hesgeth and Fiery Ghost Epstein (MidTerminal and First Strike)" | references/faces/trump, epstein |
| protest | "Met Police and Palestine Protestors including sign old lady (Met protest film whose title I can't remember)" = Power Crime Action | - |
| hutt | "Prince Andrew as Jabba and enslaved Eastern European models" = Andrew the Hutt | references/faces/andrew |
| binface | "Nigel Farage and count binface" | - |
| musk | "Elon musk, Jensen Huang and Musk's AI Cortana girlfriend" = Halo No-No, Huang-derful | references/faces/musk, huang |
| moscow | "Putin and Kim Jon Un looking out over red square" | references/faces/putin, kim |
| kyiv | "Zelensky and Ukrainian Military senior staff in a command bunker" | references/faces/zelensky |
| blessed | "Russel brand and Jesus Christ hanging out in his prison cell (Blessed)" | references/faces/brand |
| main | the film: screenplay, plan, song, the shared linked-arms sway, joining it all, everything said to Sam | notes/auld-lang-syne.md, notes/auld-lang-syne-parts.md, source/auld_lang_syne.py, story/auld_lang_syne-*.txt; source/blocks_speech.py |

**Every part also owns** (PART is the word in the table): what `python3 source/film_plan.py new auld_PART` makes (source/auld_PART.py, story/auld_PART-{people,places,plan}.txt); its own drawing code in `source/blocks_auld_PART.py` (people, clothes, creatures) and `source/places_auld_PART.py` (its place); `notes/auld-lang-syne-PART.md`; its pictures in `notes/auld-lang-syne-pics/PART-*.jpg`. When a new garment or place word must be registered in a shared file, add the one line it needs and nothing else.

## True for every part
- **House style first:** `sed -n '/^## The look/,/^## /p' guides/satire.md` before anything. Flat 2D, one flat colour a shape, one thin even line, circle hands, deadpan. No 3D. **Copy how First Strike looks** (`animations/first-strike-vertical.mp4`), not the old film's finish: the old films say WHO they are and what they wear; First Strike says how we draw now.
- **Normal and logical, never a caricature of objects and people** (Sam, 28 Dec): understated, in proportion. Size things by the person's HEAD, as in First Strike: a hand is .16 to .20 of the head's height across, a tie .08 to .17. Look at your sheet beside a First Strike frame at the same size (`source/linetest.py`; it comes out by itself) BEFORE you call it done.
- **Look at the old film first:** stills of it (`animations/NAME.mp4`), its notes in notes/archive, its photos in references/. Keep what makes each person known at once; draw it new.
- **Real people:** the head is traced from 4 or more front or three-quarter photos, several sources, each checked to be that person: `notes/blocks-faces.md` "How to draw a new face". Photos already here are named in your brief: use them first, search only for the gap. A site that refuses: next source, never pose as a browser. One person at a time, right before the next.
- **Everybody can sing:** facing us, standing (sitting too where the brief says), mouth moving by itself (`blocks_speech.py`), arms free to be moved by the kit's own pose words. Later they may cross arms and link hands with a neighbour and sway: so arms are the kit's arms, never drawn into the body. The one creature (Andrew) says on his page what he can do.
- **Names in your people file are whole words** (trump, epstein, oldlady), because all nine files are joined later.
- **Places** are plain lines in metres in story/auld_PART-places.txt, with one wide camera that holds the whole group, and one from the waist up. The page is tall, 1080 x 1920: faces, action and captions stay inside x 60 to 900, y 310 to 1500, captions at about y 1300 to 1450. Leave floor for everybody to stand side by side.
- **No jokes, signs or lettering of your own** beyond the brief; neutral signs only.
- **Nobody is drawn in a sexual way,** and every invented adult reads plainly as an adult.
- **Two goes at a critique, no third.** Drawings are functions of time from a seed.
- **Order of work:** people first, place second (the place is the thing Sam may change). Push each finished person at once: another chat or a cut-off must lose nothing.
- **Sam hears from the main chat only.** Ask him nothing, send him nothing. Choose what is best and write the choice on your page. Truly stuck on your own drawing: tell the main chat.
- **Save as you go** to your own branch and the main line (`claude/create-claude-md-oe8z4g`): fetch and merge it first each time; nine chats are pushing, so a refused push means fetch, merge, push again. A clash in a shared file: keep both sides.
- **Done means:** (1) one picture of your whole group in its place, mid-song, 1080 x 1920, house look, `notes/auld-lang-syne-pics/PART-group.jpg`; (2) no separate sheet of the people is needed any more (Sam, 14:00: save on usage); (3) a "For the film" part on your page: the lines to copy, what it can and can't do, seconds a drawing; (4) a catalogue row for each new thing; (5) all pushed to the main line. Then send the main chat ONE short message (send_message, session_01GznaAUixTyra7wiC63qXbu: the main chat since 13:44, 31 Dec): done, or what is not done and why; the page; the picture. It is waiting for it. Then stop: open no further chat.
- **Speed:** a good flat drawing today beats a perfect one tomorrow. If the time is going, say what is unfinished; never call a fault fixed or hide one.
- **Cost:** aim under 2% of a week each. `ledger.py appcost auld-lang-syne COST_USD`, under the film.
- Branches the start lists (children-kit, Dumbsday V2, The Patriots 2) are other jobs: don't merge them.

## The briefs

### boats
**Have:** The Patriot (traced, flat), the twelve in the dinghy and the dinghy on a grey sea (`story/patriots-2-new-people.txt`, `-places.txt`, `source/places_sea.py`), Danny's photos (references/faces/tommo). **Build:** 1. The Patriot's gang from Patriots 5: his seven men, black protest gear, balaclavas and helmets, life jackets on or off, each a different build so no two match; flat balaclavas as The Patriot's. 2. Danny Tommo, their boss, traced: short dark hair, trimmed beard; in his outdoor clothes. 3. The place: a shingle beach at dusk, the same grey sea behind, the dinghy pulled up at the water's edge, room for the gang on one side and the boat people on the other. Keep the dinghy at sea working too. The boat people are never the joke: ordinary, tired, dignified people.

### trump
**Have:** Pete Hegseth, all of him (`references/faces/hegseth`, `source/blocks_hegseth.py`; as in `story/first_strike-people.txt`; his toys stay in First Strike). Photos: references/midterminal (trump-1 to -6, epstein-1 to -3, oval-1 to -5). **Build:** 1. Donald Trump, traced: navy suit, white shirt, long red tie, flag pin. 2. Jeffrey Epstein's ghost as in MidTerminal: scorched brown, half see-through short-sleeved polo and body, grey hair, standing in a fire that burns round his legs with small flames on him; flat, hard-edged flames that move (`source/fxsprites.py`, `source/blast.py`), see-through done as one flat tint, no glow. Also his skeleton for a moment, as in the film, only if quick. 3. The Oval Office in the places kit: gold curtains, three windows, desk, flags, the blue carpet. Nothing about him but the ghost: no files, no victims.

### protest
**Have:** crowds (`source/blocks_crowd.py`), working clothes (`source/blocks_uniforms.py`), photos in references/power-crime-action. Notes: notes/archive/power-crime-action.md. **Build:** 1. The little old lady: white curls, glasses, pink frock with black trim, white tights, holding her placard. **Her sign reads I OPPOSE / GENOCIDE / I SUPPORT and the lower part is always hidden behind something: the last two words are never lettered, not one letter (Sam's own joke in the film, and his rule).** 2. The senior Met officer: white shirt, black tie, chequered peaked cap, blue sunglasses, stubble. 3. Three or four Met officers in hi-vis with the chequered band, caps, different people; one woman. 4. Protesters, mostly elderly and middle aged, autumn coats, some sitting, with Palestinian flags and one FREE PALESTINE board; no two alike. 5. Trafalgar Square: the National Gallery front, the column's foot, a lion, the crowd behind.

### hutt
**Have:** the finished film `animations/andrew-hutt-vertical.mp4` (story/archive.md "Andrew the Hutt"). **Build:** 1. Prince Andrew as a great slug-bodied creature on his velvet platform: his own traced face (grey-white hair, jowls) on a huge sand-coloured body with a small shirt collar and black tie, a slice of pizza, a wide slow mouth. It sings: the mouth opens with the voice; the body breathes and sways. Our own creature design; don't copy the film studio's drawing of theirs. 2. The five models: invented Eastern European women, every one plainly an adult (late twenties to thirties), different faces, hair, heights and builds, in the film's floor-length, high-necked gold gowns with a red trim. Chains run from him to a plain cuff on the wrist. Their faces are bored, fed up, unimpressed: he is the joke, never they. No bare skin beyond face, arms and hands; ordinary standing poses. 3. The palace room: green patterned walls, red curtains, gold frame with the palace painting, red carpet, platform.

### binface
**Have:** Nigel Farage, traced (`references/faces/farage`). **Build:** 1. Farage's clothes: his covert coat with the velvet collar, or a tweed jacket, checked shirt and tie; a pint in his hand. 2. Count Binface, the comedy election candidate: from 4 or more real photos (his present costume): the tall silver bin worn over his head with its lid, the eye slot, the cape, the grey suit and gloves; our own pose. His head never shows a mouth: singing is a small nod and bob in time, arms free. 3. The place, my choice as Sam named none: the bar of an old English pub, brass pumps, bottles, dark wood, warm light, plain tinsel; no brand names. Leave the place till last.

### musk
**Have:** photos of Musk (references/halo-no-no, references/roadster/06) and of Huang (references/faces/huang; still owed: his hair against his photos, notes/next-jobs.md "Small and owed"). **Build:** 1. Elon Musk, traced, in ordinary clothes: black T-shirt, dark jacket. His green armour from Halo No-No, helmet off, as a second outfit only if quick. 2. Jensen Huang, traced: silver hair, glasses, black leather jacket, black T-shirt. 3. Musk's AI girlfriend, our own see-through blue hologram woman in the manner of Halo No-No (references/halo-no-no 13 to 19 for the idea only): plainly a grown woman, short blue bob, large eyes, a high-collared bodysuit from neck to wrists and ankles with thin circuit lines, life size, floating a little off a small projector on the floor. Her face: polite, and longing to be anywhere else. Ordinary standing poses only; the old film's posing is not used. See-through is one flat tint, no glow. 4. The place, my choice as Sam named none: a hall of tall computer racks with small lights, cable trays, a polished floor; no logos.

### moscow
**Have:** nothing traced. **Build:** 1. Vladimir Putin, traced: dark overcoat, white shirt, dark red tie; also bareheaded in the suit. 2. Kim Jong Un, traced: his swept-up hair, black buttoned suit with the small red pin, long dark overcoat, heavy build. 3. The place: a stone balcony or parapet high over Red Square on a winter night: St Basil's coloured domes, the Kremlin wall and the clock tower with its star, the long museum and arcade fronts lit, thin snow falling, the square far below. **Two cameras of one plan:** from behind them as they look out over the square ("looking out over red square"), so both need backs of head and coat; and turned round to their faces, singing, the stone building behind them, with a view that still shows a dome or tower beside them.

### kyiv
**Have:** nothing traced. **Build:** 1. Volodymyr Zelensky, traced: short dark hair, trimmed beard, black or dark green military-style jacket or sweatshirt with the small trident. Check recent photos for what he wears now. 2. Four senior officers, invented people (no real general: they change posts, and a stranger would not know them): ages 35 to 60, one woman, different builds and faces, today's Ukrainian pixel-pattern field uniform with the flag patch on the sleeve and rank on the chest, one in a fleece. The pattern is flat patches that bend round the body and read at phone size. 3. The command bunker: low concrete vault, pipes and cables, a bank of screens with maps (no real positions, no words), a long table with a map, laptops, mugs, radios, a flag, strip lights. Tired people, dignified: the joke is never on them.

### blessed
**Have:** the cell by day and by moonlight (`story/blessed-places.txt`, `source/places_rooms.py`), photos of Brand (references/blessed, references/blessed/likeness, references/traitors/b01 to b10), beards (`source/blocks_beard.py`). **Build:** 1. Russell Brand, traced, two looks as in Blessed: grey prison sweatshirt and joggers with his hair in a topknot; long wavy hair down, if quick. Grey-streaked beard. 2. Jesus Christ: the familiar church-painting figure, invented face, Middle Eastern, brown skin, long dark hair, beard, off-white robe with a long sleeve, sandals; kind, patient, a little weary; played straight and with respect; a plain flat gold ring behind the head only if it looks right (no glow). 3. The cell, by night with one lamp or the moon, the two of them "hanging out": side by side on the bunk, singing; and both standing. Sitting must work from the front for both, robe included.

## The chats (for the main chat)
- boats: session_01GznaAS252rebxpNxooaXus, branch claude/auld-boats
- trump: session_01GznaATZX9u2Yrz7BbHyhJi, branch claude/auld-trump
- protest: session_01GznaAUdUZhZWkDjwa9Lipr, branch claude/auld-protest
- hutt: session_01GznaATCeYMCMGS7je7nW9n, branch claude/auld-hutt
- binface: session_01GznaAVmfDFP2Zyf7sAioRZ, branch claude/auld-binface
- musk: session_01GznaATtnn38XR3xj9EzZEX, branch claude/auld-musk
- moscow: session_01GznaATrpxpmtmwyZ4RbMrE, branch claude/auld-moscow
- kyiv: session_01GznaARVHraMYQfeGJ4PZWP, branch claude/auld-kyiv
- blessed: on Sam's other account since 31 Dec, 13:50 (notes/auld-lang-syne-blessed.md). Its chat here never started and is closed: do not open another. Watch the main line for that page's State.
