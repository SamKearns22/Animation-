# Notes for DWP'd (Sam, 30 Nov)

## Where things stand (handover, chat 8, 3 Dec)
- **Rules that bite next:** 5 (physical: the note never passes through a hand or the desk), 74 (acting rows), 41.
- **Sam's two notes (3 Dec, chat 8): both fixed, both now caught by checks:** see "Chat 8" below. Before and after
  pictures sent to Sam in chat 8.
- **Done chat 8:** the screen's half-rise (rig), the note on the desk from the start, picked up by his far hand as he
  rises, held out in both hands over the desk ("Chat 8" below). screencheck 13 of 13; `dwpd.py looks` clean.
- **Next (chat 9, Build, Opus high):** first Sam's framing note, then the shared-code tests, then her half of the
  note, then the rest of the list: all in "Chat 9: first jobs" below.
- **Needs Sam:** his opening text. **Open rule requests:** none.
- **Branches named (not merged), logs and settings trials only:** claude/wizardly-fermi-27yl91, claude/optimistic-hopper-u0w6tg,
  claude/trusting-babbage-a1n892, claude/festive-archimedes-c2uemp, claude/lucid-archimedes-z91suc, claude/jolly-ramanujan-2lcl2o,
  claude/upbeat-dirac-w16tn9, claude/r16-floor-all, claude/r16-floor-deny. **Checks:** FREEZE 34 to 35 was on the main line before chat 6.
- **Read:** the Build pack; "Chat 8", "The note move: plan", "Chat 7". **For Claude:** dwpd_note.py (state,
  held_quad, set_pick), dwpd.screen_state (rise, twist), dwp_screen.Rig (rise, twist, between, _rl, _rl_inv), ik, PICK.

## Chat 9 (3 Dec): Sam's framing note, the paper-look gate
- Framing (Sam, 3 Dec): two-shot camera kept at Sam's angle, moved in the picture (dwpd_plan.TWO shift 105 right,
  180 down; cam_of reads 'shift'). Measured over every two-shot frame: his widest arm 85 dots from the left (seated 99),
  her chair 111 from the right, her hair at x 898 (buttons at 900). Closer (4%) pushed her hair into the buttons; an
  orbit spoilt Sam's view. The desk's middle lands at about x 637, not 540: he is 1.5x her size, so the desk at 540
  would cut his arm off the left edge. Tell Sam (not yet sent). Front floor 690 -> about 530 dots.
- Sign moved left and up above her head (PL.SIGN x 0.75-2.35, y 2.15-2.6), north windows end at 0.55 (were 1.0);
  readable at phone size. Screen single: the window now ends a little earlier behind the glass divider.
- dwpd.framing_faults + look_checks (built; not yet proved on the old framing: Sam stopped the run to ask why every
  note gets a check). Sam, 3 Dec: "Yes, do one for now. And we will have a look at the what Sam sees rule later":
  for now a new check only for a fault that can come back in other shots or films; a one-off note is fixed and
  written in the notes. Rule text not changed yet (he will look at it later). The framing check stays (built).
- Paper look gate built (Sam's S7 extension): humancheck.paper_faults refuses a still for Sam with no paper look
  (names with diagram/chart/plain-ok pass); kittest paper_look_on_pictures_for_sam passes.
- Shared-code kit tests (limbs.install): only huw_closed_mouth_level and disgraced_animatic3_beats red, both red before
  chat 8 (notes/huang.md, notes/disgraced.md); 23 passed. `--touching views_d.person` picks no test (filter finds none:
  name the right code piece next chat). On the new framing: screencheck 13 of 13, `dwpd.py looks` clean.
- Branch named, not merged: claude/gracious-noether-h0n34l (the Huang chat, live).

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
