# Notes for DWP'd (Sam, 30 Nov)

## Where things stand (handover, chat 7, 3 Dec)
- **Rules that bite next:** 5 (physical: the note never passes through a hand or the desk), 74 (acting rows), 41.
- **Sam, 3 Dec ("Y y"):** 1 = my pick: the screen HALF STANDS and leans over the desk holding the note out in both
  hands; she stretches one arm out without looking and takes it by a corner. 2 = Y: his own close shots keep their
  approved size (SCALE_IN two-shot only). His words: "His arms and hands can always move inwards for some gestures in
  the close ups" (a standing permission: a close-up gesture that would leave the frame comes inwards instead).
- **Done chat 7:** "Chat 7" below (clock from all 13 takes, typing sound, her face, lashes, bob tip fix, screen 1.5x).
- **Next (chat 8, Build, Opus high):** the note move ("The note move: plan" below), then the coach's ACT_ROWS, the
  Jobcentre benchmark (rule 3), the set's critique pack, KEEP_CLEAR, HOOK place, SHOT_MARKS, brief ticks, pose looks
  (rule 41: typing, the note held out, the take and drop, arms drop, one more burst, slumped back), then offer
  the first animatic.
- **Needs Sam:** his opening text. **Open rule requests:** none.
- **Branches named (not merged), logs and settings trials only:** claude/wizardly-fermi-27yl91, claude/optimistic-hopper-u0w6tg,
  claude/trusting-babbage-a1n892, claude/festive-archimedes-c2uemp, claude/lucid-archimedes-z91suc, claude/jolly-ramanujan-2lcl2o,
  claude/upbeat-dirac-w16tn9, claude/r16-floor-all, claude/r16-floor-deny. **Checks:** FREEZE 34 to 35 was on the main line before chat 6.
- **Read:** the Build pack; "Chat 7", "Chat 5". **For Claude:** dwpd.coach_j, screen_rig, SCREEN_SCALE, dwp_screen.Rig.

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

## Exceptions
| check | who | why | looked at full size |
|---|---|---|---|
| stays in film | dwp_screen.py | arm_faults: the screen's own arm reach (Sam, question 2) | Sam's Y 3 Dec |
| THREE_QUARTER_OK | two | Sam's staging, 2 Dec (picture 03): side by side, both three-quarter towards each other | yes, chat 4 |
| not kit | dwpd_plan.py | this film's room plan in metres (its desk, chairs, cameras); no other film uses it |
| not kit | dwpd_set.py | this film's Jobcentre set drawing from that plan; the shared pieces it uses are already kit |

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

## The brief as a checklist
| # | from the brief (word for word) | done? |
|---|---|---|
| 1 | Title: DWP'd. | |
| 2 | Real event: the DWP website was taken down by an AI-driven cyberattack. | |
| 3 | Satire: the DWP website itself goes through the antagonistic disability benefit interview at a Jobcentre Plus. | |
| 4 | Location: Jobcentre Plus desk (Sam's photos references/dwpd/01-02: grey desk, perforated modesty panel, chrome leg, blue cantilever chairs on chrome tubes, monitor, glass divider, carpet tiles, strip lights). | built chat 4 (set in metres, 3D); board sent |
| 5 | On the right, the DWP work coach. On the left, the anthropomorphised DWP error screen. | chat 4: Sam's staging, board sent |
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

Cost line (recorded every handover; shown to Sam only on a problem): film so far 10.58% of a week (2026-12-03)
