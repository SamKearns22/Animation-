# Notes for DWP'd (Sam, 30 Nov)

## Where things stand (handover, chat 13 end, 4 Dec, Opus)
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
  chat 8 (notes/huang.md, notes/disgraced.md); 23 passed. `--touching views_d.person` picks no test (filter finds none:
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

## Exceptions
| check | who | why | looked at full size |
|---|---|---|---|
| stays in film | dwp_screen.py | arm_faults: the screen's own arm reach (Sam, question 2) | Sam's Y 3 Dec |
| THREE_QUARTER_OK | two | Sam's staging, 2 Dec (picture 03): side by side, both three-quarter towards each other | yes, chat 4 |
| not kit | dwpd_plan.py | this film's room plan in metres (its desk, chairs, cameras); no other film uses it |
| not kit | dwpd_set.py | this film's Jobcentre set drawing from that plan; the shared pieces it uses are already kit |
| not kit | dwpd_note.py | the note's own path for this film (desk, his hands, her pinch, the bin): one prop's moves, not a shared tool |

## The brief as a checklist
| # | from the brief (word for word) | done? |
|---|---|---|
| 1 | Title: DWP'd. | title in the film |
| 2 | Real event: the DWP website was taken down by an AI-driven cyberattack. | script beat, locked |
| 3 | Satire: the DWP website itself goes through the antagonistic disability benefit interview at a Jobcentre Plus. | script, locked |
| 4 | Location: Jobcentre Plus desk (Sam's photos references/dwpd/01-02: grey desk, perforated modesty panel, chrome leg, blue cantilever chairs on chrome tubes, monitor, glass divider, carpet tiles, strip lights). | built chat 4 (set in metres, 3D); board sent |
| 5 | On the right, the DWP work coach. On the left, the anthropomorphised DWP error screen. | chat 4: Sam's staging, board sent |
| 6 | WC: white woman in her mid-30s (Sam, 2 Dec; was middle-aged), jobsworth, bored and disengaged, rote through the script, barely acknowledging the person in front of her. | bored, flat face, mid-30s: phone-size stills 3 Dec |
| 7 | DWP: sad, broken, pleading to be taken seriously. | close-up 32.5 s leans in, hands open: phone-size still 3 Dec |
| 8 | Screen: the precise page, large widescreen, thin black laptop-like bezel, satire-style human arms and legs; emotes only by moving back and forth (speaking) and arms and legs. | frames 47-51 s full size 3 Dec: page, thin bezel, arms, legs |
| 9 | Casual shirt and trousers along the arms and legs (Sam, 30 Nov). | sleeves and trousers seen full size 3 Dec |
| 10 | Talking rock strength 3; keeps "eye contact" with the person it speaks to (Sam, 30 Nov). | screen faces her in every still; strength seen in stills only, not in motion |
| 11 | Rocks towards the listener to speak, back between words (Sam: Y). | leans in at lines in stills; the back-and-forth is in dwp-screen talk-test, not re-watched in this film |
| 12 | Lines 1-12 word for word, as below; WC begins to type at line 3. | lines 1-12 word for word (screencheck 13 of 13) |
| 13 | DWP proffers a piece of paper; WC takes it with distaste, drops it into the waste paper bin by the side of the desk without looking at it. | chat 11: bin on her left, drop seen at full size |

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
| 1 | coach | 1: two-shot: sets the room | looks at her monitor, never the screen; flat, bored | one hand on the mouse | "claim" |
| 1 | screen | 1: two-shot | (no face) turned to her | still, hands in lap | - |
| 2 | screen | 1: two-shot | turned to her | tips in (3), hands pressed to its chest | "serious" |
| 2 | coach | 1: two-shot | monitor, does not look up | no reaction | - |
| 3a | coach | 1b: two-shot, before the questions | monitor; reciting | starts typing | "Alright" |
| 3a | screen | 1b: two-shot | turned to her | leans forward, hopeful | "questions" |
| 3b | coach | 2: single | monitor; bored list | typing | "home page" |
| 4 | screen | 3: single | turned to her | tips in, one hand up to explain; cut off | "Well" |
| 5 | coach | 4: single | monitor; talks over it | typing | "cache" |
| 5 | screen | 5: off camera, seen at the cut back | hand frozen mid-air (seen at the cut back) | - | - |
| 6 | screen | 5: single | turned to her | small shrug, palms out | "problem" |
| 7 | coach | 6: single | monitor; same pace all through | typing, no mime | "cookie" |
| 7 | screen | 6: off camera, the two-shot at 9 shows it | sags back in the chair over the line | - | - |
| 8 | screen | 7: close-up: the sad beat | turned to her | leans right in (6), both hands open, pleading; quiet and sincere; on "You have cookies?" looks right up (tips well back), arms sinking a bit (Sam, 3 Dec) | "very", "cookies" |
| 9 | coach | 8: single | ONE look at the screen on "Mr .Gov", then back to the monitor | typing | "Gov" |
| 10 | screen | 9: two-shot | turned to her | holds the note out across the desk, both hands, tips in | "note" |
| 11 | coach | 9: two-shot | monitor while she takes it; then looks him dead in the screen (Sam, 3 Dec) | takes it firmly, sits fully back, crumples it, chucks it hard in the bin without looking | "thank you" |
| 11 | screen | 9: two-shot | - | arms drop | the drop |
| 12 | coach | 9: two-shot | a pause staring hard at him, then the line still staring (Sam, 3 Dec) | still; types only after the line | "journal" |
| 12 | screen | 9: two-shot | - | still, slumped back | - |

- Chat 11 (3 Dec): looked at 47.0-50.6 s full size. Pinch/swing read; the DROP is weak (sheet vanishes behind desk edge, bin only seen below it). Moving the bin right/back put it behind her legs (worse, reverted). Real fix = bin on her left (toward camera) + left hand: not started.
- Chat 11: DONE the drop fix: bin now at coach_pt(0.1,-0.5) (her left, toward camera), HAND='L'. Frames 48.6-51.0 checked at full size: reach, drop falls into the bin in view; looks clean. Next: screencheck, critique pack, pre-flight, offer animatic.
- Chat 11 end: screencheck 13 of 13; kit tests on limbs.install: 27, only huw_closed_mouth_level and disgraced_animatic3_beats red (both old, other films, not marked yet: `kitmarks.py mark`). Pre-flight REFUSES, still to do (next chat, Sonnet): tick the 11 blank brief rows; SHOT_MARKS {shot:[who]}; KEEP_CLEAR (captions only; Sam said no Hook Text, so ask the checker to accept that: it still demands HOOK); phone-size look at each body move (`posecheck.py look FILM T` then `seen`), about 20 moves; HEAD LIFE for the screen (rule 74); a rough sheet of the coach (`rough.py sheet`, send, `sent`). Then offer the animatic.

## Record (pre-flight reads these lines here; never archive them)
- Pose looked at: screen, close-up | 32.50 s | phone size, 03 Dec: leans right in, both hands open, reads as pleading
- Pose looked at: screen, single | 17.40 s | phone size, 03 Dec: tips in with one hand up; the shrug with palms out reads at 21.5
- Pose looked at: coach, single | 15.20 s | phone size, 03 Dec: hands on the keys, mouth moving, reads as typing and bored
- Pose looked at: screen, two-shot 1b | 9.00 s | phone size, 03 Dec: leans forward, one hand lifted, reads as hopeful
- Pose looked at: coach, two-shot 1b | 9.00 s | phone size, 03 Dec: hands on the keys, reads as typing
- Pose looked at: screen, two-shot | 44.50 s | phone size, 03 Dec: tips in with hands pressed, holds the note out, arms drop, slumped: each reads at phone size
- Pose looked at: coach, two-shot | 49.00 s | phone size, 03 Dec: her hand takes the note and it drops into the bin in view; typing and the still hands read at phone size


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
