# Auld Lang Syne, the small boat (round two, branch claude/auld-boats2; 31 Dec)

## Where it stands (31 Dec, 16:58)
- **Sam on the first animatic (16:50): "Fix this and make it seamless. Make the positions more natural and the whole thing more dynamic in movement. A whole boat shot at the end please".** Animatic before any full size (Sam, 16:32): no full-size render without Sam's yes in this chat.
- **Now one unbroken take, 16.9167 s = 203 drawings** (story/auld_boats-plan.txt), song `auld-lang-syne-film` from 19.0833 s. Danny Tommo is out everywhere.
  1. `leap` to 2.83 s: The Patriot and two men crouch on the side of their own rib, arms back, and spring across; the dinghy dips; the man gets to his feet; the camera goes in on the two of them.
  2. `face` to 8.42 s: fists up; he winds up and swings, stops short (4.7 s); the man ducks, hands before his face. From 6.3 s he falters, sighs, his fists come down; at 7.95 he opens his arms.
  3. `hug` to 11.33 s: on "hand" he throws his arms round him and lifts him off his feet (9.0 to 10.0), then they rock together; the man's arm closes round him.
  4. `joy` to the end: side by side, arms round shoulders; from 12.7 to 15.4 the camera goes out to the whole boat, 17 aboard hugging, waving and swaying, the rib and its last man behind.
- The shots are only for the plan: each begins with camera and people where the last one ended. Keep it so (the leg `pair` runs over the cut at 11.33 in both shots).

- **Sam, 16:58: "Patriot and his gang should be active and expressive in line with other films"; 17:15: "Y continue. Read acting notes for patriot films to understand his character".** How he moves (Patriots 3, "Jesus Christ, lads"; notes/learn/acting-weak/README.md; Sam's words in notes/ledger/sam/zjs1hdr8.md, m6nczeea.md): elbows out, both forearms flapping; eyes wide and darting (squint only for hatred); a thumb over the shoulder; each gesture held long enough to read, never a twitch. All in shot `face`. His eyes (and his gang's) are drawn more open for this film (`load` in source/auld_boats.py); brows stop at the rim of any balaclava (source/blocks_face.py `brow`).
- **Sam, on the second animatic: "The people disappear when we zoom on patriot. Make sure that doesn't happen. Get him into fight pose, give him a moment of reconsidering, have him shrug, have him pull the guy into a hug".** Cause: the close shots' `people:` lists named only the two men. Now everybody near them is in every shot, in the same places. Shot `face` is fight pose, chin in hand, shrug (`AB.shrugs`), and he takes hold; the arm flap and the thumb over the shoulder are gone.
- **Third animatic (animations/auld-boats-animatic-3.mp4), waiting for Sam's Y to full size.** Small clip without words: animations/parts/auld-boats.mp4 (406 frames at 24 = 203 drawings). To put right at full size: gangbig's raised fist touches The Patriot's head at about 12 s; the sleeves cross as the hug closes, about 9.8 s.

## For the film
- Mouths: the gang from "hand" (8.42), the travellers join at "trusty friend" (9.92), everybody "And give a hand of thine". Nobody's mouth moves before 8.42 (`voice: over`). No sound effects.
- source/blocks_auld_boats.py: `jumps` (crouch, spring, land from the side of a boat behind), `starts` (a lunge that stops short, a flinch), `held` (a hug: one's arm laid over the other; a hand come round from behind), `_cap` (`flat: gang coat, cap R G B`: a prayer cap).
- The plan's own check still lists: the leapers "off the deck" at the cut (they stand on the rib: right), and arms round shoulders "6 to 8 cm short" (measured from people standing still; look at the picture).
- source/songs.py `whole`: a length whose samples rounded one short stopped the render; mended for every scene.
- Look at the plan's faults through `source/auld_boats.py` (its `stills` or `final` print them): `film_plan.py faults auld_boats` alone stops with an error.

## Choices made
- The man (`dina`): thirties, short boxed beard, plain white knitted prayer cap, life jacket; played straight. The other travellers as before, never the joke.
- The Patriot keeps his balaclava: his feelings are in his eyes, brows, fists and body.
