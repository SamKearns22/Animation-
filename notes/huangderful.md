# Huang-derful (Christmas musical parody) — notes

## Where things stand (4 Dec, chat cse_01J1JB7VmpKQwcG7WFXtgszU, Sonnet)
- Parody first chorus mixed over the Andy Williams backing track: `music/parody-chorus/` (m4a mix, voice only, `choir-times.md`; code `source/parody_chorus.py`). Silent 5 s lead-in removed: Sam's singing starts at 6.6 s ("most" on 7.2 s), line 2 at 13.6 s, line 3 at 20.7 s.
- Section 1 built: `source/nvidia_swoop.py` (2D inked set, camera swoop, doors burst at 6.5 s), `source/huangderful.py` (dancers, Huang, sing-along with bouncing ball, title), people file `story/huangderful-people.txt`. Latest cut: `animations/drafts/huang-derful-section1-v2.mp4`.
- Render: `python3 source/huangderful.py OUTDIR 30 27` needs `/tmp/w/out-voice.wav` (re-make with `source/parody_chorus.py`; the converted wavs came from Sam's uploads, see that file's header). About 6 min.
- Not done this chat (said so to Sam): the acting guides / acting list (rule 74), crowd-variety offer (rule 94), cast-sheet critique, animatic offer rules. Built outside the film pipeline.
- Faults left: dancing is arm-led, foot lift only; canopy underside plain; the video itself was never watched, only still frames.

## Sam's notes, 4 Dec (round 1 on the second cut) — all to do
1. **FIRST: check whether the acting guides just built (guides/acting-set.md, source/actingset.py, rule 74 "acting notes") are really implemented in this project, and do NOT proceed with anything else until they are.** Report to Sam in plain words what was found.
2. The boulevard (the path) to the building: keep it clear of everything except little tufts of snow. Remove the red carpet, candy canes, lamp posts, snowmen, presents from the path.
3. The red-and-white candy canes are placed strangely: re-place them sensibly (not scattered/pole-like) or drop them.
4. Camera: get closer to Jensen and the dancers; they are a bit far away in the final shot.
5. Jensen (Huang) isn't looking entirely happy: make him clearly happy, joyful, Christmassy at all times.
6. The six dancers: a bit more of a smile; a bit more sway, swaying back and forth.
7. Stop the cut at the end of Jensen's first line (after "year", about 11.7 s); Sam will do something else after.
8. Jensen is ACTING (not dancing): even coming out with arms wide he must not be static; he plays the leading man in a musical (use the acting guides).
Earlier standing asks: 2D inked satire look; California (grass patches among snow); NVIDIA logo big above doors; camera at the dancers' eye level (done); title "Huang-derful".

## More notes from Sam, 4 Dec (same round; add to the list above)
9. Some assets, when the camera goes past them, show they are flat 2D cardboard cutouts (palms, bushes, cars, baubles, tree tiers, sign pieces seen from the side). Either make them truly 3-dimensional (solid, drawn from every side) or reposition them so the camera never reveals it. Go through the cut FRAME BY FRAME when fixing (check the swoop's whole path, not just a few stills).
10. The boulevard changes colour as the camera sweeps in (red to grey): fix it (likely draw-order of the flat ground pieces in `source/nvidia_swoop.py`; the path and carpet decals sort by depth and swap). Final look: the boulevard is RED like a red carpet leading up to the doors, with small grey edges one paving tile wide on each side. Nothing else on it except little tufts of snow (this replaces the old gold-edged carpet; note 2 still holds: keep it clear).
11. Jensen physically CLIPS THROUGH the boulevard (his legs/feet sink into or cross the flat path/carpet pieces, because the path is a stack of flat ground decals drawn by depth, and he is drawn as a flat cut-out at one depth). The project's clipping tools (audit.py rule 5 collision test, clipcheck.py, "nothing flips from in front to behind within a shot" rule 57) should have stopped this and did not. INVESTIGATE WHY it was not caught: the Huang-derful code (source/huangderful.py, source/nvidia_swoop.py) was built outside the film pipeline, so no pre-flight or clip check ever ran on it. Find out which checks should have applied, wire them in, and fix the tool (not just this picture) so a person can never sink into or cross a ground piece again (rule 2: the tools hold the limits; rule 6: a note given twice means the first fix went into a picture, not a tool). Tell Sam in plain words what you found.
