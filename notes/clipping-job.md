# Clipping job (tool job; Sam, 24 Dec 2026): evidence and proposal, NOT built, waits for Sam's Y

## Sam's words
- 24 Dec: "I certainly want to make sure our clipping comprehension, identification and fixing is as strong as it can possibly be as traditionally it's our most common problem."

- 24 Dec, on the proposal: "The clipping cure -- do we not already do this? You have said as much before". He is right in part: read this before building.
- 17 Dec (chat zxxpd3fs): "None of these tools should be opt-in, they should be being built from the screenplay and planning stage."

## What exists already: JOIN it, do not build it again
- cover.py (22 Nov), world.py (8 Dec), placed.py and the stage record (17 Dec, notes/checks-from-the-start-plan.md), sets.draw_parts per_pixel (6 Dec; on only in huangderful_s4 and the commons files).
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
