# Notes for Huang-derful (Christmas musical satire; one file, numbered; mark each done as it is fixed)

## Where things stand (the ONE handover, 15 lines at most)
- **Rules that bite next:** 74 (acting list sent), 94 (crowd variety), 11 (shot board), 89 (cast sheet critique), 14 (brief ticked before the animatic).
- **Done:** section 1 (first chorus line, ends after "year" at 12.3 s) through round 1 notes 1-15; the film started in the usual process this chat (4 Dec): notes on the template, the acting set wired in, the clip check, pre-flight handles on the film's code.
- **Spent against the estimate:** no estimate was made before section 1 was built (built outside the process); this round is measured in the ledger.
- **Next (Opus, high; Sam 4 Dec: begin the NEXT SECTION, chat 2 of this round):** section 1 clip is now v6 (`animations/drafts/huang-derful-section1-v6.mp4`, sent to Sam; v5 before it) was sent; Sam has not yet said Y/N to it. Open items on section 1: note 17 "closer still" (send 2-3 numbered framings first: `staging.py options huangderful 1 ...`), note 18 (building pop-in: the draw-order fix in v5 may have cured it; look again), the lobby photos (ask Sam to send them in the chat; the hall is built from news text only: `lobby()` in `source/nvidia_swoop.py`). Then plan section 2 from "Next line" below: staging, cast sheet (3 senators, invented employees) with critique (rule 89), pre-flight, animatic offer. Render recipe for a clip: `mkdir -p /tmp/w/cut /tmp/w && ffmpeg -y -i music/parody-chorus/parody-chorus-voice-only.m4a -ac 1 -ar 44100 /tmp/w/out-voice.wav; python3 source/huangderful.py /tmp/w/cut 30 12.3` (MAKE the output folder first; about 8 min, background), join with the ffmpeg line in the v3 notes. Hat: `santa_hat` was redrawn from a real photo (fix the drawing by measuring a reference, not by guessing).
- **Needs Sam:** the Hook Text (his, rule 75); questions in the latest reply.
- **Read:** guides/job-packs.md Plan pack; guides/satire.md "The acting list"; guides/acting-set.md.
- **Lost / Added:** porch roof shallower and lower (the big logo shows from the close camera); boulevard narrower (red 5.2 m); every dancer a "soft" (young) face.
- **Open rule requests:** none.
- **For Claude:** set and camera `source/nvidia_swoop.py` (3D set in metres, painter's order; `clip_faults`, `footprints`), film `source/huangderful.py` (people, acting, sing-along; `python3 source/huangderful.py OUT 30 12.3`, refuses to render while the clip check finds anyone in scenery; needs `/tmp/w/out-voice.wav`, made from `music/parody-chorus/parody-chorus-voice-only.m4a` with ffmpeg -ac 1 -ar 44100). The satire template's flat strip world cannot carry the 3D swoop, so the film keeps its own set code and offers the template's handles (SHOTS, frame_image, HAS) to pre-flight.

## Reply for Sam (send with the clip; plain words checked)
See the handover message of chat session_01J1JB7VzfygY7MrRSmAkpxj (the prompt of the next chat holds it word for word).

## Plan extras (rules 24-26, 54, 55)
Unmeasured: all of section 1 (built before the process). Section 2 gets a full estimate at its plan.

| thing, build or risky move | KNOWN (where) or NEW | why (3D? parts the camera sees) | stage | estimate (% of a week) | measured from | spent |
|---|---|---|---|---|---|---|
| NVIDIA set and swoop | NEW (built, section 1) | 3D set in metres, the camera sweeps through it | sets | unmeasured | - | see ledger |
| six dancers, Jensen | NEW (built, section 1) | people kit, house face for Jensen | cast | unmeasured | - | see ledger |

## The world (rule 1): the set in metres is `source/nvidia_swoop.py` (doors at x 0, z 0; the boulevard runs to z 60)
Rehearsal clips sent: none: section 1 was built before the process; its round-1 clip stands in for them.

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

## Shots and the acting list (rule 74; feelings and gestures from guides/acting-set.md)
| line | who | shot and why | face | body | lands on |
|---|---|---|---|---|---|
| 1 "It's the most Huang-derful time of the year" | Jensen | 1: one long move: the swoop to the doors, then in to about 2.8 m (Sam: closer) | proud, big all through (the set's broadest smile, smiling eyes); sings smiling; brows lift on the held note | strides out of the doors, arms tuck then fling wide | "most" (7.2 s) |
| 1 | Jensen | 1 | proud, big | the set's hand to chest, small bow and head tilt (it is his own name) | "Huang-derful" (7.95 s) |
| 1 | Jensen | 1 | proud, big; looks along his left arm | plants; left arm sweeps up and out, presenting | "time" (8.8 s) |
| 1 | Jensen | 1 | proud, big | arms gather in and down, a small dip (the wind-up) | "of the" (10 s) |
| 1 | Jensen | 1 | proud, big, brows up, head back | both arms up into a big V, chest up, hands shimmer on the held note, then down to a wide finish | "year" (10.7-11.75 s) |
| 1 | six dancers | 1 | proud, big or nearly (each her own), small open smile | the routine on the beat, a sway from the feet each beat; arms burst up as the doors open; Mei and Yan turn to watch Jensen arrive (7.3-9.4 s) | each beat; the doors (6.5 s) |

Acting notes sent to Sam: 4 Dec 2026 (in the reply with the section 1 rough clip)
Crowd variety offered to Sam: 4 Dec 2026 (each dancer a touch off the beat, bigger or smaller moves, her own sway and smile, two turn to watch Jensen)

## Next line (Sam, 4 Dec: plan only; do not build until section 1 has been through the whole process)
- Seen from the side of the boulevard; Jensen merrily skips down it as the snow falls.
- On the senators line: a group of displeased (Sam: "angry, or at least displeased") American senators by the boulevard; he skips between them and happily puts his arms round them, lasting the senators' part of the line.
- Then a big theatrical jump forward; we move on to a large cheering crowd of his employees (reference: the photos of his cheering employees from when he was reinstated as NVIDIA's boss last week).
- He leaps theatrically in front of them and does a majestic bow, angled so the camera still sees his whole movement (not fully side on).
- "revered": he raises his arms theatrically, eyes up to the sky.
- Cut to the Chinese ladies dancing in a new soulful Christmassy way on the music's "ding dong" and angelic "ah".
- The senators and the employees keep their eyes on Jensen all the time.

## References as checklists (guides/satire.md)
| reference | what it shows | ours matches? |
|---|------|------|
| Jensen Huang (house face, earlier film "huang") | silver swept hair, half-rim glasses, black leather jacket | yes (passed in the earlier film) |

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

| 18 | 1 | 0-8 s | NVIDIA building and doorway details pop in as the camera approaches | - | RENDER | no critique | open, stuck: frames checked by eye (rows of the facade, porch, doorway) and a flicker test, neither pinned the piece. Would unstick it: a count of every drawn piece per frame (names that appear or vanish between frames) added to the set code, or a frame-pair compare at full size on the facade |
| 19 | 1 | 0-12 s | door decorations jump in front of and behind the door; the door leads nowhere (should open into the entrance hall from the news pictures of his return as boss; decorations on the door move with it, space behind revealed) | - | RENDER (a 2 m 'pull forward' fudge on wall decorations; flat painted doorway) | no critique | done in v5: three fixed draw layers (hall, wall, in front); a real hall behind the doors (atrium, balconies, tree, desk, glass doors); wreaths ride on each door leaf. OPEN: the repo has no photos of that lobby; the hall is built from news text. Ask Sam to send the lobby photos, then match |
| 20 | 1 | 0-12 s | (Sam on v5) zoom in a little closer so it ends on a perfect triangle of Jensen and the dancers; clipping at the sign (lamp pole through the plinth, ribbed drift); numerous pop-ins right of the door during the sweep in; people small beside the doors; build a tool that spots pop-ins | - | RENDER (long polygons sorted by mean depth; a lamp post stood in the sign's footprint; drifts were cages of flat wedges; doorway 3.8 x 3.2 m) | no critique | done in v6: long faces cut into panels (`split_long`), sign moved clear of the lamps, drifts made solid mounds, doorway 2.3 x 2.6 m, camera ends 2.4 m from Jensen, dancers on two straight 35-degree edges (perfect triangle); `source/popcheck.py` v1 (flow-based; found the title card cutting in hard at 1.0 s). Tool v2 idea: an engine-side check that logs draw-order flips between overlapping pieces |
| 21 | 1 | 0-12 s | (Sam on v5/v6) cursive handwritten title with mistletoe at each end; soft fade in (the old title cut in hard) | - | none (choice) | no critique | done in v6: Pinyon Script title, Caveat subtitle, mistletoe sprigs, fades over 0.7 s. Santa hat is now a HEAD PROP (`santa_prop`), found by the section-2 chat: the old one slid over his eyes when he tipped his head back. popcheck v1 is noisy on swaying people (85 places on v6, mostly people and the 6.5 s door burst); its next step: ignore regions inside a person's box |
