# The shared acting set (Sam passed every feeling and gesture, 4 Dec: "All pass")

Fifteen feelings at three strengths (slight, clear, big) and ten gestures, learnt from sources and Sam's own notes,
drawn, and passed by Sam on his phone. **Every film's acting list picks from here instead of guessing a setting.**
Code: `source/actingset.py` (the numbers; `python3 source/actingset.py list` prints them). The long story (every
try, every fail, the photos) is `notes/learn/acting-library/README.md`; read it only when changing the set.

## How a film uses it (automatic for every film after DWP'd; Sam, 4 Dec)
DWP'd and the films before it are NOT switched over (`acting.FILMS_BEFORE_SET`); any film not named there is new.
**A film written as a plan** (`story/NAME-plan.txt`, every new film since 24 Dec): `A face: smug big from "word"`, `A arms:`, `A nods:`, `A hand R:` (all the words: the top of
`source/film_plan.py`). Whose eyes go where, and what is missing or jumps, is held by `source/playing.py` before anything is drawn.
An older film, in its moves file (`story/FILM-moves.txt`, the acting language in `source/acting.py`):
- **Face:** write the mood as a feeling and a strength: `face: smug`, `face: sad big`, `face: sincere slight`,
  `face: bored 0.5` (0 slight, 1 clear, 2 big; no strength = clear; later moods `smug from "word"` work the same).
  The set draws it on the film's own person and lips. `acting.py check` accepts these names for a new film.
  The Patriot's eyes-only form: the film lists him in `film['eyes_only']`.
- **Gestures:** `gesture: shrug from "word"` (also nod, head shake, point, sigh, startle, lean in, slump, palms up,
  hand to chest, surprise): its before, main move, hold and settle from that time, laid over the block's pose and face.
  Standing people (drawn from the standing pose); a gesture line in a film before the set is refused.
- **In code:** `AS.feeling('smug', 'clear')`, `AS.patriot_feeling(...)`, `AS.gesture('shrug')`,
  `AS.apply(joints, person, gesture, seconds)`; hand places in acting.PLACES as 'g shrug', 'g point', 'g palms up',
  'g chest'.
- **Body:** a feeling's body (the "Body" line below) is what carries pride, defeat and boredom: the face alone does
  not (S3, S4). Pair the face with a gesture or a body move.
- **Choose by the shot:** close up, any strength; wide (face under about 100 dots tall) only clear or big: slight
  does not reach 10 dots there (README "Face-part test").

## Uncanny guards (Sam's Y to all, 17 Dec; why: notes/acting-uncanny-analysis.md)
Coplifting's first animatic: a full gasp held over "Every day?" and head shakes whose eyes swung against the face.
- **Size every gesture:** `gesture: surprise slight from "day"` halves its face; `clear` (or nothing) is as passed.
  On a slight face the size must be written (the check asks). Mood plus gesture is cut at the biggest Sam passed.
