# Notes for Huang-derful (Christmas musical satire; one file, numbered; mark each done as it is fixed)

## Where things stand (the ONE handover, 15 lines at most)
- **Newest work:** branch claude/huangderful-next-section (also on the main line). Scene 1 is the scene-1 chat's (branch claude/huangderful-scene1; it edits the set too).
- **Rules that bite next:** 98 (touching: every touch looked at full size before a clip goes), 87 (two rounds with no gain: stop and say what to learn), 91 (learn first).
- **Done (scene-2 chat 4, 5 Dec):** the shared head-tip kit (note 32): the solid head tips in 3D down and up with face, hair, glasses, ears, a bending neck and a solid Santa hat following, behind `j['tip3d']` (locked: 69 of 69 heads pixel-identical, kittest tip_switch_off_unchanged); the check `views.tip_faults` refuses a broken head (kittest tipped_head_whole); learnt from 8 photos (notes/learn/head-tip). Jensen's bow on `moves.bow` (42 degrees, head tipping with the trunk) and "revered" with the head back about 32 degrees; his head tips every frame (no change of look mid-shot). Test clip 3 made. (Chat 3: section 2 built, notes 27-31, the touching tool, `moves.bow`; test clips 1-2.)
- **Next (Opus, high: a new shot, note 37):** the Oval Office ending. Plan it as shot 4 after Sam answers: cut at 23.6 s (end of section 2, on "of the year"), Jensen's held "year" ends 26.4 s (voice), Trump's loving look to about 27.5 s; the set is `source/midterminal_set.py` (burnham engine, Resolute desk at DESK (0, 3.0), chair (0, 3.75)), Trump from `midterminal_cast.py`; Jensen (house head, tip3d) perched on the desk's corner swinging his legs, singing to the lens (views legs_over / sitting kit); stacks of cash as a new prop all about the room; a staging still to Sam before it moves (no shot moves before Sam has seen it). Join with `source/huangderful_join.sh` (extend it for shot 4).
- **Needs Sam:** the Hook Text (his); the Oval Office timing and the perch practice clip (asked 5 Dec, scene-2 chat 4).
- **Seen, not fixed (scene-2 chat 4):** shot 3, the leftmost dancer's raised hand passes in front of her face (about 22.7 s).
- **Handover check answered (scene-2 chat 4):** the shot-1 items (note 17's framings, notes 29-30 read as framing, shot 1's acting rows, the acting checklist row) are the scene-1 chat's; notes 29-30 are section 2's, already done (chat 3). The DWP'd freeze line is DWP'd's.
- **Read:** guides/job-packs.md "A pose kit job" and guides/pose-kits.md; this file's "Section 2 staging" and notes 27-32.
- **Open rule requests:** none.
- **Branches named, not merged (other jobs' logs and settings, each merges its own):** claude/wizardly-fermi-27yl91, claude/optimistic-hopper-u0w6tg, claude/r16-floor-all, claude/r16-floor-deny, claude/trusting-babbage-a1n892, claude/festive-archimedes-c2uemp, claude/lucid-archimedes-z91suc; claude/huangderful-scene1 (scene 1, live). Not this film's: animations/dwpd-final.mp4's freeze entry (DWP'd's job).
- **For Claude:** section 2 renders with `python3 source/huangderful_s2.py OUT 12 [T0 T1]` (clip check first; touches logged for rule 98: `touching.py sheet/looked`); camera, lens and positions in its PATH, SEN, SEN_HUG, SEN_BACK, STAFF, ARC, cam_keys, SIDE=-1; voice track `music/parody-chorus/parody-chorus-voice-only.m4a` (huangderful.py makes /tmp/w/out-voice.wav). Seen, not fixed: Yan's ponytail turned side-on hangs over the side of her head (`pony_edge`).
- **Scene 1 now (5 Dec):** v13 APPROVED by Sam ("Perfect"); scene 1 is done, no open notes. v13 was SENT (Sam: characters closer to the camera at the end: `GZ` 6.0 -> 6.5 in huangderful.py, same triangle, STEP scaled; waiting for Sam Y/N). Before that v12 SENT (v11 plus a snowman facing the boulevard in the snow left of it, Sam's green circle; his note did not say what to put there, so asked him; waiting for Sam Y/N). Before that v11 SENT (glade is a half circle open to the path, snowwoman left of sign, yellow glass ball moved; waiting for Sam Y/N). Before that v10 SENT (glades each side, lamp posts at the sign removed, snowwoman left of sign; waiting for Sam Y/N). Before that v9 SENT (Sam on v8: forecourt groups designed as matched tree+presents+snowman each side, tree row regular, hat band fluffy; waiting for Sam Y/N). Before that v8 SENT (sign-top bow and lights removed, one Santa hat on the corner, solid wall behind the glass; waiting for Sam Y/N). Before that, clip v7 (`animations/drafts/huang-derful-section1-v7.mp4`) was made and SENT to Sam with the reply below; notes 22-25 fixed in the tools. Pop-in check on v7: 96 places (v6 on the same footing: 99); nothing new near the doorway, two tiny new spots (snow drift 5.7 s, sparkle on the sign 9.3 s) looked at and fine. Waiting for Sam's Y/N. `nvidia_swoop.py` and `huangderful.py` are FREE (merged to the main line). Tools: `order_flips`, `set_clashes` (refuses the render), `lines_in_front`.

## Plan extras (rules 24-26, 54, 55)
Unmeasured: all of section 1 (built before the process). Section 2 gets a full estimate at its plan.

| thing, build or risky move | KNOWN (where) or NEW | why (3D? parts the camera sees) | stage | estimate (% of a week) | measured from | spent |
|---|---|---|---|---|---|---|
| NVIDIA set and swoop | NEW (built, section 1) | 3D set in metres, the camera sweeps through it | sets | unmeasured | - | see ledger |
| six dancers, Jensen | NEW (built, section 1) | people kit, house face for Jensen | cast | unmeasured | - | see ledger |
| section 2 cast: three senators, eight staff, turned hat | NEW (built, Sam Y 5 Dec) | people kit | cast | spent (in the 10.5% so far) | ledger | see ledger |
| side camera along the carpet (shot 2), front camera on the dancers (shot 3) | KNOWN (nvidia_swoop camera path) | 3D set, camera beside the carpet | board | 0.5 | this film's chats | - |
| skip down the carpet | NEW (no skip gait in the kit; moves.GAITS has stroll to sprint) | both feet leave the ground, hop on each step | learn | in learn 3.6 | ledger, film's chats | - |
| arms round two senators' shoulders | NEW (contact between people; held3d hands-on-target method) | hands on both shoulders, each body pulled in | learn | in learn 3.6 | - | - |
| big theatrical jump, small leap, landing | NEW (weight: knees bend on landing) | the dire wolves' leap and land is the only one in the kit | learn | in learn 3.6 | - | - |
| majestic bow, arm sweep | NEW ("deep bow": nothing fits) | bow from the hips, turned 35 degrees to us | learn | in learn 3.6 | - | - |
| "revered": arms up, eyes up | KNOWN (section 1's V on "year") | - | moves | in moves 2.4 | - | - |
| staff cheering: phones up, clapping, fist up, arms up | KNOWN parts (phone reading, hands up, palms together) + NEW (clapping motion, fist punch) | 20-odd people at 6-10 m | learn | in learn 3.6 | - | - |
| senators: arms folded, hands on hips, stiff | KNOWN (pose gallery; hips by the check only) | - | moves | in moves 2.4 | - | - |
| dancers' soulful dance | NEW (section 1's routine is the brisk one) | half-time sway, floating arms | learn | in learn 3.6 | - | - |
Forecast (rule 24, `ledger.py estimate huangderful 27`): 10.5% spent; section 2 about 14.1% more (plan 2.4, learn 3.6, board 0.5, moves 2.4, pre-flight 0.5, animatic 1.3, notes 2.4, final 1) from this film's own chats (1.3-3.0% each); scene 1's remaining rounds about 2.4%. The film comes to about 27% of a week, over the 15% aim: six new moves. Told to Sam.

## The world (rule 1): the set in metres is `source/nvidia_swoop.py` (doors at x 0, z 0; the boulevard runs to z 60)
Rehearsal clips sent: none: section 1 was built before the process; its round-1 clip stands in for them. Section 2: test clip 1 (all six new moves in place, shots 2 and 3, 9.75 s), 5 Dec: animations/drafts/huang-derful-section2-test1.mp4

Shot board sent: (rule 11; recorded by rough.py)

## The brief as a checklist (CLAUDE.md, 18 Oct): every detail of Sam's brief and notes, ticked before the first animatic
| # | from the brief or a note | done? |
|---|------|------|
| 1 | 2D inked satire look | yes |
| 2 | California: patches of grass among the snow | yes |
| 3 | NVIDIA logo big above the doors | yes (porch roof made shallower so it shows from the close camera) |
| 4 | the camera at the dancers' eye level at the end | yes (1.8 m) |
| 5 | title "Huang-derful" | yes |
| 6 | the camera swoops down to the NVIDIA doors; the doors burst open as the singing starts | yes (6.5 s) |
| 7 | six invented Chinese dancers in red, dancing | yes |
| 8 | Jensen steps out and sings the parody's first line; sing-along words with a bouncing ball | yes |
| 9 | note 2: the boulevard clear of everything but little tufts of snow | yes |
| 10 | note 3: candy canes placed sensibly | yes (a matched pair framing the doors) |
| 11 | note 4: closer to Jensen and the dancers | yes (ends about 2.8 m from him) |
| 12 | note 5: Jensen clearly happy at all times | yes (proud, big; smiling singing mouths) |
| 13 | note 6: dancers smile more and sway back and forth | yes |
| 14 | note 7: stop at the end of Jensen's first line | yes (12.3 s) |
| 15 | note 8: Jensen acts like a musical's leading man, never static | yes |
| 16 | note 9: no flat cardboard cut-outs as the camera passes | yes (round things turn to the camera; boxes closed) |
| 17 | note 10: boulevard red like a red carpet up to the doors, one grey paving tile each edge, no colour change | yes |
| 18 | note 11: nobody walks through scenery (a tool, not a picture) | yes (clip check refuses the render) |
| 19 | note 13: smaller, different noses for the dancers | yes |
| 20 | note 14: real clumps of snow on the boulevard | yes |
| 23 | Section 2 (Sam, 4 Dec): seen from the side of the boulevard, Jensen skips merrily down it as the snow falls | planned (shot 2) |
| 24 | Section 2: displeased senators by the boulevard; he skips between them and happily puts his arms round them for their part of the line | planned (shot 2, 14.3-16.4 s) |
| 25 | Section 2: a big theatrical jump forward on to a large cheering crowd of his staff (the news photos of his return) | planned (shot 2, 16.4-18.0 s) |
| 26 | Section 2: he leaps in front of them and bows majestically, turned so the camera sees the whole move (not side on) | planned (shot 2, 18.0-19.1 s, turned 35 degrees to us) |
| 27 | Section 2: "revered": arms up, eyes up to the sky | planned (shot 2, 19.1-20.6 s) |
| 28 | Section 2: cut to the dancers in a new soulful Christmassy dance on the choir's "ah" (Sam's answer 2: about 3 s, 20.6-23.6 s) | planned (shot 3) |
| 29 | Section 2: the senators and the staff keep their eyes on Jensen all the time | planned (eye targets on Jensen every frame) |
| 30 | Section 2: camera beside the boulevard, one long sideways move (Sam Y, 5 Dec) | planned (shot 2) |
| 29 | Planning: the acting list, one row per line (rule 74) |  |

## Shots and the acting list (rule 74; feelings and gestures from guides/acting-set.md; section 1's rows: notes/archive/huangderful-notes.md)
| line | who | shot and why | face | body | lands on |
|---|---|---|---|---|---|

| 2 "With congressional hearings," | Jensen | 2: the side camera slides along with him (Sam Y) | proud, big | turns from the doors' end and skips down the carpet, arms swinging high and loose | "With" (13.8 s) |
| 2 | Jensen | 2 | proud, big; looks from one senator to the other | skips into the gap between Barlow and Dunmore and throws an arm round each one's shoulders | "congressional" (14.3 s) |
| 2 | Jensen | 2 | proud, big | a squeeze and a sway, both senators pulled in, his head tilts to Barlow | "hearings" (15.2 s) |
| 2 | Barlow | 2 | irritated, big (Sam: "angry, or at least displeased"); eyes on Jensen | stands stiff, arms at his sides; when hugged, leans away from Jensen and rocks with the sway, no help given | "congressional" (14.3 s) |
| 2 | Dunmore | 2 | irritated, big; eyes on Jensen | arms folded (passed pose); squeezed, they stay folded; a short glare up at him | "hearings" (15.2 s) |
| 2 | Whitcombe | 2 | irritated, middle; eyes on Jensen | hands on hips (passed pose, by the check only: looked at by eye before use); her head turns to follow him past | "the" (16.4 s) |
| 2 "the employees cheering," | Jensen | 2 | proud, big, brows up | lets go, two quick steps, a big theatrical jump forward (legs split, arms flung out), lands with knees bent and rises | "the" (16.4 s), lands 17.0 s |
| 2 | Jensen | 2 | proud, big | skips on toward the staff, arms open to them | "cheering" (17.4 s) |
| 2 | eight-plus staff | 2 | proud, big or middle, each their own (no cheering face in the passed set: proud with the mouth open, as singing) ; eyes on Jensen | cheering as in the news photos: phones held up filming him, clapping, a fist punched up, both arms up; each starts on their own beat | "employees" (16.5 s) |
| 2 "you will be revered!" | Jensen | 2 | proud, big | a small leap in front of the staff, lands, then a slow majestic bow, one arm sweeping across his body, turned about 35 degrees to the camera so the whole bow is seen | "you" (18.0 s), bow "be" (18.8 s) |
| 2 | Jensen | 2 | proud, big; eyes and head up to the sky | rises from the bow, both arms up and out (section 1's V, held), chest up | "revered" (19.1-20.6 s) |
| 2 | staff | 2 | proud, big; eyes on Jensen | the cheer peaks as he rises: phones higher, arms up | "revered" (19.1 s) |
| 2 | senators (behind, small) | 2 | irritated; eyes on Jensen | stay where he left them; Barlow brushes off his shoulder | "revered" (19.1 s) |
| 3 "It's the most Huang-derful time..." (Jensen heard, not seen) | six dancers | 3: cut to the dancers at the doors (Sam's answer 2: about 3 s) | sincere, middle (a soft, warm smile; lids a touch lowered) | a new slow dance on the choir's long "ah": half-time sway, arms rise and float down like candle flames, heads tilt, a slow turn of the wrists; each a touch off the others | "It's" (20.7 s), "most" (21.4 s) |

Acting notes sent to Sam: 4 Dec 2026 (in the reply with the section 1 rough clip)
Crowd variety offered to Sam: 4 Dec 2026 (each dancer a touch off the beat, bigger or smaller moves, her own sway and smile, two turn to watch Jensen)
Acting notes sent to Sam: 5 Dec 2026 (section 2, shots 2 and 3, every person; in the plan reply)
Crowd variety offered to Sam: 5 Dec 2026 (section 2: staff each cheer their own way and beat, some bounce; senators each cross their own way; dancers off each other's timing, two eyes closed). Sam: Y except the dancers, who stay in time with each other

## Section 2 staging (5 Dec plan; metres in the set: doors at z 0, red carpet x -2.6..2.6, grey edges to 3.6, lamp posts x 7.4 at z 10, 18, 26)
Voice times: the film jumps from voice 12.3 to 13.8 (the cut between sections); shot 2 runs 13.8-20.6 s, shot 3 20.6-23.6 s.
- **As built for the test clip (5 Dec, `source/huangderful_s2.py`; the numbers there win over the plan below):** camera x -5.5, 1.45 m up, aimed back 2 m along the carpet, lens 2.2 x the set's (people bigger); senators Barlow (1.0, 7.2), Dunmore (1.0, 8.5), Whitcombe (1.7, 9.9); Jensen goes behind Barlow into the gap and out to the side before the jump (the clip check found him walking through both); the staff 12 (Sam), clothes varied (Sam); shot 3 lens 1.4 x, the dancers in a curve x -1.75..1.75. Kit limits met: a head thrown back lifts off the neck past nod -3 (eyes up only on "revered"); `figure.HAND` has no 'grip' (falls back).
(The 5 Dec plan before building: notes/archive/huangderful-notes.md.)

## References as checklists (guides/satire.md)
| reference | what it shows | ours matches? |
|---|------|------|
| Jensen Huang (house face, earlier film "huang") | silver swept hair, half-rim glasses, black leather jacket | yes (passed in the earlier film) |
| the staff cheering his return (references/huangderful/lobby-return, news, 23-24 Nov 2026) | packed lobby and balconies; dark hoodies and jackets, green and cream jumpers, pale and dark jeans, white trainers; phones held up, clapping; pale stone floor, white cable rails, warm wood slats, dark grey bands, light strips | section 2 crowd: clothes yes; hall: compare with lobby() |
| the 3 Dec 2026 Senate hearing room (references/huangderful/hearing) | dark navy and charcoal suits, white and pale blue shirts, plain blue, purple and red ties, grey and white hair, thin glasses; an older woman with a silver bob in a black jacket over a white top | senators: yes in colours; Whitcombe's cut fails (critique) |

## Exceptions (rule 13)
| check | who | why | looked at full size (sheet, panel) |
|---|---|---|---|
| not kit | huangderful_s2.py | section 2's own staging, cameras and acting (one film's shots); what it built for every film went into the kit: touching.py, moves.bow, views_c.Lean(hem), clipcheck.render_gate | - |

## Notes
| # | shot | time | note | line | should have caught | critique saw it? | status |
|---|------|------|------|------|--------------------|------------------|--------|
| 15 | 1 | 0-12 s | lots of pop-in: details appear at certain points; rendering not consistent through the clip | - | RENDER (people drawn by three different routes by size and sway; stars on snowflakes switch on and off; snow mounds vanish when any point passes the near plane) | no critique | partly done (v4): people now one route, stars fade, snow lumps trimmed; building and doorway pop-in (note 18) NOT yet found. Earlier plan: ONE route for every person (sway tile always, far people at the same detail and turn), stars fade smoothly, near flakes fade, mounds clipped not dropped; then a flicker test over the clip (blockwise middle-frame test in /tmp/w) |
| 17 | 1 | 8-12 s | bring Jensen and the dancers up closer still, or sweep the camera in even more (noses fine) | - | none | no critique | choice: open (framing note: staging.py restage done, 2-3 numbered framings go to Sam first) |
| 27 | 2 | 14.55-15.95 s | (Sam, 5 Dec, a still of Barlow's lapel: "What's the hole in our process that would allow a clip like this to still happen") Jensen's left hand floats on Barlow's chest all through the hug | - | CONTACT (no tool: the hands were pasted over by the scene's own code; test clips pass no send check; seen once as "odd" and not settled) | no critique | done (5 Dec): the touching tool (rule 98) places both hands on the senators' drawn far shoulders and refuses a miss (it refused the old staging: out of reach, and the senators not swaying with him: both fixed: they are drawn in close, sway with him, step back as he lets go); touch sheet looked at full size; test clip 2. Sam, 5 Dec: "Do you think a broader 'characters touching' tool is a better fix? So it can adapt to any situation." Sam's answers (5 Dec, word for word: "YY And it would need to advise me when it is time to learn something new."): 7 Y build it; 8 Y the standing rule; NEW REQUEST: the touching tool tells Sam plainly when a touch asked for is beyond it and something new must be learned (never fakes it). Offered as question 7: one touching tool for every case (hand on shoulder, arm round, handshake, pat, holding hands, a push), placed on the other person's own drawing each frame, refusing a hand not on its spot; was: questions 7 (a hand-on-shoulder tool that refuses a hand not touching) and 8 (every touch looked at full size before a clip goes) |
| 28 | 2 | 13.8-20.6 s | (Sam, 5 Dec, word for word: "Before we do anything, I'd like this scene to 180, so it's happening facing the other direction.") Turn scene 2 round 180 degrees | - | none (a choice) | no critique | done (Sam gave notes on the turned stills, so taken as his Y): read as the camera on the other side of the carpet, everything mirrored across it (the background becomes the open campus and the big NVIDIA sign, not the glass building; Jensen travels right to left); a still sent to confirm before the clip |
| 29 | 3 | 20.6-23.6 s | (Sam, 5 Dec, word for word: "Have the triangle of dancers chevroning towards us rather than away and bring the third senator closer to the other two. The employees are facing us rather than looking at Jensen") the dancers' curve points away from us (the middle pair furthest): make it a chevron pointing towards us | - | none (a choice) | no critique | done (stills): middle pair nearest, ends furthest |
| 30 | 2 | 13.8-20.6 s | (same message) Whitcombe, the third senator, closer to the other two | - | none (a choice) | no critique | done (stills): Whitcombe at (1.3, 9.5), beside them |
| 31 | 2 | 16.4-20.6 s | (same message) the staff face us instead of looking at Jensen | - | ACTING (a turn toward someone beside the line of sight snaps to the front view: facing him reads as facing us) | no critique | done (stills): `look_at` turns the body at least three-quarter towards him, head and eyes the rest (staff and senators) |
| 32 | 2 | 18.4-19.1 s | (Sam, 5 Dec, word for word, with a still: "Jensen bow detaches from body. Would you need to learn bows for our shared kit?") in the bow the jacket swings off the trousers at the hips | - | POSE (views.leaned tips the upper body as one flat piece about the hips; built for small leans; no check on a deep one) | no critique | partly done: Sam, 5 Dec, question 9: "Y". Kit: `moves.bow(sp, deg)` (hips back BOW_BACK 0.12 m at 45 degrees, measured from notes/learn/bow/refs/02; legs straight; j['bend'] keeps the hem on the legs: `views_c.Lean(hem=True)`, HEM_FOLLOW). Side-on: right. Three-quarter: the head breaks past a nod of about 10 (the kit has no head tipped down or up: same limit as "revered"); Sam, 5 Dec, question 10: "Y": teach the shared tools a head that tips down and up (face, hair, glasses, hat following), then redo the bow and "revered". Scene-2 chat 4: DONE in the kit (notes/learn/head-tip; turnhead TurnFace pitch, views tip3d/tip_faults, santa_hat.draw3d); bow and revered redone; test clip 3 sent, waiting for Sam |
| 33 | 2 | 13.8-23.6 s | (Sam, 5 Dec, on test clip 3, word for word: "Very good. Please add the sing-a-long subtitles and join with the finished first part of the video.") | - | - | - | done (scene-2 chat 4): section 2 has section 1's sing-along words and bouncing ball (huangderful.post; huangderful_s2.SING), rendered at 30 fps like section 1, joined after section 1 v13 with the full song (0-12.3 s, then 13.8-23.6 s as planned, a 30 ms fade each side of the cut): animations/drafts/huang-derful-sections1-2.mp4 (22.1 s), sent; Sam told the music skips 1.5 s at the join (question 2) |
| 34 | 2 | 13.8-20.6 s | (Sam, 5 Dec, on the joined video, word for word: "Please break up the second part of the second line so the three parts of the sentence appear separately") the sing-along's line 2 shown as three phrases, one after another: "With congressional hearings," / "the employees cheering" / "you will be revered!" | - | - | - | done (scene-2 chat 4): huangderful.LINES and SHOW, line 2 as three parts each up just before its first word; joined video remade and sent |
| 35 | 2 | 12.3-13.8 s | (Sam, 5 Dec, on the joined video, word for word: "the two scenes need to connect naturally in the music. So currently it skips, which is fair enough because we built these two scenes separately. So there's a very small bit of the music that's been skipped entirely, and perhaps we can adapt the second scene so that it flows naturally from the point that the first scene ends off at. He can be dancing down the aisle towards the senators, for example.") section 2 starts at 12.3 s (where section 1 ends), the music unbroken; the 1.5 s added: Jensen dancing down the carpet towards the senators | - | - | - | done (scene-2 chat 4): T2 12.3, `strut_pose` 12.3-13.5 (a strut on the beat from in front of the dancers towards the senators, arms sweeping over his head, feet at the path's pace), then the skip; camera keys from 12.3; the join plays the song unbroken (source/huangderful_join.sh); sent |
| 36 | 2 | 19.0-23.6 s | (Sam, 5 Dec, word for word: "Can we have the backing dancers in scene two have their mouths open for the angelic singing in the background?") the six dancers sing the choir's long "ah" (music/parody-chorus/choir-times.md: 19.0-24.8 s): mouths open, at the doors in shot 2 and in shot 3 | - | - | - | done (scene-2 chat 4): `ah_mouth` (open "ah" from 19.0 s); sent |
| 37 | 3 (new) | end of the last line | (Sam, 5 Dec, word for word: "for the end of the final It's the Most Wonderful Time, cut to the Oval Office scene from Mid-Terminal. Trump is sitting at his desk, and he's got large stacks of cash all around him. He is looking about at it with awe and wonder and Christmas joy. Jensen is perched, sat on the corner of the table, swinging his legs jovially and singing happily into the camera. Add random stacks of cash all about the space, and have it finish with Trump looking lovingly at Jensen.") a new shot 4 | - | - | - | planning (scene-2 chat 4) |

Decisions made:
- The satire template's flat world cannot carry the 3D swoop: the film keeps nvidia_swoop.py and offers the template's handles to the checks (said to Sam).

Cost line (recorded every handover; shown to Sam only on a problem): film so far 22.88% of a week (2026-12-05)
