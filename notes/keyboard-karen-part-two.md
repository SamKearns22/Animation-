# Keyboard Karen, part two (shots 9 to 13): the building chat's page

**Sam's go, 29 Dec:** "Get another chat on building the film whilst this one edits what already exists. Make sure both sections are consistent with each other." This is his yes to build: no beat sheet is waited for. Send your beats and acting notes in plain words with your clip.
Two chats at once. **Chat 3** (session_01GznaASL4GCJB5yaUBxmmmX, the film's main chat) mends shots 1 to 8. **You** build shots 9 to 13. Look style and rules: CLAUDE.md, job-packs "Build", `notes/keyboard-karen.md` "Where things stand".

## Sam's words for it (29 Dec, word for word; copied into the brief checklist as rows 28 on)
> J and K. J looks annoyed. "Why would you expect me to know about that?"
> K (exasperated, holding up her hands): "You're clearly just a hypocrite."
> Back to them both. J looking quite annoyed now. In the background, a missile lands in the city and throws up black smoke and flame.
> K (mocking): "Gaza, Gaza, Gaza. That's all you people talk about, as if nobody else in the world is suffering."
> Close up. J: "You expect me to acknowledge the entire pantheon of suffering every time I open my mouth?"
> K (rolling her eyes, really irritated): Urgh, obviously!

## The same in both parts (never a second version of any of it)
- **One plan file.** Your lines are 8 to 12 and your shots 9 to 13, added at the END of `story/keyboard_karen-plan.txt`. Same people file, same places file, same film.
- **Where they stand:** `view: both`. J `at -0.24 3.45, faces right, turned in`. K `at 0.74 3.45, faces left, turned in`. Sam asked for this distance and for J turned towards her: do not change it.
- **The two of them (9 and 11):** `camera: view 1.16 times at 540 1056`, as in shot 3. K alone (10, 13): `camera: waist K` as in shot 2, or `chest K`. J close (12): `chest J` as in shot 4, or nearer.
- **Their faces run on from shot 5:** J was `concerned` (new feeling, for him in shots 1 to 4), now `irritated`, a step more in 11. K is accusing and cross throughout: `furious`, `exasperated`, `irritated`. **She never smiles** (Sam, 29 Dec: "no smile at the end"); mocking is in the voice, brows and head, not a grin.
- **Clothes, belt, sunglasses, ears, helmet** come from the people file and the shared tools. Mended by chat 3 on 29 Dec; never drawn again in your code.
- **The dead cat:** shot 5 ends with it hanging from her right fist (left of the picture) at arm's length (`R dangle`), flies round it. It cannot vanish. Chat 3's pick: she keeps hold of it for the rest of the film, lowered to her side in 9, swinging as her hands go up in 10. `karen_bits.extra` only draws it in shot '5': teach it any shot she is in. Tell Sam as an "Added:" line.
- **Dust** (`gaza dust`, `gaza whirl` in the places file) and the three old smokes run on the film's own time by themselves.
- **After the missile lands (11) its black smoke and flame stay** wherever that bit of the city is in view: 12 and 13 too. Played straight: Gaza is never the joke; the laugh is that she does not notice.
- Straight quotes and dashes as Sam wrote them; his Hook Text and voices are still to come (stand-in times).

## Who edits what
| chat 3 | you |
|---|---|
| plan lines 1 to 7, shots 1 to 8 | plan lines 8 to 12, shots 9 to 13 |
| people file; `blocks_*`; `actingset.py`; `places_gaza.py`'s dust | `karen_bits.py`; `karen_sound.py`; `keyboard_karen.py`; a NEW piece for the missile strike (its own section at the end of `places_gaza.py`; nearest: `gaza smoke`, `source/blast.py`), and its line in the places file |
Need a change in the other's column? A new arm pose is yours to add in `blocks_poses.py` as a new word; anything else, write it under "For the film". Commit small, merge the main line before every render and before every push, push to the main line as well as your own branch.

## When it is done
1. Look at your shots beside shots 3, 4 and 5 on one sheet (same sizes, line, distance, clothes, light) before Sam sees anything.
2. Send Sam a clip of shots 9 to 13 in your own chat (from the last second of shot 8, so the join shows). Ask only about what you drew yourself.
3. Push to the main line, then send chat 3 ONE message with send_message (it is waiting for the result, so this is rule 106's exception). Chat 3 joins the two and sends him the whole animatic.

## For the film (questions and requests for chat 3)
- **Sam's note, 29 Dec, typed in chat 4 on a still of shot 11** (his picture: references/keyboard-karen/sam/arm-over-vest-29dec.jpg): "Inner right arm eating into press jacket?" Every shot where J is turned in (3, 4, 9, 11, 12). The cut-off S is already mended (0ffb92cd). Still there after merging it: the sleeve covers the vest's edge down the chest, then the vest jumps out in front of the sleeve at the first dark stripe, a notch. MISTAKE, in the shared tool: `blocks_flat.draw`, "forearms out of sight behind the body": the far sleeve is laid over the body only inside a disc of .24 round the shoulder (`up_`), so where the disc ends the order flips in one step. It wants one unbroken line: the sleeve's inner edge running down into the body's side, or the vest in front all the way below the shoulder pad. blocks_* is chat 3's, so not touched here. Answered to Sam in chat 4 (a real fault, cause found, passed to the main chat).
- The arm note above: mended by chat 3 (28d577d3), merged here before the clip.
- A render of this film grows about 60 to 100 MB a frame in each helper (measured here, shots 9, 12, 13): four helpers ran the machine out of memory after about 240 frames. The frames are kept, so the same command again carries on. The whole animatic will meet it too: run it in a loop (`until COMMAND; do :; done`, 4 tries at most).

## Where it stands
- 29 Dec: opened by chat 3.
- 29 Dec, chat 4: lines 8 to 12, shots 9 to 13 built. NEW: `gaza strike` (places_gaza), arms `upheld` (blocks_poses), `karen_bits.CARRIED` (the shots she has the cat in), `karen_sound.burning`, flies low under 9, 10, 11, 13, the missile's rush; the blast is Sam's own recording (`sound: explosion`). Clip: animations/keyboard-karen-part-two-clip.mp4.
- Choices of mine told to Sam: the cat stays in her fist (chat 3's pick); the missile lands just BEFORE "Gaza, Gaza, Gaza", as his script has it; neither of them turns round.
- 30 Dec, 00:20: clip sent to Sam, clipping and room checks clean, looked at beside shots 3, 5 and 6. His answer is still to come: he has NOT passed shots 9 to 13. The blast is at gain .38: listen to it again under his first "Gaza" once his takes are in.