- **Pick by meaning** (`AS.USE`: what each is for and never for). Surprise at news is `surprise` (a blink, brows
  up level, the eyes a touch wider, no jaw, no look round); `startle` is a sudden noise, met in silence (the check
  refuses a startle over the person's own words).
- **No dropped jaw while the person talks:** the gesture's jaw is left out for the whole gesture.
- **The pupils ride with the face** in a head shake (no eyes-lead on a swing); a look (point) may lead.
- **Stillness by default:** once the beat sheet has Move lines, a gesture no Move line names is refused.
- **Every move eases back to rest before it ends** (sigh and slump end held, and stay held): never a snap.
- **Startle re-timed** (Sam: "Better. All pass.", 17 Dec): the flinch first (eyes shut, head ducks, shoulders up),
  then the gasp, the mouth open about half a second (drifting), then closing, the look round, all at rest by 2.2 s.
- Sam passed every gesture in the talking strip (notes/learn/acting-library/talkstrip.py), 17 Dec.
- Tests: gesture_eyes_with_the_face, gesture_face_within_passed, gesture_checks_catch_uncanny,
  gesture_ends_without_a_snap.

## The safe range (the tool holds it)
- A strength past big is cut to big; under slight is cut to slight. Sam's earlier notes: too small "barely legible",
  then too large "comically large", "spasmodic". The three strengths are the range he passed on his phone.
- Nothing is drawn under 10 dots on the 1080 x 1920 frame (the least seen on a phone: movesize.MIN_PX).
- Look-alikes (smug and proud, bored and sad, pleading and sad, apologetic and sheepish, irritated and furious,
  exasperated and irritated, hopeful and pleading, curious and sincere, startled and scared) were drawn side by side
  and pass apart; never swap one's marks into the other.
- A stare (wide) stops at 0.5 (the Patriot's "far too big"); a held eye roll is never drawn (a move for a clip); a
  woman's raised brows go under her fringe, so her raised-brow feelings are carried by eyes and mouth (Sam, 4 Dec).

| feeling | channels, slight to big (each from the first row to the third) |
|---|---|
| smug | brow_up +0 to +0.025, lid4 +0.35 to +0.55, squint +0 to +0.3, look +0.2 to +0.35, corners +0.1 to +0.5, smirk +0.6 to +1.3 |
| proud | brow_up +0.015 to +0.03, lid4 +0 to +0, squint +0.2 to +0.45, corners +0.6 to +1.5 |
| bored | lid4 +0.45 to +0.64, look +0.45 to +0.85, corners +0 to -0.3, smirk -0.2 to -0.6 |
| sad | brow_up +0 to +0.02, frown -0.04 to -0.09, lid4 +0.2 to +0.35, gaze_dy +0.4 to +0.85, corners -0.6 to -1.6 |
| irritated | frown +0.06 to +0.13, lid4 +0.25 to +0.3, squint +0.2 to +0.45, look +0 to +0.3, corners -0.3 to -1 |
| startled | brow_up +0.04 to +0.09, wide +0.2 to +0.5, corners +0 to +0, jaw +0 to +0.8 |
| pleading | brow_up +0.02 to +0.045, frown -0.05 to -0.1, lid4 +0 to +0, wide +0.2 to +0.45, corners -0.35 to -0.9 |
| curious | brow_up +0.04 to +0.055, frown +0 to +0, lid4 +0 to +0.15, wide +0 to +0, squint +0 to +0.3, look +0.45 to +0.7, smirk +0.3 to +0.6 |
| apologetic | brow_up +0.02 to +0.06, frown -0.035 to -0.08, lid4 +0.12 to +0.2, squint +0 to +0.35, corners -0.35 to -1 |
| sheepish | brow_up +0 to +0.02, frown +0 to -0.04, lid4 +0.25 to +0.3, squint +0 to +0.2, look -0.3 to -0.75, gaze_dy +0.6 to +0.8, corners +0.2 to +0.5, smirk +0.35 to +0.8 |
| furious | frown +0.12 to +0.14, wide +0.15 to +0.3, squint +0.3 to +0.5, corners -0.6 to +0, jaw +0 to +0.9 |
| hopeful | brow_up +0.03 to +0.06, frown -0.008 to -0.025, lid4 +0 to +0, wide +0.05 to +0.15, squint +0 to +0.2, corners +0.25 to +1 |
| defeated | frown -0.01 to -0.02, lid4 +0.42 to +0.62, gaze_dy +0.5 to +0.9, corners -0.5 to -1.1 |
| sincere | brow_up +0.02 to +0.04, frown -0.01 to -0.02, lid4 +0.1 to +0.12, squint +0 to +0.2, corners +0.15 to +0.45 |
| exasperated | brow_up +0.03 to +0.06, frown -0.015 to -0.035, lid4 +0 to +0.15, look +0 to +0.55, gaze_dy +0 to -0.7, corners -0.4 to -1.1 |

## How-to for each feeling (sources S1 to S13 are below)

Each: the look in plain words; three strengths; the body; how to tell it from its look-alike; Sam's past verdicts;
status. Settings Sam already passed are the starting points for the sheets, not the answer.

### 1. Smug (look-alike: proud)
- **Look:** ONE mouth corner up and tightened, lips closed (S5); top lids heavy (half down); brows level or a touch up;
  the head tipped a little back or to one side; eyes on the other person, or a slow sideways glance. *Agreed* (S1
  contempt R12A+R14A, S5, S6's "brow lines on a smile read cruel").
- **Slight:** corner a little up, lids a quarter down. **Clear:** corner well up with its cheek crease, lids half
  down, head tipped. **Big:** the self-satisfied look: both corners up but one higher, lids heavy, cheeks up, head back.
- **Body:** still and settled; leaning back; arms folded or hands together; slow small nods.
- **Not proud:** smug is lopsided, heavy-lidded and aimed AT someone; proud is even, open-eyed, head up, chest out,
  aimed at the world (S3, S5).
- **Sam:** failed: May's "wolves" smirk, "doesn't read as a satisfied smirk but a neutral expression" (twice: the
  weak smile channel). Passed: Huw's smug and self-satisfied (Huwbris N10: "even more smug and self-satisfied" fixed
  in one round; "this is really good for Huw" of his lips). *For Claude:* disgraced.MOODS 'smug', 'self-satisfied'.

### 2. Bored (look-alike: sad)
- **Look:** top lids heavy, brows flat (NOT raised in the middle), eyes unfocused or drifting away, mouth flat or
  pushed to one side; slow blinks. *Thin* (S8: boredom has no strong face sign; the rest is S12 and my reading).
- **Slight:** lids a third down, eyes off the speaker. **Clear:** lids half down, head propped or tilted, slow blink.
  **Big:** head on hand, a slow eye roll up and away, a sigh.
- **Body:** this is where boredom reads: slumped, head propped on a hand, leaning away, slow everything.
- **Not sad:** sad has the inner brow ends UP and the mouth corners down; bored has flat brows and empty eyes.
- **Sam:** the work coach in DWP'd: "bored and disengaged, going rote through the script, barely acknowledging the
  person in front of her" (first real use). Risk from the review: one flat bored face all film reads as "blank";
  Milburn's 'unimpressed' (heavy lids, mouth down) passed.

### 3. Irritated (look-alike: furious)
- **Look:** brows' inner ends down a moderate amount, lids narrowed, lips pressed, corners a little down; a held,
  tight stillness. *Agreed* (S1 anger is 4+5+7+23, here the small form; S6: slight brow angle = mild anger).
- **Slight:** inner ends a touch down, lips pressed. **Clear:** slanted brows, narrowed lids, corners down.
  **Big:** add a tight jaw, a short breath out of the nose, a sharp look away and back.
- **Body:** stiff, small sharp moves; a hand tapping or a short chop.
- **Not furious:** irritated is held in (narrow eyes, closed mouth); furious breaks out (glare, open mouth, whole body).
- **Sam:** asked "more slanted irritated eyebrows" (Huwbris note 9); passed after one round. *For Claude:*
  disgraced.MOODS 'irritated' (frown 0.11).

### 4. Startled (look-alike: scared)
- **Look:** brows up level, eyes wide with white showing above the coloured part, jaw drops (S1 surprise 1+2+5+26; S6).
  *Agreed.* It lasts under a second, then turns into something else (looking about, relief, fear).
- **Slight:** brows up, a blink. **Clear:** brows up, eyes wide, mouth open, head pulls back. **Big:** the whole body
  jumps (shoulders up, hands up), then looks about.
- **Timing:** a short squash before (blink, small dip), the pop in one or two drawings, a settle (S10: anticipation
  6 frames, accent 1, settle 7 at 24 a second).
- **Not scared:** startle is brows up level and is over fast; fear adds the inner brow ends pulled together and up,
  the mouth stretched sideways, and it stays (S1 fear adds 4 and 20; S6).
- **Sam:** asked "a strong startled reaction ... jumping out his skin then looking about" (Patriot 5). Failed: "too
  cartoony"; eyes "far too big and then sort of closes them drunkenly" (eyes must open to a top size and settle
  open, never drop to half shut).

