# Building blocks, job A: seeing (steps 1, 200, 201)
(Tool job, process cost: `ledger.py appcost blocks-seeing COST_USD --stage process`. One of three side-by-side jobs of the building-blocks trial.
The whole trial, Sam's words and the finish are in `notes/building-blocks.md`: read it first, it is one page.)

## Where things stand (overwrite at every handover; 15 lines at most)
- **Rules that bite next:** 86 (learn first), 93 (checks advise), 105 (a fix is checked by its own detector)
- **Done:** nothing yet; brief written 22 Dec by session_01J1JB7VvfPHvUqvGFaBh4NT.
- **Next:** Opus, high effort: the test scene and the verdict book, then the looks and the understanding pass, then the planted-faults test judged blind by the next chat, then results.
- **Needs Sam:** nothing. Sam said "complete all work without stopping": make each choice, write it under Choices, go on.
- **Read:** notes/building-blocks.md; guides/job-packs.md "A tool job"; the brief below. notes/audit-22-dec.md, the seeing evidence only.
- **Open rule requests:** none
- **For Claude:** sheet.py, seeing.py (watch), look.py, compare.py, phonelook.py, film_engine.py; new code in source/blocks_look.py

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
- The scene: Len, a retired waiter in a red woolly hat, brags he never dropped a cup, trips on Dot's bag, sits down soaked: "Not one cup." It has a set-up, a warning, a stumble, a reaction and a payoff, so story faults can be planted in it too.
- Voices are computer speech, never Sam's recordings.
- Version 0 film: notes/blocks/scene/test-scene-v0.mp4. A job swaps a person with blocks_scene.HOOKS (or st['draw']) and renders with blocks_scene.render.
- The verdict book is notes/blocks/verdicts (README.md first): 43 verdicts, 13 passed, 30 failed, quotes taken only from Sam's saved messages and checked by script. Few "passed" ones exist because Sam mostly writes about what is wrong.

## Notes
