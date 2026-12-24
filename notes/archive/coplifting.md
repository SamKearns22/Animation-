- **Posted (19 Dec, results logged):** posted Fri 18 Dec 5:19pm; 15.8K TikTok and 32.9K Instagram views in 21 h (story/metrics.md, 19 Dec). Listed as posted in films.json (save e9ea63a); its bookmark branch freeze/coplifting was not pushed (auto mode refused a push outside this chat's branch; the shallow clone also stops freeze.py tag at film/dam): next chat with permission runs freeze.py tag --push. The three NOT READY build flags (camera for each shot, clipping distance for officer1/officer2, object permanence) are answered: the film is finished and posted, nothing more is drawn for it.
- **Ceiling cameras fix (Sonnet, 18 Dec, Sam Y):** domes were painted under the tile joints (places._box3 now hangs a ceiling dome below the ceiling; kittest dome_painted_over_the_ceiling_tiles). animations/coplifting.mp4 redrawn in full (6.3 MB, 51.8 s), both views looked at. Checks: same false LAYER flag at 26.75 s (officer 1 hand is in front); critique (rule 89) not run.
- **Final render (Sonnet, 17 Dec):** animations/coplifting.mp4 (6.3 MB, 51.8 s) made from a full-size clean render; Hook Text "Attending A Shoplifting Call Out" (Sam 17 Dec) at y 330 on the ceiling, clear of faces. Checks: one solid-room LAYER flag at 26.75 s (officer 2 thigh over officer 1 hand) looked at: his hand is drawn in front, false. Awaiting Sam: post it, then add to freeze films.json.
# Notes for Coplifting (one file, numbered; mark each done as it is fixed)

## Where things stand (the ONE handover, 15 lines at most; the earlier ones: notes/archive/coplifting-handovers.md)
- **Story post (20 Dec, Sam):** animations/coplifting-story.jpg (still, 1080x1920): the opening shot at 0.3 s, no subtitles, drawn from the saved copy e9ea63a72 with the paper look; Sam's text in cranberry lettering on the ceiling ("First 100k Video / Thank u shoplifters & Greggs staff I owe u everything"): source/coplifting_story.py. Sent.
- **Rules that bite next:** 93 (send what a check flagged only with a Checks: line), 89 (critique before a send), Right first time 3 (look at faces at phone size AND full size).
- **Done (acting chat, 10 Dec, session_01U3pKQzdPdUSwWy7qvjrur1, Opus):** Sam's note "fix the expression acting ... some parts not appropriate or too much". (1) acting.deadpan / DEADPAN: a film side's 'deadpan' dict tones every passed feeling down to half a slight, listeners to plain, the mood's sideways eye drift off, talking mouths to 0.6 (mouths._Scaled via sp['talk_scale']); Coplifting's _acting_side sets it. Looked at face boxes (17, 18, 24.6, 28, 40, 47.7 s): calmer. (2) the cops' nods/shakes cut to the landing ones (story/coplifting-moves.txt; kept: nod "definitely", shake "scourge", hand to chest, palms up, lean in; manager's nod "there" and sigh). Kit tests reaching acting.person and mouths pass (7). Picture sent: review/coplifting-acting-plan.jpg.
- **Done (Sonnet, 10 Dec):** animatic 6 made (every shot redrawn, 53 s), finished: animations/coplifting-animatic6.mp4; faces looked at at 17.7, 23.6, 40 s (review/coplifting-animatic6-faces.png): plain, none pleading or grinning. Clipping check had 2 false LAYER calls (26.75, 28.0 s: officer 1's hand IS drawn in front); world.layered now tests at the hand's drawn dots (kittest layer passes). Picture checks left 57 lines unanswered (HANDS 29, LOOKS 13, PROP TURN 6, CUT 5, MOUTH 3, FACING 1: source/data/coplifting-picture-checks.txt). Critique (rule 89) NOT run: needs critique.py pack + the critic helper.
- **Done (Sonnet, 11 Dec):** Sam's notes 10 Dec both fixed and rendered: animatic 7 = animations/coplifting-animatic7.mp4 (sent). (1) manager's sigh gone (moves r37). (2) far ear pop: faces.ears(turn) / sp['_ear_turn'] set in views_d before the front head; far ear narrows to nothing over the last 22.5 deg of the front drawing; kittest far_ear_fades_before_the_swap passes; head sheet looked at (manager). Not seen in the film itself (her turn is eyes-only in the crops looked at). Checks: clipping, solid room, body clean; picture checks left 57 lines unanswered; critique (rule 89) not run.
- **Sam's notes 14 Dec (on animatic 7):** (1) the head turn at "Tell us about it" doesn't work: looks are the focus SLIDE (features slide inside a face-on head; hair, ears, outline stay), not a turn. Asked Sam 1 (real turned drawing for looks, far ear fading: kit change, every character) or 2 (keep the slide): NOT answered. (2) her ear gone as she turns (image sent): REAL CAUSE found: the turning solid haircut (people_parts.solid_cut, HAIR_YAW) sweeps over the ear the turn reveals; the 11 Dec yaw fix did not touch this path. FIXED in people_parts.solid_cut: ears drawn again over the hair, kept behind the face edge; looked at manager focus -0.9..0.9 (/tmp sheet, both ears show). In animatic 8 (animations/coplifting-animatic8.mp4, sent): both her ears show at 34.9 and 35.3 s (looked, zoomed). Not checked on other cast with a solid cut. (2b) Sam 14 Dec answered 1: officer 1 keeps his eyes on the manager at 'Tell us about it' (moves r20 focus 0.1 only); looked 6.2-7.7 s: face stays front. The focus slide elsewhere (manager at 'Oh look', 34-37 s) is still a slide: Sam's question 1/2 about real head turns was not answered for those.
- **Kit change 17 Dec (uncanny guards, Sam's Y; notes/archive/acting-uncanny-analysis.md):** the 'scourge' head shake's pupils now ride with the face (no eyes-lead), seen from the next animatic; r36 lean in and r38 palms up written 'clear' (no change to the picture: the new check asks for a size on a slight face). acting check's other faults (rows 33/34 cut, r39/r40/r44/r45 lands, r47 'know') were there before and are unchanged.
- **Next (Sonnet):** Sam's answer 1 or 2; then redo the animatic (8) with the ear fix; look at the manager at 22-25 s and 34-37 s, and a kittest: a solid-cut person's two ears are drawn at every focus.
- Then: wait for Sam's notes on animatic 7; ask once more "other places in the acting?".
- **Still open from before (not this chat's):** robber's low-shelf chin on collar (critique r15-p1, P11); employee and manager shown THROUGH lines behind the counter 38-58 s; manager's hair turn not yet in a clip; cop 1's hand-over-lettering fix not in a clip; Sam's new dialogue (9 Dec) awaits his recordings (stand-in timing).
- **To do (Opus, later):** a kittest for acting.deadpan (halves a feeling, a listener plain, talk_scale shrinks the mouth) and a face_faults line flagging a deadpan film's face past the cap.
- **Needs Sam:** Q "other places you meant?" was asked twice, not answered: ask once more with the animatic.
- **Read:** the pack "Checks and animatic" in guides/job-packs.md.
- **Open rule requests:** none. **Cost:** this chat about 1.5% of a week.
- **For Claude:** acting.deadpan, DEADPAN, mouths._Scaled; coplifting._acting_side(deadpan=...).

## The brief as a checklist (CLAUDE.md, 18 Oct): every detail of Sam's brief and notes, ticked before the first animatic
| # | from the brief or a note (copied word for word) | done? |
|---|------|------|
| 1 | Title: Coplifting | Y (chat 13): the film's TITLE, COPLIFTING |
| 2 | Real event: an epidemic of unchecked shoplifting on British high streets that the police struggle to control | Y: the story (police can't stop a daily shoplifter); no caption claims a statistic |
| 3 | Joke: police attend reports of shoplifting at a Greggs and show a total inability to help | Y: the script word for word; officers answer the report while the robber fills his bag behind them |
| 4 | Joke style: deadpan | Y: every face from the 'slight' moods (bored, sincere, curious); no mugging |
| 5 | Greggs Assistant Manager: white, 45, straw-coloured straight hair, willowy, professional, exasperated but totally used to being robbed | Y: the cast picture Sam passed (chat 3, "These are good"); her navy polo, badge; still at the counter, her right palm on it (chat 13) |
| 6 | Greggs employee: 19, black, female, stressed in the background making coffees, taking trays out the holding oven, attending to her tasks | Y: her round behind the manager: coffee x4, the oven checks, tray out and set down (chat 8; Sam: "All good", head turn fixed chat 9) |
| 7 | Officer 1: male, thirties, white, a bit rotund and thick set. Evasive | Y: the passed cast picture (chat 3) |
| 8 | Officer 2: male, thirties, Middle Eastern, bearded. Also evasive | Y: the passed cast picture (chat 3) |
| 9 | Robber: male, fifties, pale skin, creased lines on his face (years on the street, alcohol), black hoodie, large bag for life, constantly scowling and mean looking | Y: the passed cast picture (stubble added chat 3); faded black hoodie (chat 10), bag for life |
| 10 | Shot style: straight on from different sides of the Greggs counter | Y: two locked cameras straight on, one each side of the counter (Sam locked 07 Dec) |
| 11 | Side A faces the manager and the background employee | Y: camera A: the manager, the employee behind her |
| 12 | Side B faces the seating area, the cops, and the product fridge | Y: camera B: the officers, the seating, the fridge (on the right wall, Sam 7 Dec) |
| 13 | 180 automatically every time the relevant side speaks | Y: a cut every time the other side speaks (19 shots, built from the script) |
| 14 | From 'Oh look, he's back': as we jump back to the cops, the robber grabs sandwiches, drink bottles, baguettes, salad boxes out of the product fridge and dumps them into a bag for life | Y: from "he's back" (shot 15 on) he takes sandwiches, bottles, baguettes and salad boxes into the bag (20 takes; grab clip sent) |
| 15 | The police pay no notice | Y: the officers' eyes stay on the manager all through (focus keys); no look round |
| 16 | The robber finally stops and walks away during the final lines | Y: he lowers the bag after "That's crazy" and walks out of the door during the last lines (walk-out clip sent) |
| 17 | Cop 1: Hey, we heard there was, uh, a robbery. | Y: in the film word for word (checked chat 13); stand-in timing until Sam records |
| 18 | M: Four hours ago. | Y: in the film word for word (checked chat 13); stand-in timing until Sam records |
| 19 | Cop 2: That’s nuts. | Y: in the film word for word (checked chat 13); stand-in timing until Sam records |
| 20 | Cop 1: Tell us about it. | Y: in the film word for word (checked chat 13); stand-in timing until Sam records |
| 21 | M: It’s the usual guy. | Y: in the film word for word (checked chat 13); stand-in timing until Sam records |
| 22 | Cop 1: What guy? | Y: in the film word for word (checked chat 13); stand-in timing until Sam records |
| 23 | Cop 2: Yeah, what guy? | Y: in the film word for word (checked chat 13); stand-in timing until Sam records |
| 24 | M: The one who does this every day. | Y: in the film word for word (checked chat 13); stand-in timing until Sam records |
| 25 | Cop 1: *quietly astounded* Every day? | CUT (Sam, 8 Dec: "jump straight to ... oh look, he's back"); kept in reserve/coplifting |
| 26 | Cop 2: wow, that must…suck! | CUT (Sam, 8 Dec: "jump straight to ... oh look, he's back"); kept in reserve/coplifting |
| 27 | M: Yeah. It does. | CUT (Sam, 8 Dec: "jump straight to ... oh look, he's back"); kept in reserve/coplifting |
| 28 | Cop 1: Huge bummer. | CUT (Sam, 8 Dec: "jump straight to ... oh look, he's back"); kept in reserve/coplifting |
| 29 | Cop 2: So what’s he look like. | CUT (Sam, 8 Dec: "jump straight to ... oh look, he's back"); kept in reserve/coplifting |
| 30 | M: Same as last time I called you. Which was yesterday. | CUT (Sam, 8 Dec: "jump straight to ... oh look, he's back"); kept in reserve/coplifting |
| 31 | Cop 1: Yesterday… | CUT (Sam, 8 Dec: "jump straight to ... oh look, he's back"); kept in reserve/coplifting |
| 32 | Cop 2: No…I would recall that… | CUT (Sam, 8 Dec: "jump straight to ... oh look, he's back"); kept in reserve/coplifting |
| 33 | M: and the day before. | CUT (Sam, 8 Dec: "jump straight to ... oh look, he's back"); kept in reserve/coplifting |
| 34 | Cop 1: No way. | CUT (Sam, 8 Dec: "jump straight to ... oh look, he's back"); kept in reserve/coplifting |
| 35 | M: Every day for months. *eyes drifting* Oh look, he’s back. | Y (8 Dec: "Every day for months." CUT, in reserve/coplifting; the rest kept): 'eyes drifting': her eyes slide off to the robber on "Oh" (moves r35) |
| 36 | Cop 2: You got any CCTV of this guy. | Y: in the film word for word (checked chat 13); stand-in timing until Sam records |
| 37 | M: So much. | Y: in the film word for word (checked chat 13); stand-in timing until Sam records |
| 38 | Cop 1: Damn, you should show that to someone. | Y: in the film word for word (checked chat 13); stand-in timing until Sam records |
| 39 | Cop 2: Could help. | Y: in the film word for word (checked chat 13); stand-in timing until Sam records |
| 40 | Cop 1: Help someone find him. | Y: in the film word for word (checked chat 13); stand-in timing until Sam records |
| 41 | Cop 2: Someone should definitely stop this guy. | Y: in the film word for word (checked chat 13); stand-in timing until Sam records |
| 42 | M: He’s right there. | Y: in the film word for word (checked chat 13); stand-in timing until Sam records |
| 43 | Cop 1: Like, right behind us? | Y: in the film word for word (checked chat 13); stand-in timing until Sam records |
| 44 | Cop 2: That’s crazy. | Y: in the film word for word (checked chat 13); stand-in timing until Sam records |
| 45 | Cop 1: So crazy. | Y: in the film word for word (checked chat 13); stand-in timing until Sam records |
| 46 | Cop 2: God, it is a scourge, you know. An absolute scourge. | Y: in the film word for word (checked chat 13); stand-in timing until Sam records |
| 47 | Cop 1: I hate that this is happening to you and I just want you to know that we think it…super sucks. | Y: in the film word for word (checked chat 13); stand-in timing until Sam records |
| 48 | Cop 2: Big sucks. | Y: in the film word for word (checked chat 13); stand-in timing until Sam records |
| 49 | Planning: the riskiest moves as 2-3 s clips, a "Rehearsal clips sent:" line (rule 8) | Y: rehearsal clips sent: the employee's work, grab, glance, walk-out (chats 8-12) |
| 50 | Planning: the general audit (each body alone; start from the template) |  |
| 51 | Planning: the PLAN of the world in metres, a camera per shot (rule 1) |  |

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

Cost line (recorded every handover; shown to Sam only on a problem): film so far 19.5% of a week (2026-12-07)
