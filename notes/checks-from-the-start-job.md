# Job: checks are accounted for from the moment a scene is planned (Sam, 17 Dec, after Vetoed's vanishing bottle)

Sam's words: "All of these checks should be built in a manner where I don't have to worry about them, they are accounted
for from the moment a scene is planned and constructed." Also: "Why can essential checks be left off? Shouldn't these
things always be on?"

Rule 93 still wins (checks advise, never lock): so "always on" means always RUN and always REPORTED, never silently
skipped; a check that cannot read a film says so on the Checks: line sent with the file.

Design (proposal, Sam's Y/N on 1 and 2 not yet given; his direction above covers the aim):
1. One registry, filled as the scene is planned and built: every person, prop, solid, mark, effect, camera, and what
   must stay clear (faces, action). The planning and building tools (places, moves, props, sets) write into it as a
   side effect of placing things; a film never lists them by hand.
2. Every check reads the registry (and the recorded frames), so none needs a film to opt in; HAS is worked out from
   what was placed, never declared.
3. A scoreboard printed by pre-flight and put on the Checks: line: each check RAN / COULD NOT READ (why).
4. A test fails if a check exists that is not on the scoreboard, and if a film module defines its own opt-in list
   that the registry could have filled.
5. Per-check Override (Sam's word, one named check), logged.
Opt-in checks to convert (list sent to Sam, 17 Dec): scene-based collisions and pop-ins; solid room; keep-clear under
captions and Hook Text; permanent marks (filmkit.probe_marks); prop sizes; contacts, momentum, pushes; level pieces;
place views' light; anything gated by HAS.
First step: permanence.py (done, 17 Dec) is the model: reads people_at, needs nothing from the film but LEAVES.
Not touched: approved films' drawings.
