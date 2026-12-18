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
