# Dumbsday likeness: handover (18 Dec, likeness chat 1, stopped by Sam: "running out of usage")

For the chat that carries on (any account). Branch with this work: `claude/dumbsday-likeness`, merged into
`claude/create-claude-md-oe8z4g` at the end of chat 1. Do not change `notes/dumbsday-beats.md` (the screenplay chat
owns beats and acting). Do not draw costumes, sets or moves (the build chat's job). Cost so far: about 2.1% of a week.

## Sam's direction (18 Dec, his words, binding)
- "We are making the characters' faces. We're not actually putting the actors as they are in the scene, we are
  putting the characters in the scene."
- "Find a reference for each of them in character in this scene, and then build from that. Feel free to use what
  you've already done to help you, but obviously a lot of them are in heavy makeup and headgear and things like that,
  so that's what you need to base everything around."
- Notes on the first sheet: Anthony Mackie's face had pale blue speckles all over the beard ("you should probably
  apologise to him"); Steve Rogers (Chris Evans) had a neck detached from the head.
- Sam said "characters, not actors" twice: the first answer only went into words. Rule 30: the fix belongs in the
  tool and the job pack (step 4 below).

## Done
- Photos: 4 to 6 front photos per actor, cropped to the actor, with their published captions in `who.txt`:
  `references/faces/{evans,hemsworth,marsden,pascal,mackie,tatum,simu-liu,romijn,cumming,grammer}/`. Sources tried:
  image search, People, USA Today (the Doomsday premiere gallery, 14 Dec 2026), ABC, AP, Yahoo, Hollywood Reporter,
  Getty, Alamy, Shutterstock, Tom + Lorenzo, Just Jared, Deadline, GQ. Wikimedia refused (429, one try). Variety's
  gallery is marked "noimageai": not used.
- The face tool was run on all ten: every one passed the likeness check (Evans 85, Hemsworth 79, Marsden 85, Mackie 87,
  Tatum 68, Simu Liu 86, Romijn 70, Cumming 72, Grammer 75), except Pascal: 75% but NOT first in the line-up when the
  Hollywood Reporter photo leads (glasses, curly hair). **The heads and pick files were in the chat's scratch folder
  and are lost: run the face tool again** (step 2).
- `story/dumbsday-people.txt`: head lines for the ten (house NAME, hair piece, skin and hair colour for the blue
  three), heights, and what the tools can and cannot do. It reads cleanly (`people.parse`). Picks are not made yet.
- Face tool fixes (`source/facepick.py`, committed):
  1. `_paint`: colours clamped (a near-black coat crashed Pascal's and Simu Liu's runs).
  2. `draw_head`: the neck column now runs down to the collar, so a thick beard no longer leaves a white gap under the
     chin (Steve). Checked on Evans' redraw: the neck joins.
  3. `_dark_stubble` (used by `make` and `redraw`) and `_beard_word`: thin stubble on dark hair that measures much
     lighter than the hair takes the hair's colour, shade and grain (Mackie's pale blue). **Not yet seen working:**
     the redraw was stopped. Check Mackie's heads first. Kit test `short_beard_solid` passed after fix 3's first half.

## Still wrong on the old sheet (fix before Sam sees any head again)
- Mackie: pale blue stubble (fix 3 above, unverified); age lines drawn deep on dark skin (the tool warned:
  "marionette drawn at 1.02 ... shade read as a line?"). Lower `age_boost` or pass `age=no`.
- Romijn: her high ponytail traced as dripping hair; her feather collar drawn as ragged clothes. Mystique's hair is
  red and slicked back anyway: take the hair from the character reference, not the photo.
