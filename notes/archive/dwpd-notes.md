# DWP'd: finished notes (moved from notes/archive/dwpd.md)

## Before (handover, 30 Nov: Sam asked this chat to stop and leave a note for a chat on ANOTHER account)
Newest work: branch `claude/create-claude-md-oe8z4g` (the main line) and `claude/gifted-cori-ip6rdc` (same work).
- **Rules that bite next:** 74 (Sam: "Please ensure acting notes are nailed first time as previous couple of films you quickly forgot about them or underdid them."), 11 (shot board before any move), 41 (arms: every arm ends in a hand; no end-on arm without the lens treatment).
- **Done:** the screen character (cast sheet passed two critique hunts, sent); shirt and trousers and the turn towards her (sent); plan, shots and acting list (Sam: Y to all, plus shot 1b); estimate 15% recorded.
- **Next (chat 2, Build, Opus high), in this order:**
  1. SEATED SCREEN: DONE in chat 1 (not yet critiqued or sent): `python3 source/dwp_screen.py seated OUT.jpg`. The lid's edge stands on its lap (LAP), thighs on the blue seat with round knee ends, shins down, the chrome cantilever chair (Sam's photo 1); hands rest on the seat under the page ('lap'), 'chest' hands on the page's blank lower half, the note held out in the FAR hand (pose_r='note'; the near hand reaching to her ran end-on, the arm check refused it). Critique it with the coach and set at the cast stage, then send.
  1b. WORK COACH: first draft `story/dwpd-people.txt` (`python3 source/people.py sheet dwpd OUT.jpg`). The face reads right (tired, reading glasses, flat mouth). FAULTS before anyone sees it: the bob turns into a bushy curly mass in the three-quarter and side views (the kit's turned bob; fix the drawing in the kit, kittest, so it is the same straight bob all round); the blouse's front is a flat white rectangle like a bib (give it a collar or use a jumper over the blouse).
  2. TWO-SHOT RISK: the screen faces the coach, so a camera square to the desk sees it nearly edge-on (a stick). The shots are LOCKED: fix the drawing by placing the camera along the desk end as in Sam's photo 1, so the screen is about 35 degrees off the lens (page readable) and the coach three-quarter; prove it on the shot board (rule 11) before any move.
  3. SCREEN ACTING CHECK: actcheck.py cannot split the screen into head and arms. Build a measured check from the Rig settings per acting-list row (tip in degrees against LEAN, turn towards her, arm pose change on the word), kittest, run before the first animatic.
  4. Cast the coach from the people kit (people.py, a description: middle-aged white woman, jobsworth office clothes, lanyard); the set from Sam's photos (references/dwpd/), benchmark rule 3; the bin and the note are NEW props.
- **Needs Sam:** his recordings of lines 1-12 (reminded: a second of silence after each line, Voice Isolation off); his opening text (never suggest one).
- **Read:** job-packs Build; satire.md Movement, One set one plan; figure-rig 2-4, 5c; this file.
- **Lost / Added:** none.
- **Open rule requests:** none.
- **For Claude:** `source/dwp_screen.py` MAP: `Rig(yaw, lean, pose, pose_r, seated)`, `LEAN` (Sam picked 3), `POSES` (down, open, up, hips, lap, chest, note), `FRONT_POSES`, `sheet`, `talk`, `seated`. Arms get one perspective scale per shoulder and fixed lengths 188/152 (the arm check). Spent on this film so far: about 2% after the character (Sam capped this chat at 2% more). Kit tests at the start skipped by Sam's Override (30 Nov).


## Chat 2 (2 Dec): the seated legs, still open (S3)
Sam's remark, 30 Nov: "We are still on 93% of my week :) maybe I'll just tell you when you're on 95%" (he will say when
the week reaches 95%).
Why the legs kept failing: the screen sat on the OLD flat seated legs (R7). The up-to-date sitting kit is the solid
body (solid_seat.py; new films sit on it, kittest new_film_on_sitting_body). Done this chat: SEAT_SP now seat_solid
'legs' (solid legs: knees level, real shoe shapes: S3c, S3d look fixed); the drawn chair seat moved up 78 to the seat
the legs actually rest on and spans the kit seat's own depth (S3e). Not yet sent.
STUCK (S3a, S3b): the solid legs' top is a ragged torn waist, and the bottom shows as a crumpled lump behind the thin
lid in three-quarter and side views. A clean-cut waistband (solid_seat `cut_top`, kit y 380) was added but changed
nothing: the per-dot height it tests (ab[..., 4]) is probably not in kit units, or the waist sits below 380.
To unstick: print ab[..., 4] over the waist dots to find the right units; then cut there with the inked band. Then
side by side with the kit's own seated person at yaws 0/35/70/90, every meeting point at full size, before sending.

Why the old way was used (Sam asked, 2 Dec): (1) the kit finder's top answer for "seated lower body" was the old
flat-legs row, which still said "on for every new film"; the solid body was one line in another section and never
came up. FIXED: that row now opens "SUPERSEDED for new films" and points to solid_seat. (2) The switch to the solid
body lives only in the cast-file loader (people.BODY_SPEC), so a hand-built character like the screen never got it,
and views.seated_lower fell back to the old way with no warning. FIXED (Sam's Y, 2 Dec): views_b.seated_lower now
refuses the old flat legs unless the spec carries seat_old (people.load stamps it for BEFORE_BODY films; castsheet's
old-look check sets it); kittest old_seated_legs_refused (chat 1's spec is refused, Patriots 5's still draws).

Sam, 2 Dec: "Just take the legs you've built already before for a male character. Spray them this colour. And stick
the screen on top where the torso is. It's not so hard." DONE: SEAT_SP is Huw's own seated body from Disgraced
(solid body), trousers and shoes recoloured, cut at the lid's bottom edge (cut_top in the pose's moved frame: the
first try at 380 was above the body and cut nothing). Sent review/dwpd/seated-huw-legs.jpg. Small marks still seen at
full size: a thin pale line along the waist just under the screen; two ink dots on the thighs (pocket corners?).

