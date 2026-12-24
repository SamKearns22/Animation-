# Clipping job (tool job; Sam, 24 Dec 2026): BUILT 24 Dec ("Follow and build your recommendations")

## What was built, and what it said when tried
- **Prevent:** `cover.nearest(img)`: every dot keeps its distance, so a further thing cannot be painted over a nearer one, whatever order the film draws in. On for every new film (`satire_template.picture`); a film without it is named.
- **Tell:** `source/flatsolid.py` turns a flat person into distances and solids; both checks get them by themselves, by the front door (`blocks_people.draw`) or any other route inside a `cover.person` (`cover.side_door`, `_found`).
- **Own body:** new check OWN in world.py: an arm sunk 11 cm or more in its owner's chest, or one that jumps from in front of the body to behind it between two pictures.
- **Mended on the way:** seen from behind, a hand on somebody's back vanished from one picture to the next in 45 of the 60 recorded moves drawn from behind (rechecked after on one person's 30: 5 still have a line); `blocks_flat._sides` makes the change only where the arm lies least over the body.
- **Cost:** about 0.4 s more a picture on the template (2.3 to 2.7 s; 1.4 s more before it was trimmed).
- **Steady lines** (`body.SMOOTH`): on for every new film, the 3D sets' pen (`burnham.Pen`) included; finished films keep theirs.
- **Tried:** staged faults 9 of 9 judged right (3 staged before the build: 1 caught); moves Sam passed: 180 (act, bout, pose, dance), 5,505 pictures, no false line; Dumbsday's flat film: 0 people placed before, now all but one a frame, 12 pictures, no false line left.

