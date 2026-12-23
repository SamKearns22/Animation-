# Notes for patriot-christmas (one file, numbered; mark each done as it is fixed)

Title: The Patriot Christmas Special. Satire-style film (guides/satire.md). Screenplay and title given by Sam, 23 Dec 2026.
The satire: a Patriot Platform goon asks a mall Santa for far-right presents. He is our recurring Patriot.

## Where things stand (the ONE handover, 15 lines at most: overwrite it at every stage switch; move the old one to notes/archive/patriot-christmas-handovers.md)
- **Rules that bite next:** 11, 38 and Statement Three (flat 2D), 41 (plain circle hands), 87 (notes), "Renders must report"
- **Locked by Sam (23 Dec):** script, shots, order, framings. His own changes since: shots 1 and 2 are one shot (row 18); shot 12 cuts closer for the last line only (row 21).
- **Done (chat 10):** rows 24 to 27 (his notes on animatic 2) mended in the code, looked at large and at phone size.
- **Next:** animatic 3 (notes/learn/patriot-christmas/animatic-3.mp4, 77.8 s) sent to Sam 23 Dec with rows 24 to 27; wait for his clear yes or his notes. No final and no recordings before it. The render chat (session_01J1JB7XB84AKu4AJZ44VHZT, Sonnet) keeps the drawings.
- **After his yes:** ask for his voice recordings; row 23 (the pace of the seated middle) waits for them. Each line's row in patriot_christmas_lines.py then gets `words` (source/words.py), the shot lengths follow; shot 1's `POINT`, `FACES`, `hit` and shots 8 and 9's `YANKS`, `HOPS`, `FALL`, `READ`, `TURN` are their own clocks.
- **The code:** patriot_christmas.py (the film; `push`: the one camera of shots 1 and 2), patriot_christmas_lines.py (every timing; `LATE`), patriot_christmas_talk.py (`s2` to `s12`; `take`: shots 10 and 11; `STAGE`: Santa's four faces; `ON_SANTA`: his eyes on him), _shove.py, _leap.py, _fabric.py. One shot again: `animatic OUT.mp4 --redo X` on the machine that drew it.
- **For the final:** film_engine.render is not wired in yet; 24 drawings a second only in shots 1 and 2, the rest on twos (`drawn_at`).
- **Known, small:** people overlapping where he shoves (looked: whole, in front); four kit tests out of date before this film; garment_photo_rule a known red. blocks_look never finishes on this film: do not run it. The handover check's NOT READY lines (a camera for each shot, people_at or scene) stand.
- **For Claude:** every `look` is the picture's (- our left, + our right) whoever is turned which way; `gaze_dy` a share, -1 up to 1 down; a brow's slope: `frown` + pulls the inner end down, - lifts it (his pleading, Santa's worry); `wide` only on comic moments. Every question to Sam also sends a PushNotification.

## Plan extras (rules 24-26, 54, 55)

Unmeasured share: about half (children, a man on a lap, a man shoving through a queue, cloth let fall from two hands have no past cost).

| thing, build or risky move | KNOWN (where) or NEW | real size; drawn at (props) | why (3D? parts the camera sees) | stage | estimate (% of a week) | measured from | spent |
|---|---|---|---|---|---|---|---|
| The Patriot | KNOWN: patriots5_cast.patriot (approved design); redrawn first by the body kit, stage 1 | - | his design is kept, not reinvented | cast | 0.3 | reuse | |
| Santa, stout, sixties, red suit, full white beard | NEW person; hat KNOWN (santa_hat), sitting KNOWN (sitting.Seat) | - | beard over the mouth must not hide his talking; suit beside real photos (rule 104) | cast | 2 | coplifting cast 9.3 for four people | |
| Employee, young woman in an elf costume | NEW outfit on the people kit | - | back right, small in frame, face must read | cast | 1 | coplifting cast | |
| Queue: three mums, three dads in winter coats | KNOWN people (crowd pack); NEW winter coats, scarves, bobble hats | - | side on, shoved | cast | 1 | coplifting garments 1 each | |
| Queue: five children | NEW: no child exists in the project; body kit stage 5 | - | own proportions, not small adults | cast | 1.7 | unmeasured | |
| The grotto: platform, big red chair, tree, presents, hut, fake snow, roped queue, shopping centre behind | NEW place (places kit), one plan in metres | - | two directions: side on along the queue; front on at the chair | sets | 2 | coplifting sets 4 for two paintings | |
| Big red chair | NEW prop, drawn in places_grotto.throne | santa throne; 1x | two people's weight on it | sets | 0.3 | unmeasured | |
| Small wrapped present | NEW prop, drawn in patriot_christmas.gift | small present; 1x | passed hand to hand, torn open | cast | 0.3 | vetoed matchbox and match 0.15 each | |
| Balaclava, folded then falling open, DICKHEAD in Union Jack capitals | NEW prop, drawn in patriot_christmas.fabric | balaclava held open; 1x | cloth.py for the fall; the word flat to the lens and readable at phone size | cast | 1 | unmeasured | |
| Move: barging along the queue, each person knocked by his weight | NEW (moveplan; pounce.blow / moves.hit_react for the stagger) | - | contact and reaction; group out of step (unison.py) | moves | 2 | coplifting moves 7 for eight | |
| Move: the leap onto Santa's lap, the landing, the oof | NEW (moveplan; sitting.Seat; touching) | - | two bodies in contact, chair and Santa give under him | learn | 3 | coplifting learn 6.9 for its set | |
| Move: seated across a lap, talking, for the whole film | NEW pose | - | his weight on the thighs, Santa's hands somewhere believable | learn | 1.5 | unmeasured | |
| Move: present passed, unwrapped, fabric held up and let fall | NEW (moveplan, held3d, cloth) | - | hands are plain circles, props laid over | moves | 2 | vetoed axe, pour and match | |
| Shot board | - | - | all 12 shots | board | 1 | vetoed board | |
| First animatic | - | - | | animatic1 | 1.5 | vetoed | |
| One round of notes | - | - | | round | 3 | vetoed, coplifting | |
| Final | - | - | | final | 1 | coplifting | |

Gate (Statement One and Right first time):
- S1 quality and cost: the grotto and props first (they need no people), people once, from the new body kit, so nobody is drawn twice.
- 1 proven methods: sitting, cloth, crowd and hat tools exist; children, a man on a lap and shoving through a queue have none, so they are practised first on Sam's Y.
- 2 tools hold the limits: the leap and the lap seat are built into the sitting and move kits (sitting.py, moveplan.py), not into this film's own code.
- 3 look as a viewer: each new person, prop and move looked at at phone size, then full size where bodies, hands and chair meet, as it is made.
- 4 views the drawing can carry: side on along the queue, front on at the chair; no shot from behind, no limb pointed at the lens.
- 5 physical: people shoved stagger by his weight; Santa and the chair give on the landing; the fabric falls by its own weight through cloth.py.
- 6 note given twice: The Patriot's collar and body faults (Patriots 5 notes 1, 3, 4) are held by the shared collar and body tools; look at them again on the new body.
- 7 choices not mistakes: wording, tone and the fabric's staging are asked as numbered questions.

Rehearsal clips sent: 23 Dec 2026: notes/learn/patriot-christmas/1-shoving.mp4, 2-leap.mp4, 3-fabric.mp4 (children in clip 1 are stand-ins; the real ones come from the body kit)

Shot board sent: 23 Dec 2026 (chat 3, then chat 4 with the new heads: notes/learn/patriot-christmas/board.jpg); his answer, 23 Dec: "Otherwise proceed", with rows 9 and 10

Crowd variety offered to Sam: 23 Dec 2026 (question 6). His answer: "Everyone is angry, irritated or outraged, children are shocked, confused or upset"

Acting notes sent to Sam: 23 Dec 2026 (inside the beat sheet, every person, every beat, the Move lines)

Sound (rule 26): voices only; the script's own "oof" and small gasp come from Sam's takes. Bleep: "fuck" only. "dickhead" is left unbleeped and written in full (Sam, 23 Dec, Y to question 4: it is on screen anyway): swearcheck.py must allow this one word for this film.

## The brief as a checklist (word for word from Sam, 23 Dec)
| # | from the brief or a note | done? |
|---|------|------|
| 1 | "A Santa's grotto like they do at shopping malls." | |
| 2 | "A queue of mothers, fathers and their children, dressed up for winter shopping." | |
| 3 | "The Patriot begins to barge and shove through them to the front. He looks cross and urgent." | |
| 4 | "Out of the way. Move, traitors. This is important." | |
| 5 | "We arrive at the man dressed as Santa, in his big red chair, presents and Christmas tree nearby." | |
| 6 | "A nervous member of staff watches in the right background." | |
| 7 | "The Patriot launches himself onto Santa's lap in a fluid leap." | |
| 8 | "Santa visibly 'ooofs' as the grown man's weight lands on him." | |
| 9 | Santa (pained): "and what would you like for Christmas, young man?" | |
| 10 | The Patriot (childlike wonder): "I want you to stop the boats." | |
| 11 | Santa (worried): "Erm, well, Christmas is about the spirit of giving and generosity." | |
| 12 | Patriot (condescending): "Christmas is about Christ being King and everything being white, look it up." | |
| 13 | Santa: "And have you been naughty or nice this year?" | |
| 14 | Patriot (genuinely thoughtful): "Well, I sparked out a few police officers in Portsmouth and I threw an empty bottle of Baileys at the missus before I came here so all in all I've been bloody excellent." | |
| 15 | Santa (gently): "Well, my boy. I am not sure that it is within my power to smash the gangs." | |
| 16 | Patriot (genuinely disappointed): "Aww." | |
| 17 | Santa (passing over a small present): "But perhaps this would bring a smile to your face." | |
| 18 | Patriot: *small gasp* ("Santa passes him a present when the patriot gasps") | |
| 19 | "He hurriedly unwraps the present and holds up a folded black fabric." | |
| 20 | Patriot (huge excitement): "Oh my god, traitor. Is this a brand new militant fascist balaclava?!" | |
| 21 | "He lets the fabric unfold. We see him holding up the unfurled balaclava." | |
| 22 | "It says 'DICKHEAD' on it, written in bold Union Jack capital lettering." | |
| 23 | Patriot (eyes narrowed): "It says dickhead on it." | |
| 24 | "Santa and the employee shared a worried glance." | |
| 25 | Patriot (genuinely emotional): "I love it. This is the best Christmas ever." | |
| 26 | Santa (ecstatically): "Ho ho ho! I am glad you like it, little boy. Get the fuck off my lap." | |
| 28 | Sam, 23 Dec, answers: "1. Asap" / "2 y" / "3. N" (he reads it, then turns it round to us) / "4. Y" (dickhead unbleeped) / "5. He gets cross at the end, quite firm" / "6. Everyone is angry, irritated or outraged, children are shocked, confused or upset" / "7. Y to beat sheet" | |
| 27 | "new kits are currently being built and may need to be merged in as they complete" | |

## Not kit (rule 28)
| what | file | why |
|---|---|---|
| not kit | patriot_christmas_leap.py | shot 2's own move, posed on this film's people and chair |
| not kit | patriot_christmas_shove.py | shot 1's own move, this film's queue row by row |
| not kit | patriot_christmas_fabric.py | shots 8 and 9's own move, this film's present and balaclava |

## Exceptions (rule 13)
| check | who | why | looked at full size (sheet, panel) |
|---|---|---|---|

## Notes
| # | shot | time | note | line | should have caught | critique saw it? | status |
|---|------|------|------|------|--------------------|------------------|--------|
| 1 | 12 | the last line | "He gets cross at the end, quite firm" (Sam, 23 Dec, his answer 5: Santa) | - | choice | no critique | choice: written into the beat sheet, shot 12: smile drops after "little boy", brows down, cross and quite firm to the end |
| 2 | clips 1-3 | all | "remember we use 2D over 3D unless when a shot absolutely demands it, and the characters you've shown are 3D" | rule 38 | none: rule 38's checks read the old kit's drawings, and the body kit's solid people pass through none of them | no critique | seen before (Huang-derful, the NVIDIA opening): the rule is held only for the old kit's people; I used the body kit's solid people without telling Sam they are 3D. This film: 2D house people only (Where things stand); the body kit itself: Sam, 23 Dec, "Y" to pausing it. 2D people built by chat 2; closed when the 2D clips pass |
| 3 | clips 1-3 | hands | "we use circle hands at this time" | rule 41 | none: the practice stand-ins (blocks_body's trial cast) still draw fingers; only its dressed people have circles | no critique | seen before: the trial people's fingers are now circles in the tool itself (blocks_body._hand, 23 Dec; kittest house_style_first). open until the 2D clips |
| 4 | - | the gasp | "Patriot: *small gasp" (a line of the screenplay, 23 Dec, not a note on a drawing; "I forgot to mention Santa passes him a present when the patriot gasps") | - | choice | no critique | script beat: held in the beat sheet with the present |
| 5 | - | the house style | "Y but I would assume that this was already coded into the project, as surely you read the house style as part of basic film instructions? If not, please make this certain, thank you" (23 Dec) | Statement Three | it was written down, but the packs for tool and pose kit jobs never named it, the full rows of S7 and 41 sit in rule-history.md (read only when a rule changes), and no check saw the solid people | no critique | done: Statement Three in CLAUDE.md, both packs, circle hands in the tool, source/flat2d.py (kittest house_style_first) |
| 6 | 1 | the queue, side on | "Would you agree that our head kit from the side is looking a bit strange? Like, the head shape is not 100% right?" (23 Dec) | - | kittest on the jaw's measures (kittests_commons.py 205) held the shape as it was, never against a real side-on head | no critique | fixed in the shared head (turnhead TEMPLATE, side_lips, jaw_back; real neck), measured on photos; before/after sent 23 Dec; closed: his "Otherwise proceed", 23 Dec |
| 7 | 1 | the children | "Please notice that there are stylistic differences between adults and children that need to be brought back into alignment: the children have different style eyes and mouths" (23 Dec) | Statement Three | none: I drew the child's eyes and mouth afresh (23 Dec) instead of using the adults' own | no critique | fixed: the children now use the adults' own head and face drawing (people_child.py), so the styles cannot drift apart; before/after sent 23 Dec; closed: his "Otherwise proceed", 23 Dec |
| 8 | 1 | the queue, three-quarter | "The 3/4 head shape may also need your analysis and adjustments" (23 Dec) | - | none: no check compares the three-quarter head with a real one | no critique | fixed with note 6 as one head (PLAN3 by rows, 36 degrees); before/after sent 23 Dec; closed: his "Otherwise proceed", 23 Dec |
| 9 | all | three-quarter eyes | "3/4 heads -- eye alignment needs work but head shape is better" (23 Dec) | - | none: no check compared an eye's lids with its white on a turned head | no critique | fixed: an old fault in the pen (views_c.Eyes drew the lids at full width while the white was narrowed), the far eye now whole and inside the face, no lean on upright heads (turnhead.local), profile eyes for house heads side on; kittest turned_eye_one_piece; eyes-before-after.jpg sent |
| 10 | all | The Patriot's eyes | "his default eyes seem a bit too wide and shocked, keep those moments for his comical expressiveness" (23 Dec) | - | patriot_eyes_open held the wide rest from Patriots 5 note 51 | no critique | fixed in the tool (patriots5_cast EYE_REST 0, EYE_REST_LID 0.18): calm at rest, the wide eye only when a shot asks; same picture sent |
| 11 | 2 | the leap | "Santa shouldn't look shocked until just before P lands" (23 Dec, on the leap and shoving clips, typed in chat 4) | - | choice | no critique | fixed (chat 7): he smiles for the next child in shot 1 and through the flight; the shock 0.3 s before the landing, his head tipped clear so it is seen; clip sent 23 Dec |
| 12 | 1 | the shoving | "make P point accusingly at someone on 'Traitors'" (23 Dec, on the leap and shoving clips, typed in chat 4) | - | choice | no critique | fixed (chat 7): on "traitors" his near arm jabs a finger in the face of the dad he has just swept aside, who leans away; clip sent 23 Dec |
| 13 | 1 | The Patriot's face | "give him more facial expression" (23 Dec, on the leap and shoving clips, typed in chat 4; "him" read as P, The Patriot, in both clips) | - | choice | no critique | fixed (chat 7): a face for every beat in both clips (patriot_christmas_shove.FACES, patriot_christmas_leap.his_face, face_landed), his head turned to us where his brows matter; clips sent 23 Dec |
| 14 | 9 | the word on the balaclava | "Yes, dickhead doesn't read clearly enough, it might be the white outline against white interior" (23 Dec) | rule 1 (readable at phone size) | none: no check reads a word on a prop at phone size; the white edge was my own choice on the board | no critique | fixed in the word itself (patriot_christmas._flag_word): white edge gone, black edge, heavier letters, the flag's blue brighter; new clip sent; not given before |
| 15 | 1, 2 | the camera | "Initial camera: centre on crowd, P comes in from left, then it starts to follow along with him and follows with him in centre when he leaps" (23 Dec) | - | choice | no critique | fixed (chat 7): patriot_christmas_shove.cam_at (still on the crowd, picks him up over 1.1 s, then him in the middle), patriot_christmas_leap.cam_at (him in the middle to the lap); he now takes off from the queue's lane; clips sent 23 Dec |
| 16 | 1 | 3.8 to 4.3 s | "I don't like the bit where he closes his eyes as he walks but the rest of the approach is great." (Sam, 23 Dec) | - | choice (my own idea, listed to him) | no critique | fixed (chat 7): eyes open and fixed ahead on "this is important" (patriot_christmas_shove.FACES); the rest of shot 1 is approved, leave it alone; seen next in animatic 1 |
| 17 | 2 and on | all | "Have the employee continue to look concerned at the scene." (Sam, 23 Dec) | - | choice (the beat sheet had her pretend all is well) | no critique | fixed (chat 7): no fixed smile in shot 2 (patriot_christmas_leap.elf), and concerned, watching the two of them, in shots 3, 5, 7 and 12 (patriot_christmas_talk.elf); seen next in animatic 1 |
| 18 | 1, 2 | the join | "I want shot one to two to be a continued shot." (Sam, 23 Dec, on animatic 1, typed in chat 7) | - | choice | no critique | fixed (chat 9): one camera (patriot_christmas.push, view "run"): it stays on him, and from the chair coming into sight (4.9 s) to the landing its lens and height glide from the queue framing to the chair framing; the third of a second he did twice is gone, so the film is that much shorter; Santa and she are the same drawing through the join. His acting and timing untouched |
| 19 | 3 to 12 | his eyes | "I notice the Patriot doesn't look at Santa much. I think his eye acting isn't always right for the moment." (Sam, 23 Dec, on animatic 1, typed in chat 7) | - | no check compares who he talks to with where his eyes go | no critique | fixed (chat 9), and the cause was a tool: a person turned to our left is drawn mirrored, and the pupils were mirrored too, so every look set at Santa in shots 2, 3, 4, 5, 7, 11, 12 was drawn looking AWAY from him. Tool: views.screen_look (patriot_christmas.stand uses it for everyone; kittest look_goes_the_way_the_picture_needs). Then every line set by whom he speaks to: the list under "His eyes, line by line" |
| 20 | 3 to 12 | Santa's face | "Your pick for all" (Sam, 23 Dec, chat 7: Y to "Give Santa a clear build, from polite to worried to horrified to cross?") | - | none: his face was judged shot by shot, never as one line through the film | no critique | fixed (chat 9): STAGE in patriot_christmas_talk: polite, worried, horrified (the colour goes from his face), cross (it comes back red). Tool: his white brows had no edge and slid under the hat fur, so they said nothing; now inked and over the fur (people_christmas.santa_cap, _brows_over). Read at a 70 px head. Added: the pale and the red face |
| 21 | 12 | the last line | "Your pick for all" (Sam, 23 Dec, chat 7: Y to "Cut closer to Santa for 'Get the f**k off my lap'? It changes a shot you've approved.") | - | choice | no critique | fixed (chat 9): view "cross": the cut comes after "little boy" while he still smiles, the smile drops in close, then the line; the line now has its own words on screen |
| 22 | 9, 10 | the word | "Your pick for all" (Sam, 23 Dec, chat 7: Y to "Make the word on the balaclava bigger?") | - | none: no check reads a word on a prop at phone size | no critique | fixed (chat 9): two rows, DICK over HEAD, on a slightly larger balaclava: each letter about twice as wide; read at 360 px and 240 px wide frames in shots 9 and 10. Seen before (row 14): it had been judged large, never at phone size |
| 23 | 3 to 7 | the pace | "Your pick for all" (Sam, 23 Dec, chat 7: 1, wait, to "Tighten the seated middle now, or wait for your voice?") | - | choice | no critique | waiting: tightened when his recordings set the timing; the caption breaks too ("traitors" and the last line each on their own) |
| 24 | 1 | the queue | "In shot 1, the green jacketed man disappears suddenly from frame." (Sam, 23 Dec, on animatic 2, typed in chat 9) | - | none: no check watches for somebody vanishing while still in the picture | no critique | fixed (chat 10): the shots left people out by where each had stood before the shove. Tool: every shot now hands over everybody, and the picture alone leaves out whoever is wholly outside it, by where he is at that moment (patriot_christmas.in_sight in `frame`; kittest nobody_vanishes_in_view draws everyone at each coming and going) |
| 25 | 4, 6, 8, 9, 11 | the framing | "All close ups except for the final one is a bit too close. It's perfect for the final shot." (Sam, 23 Dec, on animatic 2, typed in chat 9) | - | choice | no critique | choice: made (chat 10): views "close" 7200 to 6100 (18% wider), "waist" 5900 to 5050 (17%), both heads whole with air over them; the word read at 250 px wide; view "cross" untouched; in 8 and 9 she stands 14 cm further off so her elbow is not at the edge |
| 26 | 10 (9 to 11) | the stare | "Shot 10 is the one that isn't working. It doesn't transition well between 9 and 11. So perhaps he needs to slowly stare and get angry at Santa instead before becoming delighted." (Sam, 23 Dec, on animatic 2, typed in chat 9) | - | choice | no critique | choice: the glance between Santa and her goes. Instead: he lowers the balaclava, his head comes slowly round to Santa, he stares, brows coming down, angrier and angrier, silence; Santa, white, stares back; held too long; then it breaks into delight and "I love it". Chat 9's pick, told to Sam: the stare and shot 11 in one framing with no cut, so we see the anger turn. The beat sheet changes with it. Lost: the worried glance between Santa and the employee (told to Sam). Made (chat 10): patriot_christmas_talk.take, shots 10 and 11 in one framing; shot 10 is 4.75 s (was 2.25). Found on the way and fixed in the tool: a turned face kept the first skin colour it was drawn in (facehouse_c.head_view; kittest turned_face_takes_its_colour_now) |
| 27 | 1, 2, 12 | the shops | "Let's give the shops in the background British retail sounding names but they are stupid and sometimes saucy puns." (Sam, 23 Dec, on animatic 2, typed in chat 9) | - | choice | no critique | choice: chat 9's names, told to Sam, his to strike: Marks & Spankers, Boobs, WH Sniff, Arsos, Primarse, John Loois, Knob & Quilt, Poundme, Dreggs. The best where the camera rests (over the grotto in shots 2 and 12: Marks & Spankers) and whole in frame there; read at phone size; none of them a real shop's name or lettering. Made (chat 10): this film's own list in the place's file (mall shops `names`, `lettering`). Whole in view: Boobs, Knob & Quilt, WH Sniff, Primarse, Poundme, Dreggs, Marks & Spankers (over the grotto). No shop left in view for John Loois (its first letters show at the edge) and Arsos: told to Sam |

Decisions made (kept so a long session or a new session never has to rediscover them):
- My choices, told to Sam 23 Dec (his to change): Santa has a real, full white beard, stout, sixties; the employee is a young woman in an elf costume; one Union Jack runs across all eight letters; grown-ups are shoved, children pulled clear.
- Length: 162 words, 45 to 54 s of talking at his pace, about 70 s with the action.

Screenplay and title: given 23 Dec 2026 (the film's start: kit tests, rule 90)


## His eyes, line by line (note 19)
| shot | the words or moment | he is speaking to, or thinking | his eyes |
|---|---|---|---|
| 2 | lands; "And what would you like for Christmas, young man?" | delighted, then all hope | out front for half a second, then on Santa to the end |
| 3 | "I want you to stop the boats." | telling Santa his wish | on Santa, wide, the whole line |
| 3 | "Erm, well, Christmas is about..." | listening, then not convinced | on Santa, narrowing on "giving" |
| 4 | "Christmas is about Christ being King" | putting Santa right | on Santa; shut on "Christ" with the shake |
| 4 | "and everything being white" | picturing it | up and out for a moment, back on Santa on "white" |
| 4 | "look it up" | the tap | down to Santa's chest, then up into his eyes |
| 5 | "naughty or nice this year?" | listening, a little guilty | on Santa; after the line, up and away, thinking |
| 6 | "Well," | thinking | up; then on Santa from "sparked out" |
| 6 | "police officers", "Baileys" | counting | a glance down at his counting hand, straight back to Santa |
| 6 | "and I threw" | remembering | up |
| 6 | "at the missus before I came here" | telling him, no shame | on Santa |
| 6 | "so all in all" / "I've been bloody excellent" | weighing it / proud, to Santa | up / on Santa to the end, narrowing, pleased |
| 7 | "Well, my boy ... smash the gangs." | hoping | on Santa, wider and wider |
| 7 | "Aww." | let down | down and away: he can't look at him |
| 7 | "But perhaps this would bring a smile" | what is it? is it for me? | the present, up to Santa on "smile", back to the present to take it |
| 7 | the gasp | Christmas morning | the present, up at Santa, down at the present again |
| 8 | "Oh my god," / "traitor." | the fabric / Santa | on it / on Santa, his head round to him |
| 8 | "brand new" / "militant fascist balaclava?!" | lifting it / asking Santa | up at it / on Santa through the bounces |
| 9 | the silence | reading | along the word, twice, narrowing |
| 9 | "It says dickhead on it." | telling Santa, suspicious | only his eyes slide round to Santa and stay |
| 10 | the stare (no words) | reading it once more, then: did you do this to me? | down on the word; his eyes go to Santa, his head follows; on Santa, narrowing, then open and glaring; a blink, then wide with joy |
| 11 | "I love it." / "This is the" / "best Christmas ever." | thanking Santa / the balaclava / Santa | on Santa / down at it / on Santa, wet |
| 12 | "I am glad you like it, little boy." | happy | on Santa; shut in bliss through "Get the" |
| 12 | "f**k off my lap." | none of it has gone in | gazing at Santa |

## Kit found at the start
(kitfilm begin, 23 Dec: the catalogue's best rows per brief line; the face tool per real person filed under references/faces; a row is KNOWN only once a person checks it)
- ""A Santa's grotto like they do at shopping malls."": santa grotto: The Santa hat as a head prop, turned (Huang-derful section 2, 5 Dec):  [`source/santa_hat.py` (`santa_prop(bounce)`, put i]; shopping malls: nothing fits: build new, and say so
- ""A queue of mothers, fathers and their children, dressed up for winter": queue: nothing fits: build new, and say so; mothers: nothing fits: build new, and say so; fathers: nothing fits: build new, and say so; children: nothing fits: build new, and say so
- ""The Patriot begins to barge and shove through them to the front. He l": patriot begins: The Patriot in the house look (Patriots 5, 27 Nov): the house head (ma [`source/patriots5_cast.py` (`patriot(mood)`, `draw]; front: White House north front, flat painting for one locked camera (Islamoco [`source/islamocommunism_set.py` (`paint(t)`; `SHIF]; barge: nothing fits: build new, and say so; shove: nothing fits: build new, and say so
- ""Out of the way. Move, traitors. This is important."": traitors: nothing fits: build new, and say so; important: nothing fits: build new, and say so
- ""We arrive at the man dressed as Santa, in his big red chair, presents": big red chair: Sitting kit (8 Nov): measured seats (office chair that reclines and sw [`source/sitting.py` (`Seat`, `Desk`, `pose`, `stan]; santa: The Santa hat as a head prop, turned (Huang-derful section 2, 5 Dec):  [`source/santa_hat.py` (`santa_prop(bounce)`, put i]; man dressed: People from a description (the people kit; ranking item 4, 14 Nov; APP [`source/people.py` (`parse`, `load`, `crowds`, `cr]; arrive: nothing fits: build new, and say so
- ""A nervous member of staff watches in the right background."": background: A worker busy in the background, seen from behind (Coplifting, 7 Dec;  [`source/coplifting_work.py` (ROUND, timeline, at, ]; member: nothing fits: build new, and say so; staff watches: nothing fits: build new, and say so
- ""The Patriot launches himself onto Santa's lap in a fluid leap."": santa lap: The Santa hat as a head prop, turned (Huang-derful section 2, 5 Dec):  [`source/santa_hat.py` (`santa_prop(bounce)`, put i]; patriot launches himself: The Patriot in the house look (Patriots 5, 27 Nov): the house head (ma [`source/patriots5_cast.py` (`patriot(mood)`, `draw]; fluid leap: nothing fits: build new, and say so
- ""Santa visibly 'ooofs' as the grown man's weight lands on him."": santa visibly ooofs: The Santa hat as a head prop, turned (Huang-derful section 2, 5 Dec):  [`source/santa_hat.py` (`santa_prop(bounce)`, put i]; grown man weight lands: One line weight for every kit (R8 A6, 27 Nov): a kit's outline is the  [`source/houseline.py`; kittest `one_line_weight_ev]
- "Santa (pained): "and what would you like for Christmas, young man?"": santa: The Santa hat as a head prop, turned (Huang-derful section 2, 5 Dec):  [`source/santa_hat.py` (`santa_prop(bounce)`, put i]; young man: People from a description (the people kit; ranking item 4, 14 Nov; APP [`source/people.py` (`parse`, `load`, `crowds`, `cr]; would: nothing fits: build new, and say so
- "The Patriot (childlike wonder): "I want you to stop the boats."": boats: The walking boat (Patriot 5 shot 8, practice 27 Nov; lesson notes/lear [`source/walking_boat.py` (`Boat(men, s, ground_y, ]; patriot: The Patriot in the house look (Patriots 5, 27 Nov): the house head (ma [`source/patriots5_cast.py` (`patriot(mood)`, `draw]; want: nothing fits: build new, and say so; stop: nothing fits: build new, and say so
- "Santa (worried): "Erm, well, Christmas is about the spirit of giving a": santa: The Santa hat as a head prop, turned (Huang-derful section 2, 5 Dec):  [`source/santa_hat.py` (`santa_prop(bounce)`, put i]; well: nothing fits: build new, and say so; spirit: nothing fits: build new, and say so; giving: nothing fits: build new, and say so
- "Patriot (condescending): "Christmas is about Christ being King and eve": patriot: The Patriot in the house look (Patriots 5, 27 Nov): the house head (ma [`source/patriots5_cast.py` (`patriot(mood)`, `draw]; white: White House north front, flat painting for one locked camera (Islamoco [`source/islamocommunism_set.py` (`paint(t)`; `SHIF]; everything: nothing fits: build new, and say so
- "Santa: "And have you been naughty or nice this year?"": santa: The Santa hat as a head prop, turned (Huang-derful section 2, 5 Dec):  [`source/santa_hat.py` (`santa_prop(bounce)`, put i]; naughty: nothing fits: build new, and say so; nice: nothing fits: build new, and say so; year: nothing fits: build new, and say so
- "Patriot (genuinely thoughtful): "Well, I sparked out a few police offi": few police officers: Work clothes for the people kit: a shop's polo (flat collar, placket,  [people-file extras `polo, badge, police, hoodie`; ]; patriot: The Patriot in the house look (Patriots 5, 27 Nov): the house head (ma [`source/patriots5_cast.py` (`patriot(mood)`, `draw]; empty bottle: Tins, 2 L bottles, Alexa (whole, smashed, on rod legs with a knife), c [`source/prepper_fx.py`]; sparked: nothing fits: build new, and say so
- "Santa (gently): "Well, my boy. I am not sure that it is within my powe": santa: The Santa hat as a head prop, turned (Huang-derful section 2, 5 Dec):  [`source/santa_hat.py` (`santa_prop(bounce)`, put i]; within: Nothing flips from in front to behind in one frame within a shot (rule [`source/clipcheck.py` (`flip_faults`; the film's `]; boy: People from a description (the people kit; ranking item 4, 14 Nov; APP [`source/people.py` (`parse`, `load`, `crowds`, `cr]; sure: nothing fits: build new, and say so
- "Patriot (genuinely disappointed): "Aww."": patriot: The Patriot in the house look (Patriots 5, 27 Nov): the house head (ma [`source/patriots5_cast.py` (`patriot(mood)`, `draw]
- "Santa (passing over a small present): "But perhaps this would bring a ": santa: The Santa hat as a head prop, turned (Huang-derful section 2, 5 Dec):  [`source/santa_hat.py` (`santa_prop(bounce)`, put i]; face: A famous person's head from their photos in one sitting: three heads ( [`source/facepick.py` (MAP; `make`, `draw_head`, `t]; perhaps: nothing fits: build new, and say so; would bring: nothing fits: build new, and say so
- "Patriot: *small gasp* ("Santa passes him a present when the patriot ga": small: The small-boat disguise (Patriot 5 cast chat 4, 28 Nov; brief row 17,  [`source/disguise.py` (`dress(sp, j, kit)`, `life_j]; patriot: The Patriot in the house look (Patriots 5, 27 Nov): the house head (ma [`source/patriots5_cast.py` (`patriot(mood)`, `draw]
- ""He hurriedly unwraps the present and holds up a folded black fabric."": holds: A held 3D prop through any 3D camera with the holder's hands put on it [now in the kit: `source/held3d.py` (28 Oct); the f]; folded black fabric: A black gown with wide open sleeves (the Speaker's; any barrister's or [`source/gown.py` (`gown`, `body`, `sleeve`, `seate]; hurriedly unwraps: nothing fits: build new, and say so; present: nothing fits: build new, and say so
- "Patriot (huge excitement): "Oh my god, traitor. Is this a brand new mi": militant fascist balaclava: A balaclava on any house head: a knit hood fitted to the head, eye ope [`source/facehouse_d.py` (`balaclava_front`, `balac]; patriot: The Patriot in the house look (Patriots 5, 27 Nov): the house head (ma [`source/patriots5_cast.py` (`patriot(mood)`, `draw]; god: nothing fits: build new, and say so; traitor: nothing fits: build new, and say so
- ""He lets the fabric unfold. We see him holding up the unfurled balacla": holding: A held 3D prop through any 3D camera with the holder's hands put on it [now in the kit: `source/held3d.py` (28 Oct); the f]; unfurled balaclava: A balaclava on any house head: a knit hood fitted to the head, eye ope [`source/facehouse_d.py` (`balaclava_front`, `balac]; lets: nothing fits: build new, and say so; fabric unfold: nothing fits: build new, and say so
- ""It says 'DICKHEAD' on it, written in bold Union Jack capital letterin": written: nothing fits: build new, and say so; bold: nothing fits: build new, and say so; capital lettering: nothing fits: build new, and say so
- "Patriot (eyes narrowed): "It says dickhead on it."": patriot: The Patriot in the house look (Patriots 5, 27 Nov): the house head (ma [`source/patriots5_cast.py` (`patriot(mood)`, `draw]; dickhead: nothing fits: build new, and say so
- ""Santa and the employee shared a worried glance."": santa: The Santa hat as a head prop, turned (Huang-derful section 2, 5 Dec):  [`source/santa_hat.py` (`santa_prop(bounce)`, put i]; employee shared: Each shared check tested against the fault that taught it (the old ver [`source/kittests.py`]; worried: nothing fits: build new, and say so
- "Patriot (genuinely emotional): "I love it. This is the best Christmas ": patriot: The Patriot in the house look (Patriots 5, 27 Nov): the house head (ma [`source/patriots5_cast.py` (`patriot(mood)`, `draw]; love: nothing fits: build new, and say so; best: nothing fits: build new, and say so; ever: nothing fits: build new, and say so
- "Santa (ecstatically): "Ho ho ho! I am glad you like it, little boy. Ge": santa: The Santa hat as a head prop, turned (Huang-derful section 2, 5 Dec):  [`source/santa_hat.py` (`santa_prop(bounce)`, put i]; little boy: A dark sleeve of the jacket's own cloth lifted a little so an arm swin [`views.py` (`sleeve_colour`, `DARK_SLEEVE_LIFT`)]; glad: nothing fits: build new, and say so; fuck: nothing fits: build new, and say so
- ""new kits are currently being built and may need to be merged in as th": kits: nothing fits: build new, and say so; currently: nothing fits: build new, and say so; built: nothing fits: build new, and say so; may need: nothing fits: build new, and say so
- may: Sam's pick is on file (references/faces/may/pick): KNOWN

## Methods for this film (read before planning)
(methods.py at the film's start: the proven way for each kind of thing this film has; plan every person, place and move with these; a NO PROVEN WAY line is practised first or said to Sam plainly)
- Sitting (chair, bench, bed, car), standing up, sitting down (brief: "chair"): the sitting kit's measured seats and moves; R7's lower body (lap, knee, bum); every straight edge he sits on named in LEVEL_PIECES so it reads level both sides. Tool: sitting.py (Seat, Desk, pose, stand_up, sit_down); moves.seated; levelcheck.py. Not: hand-built legs per shot (DWP'd 3, twice); the bed's edge stepping down beside him (The Patriot 5, 23). Proof: kittest straight_edges_read_level.
- A crowd or a group on screen (brief: "queue"): the people kit's crowd lines, varied by default per member (skins from the place, haircuts, builds, hats); real members varied, never copies; offer Sam ways to vary their behaviour before building moves (rule 94). Tool: people.py (crowds, crowd_person); research/crowds-and-big-action.md for a mass crowd. Not: a crowd of near copies (The Patriot 5 notes 6, 13). Proof: rule 94; kittest crowd_variety_offered.
- One person touching another, or a hand on a thing (brief: "holds"): the touching tool on the other person's own drawing (or the thing's), never pasted by a film's own code; a touch it can't do yet is said to Sam plainly. Tool: touching.py (Placed, spot, reach, check); figure.HAND grip. Not: a hand floating on Barlow's chest (Huang-derful 27). Proof: rule 98; kittests touching_lands_on_things, touching_lands_or_refuses.
- A new or complex move: reaching, taking, carrying, stepping, opening, moving through a set, people and things passing in front of each other (brief: "passes"): moves by numbers: the room as solids in metres; every target tried from every sensible standing spot by the standard tests before drawing; only what passed is planned; arms and feet solved from where hands and feet must be, feet pinned to the floor; checked every 12th of a second, finer only round a fault; after any change every body part looked at. Tool: moveplan.py (sweep, judge_with, assign, timeline, arm_to, scan, record); world.py (THROUGH, SEEN, LAYER, LOOK); stepup.py (feet). Not: moves posed by eye then fixed note by note (Coplifting robber, chats 7-13: through the fridge and door, two drinks in one hand). Proof: rule 102; kittests moves_by_numbers_plans_like_the_robber, layer_check_sees_who_is_in_front.
- A leap, pounce, tackle or animal attack, and the person knocked down (brief: "leap"): attack.Attack: the leap's path ends on the victim's drawn chest and rides him down; the hit decides stagger, collapse or a throw back (feet swept, no squat); its own checks run on what it draws. Tool: attack.py; pounce.py (plan, knock, check, check_fall); moves.thrown; lying.thrown. Not: wolves that jumped over the man yet he fell (Open Wounds 13); the old squat-and-fall for every hit. Proof: kittests attack_drawn_from_the_tools, thrown_back_not_squatting, pounce_victim_falls_by_the_hit.
- Eyes wide, a stare, shock (brief: "gasp"): the house eye that opens wide (the lids open, the coloured part keeps its size so white shows round it). Tool: faces.eyes (wide); turnhead.eyes (st['wide']); the acting set. Not: eyes that could not open (The Patriot 5, 51).
- Sam, 23 Dec, on Santa's last line: "He gets cross at the end, quite firm". Smile drops after "little boy"; the last line is said straight at him, no other move.
