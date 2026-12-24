# Which jobs the Opus chats did (reserve job R15, step 1)

Made by `python3 source/stagelabel.py` (rerun it to refresh). 436 Opus chats are in the cost records, 890.7% of a week in all (summed over every film and job so far). Each film chat is labelled from the job its handover gave it (the head of the Next line in its notes just before its first save), else its own Done line, else the stage its cost record names. Jobs between films are labelled by what the job is.

| Job kind | What it is | Opus chats | % of a week | Share of Opus cost | of which handed to Sonnet (chats, % of a week) |
|---|---|---|---|---|---|
| learn | learn a new way of drawing inside a film (practice clip first) | 13 | 28.4 | 3% | 0, 0.0 |
| notes-fix | fix drawings from a clear list of Sam's notes (one notes round) | 82 | 160.5 | 18% | 2, 9.6 |
| people | add people to the people file (who someone is, their face and look) | 17 | 35.5 | 4% | 0, 0.0 |
| build | build shots, sets or moves from an agreed plan | 72 | 154.6 | 17% | 0, 0.0 |
| routine | checks, animatic or final render, splicing, filing, sending (Sonnet work by the rules already) | 20 | 33.2 | 4% | 7, 10.8 |
| plan | script, planning, questions, references | 11 | 17.6 | 2% | 0, 0.0 |
| process | job between films, or a film chat mainly on tools and rules | 164 | 345.1 | 39% | 10, 26.0 |
| kit | job between films: teach the kit a new way to draw (a seated body, a haircut, acting) | 27 | 61.3 | 7% | 0, 0.0 |
| unknown | film chat with no handover line found (no chat id, or no saves) | 30 | 54.6 | 6% | 0, 0.0 |

How each was labelled: 186 from a job, not a film, 170 from Next line, 40 from cost record, 26 from Done line, 10 from no chat id, 4 from no saves found.

## Every chat