- Tatum: a white notch in the hair on the right. Grammer: hair drawn fuller than his thin hair (Beast has fur anyway).
  Evans: beard with pale holes at the mouth corners (Steve's film beard is full: draw it solid).

## Next, in order
1. **One in-character reference per hero, from this scene** (Sam's direction): the film's own stills first
   (`references/dumbsday/`: 01-sam-heroes-together, trailer-02 Thor, -15 Reed, -35 Sam Wilson, -42 Cyclops, -55/-56
   Steve), then official stills, posters and character promo images. For each, write what the character's head looks
   like: hair, beard, skin, makeup, headgear. From the trailer: Steve has wavy hair to the shoulders and a full beard.
   Thor has short hair and a short beard. Cyclops wears the ruby visor over his eyes. Reed has swept-back greying
   hair and a moustache. Sam Wilson has close-cropped hair, a thin moustache and a goatee. Shang-Chi is clean-shaven.
   Mystique has blue scaled skin, red slicked-back hair and yellow eyes. Nightcrawler is blue with face markings,
   pointed ears and yellow eyes. Beast is all blue fur with a big brow and a mane. Gambit: find the reference (hair
   length, stubble, headgear?). File them as `references/dumbsday/character-NAME-WHERE.jpg`.
2. **Run the face tool again** on the filed photos (the measures under the makeup), about 2 to 3 minutes each:
   `python3 source/facepick.py NAME OUT references/faces/NAME/*-front-*.jpg [--tq the three-quarter] --says "..."`
   with: evans `beard=full,glasses=no,age=45`; hemsworth `beard=full,glasses=no,age=43`; marsden
   `beard=no,glasses=no,age=53`; pascal `beard=yes,glasses=no,age=51` (put a glasses-free photo first or add one:
   he wears glasses at most events); mackie `beard=yes,glasses=no,age=48`; tatum `beard=stubble,glasses=no,age=46`;
   simu-liu `beard=no,glasses=no,age=37`; romijn `beard=no,glasses=no,age=54`; cumming `beard=yes,glasses=no,age=61`;
   grammer `beard=no,glasses=no,age=71`. Put OUT inside the repo (e.g. `notes/faces-work/dumbsday/`) so it survives.
3. **Dress each measured head as the character** from step 1: hair piece and colour, beard, skin, makeup, headgear
   over the face (visor). What no tool can do yet, said plainly to Sam: Mystique's raised scales, Nightcrawler's
   markings and pointed ears, yellow eyes without pupils, and Beast's fur head (under the prosthetic he is a
   different shape, so the face tool can give only his eyes, nose and mouth). Steve's long hair works front on
   only; turning it needs the solid long cut practised first (guides/methods.md "hair, long").
4. **Make the note impossible to repeat:** in `guides/job-packs.md` Plan, the photo-finding line gets "for an actor in
   a role, take the look (hair, makeup, headgear, skin) from the film's own in-character stills; real photos only
   for the face measures". Sam's question 3 asked this (unanswered; his direction above already says it).
5. Look at every head at phone size, then full size, before sending (Right first time 3). Then send Sam ONE head
   sheet: the character reference, then heads A/B/C for each hero, for pass or fail, with numbered questions.
   Picks go in `references/faces/NAME/pick/` (`facepick.py head OUT NAME V OUT.png`; see burnham's folder).
6. Tell the screenplay chat and the build chat (they wait on the heads for the shot board).

## Open questions to Sam (unanswered when stopped)
- Beast's fur, Mystique's scales, Nightcrawler's markings: 1 practise them first in the practice chat (my pick);
  2 blue skin and hair only for now.
- Y/N: add the in-character line to the photo-finding step (step 4).

## Likeness chat 2 (18 Dec): head sheet v2 sent
- Branch: `claude/relaxed-edison-q6uxf1` (merged to the main line at the end). Sheet: `animations/dumbsday-heads-v2.jpg`
  (`python3 source/dumbsday_heads.py sheet OUT.jpg`): each hero's poster crop, heads A, B, C as the film draws them
  (people.py from `story/dumbsday-people.txt`), A turned. Waiting for Sam's picks; then copy each pick into
  `references/faces/NAME/pick/` (see burnham's) and set `'picked'`.
- In-character references (Sam's tip, "look at character stills from posters"): Marvel's team-up posters via
  thedirect.com, `references/dumbsday/poster-*.jpg`, head crops `character-NAME-poster.jpg`, the looks in words in
  `references/dumbsday/character-looks.txt`. Correction: in Sam's still 01 the crouched grey-haired figure at the front
  is NIGHTCRAWLER (silver hair, yellow eyes); the dark figure seen from behind is BEAST.
- Face tool re-run on all ten (`notes/faces-work/dumbsday/`): every head passes, first in every line-up. Pascal re-run
  with a lit premiere photo first (the blue-lit Reed still gave him near-black skin).
- Tool changes (all opt-in by people-file lines; no earlier film reads them; kittests listed below pass):
  hair3d cuts back_slick, back_flat, crop, side_part, back_long (rule 97: every hero has a solid cut);
  facehouse visor (`house: visor`), headband (`house: headband C`), beard styles goatee and moustache
  (`beard: goatee C`, `beard: moustache C`), all drawn through the face frame so they turn; people.py: a house head
  now takes the file's hair colour and lips, and a `house:` word value (`cut NAME`).
- Method row for likeness and job-packs Plan now say: an actor in a role takes the character's look from the film's own
  stills (Sam's direction, step 4 done).
- NOT yet (said to Sam): Beast's fur head (NEW, practise first); Mystique's scales; Nightcrawler's markings and pointed
  ears; Steve's hair is the new back_long cut (to the jaw), not yet waved like the poster.
- Next: Sam's picks -> pick folders -> tell the build chat the heads are ready for the shot board.

## Sam's verdict on sheet v2 (18 Dec) and what comes next
- Sam: "I accept A for Mackie's character and Cyclops. None other are good enough to be used." Picks filed:
  `references/faces/mackie/pick/` and `references/faces/marsden/pick/` (picked A; people.py draws them without src).
- Sam's direction (binding): "Google the character's face Doomsday, or search those terms somehow and select a broader
  range of references, because there are going to be more stills showing these characters' faces from promotional
  material, from stills from the film. I think you've limited yourself a little bit in terms of the references you're
  finding, and you can go back and find some more before the next attempt, rather than trying to blunt force your way
  through the problem."
- Why chat 2 fell short (my own reading, to check against the new references): each character rested on ONE poster
  crop; the haircuts were Huang's cuts scaled, not fitted to each character's hair (methods: hair fitted from the
  pictures, hairfit.cut_points); A, B and C differed only in small face measures, so the three choices looked alike.
  Seen: Steve's hair straight, not waved, block under the jaw; Thor's hair a tall helmet (poster: short sides, swept
  top), sleepy eyes; Reed puffy, sad heavy brows; Gambit's band a bar on the hair (poster: hair spills over it), no
  stubble; Shang-Chi round and sad, hair flat (poster: swept up with height); Mystique and Nightcrawler helmet hair,
  their scales and markings missing.

## Next chat, in order (Sam's direction first)
1. **References before any drawing:** for each of the seven (Steve, Thor, Reed, Gambit, Shang-Chi, Mystique,
   Nightcrawler; Beast too), search "NAME face Avengers Doomsday" and the like: film stills, trailer frames, promo
   images, posters, set photos, interviews in costume. Aim for 5+ in-character pictures each, front and three-quarter,
   from 4+ sources (news galleries, entertainment sites, image search, the trailers; a refused site: one try then the
   next, ask Sam for a permission only after that). File as `references/dumbsday/character-NAME-NN-WHERE.jpg`, with a
   line each (Sam, 18 Dec: "If you truly get stuck and can't find any, then come and ask me specifically for which
   characters you need": ask only after every source fails, one numbered list of characters and missing angles) in `references/dumbsday/character-looks.txt`: what the pictures AGREE on (hair shape and length, parting,
   beard, brows, makeup, headgear).
2. Then rebuild each head from what they agree on: fit the haircut to the pictures (hairfit), not a scaled cut;
   make A, B and C differ in what the pictures disagree on (hair, beard, face push), so the three are real choices.
3. Phone size, then full size, before sending; one sheet with ALL the new references per hero beside its heads.
- Still open with Sam: question 2 (practise Beast's fur, Mystique's scales, Nightcrawler's markings first: my pick 1)
  and question 3 (the walking-move fix as a separate job, Y).

## Likeness chat 3 (18 Dec): the broader references (step 1 DONE); heads not yet redrawn
- Sam's words carried (relayed 18 Dec): "None other are good enough to be used." (only Sam Wilson and Cyclops A pass);
  "If you truly get stuck and can't find any, then come and ask me specifically for which characters you need.";
  "I'm not convinced that you need an entire practice chat in order to get Nightcrawler Mystique correct." (so: their
  scales, markings, pointed ears and yellow eyes are built in the heads chat, no practice chat); on the walking fix:
  "I don't know what the walking faults are," "sure, you can fix those as well." and "If there's any other work that
  can be done while we're waiting for the pictures to come through in t[he meantime, do it]" (the walking-move fix is
  a Y: a separate job, after the heads).
- **Done:** 5+ in-film face pictures per hero from 4+ sources (Nightcrawler: 3, then Sam sent the Iron Studios figure and two X2 pictures for ears, markings and eyes only), duplicates of one
  artwork removed, older films' looks left out. Files `references/dumbsday/character-NAME-NN-WHERE.jpg`; what they
  agree on, hero by hero, at the end of `references/dumbsday/character-looks.txt`. Sheet sent to Sam:
  `animations/dumbsday-references-v2.jpg`.
- **Tool:** `source/dumbsday_hairfit.py` fits a hero's solid haircut to these pictures (hairfit's gaps + a small
  search). Learned: the beard is hair-coloured and was counted as hair (now drawn green while measuring); crops that
  cut through the top of the hair read it low (use pictures with headroom for the top); the long cut drawn at 45
  degrees reads as only 11-15.
- **Steve's first fit (not kept in hair3d yet):** the pictures say his hair LIES FLAT on top and falls to the jaw and
  over the collar; the old cut stands too tall. The search moved top_k 0.48, low_k 1.18, side_dv 0.12, back_dv 0.1,
  line_dv 0.04 (score 0.63 to 0.52) but the top barely dropped: the drawn skull itself sits above the pictures' hair
  top on the uncut concept art. Next chat: check whether the cartoon's cranium is too tall for Evans (face tool head
  height) before more search.
- Beast in `character-beast-still01.jpg` is doubtful (may be Nightcrawler's glowing eyes): do not fit to it.

## Next chat (heads), in order
1. Haircuts fitted per hero with `dumbsday_hairfit.py` (pictures with headroom; front plus both three-quarters), new
   cuts written into hair3d's Dumbsday section; A, B, C differ in what the pictures disagree on (character-looks.txt
   "differs:").
2. Mystique: scale patches as dark raised mottling on the face frame (so they turn), the tiara V, no brows, yellow
   eyes. Nightcrawler: markings, pointed ears, yellow eyes, curly white hair. Beast: the fur head (mane, sideburn
   flare, brow ridge, fangs) if it fits the budget; otherwise say plainly what is missing.
3. Phone size, then full size; one sheet: references beside heads A, B, C per hero; Sam picks.

## Likeness chat 4 (18 Dec): heads v3 sent, waiting for Sam's picks
- Branch `claude/dumbsday-likeness-4` (merged with the main line, pushed to both). Sheet sent:
  `animations/dumbsday-heads-v3.jpg` (`python3 source/dumbsday_heads.py sheet OUT.jpg steve thor reed gambit shangchi
  mystique nightcrawler beast`): up to four of the film's pictures per hero (Sam's own first), heads A, B, C, A turned.
- Sam's notes during the chat, both fixed in tools: Steve "still has massive hair and massive lips, you may want to
  redo him from scratch" (the SECOND hair note, rule 30: why the first fix failed: it thinned the top but kept the old
  cut's thick sides and the long-hair piece's curtain behind the neck, and the skull top sat 0.6 brow-to-chin above
  the brow; now a flat close cut, the piece `back`, `crown -0.29` lowers the skull top, `lip_k 0.4` and muted lips);
  Thor "face too thin ... one of the world's most recognisable beefcakes" (`face_k 1.3, jaw_k 1.18`, muted lips).
  Sam's pictures filed: character-steve-06/07-sam-trailer, character-thor-07/08-sam-trailer (what they show: end of
  character-looks.txt).
