# Notes for Huang-derful (Christmas musical satire; one file, numbered; mark each done as it is fixed)

## Where things stand (the ONE handover, 15 lines at most)
- **Newest work:** branch claude/huangderful-next-section (also pushed to the main line). Scene 1's work is merged here and it says `source/nvidia_swoop.py` and `source/huangderful.py` are FREE again: section 2 may be built on the set (clip v7 of section 1 is still the scene-1 finishing chat's job, below).
- **Handover check (scene-2 chat 3 settled, 5 Dec):** (a) hair lines: not from the dome change (same faults with it off); long hair's front cap now inks only the hairline (`people_parts._hair_front`), the turned hair top and the ponytail ink only where they do not lie on the same hair (`turnhead._on_same_hair`, `poly_on_hair`): onepart clean for all; 13 hair/legs kittests pass. (b) CROTCH on the suits was the check misreading a jacket's front edge (the legs part at the hem): `castsheet.crotch_line` stops at a jacket's hem (a line across, or the jacket wider than the legs); note 8's saved picture still caught. (c) BUILD: still open, needs Sam's own word (question 5; an approval file may not be written for him). Seen, not fixed: Yan's ponytail turned side-on hangs over the side of her head, not from its back edge (`pony_edge`, set for crowds only).
- **Done (scene-2 chat 3, 5 Dec):** voice track found: `music/parody-chorus/parody-chorus-voice-only.m4a` (make `/tmp/w/out-voice.wav` with ffmpeg, see "Section 2 staging"); the plain-words check now reads captions on sent files, push notifications and question boxes before Sam sees them (`plainwords.py gate`, PreToolUse hook; kittest plain_words_captions_and_boxes; cost booked as process); section 2 staged in metres ("Section 2 staging"), board text for shots 2-3, acting list rows, brief rows 23-30, estimate (27% of a week for the film, told to Sam); acting notes sent and crowd variety offered.
- **Sam's answers to the section-2 plan (5 Dec, word for word: "1. 12 people 2. Y except for dancers. Keep them in synchronicity 3. Y 4. Y"):** 1 the staff crowd is 12 people (the eight plus four more); 2 crowd variety Y for the staff and senators; the dancers in shot 3 stay in time with each other (no off-beat timing, no closed eyes); 3 Y: the dancers in a gentle curve across the doorway in shot 3; 4 Y: test clips of the six new moves, then the animatic. 5 (5 Dec, word for word: "5. Y I think so. Maybe vary the clothing of the employees a bit"): Y to the seven women's body shapes (six dancers, Whitcombe), written into references/huangderful/NAME-build.json as approved; NEW REQUEST: vary the staff's clothing a bit more (to do before the test clips go to him).
- **Next (Opus, high), after his answers:** write his answers here first (his answer 4); practise the six NEW moves (skip, arms round two people, jump and landing, bow, cheering, slow dance) as short test clips (rule 8), then, once scene 1 merges, the board stills on the set (rule 11), then the animatic on his Y.
- **Sam's answers (5 Dec):** 1 Y: keep the true-skull bald heads for every film; 2 Y with a change: after "revered" the dancers' shot lasts about 3 s (20.6-23.6 s); 3 Y: plain-words check thorough (done this chat); 4 Y: every request Sam makes is written into the film's notes before the reply goes out.
- **Rules that bite next:** 8 (rehearsal clips), 11 (board), 74, 94, 14; plain-words examples: 13 saved "must fail" examples pass the check (bad-3 to bad-18, the automatic ones; found this chat, not caused by it; a tool job to look at).
- **Scene 1 now (5 Dec):** v11 SENT (glade is a half circle open to the path, snowwoman left of sign, yellow glass ball moved; waiting for Sam Y/N). Before that v10 SENT (glades each side, lamp posts at the sign removed, snowwoman left of sign; waiting for Sam Y/N). Before that v9 SENT (Sam on v8: forecourt groups designed as matched tree+presents+snowman each side, tree row regular, hat band fluffy; waiting for Sam Y/N). Before that v8 SENT (sign-top bow and lights removed, one Santa hat on the corner, solid wall behind the glass; waiting for Sam Y/N). Before that, clip v7 (`animations/drafts/huang-derful-section1-v7.mp4`) was made and SENT to Sam with the reply below; notes 22-25 fixed in the tools. Pop-in check on v7: 96 places (v6 on the same footing: 99); nothing new near the doorway, two tiny new spots (snow drift 5.7 s, sparkle on the sign 9.3 s) looked at and fine. Waiting for Sam's Y/N. `nvidia_swoop.py` and `huangderful.py` are FREE (merged to the main line). Tools: `order_flips`, `set_clashes` (refuses the render), `lines_in_front`.
- **Two chats, two scenes (Sam, 5 Dec: "Work on the rest of scene 1 in a different chat. Don't hand it over onto the chat that's working on scene 2, as it will have its own jobs"):** SCENE 1 chat (branch claude/huangderful-scene1): notes 22-25 on clip v6 (23: solid doors, Sam Y), clip v7, popcheck; it owns `source/nvidia_swoop.py` and `source/huangderful.py` until it says merged. SCENE 2 chat (session_01J1JB7XfrCm5iBYfUPcCzoE, branch claude/huangderful-next-section): note 26, the cast fixes and hunt 2, section 2's staging; it builds section 2 on the set only after merging scene 1's work.
- **Needs Sam:** the Hook Text (his).
- **Read:** guides/job-packs.md Plan pack (then Build); `guides/acting-set.md`.
- **Branches named, not merged (other jobs' logs and settings, each merges its own):** wizardly-fermi-27yl91, optimistic-hopper-u0w6tg, r16-floor-all, r16-floor-deny, trusting-babbage-a1n892, festive-archimedes-c2uemp, lucid-archimedes-z91suc; claude/huangderful-scene1 (live, scene 1).
- **For Claude:** set and camera `source/nvidia_swoop.py`, film `source/huangderful.py` (free, scene 1 merged cd307c5). Set checks to use: `order_flips`, `set_clashes` (clip_check refuses on it), `lines_in_front`; `acting._arm` keeps a 26-degree elbow minimum. Scene 2 uses the turned hat `source/santa_hat.py`; scene 1 keeps its own. Cast sheet for section 2: `people.sheet('huangderful', OUT, cast={...}, crowd=8)`.

## Reply for Sam (send with the clip; plain words checked)
Clip version 7 of the opening scene is below: save it to Photos from the chat.

22: fixed – Jensen keeps his hat and his run the whole way. His arm was bending too tight for the drawing to allow, and the code quietly swapped in a plain figure. The arm tool now can't bend that far, and any drawing fault now stops the clip instead of hiding.
23: fixed – the doors are solid blue glass; the hall inside shows only once they open. His entrance is unchanged.
24: fixed – the bushes were planted inside the snow drifts, so the picture couldn't decide which was in front. Bushes moved a little out from the wall, drifts moved about two metres forward. A new check now refuses to make a clip if any scenery stands inside other scenery.
Added: the big drifts sit a little further from the glass.
25: fixed – the red tinsel stays whole. It was being judged as behind the post it hangs on; the drawing now tests exactly which is in front.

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
| 21 | Planning: the acting list, one row per line (rule 74) | done |
| 22 | Planning: the film's code opens with its MAP (rule 61) | done |
| 23 | Section 2 (Sam, 4 Dec): seen from the side of the boulevard, Jensen skips merrily down it as the snow falls | planned (shot 2) |
| 24 | Section 2: displeased senators by the boulevard; he skips between them and happily puts his arms round them for their part of the line | planned (shot 2, 14.3-16.4 s) |
| 25 | Section 2: a big theatrical jump forward on to a large cheering crowd of his staff (the news photos of his return) | planned (shot 2, 16.4-18.0 s) |
| 26 | Section 2: he leaps in front of them and bows majestically, turned so the camera sees the whole move (not side on) | planned (shot 2, 18.0-19.1 s, turned 35 degrees to us) |
| 27 | Section 2: "revered": arms up, eyes up to the sky | planned (shot 2, 19.1-20.6 s) |
| 28 | Section 2: cut to the dancers in a new soulful Christmassy dance on the choir's "ah" (Sam's answer 2: about 3 s, 20.6-23.6 s) | planned (shot 3) |
| 29 | Section 2: the senators and the staff keep their eyes on Jensen all the time | planned (eye targets on Jensen every frame) |
| 30 | Section 2: camera beside the boulevard, one long sideways move (Sam Y, 5 Dec) | planned (shot 2) |

