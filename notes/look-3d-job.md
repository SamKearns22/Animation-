# Tool job: the new people look 3D to Sam (its own chat, Opus, high; his go, 25 Dec: "Do the two")

**Sam's words:**
- 24 Dec, on the head-shake clip: "Those people are clearly 3D models and not our house 2D flat style"
- 24 Dec: "Hold on. I am confused. I don't want to go back to Milburn style drawing. I want us to use the flat 2D kits we spent the last few days building and making our standard style."
- 24 Dec: "Okay leave this for now." (parked until he named it; he named it 25 Dec)
- 24 Dec, before it: "I swear he's also a 3D model from the front and not flat 2D."
- 25 Dec, on the mouths: "what you appear to be doing is trying to animate mouths in a 3D fashion rather than using 2D dialogue paper cut outs like we did for all of our previous films"
- 25 Dec: FilmCow is "a flat 2D deadpan style" and "it should be in the house style document" (it is: guides/satire.md, "The look")

**What he wants:** the flat people we have now, really reading as flat 2D cut-outs, moving and still. NOT the older Milburn drawing back.

## Known already (check it, don't trust it)
- The people in that clip are drawn by today's kit (blocks_people, blocks_flat, blocks_face). Asked then whether it was the movement or the people standing still, he did not say: parked.
- **Movement, likely:** in a head shake `blocks_face._slid` with `shake` widens the near side of the face and narrows the far side (one lens bigger than the other), as a turning solid does. The nod slides the middle most and the edge least: the same trick. `turned` (25 Dec, the shop queue) places each part by measured depth. A flat cut-out moves as ONE stiff piece.
- **Still, possible:** `blocks_face` keeps depth behind every traced head, seen square on; features are laid on it (`on_skin`), hidden by it, and a lit look can come from soft shadows (`house_look`), folds and bags as fine lines, a rounded jaw.
- **The mouth is done** (Sam picked 1, 25 Dec; notes/mouth-job.md): cut-outs on a still face, no jaw drop. Do not reopen it. How that chat found the fault may help: drawing-by-drawing strips of the old films beside ours, then the one thing that differed. Tools: notes/learn/mouths/chart.py, bench.py.
- Earlier audit: notes/flat-audit-24-dec.md. The clip: source/head_shake.py, animations/head-shake.mp4, animations/head-shake-same-kit.jpg.

## What to do
1. Put our people beside the flat films he likes (Listening and Learning, Milburn, Vetoed), still and moving, drawing by drawing, and name exactly what makes ours read as solid. Say how much is the movement and how much the standing drawing.
2. Build two or three real answers as options, OFF by default; at least one where the head moves as one stiff flat piece. The likeness stays. Look at phone size and full size on several people: glasses, long hair, beard, the King.
3. Send Sam ONE short labelled clip or picture in this chat with ONE numbered question, your pick first.
4. On his answer: the one way for every film, in the tool; `guides/satire.md` "The look", the catalogue, this page, the main line.

## Limits
- Christmas Preach, chat 4 (session_01J1JB7ZqqXbwooGdJnxASnY) is drawing its film with the same files: nothing it uses may change before Sam's answer; small edits, merge the main line often; prove with the options off that frames come out dot for dot the same (this is how the mouth chat did it). After his answer, write one line in notes/christmas-preach.md, and tell him that a film half drawn would mix the two.
- Ask Sam only about the look of the people. Never about the film.
