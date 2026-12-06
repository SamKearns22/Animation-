# Notes for Huang-derful (Christmas musical satire; one file, numbered; mark each done as it is fixed)

## Where things stand (the ONE handover, 15 lines at most)
- **Newest work:** scene-2 chat 11 (Sonnet, 6 Dec): FINAL 2 sent: animations/huang-derful-final.mp4 (26 s; animatic 8 = shots re-rendered one at a time to /tmp/w/r1,r2,r4 then joined; no Hook Text, no added captions: finish.py --no-captions, readable check answers NOT APPLICABLE). Visual fixes (Sam's ask): snow lumps rounded, trees as drooping tiers with snow caps, palm fronds curved, grass patches REMOVED (Sam: remove the grass). Sent under Sam's typed Override (no body-check record or fresh critique: a shot-by-shot render writes neither; a tool to run the body check on such a join is not built). Not yet posted: when Sam says so, add to source/data/freeze/films.json and run freeze.py tag --push; cost estimate check (job pack).
- **Sam (6 Dec, word for word): "Handover to sonnet chat for final render."** = his clear Y for the final on animatic 7. He did not take up the dancers' front-neck offer (question 1): closed for this film, do not ask again.
- **Rules that bite next:** 70, 75, 52 (the Final and posting pack).
- **Done (scene-2 chat 10):** note 55 (furniture drawn nearest-part-per-pixel, the clipping check judges every part), note 61 (arms laid along the senators' shoulders, touching.drape/perch; the glow view built into the touch sheet), note 62 (crowd members get the new-film drawing: people.new_film_flags, NEW_FILM_KEYS; kittests set_piece_parts_in_order, new_film_people_all_new, arm_round_shoulders_rests_on_top, glow_shows_hidden_arm).
- **Next (scene-2 chat 11, Sonnet):** the final: `finish.py` on animatic 7 (titles, sign-off, Hook Text), the send step's checks, send it in the chat, push notification. Saved as the film's final; posting steps when Sam says it is posted.
- **Needs Sam:** the Hook Text (his; never suggest one). The final chat asks for it first if it is not in the notes.
- **Seen, not fixed:** shot 3, the leftmost dancer's raised hand passes in front of her face (about 22.7 s); the strut's raised arm passes across Jensen's face at about 12.4 and 14.1 s. Sam has seen the animatics with these and approved.
- **Branches named, not merged (other jobs' own):** claude/wizardly-fermi-27yl91, claude/optimistic-hopper-u0w6tg, claude/r16-floor-all, claude/r16-floor-deny, claude/trusting-babbage-a1n892, claude/festive-archimedes-c2uemp, claude/lucid-archimedes-z91suc, claude/huangderful-scene1; freeze/* (other films').
- **For Claude:** the animatic is joined by `bash source/huangderful_splice.sh` (animatic 6 + /tmp/w/s2v7 shot 2 frames); frames are not kept between chats, so the final starts from the animatic 7 file itself. Handover-check items left: the animatic is saved as huang-derful-animaticN.mp4 (the check looks for huangderful-animatic.mp4); the crowd-variety line (rule 94) was never written (crowds built before it was asked); DWP'd's freeze entry is DWP'd's job; no app cost figure (get_session gives no usage).
- finder reach: cover.py, midterminal_set.py (note 55: the note names a picture, not code; the plan in its row named sets.draw_parts, cover.thing, midterminal_set.items); people.py (note 62: the crowd's route, found by comparing named and crowd specs); touching.py (note 61: page.py show named huangderful_s2.hook, which calls it)
- **Open rule requests:** none.
- **Read:** guides/job-packs.md "Final and posting (Sonnet)" (its sections only).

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

## Shots and the acting list (rule 74): moved to notes/archive/huangderful-notes.md (scene-2 chat 8, length)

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
| 56 | 2 | 16.4-20.6 s | (Sam, 5 Dec, word for word: "Please add more white tech bros to the employee crowd.") | - | none (a choice) | no critique | DONE (scene-2 chat 9, in animatic 5): eight more techbros (people file now 14 of them, each their own look, beat and spot; the clip check clean) |
| 57 | 2 | 12.3-20.6 s | (Sam, 5 Dec, word for word: "the Santa hat's dimensions in sequence 2 are not the same as 1 and 3 and needs fixing") | - | MISTAKE (one hat, two makers): shot 2 draws the turned hat from `source/santa_hat.py` (santa_prop / draw3d, its own band and crown sizes), while scene 1 and the Oval Office shot use `huangderful.santa_prop`; nothing ties their sizes together | no critique | DONE (scene-2 chat 9, in animatic 5): the flat hat's size numbers now live in source/hat_size.py, read by huangderful.santa_prop and santa_hat.py (drawn identically as before); the solid hat's cone (CONE in santa_hat.py) was 40% taller (crown 1.21 face heights over the band, flat 0.87) and is refitted to 0.88; kittest santa_hat_one_size |
| 58 | 2-4 | crowd | (Sam, 5 Dec, word for word: "Please make sure crowd characters have the same colour facial hair to their head hair. How many hair styles do we have to play with, also?") | - | MISTAKE (the people file gave a beard its own colour, and a head its own): people.crowd_person now cuts a crowd member's beard from their hair colour (bald heads keep their own); kittest crowd_beard_matches_hair | no critique | DONE for the rule (scene-2 chat 9; in animatic 5 via shot 2's techbros). Answer sent: 14 names in people.HAIR_STYLES; 11 usable by anyone (crop, bald, side, bob, long, curly, bun, pony, receding, short, shag; 'none' is bald, 'curls' and 'knot' are for measured famous heads only), plus cuts like big, high, buzz, messy bun |
| 59 | 2 | crowd | (Sam, 5 Dec, word for word: "Build three more common styles for men that would appear in a professional environment. Once built and functional, vary the hair in this crowd, ensure facial hair matches in colour, space the crowd out a bit more reasonably and then render.") | - | none (a choice) | no critique | DONE (scene-2 chat 9, in animatic 5): new men's cuts slick, taper, fringe (people_parts.men_cap/men_front, people_turned STYLES/OWN_FRONT, people.HAIR_STYLES; look at `python3 source/hairsheet.py OUT.png`); the 14 techbros now have 14 different cuts and hair colours (people file), beards cut from the hair colour (note 58); the 26 employees laid out afresh 0.98 m or more apart (STAFF). Seen, not fixed: slick and taper look alike from the side (taper is shorter at the back); a small tuft on top in the turned views; pale slivers at the temples on the slick front. Not yet in the other films' crowd picker (people.MEN_HAIR unchanged, so no other film changes) |
| 61 | 2 | 14.75-16.4 s | (Sam, 6 Dec, on animatic 6, word for word: "Do you see that Huang's hands clip through the senator's shoulders rather than perch on top of them?") | - | TOUCHING (a repeat of note 27's area: the first fix put the hand at the shoulder JOINT, the drawing's outer corner, lifted a fixed amount, so it sat half off the drawn shoulder, cut by its outline) | no critique | done (scene-2 chat 10, 6 Dec; animatic 7): first try (perch only) still read as through the body: Sam: "How are you not seeing it?" (I checked the hand's middle against the outline, never the whole arm). Sam: "apply your glow visual tool": there was none; built touching.glow (hidden parts tinted and outlined); it showed both arms bent DOWN through the chests (pole 'down'). Now touching.drape: the elbow aimed at the near shoulder's top, the arm lying along the shoulders behind the neck, the hand perched (perch). Kittest arm_round_shoulders_rests_on_top (the old pole: elbows 84 px below the line). Sam: "build that into the project": the touch sheet shows every touch as drawn and in the glow view (log tile=, at=; COULD NOT GLOW named); kittest glow_shows_hidden_arm; kit catalogue row |
| 62 | 1-3 | crowd, dancers | (Sam, 6 Dec, word for word: "Do you see how some members of the crowd and all of the Chinese dancers use an old body kit with necks and arms that aren't 'one flowing body' whereas other crowd characters are fine? I think this is from the earlier error where the film wasn't initially loaded with all the correct kits and tools, could you check into that for me and fix?" then: "Some members of the crowd have it and others don't" and "Please make sure those older settings are archived and don't interfere with any new films") | - | KIT ROUTE: people.load stamped the new-film switches (one_line: arm and shoulder one part; arm_depth; knee_cloth) on named people only; people.crowds/crowd_person never did, so all 26 crowd members drew the old join (worst on short sleeves and raised arms). The dancers (named) already had them: redrawn now, shots 1 and 3 match the animatic; what still reads apart on them is the bare neck (a tube with its own outline: no kit joins a neck to the shoulders from the front) | no critique | crowd done (scene-2 chat 10): people.new_film_flags + NEW_FILM_KEYS, one list used by both routes; the old films stay named only in the BEFORE lists; kittest new_film_people_all_new (fails on the old route: every staff member missing one_line, arm_depth). Dancers' necks: asked Sam (learn a front neck join?) |

Decisions made:
- The satire template's flat world cannot carry the 3D swoop: the film keeps nvidia_swoop.py and offers the template's handles to the checks (said to Sam).

Cost line (recorded every handover; shown to Sam only on a problem): film so far 33.4% of a week (2026-12-06)
