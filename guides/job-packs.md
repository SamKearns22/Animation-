# Job packs: what each stage reads

**1.** CLAUDE.md (loads itself). **2.** One pack below, for the stage the handover names: only the sections it lists. **3.** Look-ups, only when a note or fault names one: a rule (`grep -n '^| 41 '
guides/film-quality-rules.md`), a kit piece (`python3 source/catalogue.py find "what you need"`). No guide is read end to end in a film chat, but the catalogue once, at planning.

**True for every pack:**
- **If it draws anything, or builds a tool that draws,** first read `guides/satire.md` "The look" (`sed -n '/^## The look/,/^## /p' guides/satire.md`). Solid 3D only for a shot Sam has said yes to, written in `notes/solid-allowed.tsv`.
- **Find code in one step:** `python3 source/page.py find "what you need, in plain words"` (or a code name); open only the lines it gives. What lives where: `guides/project-map.md`.
- **Known fixes** (a refused site, Wikimedia, speech timing, joins, splices): `notes/known-fixes.md` before trying anything else.
- The rulebook's "Working with Sam" has a part for each stage.
- Each stage's end: `python3 source/ledger.py stage FILM NAME`.

## Plan (Opus, high): the brief, staging, questions, the have / adapt / new list
Read: the rulebook's Working with Sam, "For planning and building"; `guides/preflight.md` Stages 1-2; `guides/satire.md` Start and Staging; `guides/tiktok-design.md` Hook Text. A mass crowd, a vista or wide action: `research/crowds-and-big-action.md` "The lessons".
Rules most often broken here: 86, 1, 74, 11, 10, 3, 38, 24, 102.
1. **When Sam gives the screenplay and title:** copy `notes/_template.md` to `notes/FILM.md` and write his brief into its checklist, word for word, one row a detail; then `python3 source/kitfilm.py begin FILM`. It puts the numbered brief, the empty have / adapt / new table and the proven way for each kind of thing the film has into `notes/FILM.md`.
2. **The list (rule 24):** read `guides/kit-catalogue.md` whole, once, and fill the table by meaning. `python3 source/kitlist.py check FILM` names what is missing; `kitlist.py sam FILM` prints the list that goes to him with the script. **A fight, a crowd or a vehicle in the screenplay** (Sam, 25 Dec: "We will do those when the next screenplay demands it"): the plan has no words for these yet, so teaching `film_plan.py` that one, for every film, is on the NEW list and built before the shots that need it; never code of the film's own.
3. **Every question in one message,** each with a recommended answer. **Then the beat sheet** (rule 74, `guides/beat-sheet-template.md`) as one message; on his Y write "Beat sheet agreed by Sam: DATE" at its top. Nothing is drawn before that.
4. **Then the acting notes** in plain words, shot by shot, every person ("Acting notes sent to Sam: DATE"), and for a group, ways to vary it (rule 94). Feelings by name from `guides/acting-set.md`.
5. **The film's words** (`python3 source/film_plan.py new FILM`; `guides/satire.md` Start), then the shot board (rule 11).
- **A real person:** their head is traced from their photos (`source/blocks_face.py`; how: `notes/blocks-faces.md` "How to draw a new face"). An actor in a role is drawn as the character: hair, beard, makeup and headgear from 5 or more in-character pictures out of 4 or more sources, never one poster (Sam, 18 Dec: "characters, not actors"). A hero is drawn handsome, not caricatured: no push, straight brows, open lids, a square jaw, from level, unsmiling photos without glasses. Check that every photo is of that person (`source/whophotos.py`).
- The shape of a brief: `prompts/_brief-skeleton.md`.
- **Reference photos:** Sam sends 2-3 when he has them; otherwise find them: for a feeling, pose, thing, animal or room `source/photofind.py` FIRST (our own list, nobody can refuse it); for a named person or place news pages and press galleries first, then free libraries that answer (Geograph, Pexels; not Wikimedia: Sam, 1 Jan). For a real person, 4 or more front or three-quarter photos from at least 6 sources; one failed try a source, then the next. Only when all six fail, one numbered list to him: what, which angle, why.
- **A site that refuses** (Sam, 25 Nov): never pose as a browser. If the block is the tools' own safety check, say so and try the page-reading helper (web-fetch) first. Otherwise ask him at once, as one numbered question, what would let it through.

## Build (Opus, high for new things; medium from a clear plan)
Read: the rulebook's Working with Sam, "For planning and building"; `guides/satire.md` Movement and One set, one plan; `guides/figure-rig.md` (people).
Rules most often broken here: 97, 104, 3, 28, 102, 96, 78.
- **A move the plan has no words for** is built by numbers: `source/moveplan.py`'s MAP.
- **Each new thing is drawn alone and looked at** at phone size, then full size, before anything is built on it; then the critique (rule 89): one pack a stage (`critique.py pack`, `record`, `fixed`), two goes, no third. Something on screen under about 4 seconds, or never over a third of the frame high, is only judged in its shot.
- **Every picture for Sam carries the paper look:** `house_look.for_sam` on the whole frame, then crop.
- At the end each new thing gets its catalogue row.

