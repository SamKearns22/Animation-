# Job packs: what each stage reads (Job J, 10 Nov; Sam: Y)

Three layers of reading. **1. The core** (CLAUDE.md, loaded by itself). **2. One pack below**, for the stage the
handover names: only the sections it lists (`grep -n '^## ' FILE`, then read those lines). **3. Look-ups**: a rule
by number (`grep -n '^| 41 ' guides/film-quality-rules.md`), a kit piece by name (`grep -n -i NAME
guides/kit-catalogue.md`), only when a note or a fault names it. The whole rulebook, satire.md or the catalogue is
never read end to end in a film chat. Each pack's "Bite" rules are the ones its stage breaks most.

**Every pack that draws anything, or builds a tool that draws (Statement Three, Sam's Y, 23 Dec):** first read `guides/satire.md` "The look" (`sed -n '/^## The look/,/^## Movement/p' guides/satire.md`): flat 2D, circle hands. Solid 3D only for a shot Sam has said yes to, written in `notes/solid-allowed.tsv`.
Every pack: the rulebook's "Working with Sam" (word for word from CLAUDE.md) has a part for each stage; the pack names
it. `guides/rule-history.md` is read only when a rule is being changed.
**Find code in ONE step, never by hand first** (R16, Sam 29 Nov: the lookup must reach 100% of the project): `python3 source/page.py FILM find "what you need, in plain words"` searches every file in source/ (the kit, the checks, other films, the tests; FILM may be a new name before the film has code) and gives FILE:LINE best first; open only those lines. Kittest finder_reaches_whole_project.
**Where is it?** `guides/project-map.md`: one page, what you want to do -> the one file to open (made by `python3 source/projectmap.py`; searches skip dead code, the page says which).
**Known fixes (R9, Sam 5 Dec):** a refused site, Wikimedia, speech timing, joins, splices: read `notes/known-fixes.md` (one page) before trying anything else.

## Plan (Opus, high): the brief, staging, questions, the have / adapt / new list
- **Find code in ONE step, never by hand first:** `python3 source/page.py FILM find "what you need, in plain words"` (the top of this page).
- When Sam gives the screenplay and title: `python3 source/kitfilm.py begin FILM` (the film's start: the kit tests run in the background; rule 90). It also writes "Kit found at the start" into the notes (B3, 27 Nov): the numbered brief with the empty have / adapt / new list, and the face tool started for each real person whose front photos are filed as `references/faces/NAME/NN-front-WHERE.jpg` and named in the brief (no brief yet: `kitfilm.py lookups FILM` once it is written). File a new person's photos there before `begin`.
- **Read the film's "Methods for this film" before planning** (Right first time step 2, 5 Dec): `kitfilm.py begin` writes the proven way for each kind of thing the film has (hair by style, likeness, a woman's build, sitting, seen from behind, crowds, light, touching, lying, attacks, nods) and each kind with NO PROVEN WAY YET (practise it first or tell Sam plainly). Again after the brief or cast changes: `python3 source/methods.py film FILM`; all of them: `guides/methods.md`.
- When Sam asks for the film's lessons: `python3 source/kitfilm.py lessons FILM` first (the film's end: the kit tests; rule 90).
- Read: the rulebook's Working with Sam, "For planning and building"; `guides/preflight.md` Stage 1-2; `guides/satire.md` Start, Getting it right first time, The acting list;
  `guides/tiktok-design.md` Hook Text; the film's notes from `notes/_template.md`.
  Acting: pick each feeling and gesture from the passed set, `guides/acting-set.md` (code `source/actingset.py`), never a guessed setting.
- **Beat sheet before any drawing** (R10, Sam 5 Dec; rule 74): once the shots are locked and before any drawing or
  the first animatic, write `notes/FILM-beats.md` from `guides/beat-sheet-template.md`: one block per shot, for each
  line a few plain words on what the person wants, what they feel, what the viewer must notice, where the laugh is.
  Send it as one message; Sam answers Y or fixes lines; then write "Beat sheet agreed by Sam: DATE" at its top. The
  acting list and the meaning beside each move (R8) are written from the agreed beats. Handover end stops a new film
  drawn without it (kittest `beat_sheet_agreed`).