## What it still cannot see (a new way of drawing joins kittest clipping_seen_every_way first)
- The Commons' people: laid by the film's own cards, made in other processes. It says COULD NOT TEST; the Commons has its own dot-by-dot order and its own bench test.
- Crowds, dances and fights drawn on one sheet OUTSIDE a cover.person: named, not checked. Old-style (views.person) people get no OWN check: Patriot Christmas 34 (Santa's arm) itself would still be missed.
- Loose cloth, hair and long held things against their own holder. Side-on, the own-arm depth is not judged (a flat side view has none).
- Not yet tried on a new film's animatic: the first one is the real proof.

# The evidence and proposal, as written before the build

## Sam's words
- 24 Dec, 07:28: "Your kit performance updates have been very successful so far. Are there areas in this project still to work on in terms of quality/speed/cost improvements? What is ultracode setting and is it useful to us? What about organising our project internally, making it easier to search, understand and execute for yourself?"
- 24 Dec: "Follow and build your recommendations and then rerun the primary question": built below; the question answered again in the same chat. Ultracode (a setting that sends many helpers at every task): not for films, it uses the week faster.
- 24 Dec: "I certainly want to make sure our clipping comprehension, identification and fixing is as strong as it can possibly be as traditionally it's our most common problem."

- 24 Dec, on the proposal: "The clipping cure -- do we not already do this? You have said as much before". He is right in part: read this before building.
- 17 Dec (chat zxxpd3fs): "None of these tools should be opt-in, they should be being built from the screenplay and planning stage."

## What exists already: JOIN it, do not build it again
- cover.py (22 Nov), world.py (8 Dec), placed.py and the stage record (17 Dec, notes/archive/checks-from-the-start-plan.md), sets.draw_parts per_pixel (6 Dec; on only in huangderful_s4 and the commons files).
- Each was joined to one way of drawing; each new way (sets.Cam, props, now the flat people, 23 Dec) arrived unjoined. That is why clipping keeps coming back.
- **New here is only:** (a) the flat people joined; (b) per_pixel the default for new films, people included; (c) an arm through its owner's own clothes; (d) a kit test that stages clipping
  (notes/learn/clipping) on EVERY way of drawing people, props and sets, and is red for any the checks cannot see, so a new kit cannot arrive unjoined.

## Evidence (24 Dec)
- **Why it gets through, from the notes' own "why" columns:** the check was never told the thing existed, or saw a whole thing at ONE distance. Brexit 23.4 (wolves never recorded, four guests under one
  name), Huang-derful 41 (cash not named), 55 (a chair as one layer), Vetoed 7 (axe never recorded), Patriot Christmas 34 (an arm against its owner's own clothes: no check), Commons 27 (one distance for a whole MP).
- **Staged test on the new flat people:** `python3 notes/learn/clipping/run.py`. Wrong order: caught (cover). A hand inside someone's chest: nothing flagged. Standing inside a table: nothing flagged.
  world.py says "DID NOT RUN (no person could be placed in the room)"; cover and clipcheck say nothing at all, which reads as a pass.
- **Cause:** cover and world read people through `views.TAP` / views.person; the flat kit (blocks_flat, blocks_people.draw) never calls it. satire_template.scene gives `audit.simple` stand-ins, not the drawn pose.
- **What already works:** commons_flat (`reach`, `ahead`, `lay`): each dot of a person has its own distance and the room hides them dot by dot. Side-on people only; one film's code.

## Proposal (goes first inside step I, notes/cost-cutting-job.md: one engine for new films)
1. Prevent: the engine lays every person part, prop and set piece with a distance per dot (commons_flat's way, moved into blocks_people.draw), so a wrong order cannot be drawn.
2. Tell: blocks_people.draw hands its own joints to cover and world by itself, each arm apart from the body; anything drawn without a distance is named, never passed in silence.
3. Solid against solid: hand in body, body in furniture, prop in body, an arm through its owner's own clothes (owed since Patriot Christmas 34).
4. Prove on the saved notes above plus the staged test (prevents.py: which past notes it would have caught) before any film uses it. False alarms counted too.
5. Look: every place two things meet, full size, before a clip goes.

## Other findings the same day (offered to Sam)
- Start-up: 3.3 GB downloaded, about 4.5 minutes from container start to files ready; 246 videos are 1.9 GB of it, animations/drafts 698 MB.
- Searching: tool search 22.7% of spend 3-20 Dec (211 chats), 18.3% since 21 Dec (55 chats). body.SMOOTH (the popping fix) is on for no film but Patriot Christmas.
- next-jobs.md is out of date (the building-blocks trial still "RUNNING"; step I still "WAITS").

## Notes
| # | what | Sam's words | should have caught | kind |
|---|---|---|---|---|
| 1 | clipping | "I certainly want to make sure our clipping comprehension, identification and fixing is as strong as it can possibly be as traditionally it's our most common problem." (Sam, 24 Dec) | each check was joined to one way of drawing; now cover.side_door, flatsolid and kittest clipping_seen_every_way | seen before |
| 2 | honesty | "The clipping cure -- do we not already do this? You have said as much before" (Sam, 24 Dec) | reading the kit list before proposing: most of it existed and needed joining | new kind |

## Where things stand (24 Dec)
- Done: everything above, on the main line. Next: the first new film on the flat people is the real proof; run `python3 notes/learn/clipping/run.py` after any change to how people are drawn.
- The 60 old draft videos came out 24 Dec (Sam's Y); how to get one back: notes/archive/old-draft-videos.md.

## 24 Dec, later in the same chat: the quick animatic
- **Sam, 24 Dec:** "Yyy. I would really appreciate a firm encoded solution to cutting animatic rendering time as it is currently the aspect of our builds that slows us down the most." (Y to: weak acting and joins next; cut the cost of pauses; take the 60 old drafts out.) Then: "I think we need to ask whether those checks are pulling their weight and catching anything, otherwise they should just go." (acted on: two taken out of the render) and his ask for an audit of every check in its own chat (`notes/archive/check-audit-job.md`).
- **Built:** `source/quickrender.py`, inside `film_engine.render` (every film on the shared render step). Measured on the template film (5.6 s, 67 pictures): before about 240 s (another test ran beside it for part of that), now 53 s; a round that changes one of two shots 38 s.
- **Not reached:** films with their own maker (House of Commons). **Limit:** a change under half a second that the story's own `told(t)` does not hold.
- **Next:** 1. `notes/archive/check-audit-job.md`, its own chat. 2. Weak acting and rough joins. 3. The cost of pauses (both in `notes/next-jobs.md`).
- **Drafts out:** "Y, switched, remove the old draft videos" (Sam, 24 Dec): done, 60 files, 827 MB; list in `notes/archive/old-draft-videos.md`.
