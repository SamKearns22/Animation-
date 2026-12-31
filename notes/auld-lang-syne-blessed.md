# Auld Lang Syne: Russell Brand and Jesus in the cell (31 Dec; on Sam's OTHER account)

**State:** NOT STARTED. Its chat on the first account never ran (too many at once) and is closed. Sam, 31 Dec: "Anything not currently running give to me in a handover note that I can give to my other account". The chats on the first account cannot be messaged from the other one: they see this job only through the main line.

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
(to fill in: the lines to copy, what it can and can't do, seconds a drawing)
