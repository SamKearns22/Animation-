# Building blocks, job C: body, movement, acting, two people (steps 2, 4, 202)
(Tool job, process cost: `ledger.py appcost blocks-body COST_USD --stage process`. One of three side-by-side jobs of the building-blocks trial.
The whole trial, Sam's words and the finish are in `notes/building-blocks.md`: read it first, it is one page.)

## Where things stand (overwrite at every handover; 15 lines at most)
- **Rules that bite next:** 86 (learn first), 93 (checks advise), 105 (a fix is checked by its own detector)
- **Done (chat 1):** part 1 the body (nine builds, five outfits, any turn), part 2 everyday moves, part 3 twelve hard moves and two joined sequences. Code: source/blocks_body.py, blocks_moves.py, blocks_reel.py, blocks_mocap.py, blocks_engine.c.
- **Next:** Opus, high effort: grow the bending body to an invented man and woman who stand, turn, walk and sit; then the parts below in order.
- **Needs Sam:** nothing. Sam said "complete all work without stopping": make each choice, write it under Choices, go on.
- **Read:** notes/building-blocks.md; guides/job-packs.md "A tool job"; the brief below. notes/audit-22-dec.md, bodies and movement evidence only; notes/learn/horse-gallop (its method).
- **Open rule requests:** none
- **For Claude:** origin/claude/birthday2-chat1: source/dancer.py, dance_moves.py, dancer_raster.c (that chat OWNS them: copy at a named commit into source/blocks_body.py + blocks_moves.py, never edit or push theirs); actingset.py, methods.py, held3d.py

## The brief
Why: the old body has a stiff trunk, five fixed angles and about seven separate versions (sitting, lying, leaning). The Birthday remake's dancer
(chest and hips blocks on a bending spine, planted feet, constant limb lengths, one depth buffer, one ink line, fingers) reads well in six
moves, but only for four people in suits, mostly front on.
In this order, each part looked at enlarged beside real pictures before the next, and pushed when it stands:
1. **The body for anyone:** an invented man and woman, then heavy, slight, tall, elderly; suit, jeans and T-shirt, dress, coat; any turn including
   side and back; the paper look and house line. Fingers (Sam's Y, 22 Dec).
2. **Everyday moves:** walk (side, three-quarter, towards camera), sit down and stand up, point, stumble. Pose by pose from real pictures, then
   in-betweens with weight, wind-up, follow-through, late cloth and hair. 12 drawings a second.
3. **Complex human movement: the heart of this job (one of Sam's three priorities).** At least eight hard moves, each beside its real reference: run and stop
   dead, trip and fall flat, get up off the floor, climb over something, throw, a full spin, lift something heavy, stagger back from a hit. Then two joined-up
   sequences of four or more moves with no pose jump between them (run, trip, fall, get up). Each needs: real key moments, weight on the right foot, chest
   against hips, arcs, wind-up, follow-through, overlap, contact that holds, clothes and hair arriving late. Then a five-line recipe for learning the next one.
4. **Acting with the whole body:** six feelings where face, shoulders, chest and hands act together, readable with no sound.
5. **Two people together, last:** a shove, a carry, and a fight of several exchanges. Each body gives and pushes back. Unproven: say honestly how it went.
6. **Stretched drawings (202)** on the fight and the fall: with and without, side by side, as a style choice for Sam.
7. Draw the test scene (job A makes version 0) with the new body, beside version 0.
Pass marks: an invented man and woman walk, sit, turn and stumble convincingly; each move, the hard ones above all, can be named from its strip by a chat that has not been told (this job's next chat).
No realistic 3D body (Sam, 25 Nov: "The 3D looks much worse"). Expected cost 9 to 13% of a week, over several chats.

## Choices made without asking (one line each: what, why)
- Movement comes from recordings of real people (Carnegie Mellon's motion library, "free for all uses"; the copy on archive.org "Huge FBX Mocap Library"), not only pictures: a photograph gives a pose, a recording gives the weight and timing too. The drawing stays flat and ours; only how the bones turned is used.
- A GitHub copy of the library was refused when asked for (22 Dec), so it was not used, nor the archive copy of that same GitHub project. The archive.org set holds subjects 1-15 and 102-144 only: no recorded fall, slip or two-person scene. Those are posed.
- New files beyond the two named: blocks_engine.c (drawing, cloth), blocks_mocap.py (reads recordings), blocks_reel.py (the moves put together), blocks_moves.npz (the learned moves' bones).
- Heads are simple stand-ins of the same kind as the body (any turn, a face that acts); job B's faces replace them.
- Muybridge's photographs (1907 book, archive.org) were looked at for throwing, wrestling and boxing poses, never saved: the people in them are undressed.

## Notes