## Notes round (Opus, medium): Sam's notes, fixes, clips
Read: `guides/fix-pack.md` (it replaces the rest of this pack); the notes printout `handover.py start --film FILM` gives, not the file; the rulebook's Working with Sam, "For clips, animatics and finals".
Rules most often broken here: 30, 87, 105, 102.

## Checks and animatic (in the chat that has the film open): render, finish, send
Read: the rulebook's Working with Sam, "For clips, animatics and finals"; `guides/satire.md` Render.
- The animatic is one command and its checks run inside it. Then, for every video: `python3 source/finish.py CLEAN.mp4 animations/NAME-vertical.mp4 --film NAME`, from the clean render in `source/data/` (no sign-off unless `--signoff`).
- **A round of fixes:** the finish makes each note's before and now by itself (`animations/drafts/FILM-beside.mp4` and `.jpg`): look at the picture, send the video with the animatic (rule 105); a note with its own detector says `fix check: PASS/FAIL` at the finish, and a FAIL is never called fixed.
- **Clipping:** the report and a ringed picture per fault are in `source/data/world/FILM/T0-T1/`: open the pictures before fixing.
- **The next new film's FIRST animatic gets the closer look** (Sam's Y, 23 Dec): the render prints the one command (`blocks_look.py pack ... --record`; never `--film`). Read its pages in order, mend or name the faults BEFORE it goes to Sam, set what it found beside his own notes in `notes/blocks-seeing.md`, and ask whether to keep it. One film only until then.
- **The every-frame watch** (about a minute a second of film): offered in one line before a clip or animatic, run on his Y: `seeing.py render CASE --film MOD --span T0 T1`, `seeing.py watch CASE --film NAME`. Look at every flag at full size first and tell him only the real ones.
- Routine steps are chained into one command, with nothing written out between them.

## Final and posting (in the chat that has the film open)
Read: the rulebook's Working with Sam, "For clips, animatics and finals"; `guides/tiktok-design.md` The video file, Posting; `guides/preflight.md` Stage 5.
- `finish.py CLEAN OUT --film NAME`; `ledger.py log` lists what git does not hold.
- **The day a film is posted:** `source/data/beside/FILM` goes; its sound effects go in the store (`source/sounds.py add`, or `used` for one we had); add it to `source/data/freeze/films.json`, then `python3 source/freeze.py tag --push`. The first film posted after Open Wounds is also set against the 27 Nov estimate (`notes/archive/cost-spike-fix.md`, "Estimate to check"): its real cost beside what was said, told to Sam plainly, then "## Estimate checked" in the notes.
- **The film's end** (Sam asks for its lessons): `python3 source/kitfilm.py lessons FILM`. New films and jobs go into `notes/ledger/kinds.tsv`; recheck each RECHECK rating in `notes/process-breakdown.md` by judgement and send Sam the file.

### My accounts (Sam, 26 Oct)
**CranbriJoos** on every platform. TikTok (main): `www.tiktok.com/@cranbrijoos`. YouTube Shorts second: same name and picture (`profile/socials/`, the name poured in cranberry juice; Sam, 28 Dec); every Short's description and pinned comment points back to TikTok.

## A tool job (Opus, high to design; medium to build)
Read: the job's page (`notes/NAME-job.md`) and its line in `notes/next-jobs.md`; the tool's MAP.
Rules most often broken here: 86, 93.
- Its cost is process work: `ledger.py appcost JOB COST_USD --stage process`, never under a film.
- If it draws, its first sheet to Sam shows one flat person or thing beside a passed film's.
- **Before building, name the past notes it would have prevented and try it on those cases** (Sam's Y, 23 Dec): `python3 source/prevents.py find WORDS`, then `add JOB FILM ID yes|no "what was run, what it said"`; `rank` says which planned job goes first.

## A pose kit job (Opus, high to build a new pose; medium for notes on it)
Read: `guides/satire.md` "The look"; `guides/pose-kits.md`; the film's brief checklist. Rules most often broken here: 86, 87, 30.

## Film types
- **Satire-style film** (every TikTok film): `guides/satire.md`, from `source/film_plan.py`'s first 40 lines (the plan's words). A creature, fight, chaos, dance or remade footage: that part of `guides/best-practice.md`.
- **Motion-led films** (stunts, action): a quick animatic early, after the cast sheet.
- **Yuletide horror trailer** (a separate experiment): `guides/yuletide/yuletide-trailer.md`; nothing in that folder applies to the TikTok films.
