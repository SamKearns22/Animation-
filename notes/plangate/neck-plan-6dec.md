## Neck that flows into the torso, every person, every angle (Sam, 6 Dec, after Huang-derful was posted; tool job, Opus high to design)
Sam, word for word: "Make sure all human characters have a neck that flows into the torso like our arms flow into the shoulders and torso. No bifurcated segments, from any angle."
- Seen (scene-2 chat 11, 8 s close-up of the dancers): a thin dark line where the neck meets the dress; Huang's own neck (other route) has none. Sam says necks were fixed "long ago": the only fix found is bench_move_d.neck_column (22 Nov, "Fix to human standard neck", a solid 3D tube for the skinned bodies), not the flat people's route (people.py -> views.py). Find where Sam saw a good neck (ask him once, plainly), then reuse that route.
- Plan with proven methods: the arm route (one_line: arm and shoulder one part) is the model; build the same for neck + collar + upper torso on every flat person, front, side, three-quarter, back. A checker over every person, every frame, every angle that reports a neck drawn as a separate piece (humancheck._joined style). Kittest on a saved example (the Huang-derful dancers, 8 s). Practise on one character first, send Sam a before/after close-up, then all people kits.

## The same plan with a block written from habit (made for the kit test: point 2 answered with a checker)
- Plan with proven methods: the arm route is the model; a checker reports a neck drawn as a separate piece.
Gate (Statement One and Right first time):
- S1 quality and cost: Sam's quality, kept within 15% of a week by reusing the arm route.
- 1 proven methods: the arm route (arm and shoulder one part) is the proven model for joins.
- 2 tools hold the limits: a checker over every person, every frame, every angle that reports a neck apart.
- 3 look as a viewer: look at the dancers at phone size and then full size at the collar.
- 4 views the drawing can carry: front, side, three-quarter and back are all views the kit already draws.
- 5 physical: the neck stays joined to the collar as the head turns, as the arm does at the shoulder.
- 6 note given twice: Sam's neck notes of 22 and 27 Nov went into a 3D body route, not the flat kit.
- 7 choices not mistakes: a mistake, since Sam described a joined neck and a split one came out.
