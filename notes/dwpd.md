# Notes for DWP'd (Sam, 30 Nov)

## Where things stand (handover, chat 4, 2 Dec)
- **Done chat 4:** the set in metres (source/dwpd_plan.py: desk 1.6 x 0.8, turned 30 degrees; plan check clean) and
  drawn in 3D (source/dwpd_set.py: perforated panel, chrome leg, blue chairs, monitor, keyboard, frosted divider,
  carpet tiles, strip lights, blinds, Jobcentre Plus sign, Universal Credit poster, water cooler, bin); the film code
  (source/dwpd.py: draft clock, SHOTS, four cameras, picture); the coach seated typing (hands on the keyboard: her
  single's camera is ON her facing line with a long lens, or her hands float); the screen seated. Sam's staging note
  ("Chat 4" below): side by side, both three-quarter, desk between them. Shot board sent (review/dwpd/shot-board.jpg,
  recorded) with the full two-shot (review/dwpd/two-shot.jpg). WAITING: Sam's Y or N on the board.
- **Next (chat 5, Build, Opus high):** on Sam's Y: the screen's acting check (old item 3: tip in degrees against
  LEAN, turn towards her, arm change on the word, per acting-list row; kittest; run before the first animatic), then
  the moves on the draft clock (coach typing is in coach_j; the note across the desk, the drop into the bin at her
  right hand). Not done yet: the benchmark (rule 3) for the Jobcentre (the 8-10 things are in dwpd_set's MAP line),
  the critique pack for the set. On N: his note first.
- **Branches named (not merged):** claude/tool-audit-chat2 (that chat's own work); logs only: claude/wizardly-fermi-27yl91,
  claude/optimistic-hopper-u0w6tg, claude/trusting-babbage-a1n892, claude/festive-archimedes-c2uemp,
  claude/lucid-archimedes-z91suc, claude/jolly-ramanujan-2lcl2o, claude/upbeat-dirac-w16tn9; settings trials:
  claude/r16-floor-all, claude/r16-floor-deny. Nothing for this film.
- **Open rule requests:** none. **Needs Sam:** Y or N on the board; his recordings of lines 1-12; his opening text
  (never suggest one).
- **For Claude:** the people are placed from the plan by cam.project of the hips' floor point (k = pixels per metre
  x 0.00152); the coach is drawn at a snapped view, so any camera far off her facing line misplaces her hands on the
  3D keyboard. plan.py reads turned sizes "as it stands" (past 45 degrees x and z swap): the drawing reads DESK.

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

## Brief as a checklist
| # | from the brief (word for word) | done? |
|---|---|---|
| 1 | Title: DWP'd. | |
| 2 | Real event: the DWP website was taken down by an AI-driven cyberattack. | |
| 3 | Satire: the DWP website itself goes through the antagonistic disability benefit interview at a Jobcentre Plus. | |
| 4 | Location: Jobcentre Plus desk (Sam's photos references/dwpd/01-02: grey desk, perforated modesty panel, chrome leg, blue cantilever chairs on chrome tubes, monitor, glass divider, carpet tiles, strip lights). | |
| 5 | On the right, the DWP work coach. On the left, the anthropomorphised DWP error screen. | |
| 6 | WC: white woman in her mid-30s (Sam, 2 Dec; was middle-aged), jobsworth, bored and disengaged, rote through the script, barely acknowledging the person in front of her. | |
| 7 | DWP: sad, broken, pleading to be taken seriously. | |
| 8 | Screen: the precise page, large widescreen, thin black laptop-like bezel, satire-style human arms and legs; emotes only by moving back and forth (speaking) and arms and legs. | |
| 9 | Casual shirt and trousers along the arms and legs (Sam, 30 Nov). | |
| 10 | Talking rock strength 3; keeps "eye contact" with the person it speaks to (Sam, 30 Nov). | |
| 11 | Rocks towards the listener to speak, back between words (Sam: Y). | |
| 12 | Lines 1-12 word for word, as below; WC begins to type at line 3. | |
| 13 | DWP proffers a piece of paper; WC takes it with distaste, drops it into the waste paper bin by the side of the desk without looking at it. | |

## Script (line numbers used in code)
1 WC: So you describe yourself as disabled and you want to make a claim.
2 DWP: I'm the victim of a serious cyber attack.
3 WC: Alright, so I'm gonna ask you some questions about your capabilities, okay? (types) Can you access your home page?
4 DWP: Well, I can—
5 WC: Are you able to clear your cache?
6 DWP: That's not really the problem—
7 WC: Do you offer people the choice of accepting or denying cookies and are you able to reach across a table and grab a cookie if required?
8 DWP: I am very damaged.
9 WC: Okay, well based on what you've told me you aren't eligible for support Mr .Gov, alright?
10 DWP: (proffering a piece of paper) I have a note from my Cybersecurity Officer.
11 WC: (taking it with distaste) Alright, thank you. (drops it in the bin without looking)
12 WC: I've added it to your journal.

## Shots (Sam's Y, 30 Nov, plus shot 1b: LOCKED)
Camera across the desk end (as Sam's photo 1): screen on the left in the blue chair, coach on the right behind the
monitor, the bin on her far side. Singles front-on (rule 38), each looking just off the lens towards the other.
| shot | lines | camera |
|---|---|---|
| 1 | 1-2 | wide two-shot: the whole desk, both seated |
| 1b | 3 first part ("Alright ... okay?") | wide two-shot again, before the questions (Sam, 30 Nov); she starts typing |
| 2 | 3 second part ("Can you access your home page?") | coach single, typing |
| 3 | 4 | screen single |
| 4 | 5 | coach single |
| 5 | 6 | screen single |
| 6 | 7 | coach single (her longest line) |
| 7 | 8 | screen close-up (the sad beat) |
| 8 | 9 | coach single |
| 9 | 10-12 | wide two-shot: the note across the desk, into the bin, the last line |

## Estimate (rule 24; not shown to Sam): 15% of a week
| thing | KNOWN or NEW | stage | estimate |
|---|---|---|---|
| Screen character | NEW, built 30 Nov (2 hunts) | cast | done (dwp-screen) |
| Screen seated on the chair, legs bent | NEW | cast | 1 |
| Work coach | KNOWN: people kit (people.py) | cast | 1 |
| Typing, seated | KNOWN: sitting kit (sitting.py Desk) | moves | 0.5 |
| Jobcentre desk area | NEW set (places kit pieces) | sets | 2.5 |
| Note across the desk, take, drop in bin | NEW move | moves | 1.5 |
| Talking rock with eye contact | built (Rig lean/yaw) | moves | 0.5 |
| Board, animatic, one round, final | | | 6.5 |

Rehearsal clips sent: the talking-rock test, 30 Nov (review/dwp-screen/talk-test.mp4); the note-into-bin clip comes after the board.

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

## Sam's answers (30 Nov): Y to all
1 the coach looks at the screen once, on "Mr .Gov"; 2 "I am very damaged" quiet and sincere; 3 the page never changes;
4 the note is handwritten, lines too small to read; 5 shots as planned plus a two-shot before the questions (1b).
Sam: "Please ensure acting notes are nailed first time as previous couple of films you quickly forgot about them or
underdid them." So: every row below is a keyed beat in the film's code (ACT_ROWS for the coach, measured by
actcheck.py), and the screen, which actcheck cannot split into head and arms, gets its own measured check (BUILD IT:
each row's tip in degrees, turn towards her, and arm change, against a floor from the sheet's strengths), run before
the first animatic. Compare every shot with this list line by line before sending; underdone = fault.

## The acting list (rule 74; sent 30 Nov, Sam's Y)
| line | who | shot and why | face | body | lands on |
|---|---|---|---|---|---|
| 1 | coach | two-shot: sets the room | looks at her monitor, never the screen; flat, bored | one hand on the mouse | "claim" |
| 1 | screen | two-shot | (no face) turned to her | still, hands in lap | - |
| 2 | screen | two-shot | turned to her | tips in (3), hands pressed to its chest | "serious" |
| 2 | coach | two-shot | monitor, does not look up | no reaction | - |
| 3a | coach | two-shot 1b: before the questions | monitor; reciting | starts typing | "Alright" |
| 3a | screen | two-shot 1b | turned to her | leans forward, hopeful | "questions" |
| 3b | coach | single | monitor; bored list | typing | "home page" |
| 4 | screen | single | turned to her | tips in, one hand up to explain; cut off | "Well" |
| 5 | coach | single | monitor; talks over it | typing | "cache" |
| 5 | screen | (off) | hand frozen mid-air (seen at the cut back) | - | - |
| 6 | screen | single | turned to her | small shrug, palms out | "problem" |
| 7 | coach | single | monitor; same pace all through | typing, no mime | "cookie" |
| 7 | screen | (two-shot at 9 shows it) | sags back in the chair over the line | - | - |
| 8 | screen | close-up: the sad beat | turned to her | leans right in (6), both hands open, pleading; quiet and sincere | "very" |
| 9 | coach | single | ONE look at the screen on "Mr .Gov", then back to the monitor | typing | "Gov" |
| 10 | screen | two-shot | turned to her | holds the note out across the desk, both hands, tips in | "note" |
| 11 | coach | two-shot | monitor, never looks at the note | takes it by one corner, finger and thumb; drops it in the bin | "thank you" |
| 11 | screen | two-shot | - | arms drop | the drop |
| 12 | coach | two-shot | monitor; flat | one more burst of typing | "journal" |
| 12 | screen | two-shot | - | still, slumped back | - |

Cost line (recorded every handover; shown to Sam only on a problem): film so far 4.42% of a week (2026-12-02)
