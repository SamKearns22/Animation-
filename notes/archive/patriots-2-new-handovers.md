# Old handovers of patriots-2-new

## Until the end of chat 3: where things stood (the ONE handover, 15 lines at most: overwrite it at every stage switch; move the old one to notes/archive/FILM-handovers.md)
- **Rules that bite next:** 104 and 3 (clothes, props and places beside real photos), 96 (everybody acts), 102 (moves worked out in metres)
- **Chat count: chat 2 of 8. Animatic rounds used: 0 of 3.**
- **Done (chat 1, 24 Dec):** the brief, the beat sheet (notes/patriots-2-new-beats.md), what he says on every take, 16 reference photos, the kit list, the build plan below, and ALL 22 PEOPLE with their uniforms (source/blocks_uniforms.py; looked at front, side and back; the sheet: `python3 source/blocks_people.py sheet patriots-2-new OUT.jpg`, about a minute). The doctor has brown curls and no glasses: with a side parting and glasses he looked like Starmer.
- **Done (chat 2, 25 Dec):** ALL THE PLACES (story/patriots-2-new-places.txt: boxroom, ambulance, corridor, bay, sea, rescue), looked at small and close with the people in them; the oxygen mask and leads; new plan words `rides:`, `rolls:`, `changes:`. Marks that worked: "Working marks" under the Build plan. engine-proof still draws exactly as before.
- **Next:** (Build, Opus, high) chat 3: the topple and the rolling can ("Build plan" 3), then the plan, the sounds and animatic 1 (4, 5) if there is room; chat 4: the rest of that and its critique; chats 5-6: animatics 2 and 3 with their critiques; chat 7: the final; chat 8 in hand.
- **Needs Sam:** nothing, and never ask before the final
- **Read:** guides/job-packs.md "Build"; guides/satire.md "The look"; here: Sam's order, What he says on the recordings, Decisions, Build plan, Notes; notes/patriots-2-new-beats.md.
- **Lost / Added:** for the final message: Lost the script's title card (his newer rule); Added nothing yet.
- **Open rule requests:** none
- **For Claude:** places_boxroom.py, places_medical.py, places_sea.py (their MAPs); source/patriots_2_new.py (made by film_plan.py new); film_plan.py (paint, extra), blocks_people.py `_dressed`, places_furniture.py `Fr` and `piece`, blocks_dd_b.py `On`, blocks_chamber.py. If usage runs out it comes back at 4:01am UK time: carry on.