### 5. Pleading (look-alike: sad)
- **Look:** inner brow ends UP (worried brows), eyes wide open and fixed on the other person, mouth corners down or
  open; head forward and tilted. *Agreed for the face* (S1's sadness brows with S1's open upper lid), *thin for the body*.
- **Slight:** worried brows, eyes on them. **Clear:** add the head forward and a tilt. **Big:** palms up and out,
  leaning in, hands clasped.
- **Not sad:** pleading looks AT someone with eyes wide open and reaches toward them; sad looks down and pulls in.
- **Sam:** DWP'd's screen: "sad, broken, pleading to be taken seriously". Passed: Huwbris 'pleading' (journalist).

### 6. Sad (look-alikes: bored, defeated)
- **Look:** inner brow ends up, top lids a little down, mouth corners down, eyes down (S1 sadness 1+4+15; S6). *Agreed.*
- **Slight:** inner brow ends up a little, corners a little down. **Clear:** add eyes down, lids lower. **Big:**
  head down, chin raised and trembling lip, eyes closed (S6's crying face is beyond our films' needs).
- **Body:** still, closing in, slow.
- **Sam:** no direct note yet. Milburn's 'despair' passed (brows up in the middle).

### 7. Curious (look-alike: sincere)
- **Look:** brows up (sometimes one higher), eyes open and on the thing, a small closed-mouth lift; the HEAD LEADS:
  tilted and forward. *Agreed for the head and body* (S7, S12), *thin for the face* (S7: no fixed curious face).
