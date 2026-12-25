# Tool job: shoulders, arms and how a person stands; and the pointing hand (its own chat, Opus, high). The film Christmas Preach waits for it.

**Sam, 25 Dec, word for word:** "Kit test review in separate before continuing: the connecting area between arms, shoulders and torso is still incorrect. Look at the way he stands, the way arms hang, the way the shoulder curve goes into the pocket torso. Please find a variety of animation references to check this area and see where we are going wrong with the anatomy. Pointing finger too penis-like, not pointing straight, unnerving."
**"Still": the third time** (notes/body-kit.md rows 6 and 7, 23 Dec: "the seam of the inner arm where it meets the torso is a bit stiff"; "It isn't quite right still"). Rule 30: say why the first fixes failed before changing anything.
**Look first:** `references/shoulders/ours-before-25dec.jpg` (the King, shots 1, 2 and 4), beside `references/christmas-preach/sam-1` and `sam-3` (the real man, same suit).

## Why the two earlier fixes failed (the film chat's reading; test it against the references, do not take it as given)
Both moved the LINE (`_armhole`, `SEAM`, `_shoulder`, `_flow` in `source/blocks_flat.py`). Neither touched the SHAPES under it: where the shoulder joint sits, how wide the body is there, how thick the sleeve is at its top, the angle the arm hangs at.

## What can be seen wrong in ours
1. **Standing (shot 2):** collar, shoulder, sleeve and hand make one sloping tent, widest at the hands. There is no shoulder point: no place where the coat stops going across and turns to go down.
2. **Hanging arm:** it leans out from the body all the way and never comes back in, a wedge of background between wrist and coat. The real man's hangs almost straight down against his side.
3. **The seam runs into the chest pocket:** the inner line of the sleeve starts right under the pocket square, on the chest, not at the armpit. So the top of the sleeve takes in part of the chest.
4. **An arm lifted aside (shot 1):** the top of the arm is a ramp from the neck; no shoulder shows and a stray crease floats on the chest.
5. **An arm brought up in front (shot 4):** the forearm is a loose tube laid over him; nothing joins it to his shoulder.
6. **The body** is a straight box from armpit to hem: no chest, no waist. Both sides are mirror images, so he stands like a cut-out.

