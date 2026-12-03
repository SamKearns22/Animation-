# DWP'd: finished notes (moved from notes/dwpd.md)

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

