# Dumbsday's people drawn flat: the parallel plan (chat 5 of the body kit runs it, 23 Dec, 14:45)
**No deadline any more (Sam, 14:52: he picked "wait for the new look").** Get each person right before the next; push after each one. Group C is now chat C2 (session_01J1JB7XuzW7qd58atp1kPXT); the first C declined.

## The same for every chat
- **Sam, 23 Dec, 14:59, to every Dumbsday chat: "there's no reason to draw characters in poses the film itself doesn't use? It's a waste of usage."** The film's poses: notes/body-kit.md, "What Dumbsday V2 needs", 5, and story/dumbsday-v2-moves.txt.
- Read: CLAUDE.md, this page, notes/body-kit.md ("Where things stand", "What Dumbsday V2 needs", "Fixed for the whole job"), guides/satire.md "The look", the MAP of source/blocks_flat.py. Nothing else unless named here.
- Flat 2D: one flat colour a shape, one thin even line (blocks_flat.PEN = .5, Sam's pick), front, side and back drawings, circle hands with props laid over them. Heroes, so no caricature push.
- **Your own new file** (named below), so that nobody edits the same lines. In blocks_flat.py, blocks_wear.py and blocks_body.py add only the smallest hook your garment needs; merge the main line before each push, never force.
- Who they are: story/dumbsday-v2-people.txt (colours, builds, heads), the look in source/dumbsday_v2_costume_sheet.py and animations/dumbsday-costumes-v1.jpg, faces from references/faces/NAME (blocks_face, as Thor's was made). V2's files are READ ONLY; so are the original Dumbsday, finished films and The Patriot Christmas Special.
- Person names in the cast: dd_steve, dd_thor, dd_samw, dd_cyclops, dd_reed, dd_gambit, dd_shangchi, dd_mystique, dd_nightcrawler, dd_yelena, dd_doom.
- Test: notes/learn/body-kit/zoom.py and flatarms.py; look close up, front, side, back, and an arm raised. Commit your sheet to notes/learn/body-kit/dd-GROUP.jpg.
- Do NOT message Sam and do not start a render of the film. When done, or stuck, push to your branch and claude/create-claude-md-oe8z4g and send body kit chat 5 one short message (send_message, session_id "@parent"): what is done, what is missing.

## Who does what
| group | people | file |
|---|---|---|
| A | Steve (T-shirt, belt, the hammer), Thor in V2's armour (the kit's Thor is the start), Sam Wilson (cap, shield on his arm) | source/blocks_dd_a.py |
| B | Cyclops (visor, stripes), Reed, Gambit (staff), Shang-Chi (rings) | source/blocks_dd_b.py |
| C | Mystique, Nightcrawler (tail), Yelena | source/blocks_dd_c.py |
| D | Doom: mask, hood, cloak, floating; his arm moves (poster pose, arms dropping, both arms up, slapping his sides, the wave-off, arms open) | source/blocks_dd_d.py |
| E | The join: a new source/dumbsday_v2_flat.py that puts blocks_flat's people in V2's shots, at V2's own cameras, places, sizes and times, moved by story/dumbsday-v2-moves.txt, mouths on the takes, props in hands (hammer, shield, staff, rings), all eleven seated in the rollercoaster. Imports V2, changes nothing in it. Start with the kit's Thor in every place; swap the others in as they land on the main line | source/dumbsday_v2_flat.py |

Then: one sheet of all ten beside today's to Sam for his Y, then the animatic, then the final on his clear Y. Nobody skips these.

## The places (Sam's Y, 23 Dec: tidy the two places; branch claude/dumbsday-places)
Done: `source/dumbsday_places.py`, V2's files untouched. Sheet: animations/dumbsday-places-before-after.jpg (Sam has it; no answer yet).
- Square: in group E's picture(), `dumbsday_places.render(img, cam, t, people_at(t), extra=dumbsday_v2_set.sentinels(t, sag))` in place of dumbsday_v2_set.render. The robots are V2's own, not redrawn, and not yet looked at against the new smoke.
- Funfair: `dumbsday_places.park(cam, cs)` in place of dumbsday_v2_coaster.background.
- Not joined into the film yet, and not seen with the flat people: group E's to do. Effects (lightning, glows, shadows) are not touched.

## Where the builders got to (body kit chat 5, 23 Dec, 15:10; from their own reports, NOT checked by chat 5)
All ten heroes and Doom are drawn flat and on the main line: A (blocks_dd_a: Steve, Thor, Sam Wilson), B (blocks_dd_b: Cyclops, Reed, Gambit, Shang-Chi), C2 (blocks_dd_c: Yelena, Mystique, Nightcrawler), D (blocks_dd_d: Doom). Sheets: notes/learn/body-kit/dd-A.jpg, dd-B.jpg, dd-c.jpg, dd-D.jpg. E (the join) had not reported.
**Sam has not seen any of them. Next: look at all eleven side by side close up, redraw the seven practice people once (the shared code changed under them), then ONE sheet beside today's for his Y.**
Still to do for V2's shots:
- A point almost at the lens hides its own hand: in `blocks_flat._arm` the hand is drawn before the sleeve (Steve's hammer, Thor's jab, Doom). D turned Doom's point out to his side instead: what happens in a shot is locked, so compare with V2 and ask Sam if it changes what is seen.
- Cyclops's hand to the visor lands on his forehead; Gambit's low knees-wide crouch; the glow on the staff and rings; coats, hair and Nightcrawler's tail blown back on the rollercoaster.
- Nobody has been seen in a moving clip, at V2's cameras, or (C2's three) talking.
Costume choices the builders made that Sam has NOT agreed (default: V2's look): Gambit a black roll neck; Reed blue cuffs; Shang-Chi's jacket black with red panels; Yelena tall boots, thigh pouch, forearm guards, dark roots; Mystique blue cuffs; Nightcrawler open collar and red piping (his tail: C2 says V2 has none, but V2's code draws one, nc_tail); Doom's greens a step lighter.
Open with Sam: Y or N to the tidied square and funfair (animations/dumbsday-places-before-after.jpg).
After Dumbsday: his note on the walk towards us, "a bit too jolly and swaying" (notes/body-kit.md, row 9), and a small shoulder bump when an arm swings back in that walk.

## The join (group E, 23 Dec, 16:00): done, nothing rendered but half a second to test the command
`source/dumbsday_v2_flat.py` (its MAP says what is where): all eleven flat people, their own flat props, the tidied square and funfair, in all twelve of V2's shots. Sheet, V2 above and new below: notes/learn/body-kit/dd-shots.jpg.
- **Render:** `python3 source/dumbsday_v2_flat.py final OUT.mp4 --small [--span T0 T1]`. Seconds a picture (four at once on a 4-core machine), small / full: wide shots 10 to 16 / 18; ride 23 / 28; Thor 10 / 20; Cyclops 13 / 18; Reed 8 / 16; Sam Wilson 21 / 28; Doom 1.5 to 6.5 / 2 to 14. Estimate for the film on one machine: 35 minutes small, 60 full. On four machines about 10 and 16 each: spans 0 to 20.417, 20.417 to 46.917, 46.917 to 62.833, 62.833 to 77.417 (all on cuts).
- **Checked:** `notes/learn/body-kit/ddjumps.py` (every battlefield picture, joints only): no hand or elbow jumps V2 does not have; run before the knees were cleared, not after. The three flat kit tests pass.
- **Differs from V2:** a glance is told by the eyes, the head stays front on (rule 38); Thor's crackle is in the same hand in every shot (V2 swapped sides between shots 1 and 3); the staff's rod and hammer are flat drawings; no one carries props on the ride (as V2).
- **Not done or not known:** nobody has watched it move. Hair, coats and the tail do not blow back on the ride (Thor's cape does, V2's own cloth). Yelena's pistol is V2's drawing. The solid-room check cannot place flat people yet, so it does not judge touching or passing through.
