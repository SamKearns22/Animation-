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
- Not started.