Work coach (chat 2, 2 Dec): FIXED the bob turning into a bushy curly mass (people_turned: a bob's turned fall is
straight; from behind the fall is laid again over the skull's ring line). FIXED the bib: outfit now a navy jumper over
a blouse with an open collar, grey trousers. ADDED a lanyard (new kit extra 'lanyard', people_famous.lanyard: teal
strap, clip, white ID card; front and turned, none from behind). Still seen close up: a faint diagonal line at the top
of the hair in the three-quarter back view; a small notch at ear height on the bob from behind. Kittests: 7 passed;
turned_heads_for_anyone FAILS on "Vance side and behind unchanged" but failed the same before these changes
(checked with the changes put aside): not this chat's, left for the tool audit chat.

Sam, 2 Dec: "Could you make this character a bit younger looking, like make her sort of mid-30s? ... the voice I'm
aiming for the joke, she needs to be a bit younger." DONE: about 35: glossy brown bob (112 76 50), no reading glasses,
narrower jaw, eyes a little bigger and more open, fuller lower lip, lashes, 'soft' (no eye bags, faint folds); bored
mouth kept. Sent review/dwpd/coach-younger.jpg (full figures). OPEN, seen in a large close-up (her singles are close): a dark
line runs round inside the hair over the fringe (front) and inside the fall (three-quarter, side); a step where the
hair meets the cheek in the side view. Fix before her singles. Brief row 6 now reads "mid-30s" (Sam's change).

Sam, 2 Dec: "Make her hair from front on image apply to each side." DONE: the bob's turned fall has straight sides
(no flare, people_famous._turned_long bob=True), ends at the jaw like the front, and the fringe comes down to the
brows in the turned views (people_turned STYLES 'bob' hl 0.15, was -0.12; also changes Blessed and Protest Tiers'
turned bobs, posted: their saved films are untouched). The fall is laid again over the hair's top from 30 degrees
round (its edge inked only below the ear, under 120). STUCK: thin lines still show INSIDE the hair close up (front: a
ring round inside the bob; three-quarter: a line down the cheek side; back three-quarter: a diagonal at the top).
They are the top-of-hair mass outline (turnhead.hair inks its own shape) where it lies over the hanging fall. To
unstick: draw the top and the fall unlined, then ink only the outer edge of the two together (their joined mask).
Sent review/dwpd/coach-hair-all-sides.jpg.

Sam, 2 Dec, on the three-quarter view: "This angle is incorrect." Then, on the fix (far-side strip under the top,
straight fringe edge): "No, it's terrible. Doesn't match at all. Looks weird." HONEST STATE: patching the turned
haircut piece by piece by eye (top shape, hanging part, a far strip, each per angle) does not carry the front bob
round. What it needs (rule: say so, do not keep patching): reference photos of a straight bob with a fringe from front,
three-quarter, side, back three-quarter and back; and the bob built ONCE as a 3D shape (like the solid body) that every
view is cut from, so the front and the turned views cannot disagree. Then a check: each turned view compared with the
front for the same parts (fringe line, both side curtains, length to the jaw). The patches from this chat are still in
people_turned / people_famous (bob only): the next chat decides whether to keep any once the 3D bob exists.

Solid bob (chat 3, 2 Dec, Sam's "1 Y"): DONE. The coach's bob is built ONCE as a 3D haircut round the kit head
(source/bob3d.py): its sizes read off the people kit's front bob, the hair hanging straight below the temples, the
side hair's front edge a straight drop in front of the ear; every view (front included) is cut from it and filled and
inked round once, so front and turned views cannot disagree and no line can sit inside the hair. Every new film's bob
is solid (people.BEFORE_BOB lists the films before, which keep theirs). The front keeps its shape (under 4% differs:
the old ring inside the front is gone, the ends finish level and rounded). Check: bob3d.faults (each turned view
against the front: fringe line height, hair both sides of the face, ends at the same length, no ink or skin inside the
hair); kittest solid_bob (flags the old bob's faults Sam saw, passes the solid one). Reference photos:
notes/learn/bob-3d/refs (front x2, side; Wikimedia refused). Sent review/dwpd/coach-bob-solid.png (close-ups at 0, 45,
90, 135, 180 and the full figures). Chat 2's bob patches (people_turned 'bob' hl 0.15, far strip, laid-again fall;
people_famous._turned_long bob/over) STAY: only the films before the solid bob draw them (Blessed and Protest Tiers'
posted bobs are saved films either way). Seen, not hair: from behind three-quarter the far jaw shows as a small flap
below the hair, and a dark notch at the top of the near shoulder (body kit; were there before).


## Sam's notes on the seated screen (30 Nov)
S1 (close-up of my hand-built legs): "Please ensure it has legs/butt/lower body compliant with our up to date sitting
kit." S2: "The legs are broken in every way and are not fine." FIXED: the legs are now the sitting kit's own
(views.seated_lower on sitting.pose 'upright'), the lid stands over the hips like a body, the lap in front.
Why nobody saw it: the kit search at the start listed "Seated lower body as one shape (R7)" and I built my own legs
anyway, then judged them by eye ("reads seated"). The second break: moving the kit's pose under the screen also moved
the knee poles (directions, not points), so the knees bent to the floor. Lessons: (1) a body part the catalogue
already has is never hand-built (rule 28); (2) only points are moved, never directions; (3) before sending a seated
drawing, compare it side by side with the kit's own seated person at the same view.

S3 (30 Nov, Sam's close-up of seated-test-2, "Explain why this is fine"): it is NOT fine; I sent it as fixed after
judging at phone size only (Seeing like Sam point 1 skipped). Faults, all open, FIRST JOB of the next chat:
 a. the R7 bottom shows as a lump left of the thighs (no torso hides it: the lid is thin);
 b. a stray line across the near thigh and a triangle of seat between the thighs (thighs not joined);
 c. the far knee hangs lower than the near one, like a dropped bag (knees not level);
 d. shoes are shapeless black blobs;
 e. the chair's front tube and the legs cross confusingly (what is in front of what).
Order: draw the kit's own seated person (sitting.pose 'upright', views.person) at yaw 35 beside the screen, same
scale; faults the kit also has are fixed IN THE KIT (kittest); mine (a: hide or trim the bottom behind the lid's
depth; c: level knees) fixed in dwp_screen; then look at every meeting point at full size before any send.


## Chat 6 (3 Dec): Sam's recordings
- Takes to script lines (numbered per character): Coach_2 = 3a, Coach_3 = 3b, Coach_4 = 5, Coach_5 = 7, Coach_6 = 9,
  Coach_7 = 11, Coach_8 = 12; Screen_1 = 2, Screen_2 = 4, Screen_3 = 6, Screen_4 = 8, Screen_5 = 10. Coach_1 = 1 (sent 3 Dec;
  heard: "So you describe yourself as disabled and want to make a claim.", no second "you": the take wins).
- His words differ from SCRIPT; the take wins (captions follow the voice, as Open Wounds): 6 "That's not really the
  point" (was "problem"); 8 adds "You have cookies?"; 7 "Can you offer..." (was "Do you"); 9 adds "on this occasion";
  11 "Okay, thank you very much" (was "Alright, thank you"). SCRIPT not yet changed: the build does it, the clock taken
  from the takes (brexit_is_done._voices is the pattern: takes.clean, then words.times).
- Sound (Sam, 3 Dec): "Typing sound effect for when Screen is giving his answers." His file: sounds/dwpd/typing.mp3
  (8.1 s, keyboard typing). It plays under each of the screen's five lines (Screen_1..5), sitting below his voice, cut
  or looped to each line's length; never under the coach's lines.
- Speech-to-text (Sam, 3 Dec, "permanently installed"): model and install files in source/data/whisper; words.py
  `ready` joins and installs with no internet; setup.sh runs it at start. Tested with the download deleted and on an
  empty install.


## Chat 4 (2 Dec): Sam's staging note on the two-shot
Sam, 2 Dec (his picture references/dwpd/03-sam-staging-two-chairs.jpg: two people in director's chairs, side by side,
each turned three-quarter towards the other): "Poor placement. Screen character sits on left in chair, 3/4, coach
sits on right 3/4, in the middle the desk between them at a side angle, positioning taking into account layout of
social media screens, Jobcentre plus detailing around them. See reference for similar positioning showing dynamic 3/4
figure interaction."
Why it was missed: I worked the two-shot as a true plan (each one facing the other exactly), which forced the coach
round towards the lens with the screen far behind her, instead of the stage convention Sam's picture shows: both at
the same distance, each turned halfway between the other and the lens. Lesson for the board check: a two-shot of a
conversation is the side-by-side three-quarter cheat unless Sam says otherwise, framed inside the app-safe area.

Kind: film. Acting notes sent to Sam: 30 Nov 2026.


## Chat 5 (3 Dec): the screen's acting
- screencheck.py measures, through each moment's shot camera at phone size: tip in degrees and lid-top travel; arms
  arriving ON the word (not 0.8 s early); hands inside the picture, not hidden behind the lid, raised enough to read
  (READS); the talking rock in and back; still, sag, slump, frozen, drop; turned to her (30 deg, the staging cheat);
  every screen row of this file's acting list keyed.
- Poses (dwp_screen.py): explain (our-left hand, the side with room in the single), shrug (palms up just past its
  sides), plead (both forward in front of the page's foot), chest and note redrawn (hands in front of the page).
- Lessons kept (each first draft passed a moved-and-in-picture measure yet read wrong): pleading hands hung at the
  lap; the shrug's hands left the single; the note's hands sat a metre apart (one at the lid's corner); the chest hands sat at the lid's
  foot. Then the bare seated chat's checks (arm_faults, waist_gap) and the house arm rule found
  three elbows folded under 25 degrees, the note's far forearm squashed end-on, and two hands half-cut at the
  frame's edge (the check had measured the wrist only): all now in screencheck (every frame on camera; EDGE 75),
  poses searched against them, two moves routed by way of a third pose (dwpd.VIA). The kittest proves each is now
  flagged, and a row missing from SCREEN_ROWS. Not this film's: five kit tests failing before this chat too
  (head_moves_sized_from_distance, turned_heads_for_anyone, acting_at_milburn_standard, huw_closed_mouth_level,
  disgraced_animatic3_beats).
- For Claude: the screen's arm poses give directions only (upper arm 188, forearm 152) and the lean swings forward
  hands DOWN, so pose them high. The parallel bare-seated chat changes dwp_screen.py's waist: this chat changed only
  the poses, pose_of/is_front and Rig.marks.

## Chat 4 (2 Dec): For Claude
- People placed by cam.project of the hips' floor point (k = ppm x 0.00152); the coach is a snapped view, so her
  single's camera stays ON her facing line (long lens) or her hands leave the keyboard; plan.py reads turned sizes as
  it stands (past 45 degrees x and z swap), the drawing reads DESK.


## Chat 7 (3 Dec): the clock, sound, her face, Sam's two notes
- Clock from all 13 takes (dwpd._voices: takes.clean, words.times; "All right" joined as "Alright"); GAP sets the
  silences (5 and 7 cut in on the screen's cut-off lines); film 54.7 s. word_at reads the takes.
- Typing under lines 4, 6, 8, 10 (not 2: she starts typing at line 3, brief row 12), -37 LUFS, a beat behind his first
  word; `dwpd.py sound` passes (voice 12 dB over it). Told Sam as a "Lost:" line.
- Her face: lips on her takes, blinks, head life, bored lids; eyes on the monitor; the one look on "Gov" (eyes
  further left, lids lift). Hand on the mouse until "Alright", typing to line 11, one burst on 12.
- Sam's note (3 Dec) "2 stray black lines above her eyes": the people kit's lash line is drawn at a wide-open lid's
  height, so on her heavy lids it floated above the eye. Now `lashes: lid` (people.py, faces.eye): lashes on the lid.
  Why missed: no check compared the lash line with the lid it belongs to; looked at full size this time.
- Found while looking: her head's 3-degree tip showed the back of her bob in the two-shot (bob3d read the screen scale
  upright). Fixed; kittest bob_face_tipped (fails on the old code).
- Sam's note (3 Dec) "increase the size of the screen character ... by another 50% ... slightly over the desk a bit,
  as long as it doesn't clip through the desk": SCREEN_SCALE 1.5 in the two-shot (his chair with him); measured: every
  body point stays outside the desk's footprint (nearest 0.13 m). In his own shots 1.5 put his hands out of the locked
  frames (screencheck: shrug, plead), so SCALE_IN = {'two'} until Sam answers (question 2).
- The note hand-over (moves): seated, they are 1.85 m apart hip to hip; his arms (fixed to the lid's sides) reach
  0.45 m forward, hers about 0.8 m: the note cannot cross. Asked Sam (question 1). Not built yet.
- screencheck 13 of 13 (the rock now starts 0.3 s before a line so the lean lands on its first word).

## Chat 14 (4 Dec, Opus): Sam's notes on animatic 3, as built (was Where things stand)
- **Sam's notes on animatic 3 (4 Dec), word for word, to do first (Build, Opus high):**
  1. "We need to break up the opening shot, cut to a close up of her when she starts speaking and back to the wide
     shot at half way through her line." (His own change to the locked shots: shot 1 becomes two-shot, her close-up
     from her line 1's first word, back to the two-shot at the middle of line 1. A choice, not a mistake: rule 7.)
  2. "She needs to use two hands to scrunch the paper — it's a two handed activity. Currently it looks as though it
     sucks into one hand." (A mistake: the crumple, dwpd_note.draw_crumple + hand_at, is one fist; build both her
     hands on the sheet over CRUMPLE_T, her right hand leaving the keys and coming back after. Put two-handed
     handling into the tool, not just this frame: rule 2.)
  3. "The cookies moment. He sits up straight at 'wait', and then a little forward at 'you have cookies?' Currently
     he leans back too far." (Direction change: LOOK_UP 48 went too far. Find "wait" in Sam's take of line 8
     (Screen_4 words file); lean to upright (about 0) on "wait", then a little forward on "You have cookies?";
     arms sinking a bit stays unless it fights this.)
  Then: the stray patch on her hair at 47.5-48.0 s (below). Then animatic 4 to Sam.
- **Chat 14, note 1 built:** shot 1 is now three: two-shot to 0.61 s, her close-up ('coach close': her own camera,
  long lens closer, head and shoulders) to 2.21 s (just before "and"), two-shot again. To check in the full-size
  frames before animatic 4: on "disabled" (1.83-2.25 s) her one visible eye seemed to look screen-RIGHT, but he is far
  screen-left from this camera; if so the glance must turn towards him (the singles may share it: shot 8's look on
  "Mr .Gov"). Step limit hit before a clean crop of her eyes.
- **Chat 14, note 2 built:** over the crumple her right hand leaves the keys, takes the sheet's far end, both fists
  squeeze it into a ball between them (lifted to her chest), then her right hand goes back to the keys as her left
  closes on the ball for the throw (dwpd_note.two_hands, _squeeze). Tool: grips.HANDS_FOR / hands_faults (a scrunch,
  tear or fold takes two hands); the film prints a fault if fewer are on it. Seen full size at 48.95-49.9 s. Went 4
  steps past the note's limit (the crop box was in the small video's size; still.py now takes full-size boxes).
- **Chat 14, note 3 built:** Sam's take has no "wait" (no sound between "damaged." and "You have cookies?", 32.4-33.2
  s): read as that silent beat. The plea's rock ends with "damaged."; it sits up straight (0) in the beat, pleading arms
  sinking a bit; then 10 in on "cookies" (6 did not show at phone size). Told Sam the reading.
- **Chat 14, hair patch fixed:** a hole in the solid bob's shape at the crown when her head tipped 30 in (the
  skull's depth beat the hair's), inked round. Fixed in the tool: bob3d._fill_gaps fills any small closed gap inside
  the hair (the face opening is never one). Seen gone at 47.6 and 47.85 s full size. Also fixed my own slip: her
  other hand was lifted over the desk through the whole reach (a loose round hand on the desk edge); now only while
  it is on the sheet.
- **Next (chat 14, Build, Opus high):** the three notes above, the hair patch, animatic 4.
- Animatic 3 (chat 13): animations/dwpd-animatic.mp4, sent. Shot 9 alone re-renders with
  `python3 source/dwpd.py final animations/drafts/dwpd-animatic.mp4 --small --reuse --redo 9` (12 min; a fresh
  container has no cache: about 50 min for the whole film).
- Over budget: the film is past 15% of a week (about 18% with chat 13); told Sam.

- **Done chat 10:** screencheck 13 of 13 and `dwpd.py looks` clean on the closer framing AND on her half of the note.
  Her half is built (dwpd_note.reach/hand_at/free_state, dwpd._coach_pose): her right hand reaches (chair rolls in
  ROLL_TAKE 190 units, lean 22: the arm was 60-130 dots short at lean 29 alone), pinches the far-right corner on
  "thank", he lets go (RELEASE), the sheet hangs and swings (pendulum), carried to the bin, let go at DROP, falls
  and is hidden below the bin's rim; her hand goes back to the keys. Her hand is pasted over the sheet (hand mask).
  Helper drawings sit inside `dwpd._quiet` so the hand check never reads them.
- **Weak spot, to look at full size first:** the bin is BEHIND the desk's near edge from the two-shot camera, so from
  DROP-0.5 s her hand and the sheet's top are hidden by the desk; only the sheet's foot shows below the edge going in
  (drawn before the desk). If Sam finds the drop unclear: move the bin (set dressing, not the shot) to where it is seen
  (her left, towards the camera) and use her left hand; that is more work. Not yet seen by Sam.
- **Was next for chat 11 (done in chats 11-13):** look at frames 47.0-50.6 s at full size (sheet in the hand at the pinch, swing, the drop,
  the chair's roll against the desk leg and her feet); then the coach's ACT_ROWS, set critique pack, KEEP_CLEAR
  (captions only), SHOT_MARKS, brief ticks, pose looks; then pre-flight and offer the animatic. Not run yet: kit tests
  on the shared changes (`kittests.py --touching limbs.install`).
- **Shared kit change from the acting learning job (chat 4, 3 Dec):** "eyes down" (gaze_dy above 0) now draws on the
  front face (before it did nothing), and the turned face reads gaze_dy on the same scale (a share of the eye, -1 up
  .. 1 down; before, drawing units). The coach's `gaze_dy 1.5` ("on her monitor: a little down") now really looks
  down (capped at 1). Look at her eyes in the full-size frames before the animatic.
- **Needs Sam:** none yet. **Branches named (not merged), logs and settings trials only:** claude/wizardly-fermi-27yl91,
  claude/optimistic-hopper-u0w6tg, claude/trusting-babbage-a1n892, claude/festive-archimedes-c2uemp,
  claude/lucid-archimedes-z91suc, claude/jolly-ramanujan-2lcl2o, claude/upbeat-dirac-w16tn9, claude/r16-floor-all,
  claude/r16-floor-deny; and two other jobs' branches still being worked on (chat 14 start): claude/tool-audit-chat4 (the tool audit), claude/right-first-time-limit2-chat6 (right-first-time).

## Chat 14 (3 Dec, account B, Sonnet): Sam's two sound files
- Sam sent a paper scrunch and a paper-into-bin sound (kept as sounds/dwpd/crunch.mp3 and bin-toss.mp3). Wired in
  dwpd.PAPER_FX: the scrunch plays over the crumple (CRUMPLE_T, from 0.5 s into the file), the toss's first thump lands
  just after DROP. Voice-over-bed check passes. Animatic 3 (Sam's chat 13 notes plus these sounds) rendering to
  animations/dwpd-animatic3.mp4; the screen's acting check was cut off by the usage limit and still needs a run.

## Chat 13 (3 Dec): Sam's notes on animatic 2
Sam's words: "Look at the paper pass frame by frame and you'll see irregularities. Make sure the paper is firmly in
her hand and she's sat fully back before she looks him dead in the screen and crumples it and chucks it hard in the
bin. A pause whilst she stares hard at him. Then her final line. The 'you have cookies' correction isn't strong
enough, it's not noticeable that he's hopeful. Really have him look up, his arms dropping a bit. This bin is
clipping through the bottom of the chair -- why not noticed?"
- Paper pass, irregularities found frame by frame: (1) her hand fell 86 dots short of the corner at the take, so the
  sheet slid out of his hands to meet her; (2) the sheet turned from held to hanging by blending its corners, so it
  went edge-on (a line) and floated beside her hand for two frames; (3) it swung on a pendulum while carried; (4) it
  crumpled in 0.4 s while still out at arm's length. Fixed: she leans 30 (was 22), her chair rolls 420 (was 280), he
  pushes it out to her (TAKE_LEAN 38, was 30): 8 dots short now, inside her drawn hand. The sheet stays stiff in her
  fist (dwpd_note._gripped: its held shape, corner in her fingers, tipping part way down), comes back with her as she
  sits fully back (dwpd.BACK, lean 3, chair back), she looks at him (LOOK_AT), crumples it in her fist over 0.6 s
  (draw_crumple: the outline pulled in and buckled, never see-through), winds up by her head and throws it hard down
  into the bin on DROP without looking at it. Hard stare (eyes on him, brows down: HARD_FROWN 0.12; 0.45 and 0.2 drew
  the near brow into the nose line) through the 1.4 s pause and her last line; she types only after it.
- Cookies: the tip back was 9 degrees (from 20 in to 11 in: still leaning in). Now 48: from 20 in to 28 back in
  0.35 s, arms sinking 60% of the way to the lap. A lift in the chair as well was tried: his thighs left the seat
  and passed behind it (no).
- Bin: it stands nearer the camera than her chair but was painted first, so the chair's feet were painted over it.
  Why nobody saw it: the shared clipping check (cover.py) records only scenery the standard scenery painter draws; this
  film's bin is drawn by its own code (sets.draw_parts), so the check never knew the bin existed (it saw only her
  body, arms and head). The full-size looks in chats 11-12 looked at the hand and the drop, never at the bin's foot.
  Fixed the seeing: sets.draw_parts(..., cover_name=NAME) records the pieces at their real depth; kittest
  bin_in_front_of_chair fails on the old order and passes now. Fixed the frame: the bin is drawn after her in the
  two-shot (BIN_LAST). Lesson for other films: name every own-drawn prop with cover_name so the check sees it.
- Sam, 3 Dec (2nd and 3rd notes): "Really make her yeet it into the bin." Then: "For comic timing, I suggest a single
  forceful throw rather than a big wind up." Done: after the crumple she holds still, staring (0.38 s), a short cock of
  the fist by her shoulder (0.08 s), one whip (0.1 s) with her whole weight in (lean +16, was +9), the ball straight
  into the bin in 0.12 s with speed lines (draw_streak), a big follow-through. A big wind-up behind her head was built
  first and dropped on his note. The bin does not move on the hit: a paper ball weighs a few grams (rule: physical).
- Sam's sounds, 3 Dec ("Paper scrunch and paper hitting inside of bin"): saved as sounds/dwpd/paper-crunch.mp3 and
  bin-toss.mp3; PAPER_FX puts the crunch (from 1.05 s in his file) under the crumple and the bin hit (0.33 s in his
  file) on the ball's landing.
- Animatic 3 rendered (3 Dec, chat 13). Picture checks: the five old flags (POSE x2, RESTS x2, MOUTH; on animatic 2
  too) and one new: HANDS 47.25 s (her reaching arm "under her head"). Fixed the arm order (HAND always in j['over']
  during the reach); still flagged; looked at full size (frames 566-568): her hand is beside the monitor, clear of
  her hair: judged a false alarm (the hair's outline counted as head). Seen at full size, NOT fixed: a small outlined
  patch on top of her hair at 47.5-48.0 s (frames 570-576, leaning 30 in for the take); first job next chat (find
  which hair piece draws it: facehouse_b.bob_shapes / people_parts._hair_mass). Also seen: the monitor stands in
  front of her face during the take (true to depth; on animatic 2 too, no note from Sam).
- Lost: none. Added: her chair rolls further in for the take; she sits back further than at the keys (3 degrees
  against 9) for the stare.
- Acting list rows changed by Sam's note: 11 coach (takes it, sits back, looks at him, crumples, throws hard), 12 coach
  (stares hard at him through the pause and the line; typing only after), 8 screen (looks up, arms sink).

## Chat 9 (3 Dec): Sam's framing notes, the paper-look gate
- Framing (Sam, 3 Dec): two-shot camera kept at Sam's angle, moved in the picture (dwpd_plan.TWO shift 105 right,
  180 down; cam_of reads 'shift'). Measured over every two-shot frame: his widest arm 85 dots from the left (seated 99),
  her chair 111 from the right, her hair at x 898 (buttons at 900). Closer (4%) pushed her hair into the buttons; an
  orbit spoilt Sam's view. The desk's middle lands at about x 637, not 540: he is 1.5x her size, so the desk at 540
  would cut his arm off the left edge. Tell Sam (not yet sent). Front floor 690 -> about 530 dots.
- Sign moved left and up above her head (PL.SIGN x 0.75-2.35, y 2.15-2.6), north windows end at 0.55 (were 1.0);
  readable at phone size. Screen single: the window now ends a little earlier behind the glass divider.
- A framing check was built, then taken out after Sam's answer (Sam stopped the run to ask why every note gets a check). Sam, 3 Dec: "Yes, do one for now. And we will have a look at the what Sam sees rule later":
  for now a new check only for a fault that can come back in other shots or films; a one-off note is fixed and
  written in the notes. Rule text not changed yet (he will look at it later). The framing check stays (built).
- Paper look gate built (Sam's S7 extension): humancheck.paper_faults refuses a still for Sam with no paper look
  (names with diagram/chart/plain-ok pass); kittest paper_look_on_pictures_for_sam passes.
- Shared-code kit tests (limbs.install): only huw_closed_mouth_level and disgraced_animatic3_beats red, both red before
  chat 8 (notes/archive/huang.md, notes/archive/disgraced.md); 23 passed. `--touching views_d.person` picks no test (filter finds none:
  name the right code piece next chat). On the new framing: screencheck 13 of 13, `dwpd.py looks` clean.
- Branch named, not merged: claude/gracious-noether-h0n34l (the Huang chat, live).

- **Sam, 3 Dec: NO Hook Text for this film** ("I think I'm going to run this film without a hook text as an
  experiment, see if it makes any difference"). Manual note: no opening text is needed or placed; skip every Hook
  Text step and check for DWP'd (HOOK place dropped from the list); "Needs Sam: his opening text" is closed.
- Sam, 3 Dec (2nd framing note): "we can move in a little bit closer because there's still a lot of empty floor ...
  I want the scene to be right in front of the viewers' faces". Done: 10% closer (focal 1287, shift 130 right 270
  down), sign x 0.5-2.0, north windows end at 0.3. Widest arm 53 from the left, chair 54 from the right, her hair
  edge x 949 (margin before the buttons). Any closer cuts his arm or puts her face under the buttons. Not yet re-run:
  screencheck and `dwpd.py looks` on this framing (next chat, first). Sam: "Don't worry about opening checks."
- Sam, 3 Dec: "To save on usage, please do as much of that work as possible on Sonnet": the rest of the build to the
  first animatic goes to a Sonnet chat (his word overrides the Opus-for-new-things line for this film).
## Chat 9: first jobs (from chat 8)
- **Sam, 3 Dec (permanent rule, S7 extended):** "make sure that the paper filter that we use on our movies is present
  when you're building, so I can see how it affects the visuals and the colors." Done in chat 8: rulebook S7, rule
  history, Build pack, `house_look.for_sam`, `dwpd.still()`. Still to build: the check (a picture about to go to Sam
  measured by paperlook and refused without the look; a kittest that fails on a clean still). Every still sent from
  now on (the new two-shot first) goes through `dwpd.still()`.
- **Sam's note (3 Dec, chat 8), FIRST in chat 9: the two-shot framing.** His words: "Please make sure that the desk
  is centralized in the frame. So the desk is in the middle and each character has the same amount of space on
  either side. Not too much empty floor space at the front. If you need to move the background to make that work,
  then please do, because I like the window being on the left and the job center sign being on the right. We need
  to have enough of the job center sign so that the location is immediately recognizable." (His own change to the
  locked two-shot camera, dwpd_plan.TWO: allowed because he asks it.) Measure in the picture: the desk's middle at
  x 540; the gap from the frame's left edge to the screen's outline equal to the gap from the coach to the right
  edge (at phone size, every two-shot frame, the risen lean included); the floor below the feet cut down (lower the
  look point / tilt, keep the app-safe area); the west windows still on the left, the Jobcentre Plus sign wholly in
  (its words and green square readable at phone size); move the room's back pieces (sign, notice board, windows) in
  the plan if the camera move pushes them out. Then re-run screencheck (its shots' hands inside the picture) and
  `dwpd.py looks`, and send Sam the new two-shot still before the note work.
- **Next (chat 9, Build, Opus high), then:** her half of the note ("The note move: plan" below, from "she reaches"):
  from TAKE (`dwpd.TAKE`, "thank") `dwpd_note.state` returns None (the note is not drawn yet). Build: her right hand
  (coach_j arms R: arm_free, her lean 9 to 30 from 46.9 s, arriving on TAKE) onto the held note's far corner
  (picture: `dwpd_note.held_quad` far-right corner through rig_px; views.hands_onto lands her drawn hand there);
  he lets go at RELEASE; it hangs from her drawn hand (spy as hands_onto does), swings, carried out to her right
  over the bin (behind her: j['over'] drops that arm automatically once her hand is behind her shoulder), let go
  at DROP, falls about 0.3 s into the bin (the part inside hidden by the bin's wall; seen through its opening).
  Her hand over the note at the pinch: re-composite her hand's pixels after the note. Then he sits back (SIT, keyed)
  with his arms dropping (row 11, keyed). Then the rest of the list: the coach's ACT_ROWS, the Jobcentre benchmark
  (rule 3), the set's critique pack, KEEP_CLEAR, HOOK place, SHOT_MARKS, brief ticks, pose looks (rule 41), then
  offer the first animatic.
- **Kit tests not yet run on the shared changes (chat 9, before building):** limbs.BIG_ONLY (shape memory) and
  views_d j['over'] / _neck_keep touch every film's arms: run `python3 source/kittests.py --touching limbs.install` and
  `--touching views_d.person`; the four tests reaching the screen code passed (screen_acting, bob_face_tipped,
  legs_gap_see_through, shoulder_cap_seen).

## Chat 8 (3 Dec): Sam's two notes, the screen's half of the note
- Sam's note (3 Dec): "the gap between the screen character's legs has been filled in the same colour of his
  trousers. It should be see-through, as there's nothing there." Why: the bare legs' hole filling
  (solid_seat._kit_waist, meant for the 3D model's pinholes of 1 to 4 dots) filled the closed gap between his shins
  (knees and shoes touch): 4134 dots. Why nobody saw it: no check compared the painted legs with the body under
  them. Fix: only holes up to PINHOLE (40 dots) are filled. Check: solid_seat.painted_faults (cloth painted where
  the body is not); kittest legs_gap_see_through (fails on the old filling).
- Sam's note (3 Dec): the coach's arms in three-quarter "do not look like one seamless body part. There is a clear
  barrier between the shoulder and the torso. If you look at our characters, they shouldn't be like that, because those lines don't exist in real life." Two causes. (1) The desk is drawn between her body and her arms
  (forearms on it); its 80-odd perforation holes pushed her jumper out of the arm's memory of the last 80 shapes,
  so the near arm joined nothing and kept its round cap (limbs.BIG_ONLY: the memory keeps only body-sized shapes).
  (2) Her far arm, drawn behind her, had the jumper's outline run over its shoulder top (views j['over']: dwpd
  draws an arm reaching forward over the body with the one-outline join). Why nobody saw it: the hand check's seam
  test did catch (1) but runs only at pre-flight; it lets (2) through by design (a line across an arm behind the
  body). Checks: handcheck.cap_faults (a line from the outline over the shoulder top, between sleeve and body);
  kittest shoulder_cap_seen (catches both old drawings); `python3 source/dwpd.py looks` runs the hand check and the
  legs check on every shot's middle frame while building. Rule 30: rule 41's one-outline shoulder had been fixed
  before (Ad-Vanced Notice, GTA from the back); this was a new way for it to fail (a set piece drawn inside a person).
  A faint V where the far arm's inner edge fades in at mid upper arm: look at full size in the critique. Drawn over
  the body, her far arm first painted over her collar's edge: views_d._neck_keep / _neck_restore put back what was
  not the sleeve's cloth round the neck's foot (looked at 8x: collar whole).
- The half-rise: dwp_screen.seated_joints(rise) is the sitting kit's stand_up at RISE_U 0.6 (hips up 0.27 m, forward
  0.25 m at 1.5x), the floor kept still; the lid rides the hips (Rig._rl on every lid and arm point), turned
  RISE_TWIST 4 degrees towards her (20 and 8 showed his far arm end-on: screencheck squashed). Keys: rise RISE
  (line 10's start - 0.15 to "note"), lean RISE_LEAN 22 + talking rock 7, TAKE_LEAN 30 on "thank", sinks back SIT
  (DROP - 0.15 to + 0.65).
- The note: his arms cannot reach the middle of his own lap (short beside the 1.5 m lid), so it lies on the desk's
  public side in his far hand's reach from the start (dwpd_note.DESK_AT; seen in the two-shot left of her forms).
  His far hand reaches it (PICK: dwp_screen.ik, solved so the drawn hand covers its corner on the picture), lifts it,
  both hands hold it at its near corners on "note", the far hand higher so its face (handwriting) shows.
- Measured (dwpd_note "gap" sums, chat 8): at the take, screen lean 30 and her lean 30, the note's far corner is
  about 0.64 m from her shoulder; her reach to a pinch is about 0.66 m (arm 0.58 + hand): she just reaches, arm out
  straight. Nothing enters the desk box (the note is 0.5 m over it).
- Cost: the session data carries no app cost figure this chat (get_session: no usage); the cost watch put it at
  about 2.6% of a week (125 steps, Build, account letter as before).
- Lost: none. Added: the note lies on the desk in front of him from the first shot (so it never appears from
  nowhere) - told Sam.

## The note move: plan (chat 7, from Sam's pick 1)
- Facts: hips 1.85 m apart; the screen faces 30 deg off her (the staging cheat); his arms fixed at the lid's sides
  (0.55 m out at 1.5x) reach about 0.45 m forward seated; she reaches about 0.8 m with a 25 deg lean.
- Build: a half-rise for the screen (sitting kit stand_up at part u: hips up and forward about 0.25 m, the lid rides
  the hips; Rig needs a body offset on every _rot_lid point and the bare seated legs half risen), turning towards her
  as it rises; note held in both hands at its near edge; she reaches with her right hand (arm_free, lean 25-30),
  pinches the far corner on "thank you", the note swings to hang from the corner, carried to the bin (her right,
  behind her: drawn before her body once behind her hip), let go at DROP, falls 0.3 s into the bin (clipped at the rim).
- Picture anchors: the screen's hands from Rig.marks, hers by views.hands_onto; measure the real 3D gap at the take
  (must be under the note's length) and check nothing enters the desk box.

## Chat 12 (3 Dec): acting notes, both characters
- Explained to Sam first (Y). Head life: the coach's head moves on her own voice plus a dip while she types
  (`_CoachHead`); the screen has no head, its tip on its voice is its head life (`_ScreenTip`). Both in `HEAD_LIFE`.
- Screen: already measured by screencheck (13 of 13 rows pass, line by line).
- Coach: actcheck cannot see her (typing hands sit at the frame's bottom edge: travel 0.00; head tilts barely move
  the centre: 0.05). New `source/coachcheck.py` + `COACH_ROWS` in the film: taps a second (at least 2.5, each lift 25
  units or more), head tilt/dip, the one look on "Gov" (shift 0.45, back after), the take (475 px carry, held to the drop).
  8 of 8 pass. Typing taps were 8 units (lost at full size): now 40, in bursts, 10.5 a second rate.
- Acting list table now names each shot number (the preflight's "no acting rows for shots 3-9" was about the notes).
- Coach rough sheet sent (`rough.py sent`). Looked at full size: typing lift, the look on "Gov", the take.
- Not done: preflight re-run after these changes; the acting check of the whole film as a clip for Sam.
- Cost: process work, about 3 hours of checks (two actcheck runs of 10-30 min); not charged to the film's 14.9%.
- Branches listed at the start (log files only): not merged, named here: wizardly-fermi, optimistic-hopper,
  r16-floor-all/deny, trusting-babbage, festive-archimedes, lucid-archimedes, jolly-ramanujan, upbeat-dirac.

Cost line (recorded every handover; shown to Sam only on a problem): film so far 21.49% of a week (2026-12-04)
- finder reach: bob3d.py (the hair patch was the solid bob's mask, a kit hair tool the finder did not name for "stray
  patch on her hair"); grips.py (the two-hands limit was added there, a new home); still.py (the crop box size, a
  fault in the looking tool, not the film).