- **Acting notes after the first answers** (rule 74, Sam 28 Nov): once Sam answers the first questions, the next reply
  sends him the acting list in plain words, shot by shot, every person (silent ones too), and the notes get "Acting
  notes sent to Sam: DATE" (handover end stops without it).
- **A group on screen** (rule 94, Sam 28 Nov): before its movements are built, offer Sam a few ways to vary the group's
  behaviour (timing, size of moves, small actions, personalities); his yes or no either way; the notes get "Crowd
  variety offered to Sam: DATE".
- Only when a shot has a mass crowd, a big vista or wide action: `research/crowds-and-big-action.md` "The lessons"
  (guidelines, not rules; Sam, 13 Nov).
- **The list: have, adapt, new (Sam's Y, 23 Dec).** `kitfilm.py begin` (or `lookups FILM` once the brief is written) puts the numbered brief and an empty
  table in the notes. READ `guides/kit-catalogue.md` whole, once, and fill it by meaning; `python3 source/kitlist.py check FILM` names what is missing;
  `kitlist.py sam FILM` prints the one list that goes to Sam with the script. A NEW thing is drawn alone and critiqued before the cast sheet (rule 89).
- **No predicted price** to Sam or in the notes until three films are measured on the weekly meter (Sam's Y, 23 Dec; `ledger.py estimate` refuses). Each
  stage's end still runs `ledger.py stage FILM NAME`.
- **One thing later in the build:** `python3 source/catalogue.py find "what you need"`; the film's own list is filled by reading, above. **An actor in a role** (Sam, 18 Dec: "characters, not actors"): take the look (hair, beard, makeup, skin, headgear) from a broad set of the film's own in-character pictures (Sam, 18 Dec: 5+ per character from 4+ sources: film stills, trailer frames, promo images, posters; never one poster; `references/FILM/character-NAME-NN-WHERE.jpg`), what they agree on; real photos only for the face measures. **A handsome hero, not satire** (Sam on Reed, 18 Dec, the fourth note: "very unhandsome ... he is very handsome"): `--satire` caricatures (strength 1.6 pushes each feature 1.6 times as far from average as the photo), which makes a good-looking face plain; run `facepick.py ... --hero` (it asks hero or satire and will not start without; Pascal: likeness rose 79% to 88%, still first), measure from glasses-free, unsmiling, level photos, and check the brows (straight), lids (open), jaw (square) and the cut's sides (`wedge`, short) before Sam sees it. **A real person:** `facepick.py NAME OUT FRONT.jpg ... --hero|--satire
  --says "beard=.., glasses=.., age=N"` (about 2 min), then a people-file block (`head: house NAME, hair PIECE, look
  detail`, copy May's in `story/brexit-is-done-people.txt`). facepick prints the hair piece that fits, or **NEW: no hair
  piece fits**: that is a NEW row in the list. Pieces: swept, back, bob, bald, braids, long (straight, middle
  parting, past the shoulders; B2). A beard over 0.4 of the lower face is drawn solid and short in the hair's colour
  (B1; `--says beard=stubble|full|grey` overrides; `beard: short C` in the people file). `people.colour_faults(FILM)` names skin, hair or beard far from
  the photo; put it right with the file's `skin:` / `beard: boxed C` lines.
- Each stage's end: `ledger.py stage FILM NAME` also keeps that stage's steps (for comparing films later).
- Bite: 86, 1, 74, 11, 10, 3, 38, 24, 102 (each NEW move row: its numbers plan, `moveplan.py`). Tools: `kitlist.py`, `plan.py`, `catalogue.py`, `rough.py board` (then `sent --board`).
- **Reference photos and reporting (full network access since 12 Nov):** I send 2-3 when I have them; otherwise search
  once, slowly, 3 per place at most: **news pages and press photo galleries first** (Al Jazeera galleries, AP, Reuters,
  euronews, dpa, local papers), free libraries (Wikimedia, Geograph, Openverse, Pexels, Unsplash) only when the news
  has nothing. **One failed try per source, then the NEXT source** (Sam, 29 Nov, twice: "the internet is flooded with photos of these people"): for a real person find 4+ front or three-quarter photos myself from at least 6 different sources (image search first, then news, wire and press sites, then free libraries; plain honest downloads, never posing as a browser) before ever asking Sam; only after all six fail, one numbered list of what to find, which angle and why. Example: notes/learn/photos/.
- **A site that refuses (Sam's Y, 25 Nov: "Always ask for permissions when a site fails like that and I'll happily
  grant it"):** when a site refuses me (a download blocked, "too many requests", a login needed), I ask Sam straight
  away, in one numbered question, what would let it through (a permission, a key, or another site), instead of giving
  up. If the block is my tools' own safety check, which Sam can't switch off from his phone, I say so plainly and try
  the app's page-reading helper (web-fetch) first. Saved example: notes/learn/site-refusal/r7-chat1.md.

## Build (Opus, high for new things; medium from a clear plan)
- **Find code in ONE step, never by hand first:** `python3 source/page.py FILM find "what you need, in plain words"` (the top of this page).
- Read: the rulebook's Working with Sam, "For planning and building"; `guides/figure-rig.md` 2-4, 5c (people); `guides/satire.md` Movement, One set one plan; `guides/pose-gallery.md`
  only the rows the film uses; `guides/critique-checklist.md` (what the critique will ask).
- Bite: 97, 104, 3, 28, 102, 96, 78 (rules that need reading); what the kit does by itself is the "Built in" table in `guides/kit-catalogue.md`. **A new or complex move is built by numbers** (rule 102): follow `source/moveplan.py`'s MAP, steps 1-8, and `record()` the plan before drawing.
- Tools: `critique.py pack/record`, `posegallery.py`, `compare.py`, `codemap.py`.
- Critique: ONE pack per stage (`"stage"` in the spec), two hunts, then `critique.py fixed`; a third is refused.
  A Glimpse (rule 24) is the exception to "drawn alone": one view, one pose, no sheet of its own; its panel is its
  shot's frame at phone size plus one 2x crop, marked `"glimpse": true`.
- **A `LOOK (phone size)` line (Right first time 3):** the people, places or pose tool just made a new or changed piece and drew it as a phone shows it (`notes/phone/FILM/`): open that picture then, as a viewer, before building on it.
- At the end: each new thing that passed the critique gets a row in the catalogue's "Passed the critique".
- **Every picture for Sam carries the paper look (rule S7, Sam 3 Dec):** `house_look.for_sam` on the whole frame, then crop (a film's `still()`); checks read the clean frame.

## Notes round (Opus, medium): Sam's notes, fixes, clips
- **First, the one-page fix pack, `guides/fix-pack.md`** (cost-spike fix 4, Sam's Y, 27 Nov): each note marked
  (`notesteps.py note`), found (`page.py show`), its functions' users and kit tests asked (`touch.py NAME`), the
  RERUN line run; it replaces reading the rest of this pack for a fixing chat.
- Read also: the rulebook's Working with Sam, "For clips, animatics and finals" (clips, Hold, critique-fix rounds).
- Read: the notes printout `handover.py start --film` gives (Where things stand and the unticked notes; startup-fixes 3), not the file; then, for each note, ONE look at the code:
  `python3 source/page.py FILM show "note words"` (~40 numbered lines of the functions it touches). No greps or sed
  ranges on film files first; only if `show` misses, `page.py FILM find` or a second `show` in the thing's own words.
- Bite: 30, 87, 89 (with 56, 76, 79 in it), 102 (a move note: fixed in the numbers plan, then every body part looked at where it changed). Tools: `critique.py where/before`, `final OUT --small --span T0 T1`.
- A note about framing or staging (where people are, the camera, what is in frame): `staging.py restage FILM SHOTS
  --note N "words"`, then 2-3 numbered framings (`staging.py options`, one the script's camera line), Sam's number
  (`staging.py pick`), the shot as built on the board (`rough.py board FILM OUT.jpg --shots S`); a clip of that shot
  is refused until then (lesson staging-stills; a wrongly flagged note: `staging.py notframing FILM N "why"`).

## Checks and animatic (Sonnet): pre-flight, check sheet, render, send
- Read: the rulebook's Working with Sam, "For clips, animatics and finals"; `guides/satire.md` Before every render, Render, If a check fails; `guides/preflight.md` Stage 3.
- Bite: 93, 89 (critique, advice only). The animatic is one command and the checks run inside it ("Built in", `guides/kit-catalogue.md`). Tools: the render; `preflight.py NAME OUT --text` if wanted; `finish.py`.
- **Routine writing (R16, Sam's Y, 29 Nov):** routine steps are chained into one command (pre-flight, render and
  `finish.py` in one step, each stopping the chain on a fault); no thinking written out on a routine step; notes
  lines in the handover's own words, never restated. The handover check names a routine chat whose own words are
  over a quarter above the Sonnet median (`ROUTINE WORDS:` line; kittest `routine_words`).
- **The next new film's FIRST animatic gets the closer look (Sam's Y, 23 Dec):** the animatic's render prints the one command (`blocks_look.py pack VIDEO.mp4 review/look --record VIDEO.mp4.look.json`, seconds; the record is kept as the film is drawn since 23 Dec, so nothing is drawn twice; never `--film`, which redraws the film: that was Patriot Christmas's "never finishes"), its pages read in order and the faults mended or named BEFORE the
  animatic goes to Sam (an Opus chat reads them). Then set what it found beside Sam's own notes, write the comparison in notes/blocks-seeing.md, and ask him whether to keep it. One film only until then; advice, it stops nothing.
- **Every video
  is finished by** (no CranbriJoos sign-off, Sam 18 Dec; `--signoff` only if Sam asks for it back): `python3
  source/finish.py CLEAN.mp4 animations/NAME-vertical.mp4 --film NAME` (or `["Hook Text"]` for a film with no
  `HOOK`), from the clean render in `source/data/`.
- **Fix check (rule 105, Sam 21 Dec):** every note being fixed is a `fixcheck.py` note with its detector; after
  the render, `python3 source/fixcheck.py check FILM NOTE --after CLEAN.mp4` on every note; the message to Sam
  says `fix check: PASS/FAIL` per note (finish.py prints them) and a FAIL is never called fixed.
- **The solid room (world.py, Sam 8 Dec):** runs inside every clip stamp by itself; a fault stops the send. Its
  report and a ringed picture per fault: `source/data/world/FILM/T0-T1/`. Open the pictures BEFORE fixing; by hand:
  `python3 source/world.py FILM T0 T1`.
- **The every-frame watch (Sam's Y, 27 Nov; seeing test):** named in the one-line check offer before every clip or
  animatic (about 1 minute a second of film to render plus the look). On his Y: `seeing.py render CASE --film MOD
  --span T0 T1`, then `seeing.py watch CASE --film NAME`: only frames changed since that film's last watch are shown
  (Sam: "doesn't check the same footage twice"); `--all` shows everything. Claude looks at every flag at full size
  first (a third were real, most of the rest something hidden behind something in front: settle those with the
  who-is-where view) and tells Sam only the real ones. Evidence: notes/seeing-test/flags-checked.md.

## Final and posting (Sonnet)
- Read: the rulebook's Working with Sam, "For clips, animatics and finals"; `guides/tiktok-design.md` The video file, Sign-off, Posting; `guides/preflight.md` Stage 5.
- Bite: 93. Captions, splicing and file keeping are "Built in" (`guides/kit-catalogue.md`); the Hook Text is Sam's. Tools: `finish.py CLEAN OUT --film NAME`, `ledger.py log/audit`.
- Routine writing as in Checks and animatic (R16): chained commands, no written-out thinking, notes in the handover's words.
- The day a film is posted: add it to `source/data/freeze/films.json`, then `python3 source/freeze.py tag --push` (its bookmark
  at the save its final video came from). The handover check refuses a video in `animations/` that no film lists.
- The day a film is posted (Sam, 27 Nov: "check back in on what you just said and ensure that it is true"): the first
  film posted after Open Wounds is checked against the 27 Nov estimate (notes/cost-spike-fix.md, "Estimate to check"):
  its real cost against what was said, told to Sam plainly, the film called by its title. `handover.py end` flags it
  until the notes carry "## Estimate checked" (estimate_faults).
- The film's end (Sam asks for its lessons, `kitfilm.py lessons FILM`): it also rebuilds the numbers in
  `notes/process-breakdown.md` (`costbook.py`); a new film or job it names goes into `notes/ledger/kinds.tsv`; recheck
  each RECHECK rating by judgement (change the page, or leave `<!-- kept: stage N RATING -->`), send Sam the file.

### My accounts (Sam, 26 Oct)
- Channel and brand name on every platform: **CranbriJoos**. TikTok (main platform): `www.tiktok.com/@cranbrijoos`.
- YouTube Shorts is the second platform: same name and profile picture (`profile/cranbrijoos-tiktok-1080-eyes-open.png`,
  the beaver's face); every Short's description and pinned comment points back to the TikTok link.

## A tool job (Opus, high to design; medium to build)
- Its cost is process work (Sam, 2 Dec): `ledger.py appcost JOB COST_USD --stage process`, never under a film.
- **Find code in ONE step, never by hand first:** `python3 source/page.py FILM find "what you need, in plain words"` (the top of this page).
- **If the tool draws: the house style is its prime directive (Sam, 23 Dec).** Read `guides/satire.md` "The look" before designing it; its first sheet to Sam shows one flat 2D person or thing beside a passed film's.
- **Before building, name the past notes this tool would have prevented, and try it on those saved cases (Sam's Y, 23 Dec):** `python3 source/prevents.py find WORDS`, then `add JOB FILM ID yes|no "what was run, what it said"`; `rank` says which planned job goes first (most prevented). The job's page is `notes/NAME-job.md`, so its start card can say what is missing.
- Read: the job's own section in `notes/next-jobs.md`; the tool's MAP; `source/kittests.py` for its tests.
- Bite: 86, 13, 85. Every tool gets a kittest; its rule's check column names it (on Sam's yes).
- Mid-job, run only the kit tests your change touches (`--touching`, `--changed`, `--names`); the full kit check runs once, in the job's last chat, with `--work-done "JOB"` (Sam, 20 Dec).
- An essential tool also gets its line in `source/toolhealth.py` TOOLS: a plain promise, a reach test worked out from the project now, a real-use test on last week's records (R14).

## A pose kit job (Opus, high to build a new pose; medium for notes on it)
- Read: `guides/satire.md` "The look" (Statement Three); `guides/pose-kits.md` (the default tool, the layers, the order of work); the film's Brief checklist.
- First reply says the default tool (the start check prints the line); another tool only with its reason (Sam, 26 Nov).
- Bite: 87, 30, the proposal route.

## Film types
- **Satire-style film** (the TikTok series, beyond two people talking): `guides/satire.md`, always starting from
  `source/satire_template.py`, and the rulebook. `guides/best-practice.md` Part 2 only for a scene satire.md doesn't cover.
- **Motion-led films** (stunts, action): a quick animatic early, after the cast sheet.
- **Flat cartoon people:** `guides/figure-rig.md`; follow `guides/preflight.md` from the first brief. Hands are always
  a plain circle with props laid over it.
- **Yuletide horror trailer** (a separate experiment): `guides/yuletide/yuletide-trailer.md`, starting from the newest
  engine. Nothing in `guides/yuletide/` applies to the TikTok films.
