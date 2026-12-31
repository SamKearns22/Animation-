# Auld Lang Syne: Russell Brand and Jesus in the cell

## Where it stands: ROUND TWO (31 Dec, 16:25; this part wins over everything below)
**Sam's note:** "use the cell from Blessed. Don't do a cut in the middle of the scene. After they both do finger guns, make Jesus do underarm farts and have Russel burst into hysterical laughter."
**DONE, small clip:** `animations/parts/auld-blessed.mp4`, 540 x 960, 84 frames (7.0 s), 59.0 to 66.0 of the film. One unbroken shot, the camera easing in slowly. Finger guns both ways to 2.2 s; Jesus, deadpan, one hand right across his chest and up under the other armpit, pumps that elbow; from 3.0 Brand notices, from 3.4 he is doubled over, eyes shut, slapping his knee, to the end; from 4.6 Jesus is pleased. Nobody sings.
**Sam's note on the first full size (31 Dec, 16:35):** "Shouldn't his hand be going under his armpit?" It had gone inside the robe and stopped mid-chest, like a mitten. Now it is outside the robe, up in the armpit, and the pumped arm lies over it.
**Sam's last note (31 Dec, 16:45):** "Give Russel a black eye and a cut lip and we're done here." In references/faces/brand/trace.py: the bruise is two `shades`, the lip is `cut` in `mouth` (new in source/blocks_face.py, `_cut`: a split lower lip that goes with the mouth; heads without it are drawn as before). To take them off for another film, delete those.
**Pumps land at (clip seconds):** 3.0, 3.5, 4.0, 4.5, 5.08, 5.58, 6.08, 6.58. **Sounds:** one of `armpit fart 1` to `4` on each, in the plan's `sound:` lines; the clip carries them with the song.
**Added:** three short lines of air under the elbow at each pump, so the joke reads with the sound off. To take them out: delete `extra` in source/auld_blessed.py. The window shows night, not Blessed's day.
**Lost:** arm in arm and their singing (the brief has nobody sing). The old moonlit cell is still in the places file (`cell night`).
**Full size, DONE (31 Dec, 16:33, Sam's Y in this chat):** `animations/parts/auld-blessed-full.mp4`, 1080 x 1920, 7.0 s, no stamp, the same picture as the small clip. To draw it again: `python3 source/auld_blessed.py final out/auld-blessed-full.mp4 --nostamp` (about 4 minutes).
**How:** place `blessed cell` in story/auld_blessed-places.txt; arms `tucked`, `wingup`, `wingdown`, `slapup`, `slapdown`, `belly`, and `hysterics` and `puff`, in source/blocks_auld_blessed.py. The pump and slap times stand in the plan's `arms:` lines and in PUMPS and SLAPS of source/auld_blessed.py, the pumps in the `sound:` lines too: change them together. source/blocks_flat.py now reads f['fold'] (how far a body facing us may fold forward; left out, .84 as before, so no other film changes).

# Round one (older)

**State:** DONE (31 Dec). Drawn and looked at: Russell Brand, Jesus Christ, their finger guns, arm in arm, the cell at night. The scene as a finished small clip, exactly 68 drawings: `animations/parts/auld-blessed.mp4`. The picture: `notes/auld-lang-syne-pics/blessed-group.jpg`.

**The film:** a New Year's satire for TikTok, to go out for New Year, so time is short. People from Sam's earlier films sing Auld Lang Syne, one scene each, to `music/auld-lang-syne-vocals.mp3`. Another chat does the running order, the timing and the joining; this job is one scene's people, place and pose.

**Sam's words:** "Russel brand and Jesus Christ hanging out in his prison cell (Blessed)", then, for the scene: "Russell Brand singing in his cell with Jesus Christ, arm in arm". **Newest (31 Dec, 13:57):** "doing finger guns at Jesus who does finger guns back, big smiles".

**Newer from Sam (31 Dec, 13:57 and 14:00):** "Brand: doing finger guns at Jesus who does finger guns back, big smiles". So the scene is: Brand's finger guns at Jesus, Jesus does them back, big smiles; then arm in arm, singing (about 6 seconds in all). And: "save on usage only draw front on images of characters unless required by the scene": both are drawn FRONT ON ONLY, turned in a little for the finger guns only if they don't read from the front. No side views, no backs, no separate sheet of the people.

**Read, in this order:** `notes/auld-lang-syne-parts.md` "True for every part" (all of it holds here except its line on messaging a chat); the row `blessed` in `notes/auld-lang-syne-scenes.md`; `sed -n '/^## The look/,/^## /p' guides/satire.md`; `notes/blocks-faces.md` "How to draw a new face". Then look at `animations/blessed.mp4` (who he is, what he wears) and `animations/first-strike-vertical.mp4` (how we draw now).

## Build, in this order (push each to the main line as it is finished)
1. **Russell Brand,** head traced afresh for the flat kit into `references/faces/brand/`. Photos here: `references/traitors/b01` to `b10`, `references/blessed/likeness`. Grey prison sweatshirt and joggers, white shoes, topknot, grey-streaked beard (`source/blocks_beard.py`). His old look, for colours only: `story/blessed-people.txt` `brand_prison`. The long hair down only if quick.
2. **Jesus Christ:** the familiar church-painting figure with an invented face, nobody real: Middle Eastern, brown skin, long dark hair, beard, long-sleeved off-white robe, sandals. Kind, patient, a little weary; played straight and with respect. A plain flat gold ring behind the head only if it looks right; no glow.
3. **Finger guns first (Sam, 13:57):** Brand does finger guns at Jesus, Jesus does them back, big smiles on both (the kit has a pointing hand: `points`); prove both hands at phone size. **Then arm in arm, singing, swaying gently in time.** Elbows linked, both facing us, mouths moving by themselves (`source/blocks_speech.py`; the song's Scots words are already in it). Standing or side by side on the bunk, whichever looks better; no arm through a body. Build it as a pose any two neighbours can use, in this job's own file, because other scenes need people holding on to each other. First look at the main line: the bunker chat (`source/blocks_auld_kyiv.py`) may have saved arms round shoulders by then; use it if so.
4. **The cell at night:** Blessed's own (`story/blessed-places.txt`, place `prison`, view `cell`), or if the bunk faces us better there, the moonlit one (`story/patriots5-places.txt`, place `cell`, view `cell_front`). One wide camera on both of them, one from the waist up.

## Files (nobody else edits these)
`python3 source/film_plan.py new auld_blessed` makes source/auld_blessed.py and story/auld_blessed-{people,places,plan}.txt. Drawing code: `source/blocks_auld_blessed.py`, `source/places_auld_blessed.py`. Branch `claude/auld-blessed`, and the main line `claude/create-claude-md-oe8z4g` (fetch and merge first every time; eight other chats are pushing to it).

## Done means
`notes/auld-lang-syne-pics/blessed-group.jpg` (both, arm in arm, mid-song, in the cell, 1080 x 1920) (no sheet of the people); "For the film" below filled in; catalogue rows; **State** at the top changed to DONE; all pushed to the main line. Then send Sam the group picture in your own chat and say it is saved. Ask him nothing about the film; open no further chat.

## Then make the scene itself (added 31 Dec, 14:04, by the chat that joins the film)
Your scene as a finished shot from your own files: exactly 68 frames; its place in the song and its line are in the table "Make your own scene" at the foot of `notes/auld-lang-syne-scenes.md` (row `blessed`). What happens: finger guns, both ways, big smiles; then arm in arm, singing (shot 8 in `notes/auld-lang-syne-beats.md`). Small clip only, pushed as `animations/parts/auld-blessed.mp4`; no full-size render until Sam has said yes to the joined film. The shared singing tools are explained in the same scenes page.

## For the film
**The clip:** `animations/parts/auld-blessed.mp4`, 540 x 960, 5.6667 s, no stamp. It starts at 53.8333 s of the film (82.1733 s of the track) and carries that stretch of the song, for checking; lay the whole track over the joined film as planned.
**Full size, only after Sam's yes to the joined film:** `python3 source/auld_blessed.py final animations/parts/auld-blessed-full.mp4 --nostamp`, in the background, its log watched.
**To put them in another plan:** copy the two shots from `story/auld_blessed-plan.txt`, the people from `story/auld_blessed-people.txt`, the place `cell` from `story/auld_blessed-places.txt`; the film's own `extra(t)` must call `blocks_auld_blessed.extra(FROM_PLAN, t, 'brand', 'jesus')`, as `source/auld_blessed.py` does (without it Brand's hand does not come through Jesus's elbow).
- Finger guns: `brand arms: gunsright | firedright by 0.75 fast | gunsright by 1.0` (the one on the left of the picture), `gunsleft` / `firedleft` for the other. Face `beam` is a big open grin, on these two heads only.
- Arm in arm: `brand arms: L through, R hang` and `jesus arms: R linked, L hang`, .52 m from middle to middle, both `sways: some`.
- The shot after the finger guns needs `join: later`, or their arms start it still doing finger guns.
**It can't:** arm in arm works only standing, facing us, for two people of about these sizes, the one on the left of the picture putting his arm through; finger guns only from the front (turned in up to 14 degrees); closer than 1 m apart the finger guns overlap.
**Mouths:** drawn again 31 Dec, 14:43, to the corrected word times (commit 2e902a9): "lang" from 2.83 s, "syne" from 4.23 s of the clip. "For auld" falls in the finger guns, where they hold their grins and do not mouth it.
**On screen:** the small clip carries no words on it (stills do); the words go on with the joined film.
**Speed:** about 1.4 s a drawing small, 15 to 25 s for a full-size still.
**The clipping check flags the arm in arm** (Brand's forearm and hand "into jesus's body" by 8 to 9 cm, the whole second shot). Looked at, frame by frame: the drawing shows his hand resting on Jesus's forearm, nothing goes through anything. The check works out where the arm is in depth, and the pose has no depth of its own for a hand laid over by `extra`. Expect the same line again at full size.
**Not checked:** the blind name test on Brand's head (his likeness was judged by eye beside his photos only); real sizes of the window and the bed (the tool has none to compare with).