## Shots and the acting list (rule 74; feelings and gestures from guides/acting-set.md)
| line | who | shot and why | face | body | lands on |
|---|---|---|---|---|---|
| 1 "It's the most Huang-derful time of the year" | Jensen | 1: one long move: the swoop to the doors, then in to about 2.8 m (Sam: closer) | proud, big all through (the set's broadest smile, smiling eyes); sings smiling; brows lift on the held note | strides out of the doors, arms tuck then fling wide | "most" (7.2 s) |
| 1 | Jensen | 1 | proud, big | the set's hand to chest, small bow and head tilt (it is his own name) | "Huang-derful" (7.95 s) |
| 1 | Jensen | 1 | proud, big; looks along his left arm | plants; left arm sweeps up and out, presenting | "time" (8.8 s) |
| 1 | Jensen | 1 | proud, big | arms gather in and down, a small dip (the wind-up) | "of the" (10 s) |
| 1 | Jensen | 1 | proud, big, brows up, head back | both arms up into a big V, chest up, hands shimmer on the held note, then down to a wide finish | "year" (10.7-11.75 s) |
| 1 | six dancers | 1 | proud, big or nearly (each her own), small open smile | the routine on the beat, a sway from the feet each beat; arms burst up as the doors open; Mei and Yan turn to watch Jensen arrive (7.3-9.4 s) | each beat; the doors (6.5 s) |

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

## Next line (Sam, 4 Dec: plan only; do not build until section 1 has been through the whole process)
- Seen from the side of the boulevard; Jensen merrily skips down it as the snow falls.
- On the senators line: a group of displeased (Sam: "angry, or at least displeased") American senators by the boulevard; he skips between them and happily puts his arms round them, lasting the senators' part of the line.
- Then a big theatrical jump forward; we move on to a large cheering crowd of his employees (reference: the photos of his cheering employees from when he was reinstated as NVIDIA's boss last week).
- He leaps theatrically in front of them and does a majestic bow, angled so the camera still sees his whole movement (not fully side on).
- "revered": he raises his arms theatrically, eyes up to the sky.
- Cut to the Chinese ladies dancing in a new soulful Christmassy way on the music's "ding dong" and angelic "ah".
- The senators and the employees keep their eyes on Jensen all the time.

## Section 2 staging (5 Dec plan; metres in the set: doors at z 0, red carpet x -2.6..2.6, grey edges to 3.6, lamp posts x 7.4 at z 10, 18, 26)
Voice times: the film jumps from voice 12.3 to 13.8 (the cut between sections); shot 2 runs 13.8-20.6 s, shot 3 20.6-23.6 s.
- **As built for the test clip (5 Dec, `source/huangderful_s2.py`; the numbers there win over the plan below):** camera x -5.5, 1.45 m up, aimed back 2 m along the carpet, lens 2.2 x the set's (people bigger); senators Barlow (1.0, 7.2), Dunmore (1.0, 8.5), Whitcombe (1.7, 9.9); Jensen goes behind Barlow into the gap and out to the side before the jump (the clip check found him walking through both); the staff 12 (Sam), clothes varied (Sam); shot 3 lens 1.4 x, the dancers in a curve x -1.75..1.75. Kit limits met: a head thrown back lifts off the neck past nod -3 (eyes up only on "revered"); `figure.HAND` has no 'grip' (falls back).
- **Shot 2 (6.8 s), one unbroken sideways move (Sam Y):** camera on the sign's side of the carpet (x -5.0, 1.6 m up),
  2.5 m ahead of Jensen along the carpet, aimed back across it at him (about 20-30 degrees back towards the doors), so
  he is seen three-quarter from the front and moves left to right; it slides from z 8.5 to z 19.0 (eased in and out,
  about 1.5 m/s), slowing to a stop on "revered". Behind him at the start: the doors and the six dancers.
- Jensen: (0, 6.0) at 13.8 (section 1's place), skips +z; between Barlow (1.0, 9.4) and Dunmore (1.0, 10.5) at 14.3,
  arms round both to 15.9; run-up to (0.2, 11.5) at 16.4; jump to (0, 14.0), lands 17.0; skips to (0, 15.4) by 17.8;
  small leap to (-0.2, 16.3) at 18.4; bow 18.4-19.1 facing +z turned 35 degrees to the camera; "revered" 19.1-20.6.
- Senators on the far half of the carpet in a row: Barlow (1.0, 9.4), Dunmore (1.0, 10.5), Whitcombe (1.6, 12.4).
- Staff: a deep bank on the far side, x 1.6 to 5.5, z 13 to 21, three staggered rows, facing the carpet and turned to
  Jensen. Eight cast-sheet members plus the crowd tool for the rest (number: Sam's question).
- **Shot 3 (3.0 s):** cut to the six dancers in a gentle arc across the doorway (z 2 to 3.5), camera in front at 1.6 m,
  about 5 m back, a slow push in (0.3 m/s, eased). Jensen is not in this shot (he is down the carpet); his voice sings
  line 3 over it; the sing-along words carry on. The choir's "ding dong" (25.3 s) falls after this shot ends.
- Needs from scene 1's work: its set and film files (merge first). Voice: `music/parody-chorus/parody-chorus-voice-only.m4a`
  is the voice track (`ffmpeg -i ... -ac 1 -ar 44100 /tmp/w/out-voice.wav`); loudness checked against the word times.

## References as checklists (guides/satire.md)
| reference | what it shows | ours matches? |
|---|------|------|
| Jensen Huang (house face, earlier film "huang") | silver swept hair, half-rim glasses, black leather jacket | yes (passed in the earlier film) |
| the staff cheering his return (references/huangderful/lobby-return, news, 23-24 Nov 2026) | packed lobby and balconies; dark hoodies and jackets, green and cream jumpers, pale and dark jeans, white trainers; phones held up, clapping; pale stone floor, white cable rails, warm wood slats, dark grey bands, light strips | section 2 crowd: clothes yes; hall: compare with lobby() |
| the 3 Dec 2026 Senate hearing room (references/huangderful/hearing) | dark navy and charcoal suits, white and pale blue shirts, plain blue, purple and red ties, grey and white hair, thin glasses; an older woman with a silver bob in a black jacket over a white top | senators: yes in colours; Whitcombe's cut fails (critique) |

## Exceptions (rule 13)
| check | who | why | looked at full size (sheet, panel) |
|---|---|---|---|

## Notes
| # | shot | time | note | line | should have caught | critique saw it? | status |
|---|------|------|------|------|--------------------|------------------|--------|
| 1 | all | - | check the acting guides are used; nothing else until they are | - | ACTING (rule 74 check passed with no list: film outside the process) | no critique | done: acting set wired in (faces, gestures, timing), acting list written and sent |
| 2 | 1 | 0-12 s | boulevard clear of everything but little tufts of snow | - | none | no critique | choice: done |
| 3 | 1 | 0-12 s | candy canes placed strangely | - | none | no critique | done: a matched pair framing the doors; new kind |
| 4 | 1 | 8-12 s | closer to Jensen and the dancers | - | none | no critique | choice: done (tighter V of dancers, camera ends 2.8 m from Jensen) |
| 5 | 1 | 6.5-12 s | Jensen not looking entirely happy | - | none | no critique | done: the singing mouths ignored the smile (a round "oh" read as surprise): a smiling face now sings smiling (mouths.py, actingset.feeling marks it); new kind |
| 6 | 1 | 0-12 s | dancers: a bit more smile, more sway | - | none | no critique | choice: done |
| 7 | 1 | 12 s | stop the cut after Jensen's first line | - | none | no critique | choice: done |
| 8 | 1 | 6.5-12 s | Jensen acts as a musical's leading man, never static | - | ACTING | no critique | done: beat-by-beat moves from the acting set; new kind |
| 9 | 1 | 0-6 s | flat cardboard cut-outs show as the camera passes | - | none | no critique | done: round things (trunks, tree cones, bushes, hats) turn to face the camera; boxes closed; cars windows and wheels both sides; new kind |
| 10 | 1 | 0-6 s | boulevard changes colour red to grey | - | none | no critique | done: flat ground pieces draw lowest first (render), never by depth alone; red with grey paving edges; new kind |
| 11 | 1 | 6.5-8 s | Jensen clips through the boulevard | - | AUDIT / clipcheck (never ran: film outside the process) | no critique | done: he walked through a snowdrift across the path; drift gone; `clip_faults` checks every frame and the render refuses to start while anyone stands in scenery (it also found the ledge at the doors and a snow clump under a dancer); new kind |
| 12 | all | - | the film must follow the whole satire process | - | none | no critique | done this chat: begun, notes on template, acting list, board, pre-flight, animatic offer |
| 13 | 1 | 6.5-12 s | everyone uses the same largest nose; doesn't help the dancers' beauty | - | none | no critique | done: the kit now has five noses (full, small, button, straight, snub; people file "nose: small"); each dancer her own; new kind |
| 14 | 1 | 0-12 s | snow on the boulevard as real clumps, not flat white patches | - | none | no critique | choice: done (little mounds, solid from every side) |
| 15 | 1 | 0-12 s | lots of pop-in: details appear at certain points; rendering not consistent through the clip | - | RENDER (people drawn by three different routes by size and sway; stars on snowflakes switch on and off; snow mounds vanish when any point passes the near plane) | no critique | partly done (v4): people now one route, stars fade, snow lumps trimmed; building and doorway pop-in (note 18) NOT yet found. Earlier plan: ONE route for every person (sway tile always, far people at the same detail and turn), stars fade smoothly, near flakes fade, mounds clipped not dropped; then a flicker test over the clip (blockwise middle-frame test in /tmp/w) |
| 16 | 1 | 6.5-12 s | Jensen's Christmas hat is drawn in front of his hair but does not cover it | - | none (hat is a small shape at a fixed offset, narrower than the hair) | no critique | done (v4): hat redrawn after measuring a real photo (snug, thick curved band, short crown, side pompom); Sam called two earlier drawings a lump and wrong; new kind of fault: shapes drawn from imagination, not a reference |
| 17 | 1 | 8-12 s | bring Jensen and the dancers up closer still, or sweep the camera in even more (noses fine) | - | none | no critique | choice: open (framing note: staging.py restage done, 2-3 numbered framings go to Sam first) |
| 27 | 2 | 14.55-15.95 s | (Sam, 5 Dec, a still of Barlow's lapel: "What's the hole in our process that would allow a clip like this to still happen") Jensen's left hand floats on Barlow's chest all through the hug | - | CONTACT (no tool: the hands were pasted over by the scene's own code; test clips pass no send check; seen once as "odd" and not settled) | no critique | done (5 Dec): the touching tool (rule 98) places both hands on the senators' drawn far shoulders and refuses a miss (it refused the old staging: out of reach, and the senators not swaying with him: both fixed: they are drawn in close, sway with him, step back as he lets go); touch sheet looked at full size; test clip 2. Sam, 5 Dec: "Do you think a broader 'characters touching' tool is a better fix? So it can adapt to any situation." Sam's answers (5 Dec, word for word: "YY And it would need to advise me when it is time to learn something new."): 7 Y build it; 8 Y the standing rule; NEW REQUEST: the touching tool tells Sam plainly when a touch asked for is beyond it and something new must be learned (never fakes it). Offered as question 7: one touching tool for every case (hand on shoulder, arm round, handshake, pat, holding hands, a push), placed on the other person's own drawing each frame, refusing a hand not on its spot; was: questions 7 (a hand-on-shoulder tool that refuses a hand not touching) and 8 (every touch looked at full size before a clip goes) |
| 28 | 2 | 13.8-20.6 s | (Sam, 5 Dec, word for word: "Before we do anything, I'd like this scene to 180, so it's happening facing the other direction.") Turn scene 2 round 180 degrees | - | none (a choice) | no critique | done (Sam gave notes on the turned stills, so taken as his Y): read as the camera on the other side of the carpet, everything mirrored across it (the background becomes the open campus and the big NVIDIA sign, not the glass building; Jensen travels right to left); a still sent to confirm before the clip |
| 29 | 3 | 20.6-23.6 s | (Sam, 5 Dec, word for word: "Have the triangle of dancers chevroning towards us rather than away and bring the third senator closer to the other two. The employees are facing us rather than looking at Jensen") the dancers' curve points away from us (the middle pair furthest): make it a chevron pointing towards us | - | none (a choice) | no critique | done (stills): middle pair nearest, ends furthest |
| 30 | 2 | 13.8-20.6 s | (same message) Whitcombe, the third senator, closer to the other two | - | none (a choice) | no critique | done (stills): Whitcombe at (1.3, 9.5), beside them |
| 31 | 2 | 16.4-20.6 s | (same message) the staff face us instead of looking at Jensen | - | ACTING (a turn toward someone beside the line of sight snaps to the front view: facing him reads as facing us) | no critique | done (stills): `look_at` turns the body at least three-quarter towards him, head and eyes the rest (staff and senators) |
| 32 | 2 | 18.4-19.1 s | (Sam, 5 Dec, word for word, with a still: "Jensen bow detaches from body. Would you need to learn bows for our shared kit?") in the bow the jacket swings off the trousers at the hips | - | POSE (views.leaned tips the upper body as one flat piece about the hips; built for small leans; no check on a deep one) | no critique | partly done: Sam, 5 Dec, question 9: "Y". Kit: `moves.bow(sp, deg)` (hips back BOW_BACK 0.12 m at 45 degrees, measured from notes/learn/bow/refs/02; legs straight; j['bend'] keeps the hem on the legs: `views_c.Lean(hem=True)`, HEM_FOLLOW). Side-on: right. Three-quarter: the head breaks past a nod of about 10 (the kit has no head tipped down or up: same limit as "revered"); question 10 to Sam: learn head tilt up and down |

Decisions made:
- The satire template's flat world cannot carry the 3D swoop: the film keeps nvidia_swoop.py and offers the template's handles to the checks (said to Sam).

## History (before the film process)
### Sam's notes, 4 Dec, as first written
1. **FIRST: check whether the acting guides just built (guides/acting-set.md, source/actingset.py, rule 74 "acting notes") are really implemented in this project, and do NOT proceed with anything else until they are.** Report to Sam in plain words what was found.
2. The boulevard (the path) to the building: keep it clear of everything except little tufts of snow. Remove the red carpet, candy canes, lamp posts, snowmen, presents from the path.
3. The red-and-white candy canes are placed strangely: re-place them sensibly (not scattered/pole-like) or drop them.
4. Camera: get closer to Jensen and the dancers; they are a bit far away in the final shot.
5. Jensen (Huang) isn't looking entirely happy: make him clearly happy, joyful, Christmassy at all times.
6. The six dancers: a bit more of a smile; a bit more sway, swaying back and forth.
7. Stop the cut at the end of Jensen's first line (after "year", about 11.7 s); Sam will do something else after.
8. Jensen is ACTING (not dancing): even coming out with arms wide he must not be static; he plays the leading man in a musical (use the acting guides).
Earlier standing asks: 2D inked satire look; California (grass patches among snow); NVIDIA logo big above doors; camera at the dancers' eye level (done); title "Huang-derful".

### More notes from Sam, 4 Dec (same round; add to the list above)
9. Some assets, when the camera goes past them, show they are flat 2D cardboard cutouts (palms, bushes, cars, baubles, tree tiers, sign pieces seen from the side). Either make them truly 3-dimensional (solid, drawn from every side) or reposition them so the camera never reveals it. Go through the cut FRAME BY FRAME when fixing (check the swoop's whole path, not just a few stills).
10. The boulevard changes colour as the camera sweeps in (red to grey): fix it (likely draw-order of the flat ground pieces in `source/nvidia_swoop.py`; the path and carpet decals sort by depth and swap). Final look: the boulevard is RED like a red carpet leading up to the doors, with small grey edges one paving tile wide on each side. Nothing else on it except little tufts of snow (this replaces the old gold-edged carpet; note 2 still holds: keep it clear).
11. Jensen physically CLIPS THROUGH the boulevard (his legs/feet sink into or cross the flat path/carpet pieces, because the path is a stack of flat ground decals drawn by depth, and he is drawn as a flat cut-out at one depth). The project's clipping tools (audit.py rule 5 collision test, clipcheck.py, "nothing flips from in front to behind within a shot" rule 57) should have stopped this and did not. INVESTIGATE WHY it was not caught: the Huang-derful code (source/huangderful.py, source/nvidia_swoop.py) was built outside the film pipeline, so no pre-flight or clip check ever ran on it. Find out which checks should have applied, wire them in, and fix the tool (not just this picture) so a person can never sink into or cross a ground piece again (rule 2: the tools hold the limits; rule 6: a note given twice means the first fix went into a picture, not a tool). Tell Sam in plain words what you found.
12. **This film is a satire film and must follow ALL the standard satire-film guidance** (Sam, 4 Dec: "this film should definitely have been built in the usual film process"). It was not: the first sections were built outside the pipeline. The new chat must run the film through the normal process: CLAUDE.md, guides/film-quality-rules.md, guides/job-packs.md (Plan, Build, Notes round, Checks and animatic packs), guides/satire.md, guides/preflight.md, `kitfilm.py begin huangderful`, notes from notes/_template.md, the acting list sent to Sam (rule 74), crowd variety offered to Sam (rule 94), the board (rule 11), cast sheet and critiques (rule 89), pre-flight and animatic before any final. Re-do or re-check the existing section 1 through those gates; treat the current cut as a rough draft only.

Screenplay and title: given 04 Dec 2026 (the film's start: kit tests, rule 90)


Screenplay and title: given 04 Dec 2026 (the film's start: kit tests, rule 90)

## Kit found at the start
(kitfilm begin, 04 Dec: the catalogue's best rows per brief line; the face tool per real person filed under references/faces; a row is KNOWN only once a person checks it)
- no brief checklist in the notes yet: write it, then `python3 source/kitfilm.py lookups huangderful`

## Kit found at the start
(kitfilm begin, 04 Dec: the catalogue's best rows per brief line; the face tool per real person filed under references/faces; a row is KNOWN only once a person checks it)
- "2D inked satire look": inked satire: nothing fits: build new, and say so
- "California: patches of grass among the snow": patches: nothing fits: build new, and say so; grass among: nothing fits: build new, and say so; snow: nothing fits: build new, and say so
- "NVIDIA logo big above the doors": nvidia logo big: Water burst when a big body breaks the surface, flat house style, in m [`source/flying_whales_fx.py` (`burst_parts`, `draw]; doors: nothing fits: build new, and say so
- "the camera at the dancers' eye level at the end": dancers eye level: The fresh-eye critique (rule 89): a pack for a NEW helper (cold look,  [`source/critique.py` (`pack`, `record`, `false`, `]
- "title "Huang-derful"": title: nothing fits: build new, and say so
- "the camera swoops down to the NVIDIA doors; the doors burst open as th": doors burst open: Oval Office moves (MidTerminal): a door that swings open onto a corrid [`source/midterminal_moves.py` (`door_items`, `door]; swoops: nothing fits: build new, and say so; nvidia doors: nothing fits: build new, and say so; singing starts: nothing fits: build new, and say so
- "six invented Chinese dancers in red, dancing": invented: nothing fits: build new, and say so; dancers: nothing fits: build new, and say so; red: nothing fits: build new, and say so; dancing: nothing fits: build new, and say so
- "Jensen steps out and sings the parody's first line; sing-along words w": jensen steps: Jensen Huang (NVIDIA): silver swept-back hair, half-rim glasses, broad [`story/huang-people.txt`, facehouse CAST 'huang']; sing-along words: Word times from Sam's takes (speech-to-text; Open Wounds chat 29, 26 N [`source/words.py` (`times`, `text`, `track`, `at_w]; sings: nothing fits: build new, and say so; parody first: nothing fits: build new, and say so
- "note 2: the boulevard clear of everything but little tufts of snow": little tufts: A dark sleeve of the jacket's own cloth lifted a little so an arm swin [`views.py` (`sleeve_colour`, `DARK_SLEEVE_LIFT`)]; note: One note's round in one command: checks, `--span` clip, sheet, save; o [`source/round.py FILM T0 T1 -m "note"`]; boulevard clear: nothing fits: build new, and say so; everything: nothing fits: build new, and say so
- "note 3: candy canes placed sensibly": note: One note's round in one command: checks, `--span` clip, sheet, save; o [`source/round.py FILM T0 T1 -m "note"`]; candy canes placed sensibly: nothing fits: build new, and say so
- "note 4: closer to Jensen and the dancers": jensen: Jensen Huang (NVIDIA): silver swept-back hair, half-rim glasses, broad [`story/huang-people.txt`, facehouse CAST 'huang']; note: One note's round in one command: checks, `--span` clip, sheet, save; o [`source/round.py FILM T0 T1 -m "note"`]; closer: nothing fits: build new, and say so; dancers: nothing fits: build new, and say so
- "note 5: Jensen clearly happy at all times": jensen: Jensen Huang (NVIDIA): silver swept-back hair, half-rim glasses, broad [`story/huang-people.txt`, facehouse CAST 'huang']; times: Word times from Sam's takes (speech-to-text; Open Wounds chat 29, 26 N [`source/words.py` (`times`, `text`, `track`, `at_w]; note: One note's round in one command: checks, `--span` clip, sheet, save; o [`source/round.py FILM T0 T1 -m "note"`]
- "note 6: dancers smile more and sway back and forth": note: One note's round in one command: checks, `--span` clip, sheet, save; o [`source/round.py FILM T0 T1 -m "note"`]; dancers: nothing fits: build new, and say so; more: nothing fits: build new, and say so
- "note 7: stop at the end of Jensen's first line": jensen first: Jensen Huang (NVIDIA): silver swept-back hair, half-rim glasses, broad [`story/huang-people.txt`, facehouse CAST 'huang']; note: One note's round in one command: checks, `--span` clip, sheet, save; o [`source/round.py FILM T0 T1 -m "note"`]; stop: nothing fits: build new, and say so
- "note 8: Jensen acts like a musical's leading man, never static": jensen acts: Jensen Huang (NVIDIA): silver swept-back hair, half-rim glasses, broad [`story/huang-people.txt`, facehouse CAST 'huang']; note: One note's round in one command: checks, `--span` clip, sheet, save; o [`source/round.py FILM T0 T1 -m "note"`]; musical leading man: People from a description (the people kit; ranking item 4, 14 Nov; APP [`source/people.py` (`parse`, `load`, `crowds`, `cr]; never static: nothing fits: build new, and say so
- "note 9: no flat cardboard cut-outs as the camera passes": note: One note's round in one command: checks, `--span` clip, sheet, save; o [`source/round.py FILM T0 T1 -m "note"`]; flat cardboard cut-outs: White House north front, flat painting for one locked camera (Islamoco [`source/islamocommunism_set.py` (`paint(t)`; `SHIF]; passes: nothing fits: build new, and say so
- "note 10: boulevard red like a red carpet up to the doors, one grey pav": red carpet: Oval Office redressed Islamic-communist (Islamocommunism): the film's  [`source/islamocommunism_office.py` (import instead]; colour change: People from a description (the people kit; ranking item 4, 14 Nov; APP [`source/people.py` (`parse`, `load`, `crowds`, `cr]; note: One note's round in one command: checks, `--span` clip, sheet, save; o [`source/round.py FILM T0 T1 -m "note"`]; boulevard red: nothing fits: build new, and say so
- "note 11: nobody walks through scenery (a tool, not a picture)": nobody walks: Moves from the acting list (the moves kit; ranking item 7, 14 Nov; APP [`source/acting.py` (`parse`, `load`, `pose`, `face]; note: One note's round in one command: checks, `--span` clip, sheet, save; o [`source/round.py FILM T0 T1 -m "note"`]; scenery: nothing fits: build new, and say so
- "note 13: smaller, different noses for the dancers": note: One note's round in one command: checks, `--span` clip, sheet, save; o [`source/round.py FILM T0 T1 -m "note"`]; smaller: nothing fits: build new, and say so; different noses: nothing fits: build new, and say so; dancers: nothing fits: build new, and say so
- "note 14: real clumps of snow on the boulevard": real clumps: People from a description (the people kit; ranking item 4, 14 Nov; APP [`source/people.py` (`parse`, `load`, `crowds`, `cr]; note: One note's round in one command: checks, `--span` clip, sheet, save; o [`source/round.py FILM T0 T1 -m "note"`]; snow: nothing fits: build new, and say so; boulevard: nothing fits: build new, and say so
- huang: Sam's pick is on file (references/faces/huang/pick): KNOWN

| 18 | 1 | 0-8 s | NVIDIA building and doorway details pop in as the camera approaches | - | RENDER | no critique | found 5 Dec (frames 140-148): the 78 m plinth sorted by one average depth swaps with the snow drifts; fix sent to the first chat as a patch (long boxes split into lengths). Before: frames checked by eye (rows of the facade, porch, doorway) and a flicker test, neither pinned the piece. Would unstick it: a count of every drawn piece per frame (names that appear or vanish between frames) added to the set code, or a frame-pair compare at full size on the facade |
| 19 | 1 | 0-12 s | door decorations jump in front of and behind the door; the door leads nowhere (should open into the entrance hall from the news pictures of his return as boss; decorations on the door move with it, space behind revealed) | - | RENDER (a 2 m 'pull forward' fudge on wall decorations; flat painted doorway) | no critique | done in v5: three fixed draw layers (hall, wall, in front); a real hall behind the doors (atrium, balconies, tree, desk, glass doors); wreaths ride on each door leaf. OPEN: the repo has no photos of that lobby; the hall is built from news text. Ask Sam to send the lobby photos, then match |
| 20 | all | - | bald heads far too large ("ostrich eggs"): hair adds volume; the hair was deleted and replaced with skull (Sam, 5 Dec; given before, 16 Nov) | - | none (the 16 Nov fix was a switch on for one film only) | no critique | done: `people_parts.TRUE_SKULL` on for every film; measured on a real bald head (crown to eyes about equals eyes to chin): before 1.15, now 0.9; sheet notes/sheets/huangderful-bald-heads.png sent; the kit's saved people picture redrawn (a meant change: kitsaved make people). Rule 6: the first fix went into one film, not the kit |

| 21 | 1 | 0-12 s | (Sam on v5) zoom in a little closer so it ends on a perfect triangle of Jensen and the dancers; clipping at the sign (lamp pole through the plinth, ribbed drift); numerous pop-ins right of the door during the sweep in; people small beside the doors; build a tool that spots pop-ins | - | RENDER (long polygons sorted by mean depth; a lamp post stood in the sign's footprint; drifts were cages of flat wedges; doorway 3.8 x 3.2 m) | no critique | done in v6: long faces cut into panels (`split_long`), sign moved clear of the lamps, drifts made solid mounds, doorway 2.3 x 2.6 m, camera ends 2.4 m from Jensen, dancers on two straight 35-degree edges (perfect triangle); `source/popcheck.py` v1 (flow-based; found the title card cutting in hard at 1.0 s). Tool v2 idea: an engine-side check that logs draw-order flips between overlapping pieces |
| 22 | 1 | 0-12 s | (Sam on v5/v6) cursive handwritten title with mistletoe at each end; soft fade in (the old title cut in hard) | - | none (choice) | no critique | done in v6: Pinyon Script title, Caveat subtitle, mistletoe sprigs, fades over 0.7 s. Santa hat is now a HEAD PROP (`santa_prop`), found by the section-2 chat: the old one slid over his eyes when he tipped his head back. popcheck v1 is noisy on swaying people (85 places on v6, mostly people and the 6.5 s door burst); its next step: ignore regions inside a person's box |
| 22 | 1 | 7.5-7.9 s | Jensen stands hatless, arms down, in the middle of the run (Sam, frame at 0:07 of v6): "bad code slipped through" | - | RENDER/TOOLS: `person_item` catches any kit error and silently draws a plain standing figure with no hat; the kit's figure check fails at 7.83 s ("R arm: elbow folded tighter than 25 degrees", the hand-to-chest gesture) | no critique | done (scene-1 chat, 5 Dec): the arm tool (`acting._arm`) now keeps a blended hand at least a 26-degree elbow's reach from the shoulder, so it can no longer fold past the figure check (frames 235, 236, 278 failed; now none of 190-369); the silent fallback in `person_item` is gone, so a kit error stops the render. Tool: the arm tool can no longer draw it (kit test `arm_never_folds_past_check`). Clip v7 sent |
| 23 | 1 | 0-8 s | the doors are see-through but we do not see Jensen until he comes through them (Sam): either see-through AND he runs up to the door from the inside, or not see-through | - | none (choice) | no critique | done (scene-1 chat, 5 Dec): door leaves solid glass-blue; the hall shows only once they open; his entrance unchanged. Choice. Clip v7 sent |
| 24 | 1 | 3-5 s | left side of the doorway: the lamp post, the snow drift and the green bush fight for order as we zoom in (pop-in and clipping) | - | RENDER: draw order by one depth number per piece; mounds and bushes (cards) use their centre only | no critique | done (scene-1 chat, 5 Dec): cause found with a new finder (`nvidia_swoop.order_flips`: lists every two overlapping pieces whose drawing order swaps between frames): the bushes at the foot of the glass were planted INSIDE the snow drifts and against the stone ledge, so no drawing order is right. Bushes moved 0.5 m out from the wall, the four big drifts about 2 m forward. Check: `set_clashes` (scenery standing in scenery) now refuses the render, as the people clip check does. Clip v7 sent. Added: drifts sit a little further from the glass |
| 25 | 1 | 3-6 s | right side of the doorway: the red tinsel loses its middle section, then reappears | - | RENDER: a tinsel is one long line sorted by its mean depth, so part of it is drawn behind the column and then in front | no critique | done (scene-1 chat, 5 Dec): every long line is cut into runs under 1 m (`split_long`); the tinsel still broke into dashes because it hangs 5 cm in front of a column whose faces sort by their middles, so the drawing tool now tests exactly: a line piece wholly on the camera's side of a face it overlaps is drawn after it (`lines_in_front`). Tool: the set's drawing can no longer put a hung line behind its own wall. Clip v7 sent |
| 26 | all | - | (Sam, 5 Dec, on the bald-heads sheet) the hair at each side of a bald or thinning head rises too high by the temples and looks like little devil horns; otherwise "really good" | - | none | no critique | fixed (5 Dec, scene-2 chat): a mistake. Tool: `people_parts._bare_side` draws every bald or thinning head's side hair, and can no longer draw it above the ear's top (the brow row) or hooked in over the temple; before/after sent |

Cost line (recorded every handover; shown to Sam only on a problem): film so far 10.48% of a week (2026-12-04)