## What to do
1. **References first, and a variety:** at least eight different animated styles with suited or jacketed adults, front on, arms hanging, one arm out, one arm up in front, side on: flat adult cartoons (American Dad, Family Guy, King of the Hill, Archer, BoJack Horseman, Rick and Morty, F Is for Family, The Simpsons), FilmCow (Sam's own reference), and a real jacket and an anatomy drawing of the shoulder. Save them with their sources in `references/shoulders/`. Each measured the same way, as numbers beside ours: shoulder width in heads, where the shoulder turns, the hanging arm's angle, sleeve width at top, elbow and cuff, where the inner line starts and stops, the gap at wrist, chest to waist to hem.
2. **One picture for Sam:** the references and ours side by side, what differs marked, in plain words. Send it with the repaired drawing, not before.
3. **Mend the shapes in the tool, for everyone,** front, side, back and turned in: every build, suit, coats, lab coat, polo, jumper. Standing, arms hanging, hand on a chair, folded, hips, pocket, arm out, arm up in front, walking. Nothing by hand for one person or one film.
4. **Standing:** a relaxed, natural stand that is not a mirror image. (Sam once called weight on one leg awkward: guides/figure-rig.md 2. Look for it in the references, keep it slight.)
5. **The pointing hand** (taken over from the King's chat, whose question about it is now answered: no). It must point straight, read as a pointing hand at once, and unsettle nobody. The faults: one fat round-ended finger on a ball, drooping sideways, skin-coloured, no knuckles. Our hand is a plain circle (Sam); look at how flat styles with simple hands point at the viewer and across, then send Sam two or three different drawn answers, your pick first. Each must be looked at by itself, small and large, for exactly what he saw.
6. **Look as a stranger would,** phone size and full size, before he sees anything.

## At its end
In this job's own chat: one picture of the King before and after beside the references; one of six or more different people standing, front, side, back and turned in; the pointing hands. His Y or notes come there. Catalogue row; guides/figure-rig.md 2 and 3 corrected where the measuring proves it wrong.
**On his Y:** redraw the film's six shots, look at them, push, then open the film's next chat (`Christmas Preach, chat 3`, Opus, high) from "Where things stand" in notes/christmas-preach.md. Do not message the film's chat 2 or the King's chat: both are finished (rule 106).

## Alongside other chats
Yours: `source/blocks_flat.py`, `source/blocks_poses.py`, `source/blocks_wear.py`, `source/blocks_uniforms.py`, `references/shoulders/`, `references/hands/`, this page. Not yours: the film's plan, places and notes, but for redrawing at the end. `claude/dumbsday-v2-final` changes `blocks_flat.py` and is not on the main line: look at it first. Merge the main line before each push; push small and often.

## Where it stands
- **25 Dec, chat 1 (session_01J1JB7ZtHNa1TniHi39PWya): FINISHED. Sam, 25 Dec: "Yes better" (bodies), "Y that will do for now" (the finger).** The six shots are redrawn; the film's chat 3 has the film. Sent: `animations/shoulders-1-before-now.jpg`, `shoulders-2-people.jpg`, `shoulders-3-pointing.jpg`. Asked: 1 the bodies, Y or notes; 2 which pointing hand, 1 (straight at us) or 2 (off to one side).
- **Sam, 25 Dec, on the pictures: "Yes better but I only want to see the pointing finger."** Read as: the bodies pass (Y); on the hand, one finger only, no curled fingers, no thumb. Redrawn so (`point_hand`; `ACCUSE = 3`, off to one side of us; the straight-at-us hand with one finger is a ring on a ball, dropped). Sent `animations/shoulders-4-finger.jpg`; waits for his Y to the finger alone.
- **Sam, 25 Dec, on that: "Single finger as a circle pointing towards camera".** Done as asked (`point_at_us`, `TIP_AT`; `ACCUSE = 1`): the hand's circle and one smaller circle, the fingertip end on, breaking its top edge. Sent `animations/shoulders-5-finger-at-us.jpg`; waits for his Y.
- **Why the earlier fixes failed, measured:** the shoulder joint sat INSIDE the chest (King: 17 cm out, chest 21 cm), so the sleeve had to start on the chest and the arm had to splay to clear the body. Moving the line could not cure it. The film chat's reading was right.
- **Mended in the tool for everybody** (`source/blocks_flat.py`): `JOINT`, `CHEST` (`_trim`), `LEAN` and `_easy` (`_flow`), `_slope_line` and `_shoulder`, `SEAM` and `_armhole`, `_sliver` (a thread of background between arm and coat is cloth), `SET_BACK` (side on). Resting arms in `blocks_body.frame`, the feet in `blocks_poses.stand`, a lifted arm takes the shoulder up (`lay`), hands held out keep the elbow at the side (`out`, `shrug`). Jackets 2.5 cm shorter. An overcoat's pocket the arm would nearly hide is left off.
- **The pointing hand:** `blocks_poses.point_hand`, `point_at_us`, `ACCUSE`. Tried and dropped: a thumb up beside the fingertip (an "OK" sign), one finger straight up (rude).
- **Looked at:** eight people in four views; the seven, Thor, Harry, Ron, The Patriot; folded, hips, clasped, behind, thinking, chin, mug, bag, shrug, raise, wave, pocket, sitting (side and front), the walk (front and side); the film's six shots. fights, dances and all seven kinds of crowd. **Not looked at:** falls, lying down, and Dumbsday's heroes (redrawn only from their own branch).
- **Look with:** `notes/learn/shoulders/stand.py OUT.jpg K:front M:right:hips ...` (who:view:arms), `pictures.py`.
- `python3 source/kittests.py`: knee_one_shape fails, and fails the same on the code from before this job (the retired solid body); nothing done.
- **On his Y:** the page's "On his Y" above.
- **For the film:** the slack rope in shot 5 now ends beside the King's hand, so he seems to hold it: look when it is redrawn. Shot 4: the hand sits higher, clear of the subtitle.
