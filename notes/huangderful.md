# Notes for Huang-derful (Christmas musical satire; one file, numbered; mark each done as it is fixed)

## Where things stand (the ONE handover, 15 lines at most)
- **Newest work:** branch claude/adoring-fermat-71eae6 (scene-2 chat 7; also on the main line). Scene 1 is the scene-1 chat's (branch claude/huangderful-scene1).
- **Rules that bite next:** 98 (touching: every touch looked at full size before a clip goes), 87 (two rounds with no gain: stop and say what to learn), 91 (learn first).
- **Done (scene-2 chat 7, 5 Dec):** Sam's notes on animatic 1: 46 (lyrics under shot 4), 47 (Trump's greedy face), 42 (cash detail), 43 (pictures on the credenza), 40 (stand-in fence saved; kittest stand_in_fenced); shot 4 clip sent.
- **FIRST:** Sam's notes or Y on animatic 2 (SENT 5 Dec: shot 2 closer, note 45 pick 2; Trump's arms on the desk and fluid smug greed, note 49), written word for word first. Join: `SCRATCH=/tmp/w bash source/huangderful_join.sh` writes animatic1.mp4 (copy it to the next animatic's name, restore animatic1 with git checkout).
- **Sam asked (5 Dec, word for word): "What would this film be like if it did all the same things but on a 2D plane? I think the 3D/2D is making it look like slop."** Answered in scene-2 chat 6 (an older chat; chat 7 had moved on to animatic 2) (what a flat version looks like, and a side-by-side test still of shot 4 offered); waiting for his pick.
- **Sam (5 Dec, word for word): "Redesign the imagery and movements of this film to work as a 2D execution. Try it on shot 1 all the way to the end of the first line"** (his answer to the 2D question; scene-2 chat 6 passed it on: a 2D test of shot 1 to the end of the first line, flat painted backdrops in layers, people moving across them, camera slides and zooms only; compare side by side with v13; this is Sam choosing the change to his approved cameras).
- **Needs Sam:** the Hook Text (his); Y or notes on animatic 2, SENT 5 Dec.
- **Seen, not fixed (scene-2 chat 4):** shot 3, the leftmost dancer's raised hand passes in front of her face (about 22.7 s).
- **Read:** guides/job-packs.md "A pose kit job" and guides/pose-kits.md; this file's "Section 2 staging" and notes 27-32.
- **Open rule requests:** none (rule 99 written, scene-2 chat 6: was Sam, 5 Dec, word for word: "I think that every time you send me a picture, the clipping checks should be run, as it is our most common problem on new image delivery.") A rule for every film: the send step runs the clipping checks on every picture and clip before it goes to Sam, and refuses one that fails or was never checked (with note 41's fix). Write it into the rulebook and rule-history (the rule-change route), and the send hook.
- **Branches named, not merged (other jobs' logs and settings, each merges its own):** claude/wizardly-fermi-27yl91, claude/optimistic-hopper-u0w6tg, claude/r16-floor-all, claude/r16-floor-deny, claude/trusting-babbage-a1n892, claude/festive-archimedes-c2uemp, claude/lucid-archimedes-z91suc; claude/huangderful-scene1 (scene 1, live); freeze/patriots5, freeze/patriots5+patriots5-story, freeze/disgraced, freeze/disgraced+huwbris-story (the freeze tool's frozen film copies, other films'). Not this film's: animations/dwpd-final.mp4's freeze entry (DWP'd's job).
- **For Claude:** section 2 renders with `python3 source/huangderful_s2.py OUT 12 [T0 T1]` (clip check first; touches logged for rule 98: `touching.py sheet/looked`); camera, lens and positions in its PATH, SEN, SEN_HUG, SEN_BACK, STAFF, ARC, cam_keys, SIDE=-1; voice track `music/parody-chorus/parody-chorus-voice-only.m4a` (huangderful.py makes /tmp/w/out-voice.wav). Seen, not fixed: Yan's ponytail turned side-on hangs over the side of her head (`pony_edge`). Handover check left for next chat: the notes are over 4,000 words (move ticked notes to notes/archive/huangderful-notes.md first thing); the animatic is saved as animations/drafts/huang-derful-animatic1.mp4 (the check looks for huangderful-animatic.mp4); this chat could not open the next chat itself (the chain of chats is at its limit of 8: Sam starts the next one).
- **Scene 1 now (5 Dec):** v13 APPROVED by Sam ("Perfect"); scene 1 is done, no open notes. v13 was SENT (Sam: characters closer to the camera at the end: `GZ` 6.0 -> 6.5 in huangderful.py, same triangle, STEP scaled; waiting for Sam Y/N). (Earlier versions: notes/archive/huangderful-notes.md.)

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
| 27 | 2 | 14.55-15.95 s | (Sam, 5 Dec, a still of Barlow's lapel: "What's the hole in our process that would allow a clip like this to still happen") Jensen's left hand floats on Barlow's chest all through the hug | - | CONTACT (no tool: the hands were pasted over by the scene's own code; test clips pass no send check; seen once as "odd" and not settled) | no critique | done (5 Dec): the touching tool (rule 98) places both hands on the senators' drawn far shoulders and refuses a miss (it refused the old staging: out of reach, and the senators not swaying with him: both fixed: they are drawn in close, sway with him, step back as he lets go); touch sheet looked at full size; test clip 2. Sam, 5 Dec: "Do you think a broader 'characters touching' tool is a better fix? So it can adapt to any situation." Sam's answers (5 Dec, word for word: "YY And it would need to advise me when it is time to learn something new."): 7 Y build it; 8 Y the standing rule; NEW REQUEST: the touching tool tells Sam plainly when a touch asked for is beyond it and something new must be learned (never fakes it). Offered as question 7: one touching tool for every case (hand on shoulder, arm round, handshake, pat, holding hands, a push), placed on the other person's own drawing each frame, refusing a hand not on its spot; was: questions 7 (a hand-on-shoulder tool that refuses a hand not touching) and 8 (every touch looked at full size before a clip goes) |
| 28 | 2 | 13.8-20.6 s | (Sam, 5 Dec, word for word: "Before we do anything, I'd like this scene to 180, so it's happening facing the other direction.") Turn scene 2 round 180 degrees | - | none (a choice) | no critique | done (Sam gave notes on the turned stills, so taken as his Y): read as the camera on the other side of the carpet, everything mirrored across it (the background becomes the open campus and the big NVIDIA sign, not the glass building; Jensen travels right to left); a still sent to confirm before the clip |
| 29 | 3 | 20.6-23.6 s | (Sam, 5 Dec, word for word: "Have the triangle of dancers chevroning towards us rather than away and bring the third senator closer to the other two. The employees are facing us rather than looking at Jensen") the dancers' curve points away from us (the middle pair furthest): make it a chevron pointing towards us | - | none (a choice) | no critique | done (stills): middle pair nearest, ends furthest |
| 37 | 3 (new) | end of the last line | (Sam, 5 Dec, word for word: "for the end of the final It's the Most Wonderful Time, cut to the Oval Office scene from Mid-Terminal. Trump is sitting at his desk, and he's got large stacks of cash all around him. He is looking about at it with awe and wonder and Christmas joy. Jensen is perched, sat on the corner of the table, swinging his legs jovially and singing happily into the camera. Add random stacks of cash all about the space, and have it finish with Trump looking lovingly at Jensen.") a new shot 4 | - | - | - | staged: practice passed, staging still sent (scene-2 chat 5); moving next |
| 38 | 4 (practice) | the whole practice clip | (Sam, 5 Dec, on the perch practice clip, word for word: "There's a stray line above his collar but otherwise it's good, proceed") | - | - | - | fixed (5 Dec): the jacket's far collar wing, turned three-quarter, stuck up past the neck as a thin spike; fixed in the shared jacket drawing (and the film's copy), kittest far_collar_wing_turned; front and side unchanged |
| 39 | 4 | the staging still | (Sam, 5 Dec, word for word: "Hello. So we have a perfectly good Trump model from mid-terminal. You have used some of the old code for stand-in characters in the image above, and I was under the impression that we no longer had that code. So how were you able to find that?") | - | - | - | fixed (scene-2 chat 6): since the engine split (26 Nov) an older film's own head was never read; Trump's own face and torso are hung on the engine again (traitors_cast.hang, called by midterminal_cast), the engine refuses an older cast member who is not hung, and his drawing is pixel-identical with and without Huang-derful loaded, same as the posted film's frame (kittest borrowed_head_hung) |
| 40 | 4 | the staging still | (Sam, 5 Dec, word for word: "I think also the point is that we don't create any characters with that old plain stand-in code anymore. We've moved on from that. So I was hoping that the ability for you to even access that type of character creation had been removed and archived. At least a previous job had told me that had been accomplished.") | - | - | - | done (scene-2 chat 7): the fence is saved (body.stand_in_refused in body.head and plain_head_view); the old practice figures marked stand_in=True where defined (posegallery MODEL; patriots3 PATRIOT, GUNNER, LOADER; Ad-vanced Notice's ICE officers, finished films' casts); the 16 crashed kit tests pass (4 others red before the fence, for other films); kittest stand_in_fenced (a new person refused face-on and turned, a marked test figure drawn). To tell Sam: done. Was: in progress (scene-2 chat 6): FOUND: the one-route-kit job (20 Nov, notes/one-route-kit.md) froze every finished film's old code in saved copies and told Sam old kits were isolated, but it KEPT the plain stand-in head in body.py on purpose for tools' test figures, and it saw borrowed heads falling back to it (Blessed) and only named it. Fence BUILT, NOT YET SAVED: notes/learn/stand-in-fence/fence.patch (body.stand_in_refused in body.head and views_d.plain_head_view; only a figure marked stand_in=True may use it). Run on the 70 kit tests that reach the head: 16 crash because their practice figures (Model, Gunner, Loader, Patriot, ICE officer) use the stand-in (list: notes/learn/stand-in-fence/tests-that-crashed.txt). Next: mark those practice figures stand_in=True where they are defined (or give them kit heads), apply the patch, rerun, add kittest stand_in_fenced, then tell Sam |
| 41 | 4 | the staging still | (Sam, 5 Dec, word for word: "Please also note in the picture that you sent me, there is clipping where the money is sitting on chairs, and I need you to diagnose why clipping can still continue, as we have built so many clipping tools, and we should be done with clipping as a problem now.") | - | - | - | fixed in the tools (scene-2 chat 6): every set piece of the Oval Office and every cash stack named for the clipping check (27 things seen, 0 faults at 24.5 s); things resting on furniture stand on its measured top and wholly on it (sets.top_face, rest_faults: the old chair stack's 0.46 m is caught); rule 99 at the send (clipstamp.py; kittest clipstamp_send_refused) |
| 42 | 4 | the staging still | (Sam, 5 Dec, word for word: "I'd like you to put a bit more visual detail into the stacks of money as well. They're a bit rudimentary.") | - | - | - | done (scene-2 chat 7): each stack is one column per bundle footprint, a few bundles taller or shorter and a few mm off true (uneven tops), notes' edges, lines between bundles, a strap with its stripe on every bundle, the note's face on top; inside the stack's footprint, so the resting check is unchanged (0 faults). Was the plan: more detail on the cash (cash_parts): bundles that read as separate bricks, slightly uneven, each band printed, note edges and a hint of the note design on the faces; a close sheet at full size first |
| 43 | 4 | the staging still | (Sam, 5 Dec, word for word: "And make sure that the pictures behind Trump aren't just grey blocks of nothing.") | - | - | - | done (scene-2 chat 7): six pictures (golf green, gold tower, flag, sunset, mountain, White House; no faces) behind midterminal_set.FRAMED_PICTURES, on only in huangderful_s4 (Mid-Terminal unchanged). Was: the framed pictures on the credenza behind the desk are drawn as plain grey blocks (midterminal_set credenza_parts): give them frames and simple pictures (no real people's faces); Mid-Terminal is posted, so behind a switch on the set or checked that its posted frames do not change |
| 44 | 4 | Trump turned (a test drawing seen in the chat, scene-2 chat 6) | (Sam, 5 Dec, word for word: "Wtf", on the turned Trump with a square tan block of neck beside his jaw) | - | - | - | answered (Sam, 5 Dec, word for word: "I think in this particular shot we only need him front on, so we can work on his other poses in a different film that uses him. Otherwise, proceed."): Trump stays face-on in shot 4 (his look round with his eyes, not his head); his turned views are refused by the tool until a later film builds them. Was (a mistake): Trump's own face was only ever made facing front (Mid-Terminal never turned him); hung on the engine's turned-head route, the engine drew the neck for a turned head while his face stayed front-made, so the neck shows as a square block beside the jaw. Seen in the test before Sam saw it, not yet fixed. Fix in the tool: the neck follows the head it belongs to; a borrowed face turns only as far as its own drawing can; checked at full size before any picture goes |
| 45 | 2 | 13.8-20.6 s | (Sam, 5 Dec, on animatic 1, word for word: "Let's zoom in a bit on Jensen during scene 2") a closer view of Jensen through shot 2 | - | none (a choice) | no critique | done (Sam, 5 Dec, word for word: "Shot 2": read as option 2): lens 3.2, aim following him. Seen before sending (my look at animatic 2): in the big jump his near arm, flung out sideways while he is nearly side-on, crossed his face (16.7-16.9 s), plain once he was bigger; fixed: arms fore and aft with the legs (huangderful_s2 jump). Animatic 2 SENT 5 Dec (animations/drafts/huang-derful-animatic2.mp4). Was: options sent (scene-2 chat 7): the lens 2.2 -> 2.7 (1, my pick) or 3.2 (2), and the aim now follows Jensen (smoothed over 0.8 s, set low so he stands above the words; huangderful_s2 FOLLOW, AIM_Y, LEAD); sheet animations/huangderful/shot2-closer-options.jpg; waiting for Sam's number. Tool gap: staging.py does not know section 2's shots (huangderful SHOTS lists only shot 1), so it could not record the hold |
| 46 | 4 | 23.6-27.5 s | (Sam, 5 Dec, on animatic 1, word for word: "let's make sure scene 3 has the lyrics continuing below") the sing-along words and ball carry on under the Oval Office shot ("scene 3" is Sam's name for it) | - | none (shot 4's frames never went through the film's words step) | no critique | done (scene-2 chat 7): shot 4's frames go through HD.post like shots 1-3; the last line shows to 27.5 s |
| 47 | 4 | 23.6-27.5 s | (Sam, 5 Dec, word for word: "Trump's face -- let's go for mean spirited greed") Trump's face in shot 4: mean-spirited greed in place of awe, wonder and joy | - | none (a choice) | no critique | done (scene-2 chat 7): new for his face (midterminal_cast.trump_head smirk and crease, unset in Mid-Terminal): brows down and in, one cocked, inked lower edge and a crease between; eyes narrowed; a one-sided smirk baring a sliver of teeth; at the end the same eyes on Jensen over a closed, satisfied smirk (my pick for the brief's "lovingly", asked as question 2). Four faces tried at full size first (/tmp sheet) |
| 49 | 4 | 23.6-27.5 s | (Sam, 5 Dec, on question 2 and the shot 4 clip, word for word: "2. Y but please make his expressions more fluid as they move, and make sure his arms at on the table and he's really pleased with himself") Trump keeps the greedy smirk to the end; his faces blend smoothly into each other; forearms resting on the desk top; really pleased with himself (smug) | - | MOTION (faces switched in steps: the teeth on/off, the end look a cut at 26.35 s) | no critique | done (scene-2 chat 7): FACE_KEYS in huangderful_s4, every value eased (teeth an amount, not on/off), the smirk widening to 1.15 and the lids lowering as he turns to Jensen (smug); arms: the kit's resting forearm (sitting.arm_rest, rule 78), hands together on the desk top, elbows out at its back edge, painted again after the desk (trump_arms_item: the pixels that change with only the sleeve and skin colours). Seen: face-on, his forearms point at the lens, so mostly the hands show on the desk |
| 48 | - | - | (Sam, 5 Dec, word for word: "Gosh my singing is terrible" and "Continue work on animatic." and "Work on the film as mentioned.") | - | - | - | answered: notes 42 and 43 done this chat; the voice is Sam's own and stays (no change asked) |

Decisions made:
- The satire template's flat world cannot carry the 3D swoop: the film keeps nvidia_swoop.py and offers the template's handles to the checks (said to Sam).

Cost line (recorded every handover; shown to Sam only on a problem): film so far 26.77% of a week (2026-12-05)
