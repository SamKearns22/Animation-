# Disgraced (short satire film) — notes
Kind: film. Challenge (Sam, 29 Nov): make as much as possible on Sonnet; Opus only where Sonnet truly cannot, named first. Brief from Sam, 29 Nov (chat 1). Hook Text: not given yet (Sam provides it; never suggest one).

## Brief checklist (Sam's words, every detail)
- [ ] Title: Disgraced. Satire: Channel 4 documentary on disgraced broadcaster Huw Edwards (convicted); he won't say the word "paedophile", keeps steering to his legacy as a broadcaster.
- [ ] Set: Huw Edwards' living room, upper-middle-class, nice.
- [ ] Channel 4 journalist (he) LEFT, in an armchair; Huw RIGHT, in an equally nice chair.
- [ ] Shot 1: two-shot, both of them. Journalist: "Would you describe yourself as a paedophile?"
- [ ] Shot 2: cut to Huw. "Yes, I am a broadcaster."
- [ ] Shot 3: cut to journalist. "That's not what I asked you." (Sam's correction: "what", not "why")
- [ ] Shot 4: cut to Huw. "Oh, I'm sorry, could you repeat that?"
- [x] (Sam 29 Nov: camera = journalist alone) Journalist: "I asked you whether you consider yourself a paedophile." (Plan: decide which camera; ask Sam if unclear)
- [ ] Huw appears to consider. "I would describe my legacy in the media as successful and accomplished."
- [ ] Return to the opening two-shot. Exasperated journalist, hands shaping the words: "Okay, Huw, say it with me. I," Huw: "I." / "Am." "Am." / "A." "A." / "Paedophile." Huw: "Broadcaster."
- [ ] Small silence. Huw: "Really, really good broadcaster."
- [ ] Sam records every voice. Voices only, no sound effects.

## Plan (Sonnet, chat 2, 29 Nov)
**Staging (one room, one set, three cameras; cameras are Sam's locked shots).** Huw's living room: warm panelled wall, bookshelves with framed awards, a lamp, a window, a rug. Journalist's armchair LEFT and Huw's equal armchair RIGHT, angled a little towards each other, seen from the side so each sits in three-quarter view (a view flat drawings carry well; rule "views the drawing can carry").
Cameras: A = opening two-shot (wide, both seated, used again at the end); B = Huw single (medium, facing left); C = journalist single (medium, facing right). Shots: 1 A "Would you describe yourself..." | 2 B "Yes, I am a broadcaster." | 3 C "That's not what I asked you." | 4 B "Oh, I'm sorry, could you repeat that?" | 5 C "I asked you whether you consider yourself a paedophile." (pick: camera C, his own line; Sam to confirm) | 6 B "I would describe my legacy..." (the considering look) | 7 A "Okay, Huw, say it with me..." through "Broadcaster." | 8 B or A: the silence and "Really, really good broadcaster." (pick: B, close on Huw; Sam to confirm). Lengths come from Sam's recordings.
**Sonnet challenge:** everything stays on Sonnet. No part needs Opus yet. Honest risk (Statement Two): drawing people sitting in armchairs with talking hands is new for the project (the learn-first item for armchairs). If a drawn pose fails the fresh-eye critique twice, hand to Opus naming that pose, never work around it.
**Kit found (KNOWN):** `sitting.py` armchair seat and seated poses; `views.py` seated lower body; `places.py` / `prepper_set.py` living-room pieces (sofa, armchair, window); `people.py` people from a description; `moves` and `words.py` (word times from Sam's takes; mouth shapes from them).

## Estimate (% of a week; cap 15%; nearest measured past cost named; no padding)
| thing | KNOWN or NEW | stage | est % | measured from |
|---|---|---|---|---|
| Two seated people (armchair poses, faces, clothes) | people KNOWN kit; their heads NEW | cast | 3.0 | unmeasured; nearest: Islamocommunism cast 6.98 (a bigger cast) |
| Journalist's hands shaping "I / Am / A" and Huw's mimic | NEW | cast | in cast | unmeasured |
| Living room painted for 3 cameras | places kit KNOWN; this room NEW | sets | 3.2 | Islamocommunism sets 3.19 |
| Shot board | KNOWN | board | 2.0 | Islamocommunism board 2.03 |
| Moves + animatic | KNOWN kit (sitting, gesture, idle, words) | animatic1 | 2.0 | unmeasured |
| One notes round | KNOWN | round | 3.5 | Islamocommunism notes 4.21 |
| Final render and send | KNOWN | final | 1.0 | unmeasured |
Total 14.7%. Mostly unmeasured, so an honest guess. Quality is not cut to fit; if it runs over I say so first.

## Questions for Sam (one message; sent chat 2)
Open until answered. Hook Text: Sam provides it (not asked for any wording).

## Where things stand
- **Rules that bite next:** 74 (acting list ticked before the animatic), 30 (repeat notes: lips), 43 (looks), 24 (costs).
- **Done:** Plan (14.7%), Sam's answers, Huw face (pick B), cast, living room, two-shot turned to camera, acting list, performance layer `source/disgraced.py` on STAND-IN times; critique hunts 1-2 (chat 3); chat 4: Sam's notes 1 (closed lips) and 2 (eyes) fixed in the shared kit with their checks; both men on the sitting kit's body (knees); hands on the chair arms; shaping hands two-handed; the last quick look sent (quick looks then retired).
- **Spent against the estimate:** chats 2-3 about 1.4% of the week; chat 4 see the cost line; estimate 14.7%.
- **Next (Sonnet, medium):** on Sam's takes: retime LINES from them (words.py), then the animatic (finish.py with Sam's opening words and the sign-off). Before it: `python3 -c "import disgraced; print(disgraced.audits())"` from source/ (eyelines, the room, turned closed mouths, hands on the arms; about 15 min) must print []; then the pre-flight paperwork listed in Chat 4.
- **Needs Sam:** his voice recordings; the on-screen opening words (his, never suggested); Y/N on the every-frame watch.
- **Read:** job-packs Build + Checks and animatic; satire.md Before every render.
- **Open rule requests:** rule on finding photos of real people myself (Sam's yes pending, notes/learn/photos/).
- **For Claude:** `python3 source/disgraced.py frame OUT.jpg T` / `clip OUT.mp4 T0 T1` / `stills DIR`; `audits()` (rule 43 eyelines every 0.25 s with LOOK_AWAY for line 6's thinking glance; `mouth_faults()` turned mouths); people story/disgraced-people.txt; room story/disgraced-places.txt; face pick references/faces/huw-edwards/pick (B). Red shared kit tests from other films are not this film's.

## Kit found at the start
(kitfilm begin, 29 Nov: the catalogue's best rows per brief line; the face tool per real person filed under references/faces; a row is KNOWN only once a person checks it)
- "Title: Disgraced. Satire: Channel 4 documentary on disgraced broadcast": White House north front, flat painting for one locked camera (Islamocommunism):  [`source/islamocommunism_set.py` (`paint(t)`; `SHIFT`; `HOOK`]; Word times from Sam's takes (speech-to-text; Open Wounds chat 29, 26 Nov, Sam's  [`source/words.py` (`times`, `text`, `track`, `at_word`); in ]
- "Set: Huw Edwards' living room, upper-middle-class, nice.": Places from a description (the places kit; ranking item 5, 14 Nov; APPROVED FOR  [`source/places.py` (`parse`, `load`, `install`, `set_boxes`,]; London house: living room (green carpet, panelled walls, sofa, TV, drinks cabine [`source/prepper_set.py` (plan: `prepper_plan.py`)]
- "Channel 4 journalist (he) LEFT, in an armchair; Huw RIGHT, in an equa": Curved-back wooden armchair (3D, any angle), blue spotlight pool and shadow [`source/newsdesk_props.py` (`round_chair`, `pool`, `shadow`)]; Israeli TV news studio (invented channel): round floor graphic, huge curved ring [`source/newsdesk_set.py`]
- "Shot 1: two-shot, both of them. Journalist: "Would you describe yourse": A round reads a page, not a film (ranking item 6): one page per film (every film [`python3 source/page.py FILM show "note words"`; `page.py FI]
- "Shot 2: cut to Huw. "Yes, I am a broadcaster."": nothing in the kit fits: NEW (or a plain moment, nothing to build)
- "Shot 3: cut to journalist. "That's not what I asked you." (Sam's corre": People from a description (the people kit; ranking item 4, 14 Nov; APPROVED FOR  [`source/people.py` (`parse`, `load`, `crowds`, `crowd_person]; The proposal route (Sam, 15 Nov): any change to rules, tools, checks, kits or ho [`source/propose.py` (`new`, `pack`, `judge`, `record`, `show]
- "Shot 4: cut to Huw. "Oh, I'm sorry, could you repeat that?"": nothing in the kit fits: NEW (or a plain moment, nothing to build)
- "Journalist: "I asked you whether you consider yourself a paedophile." ": London house: living room (green carpet, panelled walls, sofa, TV, drinks cabine [`source/prepper_set.py` (plan: `prepper_plan.py`)]; The proposal route (Sam, 15 Nov): any change to rules, tools, checks, kits or ho [`source/propose.py` (`new`, `pack`, `judge`, `record`, `show]
- "Huw appears to consider. "I would describe my legacy in the media as ": Anime Cortana as a flat hologram (see-through blue, scan lines, slight glow: Sam [`source/halo_cast.py` (`cortana`, `hologram`; poses appear, ]
- "Return to the opening two-shot. Exasperated journalist, hands shaping ": Humpback whale (one model in metres, drawn flat in house style from ANY view and [`source/whale.py` (`draw(cam, pose, pattern, t, flap, beat, ]; Seated lower body as one shape (R7, 25 Nov; Sam's "No bum/circular knees"): the  [`source/views.py` (`seated_lower`, `seated_knee_over`, `r7_o]
- "Small silence. Huw: "Really, really good broadcaster."": nothing in the kit fits: NEW (or a plain moment, nothing to build)
- "Sam records every voice. Voices only, no sound effects.": The proposal route (Sam, 15 Nov): any change to rules, tools, checks, kits or ho [`source/propose.py` (`new`, `pack`, `judge`, `record`, `show]; Word times from Sam's takes (speech-to-text; Open Wounds chat 29, 26 Nov, Sam's  [`source/words.py` (`times`, `text`, `track`, `at_word`); in ]


## Handover extras (chat 2)
Open rule requests: none.
Branches named, not merged (they hold only log files or other films' work, nothing for this film): claude/trusting-babbage-a1n892, claude/festive-archimedes-c2uemp, claude/lucid-archimedes-z91suc, claude/jolly-ramanujan-2lcl2o, claude/upbeat-dirac-w16tn9, claude/gta-v5-sound-draft, claude/gta-chat46-build, claude/dreamy-fermi-vkhutz, claude/instructions-cleanup-ch2, claude/cool-mccarthy-iu3mp2, claude/vigilant-mendel-jstxim, claude/r16-floor-all, claude/r16-floor-deny.


## Sam's answers (29 Nov, chat 2)
Override (Sam's word, 29 Nov): skip waiting for the film-start kit tests and the handover check, this ask only; skipped: wait for kit tests (one failure: turned_heads_for_anyone, to look at later), handover.py end. Logged here.
1 Y: line "I asked you whether..." on the journalist alone. 2 "Both": "Really, really good broadcaster" on Huw alone, then the opening two-shot. 3 Y: awards/legacy room dressing; Sam wants the list of what the room holds. 4 The film is about Huw Edwards: Huw is a REAL person's likeness (face tool; front photos filed under references/faces/). 5 Y: smugly sincere on "Yes, I am a broadcaster."
Room list: panelled wall; two matching armchairs; bookshelves; framed awards and a golden microphone trophy; a framed photo of him at a news desk; a clock; a lamp; a window with curtains; a rug; a side table with tea things; a small Channel 4 camera and boom mic at the edge only if the two-shot has room (ask).

## Huw Edwards face (chat 2): one front photo filed (Sky News, references/faces/huw-edwards/02-front-sky.jpg); Wikimedia and BBC refused (one failed try each, stopped). facepick: hair piece swept (short, combed back, grey), no beard, no glasses; best likeness 77% after 12 rounds, line-up NOT first: one photo is too few. Need 2+ more front/three-quarter photos from Sam (or a site permission). Sheet: references/faces/huw-edwards/facepick-sheet.jpg.

Huw Edwards face, update (chat 2): 5 photos filed (Sky, BBC x2, Guardian, Wikimedia thumbnail; found and downloaded by me after Sam's note: notes/learn/photos/). facepick: swept grey hair, no beard/glasses, best likeness 78%, line-up still NOT first: the head needs tuning in the cast stage (jaw wide, lips, long chin).

## Cast (chat 2, 29 Nov): Huw (face pick B, 87%, first of 15 in the line-up; navy jacket over white open shirt) and the journalist (invented, dark hair, clean-shaven, grey jacket, pale blue shirt), people file story/disgraced-people.txt. Sheet: notes/disgraced-cast-seated.jpg (both in armchairs, 5 views). Fixed on my own look: the armchair pose's head tipped back from the side (new shared pose 'armchair, head level', kittest armchair_head_level, example notes/learn/seated/); the journalist's stubble read as a beard, so none. Open: the fresh-eye critique of the two drawn alone (rule 89) not run yet; kit's wrist check says hands +19 units above the armrest (also on the old pose; the hands-rest check passes); six shared kit tests red from the film-start run (early_move_size, head_moves_not_comic, movers_never_meet_head_on, side_by_side_out_of_reach, turned_heads_for_anyone, window_seen_through): not this film's.

## Room built (chat 2, 29 Nov): story/disgraced-places.txt (places kit; views two, huw, jour) + source/disgraced.py (`stills OUT_DIR`). Room holds: sage walls, cream panelled dado with oak rail, big window with gold curtains (behind the journalist), bookcase (2 bays) with four framed award certificates (behind Huw), a side table with two tea cups, a rug (two-shot only), two matching red armchairs. Not built (no kit piece, on purpose): a lamp, a clock, a golden microphone trophy, a framed photo of him at a news desk (the kit's portrait piece draws a wigged man; blank certificate frames used instead). Sheet: notes/disgraced-room-stills.jpg. Medium shots chosen at 1.7 m (waist-up). Next: acting-list questions to Sam (rule 74), voices for timing, then moves (mouths, hands shaping I/Am/A), animatic offer.

## Sam's answers (29 Nov, later): "Yes on all" to the four acting picks. Two-shot changed: both seated turned 65 degrees towards the camera like the singles (documentary style), not side-on (source/disgraced.py SHOT_VIEWS). Water glasses (not tea) on the side table, now sitting on it.

## Acting list (rule 74; sent to Sam 29 Nov; "Acting notes sent to Sam: 29 Nov")
| line | who | shot and why | face | body | lands on |
|---|---|---|---|---|---|
| 1 "Would you describe yourself as a paedophile?" | journalist | two-shot: sets the room and the two men | steady, alert, professional, eyes on Huw (not tired: Sam 29 Nov) | still, hands on armrests, a small lean towards Huw | "paedophile" |
| 1 (silent) | Huw | two-shot | pleasant, composed, a hint of a smile | still, relaxed, chin up | |
| 2 "Yes, I am a broadcaster." | Huw | single: the evasion is the joke | smugly sincere, eyes straight at the journalist | chin up, slow nod on "broadcaster" | "broadcaster" |
| 3 "That's not what I asked you." | journalist | single: the reaction | calm, patient, one brow up (not tired) | small head shake | "not" |
| 4 "Oh, I'm sorry, could you repeat that?" | Huw | single | stalling act, innocent eyes, a small blink | head tilts, a hand lifts off the armrest and back | "repeat" |
| 5 "I asked you whether you consider yourself a paedophile." | journalist | single (Sam's pick) | firm, slower, more weight | leans in | "paedophile" |
| 6 "I would describe my legacy... successful and accomplished." | Huw | single: the considering look | eyes drift up and to the side as if thinking, then settle, proud | chin lifts a little | "successful", "accomplished" |
| 7 "Okay, Huw, say it with me. I," | journalist | two-shot (return) | first real exasperation, tiredness starts here (Sam: tired only in the last part) | both hands up shaping each word, one beat per word | "I" |
| 7 "I." / "Am." / "A." | Huw | two-shot | eager, obedient, then blank | copies with a small nod per word | each word |
| 7 "Paedophile." / "Broadcaster." | journalist then Huw | two-shot | journalist: pleading; Huw: calm | journalist's hands drop; Huw's chin up | "Broadcaster" |
| 8 silence ~2 s | both | Huw single then two-shot (Sam: both) | journalist: defeated; Huw: looks at him, quietly proud | journalist slumps a little | |
| 8 "Really, really good broadcaster." | Huw | single | quietly proud | one slow nod | "good" |

Sam (29 Nov): journalist NOT tired in shots 1-6 (alert, professional, firm); tiredness only in the last part (shots 7-8). Acting list rows changed to match.

Override (Sam, 29 Nov, chat 2 end): handover check's 41-minute shared kit-test run skipped for this ask; skipped: handover.py end (kit tests). Red shared tests from the start run stay listed in notes.

## Chat 3 (29 Nov, Sonnet): critique of the two people, stuck points
- Looked at stills and moving frames; critique run twice (rule 89: hunt 1 then hunt 2, no third). Fixed: shaping hands spread wider (journalist now reaches toward Huw), slump after "Broadcaster" deeper (lean -10, head drops). `picture(t)` added to source/disgraced.py so critique.py can draw frames. Mouth faults were false alarms (Huw's narrowest sound; closed M on "Am").
- STUCK, still faulted after hunt 2 (not fixed; the sheet goes to Sam, no third hunt): (1) shaping still reads one-armed from the two-shot side-on angle: needs a both-hands-forward pose tested at the turned angle; (2) slump barely differs from upright at phone size: needs a bigger body change (shoulders, chin down); (3) hands on armrests read as balls outside the arm (kit wrist check +19 units): chair-arm contact fix; (4) legs read as round knee blobs: thigh drawing in the sitting kit; (5) Huw's face "too timid" vs photo: Sam's pick B stays, his call.
- Hit the 5-hour usage limit mid-hunt-2 (resets 10pm UTC); no animatic offered yet.

Cost line (recorded every handover; shown to Sam only on a problem): film so far 1.36% of a week (2026-11-29)

- Chat 3, after Sam said to carry on: slump made bigger (lean -18, head drop 26, tilt 12): reads at phone size now. Tried the hand drop 22 -> 42 on the armrest: no visible change, left at 22. Still open: one-armed shaping at the side-on angle, knee blobs, Huw's face. Stopped at 35 steps on the hands note (the step counter).

## Next chat (Opus, high), from Sam 29 Nov
- **Stage:** analyse and improve the visuals and the acting; implement the notes below. Branch to start from: claude/disgraced-chat3 (newest work; also pushed to the main line).
- **Sam's new notes:** (1) Sam dislikes the static lips on three-quarter-view figures: they look long and weird; same fault as May in Open Wounds. Why did no check see it? Fix the seeing (rule 30: a repeat note), then the drawing, for both people, in the shared kit. (2) Huw must actually look at the person he is talking with (his eyes now drift; the journalist too, check both).
- **Still open from the critique (hunts 1 and 2 used):** one-armed shaping hands at the side-on angle, knee blobs on the legs, hands on chair arms read as balls, Huw's face too timid against the photo (Sam's pick B: his call). Slump now reads (lean -18).
- **Animatic:** silent quick look sent (since deleted: quick looks retired, see Chat 4), stand-in timing. Waiting on Sam: his voice takes, the on-screen opening words (his, never suggested), and Y/N on the every-frame watch.
- **Rule change today:** Sam removed that line from the permanent rules; do not write it in notes any more. The approved-shots rule itself stays.
- **Handover end** refuses: 147 faults, from other films (Terfwarts, Traitors: move-to-shared lines), not this film's.

## Chat 4 (29 Nov, Opus high): Sam's notes 1 and 2, the critique's open faults
Sam mid-chat (29 Nov): "it's specifically the mouths when they're closed that I don't like ... The lips just seem a bit long ... When they're talking ... that looks fine, and you don't need to change that." Then, on the knees: "The sitting issue shouldn't be there -- that's why we have the sitting kit."

| note | what Sam saw | why no check saw it | fixed | prevention |
|---|---|---|---|---|
| 1 (repeat: May, Open Wounds) | closed lips on three-quarter faces "a bit long ... doesn't look right" (his phone stills: both men, 0:05 and 0:13) | the only mouth check (rule 13) asks whether a mouth is there, never its length on a turned face; the turned head carried the FRONT's measured lip width round flat (Huw's closed lips 46% across his face, the far corner 3% from the far cheek); and sp['mood'] is read by no head kit, so the closed lips never changed | turnhead `mouth_frame`/`Arch`: closed lips set back round the teeth's arch (far corner tucks in) and no wider than `TURN_MW` 0.20 of the face height on a turned face (0.27, 0.23, 0.20 tried side by side on both; the front keeps the measured width). Talking shapes unchanged (Sam). people_turned `_rest` passes the film's smile through; Huw's closed-lip smirk on his smug beats | `turnhead.mouth_seen_faults` (from the picture: over 36% of the face, or the far corner within 12% of the far cheek); film `mouth_faults()`; kittest `turned_mouth_not_long` |
| 2 | "make sure that Huw is actually looking at the person he's interacting with" | this film never logged its eyelines (rule 43 never ran); the look check took a turned face's side only, never its pupils; the eye recorder never saw a house head's eyes (white (250,250,247), it asked for 248 exactly) | the turned head reads look in the face's own frame: Huw's -0.6 put his pupils away from the journalist (+0.11, towards the lens); both now 0.3 (pupils -0.23 Huw, +0.23 journalist: at each other); line 6's thinking glance up and away (-1.6: -3.5 rolled the eyes up), turned house eyes now take a film's gaze height | views_c `_is_white`; filmkit `PUPILS_AWAY`; disgraced `_eyeline`, `AIM`, `LOOK_AWAY`, `audits()`; kittest `turned_eyes_on_target` |
| knees (critique; Sam via parent) | round knee lumps, spikes at the hips | the sitting kit's body (Sam's default for new poses since 26 Nov) was switched on film by film (people.SEAT_BODY); nothing put a new film on it | people.load: every new film's named people on the body tool (`BEFORE_BODY` keeps older films as they are) | kittest `new_film_on_sitting_body` |
| hands (critique; Sam via parent) | hands "read as pink balls beside the armrest" | armrest_faults measures the hand's height only, never where along the arm: over the very front end it hangs off the corner from a turned camera | 'armchair, head level': hands 70 back along the arm, a touch down (`ARM_BACK`; four places tried) | sitting `armrest_end_faults` (in the film's audits) |
| shaping hands (critique) | one-armed from the two-shot | (critique hunts 1-2 saw it) | both hands out in front of the chest, side by side (four poses tried; arms straight out read as "zombie arms") | |

- The room (Sam, 29 Nov, after the notes above: "Too much blank wall and floor in the wide shot, and also the bookcase isn't lined up with how we see the bookcase when we see Huw close up"; then "the rug ... looks like a vertical block that they're standing on"). Why no check saw them: rule 83 checks pieces' boxes, never that three views are ONE room, never how much of a picture is one plain patch, and a 'carpet' is an upright band by design. Fixed (story/disgraced-places.txt; cameras untouched): one room plan, each single's back wall where the two-shot's line of sight through its person lands (room x +-1.11): window and curtains centred behind the journalist, a built-in bookcase (to the picture rail) centred behind Huw, two certificates beside it, in every view; a ceiling with a two-step cornice and picture rail, pelmets, a chandelier over the side table, a brass lamp on it; floorboards; the rug flat on the floor in perspective (the table-top piece at floor height, border and gold line, under both chairs, in every view). Biggest plain patch of the wide: 29% before, 14% now. Prevention: disgraced `room_faults()` (in `audits()`), kittest `room_is_one_room` (the room before: notes/learn/disgraced-room/places-before.txt, 8 faults). Kit lesson: a rug on a floor is a `table top` at z 0, never a `carpet` band.
- Pre-flight (for the animatic chat) still refuses on its paperwork: the notes' "The brief as a checklist" heading, a shot board to Sam (rough.py), the opening words plan (HOOK, Sam's words) and KEEP_CLEAR, SHOT_MARKS, and each acting-list move looked at once at phone size (posecheck.py look/seen). None is about the drawing.
- Huw's face: Sam's pick B, his call. Round hands are the house style (critique checklist P6).
- Quick looks retired (Sam, 29 Nov: "you may as well delete quick looks and keep animatics, they seem to not be quick. Complete the one you're doing and then delete the tool ... Make sure it has subtitles"): the last one (subtitled, silent, stand-in timing) sent in the chat, then both quick-look videos and the film's `clip` command deleted; rulebook "No quick looks; animatics only", kittest `no_quick_looks`. The film's subtitles: `disgraced.caption_at` (the kit's style). A whole-film render now takes about 20 minutes on 4 processors (the sitting kit's body is heavy): draw frames in parallel.
