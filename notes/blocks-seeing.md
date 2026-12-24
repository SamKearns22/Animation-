# Building blocks, job A: seeing (steps 1, 200, 201)
(Tool job, process cost: `ledger.py appcost blocks-seeing COST_USD --stage process`. One of three side-by-side jobs of the building-blocks trial.
The whole trial, Sam's words and the finish are in `notes/archive/building-blocks.md`: read it first, it is one page.)

## Where things stand (overwrite at every handover; 15 lines at most)
- **Rules that bite next:** 86 (learn first), 93 (checks advise), 105 (a fix is checked by its own detector)
- **Done: the whole job (2 chats, 22-23 Dec).** Blind test passed: 12 of 12 and 4 of 4 with the new looks, 8 and 4 with today's sheet. Results: notes/blocks/results-seeing.md; score: notes/blocks/blind/score.md.
- **Next: Sam's Y, 23 Dec: used on the next new film's first animatic** (guides/job-packs.md, Checks and animatic); then compare its finds with Sam's notes here. Before that: Job C (body) finishes last and sends the message (notes/archive/building-blocks.md, Finish).
- **Needs Sam:** nothing here; Sam decides on the results.
- **Read:** notes/blocks/results-seeing.md
- **Open rule requests:** none
- **For Claude:** source/blocks_look.py (MAP at its top); known gaps: slow foot slides, colour across turns of the head, body build, no numbers without an engine record

## The blind test (you are the judge; the chat before you planted the faults and cannot judge)
Two ten-second films, notes/blocks/blind/film-1.mp4 and film-2.mp4. Film 1 holds faults of drawing, film 2 faults of story; anything else you see counts too. Never look up what they were made from.
1. TODAY'S WAY: open only film-1-todays-small-sheet.jpg and film-2-todays-small-sheet.jpg. Write every fault you see (time, who or what, what is wrong) in notes/blocks/blind/judge-1-small-sheet.md. Commit and push.
2. THE NEW LOOKS: `python3 source/blocks_look.py pack notes/blocks/blind/film-N.mp4 /tmp/film-N --record notes/blocks/blind/film-N-record.json` (15 s each). For each film open
   1-film first and fill in story.md (steps 1 to 5) from it alone. Then the 2-, 3- and 4- pages, then numbers.md. List every fault in notes/blocks/blind/judge-2-new-looks.md, marking those only numbers.md gave you. Commit and push.
3. Only then open the key. Score both lists against it (its own rule says what counts): found, missed, false alarms, "real, not planted" (check those against the clean film). Write notes/blocks/blind/score.md.
   Pass mark: nine of twelve, three of four, fewer than one false alarm for every two real faults. Give the true score even when it fails.
4. Fill faults.md for film 1 and run `blocks_look.py rank`: is the top five the right five? Mend two of them for real by comparing with the clean film (`again`), as the example of step 7.
5. Mend the tool where it missed (the key's last section has the known weak spots), and say in the results which numbers came after the mend.
6. Write notes/blocks/results-seeing.md (as notes/archive/building-blocks.md says: plain words, what worked, what did not, cost, what it would replace, your pick, pictures and clips in order), add the line there, follow its Finish.

## The brief
1. **Three looks from one command, for any draft** (video plus the engine's own record of who is where, when there is one): (a) the whole film
   small; (b) every person enlarged at every beat, cut out by the engine, not by hand; (c) the same person, hat and prop from every shot side by
   side. Plus (d) the sound drawn under the frames, so a late reaction shows. Phone-size, few pages: each page must be readable in one look.
2. **Prove it with planted faults, not a finished film** (Sam: finished films are not tests). Make the test scene (3), plant about twelve faults of the
   kinds Sam has noted (hat size changing between shots, hands off the arms, a pasted shoulder, beard colour change, old body in a crowd, a
   chair clipping, a late reaction, sliding feet, a frozen chest, eyes looking the wrong way, a prop changing size, hidden arms). Write the
   answer key first. Judge from the new looks and from today's small sheet, and report both counts and the false alarms. The builder knows the
   answers, so the judging is done BLIND by this job's next chat: put the key in notes/blocks/key-do-not-open.md, tell the next chat not to open it or
   the code that plants the faults until its own list is written and committed, then score it.
3. **The test scene (201):** ten seconds, invented people only, one everyday place: a man and a woman talk, one points, one reacts, one walks
   and stumbles, one sits. Today's kit draws version 0. It is the scene every later tool change is drawn on. Push it early: job C uses it.
4. **The verdict book (200):** one page per building block (faces, bodies, hands, hair, clothes, movement, acting, places): drawings Sam passed
   and failed, Sam's own words beside each, from the notes and saved sheets. Only verdicts Sam really gave; quote, never paraphrase. Push early.
5. **Understand the film, not only its drawing** (one of Sam's three priorities). Before looking for faults, write from the pictures, sound track and captions
   alone, without the script: what happens, what each person wants and feels at each beat, where the laugh is. Then compare with the script: every
   difference is a fault of acting, staging or timing. Plant four faults of this kind too (a joke landing before its set-up is seen, an unclear
   action, a reaction that says the wrong thing, the eye drawn away from what matters).
6. **See movement.** The model sees stills only, so draw the movement: the paths of head, hands, hips and feet over a span, with spacing dots per
   drawing, holds, sudden jumps, sliding feet and parts that never move, read from the engine's own joints when it has them, from the picture when not.
7. **From fault to improvement:** each fault gets its cause, the best fix and what better would look like, ranked by what a viewer would notice; the
   top five first, never a long list. After a fix, the same look again, with half a second either side.
Pass mark: at least nine of the twelve drawing faults and three of the four story faults, judged blind, with fewer than one false alarm for every two real
faults. Expected cost 3 to 4% of a week.

## Choices made without asking (one line each: what, why)
- The test scene has its own file, source/blocks_scene.py (people: story/blocks-scene-people.txt): the other two jobs import it, so it cannot sit inside the look tool.
- The scene has a set-up, a warning, a stumble, a reaction and a payoff, so story faults can be planted in it too (its script is at the top of its own file: not to be read before the blind test).
- Voices are computer speech, never Sam's recordings.
- Version 0 film: notes/blocks/scene/test-scene-v0.mp4. A job swaps a person with blocks_scene.HOOKS (or st['draw']) and renders with blocks_scene.render.
- The verdict book is notes/blocks/verdicts (README.md first): 43 verdicts, 11 passed, 32 failed, quotes taken only from Sam's saved messages and checked by script. Few "passed" ones exist because Sam mostly writes about what is wrong.
- One film for drawing faults and one for story faults, not one film with sixteen: a viewer can still follow each.
- The judge remakes the pages from the film and its record (15 seconds) instead of finding 20 big pictures in the project.
- With no engine record (somebody else's film) the pages still work from the picture alone, rougher: a few empty tiles, people named person1, person2.
- The scene's own faults that the first pages showed (a sliding foot, a hand leaping in one drawing, a reaction long after the trip) were mended before anything was planted.

- Chat 2: pages were opened two to a sheet at nearly full size (the project's picture limit). Six new faults were tried on the mended numbers, which were not tuned on them.
- Chat 2: with no engine record the numbers stay silent instead of guessing.

## Notes
