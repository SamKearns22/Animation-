# Notes for DWP'd (Sam, 30 Nov)

## Where things stand (handover, chat 14 end, 4 Dec, Opus)
- **Next (chat 15, Sonnet): render animatic 4, check it, send it to Sam.** Sam's animatic 3 notes and the hair patch are
  built and seen full size (details: notes/archive/dwpd-notes.md, "Chat 14"). 1. Board: shots 1c and 1w are new
  (rule 11): draw the board's shot 1 again and send it with the animatic. 2. Render: `python3 source/dwpd.py final
  animations/drafts/dwpd-animatic.mp4 --small` (about 50 min fresh). 3. Full size first: her eyes on "disabled"
  (1.83-2.25 s, her close-up): he is far screen LEFT of that camera; if they look right, turn the glance to him
  (also shot 8's look on "Mr .Gov"). 4. Fresh critique (rule 89), pre-flight, send animations/dwpd-animatic.mp4.
- **For Sam's message:** 1: fixed, cuts to her close-up as she starts, back half way (on "and"). 2: fixed, both hands
  scrunch it. 3: fixed; no spoken "wait" in his take, so he sits up straight in the silent beat after "damaged", then
  leans in a little on "You have cookies?". Hair mark: gone.
- **Kept frames (Sam's Y, 4 Dec):** after animatic 4's render, pull the main line and run `python3 source/framestore.py
  save dwpd` (that render started before framestore existed); from then on renders save and fetch by themselves.
- **Kit tests:** solid_bob passed after bob3d._fill_gaps; the wider run (`kittests.py --touching bob3d.draw`) took
  over 15 min and was stopped unfinished: run it in the background during the render. Chat 14's app cost: none shown.
- **Over budget:** past 15% of a week (about 18% before chat 14); told Sam. **Open rule requests:** none.
- **Branches named (not merged):** claude/wizardly-fermi-27yl91, claude/optimistic-hopper-u0w6tg,
  claude/trusting-babbage-a1n892, claude/festive-archimedes-c2uemp, claude/lucid-archimedes-z91suc,
  claude/r16-floor-all, claude/r16-floor-deny (logs, settings trials); claude/tool-audit-chat4,
  claude/right-first-time-limit2-chat6 (other jobs in progress).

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
| 14 | Planning: the general audit (each body alone; start from the template) |  |
| 15 | Planning: the BENCHMARK, 8-10 things per place beside the references (rule 3) |  |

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
| 1 | 1 | wide two-shot: the whole desk, both seated (Sam, 4 Dec: the opening is wide, screen close-up 1s for line 2, her close-up 1c from "Alright", then wide again 1b) |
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
| 2 | screen | 1s: screen close-up (Sam, 4 Dec) | turned to her | tips in (3), hands pressed to its chest | "serious" |
| 2 | coach | 1s: off camera | - | - | - |
| 3a | coach | 1c: her close-up from "Alright", back to the wide 1b before the middle of the line (Sam, 4 Dec) | monitor; reciting | starts typing | "Alright" |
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

Cost line (recorded every handover; shown to Sam only on a problem): film so far 21.49% of a week (2026-12-04)

## Side job for another chat (Sam's Y, 4 Dec): cut the pre-flight noise
Done in chat 15: SHOT CAST prints one line per shot (preflight.cast_faults). Next, in its own chat, not the film's: group the
"drawn over X, passes through it on screen" lines (several body parts and frames of one pair become one line per shot
and pair; Patriots 5 printed 10 alike); then see what else repeats in notes/logs/patriots5-preflight-chat16.txt.
Leave the notes-paperwork rows (waivers) alone: they are rules, Sam's call.
