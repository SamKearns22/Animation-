# Notes for Coplifting (one file, numbered; mark each done as it is fixed)

## Where things stand (the ONE handover, 15 lines at most)
- **Rules that bite next:** 41, 89, 24 (cost: film about 6.5% so far of the 22% plan), 3 (benchmark goes into the film code), Right first time 1.
- **Done:** plan chat 1 (beat sheet, 19 shots locked, 22% Y); chat 2: acting list, hairstyles, builds; chat 3: cast picture (Sam: "These are good", stubble added).
- **Done (chat 4, 07 Dec):** the Greggs shop: ONE plan in story/coplifting-places.txt (`## plan` block, new in places.py: shared plan pieces, every view draws them) with cameras side_a (at 0.27 4.4, facing 0) and side_b (at 0 7.6, facing 180). New plan kinds in source/places_shop.py: shop front (street through glass, door `open`), display counter, back counter, till, coffee machine, holding oven (`open`, `trays`), menu screen, coffee shelf, logo, chiller (`gone`, `chiller_items` for the robber's grabs), cafe table/chair, ceiling dome (light/cctv), floor tiles, slats. places.turned_order: a room now paints before what stands in it (kitsaved places unchanged). Picture sent: animations/coplifting/greggs-shop.jpg. Critique r0 hunts 1-2 done, `fixed`; left open (named): menu screens without photos, plain coffee machines, fridge small at B's frame edge (locked side wall), scale, till boxes.
- **Done (chat 5, 07 Dec):** source/coplifting.py (BENCHMARK in it, rule 3): `frame(view, stand)` draws a view with the cast standing (places.paint_with far to near by the lens); STAND on the plan (manager behind the till, employee at coffee machine one, officers at the counter 5.45, robber at the fridge 2.75); LINES on stand-in times (2.6 words/s), the 19 SHOTS (SHOT_VIEW), beats T, stand_at(t), picture(t). Kit fixes (turned cameras): places.turned_order sorts people WITH the pieces (paint_with: an actor given a plan box, (depth, draw, box), places._slot_actors); _behind gives no order to two boxes the lens sits between (a chair -> ceiling dome -> side wall chain had painted the seating wall over the window tables since chat 4); keys skip rooms, surfaces and pieces behind the lens; cover.py: a moved lens's piece depths are its own distances (not the plan's), and glass cases (GLAZED) excuse a person showing through them. Clipping check clean at 2.0 4.7 40.6 54.2 64.0. story/coplifting-board.txt; board sent (animations/coplifting/shot-board.jpg). Camera A is taken from where the officers stand (the clean single Sam agreed), so they are not drawn in it. The robber in B: small, his hand at the fridge right on the app-safe edge (x 900): the best this fridge place allows (told Sam).
- **The shop (Sam's notes rounds 1-7, 07 Dec), done:** bakes from Greggs' own photos, baguettes from Sam's photo, pastries lofted, doughnuts true rings, far-to-near order; Sam: "Perfect" (seventh version). Each round in full: notes/archive/coplifting-notes.md.
- **Sam: "Override the board and continue building the film" (07 Dec, chat 5):** board passed by his Override. His check: the employee never moves on the board (a gap, not a choice): give her a round in the 9 counter-side shots (coffee machine, holding oven tray, back) in stand_at(t), then her work moves. Her round: done in chat 6; her work moves still to come.
- **Done (chat 6, 07 Dec):** (1) the prop sheet rule Sam said Y to: rule 100, source/propsheet.py (photo register references/props.txt; kinds from before the rule free: references/props-before.txt; sheets notes/props/FILM/; the kit refuses a new kind with no photo; the send step refuses a picture while a new kind lacks its looked-at sheet; kittest prop_sheet_rule; a kind's `items`/`focus`, `only` draws one bake or product alone). Process work. All 28 shop sheets drawn as its first use. (2) Sam's board note: the employee's round (EMP_ROUND: coffee 0.85, worktop 0.05, oven -0.55, all at depth 7.55; a different task each counter-side shot, walks seen in 6, 10, 14; coffee spot 1.0 -> 0.85 so her head clears the app's buttons). (3) The acting: story/coplifting-moves.txt (rows r17-r48 = the brief's rows; coplifting.ACT_SPAN; faces and gestures from the passed set; eyes by focus keys; officers' hands at the belt); `acting.py check coplifting` clean. Kit fixes: actingset.face_at (a gesture's blink after its first key crashed: startle), cover.unseen (the acting kit's hidden measuring figure was counted as a person in the picture), acting check counts gestures and slow blinks as moves. Clipping and app-edge checks clean at 12 acting moments.
- **Done (chat 7, 07 Dec):** (1) the two kit tests: chat 6 did NOT cause it (same on 9f85ba73); the pose gallery set the drawing size (B.SS) to 1 and never put it back: restored after it, the two tests pin B.SS = 2; its own red (rule 41's shoulder line on 'phone, reading' and 'palm open', three-quarter) is from 3 Dec, marked known 7 days, not this film's poses. (2) The robber's grabbing: source/coplifting_grab.py (GRABS: 10 products, sandwiches, drinks, two loaves, two salads with a 38-degree bend; CYCLE 1.7 s from T['grab'] to T['crazy']; the bag up in his near hand, filling); coplifting.robber_pose (touching.reach on places_shop.chiller_grip; check_thing after each frame; his scowl from coplifting_cast.FACE now in the film too); the chiller's `gone` set per frame in every view; places_shop: one loaf at a time out of a basket (LOAF_GONE). Answered Sam's 16:27 question (why Opus high): the Build pack says high for new things (this chat's new move); medium from a clear plan.
- **Rehearsal clips sent:** 07 Dec, animations/coplifting-rehearsal-grab.mp4: round 1 (slow) got Sam's notes: "more pacey ... really forceful"; the bottle "suddenly appears in his hand. It's not one of the objects that's before him"; the salad "just disappears mid-air"; "use his palm to shove into the bag". Round 2 sent (44.4-48.6 s, five grabs): fixed in the tools. Why it failed (Sam asked, for future work): (1) places.paint_with kept its pieces with the settings read at the first frame, so the fridge's `gone` never reached the picture: the shelves never emptied and the product in his hand was a second copy (fix: Piece.fresh, kittest piece_setting_changes_over_time); (2) the products were picked by his reach only, nearest his far hand first, which in camera B are hidden behind his own body (fix: coplifting_grab.plan_grabs refuses a product that shows under SEEN dots or that the touching tool says he cannot reach); (3) the product was dropped above the bag's rim (fix: drawn before the bag, shoved below the rim by the flat hand, so the bag's front hides it going in); (4) the carried loaf was a different picture from the basket's (fix: the basket's own _baguette in his hand). Pace: CYCLE 0.8 s, snap reach, a lunge (LUNGE 18, at most MAX_BEND 45), yank, palm shove, the bag dipping (JOLT); 21 grabs (GRABS frozen from plan_grabs); STAND robber x -1.38 -> -1.45 (in reach). Critique r2: left open: at 46.4 s his hand on the top-shelf drink is hidden behind his own head; the bag hangs low; the bend reads as leaning over the rail; his face turns from the fridge in the bend.
- **Next:** Sam's view on round 2; then the employee's work moves (coffee, a tray out of the holding oven: `open`/`trays`), rehearsal clip first; his walk out of the door (a gait, not the slide; the bag full at his side); the manager's hands on the counter; head life with Sam's takes; then offer the first rough test cut (animatic) and wait for his yes. Read: guides/job-packs.md Build.
- **Open rule requests:** none (the prop sheet request is now rule 100).
- **Branches named:** claude/wizardly-fermi-27yl91 (old plainwords log); freeze/huangderful, freeze/dwpd, freeze/patriots5, freeze/patriots5+patriots5-story, freeze/disgraced (finished films kept frozen): not merged, on purpose.
- **Cost:** chat 4 about 1.9% of a week; chat 5 not recorded; chat 6 about 2.2% (the cost watch's figure; the automatic ledger line said 2.02% mid-chat; the session record gives no dollar figure, so no appcost line). The prop sheet tool is process work, the rest film work.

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
| 49 | Planning: the riskiest moves as 2-3 s clips, a "Rehearsal clips sent:" line (rule 8) |  |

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
| 17 "Hey, we heard there was, uh, a robbery." | Officer 1 | B (shot 1): setup, both officers | curious slight; eyes on her | hands on his belt, still; a small head tilt | "uh" (tilt) |
| 17 (listening) | Officer 2 | B (shot 1) | bored slight; eyes on her | still | - |
| 18 "Four hours ago." | Manager | A (shot 2): the flatness is the joke | bored slight (lids a third down, flat brows); eyes on them | still, hands on the counter | none: no move at all |
| 18 (behind her) | Employee | A (shot 2), background | irritated slight (lips pressed: stressed) | the work loop: coffee machine, trays from the oven; never looks up | - |
| 19 "That's nuts." | Officer 2 | B (shot 3) | sincere slight | a small head shake | "nuts" |
| 20 "Tell us about it." | Officer 1 | B (shot 3) | sincere slight, eyes on Officer 2 then her | a slow nod, agreeing | "about" |
| 21 "It's the usual guy." | Manager | A (shot 4) | bored slight | still; one slow blink | "usual" (blink) |
| 22 "What guy?" | Officer 1 | B (shot 5) | curious slight | head tilt | "guy" |
| 23 "Yeah, what guy?" | Officer 2 | B (shot 5) | curious slight | the same head tilt, a beat after Officer 1's | "what" |
| 24 "The one who does this every day." | Manager | A (shot 6) | bored slight, eyes steady on them | still | "every day" (slow blink) |
| 25 "Every day?" | Officer 1 | B (shot 7) | startled slight (brows up, a blink, small widening of the eyes), settles | head pulls back a touch | "day" |
| 26 "Wow, that must... suck!" | Officer 2 | B (shot 7) | curious slight while searching, then proud slight | a nod, pleased | "suck" |
| 27 "Yeah. It does." | Manager | A (shot 8) | bored slight | no movement at all | - |
| 28 "Huge bummer." | Officer 1 | B (shot 9) | sincere slight | a small head shake | "bummer" |
| 29 "So what's he look like." | Officer 2 | B (shot 9) | bored slight (lazy), no notebook | thumbs in his vest | - |
| 30 "Same as last time I called you. Which was yesterday." | Manager | A (shot 10) | bored slight; exasperated slight (eyes close for a beat) | still | "yesterday" (eyes close) |
| 31 "Yesterday..." | Officer 1 | B (shot 11) | sheepish slight: eyes slide away from her | a small shift of weight | "Yesterday" |
| 32 "No... I would recall that..." | Officer 2 | B (shot 11) | sheepish slight, eyes away | a small head shake | "recall" |
| 33 "And the day before." | Manager | A (shot 12) | bored slight | still | - |
| 34 "No way." | Officer 1 | B (shot 13) | startled slight (the same as line 25) | head pulls back a touch | "way" |
| 35 "Every day for months. Oh look, he's back." | Manager | A (shot 14) | bored slight; eyes drift past the officers' shoulders to the door and fridge | head stays still: only the eyes move | "Oh" (eyes go) |
| 36 "You got any CCTV of this guy." | Officer 2 | B (shot 15): the robber in plain sight behind them | proud slight | lean in | "CCTV" |
| 36 (behind them) | Robber | B (shot 15) | irritated clear (narrowed lids, brows down: the scowl), never looks at the police | grabbing from the fridge into the bag, unhurried | - |
| 37 "So much." | Manager | A (shot 16) | defeated slight | a sigh first (the breath out), then the line | "So" |
| 38 "Damn, you should show that to someone." | Officer 1 | B (shot 17), robber still grabbing | sincere slight | palms up | "someone" |
| 39 "Could help." | Officer 2 | B (shot 17) | sincere slight | a nod | "help" |
| 40 "Help someone find him." | Officer 1 | B (shot 17) | sincere slight | a nod | "find" |
| 41 "Someone should definitely stop this guy." | Officer 2 | B (shot 17) | sincere clear | a firm nod | "definitely" |
| 42 "He's right there." | Manager | A (shot 18) | bored slight; eyes on the robber, not on them | a small nod towards him | "there" |
| 43 "Like, right behind us?" | Officer 1 | B (shot 19) | curious slight; eyes stay on her | no head turn (deadpan, staging pick) | "behind" |
| 44 "That's crazy." | Officer 2 | B (shot 19) | curious slight | a small head shake | "crazy" |
| 44-48 (behind them) | Robber | B (shot 19) | irritated clear | stops grabbing after "That's crazy", lifts the full bag, walks out of the door behind them | "That's crazy" (stops) |
| 45 "So crazy." | Officer 1 | B (shot 19) | sincere slight | a nod | "crazy" |
| 46 "God, it is a scourge, you know. An absolute scourge." | Officer 2 | B (shot 19) | sincere clear | a slow head shake | "scourge" (both) |
| 47 "I hate that this is happening to you, and I just want you to know that we think it... super sucks." | Officer 1 | B (shot 19) | sincere clear | hand to chest | "know" (hand), "super" |
| 48 "Big sucks." | Officer 2 | B (shot 19) | sincere clear | a nod | "Big" |
| every B shot (listening) | the other officer | B (shots 1, 3, 5, 7, 9, 11, 13, 15, 17, 19) | the speaker's feeling, one strength lower | still, small breathing only | - |

Questions before writing it: none needed; the agreed beat sheet settled every line's tone (resigned manager; kind, useless officers).
Acting notes sent to Sam: 07 Dec


(Sam's answers to the plan, 07 Dec: moved to notes/archive/coplifting-notes.md in chat 5.)

Cost line (recorded every handover; shown to Sam only on a problem): film so far 14.02% of a week (2026-12-07)