- Tools (all opt-in by people-file `house:` words; no earlier film reads them): hair3d cuts `dd_WHO_a/b/c` (each hero,
  A/B/C differ where the pictures differ), `curls` in a cut (Nightcrawler, Beast); facehouse `scales D` (Mystique),
  `markings D` and `ear_point K` (Nightcrawler, Beast; turnhead draws the turned ear pointed), `tiara C`, `fur C`
  (Beast: brow shade, flaring sideburns, lower fangs), `band_over` (Gambit's hair over his band), `rest_frown`
  (Reed, Shang-Chi: not sad), `lip_k`, `face_k`, `jaw_k`, `crown`. Learned: a cut without `wedge` keeps the top's
  thickness far down the sides (the "helmet"): short sides need `wedge`.
- Not done / known: Thor's `neck 1.35` only widens an open collar (the jumper on the sheet ignores it): the build chat's
  costume. Beast is a first try (mane and sideburns still read a little like a hood): said to Sam. The sheet's paper
  look is on each head, not on the reference pictures (send check: grain); the clipping check did not run.
- Next: Sam's picks -> copy each into references/faces/NAME/pick/ (see mackie, marsden) with 'picked' (this also
  clears kittest kit_people_never_generic, marked known with this chat as owner); the cut named by the pick
  (dd_WHO_a/b/c) goes on the people file's `house: cut` line; then tell the build chat the heads are ready.

