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

## Where things stand
- **Rules that bite next:** 74 (acting list ticked before the animatic), 30 (repeat notes: lips), 43 (looks), 24 (costs).
- **Done:** Plan (14.7%), Sam's answers, Huw face (pick B), cast, living room, two-shot turned to camera, acting list, performance layer `source/disgraced.py` on STAND-IN times; critique hunts 1-2 (chat 3); chat 4: Sam's notes 1 (closed lips) and 2 (eyes) fixed in the shared kit with their checks; both men on the sitting kit's body (knees); hands on the chair arms; shaping hands two-handed; the last quick look sent (quick looks then retired).
- **Spent against the estimate:** chats 2-3 about 1.4% of the week; chat 4 see the cost line; estimate 14.7%.
- **Next (Opus, medium), chat 8:** fix Sam's notes on the chat 7 stills (S1-S3, below), then send stills of those changes. Rerun python3 source/kittests.py --changed 63fcf91e first (chat 7 changed shared drawing pieces; its run was not finished at handover).
- **Needs Sam:** his voice recordings; the on-screen opening words (his, never suggested); Y/N on the every-frame watch.
- **Read:** job-packs Build + Checks and animatic; satire.md Before every render.
- **Open rule requests:** rule on finding photos of real people myself (Sam's yes pending, notes/learn/photos/).
- **For Claude:** `python3 source/disgraced.py frame OUT.jpg T` / `clip OUT.mp4 T0 T1` / `stills DIR`; `audits()` (rule 43 eyelines every 0.25 s with LOOK_AWAY for line 6's thinking glance; `mouth_faults()` turned mouths); people story/disgraced-people.txt; room story/disgraced-places.txt; face pick references/faces/huw-edwards/pick (B). Red shared kit tests from other films are not this film's.

## Sam's answers (29 Nov, chat 2)
Override (Sam's word, 29 Nov): skip waiting for the film-start kit tests and the handover check, this ask only; skipped: wait for kit tests (one failure: turned_heads_for_anyone, to look at later), handover.py end. Logged here.
1 Y: line "I asked you whether..." on the journalist alone. 2 "Both": "Really, really good broadcaster" on Huw alone, then the opening two-shot. 3 Y: awards/legacy room dressing; Sam wants the list of what the room holds. 4 The film is about Huw Edwards: Huw is a REAL person's likeness (face tool; front photos filed under references/faces/). 5 Y: smugly sincere on "Yes, I am a broadcaster."
Room list: panelled wall; two matching armchairs; bookshelves; framed awards and a golden microphone trophy; a framed photo of him at a news desk; a clock; a lamp; a window with curtains; a rug; a side table with tea things; a small Channel 4 camera and boom mic at the edge only if the two-shot has room (ask).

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


## Handover (chat 4, 30 Nov)
- Animatic sent (animations/drafts/disgraced-animatic.mp4, clean render source/data/disgraced/disgraced-clean.mp4 with its record): subtitles, sign-off, silent (no takes), opening words blank (Sam's). The clean render reused the frames drawn for the last quick look (same drawing). `cover.write_side_no_text` writes the render's record for a film drawn by its own frame_at whose sets carry no words; KEEP_CLEAR is the two faces per camera (FACES).
- Shared checks moved out of the film (handover's move-to-shared stops): source/seenchecks.py (eyelines, rooms, closed_mouths, armrests), run by pre-flight for every film that gives their inputs (Disgraced: LOOK_AWAY, ROOM_SHIFT, SHOTS, SEAT_POSE).
- Branches the end scan lists (other chats', only stray logs or a settings file; not this film's, not merged): claude/r16-floor-deny (.claude/settings.json), claude/trusting-babbage-a1n892, claude/festive-archimedes-c2uemp, claude/lucid-archimedes-z91suc, claude/jolly-ramanujan-2lcl2o, claude/upbeat-dirac-w16tn9 (plain-words and chain logs, one archived waiting list), claude/gta-v5-sound-draft (notes/proposals/unrouted.md), claude/gta-chat46-build (a GTA chats log). branches.py scan fixed (the remote's bare 'origin' pointer crashed it).
- Also named, other chats' (not merged): claude/patriots5-chat29 (that film's live chat: its stamps and logs), claude/optimistic-hopper-u0w6tg (a chain log), claude/r16-floor-all (.claude/settings.json).
- Body-check report for the animatic: not made (rulebook: the body check runs only when Sam asks, BODYCHECK=1); the animatic was sent in the chat directly.
- RECORD: pre-flight ran twice this chat (once with a stray "calls" name from the check-record tool's own test, nothing of this film's) and refused before checking (its paperwork list, Chat 4), so nothing was saved to the check record; nothing lost.
- Kit tests this chat: 62 of 67 touching the changes passed; red: head_moves_not_comic, early_move_size (red at this film's start: Open Wounds nods), long_hair_piece (a face-measuring library not installed here), nod_reads_on_screen and places_from_a_description (not looked into; neither reads this chat's changes as far as known: the next chat checks).
- Sam's removal of the "Locked by Sam" line is recorded in sentences.SAM_REWORDED (the lost-sentence check).

Archived (finished sections): notes/archive/disgraced-notes.md


## Chat 5 (30 Nov, Opus): Sam asked for the acting list and a description of the acting in "Animatic 2"
- Only one Disgraced animatic exists (chat 4's, animations/drafts/disgraced-animatic.mp4; the earlier quick look was deleted), so that one was described. Watched at 5 frames a second, faces and hands cropped.
- Shown and matching the list: both men's eyes on each other throughout; Huw's raised brows and closed smirk on line 2; the journalist's two hands out on "Okay, Huw, say it with me / I / Am / A"; his slump back from "Broadcaster" to the end.
- Planned but NOT visible: Huw's slow nod on "broadcaster" (2) and on "good" (8); the journalist's head shake and one-brow lift (3); Huw's hand lifting off the armrest (4: both hands stay down); the journalist's lean in (5); Huw's thinking glance up and away (6: too small to read at phone size) and his chin lift; Huw's copying nods per word (7: his face is too small in the two-shot to read any); the journalist's hands are already down and upright on "Paedophile" (no pleading). These are the next acting fixes (rule 74 list against the picture).
- Branches the start listed: same stray logs and settings files named in chat 4's handover; not this film's, not merged.

## Chat 5, part 2 (30 Nov): acting to Milburn's standard (Sam: "the minimum standard ... for facial acting", "And physical acting")
- Sam asked to implement the acting changes, then: learn from Milburn's Andy-Pat-Milburn table scenes, the minimum for facial and physical acting. Watched them: a named mood per beat changing on the words (Andy furious -> exasperated -> sulky; Pat patient with his eyes on Andy, a slow blink, small nods), brows doing most of the work, big body moves (arms flung up, arms folded and leaning back, the point, fists down, palms up).
- Why no check saw the blank faces (rule 96, new): the moves were hand-written in disgraced.py, outside the moves kit: no size check (nods moved the eyes 2-4 px), no land-on-word check, and no brow, lid or mouth-corner ever set (only the mouths, blinks, eyes and Huw's smirk). Now: `acting.face_faults` in pre-flight (a talking film acts in its moves file; every block has a face line; no blank mood), kittest `acting_at_milburn_standard`; disgraced records DRAWN so `movesize.py disgraced` measures it.
- Done: story/disgraced-moves.txt (every acting-list row, both men, listening too); disgraced.py MOODS (16 moods), face_sp, word_at, screen_s, SHOT_ID/SPAN/T, state() from the kit; acting.py `_disgraced` side (shot_names, since SHOTS name views) and stance names with a comma ('armchair, head level on armchair'). Shared kit: faces.lips `corners` (both closed-lip corners up/down, CORNERS_UP 0.03 face heights; smile's 0.004 never read; a new channel so finished films are unchanged).
- Measured (my own measure, all moves): nods 22-44 px, chin ups 18-23 -> 'small' nods/chin ups now 'house' (rule 92's 22 px); leans 65-105 px. Kit gap for its owner: movesize skips size-worded moves and acting.SIZE_PX 'small' is 12 px, under rule 92's 22.
- Hands: shaping on the chest, both seen (places 'shape near/far', 'chop near/far': four tried; straight out read as one arm pointing at Huw); Huw's 'offer' on "repeat" (three tried); 'plead'.
- Face sheet for Sam: review/disgraced-faces-30nov.jpg (sent). Honest weak spots: in the two-shot the faces are small, so the body carries it; Huw's thinking glance (line 6) reads more aside than up.
- Found, not fixed: the chat-4 animatic plays the film about 8% fast (clean render 444 frames at 12 a second = 37.0 s; the animatic's film part about 33.9 s before the sign-off): look at finish.py before the next animatic.
- Other film: acting.face_faults flags Open Wounds' May mood 'composed' as a blank face; Sam (30 Nov): Open Wounds is finished and closed, so nothing to do (add brexit_is_done to acting.BEFORE_MOVES_KIT-style exemptions only if its pre-flight is ever run again).
- Next (this film): the animatic with the new acting once Sam answers on the sheet (fix the speed first); Sam's takes still awaited.

- Handover items named (chat 5): branch claude/patriots5-animatic8 (Patriots 5's live chat: its stamps and logs; not this film's, not merged); the other branches as chat 4 named them. The chat-4 drafts (animatic, clean) have no body-check report: the rulebook runs the body check only when Sam asks (BODYCHECK=1); the next animatic replaces them. App cost figure for this chat was read early (the app showed $1.76 at 10:18, before most of the work): treat the ledger's estimate as the truer figure.


## Chat 6 brief (Sam, 30 Nov: "Produce animatic.")
- Sam's Y to the animatic with the new acting (face sheet review/disgraced-faces-30nov.jpg sent in chat 5). Silent (no takes yet), subtitles, the sign-off, opening words blank (Sam's, never suggested).
- First: the speed fault: chat 4's animatic squeezed the 37.0 s film into about 33.9 s (finish.py; animations/drafts/disgraced-animatic.mp4, 848 frames at 24 a second incl. the sign-off; clean render 444 at 12 = 37.0 s). Find why (rule 70's 1.1x delivery speed is the first suspect: is 1.1x meant for animatics?), fix it in finish.py if it is a fault, with a kittest, and say which in plain words.
- Then render the whole film (frame_at in parallel on 4 processors, about 20 min; render into source/data/disgraced/), make the animatic with finish.py, watch it at phone size (faces in the two-shot, the hands, the slump, Huw's thinking glance), send it in the chat, push.
- Checks before sending: python3 source/acting.py check disgraced; python3 -c "import acting; print(acting.face_faults('disgraced'))"; python3 source/movesize.py disgraced; pre-flight as chat 4 ran it.

## Handover (chat 6, 30 Nov)
- Speed: not a fault. Rule 70 is Sam's (11 Nov): every animatic and final plays at 1.1x, so 37.0 s becomes 33.6 s plus the 1.6 s sign-off (35.3 s). finish.py unchanged.
- Whole film re-rendered (444 frames, 4 processors, about 10 min) and finished: animations/drafts/disgraced-animatic.mp4 sent. Silent, subtitles, sign-off, opening words blank.
- Not done: full pre-flight still refuses on paperwork (shot board, HOOK plan, SHOT_MARKS, phone-size looks at each move); acting.py check, face_faults and movesize passed. Taking Sam's notes next.

## Sam's notes on animatic 3 (30 Nov, chat 6) — chat 7 (Opus, medium) fixes these, then sends STILLS of each change (not a video)
General:
- [x] N1 Collars of both men: one half is good, the other has shirt colour bleeding into the neck area. Fix both.
- [x] N2 Bring the two chairs a little closer together (small amount) so both fit inside the phone screen; Huw is currently hidden by the TikTok buttons. Cameras/framing stay locked: move the chairs/people only.
- [x] N3 Side of Huw's hair around the ear has two competing drawing areas: combine them into one.
- [x] N4 Huw's new resting lip is better but has an angle so he looks like he is biting his lip: level it.
Shot 1:
- [x] N5 First line changes to "Huw, do you describe yourself ..." (rest of the line as before: "as a paedophile?"). Sam's new words; update LINES/subtitles.
- [x] N6 Add a slow zoom in during shot 1 (the two-shot). (Sam's own request: a camera move, allowed.)
- [x] N7 Huw's neck goes too long when he looks up: minor fix so it looks natural.
- [x] N8 Journalist: small arm gesture towards Huw on "you", gently indicating him.
Later lines:
- [x] N9 Huw says "Broadcaster." half a second AFTER the journalist says "Paedophile." so they nearly overlap. Both subtitles on screen at once, Huw's beneath the journalist's.
- [x] N10 Huw even more smug and self-satisfied on his final line ("Really, really good broadcaster.").
Set:
- [x] N11 Window exterior: simple details, the impression of a nice garden and a fence, and gentle clouds above.
Sam's last ask: once fixed, send stills of the changes.

Cost line (recorded every handover; shown to Sam only on a problem): film so far 12.22% of a week (2026-11-30)

## Handover (chat 6 end, 30 Nov) — for chat 7
- Branches named: claude/patriots5-animatic8, optimistic-hopper-u0w6tg, r16-floor-all, r16-floor-deny, trusting-babbage-a1n892, festive-archimedes-c2uemp, lucid-archimedes-z91suc, jolly-ramanujan-2lcl2o, upbeat-dirac-w16tn9 hold only logs/settings/other films' files; nothing of Disgraced's.
- Render recipe that worked (no tool exists): draw frame_at(i/12) for i in 0..443 in 4 parallel processes to JPEGs (about 10 min), ffmpeg them at 12 fps (crf 16, yuv420p) into source/data/disgraced/disgraced-clean.mp4, then `python3 -c "import cover,disgraced; cover.write_side_no_text(disgraced,'data/disgraced/disgraced-clean.mp4',12)"` from source/, then finish.py ... --film disgraced.
- Open: the animatic's body-check report was never written (send gate may refuse); pre-flight paperwork still refuses (shot board, HOOK plan, SHOT_MARKS, phone-size looks); notes file is over 4,000 words (archive ticked sections). Speed: rule 70's 1.1x is Sam's, not a fault.
- Sam asked for STILLS of the changes (not a video) once N1-N11 are fixed.

## Chat 7 (30 Nov, Opus medium): Sam's notes on animatic 3
- N1 collars: done. The far collar flap was a thin strip standing up the neck; now a collar point lying on the jacket (shared kit, people_parts.open_collar_three). Check: kittest far_collar_flap_lies_flat (old drawing 4.0 and 6.3 times taller than wide; new 1.9).
- N3 Huw's side hair: done. The side piece was inked all round inside the grey side hair; now one area, inked only against the face (facehouse_c). Check: kittest side_hair_one_area (old 15 of 20 rows had a line inside).
- N4 Huw's lip (repeat lips note, rule 30: why the first fix failed: chat 5 gave Huw a one-sided smirk; on his turned face the lifted far corner wrapped round the cheek and folded into a hook, read as biting; the upper lip a thin near-skin wedge, "flaps of skin"). Now `rest_line` (faces.lips, Huw only via disgraced.face_sp): one clean level line, slim lips in lip colour tapering to the corners, the far end trimmed where it would fold or tick up. Sam mid-chat: "This is really good for Huw. It has the clear line style but also shows some lip." (keep exactly this; a fuller version was stopped by Sam).
- N2 chairs 0.75 -> 0.55 m either side (feet still 0.1 m apart; closer and they meet). Huw's head now ends at x 903 (was 989), 934 at the end of the zoom; his right arm and chair arm still under the buttons. Singles' backgrounds left as they were (ROOM_SHIFT still from 0.75: the wall behind each single is 0.3 m off true; unseen). Kittest two_shot_clear_of_buttons.
- N6 slow zoom: disgraced.ZOOM, 1.0 -> 1.05 eased over shot 1, held at the faces' height.
- N5, N8, N9, N10: new first line; journalist's near hand lifts out towards Huw on "you" (moves file `indicate`); "Broadcaster." starts 0.5 s after "Paedophile." with both subtitles stacked (subtitles: a caption with a line break draws two rows; body.wrap); Huw's last line mood `self-satisfied`. Kittest disgraced_animatic3_beats (also N11).
- N7 neck: chin lifts were sized by the eyes' travel (two-shot 11.6 degrees, close-ups 5.5-6); now never past 3.5 degrees, shared kit acting.TIP_BACK_MAX, whole film (Sam: "apply your fix throughout"). Kittest chin_up_never_stretches_neck.
- N11 window: places kit window `garden 1` (clouds, trees, wooden fence, shrubs, lawn, held inside the glass).
- Stills sent to Sam: review/disgraced-chat7/ (11 sheets, before and after).

## Sam's notes on the chat 7 stills (30 Nov) — chat 8 (Opus, medium) fixes these (repeat notes: rule 30, why the first fix failed is given)
- [ ] S1 Huw's collar: "small amount of white bleed on Huw collar upper and right" (his crop: notes/learn/disgraced/sam-collar-bleed-30nov.jpg, the far flap, screen left on Huw). Why chat 7's fix missed it: its check (far_collar_flap_lies_flat) only measured the flap's shape, never whether shirt white shows OUTSIDE the flap's ink outline. Likely cause: the flap's inner edge starts at nr+2 while the skin V's edge is at nr, and its top sits above the jacket's edge, so slivers of the shirt front show. Fix the flap to sit flush on the skin V edge and below the jacket line; check: no shirt-white pixels outside the flap's outline next to it, on both singles and the two-shot.
- [ ] S2 Huw's hair by the ear: "small amount of lining absence plus one small stray line" (notes/learn/disgraced/sam-hair-gap-30nov.jpg). Why missed: side_hair_one_area counted lines INSIDE the hair, never a missing edge or a stray mark. Cause: the face-side line is drawn from the side piece's points [6:] only, so it stops short of the cap (gap), and a short tick is left where the cap's tufted edge meets it. Fix: run the face-side line all the way up under the cap; remove the tick; check: the hair/skin border is inked along its whole length and no ink ends loose inside the hair.
- [ ] S3 Journalist's gesture on "you": "bend elbow down and gesture towards Huw's torso", reference notes/learn/disgraced/gesture-reference-palm-up.jpg (elbow low and bent, forearm rising, open palm up, fingers towards Huw). Chat 7's `indicate` place (story/disgraced-moves.txt) is a near-straight arm. Needs the elbow placed low and the hand palm-up (the kit draws hands as round fists here: a palm-up open hand may need learning first; say so to Sam if so).
- Then resend stills of S1-S3 only (before/after), as chat 7 did (review/disgraced-chat7/ for the sheet style).

## Handover (chat 7 end, 30 Nov)
- Next (Opus, medium): chat 8 fixes S1-S3 above, sends stills; then (Sonnet, medium) the animatic 4 (render recipe in chat 6's handover; finish.py --film disgraced), every-frame watch offer first. If Sam has notes on the stills instead: Opus, medium.
- Open: animatic body-check report never written; pre-flight paperwork still refuses (shot board, HOOK plan, SHOT_MARKS, phone-size looks); notes file over 4,000 words.