- **Slight:** brows a touch up, a head tilt. **Clear:** brows up, head forward and tilted. **Big:** leaning right in,
  one brow up, eyes narrowed a little to study.
- **Sam:** asked "a bit more journalistic curiosity around the face ... asking sincerely" (Huwbris). **Failed twice
  in the wide two-shot** (his face about 80 dots wide: a brow lift moved 5 dots). Lesson: in a wide shot curiosity
  must be the head and body, the face cannot carry it. *For Claude:* disgraced.MOODS 'curious'.

### 8. Apologetic (look-alike: sheepish)
- **Look:** worried brows (inner ends up), lids a little down, mouth corners down, eyes ON the other person, a small
  head bow. *Agreed* (S1 sadness brows, S2's appeasement idea), body *thin*.
- **Slight:** worried brows, a small nod-bow. **Clear:** add a hand to the chest or palms open, head bowed. **Big:**
  both hands up open, a wince.
- **Not sheepish:** apologetic looks at the person and owns it; sheepish looks down and away and half-smiles (S2).
- **Sam:** "Huw should act more apologetic and concerned on 'oh I'm sorry'": passed in one round. *For Claude:*
  disgraced.MOODS 'apologetic'.

### 9. Proud (look-alike: smug)
- **Look:** a small even smile (both corners), eyes open, cheeks a little up; **head tipped slightly back, chest
  out, body expanded: hands on hips or arms up** (S3). *Agreed* (S3, S4 Wallbott: pride is shown more by the body).
- **Slight:** chin up, small smile. **Clear:** chest out, shoulders back. **Big:** hands on hips or arms raised.
- **Sam:** Milburn's Swindon lad, "chest out, squinting" passed; Huwbris 'proud' passed.

### 10. Sheepish (look-alike: apologetic)
- **Look and ORDER (S2, measured):** eyes drop first; a pressed, held-back small smile (lips pressed in 81% of
  cases); the head turns down and away (to the left more often); a hand to the face or the back of the neck. The
  whole thing takes about 4 to 5 seconds: eyes down at once, the held-back smile about a second in, the head away
  about 2 seconds in, eyes flicking up and away again. *Agreed* (S2 measured; S12 head lags = reluctant).
- **Slight:** eyes down and a pressed smile. **Clear:** add the head turned down and away. **Big:** hand to the back of
  the neck, shoulders up, a small shuffle.
- **Sam:** "they are sheepishly coming up towards the guards" (Patriot 5): body only (walking shots).

### 11. Furious (look-alike: irritated)
- **Look:** brows' inner ends hard down, the eyes GLARE (top lid up, lower lid tight: S1 anger 4+5+7+23), lips pressed
  hard or open with teeth (S6). *Agreed.*
- **Slight:** hard brows, glare. **Clear:** add the mouth open, teeth showing. **Big:** shouting mouth, the body
  forward, a jabbing point or fists.
- **Top size (Sam):** Milburn note 1: "Please fix the angry eyebrows in the last scene, nobody looks like that" when
  the brows went into steep slashes; set back to the level he had passed ("they were done well in the rest of the
  video"). S6 agrees: 30 to 45 degrees is already intense. Note 8: an open mouth with brows UP read as surprised, not
  cross. Passed: Andy "pointing furiously, he clearly is incensed". *For Claude:* milburn.MOODS 'furious', 'rage' (frown
  0.14 is the top).

### 12. Hopeful (look-alike: pleading)
- **Look:** brows up a little with the inner ends slightly up, eyes open and bright on the person, a small closed
  smile beginning; the head lifts. *Thin* (no research face for hope; my reading of S1's parts, to test).
- **Slight:** brows up a touch, eyes up to them. **Clear:** add a small smile and the head up. **Big:** hands
  together, leaning in, smile growing.
- **Not pleading:** hopeful has the mouth corners up; pleading has them down.
- **Sam:** Huwbris 'coaxing' ("each word, hopeful") passed in one round.

### 13. Defeated (look-alike: sad)
- **Look:** lids heavy, inner brow ends a little up, mouth corners well down, eyes down; then the BODY: head drops,
  shoulders fall forward, chest narrows, arms hang (S4). *Agreed* (S1, S4).
- **Slight:** a long breath out, eyes down. **Clear:** head and shoulders drop. **Big:** the whole body slumps, sits
  down hard, head in hands.
- **Not sad:** defeated is the body giving up (the slump and the breath out); sad can stay in the face.
- **Sam:** Huwbris 'defeated' (the slump) passed. Sam on a sigh: "his body is compressing into itself, which does
  happen with a sigh".

### 14. Sincere (look-alike: curious)
- **Look:** steady eyes straight on the other person, brows a touch up with the inner ends slightly up (earnest), a
  soft closed mouth; the head still and square on; a hand to the chest. *Thin* (no research face; S12 "open body =
  honesty"; my reading).
- **Slight:** steady eyes, soft brows. **Clear:** add the hand to the chest, a small nod. **Big:** both hands open,
  leaning in.
- **Sam:** "asking sincerely" (Huwbris journalist), "stumbling yet sincere" (the Patriot's Allahu Akbar: built in one
  round once Sam wrote it beat by beat).

### 15. Exasperated (look-alike: irritated)
- **Look:** eyes roll up in an arc or close, brows up (inner ends up), a breath out, mouth corners down; the head
  tips back or drops. *Agreed for the eye roll* (S13), the rest *thin*.
- **Slight:** eyes close for a beat on the word. **Clear:** eyes roll up and away, a breath out. **Big:** head back,
  arms out or hands up, palms open.
- **Not irritated:** exasperated lets go (eyes up or shut, breath out, arms open); irritated holds in.
- **Sam:** "His eyes close on 'told you', as though exasperated, and he makes explaining gestures afterwards" (GTA,
  his own plan); the journalist "exasperated, with his hands shaping the words" (Huwbris). Huwbris and Milburn
  'exasperated' passed.


## How-to for each gesture (timing from S9, S10, S11 and Sam; drawings at 12 a second, file at 24)

Every gesture: **before** (a small opposite move), **main** (eased in and out, on an arc), **hold** (long enough to
read), **settle** (a small overshoot back). S10's take at 24 a second: before about 4 frames (a sixth of a second),
main about 7 (0.3 s), settle about 7 (0.3 s); a "pop" version: before 6, main 1, settle 7.

| gesture | how (sources and Sam) | status |
|---|---|---|
| nod | the head tips about a point just below the ear, chin down AND in, 10-15 degrees for talk, down quicker than up (notes/learn/nod, from a public-domain drawing; Sam passed it after "it's not a nod, it's a head-bob") | Sam passed the tip |
| head shake | the head turns side to side about the neck, 2-3 swings, each smaller; eyes lead a little; Sam: "shake his head a little bit back and forth, like 'no idea'" | thin |
| shrug | shoulders up, one a frame or two before the other (S11); both arms up, palms open "like 'beats me!'" (Sam); brows up, corners down; hold; the drop is quicker than the rise. Sam: the old shrug was "barely legible" | to draw |
| point | the eyes and head go to the target first (Sam, GTA: Jason must look where he points), then the arm in an arc (S9), the elbow natural, never twisted (Sam's Kemi note, given twice); hold on the target | to draw |
| sigh | breath in first (chest and shoulders up a little), then a long breath out: shoulders and head drop, the mouth opens and lets the air go, lids lower. Sam: "body compressing into itself", "holding his head in his hands and just sighing downwards", "requires the mouth action" | to draw |
| startle | see Startled: blink and small dip, the pop, settle; then look about (Sam). Top size: not "cartoony" | to draw |
| lean in | the head leads, the body follows (S12, S11); sized to the shot: Brexit's 0.8 degree was invisible, then "comically large" | to draw |
| slump | the breath out first, then head, shoulders, chest, in that order (S11), a long slow ease out (S9) | to draw |
| palms up | forearms rise, hands turn open, elbows LOW and close (Huwbris: the open palm needed a low elbow, three rounds) | to draw |
| hand to chest | the palm flat on the breastbone, a small bow or tilt; sincere or apologetic | to draw |


## Look-alike pairs to test side by side (job step 7)
smug and proud; bored and sad; pleading and sad; apologetic and sheepish; irritated and furious; exasperated and
irritated; hopeful and pleading; curious and sincere; startled and scared. If Sam cannot tell a pair apart on his
phone, both go back.


## Sources reached (and not reached)

| # | source | what it gave | how I read it |
|---|---|---|---|
| S1 | Ekman and Friesen's face-muscle coding (FACS), its emotion table (Wikipedia, from EMFACS/FACSAID) | which face muscles make sad, surprise, fear, anger, disgust, happy, contempt | page read |
| S2 | Keltner 1995, "Signs of appeasement" (embarrassment, amusement, shame), J. Pers. Soc. Psych. 68 | embarrassment in order, with seconds | scanned pages read as pictures |
| S3 | Tracy and Robins 2004, pride (UC Davis report of the Psych. Science paper) | pride is mostly the body; the face alone does not read as pride | page read |
| S4 | Tracy and Matsumoto 2008 (shame), Wallbott 1998 (body and emotion) | shame and defeat: head down, shoulders slumped, chest narrowed | search summaries only |
| S5 | Ekman and Friesen 1986, contempt; Rychlowska 2017, smiles of superiority | smug: one mouth corner up and tightened; superior smiles are lopsided | search summaries only |
| S6 | Expression drawing handout (CUNY City Tech course, ExpressionGuide.pdf) | how to DRAW anger, disgust, fear, sadness, happiness: brow angles, lids, iris | pages read as pictures |
| S7 | Interest research (Frontiers ICT 2018 review; Campos; Mortillaro, Mehu, Scherer 2011) | curious: no fixed face; head tilt, head forward, lean in, brows | search summaries only |
| S8 | Tutoring-room studies of confusion and boredom (FACS-coded) | confusion: brows down and lids tight; boredom has no strong face sign | search summaries only |
| S9 | The twelve basic principles of animation (Wikipedia) | anticipation, slow in and out, arcs, overlap, a small face change at the start or end of a big move, moving holds, no mirror-image sides | page read |
| S10 | School of Motion, "How to animate character takes" | start, anticipation, accent, settle, with frame counts | page read |
| S11 | Skwigly, Andy Joule, "Acting for animation: observation" | every move starts from one part; shrug shoulders a frame or two apart; blink timing | page read |
| S12 | Cursa, "Basic acting beats" | head leads = curious, head lags = reluctant; open and closed bodies | page read |
| S13 | Eye-roll research (conversation studies) and Wikipedia "Eye roll" | exasperation reads from the roll together with the words; eyes go up in an arc | search summaries only |

**Not reached (Statement Two):** the Valve face primer and the Tuts+ expression lesson refused the reader (403);
Gary Faigin's book and Ed Hooks's book are not online to read; **video lessons I cannot watch**, only their written
versions and still pictures. Photos of real faces are not gathered yet: they come with the face-part test (step 3),
from free libraries first (Wikimedia Commons), news photos of real people only with Sam's OK for big UK news sites.


## What all the sources agree on (the rules under every how-to)

1. **The brows carry most feelings; the inner ends decide which.** Inner ends up = worry, sadness, pleading,
   apology (S1: sadness 1+4+15; S6). Inner ends down = cross, from irritated to furious (S1: anger 4; S6: a slight
   angle mild, steep intense). Both brows up level = surprise or interest (S1: 1+2). Sam passed this on Huwbris
   ("more slanted irritated eyebrows", then fixed in one round) and on Milburn.
2. **A real smile lifts the cheeks and narrows the eyes** (S1: happiness 6+12; S6: a crease under the lower lid).
   A mouth-only smile reads as polite or false. Brows pulled down on a smile reads evil or cruel (S6).
3. **Some feelings live in the body, not the face:** pride (S3: the face alone was not read as pride), shame and
   defeat (S4), boredom (S8), curiosity (S7). On a phone, and in every wide shot, these must be acted with the body.
4. **Every move: before, main, hold, settle** (S9, S10). The main pose is the one held long enough to read (S10:
   "the settle is the pose the audience will really read"). The face change goes at the start or end of a big body
   move, not during it (S9).
5. **One part leads, the rest follow a few frames later** (S11); never both sides at once (S9 "twins", S11 shrug).
6. **Bigger is not better** (Sam: "comically large", "spasmodic", brow "blends into the hair", wide eyes "psycho").
   Every feeling has a top size as well as a bottom size; the face-part test sets both at phone size.

