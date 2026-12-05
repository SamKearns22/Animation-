# Notes for Huang-derful (Christmas musical satire; one file, numbered; mark each done as it is fixed)

## Where things stand (the ONE handover, 15 lines at most)
- **Newest work:** branch claude/huangderful-s2-chat8 (scene-2 chat 8; also pushed to the main line). Scene 1 is the scene-1 chat's (branch claude/huangderful-scene1).
- **Rules that bite next:** 98 (touching: every touch looked at full size before a clip goes), 87 (two rounds with no gain: stop and say what to learn), 91 (learn first).
- **Done (scene-2 chat 8, 5 Dec):** notes 53 (his run: senators and staff DOWN = 1.6 m further down the carpet; skip steps sized to his real speed and facing the way he goes, in skip_pose/_travel) and 54 (Whitcombe at Dunmore's shoulder; she rears back as he leaps past). Animatic 4 SENT: animations/drafts/huang-derful-animatic4.mp4 (0-12.3 s v13, 12.3-20.6 s new shot 2 frames, 20.6-27.5 s from animatic 3 unchanged, joined by the ffmpeg line in the chat's commit message). Waiting for Sam's Y (final) or notes.
- **Learn-first offer (rule 91):** a pointing hand with a clear forefinger that reads at phone size (note 54: the finger wag failed three rounds: upright reads rude, tipped reads as a thumbs-up).
- **2D test (Sam, 5 Dec: "I think the 3D/2D is making it look like slop"):** shot 1 rebuilt as flat painted layers (`source/huangderful_2d.py`, note 50), SENT with a side-by-side against v13 (animations/drafts/huang-derful-2d-test.mp4, huang-derful-2d-vs-v13.mp4). Waiting for Sam's pick: carry the flat look through shots 2-4, or keep v13. (Full wording: the archive.)
- **Needs Sam:** the Hook Text (his).
- **Seen, not fixed (scene-2 chat 4):** shot 3, the leftmost dancer's raised hand passes in front of her face (about 22.7 s). Also (scene-2 chat 8): the strut's raised arm passes across Jensen's face at about 12.4 and 14.1 s (strut_pose / skip_pose arm sweep; there before note 53).
- **Branches named, not merged (other jobs' logs and settings, each merges its own):** claude/wizardly-fermi-27yl91, claude/optimistic-hopper-u0w6tg, claude/r16-floor-all, claude/r16-floor-deny, claude/trusting-babbage-a1n892, claude/festive-archimedes-c2uemp, claude/lucid-archimedes-z91suc; claude/huangderful-scene1 (scene 1, live); freeze/patriots5, freeze/patriots5+patriots5-story, freeze/disgraced, freeze/disgraced+huwbris-story (the freeze tool's frozen film copies, other films'). Not this film's: animations/dwpd-final.mp4's freeze entry (DWP'd's job).
- **For Claude:** section 2 renders with `python3 source/huangderful_s2.py OUT 30 [T0 T1]` (clip check first; about 15 min for shot 2 on 4 cores; touches logged for rule 98: `touching.py sheet/looked`); positions in its DOWN, PATH, SEN, SEN_HUG, SEN_BACK, STAFF, cam_keys, SIDE=-1. Seen, not fixed: Yan's ponytail side-on (`pony_edge`). Handover-check items left: the animatic is saved as huang-derful-animaticN.mp4 (the check looks for huangderful-animatic.mp4); DWP'd's freeze entry is DWP'd's job; no app cost figure (get_session gives no usage here).
- **Open rule requests:** none.
- **Scene 1 now (5 Dec):** v13 APPROVED by Sam ("Perfect"); scene 1 is done, no open notes.
- **Read:** guides/job-packs.md "A pose kit job" and guides/pose-kits.md; this file's "Section 2 staging".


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
| 31 | Shot 4 (note 37): cut to Mid-Terminal's Oval Office at 23.6 s; Jensen's held "year" to 26.4 s; ends about 27.5 s (Sam's Y, 5 Dec) | not yet |
| 32 | Shot 4: Trump seated at the Resolute desk, large stacks of cash all round him, looking about at it with awe, wonder and Christmas joy (note 47: now mean-spirited greed) | done (scene-2 chat 7): eyes round the cash, greedy smirk |
| 33 | Shot 4: Jensen perched on the desk's corner, swinging his legs jovially, singing happily into the camera | practice passed (Sam Y, 5 Dec); staged (still sent) |
| 34 | Shot 4: random stacks of cash all about the room (a new prop) | built (cash_parts), staged |
| 35 | Shot 4: it finishes with Trump looking lovingly at Jensen | done as greedy fondness (note 47; question 2 to Sam) |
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
- (As built for the test clips, 5 Dec: notes/archive/huangderful-notes.md; `source/huangderful_s2.py` holds the numbers.)
(The 5 Dec plan before building: notes/archive/huangderful-notes.md.)

## Shot 4 staging (note 37; scene-2 chat 5, 5 Dec; `source/huangderful_s4.py`, metres in Mid-Terminal's Oval Office)
- Time: cut at 23.6 s (voice and film), Jensen's held "year" to 26.4 s, Trump's loving look to 27.5 s (the end).
- Camera (CAM4): front right of the desk, (0.4, 1.55, 0.0) looking at (-0.2, 0.95, 2.9), focal 1500. Chosen because the
  perch reads from here; with his body square to the lens only his knees show (four cameras tried, 5 Dec).
- Jensen: perched on the desk's front-left corner, hip mark (WEST_X + 0.36, FRONT_Z + 0.18), body facing 205 (plan),
  both legs over the front edge swinging in turn on the beat (the practice: notes/learn/perch), hands on his thighs,
  face to the lens every frame, singing "year". Contact check perch_faults (hips on the top, shins clear of the desk):
  0 over the whole shot at 12 a second.
- Trump: seated in his chair behind the desk (put_seated's way). Plan for the moving shot: 23.6-26.4 s he looks round
  at the cash (head turning left and right, a beat each), awe and wonder (brows up, mouth open "O") breaking into a
  joyful grin; 26.4-27.5 s he turns to Jensen, a soft loving smile, brows lifted, eyes on him. His face kit has the
  "O" (used in the still); the grin and the loving look are new for his face (the next chat makes them, a sheet first).
- Cash (the new prop, CASH and cash_parts): banded green bundles in stacks of different sizes, on the desk (four),
  the floor round the desk and in front of it, behind Trump, the credenza, the coffee table, both visitor chairs.
- Still: animations/huangderful/shot4-staging.png (24.5 s), SENT to Sam 5 Dec for his Y.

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
| 37 | 3 (new) | end of the last line | (Sam, 5 Dec, word for word: "for the end of the final It's the Most Wonderful Time, cut to the Oval Office scene from Mid-Terminal. Trump is sitting at his desk, and he's got large stacks of cash all around him. He is looking about at it with awe and wonder and Christmas joy. Jensen is perched, sat on the corner of the table, swinging his legs jovially and singing happily into the camera. Add random stacks of cash all about the space, and have it finish with Trump looking lovingly at Jensen.") a new shot 4 | - | - | - | staged: practice passed, staging still sent (scene-2 chat 5); moving next |
| 53 | 2 | 13.8-20.6 s | (Sam, 5 Dec, on animatic 3, word for word: "His run in part 2 has become stilted, you may need to move the senators and staff down a little bit so he can prance and dance along properly.") | - | MOTION? (first find why: the closer lens of note 45 (3.2) shows each skip's steps big, the aim follows him (FOLLOW), and the path PATH has short legs between the senators and the staff; compare animatic 1 and 3 frame by frame at 13.8-17.5 s before changing anything) | no critique | done (scene-2 chat 8): why: from 13.5 s he already stood beside Barlow, so the skip went straight away from the lens on the spot (legs at full skip, body 1.3 m/s), then darted 1 m in 0.15 s. Fixed: DOWN = 1.6 m in huangderful_s2 moves the senators, the hug and all 18 staff down the carpet (three staff and one step nudged off snow clumps, clip check); the strut runs along the carpet, the skip runs 2.2 m along it at 2.7 m/s; in the tool: skip_pose sizes each step to the ground he really covers and _travel turns him the way he goes (feet never slide); camera keys moved with him, same distance ahead. Beats on the same words. |
| 54 | 2 | 14.3-20.6 s | (Sam, 5 Dec, word for word: "Make sure that third senator is standing with the other two and part of proceedings somehow!") | - | none (a choice) | no critique | done (scene-2 chat 8): Whitcombe at Dunmore's shoulder (0.6 m; Dunmore steps back and out, away from her), the three one group; her part: she glares through the hug, and as he bursts out and leaps past her she rears back, startled then cross (16.1-16.9 s). Tried first: a wagging finger (three rounds: upright it reads rude on our thumbless hands, tipped it read as a thumbs-up at phone size; rule 87, stopped). Hand gestures that read at phone size: a thing to learn (a pointing hand with a clear forefinger). |

Decisions made:
- The satire template's flat world cannot carry the 3D swoop: the film keeps nvidia_swoop.py and offers the template's handles to the checks (said to Sam).

Cost line (recorded every handover; shown to Sam only on a problem): film so far 31.78% of a week (2026-12-05)
