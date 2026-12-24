# The critique checklist: faults Sam has flagged, as lines a fresh eye can answer on a picture

For rule 89's critique. A new helper describes the sheet cold, then answers every line that fits each panel: ok, FAULT (where, what) or CAN'T TELL. `source/critique.py` gives it section A and the sections on the sheet. "Look:" says what
the sheet must show; the number in brackets is how many of Sam's notes the line has had; "Tool:" also holds it.
**Keeping it:** one of his notes that names a fault a fresh eye could spot raises its line's count, or adds a line (30 words at most, the next free number; numbers never change; past 12 lines a section, the two closest are merged). A wish is not a line. Never ask the helper to name a real person.

## A. Every sheet
- A1 (8) Everything the brief puts in a panel is named right in the cold look at phone size, and nothing reads as something it isn't (a flat blob, a rude shape, a hug, Stonehenge, an eye). Look: look.md against brief.md.
- A2 (2) Ours matches each reference beside it: how many, colours, positions, which way it faces, proportions, the details that make it that thing. Look: check sheet. Tool: compare.py.
- A3 (3) A fault found on one panel is looked for on every panel of the same kind. Look: every panel.
- A4 (3) The Hook Text box and TikTok's own buttons and captions cover nothing that matters (a face, a hand, the action, a sign). Look: the Hook Text frame. Tool: hookcheck.

## P. People
- P2 (17) Acting reads: each face and body shows the feeling the acting list names on that beat, big enough for a phone, not overdone; eyes and head look at whom or what the beat says. Look: look.md feelings and gazes against the beats in brief.md.
- P7 (11) Weight rests where it should: feet on the ground, seated people on the seat with thighs and a lap (never knee balls beside the hips or a ringed knee at the lens, and a bottom on the seat), anyone lying flat with a neck and each arm on its own side; nothing floats, sinks, slides or bobs; legs the same length. Look: feet, seat or body, first and last frame of each shot. Tool: lying.py.
- P1 (11) Every hand that holds or rests on something touches it: no gap, no hover, nothing through the fingers; the prop sits the right way round in the hand. Look: each hand on a prop, full size, every view.
- P8 (10) Turned, from behind or mirrored, the body still makes sense: face and body point the same way, hands on the right sides, nothing held in front drawn over the back or wrapped round it. Look: each person in every view the film uses.
- P10 (9) No body passes through another person, prop or set at a hit, step or touch; contact looks like touch. Look: frames at each contact. Tool: clipcheck.
- P3 (8) Arms bend only at the elbow, the right way, by a natural amount; no rubber or broken arm; upper arm and forearm keep their length. Look: arms at both ends of each move.
- P4 (8) Faces match their references: hair, beard (its five lines), glasses, colouring, how open the eyes are. Look: face crop beside each reference. Tool: likeness.py, beard tool.
- P5 (7) Each arm grows out of its shoulder in one flowing line: no gap, step, stray tick, or arm starting inside the chest, from every view. Look: each shoulder, full size, every view.
- P6 (7) Hands read as hands (ball hands are the house style, Sam 13 Nov: never a fault): a point shows one finger out along the forearm (rule 41); no hand lost behind a prop or body where it should show. Look: each hand, full size.
- P12 (6) Mouths move only on that person's words, close between lines, and there is one mouth, always. Look: frames labelled with who speaks.
- P11 (5) Each head sits on a neck of believable length and is the right size for the body and for any helmet or hood. Look: head and neck, full size.
- P13 (4) Clothes fit the body: a pattern runs to every edge and onto the sleeves in every view; cuffs join their sleeve; wrists come out of the sleeve end. Look: sleeves and pattern edges, full size, every view.
- P14 (3) Eyes stay whole: the pupil, iris and shine sit inside the eye's outline at every size and glance, on people and creatures alike; nothing spills onto the lid or face. Look: each face crop, full size, at its hardest glance. Tool: eyekit.
- P15 (1) Side-on, the eye sits at the front of the face and looks forward (a profile eye), never a front eye on the side of the head like a fish. Look: each side-on face crop, full size. Tool: faces.profile_eye.

## C. Creatures
- C1 (3) What it hits reacts (crumples, breaks, moves) and nothing passes through it or through what it hits. Look: frames at each hit.
- C2 (2) It has the parts its reference has, joined where they belong (a neck between head and body, wings from the shoulders), shaped like the animal, not a blob; open jaws seen side-on show through. Look: one alone at full size beside its reference.
- C3 (1) It reads as that animal at its smallest size and from every angle the film uses (from above, far off): outline and colour say what it is. Look: the smallest it appears, phone size.
- C4 (1) It keeps a believable distance from people unless the brief says otherwise (no pigeon at his face). Look: each shot it is in.