## Sam's answer on heads v3 (18 Dec) -> likeness chat 5 does this first
- Sam: "Before we proceed, fix the extremely long and off-putting mouth on Steve and Thor. Also re-attempt Pedro
  Pascal who is a classically handsome man and has here been drawn in a diminished fashion."
- No picks yet: picks come after these three are fixed and a new sheet is sent.
- Mouths (Steve, Thor): chat 4 only cut the lips' HEIGHT (`lip_k`) and muted the colour; the mouth's WIDTH is the face
  tool's measure pushed (card mouth_wide 0.91 and 1.03), and inside a full beard the line reads long. Add a width
  setting (e.g. `house: mouth_k 0.7` scaling meas['mouth_wide'] in facehouse_b.face_layout, so front and turned views
  both follow), compare with Sam's pictures (character-steve-06/07, character-thor-07/08: the mouth is narrow, set
  in the beard, lips barely showing), check all three of A, B, C and the turned view.
- Reed (Pedro Pascal, "classically handsome", drawn "diminished"): today he reads puffy, sleepy (heavy lids), small
  and sad. Rebuild from his references (character-reed-*): a lean face with a strong, defined jaw (`face_k` under 1,
  `jaw_k` for squareness), open, intense eyes (lid lighter), strong straight brows, the thick moustache, hair with the
  lifted front wave and grey at the temples. Rule 30: look first at why chats 2 and 4 both left him "puffy"/"sad"
  (the face tool's measured face for Pascal, its push, the lid line) and fix it in the people file or the tool.
- Then: phone size, then full size; resend the whole sheet (`python3 source/dumbsday_heads.py sheet
  animations/dumbsday-heads-v4.jpg steve thor reed gambit shangchi mystique nightcrawler beast`); ask Sam for picks.
- Cost: the film was about 12.9% of a week before chat 4; chat 4 cost about 2.5%, so about 15.4% now, just over the
  15% budget: be lean (three heads only, one sheet).

## Likeness chat 5 (18 Dec): Sam's v3 notes fixed, heads v4 sent, waiting for picks
- Mouths (Steve, Thor), fixed in the tool: `facehouse_b.face_layout` reads `house: mouth_max W` (the mouth's width in
  pupil distances, capped; `mouth_k K` scales it) and keeps the lips' heights as they were. Steve and Thor have
  `mouth_max 0.72` (Sam's pictures steve-06/07, thor-07/08: about three-quarters of the pupil distance). The face tool
  had measured 1.31 (grinning photos); chat 4 cut only the lips' height, so the line stayed long.
- Reed, rule 30 (why chats 2 and 4 drew him puffy and sad): the face tool copies the actor's photo measures, and
  Pascal's own brows droop 18 degrees at the ends (sad), his eyes measured at the lowest opening (sleepy), a wide
  round face with a jaw nearly as wide (puffy), eye bags from `age_boost 0.5`. Chat 4's `rest_frown` and `lid` only
  patched the look. Fix: `house: set_MEASURE V` sets a measure outright where the character differs from the actor's
  photo; Reed has `set_brow_slope 2, set_eye_open 0.34, face_k 0.93, jaw_k 1.12, age_boost 0.15, rest_frown 0.015,
  lid 0.02, brow_thick 0.065` (the reasons are written above his entry in the people file).
- Learned: a people-file comment line that starts `# word:` starts a new person (`people.parse`); it silently cut
  Reed's lines once. Keep comments from starting with a word and a colon.
- Looked: phone size, then full size, all three plus the turned view. Sheet: `animations/dumbsday-heads-v4.jpg`
  (the other five as on v3).
- Sam on v4: "Reattempt Thor and Pedro", then "From scratch". Done (sheet `animations/dumbsday-heads-v5.jpg`):
  - Reed, rule 30 (third note): the real cause was the photos: 4 of the 5 measured were in glasses, head down or
    smiling. New set `references/faces/pascal-v2/` (TMDB profile pictures, glasses-free, neutral, plus the Deadline
    Reed still; 58 and 64 turned out to be one picture at two sizes); facepick run again: A 73%, B 79%, both first in
    the line-up (was 75%, not first). Chat 5's settings over the measures were all removed. His cut `dd_reed` had no
    `wedge` (the dark helmet): now short tidy sides, low front, no loose locks or bumps. Skin, lips, brows set by eye
    (the white-backed photos read pale; brow colour goes on `house: brow_c`, the `brows:` line does not reach a
    face-tool head).
  - Thor: his photos were fine (front, neutral). The cut's top was 0.15 high, a tall block: now 0.09. Face width eased
    (`face_k 1.15, jaw_k 1.12`, was 1.3, 1.18), skin less orange, brows dark brown (`brow_c`).
  - Not drawn yet (no tool): Reed's grey temples; his moustache is thinner than the film's.
- Sam on v5 (the FOURTH note on Reed): "You are making Pedro Pascal out to be a very unhandsome person, and he is
  very handsome. Try him again from scratch and investigate why you are missing the mark." Why (rule 30): the face
  tool is a caricature tool: `--gain 1.6` draws each feature 1.6 times as far from average as the photo, and it keeps
  the head easiest to name. Pascal's strongest differences are low brows over the eyes (-1.8) and a long chin (+1.1),
  so every version had brows pressing on the eyes and a long narrow lower face; on top of that the house drew
  drooping brows, hanging lids and a moustache hanging past the mouth. Fix: facepick run again with `--gain 0.7`
  (A x0.5, B x0.7, C x0.9; likeness up to 88%, still first; the duplicate photo 64 left out); new `house:` words
  `tash_droop`, `tash_thick` (facehouse_b.goatee, through people.py); Reed: straight brows, lighter lid, full
  moustache level with the mouth, `jaw_k 1.12`, `eye_scale 1.25`; his cut now has faded short sides (`_E_FADE`,
  wedge like Shang-Chi's). The lesson is in guides/job-packs.md Plan ("A handsome hero, not satire") and at
  facepick.GAIN. Sheet `animations/dumbsday-heads-v6.jpg`.
- Next: Sam's picks, then the steps under "Likeness chat 4" Next.

## Sam's picks (18 Dec, on sheet v6): "Otherwise use B for the rest" -> B for all eight
- Stored: references/faces/NAME/pick/ (NAME-pick.json with picked B and picked_by, NAME-B.png) for evans, hemsworth,
  pascal, tatum, simu-liu, romijn, cumming, grammer; the people file's `house: cut` is each hero's `dd_WHO_b`.
  Checked: the people file alone (no sheet src or variant) draws all eight as on sheet B.
- The heads are READY for the build chat (the board: rule 11). Still open from earlier: Mackie (Sam Wilson) and
  Marsden (Cyclops) were picked before (A).

## Yelena Belova in Beast's place (Sam, 18 Dec) -> likeness chat 6 does this
- Sam's words: "The shot board is working currently and a lot of the outfits are either wrong or half built. Is that
  intentional for this stage?" (answered: the board uses plain colour stand-ins; the costumes are the plan's NEW cast
  rows, not built yet; the board chat was told to say so on its sheet) and "I also feel like Florence Pugh's character
  should be here over, say, Beast." (a choice, made as asked: Beast out, Yelena in, line-up only, silent).
- Done: Pugh's photos `references/faces/pugh/` (6 TMDB profile fronts, one source: widen to more sources if the face
  stays weak); in-character pictures `references/dumbsday/character-yelena-01..06-tmdb-thunderbolts.jpg` (Thunderbolts*
  stills, one film and one site; no Doomsday picture of her found yet: look for one); facepick `--gain 0.7` (A x0.5,
  B x0.7, C x0.9): likeness only 30-42% though first in the line-up (it stopped after one round each); a first cut
  `hair3d dd_yelena_a/b/c` from Steve's; the people file's `yelena` entry replaces `beast` (Beast's lines are in git);
  dumbsday_heads.py lists her.
- First try NOT sent to Sam (/tmp only): the hair is a smooth helmet ending at the jaw (needs: choppy ends just above the
  shoulders, darker roots, the side fringe across the forehead, more volume at the sides); the face is plain (brows too
  thick and mid-brown for her fair brows; try `lashes`; the likeness is weak: look at facepick's pick sheet
  notes/faces-work/dumbsday/pugh-sheet.jpg first, maybe gain 1.0 for her if 0.7 loses her).
- The board chat owns source/dumbsday.py (SHOT_CAST) and dumbsday_plan.py (the line-up places): it was asked to swap
  'beast' for 'yelena' there.
- Then: phone size, full size; send Sam a sheet with Yelena's row (her A, B, C); ask for his pick.

## Likeness chat 6 (18 Dec): Yelena built, sheet sent, waiting for Sam's pick
- Sent: animations/dumbsday-heads-yelena.jpg (her stills, A, B, C, A turned). My pick A. Sam's pick goes in
  references/faces/pugh/pick and the people file's `cut dd_yelena_<pick>`.
- Hair (hair3d dd_yelena_a/b/c, rebuilt): lies close on the crown, flares to the ends; NEW cut keys `chop` (big uneven
  locks at the ends, tidier at the back) and `roots` (a flat darker honey on the crown and along the parting, read off
  the solid so it turns); the fringe a diagonal sweep from a parting on her right down to the far brow. A: fringe to
  the far brow; B: fringe lifted (more forehead); C: messier (bigger locks, more loose ends).
- Face: brows pale and thinner (brow_c 182 154 116, brow_thick 0.03, taper), lashes 0.6, green-hazel eyes; facepick's
  line-up still first of 14 (A x0.5, B x0.7, C x0.9).
- Tool fix (right first time 2): a solid cut whose edge at the ears is below 0.5 now hides the ears in turned views
  (hair3d.covers_ears, used by facehouse_c's turned head); before, her ears (and Steve's) were drawn ON the hair.
  Steve's turned head changes only there.
- Known, faint: hair lines bunch into a grey fold where the fringe sweeps round (side views); hair3d.faults still
  reports "lines inside the hair" from 45-180 degrees for her and for Steve's approved head alike (not new).
- Board chat: SHOT_CAST / dumbsday_plan line-up 'beast' -> 'yelena' still theirs.
- Provisional pick B written to references/faces/pugh/pick (picked_by says provisional) so the film loads; Sam's pick
  replaces it (copy notes/faces-work/dumbsday/pugh-<X>.png there, 'picked' X, people file cut dd_yelena_<x>).
- Handover end: 2 left, both the board chat's (the solid room and clipping checks cannot place doom, reed, steve,
  thor: no pose or places camera yet).
- The sheet's own grain reads 0 to the send check (each tile already carries the paper look; the white tiles
  dilute it): same as the earlier head sheets.
- Sam picked A (18 Dec): references/faces/pugh/pick (picked A, by Sam), people file cut dd_yelena_a. Yelena's head is
  done; the costume chat owns her suit.
