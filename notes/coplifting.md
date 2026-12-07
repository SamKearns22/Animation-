# Notes for Coplifting (one file, numbered; mark each done as it is fixed)

## Where things stand (the ONE handover, 15 lines at most)
- **Rules that bite next:** 41, 89, 24 (cost: film about 6.5% so far of the 22% plan), 3 (benchmark goes into the film code), Right first time 1.
- **Done:** plan chat 1 (beat sheet, 19 shots locked, 22% Y); chat 2: acting list, hairstyles, builds; chat 3: cast picture (Sam: "These are good", stubble added).
- **Done (chat 4, 07 Dec):** the Greggs shop: ONE plan in story/coplifting-places.txt (`## plan` block, new in places.py: shared plan pieces, every view draws them) with cameras side_a (at 0.27 4.4, facing 0) and side_b (at 0 7.6, facing 180). New plan kinds in source/places_shop.py: shop front (street through glass, door `open`), display counter, back counter, till, coffee machine, holding oven (`open`, `trays`), menu screen, coffee shelf, logo, chiller (`gone`, `chiller_items` for the robber's grabs), cafe table/chair, ceiling dome (light/cctv), floor tiles, slats. places.turned_order: a room now paints before what stands in it (kitsaved places unchanged). Picture sent: animations/coplifting/greggs-shop.jpg. Critique r0 hunts 1-2 done, `fixed`; left open (named): menu screens without photos, plain coffee machines, fridge small at B's frame edge (locked side wall), scale, till boxes.
- **Done (chat 5, 07 Dec):** source/coplifting.py (BENCHMARK in it, rule 3): `frame(view, stand)` draws a view with the cast standing (places.paint_with far to near by the lens); STAND on the plan (manager behind the till, employee at coffee machine one, officers at the counter 5.45, robber at the fridge 2.75); LINES on stand-in times (2.6 words/s), the 19 SHOTS (SHOT_VIEW), beats T, stand_at(t), picture(t). Kit fixes (turned cameras): places.turned_order sorts people WITH the pieces (paint_with: an actor given a plan box, (depth, draw, box), places._slot_actors); _behind gives no order to two boxes the lens sits between (a chair -> ceiling dome -> side wall chain had painted the seating wall over the window tables since chat 4); keys skip rooms, surfaces and pieces behind the lens; cover.py: a moved lens's piece depths are its own distances (not the plan's), and glass cases (GLAZED) excuse a person showing through them. Clipping check clean at 2.0 4.7 40.6 54.2 64.0. story/coplifting-board.txt; board sent (animations/coplifting/shot-board.jpg). Camera A is taken from where the officers stand (the clean single Sam agreed), so they are not drawn in it. The robber in B: small, his hand at the fridge right on the app-safe edge (x 900): the best this fridge place allows (told Sam).
- **Sam's notes on the shop (07 Dec), done:** (Sam: "Work on the bakery layering some more, it's a bit confusing (pink and brown separate circles?)") bakes were two discs (foot and top drawn apart: now one solid, hull of both, icing inset: places_shop._bake); fridge stock thin from the angle (now front-on product pictures at true size: places_shop._card); menu screens got photo panels, cup stacks and a milk jug by the coffee. Re-sent.
- **Sam's notes round 2 (07 Dec), done:** each bake redrawn from Greggs' own photo (references/coplifting/bakes/: sausage roll, steak bake, pink jammie, yum yum): bulging solids, pink jammie a striped ball (screen circle), ring doughnut sugared; baguettes lie on their side in clear film pointing into the fridge (places_shop._baguette). No Greggs chiller photo found (the one found was generic, deleted): baguettes follow Sam's words.
- **Round 3 (07 Dec), done:** Sam's baguette photo (references/coplifting/bakes/greggs-baguettes-sam.jpg): wire baskets of round-ended wrapped baguettes lying along the shelf, dark price tags (places_shop._basket, _baguette). Sam asked "What are these?" of sausage rolls and steak bakes: a top drawn smaller than its base read as two pieces (a mistake): top now 95% of the base, one solid.
- **Round 4 (07 Dec), done:** Sam: steak bakes and sausage rolls "don't look like the items": now lofted shaded solids (places_shop._pastry): roll a round orange-glazed log with slashes, pale flaky sides, meat ends, spaced on the tray; bake a wide puffed pillow pinched at the ends, scores. Sam: "continue the work in a separate chat" (opened at the end of chat 4).
- **Round 5 (07 Dec), done:** Sam ("Great" on the pastries) then: seating-side bakes in the wrong order (far doughnuts over near ones: rows drawn back to front for the counter side only; a mistake): places_shop._bakes now sorts every bake far to near from the lens; ring holes larger.
- **Round 6 (07 Dec), done:** Sam "Are those the shapes of donuts?": no, pucks with a dot (a mistake); ring doughnuts are now true shaded rings (places_shop._torus: rounded sides, open hole, pale fryer band, sugar), drawn far to near.
- **Sam: "Perfect" on the shop (seventh version, 07 Dec).** Sam asked how to get that accuracy first time. Proposed (awaiting his Y): a tool that, for every new prop kind, refuses to draw it without its own reference photo, and draws it alone, close up, from every camera that sees it, beside the photo, before any picture goes to Sam.
- **Needs Sam:** his word on the shot board.
- **Next:** FIRST the prop sheet tool Sam said Y to (his open rule request, the line above) (a process job, costed apart; chat 5 made no new prop kinds). Then Sam's notes on the board; then the moves (acting list): talking and eyelines, the robber's grabbing loop (touching tool, rehearsal clip first, rule 8), the employee's work loop, his walk out; then the first animatic (offer it first). Read: guides/job-packs.md Build.
- **Branches named:** claude/wizardly-fermi-27yl91 (old plainwords log); freeze/huangderful, freeze/dwpd, freeze/patriots5, freeze/patriots5+patriots5-story, freeze/disgraced (finished films kept frozen): not merged, on purpose.
- **Cost:** chat 4 about 1.9% of a week (the cost watch's figure); chat 5: the session record gave no cost figure (get_session had no usage), not recorded.

## Kit found at the start
(kitfilm begin, 07 Dec: the catalogue's best rows per brief line; the face tool per real person filed under references/faces; a row is KNOWN only once a person checks it)
- no brief checklist in the notes yet: write it, then `python3 source/kitfilm.py lookups coplifting`
## The brief as a checklist (CLAUDE.md, 18 Oct): every detail of Sam's brief and notes, ticked before the first animatic
| # | from the brief or a note (copied word for word) | done? |
|---|------|------|
| 1 | Title: Coplifting |  |
| 2 | Real event: an epidemic of unchecked shoplifting on British high streets that the police struggle to control |  |
| 3 | Joke: police attend reports of shoplifting at a Greggs and show a total inability to help |  |
| 4 | Joke style: deadpan |  |
| 5 | Greggs Assistant Manager: white, 45, straw-coloured straight hair, willowy, professional, exasperated but totally used to being robbed |  |
| 6 | Greggs employee: 19, black, female, stressed in the background making coffees, taking trays out the holding oven, attending to her tasks |  |
| 7 | Officer 1: male, thirties, white, a bit rotund and thick set. Evasive |  |
| 8 | Officer 2: male, thirties, Middle Eastern, bearded. Also evasive |  |
| 9 | Robber: male, fifties, pale skin, creased lines on his face (years on the street, alcohol), black hoodie, large bag for life, constantly scowling and mean looking |  |
| 10 | Shot style: straight on from different sides of the Greggs counter |  |
| 11 | Side A faces the manager and the background employee |  |
| 12 | Side B faces the seating area, the cops, and the product fridge |  |
| 13 | 180 automatically every time the relevant side speaks |  |
| 14 | From 'Oh look, he's back': as we jump back to the cops, the robber grabs sandwiches, drink bottles, baguettes, salad boxes out of the product fridge and dumps them into a bag for life |  |
| 15 | The police pay no notice |  |
| 16 | The robber finally stops and walks away during the final lines |  |
| 17 | Cop 1: Hey, we heard there was, uh, a robbery. |  |
| 18 | M: Four hours ago. |  |
| 19 | Cop 2: That’s nuts. |  |
| 20 | Cop 1: Tell us about it. |  |
| 21 | M: It’s the usual guy. |  |
| 22 | Cop 1: What guy? |  |
| 23 | Cop 2: Yeah, what guy? |  |
| 24 | M: The one who does this every day. |  |
| 25 | Cop 1: *quietly astounded* Every day? |  |
| 26 | Cop 2: wow, that must…suck! |  |
| 27 | M: Yeah. It does. |  |
| 28 | Cop 1: Huge bummer. |  |
| 29 | Cop 2: So what’s he look like. |  |
| 30 | M: Same as last time I called you. Which was yesterday. |  |
| 31 | Cop 1: Yesterday… |  |
| 32 | Cop 2: No…I would recall that… |  |
| 33 | M: and the day before. |  |
| 34 | Cop 1: No way. |  |
| 35 | M: Every day for months. *eyes drifting* Oh look, he’s back. |  |
| 36 | Cop 2: You got any CCTV of this guy. |  |
| 37 | M: So much. |  |
| 38 | Cop 1: Damn, you should show that to someone. |  |
| 39 | Cop 2: Could help. |  |
| 40 | Cop 1: Help someone find him. |  |
| 41 | Cop 2: Someone should definitely stop this guy. |  |
| 42 | M: He’s right there. |  |
| 43 | Cop 1: Like, right behind us? |  |
| 44 | Cop 2: That’s crazy. |  |
| 45 | Cop 1: So crazy. |  |
| 46 | Cop 2: God, it is a scourge, you know. An absolute scourge. |  |
| 47 | Cop 1: I hate that this is happening to you and I just want you to know that we think it…super sucks. |  |
| 48 | Cop 2: Big sucks. |  |

## Kit found at the start (the full rows: notes/archive/coplifting-notes.md; the methods below carry what to use)

## Methods for this film (read before planning)
(methods.py at the film's start: the proven way for each kind of thing this film has; plan every person, place and move with these; a NO PROVEN WAY line is practised first or said to Sam plainly)
- Hair, short (swept, back, side parting): any real or invented person (brief: "hair"): one solid 3D haircut round the head, every view (front too) cut from it; name the signature traits from the photos first; show Sam three versions pushed by different amounts. Tool: hair3d.py (CUTS, draw); hairfit.cut_points, hairfit.bare_patches; the guard hair3d.flat_hair. Not: flat hair pieces per view nudged by eye (Jensen Huang v1: "clearly the wrong tool"; Open Wounds 2, 3, 4). Proof: rule 97; kittest tipped_hair_kept.
- Sitting (chair, bench, bed, car), standing up, sitting down (brief: "seat"): the sitting kit's measured seats and moves; R7's lower body (lap, knee, bum); every straight edge he sits on named in LEVEL_PIECES so it reads level both sides. Tool: sitting.py (Seat, Desk, pose, stand_up, sit_down); moves.seated; levelcheck.py. Not: hand-built legs per shot (DWP'd 3, twice); the bed's edge stepping down beside him (The Patriot 5, 23). Proof: kittest straight_edges_read_level.
- Anyone seen from behind (or three-quarter behind) (brief: "back to"): the turned head's back view (the neck flares into the shoulders, views.BACK_NECK); the hair's back cut from the same solid haircut; only poses that read from behind (rule 64). Tool: turnhead.py (back view); views.back_neck; hair3d / bob3d; moves.READS_FROM_BEHIND. Not: a long thin stalk of neck (The Patriot 5 shot 6, close behind Danny); a pose that reads only from the front. Proof: kittest back_neck_flares.
- One person touching another, or a hand on a thing (brief: "grab"): the touching tool on the other person's own drawing (or the thing's), never pasted by a film's own code; a touch it can't do yet is said to Sam plainly. Tool: touching.py (Placed, spot, reach, check); figure.HAND grip. Not: a hand floating on Barlow's chest (Huang-derful 27). Proof: rule 98; kittests touching_lands_on_things, touching_lands_or_refuses.

## Shots (from Sam's shot style: a cut every time the other side of the counter speaks; 19 shots)
Camera A (shop floor side, straight on at the counter): the manager behind the counter, the employee working behind her (coffee machine, holding oven), the back wall and menu boards.
Camera B (behind the counter, straight on out): the two cops side by side at the counter, the seating area behind them, the street window and door, the product fridge.
| shot | side | brief lines | robber |
|---|---|---|---|
| 1 | B | 17 | - |
| 2 | A | 18 | - |
| 3 | B | 19-20 | - |
| 4 | A | 21 | - |
| 5 | B | 22-23 | - |
| 6 | A | 24 | - |
| 7 | B | 25-26 | - |
| 8 | A | 27 | - |
| 9 | B | 28-29 | - |
| 10 | A | 30 | - |
| 11 | B | 31-32 | - |
| 12 | A | 33 | - |
| 13 | B | 34 | - |
| 14 | A | 35 (eyes drift past the cops: "Oh look, he's back") | - |
| 15 | B | 36 | grabbing at the fridge, filling the bag |
| 16 | A | 37 | - |
| 17 | B | 38-41 | still grabbing |
| 18 | A | 42 ("He's right there") | - |
| 19 | B | 43-48 | stops after "That's crazy", walks out the door during the last lines |

## Plan extras (rules 24-26, 54, 55)
Unmeasured: none; every row is priced from the nearest past film (Disgraced 20.7%, DWP'd 24.7%, both five-ish invented or real people in one place).

| thing, build or risky move | KNOWN (where) or NEW | why | stage | estimate (% of a week) | measured from | spent |
|---|---|---|---|---|---|---|
| Manager, employee, two cops, robber (invented faces) | KNOWN: people kit (people.py), woman's build, boxed beard | no likeness work | cast | 1.5 | Disgraced cast | |
| Police uniform | KNOWN-ish: Met officers in source/power_crime_cast.py, moved into the people kit | hi-vis over black | cast | 0.5 | Disgraced cast | chat 3 (cast, all rows): 2.0 |
| Black hoodie with hood up | NEW | hood is a new garment, front and side | cast | 1 | Disgraced cast | |
| Greggs uniform, bag for life | NEW | flat parts on the people kit; bag fills up | cast | 1 | Disgraced cast | |
| The Greggs shop: two flat paintings (counter side, seating side) with fridge, coffee machine, holding oven | NEW | one plan in metres, one painting per camera | sets | 4 | DWP'd sets | |
| Shot board | KNOWN: rough.py board | | board | 1 | DWP'd board | |
| Robber grabbing from the fridge into the bag, on a loop; walking out | NEW move (touching tool, hand on a thing); walk KNOWN | rehearsal clip first (rule 8) | moves | 2.5 | DWP'd moves | |
| Employee's work loop (coffee, trays from the oven) | NEW move (touching tool) | rehearsal clip first | moves | 1.5 | DWP'd moves | |
| Talking, the 180 cuts, eyelines | KNOWN: acting kit | | moves | 1 | DWP'd moves | |
| First animatic | | | animatic1 | 1.5 | DWP'd | |
| Notes rounds (two) | | | round | 3.5 | Disgraced | |
| Final | | | final | 1 | Disgraced | |

Total about 20% of a week: over the 15% aim (the shop, the robber's grabbing and the employee's work are all new). Told to Sam.

## Staging picks (made for Sam, said in the plan message)
- Camera A is a clean single on the manager (no cops' shoulders in frame); camera B holds both cops.
- The fridge stands against the side wall behind the cops, so the robber is side-on and his scowl shows.
- The cops never turn round, even on "right behind us?" (deadpan).
- The seating area is empty: no other customers.
- No sound effects or music (voices only), unless Sam asks.

## The acting list (rule 74; written from the agreed beat sheet, 07 Dec; every feeling and gesture from the passed set)
Camera A: a single on the manager (her flat face is the joke). Camera B: both officers side by side (their faces and
the robber behind them together are the joke). Slight faces only where the face is over about 100 dots tall on the
phone (checked on the shot board; otherwise "clear", acting-set rule).

| line | who | shot and why | face | body | lands on |
|---|---|---|---|---|---|
| 17 "Hey, we heard there was, uh, a robbery." | Officer 1 | B: setup, both officers | curious slight; eyes on her | hands on his belt, still; a small head tilt | "uh" (tilt) |
| 17 (listening) | Officer 2 | B | bored slight; eyes on her | still | - |
| 18 "Four hours ago." | Manager | A: the flatness is the joke | bored slight (lids a third down, flat brows); eyes on them | still, hands on the counter | none: no move at all |
| 18 (behind her) | Employee | A, background | irritated slight (lips pressed: stressed) | the work loop: coffee machine, trays from the oven; never looks up | - |
| 19 "That's nuts." | Officer 2 | B | sincere slight | a small head shake | "nuts" |
| 20 "Tell us about it." | Officer 1 | B | sincere slight, eyes on Officer 2 then her | a slow nod, agreeing | "about" |
| 21 "It's the usual guy." | Manager | A | bored slight | still; one slow blink | "usual" (blink) |
| 22 "What guy?" | Officer 1 | B | curious slight | head tilt | "guy" |
| 23 "Yeah, what guy?" | Officer 2 | B | curious slight | the same head tilt, a beat after Officer 1's | "what" |
| 24 "The one who does this every day." | Manager | A | bored slight, eyes steady on them | still | "every day" (slow blink) |
| 25 "Every day?" | Officer 1 | B | startled slight (brows up, a blink, small widening of the eyes), settles | head pulls back a touch | "day" |
| 26 "Wow, that must... suck!" | Officer 2 | B | curious slight while searching, then proud slight | a nod, pleased | "suck" |
| 27 "Yeah. It does." | Manager | A | bored slight | no movement at all | - |
| 28 "Huge bummer." | Officer 1 | B | sincere slight | a small head shake | "bummer" |
| 29 "So what's he look like." | Officer 2 | B | bored slight (lazy), no notebook | thumbs in his vest | - |
| 30 "Same as last time I called you. Which was yesterday." | Manager | A | bored slight; exasperated slight (eyes close for a beat) | still | "yesterday" (eyes close) |
| 31 "Yesterday..." | Officer 1 | B | sheepish slight: eyes slide away from her | a small shift of weight | "Yesterday" |
| 32 "No... I would recall that..." | Officer 2 | B | sheepish slight, eyes away | a small head shake | "recall" |
| 33 "And the day before." | Manager | A | bored slight | still | - |
| 34 "No way." | Officer 1 | B | startled slight (the same as line 25) | head pulls back a touch | "way" |
| 35 "Every day for months. Oh look, he's back." | Manager | A | bored slight; eyes drift past the officers' shoulders to the door and fridge | head stays still: only the eyes move | "Oh" (eyes go) |
| 36 "You got any CCTV of this guy." | Officer 2 | B: the robber in plain sight behind them | proud slight | lean in | "CCTV" |
| 36 (behind them) | Robber | B | irritated clear (narrowed lids, brows down: the scowl), never looks at the police | grabbing from the fridge into the bag, unhurried | - |
| 37 "So much." | Manager | A | defeated slight | a sigh first (the breath out), then the line | "So" |
| 38 "Damn, you should show that to someone." | Officer 1 | B, robber still grabbing | sincere slight | palms up | "someone" |
| 39 "Could help." | Officer 2 | B | sincere slight | a nod | "help" |
| 40 "Help someone find him." | Officer 1 | B | sincere slight | a nod | "find" |
| 41 "Someone should definitely stop this guy." | Officer 2 | B | sincere clear | a firm nod | "definitely" |
| 42 "He's right there." | Manager | A | bored slight; eyes on the robber, not on them | a small nod towards him | "there" |
| 43 "Like, right behind us?" | Officer 1 | B | curious slight; eyes stay on her | no head turn (deadpan, staging pick) | "behind" |
| 44 "That's crazy." | Officer 2 | B | curious slight | a small head shake | "crazy" |
| 44-48 (behind them) | Robber | B | irritated clear | stops grabbing after "That's crazy", lifts the full bag, walks out of the door behind them | "That's crazy" (stops) |
| 45 "So crazy." | Officer 1 | B | sincere slight | a nod | "crazy" |
| 46 "God, it is a scourge, you know. An absolute scourge." | Officer 2 | B | sincere clear | a slow head shake | "scourge" (both) |
| 47 "I hate that this is happening to you, and I just want you to know that we think it... super sucks." | Officer 1 | B | sincere clear | hand to chest | "know" (hand), "super" |
| 48 "Big sucks." | Officer 2 | B | sincere clear | a nod | "Big" |
| every B shot (listening) | the other officer | B | the speaker's feeling, one strength lower | still, small breathing only | - |

Questions before writing it: none needed; the agreed beat sheet settled every line's tone (resigned manager; kind, useless officers).
Acting notes sent to Sam: 07 Dec

## Sam's answers to the plan (07 Dec)
- 1: manager's hair tied back or long (option 2): needs learning first (no proven way for long hair or a ponytail). Pick: a low ponytail, tied back, as a food worker would; practise the solid ponytail on her and show Sam three versions.
- 2: employee's hair in braids up in a bun (option 2): needs learning first; practise and show three versions.
- 3: robber's hood DOWN. Pick: short, thinning, greasy grey-brown hair (proven short haircut) with grey stubble.
- 4: Y, about 20% (now 22% with the two hair lessons).
- 5: Y: the 19 shots and the staging picks are locked.
- 6: "Explain more": answered in the next reply; nothing changed.
Beat sheet sent to Sam: 07 Dec (notes/coplifting-beats.md).

Beat sheet agreed by Sam: 07 Dec (choice, not a mistake: keep the manager resigned and tired throughout; her lines changed to match).

Cost line (recorded every handover; shown to Sam only on a problem): film so far 9.11% of a week (2026-12-07)
