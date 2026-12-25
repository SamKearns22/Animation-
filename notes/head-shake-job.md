# Job: a flat head shake for "no" (Sam's Y, 24 Dec; its own chat, Opus, high)

**Asked 24 Dec:** "Shall I build a flat head shake for 'no'? Heads can't do one yet. Y/N (my pick: Y)". Sam: "1. Y". Before that: "a little bit back and forth, like 'no idea'" (the old people's shake), and 17 Dec, his 2 = 1: the WHOLE head swings (outline, hair and ears move), not only the face
(notes/archive/next-jobs-to-24-dec.md, "Uncanny guards").

**Statement Three binds:** flat 2D. The head is never turned as a solid (notes/flat-audit-24-dec.md: that is the fault this kit was just cleared of; `flat2d` says so out loud if it happens).
**What is there:** a front head is drawn square on by `blocks_face.Draw`; a nod is a flat slide of the drawn face, `Draw(slide=)` and `_slid`: most in the middle, less at the edge. `blocks_flat._head` sets it. In a plan `turns` (25 degrees at most) only moves the eyes.
**Build:** the same idea sideways. The features slide furthest, the outline, hair and ears a little the same way, the head swings a touch on its neck; two or three swings, each smaller; the pupils ride with the face. A word for it in the shot plan beside `nods` (film_plan, playing).
From the front first. From the side and behind: say plainly what reads, or that it does not.
**Things to get right:** glasses, beard, long hair, the balaclava and a talking mouth slide with the face (the lips and the mouth line are placed by `_lip` and `_ln`, which had to be told about `slide` one by one); nothing jumps at the start or end.
**Show Sam:** one short clip, phone size: a real person with glasses, one with long hair, an invented one, saying no. Aim under 1.5% of a week.
**Other chats:** beards (notes/beards-job.md) works in blocks_face and blocks_side too: small edits, merge the main line before pushing. Leave source/commons_flat.py alone.

## Where it stands
- **BUILT 24 Dec (chat session_01J1JB7VSMY4mWzaZGMpHimh). Clip sent to Sam: animations/head-shake.mp4; **PASSED 24 Dec: "The head shake is fine."** `shakes:` may be used in films.
- In a plan: `A shakes: at TIME`, or `A shakes: slight at TIME` (the old people's "no idea"). Five swings, each smaller, 1.6 s; sized by the framing as a nod is (film_plan.SWINGS, SHAKE; blocks_face.SHAKE_EDGE: how much less the outline moves).
- The face slides sideways in `blocks_face._slid`; outline, hair and ears 30% as far; the top of the neck follows the jaw and stands still at the collar (without that the neck's corner showed beside the cheek).
- Looked at, front: Burnham and Rayner (glasses), Rayner (long hair, talking), an invented man with and without a beard, Hemsworth (beard), the Patriot (balaclava, and talking): all slide together.
- **From behind it hardly shows; from the side nothing moves.** `film_plan.py faults` says so by line. Learning needed for a side one: a second side drawing with the face a little towards us.
- Found and fixed on the way: a person talking with their back to us had an open mouth drawn on the back of the head (blocks_face, the dropped-jaw patch).
- The test clip: story/head-shake-*.txt, source/head_shake.py. It has no voice.

## Sam's notes, 24 Dec, on the clip 
- "Those people are clearly 3D models and not our house 2D flat style"
- "Hold on. I am confused. I don't want to go back to Milburn style drawing. I want us to use the flat 2D kits we spent the last few days building and making our standard style."
- Found: the clip IS drawn by those kits (blocks_people, blocks_flat, blocks_face), the same as Dumbsday's final and the benches. The new thing is the movement: `_slid` with `shake` widens the near side of the face and narrows the far side (one lens bigger than the other), which is what a solid head does as it turns.
  Also true, and the 24 Dec audit did not say it: blocks_face keeps depth behind every traced head, seen square on.
- Asked him: the movement, or the people standing still? Picture: animations/head-shake-same-kit.jpg. If the movement: the face moves as ONE stiff flat piece, nothing stretched. The older (Milburn) drawing is not coming back.
- "Okay leave this for now. The head shake is fine. Though Angela's mouth looked really weird when she spoke" (24 Dec): the shake is passed; the "3D" question is PARKED by him: no change to how people are drawn until he names it.
- **Mouth, fixed in the tool for everyone from the front** (blocks_face.mouth, _lip): the tongue was lip-red and filled the whole opening, so it read as one huge pointed lower lip, worst on full lips. Now: teeth a third, then the dark, then a low darker tongue; the opening is rounded, the upper lip lifts, the lower one thins; "F" keeps its teeth on the lip.
  Looked at: eight mouth shapes on Rayner, Burnham, an invented man, Badenoch, Thor, Harry. Not looked at: mouths from the side (blocks_side, its own drawing, not changed). Clip: animations/head-shake-angela-mouth.mp4. No voice in it: her mouth moves to made-up timing.
- On the mended mouth, asked "Does Angela's mouth look right now? Y/N": **"1. Not really, no. But let's just leave it, it's a practice clip."** (25 Dec). So the mouth is NOT passed and is left as it is; no work on it unasked. It is the shared mouth (blocks_face.mouth), so the next film with somebody talking close up, facing us, will show it: look at the first talking close-up beside a finished film before sending, and tell him this note is still open.
- **JOB CLOSED 25 Dec.** Open, both his to name: the talking mouth, the "3D" look.
