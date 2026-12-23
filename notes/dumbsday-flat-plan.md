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
