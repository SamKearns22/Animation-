# FINISHED 26 Dec: Sam keeps the people as they are now (see the end)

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

## Findings and options (people that look 3D, chat 1, 25 Dec)
**Looked at:** our kit beside Listening and Learning, Milburn and Vetoed, still and drawing by drawing. How much is which is a judgement from looking, not a measurement: the movement is the bigger part, the standing drawing a real second part.
- **Movement (the bigger part).** In a head shake the middle of the face slid 24 units and its edge 7 (`blocks_face._slid`, `SHAKE_EDGE`): one lens gets about 15% wider while the other gets about 15% narrower, and the hair and jaw stay behind. That is how a turning ball looks. In Milburn the whole head (hair, glasses, chin) tips and slides as one card and nothing in it changes size.
- **Standing.** (1) A darker neck under the chin: a shadow, though the house style allows no shadow side. (2) Nostrils filled in black under a rounded tip: a nose seen from below. (3) Lips tinted with no outline, so the paper look laid a soft shadow under them and they looked moulded. (4) Pen lines that thin out at their ends round bags and folds. (5) Pale shine lines in dark hair. (6) Outlines perfectly smooth and the same on both sides, where the first films' are a little uneven, as scissors leave them.
- **Options, OFF by default** (`blocks_face.WAY`, or `HEAD_WAY=1` in front of a command; 0 is today):
  1. The whole head moves as one stiff card, slides a little and tips on its neck (`STIFF`, `TIPS`); a nod drops it whole. The drawing is today's.
  2. 1, and the face in plain cut paper (`paper`): one even line, no black nostrils, brows outlined, thin lips one line, neck the colour of the face, no shine in the hair. Every traced shape stays where it is.
  3. 2, and the head and clothes cut slightly unevenly by hand (`cut_by_hand`, `Draw._snip`, `Sheet.pt`, `Sheet.tube`).
- **Sent to Sam 25 Dec:** `animations/flat-people-options.mp4` (Now, 1, 2, 3 at once; three people standing, then glasses, long hair, beard, the King). Question 1: which one, for every film? My pick: 2.
- **Looked at:** full size and phone size on five faces. Arms folding tried in 3 before its sleeves were cut again. The clip was drawn just before the main line's shadow change of 25 Dec; stills after it look the same. NOT tried: walking, sitting, side views, balaclavas or children in 1, 2 or 3; long talking.
- **Off means off:** eight drawings of Christmas Preach (2, 7, 16, 18.5, 28, 35, 41 and 50 s) came out dot for dot the same as the main line's, merged 25 Dec. Tools: `notes/learn/look3d/bench.py` (stills, strips, a run), `join.py` (the labelled clip).
- **On his answer:** make the picked way the only one, take the others out; try walking, side heads (`blocks_side` draws its own: same finish needed there for 2 or 3), `turns: in`, balaclavas; `guides/satire.md` "The look"; the catalogue; one line in notes/christmas-preach.md, and tell him a half-drawn film would mix the two.
- **Seen, there today too, not mended:** two or three tiny black marks where the King's jaw meets his collar at the far end of a head shake, and on Rayner's collar beside her hair; the inner edge of her hair has no line and is ragged. Mend them with the picked way.

## Done (Sam, 26 Dec: "Keep it with how it is now")
- **His choice:** none of 1, 2 or 3. The people stay as the kit draws them: the face, the neck, the outlines, and the head shake and nod as they are. A choice, not a mistake (CLAUDE.md, Right first time 7). Do not offer these options again unless he brings the look up.
- **Taken out of the tool** (`blocks_face`, `blocks_flat`, `blocks_wear` are letter for letter what they were before; git has the options: commit de596a9). `notes/learn/look3d/bench.py` still draws today's people; its ways 1 to 3 and `join.py` need that commit.
- **Not mended, since he kept things as they are:** the tiny black marks at the King's and Rayner's collars. Told to him.
