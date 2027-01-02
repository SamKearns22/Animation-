# Laps, from every angle: a kit job for Sam's other account (written 2 Jan 2027)

**Sam, 2 Jan:** "The lap doesn't look great. I will pass the lap fix as a whole kit improvement job to my other account. It needs to be fully referenced and able to handle laps at different angles." And: "For animatic 2 use what you have here and I'll inform you when the lap job is done."

## Where things stand (the ONE handover)
- **The job:** anyone sat down, in the house's flat drawing, has a lap a stranger believes at once, from every angle. Built on branch claude/magical-thompson-api6wc; NOTHING on the main line until Sam passes the sheet.
- **Done:** one-piece trouser legs, socks, knees apart, skirts, robes, from behind, side on, turned in, legs and ankles crossed, sitting down and getting up with the feet still, a kit chair from every side (notes/lap-kit.md: measurements, words, what it cannot do yet). Proof film: source/lap_proof.py.
- **Sam, 2 Jan, on This Again's scene one:** not passed. He asked for my honest opinion of all of Hegseth's outfit, then sent two close-ups (the flag handkerchief; the coat's opening): "These are weak spots too. Update your plan."
- **The plan (waiting for his go):**
  1. The jacket sits down with him (blocks_sat.hem, coat_edge; every suit): creased at the waist, shorter, spread over both thighs, a nearly flat hem with small corners, pockets tilted with the thighs, the undone lower button on its open edge.
  2. Its opening: a wide upside-down V to a point at the button, not a round arch (coat_edge, hem).
  3. The loose line in the opening (blocks_sat._creases: the trouser seam slides off the middle when he is turned and ends in the air): from the button to where the legs meet, or not at all.
  4. The gap between the legs: its outline breaks at the top (legs(): `hide` rubs out too much of the join). One unbroken line.
  5. Slimmer legs, tapering to the ankle; the near thigh comes towards us so that its top shows (_leg, LAP).
  6. The flag handkerchief (blocks_hegseth._square): it starts at .098 and his lapel reaches about .108, so the lapel's line runs through the pocket; its stars are wider than the space between them, so they run together; the pocket's far end goes under the sleeve, so it is never closed. Clear of the lapel, smaller, as in references/first-strike/sam-6; three separate stars; the pocket closed all round.
  7. The check (blocks_hegseth): on the trousers too, even over the chest, following the sleeve at a bent elbow.
- **Then:** look at every part at the size Sam crops to, beside the photos, before sending; scene one again close up; the sheet; the clip; older films before and after (the old-lap pictures are made by source of the main line in a second copy).
- **Needs Sam:** his go on the plan; later his Y on the sheet.
- **Named, not merged:** claude/children-kit (9 files: kidfaces, kidline), another chat's work.

## What is wrong now, seen against the photo (references/sitting/legs-dangling-from-desk-edge.jpg: a man in a suit on the edge of the Resolute desk, from the front)
1. **Shorts on stumps.** Each thigh is a separate outlined flap with a line right across its end, over a narrower shin. In the photo each leg is ONE piece of cloth: it comes over the knee and hangs with no line across. At most a short fold at the side of the knee.
2. **The thighs hardly come towards us.** The coat covers most of what little there is. A lap is read from the thighs' tops going away to the hips.
3. **The coat's hem is two round bibs.** It should lie over the thighs, pulled by them, open below its button.
4. **Knees too close.** In the photo they are about a shoulder's width apart, and the desk shows between the legs. His trouser legs ride up: sock shows above the shoe. The shoes hang, toes turned out.
5. **Turned in, it gets worse:** the far thigh becomes a lump beside the coat and the near one a wedge; nothing says which leg is nearer.
6. **In a chair** the thighs are as long as the shins: he looks stood up in baggy shorts.
7. Side on is the best of the five (the thigh is level, the knee bends), but the coat's tail is a hard pointed corner.

## What it has to handle
| | |
|---|---|
| Angles | facing us; a little in (about 13 degrees); turned in (27), both ways; side on, both ways; from behind (what shows of the thighs beside the back). Any share of the turn between facing and turned in, with no jump as he turns |
| Seats | the edge of a desk, legs hanging; an office chair; a low sofa (knees higher than hips); a bench or pew; a high stool; a throne |
| Legs | knees apart, knees together, one further out, ankles crossed, feet flat, feet hanging. Crossed legs and ankle on knee: if they fit, or say they don't yet |
| Clothes | suit, buttoned and open; jumper or shirt with trousers; skirt and dress (source/blocks_skirts.py); long coat or robe; uniform. Dark cloth too: the lap must read with no help from colour |
| Bodies | thin, average, heavy (a belly rests on the lap), a woman, a child whose feet hang |
| Moving | sitting down and getting up without a pop; breathing; a hand, a mug or a paper in the lap resting ON it |

## References to gather first ("fully referenced")
- One real photo or more for each angle, and for each kind of seat from the front, in the clothes we draw most. Put each in the sheet beside ours at the same size.
- In the project already: references/sitting/ (sources.txt says what each is; its "not found yet" list too), references/traitors/09, references/newsdesk/presenter-1, references/commons.
- Then source/photofind.py (short word lists: long ones find nothing; on 2 Jan "man sitting on table" had 334, mostly wrong), White House and other public domain photos, source/wikifetch.py. The project is public: save only photos whose licence allows it, and list the rest as links.
- Write what was measured from them (how long the thigh shows beside the shin at each angle, how far apart the knees are, where the hem falls, how much sock), and draw from the numbers.

## Where the code is
| what | where |
|---|---|
| the lap's height (`LAP`, .40) and the ordinary tilt (`TIP`, .17) | source/blocks_flat.py, top |
| the thigh from the front; the knee; legs; top of the trousers | blocks_flat `_thigh`, `_knee`, `_legs`, `_seat` |
| the coat over the lap, facing us (the two bibs) | blocks_flat `_torso`, the lines under "his lap shows: the coat falls forward" |
| the coat over the lap, side on | blocks_flat `_seated_skirt` |
| where the joints go | source/blocks_poses.py `sit` (knees, feet, slump, hanging feet) |
| turned in by degrees | source/blocks_hold.py `by_degrees`; blocks_flat `INWARD`, `HIPS` |
| who gets a lap in a plan | source/film_plan.py `frame`, the line with `P.FL.LAP` (not when a hand lies on a desk: the lap is behind it) |
| crowds on benches, which had a lap before | source/blocks_crowd.py `LAP` |
| the sheet above | notes/lap-kit-pics/lapsheet.py |

## Rules for it
- House style before anything: flat shapes, one colour each, one thin even line; people ripple gently. No 3D, no shading. A fold is a line.
- **Work on your own branch, and do not put it on the main line until Sam has passed the sheet.** This Again is using today's lap for animatic 2; a half-finished one on the main line would change his film under him.
- Older films change only if they are drawn again. Draw one seated shot of each of these before and after: House of Commons, The Patriots 2, Auld Lang Syne's boats, This Again shots 1 and 8.
- Two goes at a critique, no third. Show Sam one sheet: each angle, ours beside its photo; then a short clip of someone sitting down, turning and getting up.

## When Sam passes it
Push to the main line, add the catalogue row (it replaces "A lap"), and tell Sam it is done. **He tells This Again's main chat himself.** There, nothing in the plan changes: shots 1 and 8 are drawn again and have the new lap.
