# Practice job: Arceus, the ropes and the black hole (for Christmas Preach, shot 5)

Sam's Y, 25 Dec, to: "Practise the hardest part first? This is a rough grey clip of Arceus fighting the ropes and a servant being pulled into the black hole, as one separate chat. We've never made either move." Its own chat, Opus, high.
**Read:** `guides/satire.md` "The look"; `guides/pose-kits.md`; `guides/best-practice.md` "Big creatures", "Showstopper shots"; shot 5 in `notes/christmas-preach-beats.md` (agreed by Sam, 25 Dec; the practice is the moves, not the staging). Rules 86, 102, 87.
**Pictures:** `references/christmas-preach/sam-4-arceus-design.jpg`, `sam-5-arceus-leaping.jpg`, `sam-6-arceus-cosmic.jpg`; the checklists of what each shows are in `notes/christmas-preach.md`.

## What to make: one short grey clip, 9:16, about 10-15 s, no sound
1. **Arceus, flat, side on,** as a shared creature file in the kit (nearest: `source/mounts.py` for legs and hooves, `source/wolf.py`): one flat colour a shape, one thin even line. 3.2 m tall on the kit's own ruler. Stands and stamps, strains against ropes, rears, floats, lands, turns its head. Hooves planted do not slide. His real design (white and gold), the rest of the clip grey.
2. **Three plain grey people on ropes,** weight going both ways: heels dug in, leaning back, dragged through gravel, thrown forward when it gives. The rope is straight when tight and hangs when slack, is held in both hands and really tied to the animal; it never crosses a face. A rope pull belongs in the kit for any film (`source/blocks_acts.py`), with a word in the plan.
3. **The black hole takes one of them:** lifted off his feet still holding his rope, in, gone, snapped shut. **Default: whole, turning and shrinking, not stretched** (Sam, 24 Dec, on falls: no stretching of a falling body). Sam's answer, 25 Dec: 1, whole, spinning and shrinking.
4. **The magic, flat:** hard-edged shapes only (ring of light on the ground, gold star with curling arms, sky to deep blue); at most the kit's one soft `glow`.

## Alongside other chats (Sam, 25 Dec: "Permission for multiple chats as long as they work well in conjunction")
This chat's own: a new creature file, a new effects file for the magic and the hole, the rope pull in `source/blocks_acts.py` and its word in `source/film_plan.py`, this page, its own catalogue rows. Not this chat's: `notes/christmas-preach.md`, the beat sheet, `story/christmas-preach-*`, faces, clothes, places. Merge the main line before each push; push small and often. What the film needs to know goes under "For the film" here.

## For the film
The clip: `animations/arceus-practice.mp4`; its code, the pattern to copy: `notes/learn/arceus/clip.py` (`strip`, `crops`, `still`, or OUT.mp4). All of it draws on one `blocks_flat.Sheet` in metres.

**Arceus, `source/arceus.py`** (the drawing's MAP lists every word). `draw(S, pose(x=, y=, pitch=, neck=, head=, jaw=, turn=, nf=, ff=, nh=, fh=), over)`.
- 3.2 m to the crest's tip, standing; about 2.3 m long. Rearing (pitch 47) it is hardly taller, because the crest sweeps back: for more height raise `neck`.
- A planted hoof keeps one `('on', x, 0)`; measured in the clip, none moved by a millimetre. `arceus.LATE` says when a hoof is asked for a place its leg cannot reach.
- `turn` 1 to -1 is the look back over its shoulder: side, narrowed, one drawing straight at us, narrowed, side. Fine at normal speed; never hold it at 0 and never close up.
- Side on only: no three-quarter, no front, no back of the body.

**The rope pull, `source/blocks_haul.py`.** `haul(who, knot, x, floor=, size=, spare=, heave=, calm=, push=, until=)`: `knot` is where the rope is tied, 24 a second (`arceus.spots(p)['neck' | 'wheel_low' | 'wheel_back' | 'wheel_top']`); the man's lean, skids and stumbles come out of it. `draw(S, h, i)`, `marks`, `spray`. `arceus.noose` and `hitch` draw the loops, through `over`. 
- `calm`: the second they stop pulling (when it floats), or they fight a floating animal. `push`: the hole's suction on those left.
- Plan word (from a cut, tried in a real plan): `A does: haul`, `A does: haul, gives way` (rope runs out of the picture). Tied to Arceus: call `haul()` from the film's `extra()`; the plan has no word for that yet.
- Someone tied to the left of him is drawn over his raised forelegs: right, as they stand nearer us.

**The magic, `source/cosmic.py`.** `night`, `star`, `circle`, `hole`, `snap`, `loose`, `drawn_in` (the way in, whole), `hanging` + `spin` (a person streaming from the rope, then turned and shrunk). In the clip the hole is .62 m from middle to edge and stands 4.6 m up; the person is in the air about 2.2 s.
- Whole, spinning and shrinking, as Sam answered (25 Dec).
- Light trousers or an outline of light on whoever goes in: dark clothes vanish against the black (a footman's dark uniform needs thinking about).

**Learned:** three ropes and a 3.2 m animal need a picture about 5.7 m wide in 9:16, so people come out about 330 dots tall of 1920; the King near us at one side must not cover a rope.
**Not done:** no fall on to the belly when yanked (they skid or stagger, never fall); nobody's face acts; the ropes do not lie over or behind the legs when they fall on the ground, they lie in front.

## Not in it
The King, Highgrove, the servants' clothes, sound. No checks or critique on a practice clip (rulebook, "Practice clips are sent as made"), but every new drawing is looked at, phone size then full size, before it moves.

## At its end
Send Sam the clip in the chat with one line on what worked and what did not; add the catalogue rows; write here what passed; push to the main line. His notes come to that chat. The film's own chat reads this page; never message it.

## Where it stands
- 25 Dec: opened by the film's planning chat; its chat: session_01J1JB7WrmzjX1gA5r1DPKxs.
- 25 Dec: clip sent; Sam: "Perfect". PASSED, no notes. This job is finished; the three pieces are on the main line for the film to use.