| Film or job | Chat | Date | % of a week | Kind | Handed to | From | Words read |
|---|---|---|---|---|---|---|---|
| blessed | S9xpigXA | 2026-11-12 | 1.34 | build | opus | Next line |  (Sam said Y, 12 Nov): Opus, HIGH, chat 1 of 8 (a new likeness build):** 29 then 30, then one clip of gates2 (--small --span 49.4 53.6). The held chat 6 (Opus medium) is  |
| blessed | 5WZ2nxNH | 2026-11-13 | 7.58 | build | opus | Next line | : chat 5 of 8, Opus HIGH (building):** the seated rebuild (van 3/4, TV-room Brand and the sleeping inmate front-on: torso a rigid slab, thighs never foreshortened, near a |
| blessed | J8tTQynM | 2026-11-13 | 1.21 | build | opus | Next line | : chat 5 of 8, Opus HIGH (building):** the seated rebuild (van 3/4, TV-room Brand and the sleeping inmate front-on: torso a rigid slab, thighs never foreshortened, near a |
| blessed | Jc3AnCPr | 2026-11-13 | 0.73 | build | opus | Next line | : chat 3 of 8, OPUS MEDIUM (Sam's pick 1, 13 Nov):** re-place the press in the gates2 shot ONLY (G2_PRESS, _g2_press, press(), NEAR_ARM/G2_NEAR_KIT). Sam's brief, every w |
| brexit-is-done | Cc5Escrh | 2026-11-23 | 2.58 | build | opus | Next line |  (chat 3, Opus high: a new build and the plan):** on Sam's Y, a woman's build in the shared body kit (narrower shoulders, waist, hips, jacket cut, shoes) for May and Kemi |
| brexit-is-done | AQ7427Vd | 2026-11-23 | 2.55 | build | opus | Next line |  (chat 4, Opus high: a new build):** Sam said Y to option 1 of the woman's body (notes/proposals/womans-build.md "Final version"): the learn step (outlines, standing, tur |
| brexit-is-done |  | 2026-11-24 | 2.01 | build | - | cost record | build |
| brexit-is-done | RegF2T7U | 2026-11-24 | 3.19 | build | opus | Next line |  (chat 6, Opus high: new build):** Kemi's own build from Sam's full-length photos (he is asked for 2-3; measured, never guessed; not slimmer than May; shown beside the ph |
| brexit-is-done | bnV3a3J3 | 2026-11-24 | 2.62 | build | opus | Next line |  (chat 6, Opus high: new build):** Kemi's own build from Sam's full-length photos (he is asked for 2-3; measured, never guessed; not slimmer than May; shown beside the ph |
| brexit-is-done |  | 2026-11-24 | 2.03 | build | - | cost record | board |
| brexit-is-done | MP4ke3qk | 2026-11-24 | 2.03 | build | opus | Next line |  (Opus high: new moves):** shot 2's background action by the sets file's table (wolf.py kit; workers through standing(); dust and blood as approved), then shot 3's chase  |
| brexit-is-done | bAWoMP32 | 2026-11-24 | 2.49 | build | opus | Next line |  (Opus high: new moves):** shot 3's chase and the lunge (room_actors in the action file: the four guests through the doors at 0.4, the tray, Wl-Wo after them, Wp's leap f |
| brexit-is-done | v7mHWaoH | 2026-11-25 | 2.15 | build | opus | Next line |  (Opus high: new moves):** first watch shot 3 whole at phone size and full size (python3 source/brexit_is_done.py stills OUT 17.5..26.9 every 1/12): legs at the new run s |
| brexit-is-done | 98ojSuyb | 2026-11-25 | 3.00 | build | opus | Next line |  (Opus high, a new build):** build Sam's acting plan ("Acting plan" below, 25 Nov): every beat of all three lines in the moves file (new hand places, moods per beat, May  |
| brexit-is-done | THmnkNrQ | 2026-11-26 | 2.06 | build | - | Next line |  (Sam: finish the seated job R7 first, then run the checks):** R7 chat 7 builds the seated legs; then switch them on here, fix the 16 picture-check faults and the 34 pre- |
| brexit-is-done | w6u577Ng | 2026-11-26 | 2.08 | build | opus | Next line | : chat 27, Opus medium (building from a clear plan): (1) switch Open Wounds' seated people to mode 'body' (people.BEFORE_SEATED / |
| brexit-is-done | BD92qp7f | 2026-11-26 | 1.39 | build | opus | Next line | : chat 29, Opus medium: Sam's takes set the clock (LINES start/end from the takes, as cryminister._voices; mouths and head |
| brexit-is-done | HKRXnSCz | 2026-11-26 | 2.28 | build | opus | Next line | : chat 29, Opus medium: Sam's takes set the clock (LINES start/end from the takes, as cryminister._voices; mouths and head |
| brexit-is-done |  | 2026-11-26 | 0.73 | build | - | cost record | build |
| dwpd | pkmQoRkt | 2026-12-02 | 2.18 | build | opus | Next line |  (chat 2, Build, Opus high), in this order:** 1. SEATED SCREEN: DONE in chat 1 (not yet critiqued or sent): `python3 source/dwp_screen.py seated OUT.jpg`. The lid's edge  |
| dwpd | wbGzgQvw | 2026-12-02 | 3.46 | build | opus | Next line |  (chat 4, Build, Opus high):** items 2-4 of the list below: the set as a plan in metres from Sam's photos (desk, modesty panel, blue cantilever chairs, monitor, bin, glas |
| dwpd | uXzMVh7U | 2026-12-03 | 0.09 | build | opus | Next line |  (chat 5, Build, Opus high):** on Y: the screen's acting check (tip against LEAN, turn to her, arm change on the word, per acting-list row; kittest; before the first anim |
| dwpd | thsr5TjW | 2026-12-03 | 0.58 | build | opus | Next line |  (chat 6, Build, Opus high), on Sam's Y to the board:** the moves (note paper in both hands across the desk, her finger-and-thumb take, the drop into the bin at her right |
| dwpd | Tvg9eJVt | 2026-12-03 | 2.03 | build | opus | Next line |  (chat 7, Build, Opus high):** the clock from the takes (line 1 on the draft clock until Coach_1 comes); the typing sound under the screen's lines ("Chat 6"); the moves ( |
| dwpd | jNC83g9b | 2026-12-03 | 2.88 | build | opus | Next line |  (chat 8, Build, Opus high):** the note move ("The note move: plan" below), then the coach's ACT_ROWS, the Jobcentre benchmark (rule 3), the set's critique pack, KEEP_CLE |
| dwpd | LFmsHEYw | 2026-12-03 | 1.44 | build | opus | Next line |  (chat 9, Build, Opus high):** first Sam's framing note, then the shared-code tests, then her half of the note, then the rest of the list: all in "Chat 9: first jobs" bel |
| grand-theft-autism | TEcuVREX | 2026-11-20 | 3.99 | build | opus | Next line | : Opus, high effort: the cast build (Jason, Lucia, her, the Tulip), then the two rehearsal clips (swerve, lean-out and crash) before any other movement. |
| grand-theft-autism | okwunNHm | 2026-11-20 | 1.84 | build | opus | Next line | : Opus, high effort: the Tulip and the VCPD cruiser (3D, new), then the two rehearsal clips (swerve past the low camera; lean-out and crash). Shot 7 is the held three-sho |
| grand-theft-autism | knb3JEgQ | 2026-11-20 | 2.09 | build | opus | Next line | : Opus, high effort (a new move): rehearsal 2, shot 4: track left with Jason leaning out of the passenger window, 4 shots back, the lead police car's windscreen crazes in |
| grand-theft-autism | RSrF8Wcw | 2026-11-20 | 1.94 | build | opus | Next line | : Sam's answer. On "approved": Opus high chat for the sets stage (the real Vice City shop street and the junction for shots 2 and 4, replacing the stand-in blocks). On no |
| grand-theft-autism | oMNxiGB6 | 2026-11-20 | 1.68 | build | opus | Next line | : Opus, high effort (building something new): chat 12. 1) Read the Shot 4 rebuild checklist and the plan table row 4. 2) Improve the clipping check first (body through so |
| grand-theft-autism | irSeMpSR | 2026-11-20 | 1.79 | build | opus | Next line | : Opus, high (building new). Sam's order: 1) judge the backdrop and clouds at full size in shots 2 and 4; 2) build shot 3 (windscreen three-shot) properly from the screen |
| grand-theft-autism | EEsmQZRx | 2026-11-20 | 1.93 | build | opus | Next line | : Opus, high (new build). Sam answered Q1 Y: raise house y top 1.33 -> ~1.43 (gta_cars SPECS tulip), check heads clear the rail in shot 3 at full size; |
| grand-theft-autism | QRpXP43W | 2026-11-20 | 2.29 | build | opus | Next line | : Opus, high (new building), on Sam's answers: Change 1 (the human-body check, must pass the pose gallery, shot 3 and two past films clean), then Change 2 (lean-out key p |
| grand-theft-autism | NegKzRyt | 2026-11-20 | 1.50 | build | opus | Next line | : Opus, high (a new build): shots 5-8 (plan rows 5-8: shot 3's camera, the wheel yank to a new road, lines 3-6, the closer two-shot, the held pause with lights in the bac |
| grand-theft-autism | vxvvKo16 | 2026-11-20 | 3.32 | build | opus | Next line | : Opus, high (new design): the proposal route for cause A only (Sam Y): how to build big 2D body moves from key poses drawn per angle and layered by hand, plus a "is this |
| grand-theft-autism | QiKSE4vh | 2026-11-20 | 1.98 | build | opus | Next line | : Opus, high (a new build): shots 5-8 (plan rows 5-8: shot 3's camera, the wheel yank to a new road, lines 3-6, the closer two-shot, the held pause with lights in the bac |
| grand-theft-autism | UcV9aDmj | 2026-11-21 | 2.36 | build | opus | Next line | : Opus, high (still building new): (1) K2 from three-quarter front has no head: fix in lying_flat (head drop), and add "every drawn person has a head" to the body check ( |
| grand-theft-autism | CjZe2NbL | 2026-11-21 | 2.31 | build | opus | Next line | : chat 21, Opus high (building new): rebuild shot 4's Jason on leanout.at(t) in the film (the skeleton drawn through the shot's camera, legs hidden by the car), with the  |
| grand-theft-autism | AFpyPJpi | 2026-11-21 | 4.37 | build | opus | Next line | : Sam's v7 notes are in (list above, 3 repeats); chat 23 on Opus high (new building: a hydrant that is struck, a weaving cruiser, blood that turns with the glass): notes  |
| grand-theft-autism | HPPEhk4k | 2026-11-21 | 2.45 | build | opus | Next line | : Opus, high effort (a build + a full check). 1) A frame-by-frame look at the animatic FROM 14.1 s (shot 4) AT FULL SIZE, listing every fault with time: Sam says it is "r |
| grand-theft-autism | RgnzLz4j | 2026-11-22 | 1.80 | build | opus | Next line | : Opus, high. Learn and build, in order: 1) the arm from the 3D body (outline traced from the posed MakeHuman arm, like the hands), 2) a solid 3D pistol, 3) the back of J |
| grand-theft-autism | 3L2mWjz7 | 2026-11-22 | 1.92 | build | opus | Done line | : shot 4's 14 attempts marked FAILED (case study 17); Sam's test-space job recorded (chat 32 section); why the hands changed found; proposal solid-body-moves judged (two  |
| grand-theft-autism |  | 2026-11-22 | 2.70 | build | - | cost record | build |
| grand-theft-autism |  | 2026-11-23 | 3.45 | build | - | cost record | moves |
| grand-theft-autism | kYPxcGFy | 2026-11-23 | 2.74 | build | - | Done line | : dressed 3D Jason in shots 3-8 (bulk, print, pistol in shot 3); cuts 3-4, 4-5 match; shots 5-8 checked as drawn. |
| milburn | TahT7kqM | 2026-11-17 | 2.12 | build | opus | Next line | :** chat 3, Opus medium (from a clear plan): `story/milburn-moves.txt` from the acting list (Milburn's calm pleased look, lips on line 1, hands folded on the folder; the  |
| milburn | M4njLiNi | 2026-11-17 | 2.42 | build | opus | Next line | :** chat 5, Opus HIGH (planning and building new): plan scenes 3 and 5 from brief rows 22-37: shots and timing, the estimate redone, reference photos of Andy Burnham and  |
| milburn | vQMQm3zn | 2026-11-17 | 1.60 | build | opus | Next line | :** chat 7, Opus HIGH: build scene 6 (the forest: travelling camera, the four walking three-quarter to screen right with their weapons, gunfire flashes, a flame jet, two  |
| milburn | yunDVnSs | 2026-11-17 | 1.98 | build | opus | Next line | :** chat 7, Opus HIGH: build scene 6 (the forest: travelling camera, the four walking three-quarter to screen right with their weapons, gunfire flashes, a flame jet, two  |
| patriots5 | 3piTPZyQ | 2026-11-28 | 2.41 | build | opus | Next line | :** chat 8 (Opus, high: building views). First the cast judge STOP: the band fix changed Danny's outline, so draw the outlines again and ask fresh judges (source/castjudg |
| patriots5 | YFNuR3Ar | 2026-11-28 | 2.30 | build | opus | Next line | :** chat 10 (Opus, high: building views). 1. Shot 6's open line above. 2. Shot 4: the outside wall ('outer wall' kind) with the tower of eight (source/shoulder_tower.py,  |
| patriots5 | sMakZEK1 | 2026-11-28 | 1.60 | build | opus | Next line | :** chat 12 (Opus, high: building). 1. Shot 4: the outside wall ('outer wall' kind) with the tower of eight (source/shoulder_tower.py, lesson notes/learn/shoulder-tower), |
| patriots5 | bXEz76YS | 2026-11-28 | 3.33 | build | opus | Next line | :** chat 13 (Opus, high: building). 1. Shot 4: measured: the tower's Patriot neck stands 7.41 m above the yard upright (each tier about 0.83 m, not the lesson's 0.6: the  |
| patriots5 | i9FATgyD | 2026-11-28 | 1.71 | build | opus | Next line | :** chat 13 (Opus, high: building). 1. Shot 4: measured: the tower's Patriot neck stands 7.41 m above the yard upright (each tier about 0.83 m, not the lesson's 0.6: the  |
| patriots5 | xrodtmJZ | 2026-11-28 | 0.68 | build | opus | Next line | :** chat 14 (Opus, high: building). 1. source/patriots5.py (MAP first): shots 1-6 from the cell views (notes/patriots5-sets/*_still.py) and patriots5_tower.frame, the bea |
| patriots5 | Nadp2eZN | 2026-11-29 | 2.48 | build | opus | Next line | :** chat 14 (Opus, high: building; Sam's Y, 28 Nov: "Proceed", toward the first animatic). 0. The move-to-shared painter order (Done, note 17) with its kit test. 1. The m |
| patriots5 | 2zyc4Hrv | 2026-11-29 | 2.22 | build | opus | Next line | :** chat 15 (Opus, high: building). 1. The other missing moves, each on the acting list: Danny's deep sigh (shot 1), the Patriot's head popping up (1) and his nod (3), th |
| protest-tiers | gWvGgNQ1 | 2026-11-15 | 0.89 | build | opus | Next line | : chat 12, Opus high (new builds), opened by chat 11:** water cannon truck (2 states) and helicopter (3 drawn turns) per the plan rows; then the moves stage. His sheet no |
| protest-tiers | e4yqkWtL | 2026-11-15 | 1.24 | build | opus | Next line | : chat 22, Opus medium (building from a clear plan):** build order step 2 on: their props in the cast file (cap, visor + sunglasses, bum bag, camera, "Greetings from Tira |
| protest-tiers | CsecwsNL | 2026-11-15 | 1.30 | build | opus | Next line | : chat 21, Opus medium (building from a clear plan):** follow "Build order" steps 1-7 in "## Round 1 plan"; fix the 4 picture-check singles (COPIES t1 0.0, CUT arm t1 4.0 |
| protest-tiers | 1wykHwGU | 2026-11-15 | 2.81 | build | opus | Next line | : chat 13, Opus high (the moves stage is new builds):** build the film per "Moves plan (chat 12)" below, rehearsal clips for its risky moves, the moves pack (two hunts),  |
| remakes | cV8qpWf9 | 2026-11-10 | 1.41 | build | opus | Next line | :** Build, Opus high: the cast, each new character alone beside its references and critiqued (`critique.py`), then the cast sheet (front/side/back where shots need them)  |
| remakes | RLVmUCUU | 2026-11-10 | 1.54 | build | opus | Next line | :** Build, Opus high: fix Link's 7, check the same faults in Zelda, Malon, Saria, Ruto and the gunman (`alone` each), then `remakes_creatures.py` (KG, Navi, Goron), criti |
| remakes | bDUdPBnr | 2026-11-10 | 1.54 | build | opus | Next line | :** Build, Opus high: fix those, then one critique pack of all nine (`critique.py pack remakes SPEC.json`, a new helper), fix, then the cast sheet (all nine at true heigh |
| remakes | DCmEDsyc | 2026-11-10 | 1.19 | build | opus | Next line | :** Build, Opus high: fix those, pass 2 (`critique.py pack remakes_cast SPEC.json`, a NEW helper; panels from `source/remakes_cast.py` alone sheets, no names), fix, then  |
| remakes | 2aYiLyKy | 2026-11-10 | 1.52 | build | opus | Next line | :** Build, Opus high: critique pass 2 of all nine (`remakes_panels.py OUTDIR`, then `critique.py pack remakes_cast SPEC.json`, a NEW helper; say in each kid panel's "is"  |
| remakes | n938rQGj | 2026-11-10 | 2.51 | build | opus | Next line | :** Build, Opus high: fix the rest of pass 2 (Link's shrug reads "ta-da", his side view has no ear; Zelda's shy face reads startled, her trim pink; Malon's bottle at ches |
| remakes | tt4BhECS | 2026-11-10 | 1.13 | build | opus | Next line | :** Build, Opus high: the clear pass-3 faults (Link's side-view shield; Navi's wings-down; KG's side bandana on his brow; the gun in his wings, not on his talons), then t |
| remakes | RWr6h3FU | 2026-11-10 | 3.40 | build | opus | Next line | :** Build, Opus high: fix the faults seen on the first look (below), then each set alone beside its references, critiqued by a NEW helper (`critique.py pack`, parts S, O) |
| remakes | 2PLX7HD5 | 2026-11-10 | 2.28 | build | opus | Next line |  (Opus, high):** fix the pass-3 "Fix" list; build ONE options sheet (2-3 drawn options each) for the "Survivors" (rule 87); send it to Sam with the "Name to Sam" list; wa |
| remakes | bncKuFGi | 2026-11-10 | 1.78 | build | opus | Next line |  (Opus, medium): the animatic before the week hits 100% (Sam, 10 Nov: at 75%).** Picks are set (all A; Sam may swap a letter: one line in OPT/SPIT). Build the shots from  |
| acting-learning | 2zu1K7Bg | 2026-12-03 | 2.21 | kit | opus | a job, not a film | auto |
| acting-learning |  | 2026-12-03 | 1.04 | kit | - | a job, not a film | process |
| acting-learning | Wzw2WRmn | 2026-12-03 | 1.82 | kit | opus | a job, not a film | auto |
| acting-learning | M3TDU7ta | 2026-12-03 | 1.84 | kit | opus | a job, not a film | process |
| acting-learning | EyDZNxUV | 2026-12-03 | 2.18 | kit | opus | a job, not a film | process |
| acting-learning | xJmC9yVV | 2026-12-03 | 2.64 | kit | opus | a job, not a film | process |
| acting-learning | CwrUKPxu | 2026-12-04 | 2.48 | kit | - | a job, not a film | process |
| acting-learning | c2hvHFGT | 2026-12-04 | 2.21 | kit | - | a job, not a film | process |
| acting-learning-handover | 4faPZjDG | 2026-12-03 | 1.29 | kit | - | a job, not a film | auto |
| bare-seated-body-job | n71CRMqV | 2026-12-02 | 2.50 | kit | - | a job, not a film | auto |
| bare-seated-body-job | 38ooRh5p | 2026-12-02 | 2.42 | kit | opus | a job, not a film | auto |
| bob-3d-job | DGPHDHVj | 2026-12-02 | 2.55 | kit | - | a job, not a film | auto |
| crowd-pool | CSPH6Kke | 2026-11-26 | 2.00 | kit | - | a job, not a film | auto |
| house-look |  | 2026-11-12 | 3.93 | kit | - | a job, not a film | auto |
| r7 | aFiBTmTa | 2026-11-25 | 2.32 | kit | opus | a job, not a film | learn (chat 6) |
| r7 | dyHMoACP | 2026-11-25 | 2.30 | kit | opus | a job, not a film | auto |
| r7 |  | 2026-11-25 | 2.31 | kit | - | a job, not a film | build |
| r7 | rog8SVBy | 2026-11-25 | 2.64 | kit | - | a job, not a film | auto |
| r7 | rs5pH7DZ | 2026-11-25 | 3.33 | kit | - | a job, not a film | auto |
| r7 | 16FtwQHs | 2026-11-25 | 1.95 | kit | - | a job, not a film | auto |
| r7 | 5WHcspgq | 2026-11-25 | 3.16 | kit | - | a job, not a film | auto |
| r7 | yCEWUzsu | 2026-11-25 | 2.23 | kit | - | a job, not a film | auto |
| r7 |  | 2026-11-26 | 2.18 | kit | - | a job, not a film | notes |
| r7 | 78rj5R9v | 2026-11-26 | 1.34 | kit | opus | a job, not a film | auto |
| r7 |  | 2026-11-26 | 2.54 | kit | - | a job, not a film | pose-kit-format: judged, built C1+C3+guide |
| r7 |  | 2026-11-26 | 1.41 | kit | - | a job, not a film | learn + Kemi vest hem (chat 13) |
| r7 | Jf8nbpnk | 2026-11-26 | 2.47 | kit | opus | a job, not a film | notes round |
| brexit-is-done | 35wkF7BD | 2026-11-26 | 1.96 | learn | opus | Next line | : chat 28, Opus high (learning a new seat is building new): Blair's armchair under rule 91: reference photo (Plan pack |
| brexit-is-done | zkJd6kM8 | 2026-11-26 | 3.70 | learn | opus | Next line | : chat 39 (OPUS, HIGH: a new way of drawing): note 26 first (Sam: "It's not a nod, it's a head-bob": learn a nod as a pitch, grey practice head, then the cast; Kemi's 7 p |
| grand-theft-autism | EDpWGsev | 2026-11-22 | 2.20 | learn | opus | Next line | : chat 33, Opus high: the learn step L1-L3 of option 1 (Sam's Y) (notes/proposals/solid-body-moves.md), ending with the side-by-side still to Sam. Sam said Y to installin |
| grand-theft-autism | Cqo6EbuB | 2026-11-22 | 1.71 | learn | opus | Next line | : chat 33, Opus high: the learn step L1-L3 of option 1 (Sam's Y) (notes/proposals/solid-body-moves.md), ending with the side-by-side still to Sam. Sam said Y to installin |
| grand-theft-autism | GbextnjK | 2026-11-22 | 2.03 | learn | opus | Next line | : chat 35, Opus high: finish stage 1 (learn-step.md "Stage 1" list: clear K1-K5 to 0 crossings, run all 197 frames, proof on old frames, grey clip MP4 sent to Sam with th |
| grand-theft-autism |  | 2026-11-22 | 2.61 | learn | - | cost record | bench stage 1 |
| grand-theft-autism | kwRVCMXc | 2026-11-22 | 1.74 | learn | opus | Done line | : speed-up proposal through the route (notes/proposals/bench-speedup.md: verdict recorded, judge picked helper A, blind; 9 faults found, 5 fixed, 4 named). Option 1 = exa |
| grand-theft-autism | xpfPFz9i | 2026-11-22 | 1.76 | learn | opus | Done line | : gun elbow pop 22 -> 13 cm (rest is speed); vest strap one band (back neckline); speed-up step (a), timings (learn-step "chat 39"); getting up / sitting down measured wi |
| grand-theft-autism | uv9ryN76 | 2026-11-23 | 2.25 | learn | opus | Next line | : chat 41, Opus high: the get-up 0.5-1.0 s / sit-down 7.4-7.8 s re-plan from reference (learn-step "Stage 1, chat 39": likely one knee at a time, window-side knee first,  |
| huangderful | oyA3MjEB | 2026-12-05 | 1.85 | learn | opus | Next line |  (Opus, high; a kit job, billed to the film's learn stage):** teach the shared kit a head that tips down and up (Sam's Y, question 10; note 32). Now: `views_c.Pitched` wa |
| patriots5 |  | 2026-11-27 | 2.77 | learn | - | cost record | practice |
| patriots5 | GdDujpDV | 2026-11-27 | 0.70 | learn | - | Next line |  (tower):** notes chat: arm throws taken out, clip v2 sent (notes/learn/shoulder-tower/tower-practice-v2.mp4), awaiting Sam's OK; on his OK mark the tower learned in the  |
| patriots5 | Bi8uUErs | 2026-11-28 | 3.09 | learn | - | Next line |  (tower):** notes chat: arm throws taken out, clip v2 sent (notes/learn/shoulder-tower/tower-practice-v2.mp4), awaiting Sam's OK; on his OK mark the tower learned in the  |
| blessed | aMcV1jLB | 2026-11-12 | 1.63 | notes-fix | opus | Done line |  (12 Nov, chat 5 of 8, Opus, amber):** first Walliams head and a separate shot; Sam's notes 29 (not recognisable, new references) and 30 (in the background of gates2, not |
| blessed | nwFhAD5D | 2026-11-12 | 1.64 | notes-fix | opus | Next line | : Opus, MEDIUM, chat 3 of 8 (tuning from a clear plan):** (a) stills of gates2 at 49.5, 51.0, 51.5, 51.75, 52.3, 53.6, 54.0, 54.4, close crops on Walliams (frame_image is |
| blessed | WRa5QYv6 | 2026-11-12 | 1.61 | notes-fix | opus | Next line | : chat 1 of 8, Opus, MEDIUM (a notes round):** answer Sam's questions (34 elbow gesture, 45 how the mouth passed, 46 why the cut moves everyone, 47 why Walliams grabs his |
| blessed | Gk5gytbh | 2026-11-12 | 2.12 | notes-fix | opus | Next line | : chat 4 of 8, Opus HIGH (the face job carries on, ~8% left of its 10%):** fix `--bare` to cut at the chin; then push his cues harder by eye on w06/w09 and re-test after  |
| blessed | GBMazsPZ | 2026-11-13 | 0.58 | notes-fix | opus | Next line | : chat 6 of 8, OPUS medium (Sam: Y, 13 Nov 17:55):** Brand's L arm is folded across his chest at FRAME 0 of the arrival shot (the 3 NAMED FAULTs at frame 0; I wrongly bla |
| brexit-is-done | XSXkQfCF | 2026-11-23 | 2.47 | notes-fix | opus | Next line |  (chat 2, Opus medium, notes round):** 1 one shape for each new hair piece in every view (the turned crown clamp at -0.44 in `_turn_hair0` flattened Blair; turned hair mu |
| brexit-is-done | zJGQkrSB | 2026-11-24 | 1.92 | notes-fix | opus | Next line |  (chat 9, Opus high: the board and shots, new moves):** the known faults above, then the shots in film order (May, then Kemi with the site action, then Blair), per notes/ |
| brexit-is-done |  | 2026-11-25 | 0.74 | notes-fix | - | cost record | fix |
| brexit-is-done | 6VoRF2Et | 2026-11-26 | 2.33 | notes-fix | opus | Next line | :** chat 19, Opus medium: finish the hand faults and the pre-flight list above, look at every changed frame (rule 89), then open the Sonnet chat: full pre-flight, animati |
| brexit-is-done | ccVo7wqh | 2026-11-26 | 0.30 | notes-fix | opus | Next line | :** chat 21, Opus medium: find which kit file started loading a film file (freeze.py count --list prints nothing for it) and fix it in the kit, or move the baseline only  |
| brexit-is-done | 2oaJjTnp | 2026-11-26 | 0.70 | notes-fix | opus | Next line | :** chat 25, Opus medium: look at those frames (held clip, .faults.json), fix the drawing of the hidden-arm pose in shot 2/3 crowd figures (no camera or shot change), red |
| brexit-is-done | uV4dYE3T | 2026-11-26 | 1.35 | notes-fix | sonnet | Next line | :** chat 26, Sonnet: pre-flight (`python3 source/preflight.py brexit-is-done OUTDIR`, ~2 min), redraw `python3 source/brexit_is_done.py final source/data/brexit-is-done-c |
| brexit-is-done | gVLvbPyy | 2026-11-26 | 1.89 | notes-fix | opus | Next line | : Opus medium chat: (1) fix the review faults the fresh eye named (leave the ones it could not tell); (2) show Sam ONE still of 13.50 s shot 2 (pipe/frame), |
| brexit-is-done | DhgHTCLp | 2026-11-26 | 2.12 | notes-fix | opus | Next line | : Opus medium: fix the above efficiently (picture for 3 first, to Sam). Then open the SONNET chat: Sam typed 'Once you get to animatic stage, override everything and deli |
| brexit-is-done | S3ZJpZ4k | 2026-11-26 | 2.50 | notes-fix | opus | Next line | : Sam's notes on the animatic (OPUS, medium). Still to build for rule 93: circled stills + why-line (on Sam's word), kittest checks_advise_never_lock. |
| brexit-is-done | HB58yXS7 | 2026-11-26 | 2.86 | notes-fix | - | Done line |  (chat 38): Sam's notes 24.1-24.4 fixed in the shared kit, not by new checks (Sam: "not make this mistake in the first place"): acting.HEAD_MIN + headlife eased nods; fac |
| brexit-is-done | y9mHfxsp | 2026-11-27 | 0.81 | notes-fix | opus | Next line | : chat 42 (OPUS, medium: a round of notes): fix note 27 (Kemi points to the side, a clean arm) and note 28 (the leaper's leap from the site comes back; shrink the buildin |
| disgraced | g9FyS8yJ | 2026-11-30 | 8.23 | notes-fix | sonnet | Next line |  (Sonnet, medium):** look at the performance as a viewer (phone size, then full size on hands and chairs), run the fresh-eye critique of the two people (critique.py), fix |
| disgraced |  | 2026-11-30 | 2.90 | notes-fix | - | cost record | fix |
| disgraced |  | 2026-11-30 | 1.28 | notes-fix | - | cost record | fix |
| grand-theft-autism | 5sx76FTn | 2026-11-20 | 1.31 | notes-fix | opus | Next line | : Opus, medium effort (fixes from a clear list): when Sam answers on the clips, his notes first; else hunt 2's list: craze bigger/bolder and the target cruiser larger at  |
| grand-theft-autism | 6TXWdGbM | 2026-11-20 | 2.13 | notes-fix | opus | Next line | : Opus medium, Sam's 6 notes on the cast (brief checklist, last two items): Jason a light stubble fade, thinner lighter brows; brows lower on all three; her new face and  |
| grand-theft-autism | 4erxmpDP | 2026-11-20 | 1.21 | notes-fix | opus | Next line | : Opus, medium (fixing from a clear list): fix shot 4's draw order (layers shot2 shot4: cruiser 2/3 over the lead, people/palms over the Tulip at 0.83-1.17 and 5.0-5.7 s, |
| grand-theft-autism | goi87qZu | 2026-11-21 | 2.30 | notes-fix | opus | Next line | : chat 22, Opus medium (a fix round from a clear plan): hunt 1's list (source/data/critique/grand-theft-autism/ r21-p1): (1) the hit at 2.85-3.3 s: push the lens in on th |
| grand-theft-autism | dUVmwY7a | 2026-11-21 | 2.83 | notes-fix | opus | Next line | : Opus, high effort (camera and pose rebuild). 1) A back-view check (Seeing like Sam 4): a lead seen from more than about 110 degrees behind, big in frame, is a fault; te |
| grand-theft-autism | 2YBsvzQr | 2026-11-22 | 1.84 | notes-fix | opus | Done line | : chat 30 section (bald look, seal box, stairs, dots, smears fixed; body check unchanged). |
| grand-theft-autism | n6nuRJJ6 | 2026-11-22 | 1.88 | notes-fix | opus | Done line | : chat 30 section (bald look, seal box, stairs, dots, smears fixed; body check unchanged). |
| grand-theft-autism | wXcRAKp7 | 2026-11-22 | 3.63 | notes-fix | opus | Next line | : chat 38, Opus high: fix the named faults (pistol 3-4 cm into him 1.25-1.33 s and 0.6-1.1 cm at 1.0-1.1 s; gun arm 2.5 cm into his side 1.71 s; left knee slides 3 cm whi |
| grand-theft-autism | sXkfR5cZ | 2026-11-23 | 2.24 | notes-fix | opus | Next line | : Sam's notes on v5 -> Opus medium chat (note round). Before the final: body check + critique on v5's fixes (they were skipped by Override). |
| grand-theft-autism | QFXcTw3t | 2026-11-23 | 2.65 | notes-fix | opus | Next line | : Opus MEDIUM (a notes round, chat 51): notes 13 and 14 as listed; look at full size; a clip of 20-27.5 s to Sam (no yes needed); then Sonnet: animatic v6. |
| grand-theft-autism | C996Qf7Q | 2026-11-23 | 1.42 | notes-fix | opus | Next line | : Opus MEDIUM (a notes round from a clear plan, chat 52): note 15 as Sam's Y (old kit; spread, acting, faces); clip 20-27.5 s to Sam; then Sonnet: animatic v6 with --full |
| huangderful | RSmAkpxj | 2026-12-04 | 2.40 | notes-fix | - | Done line | :** section 1 (first chorus line, ends after "year" at 12.3 s) through round 1 notes 1-15; the film started in the usual process this chat (4 Dec): notes on the template, |
| huangderful | fUPcCzoE | 2026-12-04 | 2.64 | notes-fix | opus | Next line |  (Opus, high):** fix hunt 1's faults as one list (Whitcombe reads as a man in a tuxedo: a woman's jacket and top; Dunmore's back hair reads as a beard; Dunmore shorter an |
| huangderful | Ur6mBHGe | 2026-12-04 | 1.33 | notes-fix | opus | Next line |  (Opus, high):** fix hunt 1's faults as one list (Whitcombe reads as a man in a tuxedo: a woman's jacket and top; Dunmore's back hair reads as a beard; Dunmore shorter an |
| huangderful | sbqVg7H7 | 2026-12-04 | 8.69 | notes-fix | opus | Done line |  (scene-2 chat 3, 5 Dec):** section 2 built on the set (`source/huangderful_s2.py`: shot 2 turned round, Sam's note 28; shot 3 the dancers' chevron, note 29); the 12 staf |
| huangderful | kQFHdnt6 | 2026-12-05 | 0.98 | notes-fix | opus | Next line |  (Opus, high: a new shot, note 37):** the Oval Office ending. Plan it as shot 4 after Sam answers: cut at 23.6 s (end of section 2, on "of the year"), Jensen's held "year |
| huangderful | hx4PMRpW | 2026-12-05 | 2.91 | notes-fix | opus | Next line |  (Opus, high: shot 4 moving, note 37):** after Sam's Y on the staging still: Trump's new faces (joyful grin, loving look; a sheet first), his look round and the turn to J |
| huangderful | FoK3gR28 | 2026-12-05 | 3.40 | notes-fix | opus | Next line |  (Opus, high):** notes 42 (cash detail: a close sheet at full size first) and 43 (framed pictures on the credenza; Mid-Terminal's posted frames unchanged), then shot 4 ag |
| huangderful | fim4danw | 2026-12-05 | 1.61 | notes-fix | - | Done line |  (scene-2 chat 7, 5 Dec):** Sam's notes on animatic 1: 46 (lyrics under shot 4), 47 (Trump's greedy face), 42 (cash detail), 43 (pictures on the credenza), 40 (stand-in f |
| milburn | GLnhHAxi | 2026-11-17 | 0.86 | notes-fix | opus | Next line | :** chat 4, Opus medium: note 2 (the goth's eyebrow, lip and nose piercings: a small people-kit extra on the front head, silver studs/rings), stills to Sam, re-send the 2 |
| milburn | at3CUdFk | 2026-11-17 | 1.90 | notes-fix | opus | Next line | :** chat 6, Opus HIGH: first note 4 (Pat's dome too tall: lower and widen it; still at phone size beside the photos) and Sam's answers (Decisions: scene 4 = shots 4a/4b/4 |
| milburn | vEYgPVZD | 2026-11-18 | 2.17 | notes-fix | opus | Next line | :** chat 10, Opus MEDIUM (notes from a clear plan): (1) notes 5 and 10 together, the reverse re-staged (plan below); (2) note 9, scene 6's acting (acting row 9, forest_po |
| patriots5 | joozo2sD | 2026-11-27 | 0.49 | notes-fix | opus | Done line | :** redesign chat 1: the Patriot (sheet v2). Redesign chat 2: note 4 fixed, the collar a black band round the neck in every view (shared, kittest collar_band_every_view); |
| patriots5 | YqMC2yQM | 2026-11-27 | 1.73 | notes-fix | opus | Next line | :** chat 4 (Opus, high: new people and clothes; chat 2 opened chat 3 for the walking boat): the cast sheet: Danny Tommo (face B, fixing the boxy hair with long sides to h |
| patriots5 | RrBBfJas | 2026-11-28 | 3.84 | notes-fix | - | Done line | :** redesign chat 1: the Patriot (sheet v2). Redesign chat 2: note 4 fixed, the collar a black band round the neck in every view (shared, kittest collar_band_every_view); |
| patriots5 | A8mX8zxr | 2026-11-28 | 2.47 | notes-fix | opus | Next line | :** sets in film order (Opus, high: new views), chat 6. Note 10 first: a NEW cell (not Blessed's), shot 1 dead ahead at the cot along the back wall, a small grated window |
| patriots5 | 9KFfeesU | 2026-11-28 | 2.18 | notes-fix | opus | Next line | :** sets in film order, chat 7 (Opus, high: new views). Sam (28 Nov): Y to the cell, N on guard2 (keep looking: note 12, a few tries only, then a numbered list for Sam).  |
| patriots5 |  | 2026-11-29 | 2.38 | notes-fix | - | cost record | fix pre-flight faults |
| patriots5 |  | 2026-11-29 | 0.86 | notes-fix | - | cost record | fix |
| patriots5 | Tng6d1w1 | 2026-11-29 | 2.00 | notes-fix | opus | Next line | :** Opus, medium effort: notes 17-20, in this order, a short clip per movement note (`final OUT --small --span T0 T1`, no yes needed), then the full animatic on Sam's Y ( |
| patriots5 |  | 2026-11-29 | 1.29 | notes-fix | - | cost record | acting check fixes |
| patriots5 | fx1sW5aM | 2026-11-30 | 1.16 | notes-fix | opus | Next line |  (Opus, chat 30), FIRST: Sam's notes 48 and 49 (30 Nov, after animatic 8, his words in the table): (1) remove the ghostly glow round the Patriot and find why nothing flag |
| protest-tiers | vy69nNwE | 2026-11-14 | 1.64 | notes-fix | opus | Next line | : chat 8 (Opus, medium):** (a) kit fix: in `views._person`, a hand above the chin and nearer than the head's middle from this view is drawn after the head (as `on_face` h |
| protest-tiers | HbqbC8Ab | 2026-11-14 | 2.43 | notes-fix | opus | Next line | : chat 6 (Opus, high):** fix (1)-(8), write `glimpses OUTDIR` (each piece in its tier's rough frame from `protest_tiers_roughs.py` at plan size, 2x crop, close-up), one c |
| protest-tiers | PYcX2VRw | 2026-11-15 | 0.87 | notes-fix | opus | Next line | : chat 10 (Opus, high):** fix the faults, measure SET_BOXES from the drawing, `python3 source/protest_tiers_sets.py sheet OUT.jpg`, one critique pack (rule 89, two hunts) |
| protest-tiers | vEV8PEFy | 2026-11-15 | 2.16 | notes-fix | opus | Next line | : chat 14, Opus high (moves still being built):** fix the faults above; rehearsal clips (`final OUT --small --span`): T4 13.0-14.2 (rocket, spiral), T4 13.6-15.0 (shield  |
| protest-tiers | jbHNKEgj | 2026-11-15 | 1.19 | notes-fix | opus | Next line | : chat 16, Opus medium (a fix round from a clear plan):** `critique.py pack protest-tiers source/data/protest-tiers-moves/spec.json` (hunt 2, NEW helper); fix its list as |
| protest-tiers | h6sGtqXJ | 2026-11-15 | 1.07 | notes-fix | opus | Next line | : chat 18, Opus medium (a fix from a clear list):** fix the head_view recursion, re-run `preflight.py protest_tiers OUT`, clear or name what's left, then open Sonnet chat |
| protest-tiers | oq33r3jC | 2026-11-15 | 1.07 | notes-fix | opus | Next line | : chat 20, Opus high (planning a new scene, cast and set):** plan round 1 from "## Round 1 notes": new estimate (rule 24-26) for the end scene, the 3 new people, the alle |
| protest-tiers | fk3MCRjr | 2026-11-15 | 0.87 | notes-fix | opus | Next line | : chat 23, Opus medium:** cast critique hunt 2 (`critique.py pack protest-tiers source/data/critique/protest-newcast/spec.json` after redrawing the tiles, see "For Claude |
| protest-tiers | y3EjD6Wx | 2026-11-15 | 1.72 | notes-fix | opus | Next line | : chat 29, Opus medium:** fix the list above as one pass (the T4 cart queue 20.6-23.7 s is most of it: spread the buyers' x/d so they do not overlap, time the throws), re |
| protest-tiers | YHwymye6 | 2026-11-15 | 0.64 | notes-fix | opus | Next line | : Sam's notes on animatic 3: Opus medium** (deciding and fixing; clips with `final OUT --small --span T0 T1`; splice fixed seconds into `animations/drafts/protest-tiers-a |
| protest-tiers | WrfuARd8 | 2026-11-15 | 1.89 | notes-fix | opus | Next line | : chat 17, Opus medium (a fix round from a clear list):** clear the pre-flight gate: fix what is cheap (draw_order names 'haze'; `solids(t)` from `scene()`; EFFECTS/JOKE_ |
| protest-tiers | ZjMsCU2X | 2026-11-16 | 2.04 | notes-fix | opus | Next line | : Sam's notes on animatic 3: Opus medium** (deciding and fixing; clips with `final OUT --small --span T0 T1`; splice fixed seconds into `animations/drafts/protest-tiers-a |
| protest-tiers | fUnh2ebC | 2026-11-16 | 1.04 | notes-fix | opus | Next line | : Sam's notes on animatic 3: Opus medium** (deciding and fixing; clips with `final OUT --small --span T0 T1`; splice fixed seconds into `animations/drafts/protest-tiers-a |
| protest-tiers | PxHVscKG | 2026-11-16 | 2.17 | notes-fix | opus | Next line | : Sam's notes on animatic 3: Opus medium** (deciding and fixing; clips with `final OUT --small --span T0 T1`; splice fixed seconds into `animations/drafts/protest-tiers-a |
| protest-tiers | buMNDyqC | 2026-11-16 | 2.37 | notes-fix | opus | Next line | : Sam's notes on animatic 3: Opus medium** (deciding and fixing; clips with `final OUT --small --span T0 T1`; splice fixed seconds into `animations/drafts/protest-tiers-a |
| protest-tiers | 9T68pWhJ | 2026-11-16 | 1.93 | notes-fix | opus | Next line | : Sam's notes on animatic 3: Opus medium** (deciding and fixing; clips with `final OUT --small --span T0 T1`; splice fixed seconds into `animations/drafts/protest-tiers-a |
| protest-tiers | WCdTryPx | 2026-11-16 | 1.84 | notes-fix | opus | Next line | : Sam's notes on animatic 3: Opus medium** (deciding and fixing; clips with `final OUT --small --span T0 T1`; splice fixed seconds into `animations/drafts/protest-tiers-a |
| protest-tiers | 1iA3rAkc | 2026-11-16 | 1.61 | notes-fix | opus | Next line | : Sam's notes on animatic 3: Opus medium** (deciding and fixing; clips with `final OUT --small --span T0 T1`; splice fixed seconds into `animations/drafts/protest-tiers-a |
| protest-tiers | Z8MkgqgJ | 2026-11-16 | 1.93 | notes-fix | opus | Next line | : Sam's notes on animatic 3: Opus medium** (deciding and fixing; clips with `final OUT --small --span T0 T1`; splice fixed seconds into `animations/drafts/protest-tiers-a |
| protest-tiers | 4GqmdLLG | 2026-11-16 | 1.11 | notes-fix | opus | Next line | : Sam's notes on animatic 3: Opus medium** (deciding and fixing; clips with `final OUT --small --span T0 T1`; splice fixed seconds into `animations/drafts/protest-tiers-a |
| protest-tiers | x2hoKUTw | 2026-11-16 | 0.50 | notes-fix | opus | Next line | : Sam's notes on animatic 3: Opus medium** (deciding and fixing; clips with `final OUT --small --span T0 T1`; splice fixed seconds into `animations/drafts/protest-tiers-a |
| protest-tiers | wbXWvRcX | 2026-11-16 | 1.67 | notes-fix | opus | Next line | : Sam's notes on animatic 3: Opus medium** (deciding and fixing; clips with `final OUT --small --span T0 T1`; splice fixed seconds into `animations/drafts/protest-tiers-a |
| protest-tiers | PBhZ3Uhj | 2026-11-16 | 1.39 | notes-fix | opus | Next line | : Sam's notes on animatic 3: Opus medium** (deciding and fixing; clips with `final OUT --small --span T0 T1`; splice fixed seconds into `animations/drafts/protest-tiers-a |
| protest-tiers | hTSQHptf | 2026-11-16 | 1.62 | notes-fix | opus | Next line | : Sam's notes on animatic 3: Opus medium** (deciding and fixing; clips with `final OUT --small --span T0 T1`; splice fixed seconds into `animations/drafts/protest-tiers-a |
| protest-tiers | BgR8yGU5 | 2026-11-16 | 2.08 | notes-fix | opus | Next line | : Sam's notes on animatic 3: Opus medium** (deciding and fixing; clips with `final OUT --small --span T0 T1`; splice fixed seconds into `animations/drafts/protest-tiers-a |
| protest-tiers | Lfps9Wvp | 2026-11-16 | 1.58 | notes-fix | opus | Next line | : Sam's notes on animatic 3: Opus medium** (deciding and fixing; clips with `final OUT --small --span T0 T1`; splice fixed seconds into `animations/drafts/protest-tiers-a |
| protest-tiers | vjkRpdfh | 2026-11-16 | 5.48 | notes-fix | opus | Next line | : Sam's notes on animatic 3: Opus medium** (deciding and fixing; clips with `final OUT --small --span T0 T1`; splice fixed seconds into `animations/drafts/protest-tiers-a |
| remakes | pyaZuURL | 2026-11-10 | 1.35 | notes-fix | opus | Next line |  (Opus, high):** the soft foot shadows (Sam Q3), fix the pass-2 faults below, then pass 3 (`critique.py pack` on `spec_r1/2/3.json`, a NEW helper each); a fault surviving |
| remakes | fbWX8jpn | 2026-11-10 | 1.93 | notes-fix | opus | Next line |  (Opus, high):** the town's pass-2 faults (below), then critique pass 3 of all three sets, a NEW helper each (rule 89, parts S and O). The spec files are git-ignored and  |
| remakes | 8zsn2sET | 2026-11-10 | 0.56 | notes-fix | - | cost record | Remakes: notes round on animatic 1 (Opus, medium) |
| blessed | x47nKBwR | 2026-11-12 | 1.53 | people | opus | Done line |  (r2 chat 1):** 35 "will"; 38 music from the van; 40 deeper sigh, +0.6 s; 44 newsreader's voice 1 s before the cut (TV room +1 s); 45 newsreader on the front face with li |
| brexit-is-done |  | 2026-11-23 | 1.85 | people | - | cost record | cast |
| disgraced | Qe2d9ccU | 2026-11-30 | 0.78 | people | opus | Done line | :** Plan (14.7%), Sam's answers, Huw face (pick B), cast, living room, two-shot turned to camera, acting list, performance layer `source/disgraced.py` on STAND-IN times;  |
| dwpd | wXb8eykz | 2026-11-30 | 2.24 | people | - | Done line | :** the screen character (cast sheet passed two critique hunts, sent); shirt and trousers and the turn towards her (sent); plan, shots and acting list (Sam: Y to all, plu |
| huang |  | 2026-12-03 | 3.08 | people | - | cost record | cast |
| huang | VK6JGvM5 | 2026-12-03 | 2.34 | people | - | cost record | cast |
| huang | ewMPRzyX | 2026-12-03 | 1.69 | people | - | cost record | cast |
| huang |  | 2026-12-03 | 2.49 | people | - | cost record | cast |
| huang | yi7wjqx5 | 2026-12-03 | 2.09 | people | - | cost record | cast |
| milburn | N2F9oPoi | 2026-11-18 | 2.50 | people | opus | Next line | :** chat 9, Opus HIGH (new kit): (1) the three-quarter kit through `propose.py` (Sam's Y to the top pick in advance, Decisions 23:07), build it, remodel the cast, small c |
| patriots5 | tWyb2oNY | 2026-11-27 | 3.22 | people | - | Done line | :** redesign chat 1: the Patriot (sheet v2, Sam's look pending). Plan chat 1: brief checklist, shots, acting list, estimate 15.4%; Danny's photos and face tool (pick B);  |
| patriots5 | brNBUKHB | 2026-11-29 | 5.20 | people | opus | Next line |  (Opus medium, chat 25, a round of notes):** Sam's rows 39-41: the moonlight round the Patriot, not from his face; the tower's LEFT arm clipping (third time: find why the |
| protest-tiers | 17XjNRhV | 2026-11-12 | 1.20 | people | opus | Next line | :** the research chat (Opus high, opened 12 Nov); then pencil roughs of the four scenes using its lessons (Opus high), one labelled sheet, sent with Q3-Q7; then the cast  |
| protest-tiers | rdxgcQf2 | 2026-11-14 | 0.22 | people | opus | Next line | : the cast (Opus high), only after Sam's answers:** protester, riot officer x4 forces, hooded rioter, moped + riders; drawn alone and critiqued (rule 89). Answers come ba |
| protest-tiers | bsyhavXp | 2026-11-14 | 2.59 | people | opus | Next line | : the cast (Opus high):** protester, riot officer x4 forces, hooded rioter, moped + riders; Glimpses, drawn alone and critiqued (rule 89); first test of the people kit (r |
| protest-tiers | 34R5mkDm | 2026-11-14 | 1.25 | people | opus | cost record | Protests cast chat 7 |
| protest-tiers | ybTh1KsF | 2026-11-15 | 1.27 | people | opus | Next line | : chat 9 (Opus, high): the sets stage.** Sam, 15 Nov: "Go straight to the sets" (Y: cast closed as sent, no glimpse pass; the film goes on past its 21.5% budget, now 22.7 |
| blessed | Wqn8jXCT | 2026-11-12 | 1.75 | plan | opus | Next line | : Opus, HIGH, chat 2 of 8:** (a) plan gates2 beat by beat in the notes (acting list): the pack on BOTH sides as before (drop G2_PART), Brand big and purposeful (camera fr |
| blessed | gqTMEJuh | 2026-11-13 | 2.25 | plan | opus | Next line | : chat 2 of 8, Opus MEDIUM (a round of notes, plan agreed):** (1) N11 cell look (escort, from T['cell']+ESC_STOP): head front-on; pupils right to the corners WITH a small |
| grand-theft-autism | f91knToG | 2026-11-20 | 0.69 | plan | opus | Next line |  (00:30 UK, 20 Nov): Opus, high effort, a fresh chat: the Plan stage: game references (search order in job-packs Plan, but game-only per Sam), staging of every shot, acti |
| grand-theft-autism | ymra4t6z | 2026-11-20 | 2.19 | plan | opus | Next line | : Opus medium: the headphones rebuilt as a solid prop resting on her (plan in the brief checklist's last item), no neckline on bare tops; five angles at full size beside  |
| grand-theft-autism | 3k5qmUff | 2026-11-22 | 1.53 | plan | opus | Next line | : chat 34, Opus high: first finish L3 (watchable reference of leaning out of a car window and back: film stills, behind-the-scenes, video frames; key poses and planted co |
| huang | mwZiQBGp | 2026-12-03 | 1.64 | plan | - | Done line | : hair 2 is his cut; rule 97 widened (the whole way is the standard for hair); answered how and the facial hair question (lesson.md: the way carries over, the solid shell |
| huang | PKc489LS | 2026-12-04 | 1.43 | plan | - | Done line | : hair 2 is his cut; rule 97 widened (the whole way is the standard for hair); answered how and the facial hair question (lesson.md: the way carries over, the solid shell |
| huangderful | nG8XTjX1 | 2026-12-04 | 2.97 | plan | opus | Done line |  this chat (section 2 plan, 5 Dec):** references found and filed (`references/huangderful/lobby-return`: 7 news photos of the staff cheering his return, which also show t |
| milburn | jtQfGmaz | 2026-11-17 | 1.14 | plan | - | Done line | :** plan answered (Sam, 17 Nov: all my picks; no new photos, use what we have; NO showstopper shots; estimates Option 1). People kit: all 5 drawn from `story/milburn-peop |
| protest-tiers | WjJXBueP | 2026-11-12 | 1.02 | plan | opus | Next line | :** Plan, Opus high (chat 1 of 8): reference search (reporting + photos per event), brief checklist, estimate, staging, questions. |
| remakes | cqBrVaBo | 2026-11-10 | 0.94 | plan | - | Done line |  (10 Nov, planning, Opus high):** brief checklist, estimate 14.5% (Sam: the full version), shots and acting list, Sam's answers (Decisions below), all 24 references filed |
| acting-review-3-dec | vRZxyjjY | 2026-12-03 | 1.11 | process | - | a job, not a film | auto |
| blessed | b9kiWsnh | 2026-11-12 | 1.83 | process | opus | Next line | : chat 2 of 8, Opus MEDIUM (Sam: Y to the cost alarm, 12 Nov):** 50, 51 first, then 33 (try rows 3.5/3.15/2.8/2.45 in ST.STAGE court_out press, wider half; rows 3.2-2.0 l |
| budget-job |  | 2026-11-11 | 0.78 | process | - | a job, not a film | auto |
| catalogue-finder-job | 1X7eM67H | 2026-12-03 | 1.78 | process | - | a job, not a film | process |
| check-audit | 4nLQXGZU | 2026-11-26 | 2.55 | process | - | a job, not a film | plan |
| check-audit | UcpFV4zp | 2026-11-26 | 1.43 | process | opus | a job, not a film | auto |
| check-audit | GFpQDLw5 | 2026-11-27 | 2.44 | process | opus | a job, not a film | auto |
| check-audit |  | 2026-11-27 | 2.47 | process | - | a job, not a film | tool job: R8 chat 4 |
| check-audit |  | 2026-11-27 | 1.57 | process | - | a job, not a film | tool |
| check-repairs | 32fBh3ea | 2026-11-21 | 2.72 | process | - | a job, not a film | auto |
| check-repairs | 7e6Ap2Nx | 2026-11-21 | 2.24 | process | opus | a job, not a film | cost-audit |
| check-repairs |  | 2026-11-22 | 2.95 | process | - | a job, not a film | cost-audit-2 |
| cost-diagnosis | UVwZg658 | 2026-11-13 | 1.63 | process | opus | a job, not a film | auto |
| cost-diagnosis | ZwP6ssza | 2026-11-13 | 2.26 | process | opus | a job, not a film | auto |
| cost-diagnosis | 5SNYuo23 | 2026-11-13 | 1.46 | process | opus | a job, not a film | auto |
| cost-diagnosis | U1qtkXnk | 2026-11-13 | 1.07 | process | opus | a job, not a film | auto |
| cost-diagnosis | qFySTEMa | 2026-11-13 | 1.45 | process | opus | a job, not a film | auto |
| cost-diagnosis | 1txWGu2s | 2026-11-16 | 1.68 | process | opus | a job, not a film | auto |
| cost-diagnosis | URhZBW1d | 2026-11-16 | 1.51 | process | opus | a job, not a film | auto |
| cost-fixes | t9pN5DNB | 2026-11-17 | 0.32 | process | opus | a job, not a film | auto |
| cost-fixes | BT6UnfMR | 2026-11-17 | 0.55 | process | opus | a job, not a film | auto |
| cost-job | kLQzZL9E | 2026-11-13 | 0.73 | process | - | a job, not a film | Blessed usage spike investigation (cost diagnosis) |
| cost-spike-fix | tpyQsMqf | 2026-11-27 | 2.86 | process | opus | a job, not a film | tools |
| cost-spike-fix | QzRCy7gL | 2026-11-27 | 2.82 | process | opus | a job, not a film | replay test 2 + savings S1-S4 |
| cost-spike-fix | QMQ25GUv | 2026-11-27 | 2.15 | process | opus | a job, not a film | tool |
| cost-spike-fix | UCLbhHgB | 2026-11-27 | 2.29 | process | opus | a job, not a film | auto |
| cost-spike-fix | 6FKWQLTr | 2026-11-27 | 2.60 | process | opus | a job, not a film | auto |
| cost-spike-fix | Xc1yWAPD | 2026-11-27 | 1.66 | process | opus | a job, not a film | auto |
| cost-spike-fix | whEzbCf5 | 2026-11-29 | 0.47 | process | opus | a job, not a film | auto |
| instructions-cleanup |  | 2026-11-29 | 1.18 | process | - | a job, not a film | tool |
| kit-test-marks | FWwQSeD5 | 2026-12-03 | 1.23 | process | - | a job, not a film | process |
| milburn | afreiGz7 | 2026-11-17 | 1.82 | process | opus | Next line | :** chat 2, Opus high: `handover.py start`; copy satire_template to source/milburn.py (people from the kit as Protest Tiers does), Cabinet Room in `story/milburn-places.t |
| morning-report | NeB9PDsL | 2026-11-13 | 2.59 | process | - | a job, not a film | auto |
| morning-report | AVpQFPJC | 2026-11-13 | 3.12 | process | - | a job, not a film | auto |
| morning-report | yqRCNLTk | 2026-11-13 | 2.27 | process | - | a job, not a film | auto |
| morning-report | YXbqQZrK | 2026-11-14 | 2.81 | process | - | a job, not a film | auto |
| morning-report | dT8y1HBf | 2026-11-14 | 1.98 | process | - | a job, not a film | auto |
| morning-report | k16YgFGo | 2026-11-14 | 1.03 | process | - | a job, not a film | auto |
| morning-report | F7Vt9TkT | 2026-11-14 | 1.73 | process | - | a job, not a film | auto |
| morning-report | 9Upwuu2a | 2026-11-14 | 1.69 | process | - | a job, not a film | auto |
| morning-report | 9YsjQrS5 | 2026-11-14 | 2.82 | process | opus | a job, not a film | auto |
| morning-report | vwY9CrQp | 2026-11-14 | 1.48 | process | sonnet | a job, not a film | auto |
| morning-report | p6M6zcNQ | 2026-11-14 | 3.00 | process | - | a job, not a film | auto |
| morning-report | SXdo5WRX | 2026-11-15 | 2.33 | process | sonnet | a job, not a film | auto |
| morning-report | uJqyQLyE | 2026-11-17 | 5.21 | process | sonnet | a job, not a film | auto |
| morning-report | JqxMKrnY | 2026-11-17 | 3.54 | process | sonnet | a job, not a film | auto |
| morning-report | R9wnb2E4 | 2026-11-22 | 2.71 | process | sonnet | a job, not a film | auto |
| morning-report | SG7LSbMz | 2026-12-02 | 2.26 | process | sonnet | a job, not a film | auto |
| next-chat-prompt | HB8qkisw | 2026-11-29 | 0.14 | process | - | a job, not a film | auto |
| one-route-kit | 8DGeE7tt | 2026-11-20 | 2.57 | process | opus | a job, not a film | auto |
| one-route-kit | 2ELCb3pf | 2026-11-20 | 2.51 | process | - | a job, not a film | auto |
| one-route-kit | 6BnTRWBH | 2026-11-20 | 1.81 | process | opus | a job, not a film | auto |
| one-route-kit | DQgkctz3 | 2026-12-03 | 0.90 | process | opus | a job, not a film | auto |
| overnight-run | U2i4kdHY | 2026-11-13 | 0.93 | process | - | a job, not a film | auto |
| overnight-run | RurGyqYb | 2026-11-14 | 2.60 | process | - | a job, not a film | auto |
| overnight-run | CQpGGVwL | 2026-11-14 | 2.55 | process | - | a job, not a film | auto |
| overnight-run | efjmrxRq | 2026-11-14 | 2.39 | process | - | a job, not a film | auto |
| overnight-run | L3ucQY7M | 2026-11-14 | 2.15 | process | - | a job, not a film | auto |
| overnight-run | Y3fTvpsS | 2026-11-14 | 2.53 | process | - | a job, not a film | auto |
| overnight-run | ozFgSQje | 2026-11-14 | 2.65 | process | - | a job, not a film | auto |
| overnight-run | iBMMkCnd | 2026-11-14 | 2.78 | process | - | a job, not a film | auto |
| plainwords-captions | sbqVg7H7 | 2026-12-04 | 0.55 | process | - | a job, not a film | process |
| preflight-audit | 15JpJvpH | 2026-11-13 | 3.24 | process | opus | a job, not a film | auto |
| preflight-audit | ncS7n2dA | 2026-11-13 | 2.95 | process | opus | a job, not a film | auto |
| process-breakdown | kXLbxSJW | 2026-12-02 | 1.08 | process | - | a job, not a film | process |
| proposal-route | 8uxJdi5n | 2026-11-15 | 3.01 | process | - | a job, not a film | auto |
| proposal-route | YDbMUWBu | 2026-11-15 | 8.33 | process | opus | a job, not a film | auto |
| proposal-route | n6JstEvw | 2026-11-15 | 3.23 | process | opus | a job, not a film | auto |
| proposal-route | aG9jsVKS | 2026-11-15 | 3.81 | process | opus | a job, not a film | auto |
| proposal-route | oTkgSr1b | 2026-11-15 | 4.76 | process | opus | a job, not a film | auto |
| proposal-route | 85df5gdb | 2026-11-15 | 2.12 | process | opus | a job, not a film | auto |
| proposal-route | oUuX8W5f | 2026-11-15 | 2.37 | process | opus | a job, not a film | auto |
| proposal-route | bnqAdPS7 | 2026-11-16 | 1.89 | process | opus | a job, not a film | auto |
| proposal-route | 73BMVcLY | 2026-11-16 | 2.96 | process | opus | a job, not a film | auto |
| proposal-route | grYYHUrv | 2026-11-16 | 1.13 | process | - | a job, not a film | auto |
| proposal-route | d675UK2u | 2026-11-16 | 1.26 | process | - | a job, not a film | auto |
| proposal-route | CyjqFNeP | 2026-11-16 | 2.80 | process | - | a job, not a film | auto |
| proposal-route | 74XiHZue | 2026-11-16 | 1.30 | process | - | a job, not a film | auto |
| proposal-route | cZcEr3wf | 2026-11-16 | 2.12 | process | - | a job, not a film | auto |
| proposal-route | TRW9D8DW | 2026-11-16 | 1.96 | process | opus | a job, not a film | auto |
| proposal-route | GQFgHZjQ | 2026-11-16 | 2.01 | process | opus | a job, not a film | auto |
| proposal-route | uCjDpSbc | 2026-11-17 | 2.77 | process | opus | a job, not a film | auto |
| proposal-route | mPcFDvtv | 2026-11-17 | 1.72 | process | opus | a job, not a film | auto |
| proposal-route | npbyKekq | 2026-11-17 | 2.38 | process | opus | a job, not a film | auto |
| proposal-route |  | 2026-11-17 | 0.99 | process | - | a job, not a film | rule 11 gate build |
| proposal-route | vnbMGv5T | 2026-11-17 | 2.78 | process | opus | a job, not a film | auto |
| proposal-route | Nsi8i8BA | 2026-11-19 | 6.09 | process | opus | a job, not a film | auto |
| proposal-route | yAH6EYJT | 2026-11-19 | 4.14 | process | opus | a job, not a film | auto |
| proposal-route | hrM7cxWW | 2026-11-19 | 2.59 | process | sonnet | a job, not a film | auto |
| proposal-route | mo9fVyj1 | 2026-11-19 | 0.88 | process | opus | a job, not a film | auto |
| proposal-route | fXgJK9oq | 2026-11-19 | 3.19 | process | opus | a job, not a film | auto |
| proposal-route | 1MgDWZdo | 2026-11-20 | 0.45 | process | - | a job, not a film | auto |
| proposal-route | CHNerQby | 2026-11-20 | 0.79 | process | - | a job, not a film | auto |
| proposal-route | 5Jo1pdzY | 2026-11-20 | 1.63 | process | - | a job, not a film | auto |
| proposal-route | gr9HLUfs | 2026-11-22 | 0.70 | process | - | a job, not a film | auto |
| proposal-route |  | 2026-11-22 | 5.91 | process | - | a job, not a film | milburn-lessons helpers |
| proposal-route |  | 2026-11-22 | 3.49 | process | - | a job, not a film | lessons-judging |
| proposal-route | VS4PF9Aa | 2026-11-22 | 1.46 | process | opus | a job, not a film | lessons-put-to-sam |
| proposal-route |  | 2026-11-22 | 0.91 | process | - | a job, not a film | could-not-test replay test |
| proposal-route | kpP1tyQ4 | 2026-11-22 | 1.58 | process | sonnet | a job, not a film | auto |
| proposal-route | xXsinsRV | 2026-11-23 | 2.47 | process | sonnet | a job, not a film | auto |
| proposal-route |  | 2026-11-23 | 1.92 | process | - | a job, not a film | lesson 7 steps 2-3 |
| proposal-route | cVwSbKkN | 2026-11-23 | 3.03 | process | opus | a job, not a film | tool |
| proposal-route | unde285d | 2026-11-23 | 2.72 | process | - | a job, not a film | auto |
| proposal-route | aRbDiMxK | 2026-11-23 | 2.76 | process | opus | a job, not a film | auto |
| proposal-route |  | 2026-11-23 | 3.89 | process | - | a job, not a film | learn |
| proposal-route | zS7D1T9N | 2026-11-23 | 0.51 | process | opus | a job, not a film | auto |
| proposal-route | Sahgw7hK | 2026-11-23 | 2.69 | process | opus | a job, not a film | rule proofs (chain A chat 5) |
| proposal-route | k2Z9Y6DN | 2026-11-23 | 2.82 | process | opus | a job, not a film | build |
| proposal-route | roZMAKSe | 2026-11-23 | 3.68 | process | opus | a job, not a film | auto |
| proposal-route | 5jkEg1t1 | 2026-11-23 | 1.03 | process | opus | a job, not a film | auto |
| proposal-route | QZ65iFUf | 2026-11-23 | 0.15 | process | opus | a job, not a film | auto |
| proposal-route | jXPsVWMa | 2026-11-23 | 1.34 | process | opus | a job, not a film | auto |
| proposal-route |  | 2026-11-25 | 1.92 | process | - | a job, not a film | build |
| proposal-route | sS8pLxQq | 2026-11-25 | 0.25 | process | opus | a job, not a film | auto |
| proposal-route |  | 2026-11-25 | 2.46 | process | - | a job, not a film | tool job: kit-tests-per-film (rule 90) built |
| proposal-route | 7adRJxjG | 2026-11-25 | 2.01 | process | - | a job, not a film | auto |
| proposal-route |  | 2026-11-25 | 1.53 | process | - | a job, not a film | planning |
| proposal-route | YkkK55xe | 2026-11-25 | 3.06 | process | opus | a job, not a film | auto |
| proposal-route | 1io26QhN | 2026-11-26 | 0.18 | process | opus | a job, not a film | auto |
| proposal-route | yMN1w4UA | 2026-11-26 | 0.78 | process | opus | a job, not a film | auto |
| proposal-route |  | 2026-11-27 | 5.13 | process | - | a job, not a film | seeing test: build + blind judges |
| proposal-route | t9BAa9pC | 2026-11-27 | 2.83 | process | opus | a job, not a film | auto |
| proposal-route | N1Sg4J36 | 2026-11-29 | 2.30 | process | opus | a job, not a film | auto |
| proposal-route |  | 2026-12-04 | 2.87 | process | - | a job, not a film | process |
| proposal-route | RTgmrktg | 2026-12-04 | 2.12 | process | opus | a job, not a film | auto |
| proposal-route | Xc1TZCV4 | 2026-12-04 | 2.41 | process | opus | a job, not a film | auto |
| proposal-route | D44q3JrY | 2026-12-04 | 1.48 | process | opus | a job, not a film | auto |
| proposal-route | hjXdWmKW | 2026-12-04 | 2.45 | process | opus | a job, not a film | auto |
| proposal-route | c57zLjHf | 2026-12-04 | 3.24 | process | opus | a job, not a film | auto |
| proposal-route | Uc3pCTNV | 2026-12-04 | 0.57 | process | opus | a job, not a film | auto |
| proposal-route | fGCLbwtr | 2026-12-05 | 2.66 | process | opus | a job, not a film | auto |
| protest-tiers | CgYaSUFB | 2026-11-12 | 2.05 | process | opus | Next line | : chat 2 of 8, Opus HIGH:** (1) research for note B (books, studio talks, animation guides on crowds and big action staging), written as a short guide proposal; (2) Novem |
| protest-tiers | QkukuJUL | 2026-11-12 | 0.67 | process | opus | Next line | :** the research job's chat 3 (Opus high): lessons + this film re-staged as a proposal (frame study done 12 Nov, `research/framing-study.jpg`); then pencil roughs of the  |
| r16-startup-trim | CLVQB2Xq | 2026-11-29 | 1.34 | process | opus | a job, not a film | auto |
| r16-startup-trim | HyntKx79 | 2026-11-29 | 2.50 | process | opus | a job, not a film | tool |
| r16-startup-trim | wuX5b2ZJ | 2026-11-29 | 0.67 | process | opus | a job, not a film | auto |
| ranking-list | Grm8RS2E | 2026-11-13 | 2.58 | process | - | a job, not a film | auto |
| ranking-list | yqRCNLTk | 2026-11-13 | 1.57 | process | - | a job, not a film | auto |
| ranking-list | 5Z737NbE | 2026-11-14 | 1.86 | process | - | a job, not a film | auto |
| real-cost | uJ5MaEVZ | 2026-11-19 | 1.86 | process | sonnet | a job, not a film | auto |
| real-cost-answer | n1AV2QTE | 2026-11-27 | 0.37 | process | - | a job, not a film | auto |
| right-first-time | mRnscTke | 2026-12-04 | 2.11 | process | - | a job, not a film | process |
| right-first-time | RTgmrktg | 2026-12-04 | 1.97 | process | - | a job, not a film | process |
| right-first-time | Xc1TZCV4 | 2026-12-04 | 2.19 | process | - | a job, not a film | process |
| right-first-time | D44q3JrY | 2026-12-04 | 2.05 | process | - | a job, not a film | process |
| right-first-time | hjXdWmKW | 2026-12-04 | 2.46 | process | - | a job, not a film | process |
| right-first-time | c57zLjHf | 2026-12-04 | 0.82 | process | - | a job, not a film | process |
| right-first-time | Uc3pCTNV | 2026-12-04 | 0.04 | process | - | a job, not a film | process |
| right-first-time | fGCLbwtr | 2026-12-05 | 2.43 | process | - | a job, not a film | process |
| right-first-time | sDhi9QaZ | 2026-12-05 | 1.89 | process | - | a job, not a film | process |
| seeing-test | ZPKGH4pf | 2026-11-27 | 0.47 | process | opus | a job, not a film | auto |
| seeing-test |  | 2026-11-27 | 3.63 | process | - | a job, not a film | build and score watch test |
| seeing-test |  | 2026-11-27 | 1.04 | process | - | a job, not a film | build: watch only changed |
| system-audit-12-nov |  | 2026-11-12 | 1.25 | process | - | a job, not a film | auto |
| system-audit-12-nov |  | 2026-11-12 | 1.61 | process | - | a job, not a film | auto |
| tool-audit-job |  | 2026-12-02 | 2.30 | process | - | a job, not a film | plan |
| tool-audit-job | pDqe89wL | 2026-12-02 | 1.80 | process | opus | a job, not a film | process |
| tool-audit-job | 1X7eM67H | 2026-12-03 | 2.36 | process | opus | a job, not a film | auto |
| tool-audit-job | B69seVSu | 2026-12-03 | 2.91 | process | opus | a job, not a film | process |
| tool-audit-job | aoXmPmrC | 2026-12-03 | 3.91 | process | opus | a job, not a film | auto |
| tool-job | HhMYCxhU | 2026-11-11 | 1.33 | process | - | a job, not a film | Link barrel clipping fix (became the 11 Nov tool job) |
| tool-job-universal-handover |  | 2026-11-11 | 0.32 | process | - | a job, not a film | auto |
| trial_lineup | BiM3HNJw | 2026-11-29 | 1.41 | process | - | Next line | : none in this trial. The budget chat reads the Results and the cost breakdown. |
| blessed | uZL5ZqGE | 2026-11-12 | 0.05 | routine | - | cost record | Blessed chat 6 of 8: critique + round-1 clips |
| blessed | f4MQYM67 | 2026-11-13 | 1.39 | routine | opus | Next line | : chat 5 of 8, OPUS medium:** animatic 4 render stopped at frame 0 (13 Nov, chat 4): the film's own arm check says Russell Brand's L arm has the elbow folded back across  |
| brexit-is-done | J1wn1Tcp | 2026-11-25 | 4.30 | routine | opus | Next line |  (Opus high):** first, Sam's Y (25 Nov, chat 13, Q1): "the full kit tests run only when a chat changed a shared tool, and always before an animatic and a final render; a  |
| brexit-is-done | J4bXB2Vq | 2026-11-26 | 4.09 | routine | sonnet | Next line | : SONNET (routine: animatic). Sam typed "Once you get to animatic stage, override everything and deliver the animatic": render with Override (log each skip, "Checks: skip |
| brexit-is-done | skafaBnP | 2026-11-26 | 0.81 | routine | sonnet | Next line | : chat 41 (SONNET): pre-flight, animatic (whole film, --small; the nods of May 3.4-5.6, Kemi 17.0-19.2, Blair 26.8-29.4 and Kemi's point 13.5-16 are Sam's to look at in i |
| brexit-is-done | XBaMGZfc | 2026-11-27 | 1.49 | routine | sonnet | Next line | : chat 41 (SONNET): pre-flight, animatic (whole film, --small; the nods of May 3.4-5.6, Kemi 17.0-19.2, Blair 26.8-29.4 and Kemi's point 13.5-16 are Sam's to look at in i |
| disgraced | yhhndj73 | 2026-11-29 | 0.10 | routine | - | Done line | : brief saved (chat 1). Next: Sonnet, Plan stage (Sam asked for Sonnet wherever possible): staging, estimate, questions; kit tests at film start. |
| dwpd | HDf9BbPJ | 2026-12-04 | 1.73 | routine | sonnet | Next line |  (chat 11, Sonnet):** look at frames 47.0-50.6 s at full size (sheet in the hand at the pinch, swing, the drop, the chair's roll against the desk leg and her feet); then  |
| grand-theft-autism | kpoDgFWX | 2026-11-19 | 2.67 | routine | - | Done line | : the 3.5 s opening, `source/gta_opener.py` (MAP at the top). Renders in about 1 minute. |
| grand-theft-autism | xXruR19h | 2026-11-20 | 1.09 | routine | opus | Done line | : Change 1 finished: gallery 0 false flags (900 drawings), Halo No-No and Milburn 0, version 4 still caught, kittests body_check_shot4_v4 and body_send_gate pass; send ga |
| grand-theft-autism | S8B6H3yv | 2026-11-22 | 0.56 | routine | opus | Next line | : chat 38, Opus high: FIRST re-render the middle grey clip through a writer that runs the body check, get the fresh critique (rule 89, new helper), send it to Sam (send t |
| grand-theft-autism |  | 2026-11-23 | 2.51 | routine | - | cost record | rule + animatic v5 |
| milburn | NHfhpT4Y | 2026-11-18 | 1.82 | routine | sonnet | Next line | :** chat 11, Sonnet (routine): animatic 1 updated: first the handover check's routine items (rule 41: `posecheck.py look` then `seen` for the 11 body moves it lists, at p |
| patriots5 | VxKFrqG5 | 2026-11-29 | 2.32 | routine | opus | Next line |  (Opus medium, a round of notes):** 1) wire actcheck into the animatic's picture checks (I told Sam it stops an animatic with weak acting: make that true, COULD NOT TEST  |
| patriots5 |  | 2026-11-30 | 2.09 | routine | - | cost record | animatic |
| protest-tiers | xQrZzs91 | 2026-11-13 | 1.51 | routine | opus | Done line |  (13 Nov, chat 4):** pencil sketches of the four re-staged scenes (`source/protest_tiers_roughs.py`, sheet with safe area, eye level, focus by beat, movement); critique h |
| protest-tiers | AKoHBNTw | 2026-11-15 | 0.67 | routine | sonnet | Next line | : chat 19, Sonnet (routine: render, finish, send):** `python3 source/protest_tiers.py final OUT --small --faults-named` (or the job pack's animatic command), then `python |
| protest-tiers | dexWX6xo | 2026-11-16 | 2.13 | routine | opus | Next line | : Opus medium, Germany G1-G10** (plan below), then clips of Germany to Sam; once Sam's Y on all, hand to Sonnet for the front-half animatic (Spain + Germany only, `final  |
| protest-tiers | ptNupK7h | 2026-11-16 | 1.72 | routine | opus | Next line | : Opus medium, Germany G1-G10** (plan below), then clips of Germany to Sam; once Sam's Y on all, hand to Sonnet for the front-half animatic (Spain + Germany only, `final  |
| remakes | dMz4dMHA | 2026-11-11 | 0.19 | routine | sonnet | Next line | :** the final render (Sonnet, medium: notes/archive/remakes-final-handover.md), Sam's clear yes given, no check sheets. In parallel, the tool job (Opus, high: notes/tool-job-univ |
| blessed |  | 2026-11-11 | 2.04 | unknown | - | no chat id | est.: chat not visible in the app (earlier account) |
| blessed |  | 2026-11-11 | 2.05 | unknown | - | no chat id | est.: chat not visible in the app (earlier account) |
| blessed |  | 2026-11-11 | 8.89 | unknown | - | no chat id | est.: chat not visible in the app (earlier account) |
| blessed |  | 2026-11-11 | 3.61 | unknown | - | no chat id | est.: chat not visible in the app (earlier account) |
| blessed |  | 2026-11-11 | 2.39 | unknown | - | no chat id | est.: chat not visible in the app (earlier account) |
| blessed |  | 2026-11-11 | 2.10 | unknown | - | no chat id | est.: chat not visible in the app (earlier account) |
| brexit-is-done | AUCetdtu | 2026-11-26 | 0.24 | unknown | - | no saves found | auto |
| disgraced |  | 2026-11-30 | 2.26 | unknown | - | cost record | round |
| disgraced |  | 2026-11-30 | 0.94 | unknown | - | cost record | notes |
| dwpd |  | 2026-12-04 | 4.09 | unknown | - | cost record | notes |
| grand-theft-autism |  | 2026-11-22 | 1.61 | unknown | - | cost record | round |
| grand-theft-autism | yAU8XnDt | 2026-11-22 | 1.93 | unknown | - | no saves found | auto |
| grand-theft-autism |  | 2026-11-23 | 1.08 | unknown | - | cost record | notes |
| grand-theft-autism | mtpinWgm | 2026-11-23 | 0.20 | unknown | - | no saves found | auto |
| grand-theft-autism |  | 2026-11-23 | 2.00 | unknown | - | cost record | notes |
| patriots5 |  | 2026-11-28 | 1.90 | unknown | - | cost record | notes |
| patriots5 |  | 2026-11-29 | 1.52 | unknown | - | cost record | notes |
| patriots5 |  | 2026-11-29 | 1.88 | unknown | - | cost record | notes |
| patriots5 |  | 2026-11-30 | 2.01 | unknown | - | cost record | notes |
| protest-tiers | 2FapHZwZ | 2026-11-12 | 0.13 | unknown | - | cost record | European protests satire film |
| protest-tiers | TWFKPUgZ | 2026-11-12 | 0.15 | unknown | - | cost record | Protest Tiers pencil roughs (chat 4 of 8) |
| protest-tiers | xB4jU2qj | 2026-11-15 | 1.67 | unknown | opus | cost record | Protests chat 24: end scene |
| protest-tiers | K5d1GwHB | 2026-11-15 | 1.23 | unknown | opus | cost record | Protests chat 25 (Opus medium): Albania gags, effects, melee |
| protest-tiers | SwHTUH3R | 2026-11-15 | 0.99 | unknown | opus | cost record | Protests chat 26: Germany and France extra seconds |
| protest-tiers | bvTFaxZg | 2026-11-16 | 0.97 | unknown | - | no saves found | auto |
| remakes | egMj1SuN | 2026-11-11 | 0.34 | unknown | - | cost record | Remakes: blue banner in last shot |
| remakes-final-handover |  | 2026-11-11 | 0.31 | unknown | - | no chat id | auto |
| trial_lineup |  | 2026-11-11 | 2.65 | unknown | - | no chat id | auto |
| trial_lineup |  | 2026-11-11 | 1.56 | unknown | - | no chat id | auto |
| trial_link |  | 2026-11-11 | 1.90 | unknown | - | no chat id | auto |