## O. Props, text and signs
- O4 (8) Everything is its real size against the people and the set (bikes, phones, tables, flags, animals, vehicles), and people the right size against each other. Look: a frame with a person beside it.
- O5 (7) Every prop, piece and mark rests on, hangs from or sticks into something, whole: no bullet hole, scorch, belt, table or body part in mid-air, sunk, piled oddly or chopped off. Look: each prop's contact, full size.
- O2 (6) Layers are right: spray, smoke, debris, drool or a hand goes in front of or behind a person, sign or prop as it would in the real place; nothing clips into what it should cover or sit behind. Look: frames where they overlap.
- O3 (6) Each prop can be named at phone size from any angle it is seen at: shape, colour and one detail (a stripe, a label, a string) say what it is; nothing is a flat line. Look: phone-size frames.
- O6 (4) Effects suit the house style and read at phone size: no cartoon stars or white nuclear flash; sparks, smoke and trails big enough to see and shaped like the real thing. Look: frames at each effect.
- O1 (3) Every word, label and badge reads left to right as the brief spells it, in every view: nothing mirrored; flags fly the right way round; no face, prop or glance flipped against its cast-sheet tile. Look: every word and flag on the sheet, full size.

## S. Sets
- S1 (9) The eye goes to the action: nothing competes with it, nothing that matters is dimmed or lost, and what the beat needs (the thing about to blow up, the faces reacting, the eyes) is in shot and big enough. Look: phone-size frames.
- S2 (6) Everything is where it would be in the real place: people on paths, cars in lanes, roads that lead somewhere, chairs at tables, boats at sea, the street up to the feet; nothing inside a wall. Look: the widest frame of each set.
- S5 (3) Every wall and building has the detail its real one has (windows, doors, signs, texture): no blank block, no white void; every set has front, middle and back layers, a textured ground and life. Look: the widest frame of each set.
- S6 (3) A set is the same set in every shot: sizes, walls and where people and furniture stand match from shot to shot. Look: one frame per shot of the set, side by side.
- S3 (1) The place matches its references: layout, how many of each key feature, colours; repeated things (houses, windows) broken up as in the real place, not one flat block. Look: check sheet. Tool: benchmark.py (rule 3).
- S4 (1) No edge of the set shows at any camera move or zoom: the painting fills every corner. Look: the first and last frame of each camera move.
- S7 (1) The camera stands at the height the plan gives it (eye level unless the plan says high or low): the horizon and people's eye lines sit where that height puts them. Look: the widest frame of each shot. Tool: plan.py.
- S8 (1) No one unbroken mass (crowd, wall, smoke, a single colour) fills over half the frame: it is broken by light, gaps, edges or layers. Look: phone-size frames.
- S9 (1) Smoke and dust have volume: overlapping clumps lit on one side, darker underneath, thinning as they rise, never a flat cut-out. Look: frames with smoke.

## M. Movement (strips of frames with their times)
- M1 (11) A fix made in one shot is in every shot the thing appears in, and nothing pops in, vanishes or jumps mid-shot unless planned: things enter from outside the frame or through a door, at their own speed, never slid slowly past the edge or uncovered by a camera move (Remakes 77). Look: first and last frames of each shot; the where-list. Tool: critique.py where.
- M2 (9) Every move takes a natural time (people react before a hit lands): rises, turns, pauses, cuts and reactions neither slow nor rushed; vehicles and creatures at the brief's speed (whales speed up into a hit). Look: the times across each strip.
- M3 (7) Parts and faces keep their shape through a move and across views: no neck, arm or wing stretching, no squeezed or stretched in-between on a turn (a turn SNAPS to the other view in one frame: never flag the snap itself), the same eyes, brows and glasses style, no line flickering, a flight path that doesn't jump at a cut. Look: each strip, frame to frame.
- M5 (5) Every hit shows: the thing hit jolts, dents, sparks or breaks, and the damage stays for the rest of the film. Look: frames just after each hit and the shot's last frame.
- M4 (1) Scrolling or repeating backgrounds move smoothly: no loop jumps back. Look: frames across each scroll.

## Taste, never a fault (Sam's choices; the end-of-film pass adds to it, rule 30)
- Ball hands (Sam, 13 Nov; P6).