### Up to chat 3's end (moved 25 Dec, chat 4)
- **Rules that bite next:** 89 (critique), 96 (everybody acts), 99 (clipping check clean before a clip is sent), 102 (moves worked out in metres)
- **Chat count: chat 3 of 8. Animatic rounds used: 1 of 3.**
- **Done (chats 1-2):** brief, beat sheet, references, all 22 people, all places.
- **Done (chat 3, 25 Dec):** the topple, the rolling can, typing, hand in hand; the whole plan (12 shots, 64.5 s) and its 26 made sounds; animatic 1 drawn, looked at and critiqued twice over (a stranger's look, and the critique). Kept: animations/drafts/patriots-2-new-animatic.mp4 (it is from before the last fixes below).
- **Mended since animatic 1, looked at as stills only:** see "Animatic 1: what was found", rows marked mended. The night room was mended before it was drawn.
- **Next:** (Fix, Opus, high) chat 4: the open rows of "Animatic 1: what was found", as one list; then `python3 source/patriots_2_new_sound.py`, animatic 2 (about 12 min to draw, 19 min of checks) and its critique. Chats 5-6: animatic 3 and its critique; chat 7: the final; chat 8 in hand.
- **Needs Sam:** nothing, and never ask before the final
- **Read:** guides/fix-pack.md; here: Sam's order, Animatic 1: what was found, Decisions, Notes; story/patriots-2-new-plan.txt.
- **Lost / Added:** for the final message: Lost the script's title card (his newer rule); Added nothing yet.
- **Open rule requests:** none
- **For Claude:** start the render with nothing else heavy running (each worker takes 3 to 4 GB; a second big job got one killed); /tmp helpers are gone: `source/sheet.py FILM TIMES` for frames. Kept frames are online, so only changed shots are drawn. If usage runs out it comes back at 4:01am UK time: carry on.

# From chat 4 (25 Dec)
## Where things stand (the ONE handover, 15 lines at most: overwrite it at every stage switch; move the old one to notes/archive/FILM-handovers.md)
- **Rules that bite next:** 89 (critique), 96 (everybody acts), 99 (clipping check clean before a clip is sent), 102 (moves worked out in metres)
- **Chat count: chat 4 of 8. Animatic rounds used: 2 of 3.**
- **Done (chats 1-3):** brief, beat sheet, references, all 22 people, all places, the whole plan (12 shots, 64.5 s) and its 26 made sounds, animatic 1 and its critique.
- **Done (chat 4, 25 Dec):** every open row of animatic 1 mended; animatic 2 drawn, given its stranger's look and critique (round 2); their real faults mended. Kept: animations/drafts/patriots-2-new-animatic.mp4 (animatic 2: from before the mends in "Animatic 2: what was found").
- **Mended since animatic 2, looked at as stills and tried on the clipping check at 60 moments:** see "Animatic 2: what was found". No fault is open.
- **Next:** (Fix, Opus, high) chat 5: animatic 3, the last round: `python3 source/patriots_2_new_sound.py`, then `nohup python3 source/patriots_2_new.py final source/data/patriots-2-new-animatic.mp4 --small`; `finish.py` into animations/drafts/; watch it whole, as frames over time (the moves above all); its critique (the stranger's look the render prints, `critique.py pack` as round 3); mend what is real. Then chat 6 (or 5, if light) the final render, chats 7-8 in hand.
- **Needs Sam:** nothing, and never ask before the final
- **Read:** guides/fix-pack.md; here: Sam's order, Animatic 2: what was found, Decisions, Exceptions; story/patriots-2-new-plan.txt.
- **Lost / Added:** for the final message: Lost the script's title card (his newer rule); Added nothing yet.
- **Open rule requests:** none
- **For Claude:** at most 3 drawing helpers at once and one heavy job at a time (2 to 3.5 GB each; more were killed). Stop a job by its number, never by a word in its name (that stopped my own shell). A setting (hands, arms, looks) carries on into the next shot until it is reset there. Kittest knee_one_shape fails on the main line too (Kemi's knee in the 3D sitting body, not used here): not this film's. If usage runs out it comes back at 4:01am UK time: carry on.
- **Branches not merged, on purpose:** the three named under Sam's order, claude/dumbsday-v2-beards and claude/dumbsday-v2-final (Dumbsday, kept apart until it is posted).


## Where things stood at the end of chat 5 (the ONE handover, 15 lines at most: overwrite it at every stage switch; move the old one to notes/archive/FILM-handovers.md)
- **Rules that bite next:** 99 (clipping check clean before the film is sent), 59 (every line answered in the notes), 105 (look over the whole range), "Renders must report"
- **Chat count: chat 5 of 8. Animatic rounds used: 3 of 3: no more rounds.**
- **Done (chats 1-4):** brief, beat sheet, references, all 22 people, all places, the whole plan (12 shots, 64.5 s) and its 26 made sounds, animatics 1 and 2 with their critiques and mends.
- **Done (chat 5, 25 Dec):** animatic 3 drawn, looked at whole, critique round 3 and a stranger's look; its real faults mended, seen moving, and the whole drawn again with them in: animations/drafts/patriots-2-new-animatic.mp4. No fault is open; what the clipping check still says is in Exceptions, row by row.
- **Next:** (Final, Opus, high) chat 6: the final render: `python3 source/patriots_2_new_sound.py`, then `nohup python3 source/patriots_2_new.py final source/data/patriots-2-new-final.mp4` (full size), progress at 25, 50 and 75% in its own log; the clipping check may say nothing but rows of Exceptions; `finish.py` into animations/patriots-2-new-vertical.mp4; watch it whole at full size; then, and only then, the one message to Sam with the film. Chats 7-8 in hand.
- **Needs Sam:** nothing, and never ask before the final
- **Read:** guides/fix-pack.md; here: Sam's order, Animatic 3: what was found, Decisions, Exceptions; story/patriots-2-new-plan.txt.
- **Lost / Added:** for the final message: Lost the script's title card (his newer rule); Added nothing.
- **Open rule requests:** none
- **For Claude:** at most 3 drawing helpers at once and one heavy job at a time (2 to 3.5 GB each; more were killed). Stop a job by its number, never by a word in its name (that stopped my own shell). A setting (hands, arms, looks) carries on into the next shot until it is reset there. Kittest knee_one_shape fails on the main line too (Kemi's knee in the 3D sitting body, not used here): not this film's. If usage runs out it comes back at 4:01am UK time: carry on.
- **Branches not merged, on purpose:** the three named under Sam's order, claude/dumbsday-v2-beards and claude/dumbsday-v2-final (Dumbsday, kept apart until it is posted).

