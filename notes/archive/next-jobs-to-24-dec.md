# Next jobs (the project's shared job list; each job keeps its own section)

## Cost cutting, step I: one engine for new films (Sam's Y, 23 Dec; "I'd start now", 24 Dec): STARTED, chat 3
notes/cost-cutting-job.md. Opened 24 Dec by the cost cutting job's chat 1: do not open it again.

## The building-blocks trial (Sam's Y, 22 Dec; tool job, process cost; three Opus chats side by side): RUNNING
notes/building-blocks.md: seeing, faces, and body with movement, built apart from the kit; results shown to Sam together, then Sam decides.

## House of Commons set (Sam, 18 Dec: Q2 Y, Q3 Y, Q4 Y; plan chat session_01U3pKR1rafkLyt4q8xV6mey, Opus high)
Plan: notes/commons/construction-plan.md (read its sections 3, 4, 6, 7, "Sam's answers" and "For Claude" only). References: references/commons/.
Order: (a) name the front-benchers beside Burnham (besides Healey) and beside Badenoch from named photos of 17 Dec 2026 (Parliament TV stills + captioned news photos; Q2); (b) fix the room's sizes by lining our cameras up with the 12 stills on notes/commons/camera-angles.jpg; build the chamber once in 3D in metres (places kit + solid room + the Prepper house pattern), empty, looked at through all 12 cameras at phone size, new pieces critiqued alone (rule 89); (c) the practice shot: the full room from camera 2 (hundreds seated, stepped rows); (d) long hair, the solid long cut (Q3; costed on its own line: learning, not a film). Q1 needs no answer until a script.
Chat 2 (18 Dec, session_01U3pKR2kByQZKYbUhVCJgBb): (a) DONE: no news photo names them, so faces matched to
Parliament's official portraits; sheet notes/commons/front-benchers.jpg sent; sure: Rayner, Mahmood, Burghart;
likely Powell; unsure: Reeves (red jacket), Whately or Trott (purple dress): asked Sam. (b) BUILT, partly lined up:
source/commons_set.py; sheet notes/commons/empty-chamber-12-cameras.jpg sent; camera 1 not lined up, camera 9 off, no
carving yet, no critique yet. (c) and (d) NOT STARTED. Next: the plan file's "Next chat (build chat 3)".
Chat 3 (18 Dec, session_01U3pKQyDuUWbQk81QLCQEnz): (1) DONE cameras 1 and 9 lined up (room sizes solved with four
cameras; the Mace's crown points to the government side). (2) DONE carving and dressing, critique two hunts, fixed;
sheets sent. (3) DONE practice shot from camera 2, 240 MPs (story/commons-people.txt, source/commons_crowd.py), sent;
limit: people drawn as seen from level. (4) long hair NOT STARTED. Next: the plan file's "Next chat (build chat 4)".
Chat 4 (19 Dec, session_01U3pKQyMdZm6z3bikDdKPjw): long hair BUILT (three cuts, critiqued, sent) and the wig-look hairline fix (Sam's Y); waits on Sam's pick. Next: the plan file's "Next chat (build chat 5)".
Chat 5 (19 Dec, session_01U3pKQzq767NQVJSyRURRgv): faces from photos for all ten BUILT and picked (face tool, people lines, long cuts cm_*); red jacket = Haigh, purple dress = Trott (asked Sam); sheet has 6 faults, not sent. Next: the plan file's "Next chat (build chat 6)".

## Where things stand: body shapes returned to reserves (6 Dec, chat session_01GznaASXb3jugqGyFSiAkTm, Opus)
Rules that bite next: 15 (cost), 74 (acting list), Statement Two (say what must be learned first).
Done: job 1 settled (C1 no, C2-C4 ok); 2 beat sheet (R10) done; 7 limits (R13) done and proven live (9 Dec); 9 known fixes (R9) done; 5 (R15) labelled and test planned, Sam said N to running it (5 Dec); 10-12 closed (R2-R5, R11).
Done since: 3 looping lines (R17). 4 seated legs (R7): front, three-quarter and side done 5 Dec; crossed-legs step done 17 Dec (chat 18).
Next: job 8 half-turn heads (R6, Opus high; R17 done), its own chat, when Sam says go (6 Dec: asked Y/N, with Y/N on the full kit check after R7's shared change). Job 6 body shapes (R1) BACK IN RESERVES (Sam, 6 Dec: "Let's return this into reserves for now"). R15 fix DONE (17 Dec): opening a chat on another model than the film's Next line names is now refused (chain guard; kittest chain_model_lock, toolhealth line 'chainguard').
Needs Sam: Y/N start the half-turn heads (R6) in a new chat; Y/N the full kit check after R7's shared change. Printout cut-off stays at 120 lines (Sam, 5 Dec: "Keep 120").
For Claude (6 Dec end check, not this chat's, left named): FREEZE dwpd-final.mp4 not in films.json; who-uses-this index older than hairsheet/hat_size/huangderful; kittests_late_nov MAP stale.
Read: guides/job-packs.md tool-job section; the R-bullets below. For Claude: .claude/hooks/limits.py, source/stagelabel.py, notes/model-test/, notes/known-fixes.md.


## Rule 100's wider reach (Sam's Y to 1-3, 18 Dec; tool job, process cost; chat session_01U3pKR1GrdZTZn5pqSyVYLH): BUILT
- Sam's Y: 1 plans mark "NEW prop" / "KNOWN prop", one per row (template says so); 2 the bill is a new prop; 3 build.
- Built in source/propsheet.py ("props named in the plan"): plan_props reads the plan table; a NEW prop row names its
  drawing functions ("NEW prop, drawn in MODULE.function, ..."); the sheet cuts the prop from the film's own frames
  (sampled every 0.5 s; up to 3 per shot drawn at 2x with and without it). send_faults finds films by their plan too.
  Kittest prop_sheet_plan_reach (red on the old tool: the send step said nothing about Vetoed; green now);
  prop_sheet_rule still green. override_word was red before this change (rule 93 made sends advise): marked out-of-date.
- Vetoed: 5 rows marked (Axe, Kerosene bottle, Matchbox, Match, The bill; "Matchbox and match" split); all 5 sheets
  drawn (notes/props/vetoed/), none has a photo line or a look yet: the Vetoed chat's job (about 0.1% of a week each).
  The sheets show the matchbox almost wholly hidden in the fist and the match as a red dot, then a thin line.
- Limit: KNOWN reused props (the pistol, note 10) were outside the rule: closed for NEW films ("Every prop's real size", below).
- Branch not merged, named (start rule): claude/vetoed-lessons-repair-2 (another chat's work, 18 Dec).

## Every prop's real size (Sam's Y, 18 Dec; tool job, process cost; this chat a child of session_01U3pKQz1imyi8EDHnZ7c8DS): BUILT
- Why: Vetoed note 10, the reused pistol (prepper_cast.glock) drawn 1.8x; rule 100 saw only NEW prop rows.
- Count first (from code): props a row would list: DWP'd 7 (monitor, keyboard, mouse, forms, desk phone, bin, the
  note; no plan table), Coplifting about 16 (11 bakes and fridge products, till, coffee machine, cup, oven tray, bag),
  Huang-derful 3 (phones, cash, Santa hat), Vetoed 6 (bill, pistol, axe, bottle, matchbox, match; 6 rows already).
- Shown on Vetoed (scratch copy of its plan with the column, the pistol at 1.8x): named; a chat's "chosen" refused;
  free at 1x. Then built: template column "real size; drawn at (props)"; propsheet.plan_sizes / size_faults; a KNOWN
  prop off life size joins plan_props (photo, sheet, look). Kittest prop_size_every_row (red on the old tool, green).
  NEW films only: the four finished films' answers unchanged (compared old and new tool).
- Cost per new film (unmeasured estimate): one short cell per prop row, plus a one-line real size where sizes.SIZES
  lacks the kind (axe, match, matchbox, banknote, hat, bag, tray, bin, mouse, desk phone, bakes are missing).
  Removed: nothing (no step replaced). A reused prop at another size Sam chose costs a sheet and look (about 0.1%).
- Limits (said to Sam): the words check proves Sam said them, not what they mean; a prop drawn with no row at all is
  not found; a plain "1x" is trusted when the row names no code setting.

## Prop drawn with no plan row (Sam's Y to PRICE only, 18 Dec; not built, waits on Sam's Y to build)
- Tried (read-only, 13 Vetoed frames): every person's held props pass through views._person's j['props']; a wrap
  there found all six of Vetoed's props by their drawing functions (held_paper, prepper_cast.glock, trump_axe,
  bottle_prop, box_prop, match_prop), the pistol included. Places-kit pieces are already listed (propsheet.uses).
- Would build: sample the film's frames, list held-prop functions + places-kit kinds, advise on any with no plan row
  (rule 93). Misses: things never held that a film draws itself (DWP'd's monitor, keyboard, phone, bin; Huang-derful's
  cash on the furniture); those still rely on the plan row.
- Price: one tool chat, about 1.5-2% of a week (like r19-true-sizes $5.70, plan-gate $6.17; week = $366); per new
  film nothing extra unless it finds a missing row (one line to add). Removed: nothing.

## Uncanny guards (Sam: "Y to all, follow your highest confidence plan", 17 Dec; tool job, process cost)
Why: notes/acting-uncanny-analysis.md (Coplifting animatic 1's gasp and head shakes). Chat session_01U3pKQzGmA6feuuCqqK9GrS.
- DONE 17 Dec (in the kit, guides/acting-set.md "Uncanny guards"): head shake pupils ride with the face (no
  eyes-lead on a swing; point's before re-timed); 'surprise' split from 'startle' (actingset.USE: for / never for);
  'NAME slight|clear|big' sizes a gesture's face, mood + gesture cut at what Sam passed (actingset.lay / cap); no
  dropped jaw while the person talks (acting._talks_during); acting.check_gestures: startle over own words, no size
  on a slight face, a gesture no beat-sheet Move line names; beat-sheet template has a Move line. Kit tests:
  gesture_eyes_with_the_face, gesture_face_within_passed, gesture_checks_catch_uncanny.
- Talking strip (every gesture on a talking face with a mood, big and wide-shot size):
  notes/learn/acting-library/talkstrip.py; sent to Sam 17 Dec for pass/fail per gesture.
- Sam 17 Dec on the strip: all pass except the startle ("falls into the valley ... due to the timing"). FIXED in
  the kit: the startle re-timed as a reflex (flinch first, then the gasp, a moving hold, the look round, at rest
  before its end); the nod's and head shake's faces now ease out instead of snapping off; sigh and slump, which end
  held, are held by acting.pose instead of jumping back. Kittest gesture_ends_without_a_snap. Clip sent:
  animations/acting-startle-retimed.mp4. Sam then: "the mouth open for a small beat before it closed", "quarter of a
  second perhaps too brief": the gasp now stays open about half a second (drifting), then closes; the move is 2.2 s.
  Sam: "Better. All pass." (17 Dec): every gesture in the talking strip and the re-timed startle PASSED.
- NEXT, waits on R6's build (paused on Sam's other account, below) (Sam's 2 = 1): the WHOLE head swings in a head shake (outline, hair, ears move, a real small turn, not only
  the features' slide), the eyes on the listener. Needs a small-angle (about 15 degrees) turned front head: the same
  drawing R6's build chat (notes/r6-turned-heads.md) is mending. Start it after R6's build lands, from R6's turnhead,
  with a sheet first; it also answers Sam's open 14 Dec question 1 (real turned drawings for looks). Opus high.

## Started 17 Dec (Sam: "Proceed with 3 and 4 in separate chats ... analyse ... for 1 ... make a plan. Create a visual plan for 2")
- WAITING (Sam, 17 Dec 09:20: "Wait for the other account"): R6 build chat 1 and R7 fix work ran out of usage on Sam's other account; nothing pushed since 08:24 (R6) / 08:45 (R7). Do not restart either here; those chats resume themselves. R7 fix notes from Sam are not saved in the repo.
- R7 crossed legs (build, Opus high): session_01J1JB7ZEhBK5M7Ya1htH5y5. DONE 17 Dec: one line between crossed legs (May, Kemi, Blair), checks and kittest; sheet notes/learn/seated/r7-crossed-17dec.jpg; notes/r7.md "Chat 18".
- R15 fix, film chats left on Opus (Opus medium; the cheaper-model test stays N): session_01J1JB7Wb1iBEsjk83twUQjG: DONE 17 Dec
- R6 half-turn heads, analyse kit and recent films, plan only (Opus high): session_01J1JB7YD4AmoiTP3NJaNLWR. DONE 17 Dec: plan in notes/r6-turned-heads.md; Sam Y to all; build chat opened
- R1 body shapes, visual plan only (Opus high): session_01J1JB7XWKTYM7UkNqmiFtWR: DONE 17 Dec, sheet and plan sent; waiting on Sam's numbered answers (notes/plans/r1-body-shapes.md)
- R1 reopened (Sam 17 Dec: "Open the body shapes reserve job"), session_01GznaAVCHXB1sacCytrVCiE: sheet redrawn with the R22 arms (notes/proposals/body-shapes/sheet-new-arms/), sent; Sam: Q1 Y (Athletic renamed Jacked), Q3 Y, added Athletic man, Athletic and Jacked women (15 shapes, sent). Sam: Y to build into the kit (route 1). Step 1 learn DONE (17 Dec, chat 3): arms round the body in every pose, men's legs, side belly, turned from width and depth, seated by the written table (blind judge T 3, M 1, same 2); sheet notes/proposals/body-shapes/learn/ s1-s5 sent with the step 2 price (about 3.5%). Sam: "Y" (18 Dec). Step 2 DONE (18 Dec, chat 4, session_01GznaAVZxzyzyfEdjSgj7gV): one description per shape in the kit (source/bodyshape.py), new films only (body_r1), finished films pixel-identical; kittest one_body_description; kit sheet notes/proposals/body-shapes/kit/k1-k5 sent with the step 3 price (about 1.5%). Sam: "Y" (18 Dec) to step 3. NEXT: step 3, clothes over the shape (Opus high, fresh chat opened by chat 4). Record: notes/plans/r1-body-shapes.md 'Step 2 build'.
## DONE 7 Dec (notes/tool-health-fix.md): mend the eight partly-working helper tools. Coplifting resumes (Sam: "Once the fixes are done, switch back to the film")
Asked in Coplifting's plan chat (session_01GznaARi3KVNDuGwoUZpPfZ). Coplifting is HELD at the beat sheet until this is done.
Process work: cost it with `ledger.py appcost tool-health-fix COST --stage process`, never under the film (Sam, 2 Dec).
Tool job pack (guides/job-packs.md, "A tool job"): Opus high to design, medium to build; the next chat writes its own plan (the plan gate needs its block).
The eight, from `python3 source/toolhealth.py` on 7 Dec (Sam's priority: the kit list first, it matters most for films):
1. The kit list search: 22 new builds have no catalogue row (e.g. source/attack.py for brexit-is-done). Add the rows, and make a new build without a row impossible to miss.
2. The handover: saves chat-written messages (opening instructions, system notices) as if Sam typed them (7 this week).
3. The cost watch: 15 chats this week with no step count; 1 chat past red without handing over (1ea51afe, 431 thousand).
4. The model guard: 1 Opus chat ran routine work with no refusal logged (1ea51afe, 30 Nov).
5. The cost records: 15 of 109 rows this week name no chat.
6. The plain-words checker: Sam asked for explanations 11 times since it went in; only 1 new word learned; 71 replies through still unclear.
7. The body check on finished films: 1 finished film this week with no record.
8. Printout and picture limits: cannot reach search results, outside tools, pictures not opened as files; keeps first and last lines, not the faults.
Done means: toolhealth.py says each is "working" on a real-use test, each fix has its kittest, and Sam is told in plain words what changed. Then Coplifting resumes (notes/coplifting.md "Where things stand").
Also left by the 7 Dec handover check (not Coplifting's): animations/dwpd-final.mp4 is in no film in source/data/freeze/films.json (add it, then `freeze.py tag --push`).

## Reserve jobs (Sam, 23 Nov ~22:05: "add that to our reserve job list ... we aren't doing those right this second")
Closed 5 Dec: R2, R3, R4, R5, R11. Branches seen at the 5 Dec start, log or settings files only, left unmerged and named here: wizardly-fermi-27yl91, optimistic-hopper-u0w6tg, r16-floor-all, r16-floor-deny, trusting-babbage-a1n892.
Each waits until Sam names it. No chat starts one, opens a chat for one, or asks Sam about one until then.
- **R24. Falling, to the best quality we can (Sam, 23 Dec). RESEARCH DONE 24 Dec, Sam answered, build scheduled for 01:51 on 25 Dec: notes/falling-job.md.** Sam, asked whether to stretch the drawings only when someone falls: "Y to all expect stretching when
  falling, falling might have to be its own build chat, keep a note of this as a reserve job to research it and analyse how we can do it to best quality." Opus, high; its own chat, best after the human body kit
  (notes/body-kit.md), whose body it uses. **Research and analyse first, then a plan and price to Sam before building.**
  - **What we have:** the trial's trip-and-fall, knocked-off-feet, dive and fight falls (notes/blocks/body/3-hard-moves.mp4, 4-two-people.mp4; blocks_moves.py), posed by hand because the copy of the recordings we used leaves the falls out (24 Dec: another copy has them, notes/learn/falling/README.md);
    the Birthday test's trip and heap (source/dancer.py); `source/lying.py` fall; `source/attack.py`. Stretching a falling body and flattening it on landing helped only a little, and stretched hands looked like mittens: **Sam's answer to stretching is no.**
  - **To research:** (1) what makes a fall read and be funny: real ones frame by frame (trip, slip, faint, shoved, off a chair, down steps) and flat deadpan cartoons (FilmCow): the loss of balance, the hands' attempt to save it, what lands first, the
    bounce, the settle, the stillness after; (2) whether any free recordings of real falls exist that we may use (check each licence); (3) a body that falls by weight and contact with the floor (a simple physics fall steered to key poses) against posing by hand;
    (4) cloth, hair, glasses and held things in a fall; (5) sound and the hit (dust, shake, a held frame).
  - **To answer:** which way gives the best fall in our style, shown as one fall made two ways for Sam to pick; what a new fall then costs; which kinds go in the kit.
- **R16, NUMBER 1 of the reserve jobs (Sam, 29 Nov: "Reserve job, make it number 1"): trim the start-up reading and Claude's own writing.**
  Why: the 29 Nov cost report found no saving per chat yet (about 1.9% of a week per chat, as before the fixes). Every
  chat reads about 80-85k tokens before it does anything (17-30% of a chat); hand searching of notes and kit code is
  16-25%; Claude's own thinking and writing 28-44%. Job: first measure what the start-up reading is made of, then trim
  it, then test each trim with the kit tests; check it against the next film's cost per chat. Opus, high effort;
  through the proposal route first. Waits until Sam names it, like the others, but is listed first.
  **Part 1 done (29 Nov, session_01GznaAUrA4434FeN1Sg4J36): measured and proposed in notes/r16-startup-trim.md;
  Sam's answers, 5 Dec: C1 (switch off the two add-on tools) NO, they stay on; C2, C3, C4 Ok (already built, 29 Nov). The four cuts are settled; nothing waits on Sam.**
  **Part 2 (9 Dec, session_01U3pKQxnQ4jV2W84yWB9Lfw): checked against Coplifting (notes/r16-startup-trim.md section 11).
  Start-up 97k -> 42-54k and a step 13-25% cheaper, but a chat costs the same (chats run longer). Coplifting's
  re-learning doubled (33 steps a chat): its handovers named no code. Built: start card finds code in the whole
  handover and names an oversized one (kittest start_card_steps, now really run). On Sam's Y (9 Dec) the chain guard now adds
  the start step to every new chat's opening message. Proof: the next film's re-learning steps against 33.**
- **R1. Body shapes (Sam, 23 Nov):** "I do think we need multiple body shapes in our kit, maybe 6 for male and
  female." Several builds in the people kit (about six for men, six for women), each in every view, seated and
  standing, with its own clothes cut. Starts from the woman's body if Open Wounds adopts it
  (notes/proposals/womans-build.md). Through the proposal route first; Opus high.
  - **ARM ANALYSIS AND ARMPIT LINE (Sam, 17 Dec: "the seam where the inner arm connects to the torso/shoulder area, isn't quite right ... too much open area there"; then "Please include a thorough analysis of the whole arm as part of that chat"). Chat session_01J1JB7YMYQJD8aCv4NPy8kN (Opus high).** Analysis: notes/arm-analysis.md (ten points; three mistakes fixed, one left for R1: the hang is set by name, not from the body's width). Sam, same day: "I still want one flowing body, not an entirely isolated segmented arm attached to the torso" (so no seam over the arm's top). Built into source/limbs.py behind a switch, OFF until Sam's Y: the arm's line starts at the armpit (ARMPIT_HIGH 0.18) and rises into the shoulder, fading out at about the joint's height, never over the arm's top (_armhole, CAP up 0.1, reach 0.15; drawn when the person is finished, only on the sleeve's cloth); side on, two short rising lines with a wide gap (no closed cap); from behind no seam (the back's own side line); the far shoulder's rag in three-quarter trimmed (SLIVER_PROUD). Switch: people.ARMHOLE_ON (False) + BEFORE_ARMHOLE; on Sam's Y set it True and add 'armhole' to people.NEW_FILM_KEYS. Kittest armpit_line_starts_high (passes; today 0.41-0.48 below the joint). Before/after sheet sent: notes/proposals/arm-analysis/before-after.jpg. Proposal route: notes/proposals/armhole.md packed; helpers A and B both written (helper-a.md, helper-b.md; both were sent Sam's one-flowing-body words). Helper A: drop the over-the-top seam (done), measure the armpit height on photos (man, woman, heavy; front, side, three-quarter, seated) before fixing the number, rewrite the kittest to also refuse ink over the arm's top. NEXT CHAT (Opus high): `propose.py judge armhole`, judge, record, show; the photo measure if the judge keeps it; then Sam's Y on the switch (people.ARMHOLE_ON). Vetoed (in progress) is in BEFORE_ARMHOLE. R1 waits on Sam being happy with the arms. CHAT 2 (session_01J1JB7YRKrbJivKNKyx8nBQ, Opus): judge recorded (picked measure-then-show); photo measure on Sam's four front photos: armpit fold 0.18-0.23 of the upper arm below the joint (no woman/heavy/side/seated photos to hand; Commons rate-limited). Sam, 17 Dec, on the today/A/B sheet: "B is the closest by far, but the side-on views are abysmal ... far worse than what we had before". Built: B is the default (limbs.CAP chest 0.6, chest_up -0.3: the front line turns into the chest, ending below the joint); side on keeps the old arm exactly (limbs.side_on, one_line takes the yaw). Kittest armpit_line_starts_high: front/three-quarter under 0.22, side as before, refuses ink over the arm's top (catches the first seam). Sheet sent: notes/proposals/armhole/sheet/before-after-3.jpg. Sam: N ("These results are a failure. Poor performance and proportions on every angle"). MOVED TO RESERVES AS R22 (notes/r22-arms.md); switch stays OFF; nothing more on this line until Sam names R22.
  - **R1 VISUAL PLAN SENT (17 Dec, session_01J1JB7XWKTYM7UkNqmiFtWR; Sam: "Create a visual plan for 2 in a separate chat").** Sheet: notes/proposals/body-shapes/sheet/p1-p4 (twelve shapes beside today's, turned and seated examples, heights), drawn by today's kit with each shape's written description patched in at run time (notes/proposals/body-shapes/trial/, source/ untouched). Plan, gate passed: notes/plans/r1-body-shapes.md. Proposal route done: helpers A and B fresh, blind judge picked helper B (shapes from the 3D sitting body, sheet first); the trial showed the written table already works front on, and the 3D body's weight did not visibly thicken seated legs. Asked Sam: Q1 the twelve as drawn Y/N; Q2 route (1 test both on the sheet then keep the better, my pick; 2 3D body only; 3 written tables only; 4 back to reserves); Q3 height stays its own setting Y/N. Next on his answer: step 1 learn (about 2.5%): turned/side outline from width and depth, near arm clear of the body, men's legs, seated torso; Opus high. Cost of this chat: process.
  - **R1 BACK IN RESERVES (Sam, 6 Dec: "Let's return this into reserves for now"; he wants to save usage).** Chat session_01GznaASXb3jugqGyFSiAkTm got as far as: notes/proposals/body-shapes.md (Problem, Facts, Record), the chat's own idea (body-shapes/chat.md) and helper B's plan (helper-b.md: one body description that every view and the seated body draw from; about 9.5% of a week once). Helper A was cut off by the usage limit (no file): next time run helper A again (`propose.py pack body-shapes` prints its line), then judge, record, show. The seated legs R1 leans on are R7, also back in reserves (crossed-legs step open).
- **R2. CLOSED (Sam, 5 Dec: the check audit removed or merged most of what it planned; nothing still needed is lost). Chain A, rule proofs (Milburn lessons; last chat session_01U3pKQzjJ6Hbt9H5jkEg1t1):** next as in
  notes/proposal-route.md "Next (chain A, chat 6)": the back-view body check, rule 41's legs (a bent knee), a copy of
  v4 with the car's solids, audit.py's saved example; audit_door_through_officer is written, not run. Opus high.
- **R3. CLOSED (Sam, 5 Dec, same reason as R2; its Q1 and Q2 are dropped with it). Chain B, lessons job (last chat session_01U3pKR2CR28qdUtk2Z9Y6DN):** ask Sam Q1 (the guard's Change 2: retune
  it on the labelled list) and Q2 (the daily watcher line gets the one-line correction), then notes-model and
  brow-limit, then the whole lessons report as a plain page (notes/proposal-route.md "Next (chain B)"). Opus medium.
- **R4. CLOSED (Sam, 5 Dec, with R2). Chain A chat 4's open question:** plain-check Change 1 Q1 (notes/proposal-route.md "Needs Sam").
- **R5. PART CLOSED (Sam, 5 Dec: Statement One already says "every film", so the every-or-normal question is answered; the double-message option is covered by CLAUDE.md "One message, never twice"). Statement One chat (session_01U3pKR36uALh2iRkpP1tyQ4), two open questions:** option 1 or 2 for the
  double-message fix; Statement One "every" or "normal" film (15% vs about 26% for a big film).
- **R6. Fix the half-turn heads (Sam, 19 Nov, already reserve):** notes/proposals/front-on-focus/retirement-and-handover.md.
  - **R6 ANALYSED, PLAN WAITS FOR SAM (17 Dec, session_01J1JB7YD4AmoiTP3NJaNLWR):** notes/r6-turned-heads.md; sheet notes/r6/r6-turned-head-faults.jpg (sent). Seven faults, all in the one shared turned-head drawing (turnhead; glasses in people_parts): glasses without arms (invented people), a face strip up the far side three-quarter behind, a blindfold band on bald men from behind, the long neck from behind (the Patriot 5 fix changed only its width), flat hair from side and behind, pale hair without its outline, small side-on mouth/beard/bob faults. Plan: two chats, about 7.5% of a week, five new kit tests; the back of the head and the hair from behind measured from photos first. Sam, 17 Dec: "Y to all" (the plan; Coplifting takes it; the small side-on fixes). Build chat 1 opened (Opus high): session_01J1JB7ZA7LXrDXp7mXvuLcM. **BUILD CHAT 1 DONE 17 Dec:** learned from 12 photos (notes/learn/back-head); fixes 1-6 built into the shared turned head (new films and Coplifting only), five kit tests green and failing the old drawing; before/after sheet notes/r6/r6-before-after.jpg sent. **CHECK CHAT 2 DONE 17 Dec:** 20 people redrawn in five views, close up and phone size; three faults found and fixed in the tool (a floating side-on polo collar from the build, Mei's temple hook, the neck line three-quarter behind), two new kit tests; critique recorded. Open: the balding band from behind still reads as a band (asked Sam). Sheet notes/r6/r6-check.jpg sent. **Sam, 17 Dec: Y to the balding band fix (close-cut hair look); fix chat 3 opened (Opus medium), see notes/r6-turned-heads.md "Next".** **R6 DONE (17 Dec, fix chat 3, session_01GznaATC9muJqSz1Fmx2EeH):** the ring from behind is now close-cut hair (thinner, a shade toward the skin, thin ink, short strokes), the front's side patches matched; kit test bald_ring_close_cut; sheet notes/r6/r6-ring-before-after.jpg sent. The head-shake job ("Uncanny guards" NEXT) waits for Sam's go.

- **R7. A natural seated lower body: bottom, legs and knees (Sam, 24 Nov, Open Wounds note 12: "No bum/circular knees"; "you do not *know* how to draw this part of the body as you couldn't do it on blessed either"; then: "Add ball knee fix to the seated lower body reserve job. The goal of that job will be to fix the bum, legs, knees, so that someone sat down has a natural and flowing lower body").** Goal: anyone seated reads with a natural, flowing lower body, waist to feet, in every view; the knees are part of the leg, never balls (the ball-knee fix belongs to this job). What must be learned first: how a seated hip, bottom, thigh and knee look from the front, three-quarter and side (reference photos of people seated on plain chairs, traced into outlines), then one seated outline drawn as a single shape from waist to knee instead of a box torso plus tubes. Stopgap in the kit since 24 Nov (views.knee_cap, views.seat_bottom, check castsheet.seated_faults): better than before, not yet natural. When done: re-run the blind woman/man judge on the seated views (skipped by Sam's Override, 24 Nov). Sam's picture: notes/learn/seated/no-bum-circular-knees-sam.jpg.
  - **R7 crossed-legs step DONE (chat 18, 17 Dec; Sam named it 17 Dec).** The line between crossed legs is one smooth edge (solid_seat._rest_on: where the top calf lies flush on the under knee the knee shows); May's loose mark gone (no fold inked within 1.5 cm of the line between crossed legs); knee_faults reads the leg behind by depth; new check crossed_line_faults; kittest knee_one_shape has the crossed pose; flagged sheet tiles carry a red corner. Left open: the blind woman/man judge on the seated views (offered); Sam's look at the sheet. notes/r7.md "Chat 18".
  - **(History) R7 BACK IN RESERVES (Sam, 6 Dec: "Return this job to reserves, don't implement this yet."), waits until Sam names it.** Chat 17 (5 Dec) made the knees one shape in front, three-quarter and side (solid_seat._knee_cloth, on for new films: Sam Y, 6 Dec; check knee_faults; kittest knee_one_shape). Open, NOT to be started unasked: (1) legs crossed: the line between the legs steps sideways where the top shin passes the under knee (Sam's marked frame, 6 Dec; knee_faults flagged it and chat 17 passed it by eye); (2) May crossed: a loose dark mark on the top thigh; (3) the crossed pose in knee_one_shape; a flagged check never passed by eye. notes/r7.md "Chat 17".
  - **R7, where things stood:** notes/r7.md (moved there by chat 5, 25 Nov). 5 Dec (chat 16): bum accepted; legs and
    knees still not natural (side: V behind the knee; front: dent at the thigh's end; three-quarter: bumpy shin back).
    First cloth-over-the-knee try built behind a switch, off everywhere (solid_seat._drape, leg_drape): side V gone but
    a new shin lump and leg crossings, so not switched on; checks for the three faults come first next time.
- **R8. Check audit (DONE 27 Nov, chat 5: report https://claude.ai/artifact/Ltwkh5GG4vT1HxZThJaMH4, notes/archive/check-audit.md) (Sam, 26 Nov, Open Wounds chat 38; begun 26 Nov, report sent, where things stand: notes/check-audit.md):** "audit every check we do in this project across all categories to ascertain whether they still serve a function or whether they are duplicates/can be combined/can be made more intelligent and useful through better tools or strategies." Purpose (Sam): "better checks. Removing dead checks. Improving 'first time' success instead of relying on a 'after it has happened' system of catching avoidable mistakes." Also Sam, same chat: "sometimes you default to 'I need to make a check to pick up my mistake' instead of 'I need to not make this mistake in the first place.'" The job: list every check (handover, pre-flight, castsheet, kit tests, movesize, cover, rule proofs, guards...); for each, what it caught in the last three films, whether the kit now makes the fault impossible (then delete it, as with the seated 'no bum' test deleted 26 Nov), duplicates to merge, and checks that can move into the drawing tools as limits (e.g. acting.HEAD_MIN: a nod can no longer snap). Ends in one plain-words report for Sam, a suggestion per check grouped as: dead (delete), duplicate (merge), smarter (better tool or strategy), move into the kit (prevent, not catch), and any other kind found; each with a Lost/Added line. Opus high to plan, Sonnet for the listing.


- **R9 DONE 5 Dec (scope cut to the one-page known-fixes list by Sam, 5 Dec; the rest was already done or dropped: tests are split by area, the code finder covers everything; not done: the three code folders, the kit map, moving film notes, a render-after-move test).**  Tidy the project's files (Sam, 26 Nov, Open Wounds chat 39: "How would you condense this project's file structure to make it more useful to you?" then "Add to reserve jobs.").** Why: 312 code files and 1,760 notes files in one pile; chat 39 lost steps finding where a nod is drawn, met Wikimedia's refusal again because its fix lived only in an old film's handover, and could read only parts of the 6,400-line kittests.py. The job (between films, after Open Wounds is posted; Sam's pick on full vs map-only still open): (1) code in three folders: the shared kit, films (one folder each, finished ones aside), checks; (2) a one-page kit map (what draws heads, nods, hats, legs, moves); (3) one 'known fixes' page read at every chat start (Wikimedia: source/wikifetch.py; sites that refuse; render tricks); (4) kittests split by area so a head change runs and reads only head tests; (5) each finished film's notes in one folder. Lost: about one chat (2-3% of a week); old films' code may need small repairs. Added: the map, the fixes page, a test that each film still renders after the move. Opus medium.

- **R10. DONE (5 Dec, Sam: "start it").** Template `guides/beat-sheet-template.md` (one block per shot; each line: wants, feels, notice, laugh; "Beat sheet agreed by Sam: DATE" at the top of notes/FILM-beats.md); step in the Plan pack (before any drawing and the first animatic); rule 74 names it (history: guides/rule-history.md); check `handover.beat_sheet_faults` in handover end (films whose screenplay came from 5 Dec, once code or an acting list exists), kittest `beat_sheet_agreed`; tried on DWP'd (film unchanged): notes/learn/beat-sheet/dwpd-beats.md. Not done: `kitfilm.py begin` does not yet print a reminder (the Plan pack and the end check carry it). Original entry: **R10. A beat sheet per shot (Sam, 26 Nov, Open Wounds chat 39: asked "How would you increase your ability to understand a screenplay when drawing/animating?", then "Reserve job but just the beat sheet.").** Why: scripts are read as words and timings and turned straight into moves; what each character wants and feels, and where the laugh lands, is never agreed, so moves can be the right size and the wrong meaning (Sam, chat 36: checks not "balanced against what the scene is trying to achieve"). The job: before any drawing of a new film, a beat sheet per shot, for each line in a few plain words: what the character wants, what they feel, what the viewer should notice, where the laugh is; Sam reads it on his phone and gives Y or fixes it; the agreed beats then feed the acting list (rule 74) and the meaning written beside each action (check-knows-intent option 1, R8). Only the beat sheet (Sam declined the key-pose sheet, voice pitch, references per action for now). Lost: one short read per shot for Sam before the first animatic. Added: the beat sheet step in the Plan pack (guides/job-packs.md) and its template. Opus high to design, starts on the next new film.

- **R11. CLOSED, DROPPED (Sam, 5 Dec): costs 20-30% of a week on an unposted film; the cost reports and R16 answer the same question more cheaply. Cost test: rebuild Patriots 2 from scratch (Sam, 26 Nov, Open Wounds chat 39: "Whole film rebuild. Patriots 2 instead. New reserve job." Sam, same chat, the purpose: "The reason why I choose to run that test is because we are way off our 15% target and we used to be a lot closer to it. We need to diagnose why and I can't think of a better way to do it.").** The diagnosis is the deliverable: every chat logs what its cost went on (reading rules and notes, checks, pictures, renders, drawing, rounds of notes; the ledger's per-chat kinds), stage by stage, so the report names the two or three things that grew since Patriots 2 and what to cut first. Why: today's films cost far more than earlier ones, but tool-building chats inflate the comparison (Sam: "many of those films were bloated by expensive tool production"); a whole-film rebuild from the same information gives a fair measure of today's way of working. The job: build Patriots 2 again from its original brief only (prompts/patriots-2.md; Sam's original voice files and photos as given then), through today's full process (plan, cast, sets, build, animatics with Sam's notes judged fresh by today's standard, final). Rules: (1) never open the old film (source/patriots2.py, animations/the-patriots-2-vertical.mp4, its notes and cast/set pieces) or the test means nothing; the shared kit is fine; (2) each chat's cost record marks 'R11 test' and whether the chat made the film or built a tool, so the result splits cleanly; (3) not posted (the channel's films are always new); (4) the report for Sam: total cost against Patriots 2's original cost (Sam to give it; the ledger has no record of it), where the cost went (reading, checks, drawing, rounds of notes), and what to cut. Lost: about 20-30% of a week on a film that won't be posted. Added: a fair measure of today's cost per film. After Open Wounds is posted. Opus high to plan, then the usual models by stage.

- **R12 DONE (chat R12, 26 Nov): page.files reaches the shared kit and checks a film imports (~115 files; map in story/FILM-page-shared.md, never read whole; a shared hit gives up 5 points so a tie goes to the film); handover end flags edits the finder cannot see or never pointed to (reach_faults); kittests finder_reaches_shared_nod, finder_reach_end_check; replay 25/26, 14/14 kept.** R12. The code finder covers everything we use (Sam, 26 Nov, Open Wounds chat 39: "yes, obviously! It should cover everything in the project that we use!! How was this missed??"). NEXT, before chat 40's shot 2 work.** Why missed: page.py (14-16 Nov) indexes only a film's own files (source/FILM*.py); on 23 Nov "every fix for all films" moved most fixes into the shared files (views, body, limbs, solid_seat, facehouse, people, acting, sitting...), and nothing re-checked tools whose reach depends on where code lives; show.log already recorded one show call against edits in shared files only (chat 39: views.py, solid_seat.py, facehouse.py), but no check compared them; and chat 39 met the gap and searched by hand instead of naming it (Statement Two). The job: (1) page.py builds one page over every file a film imports (its own, the shared drawing code, the checks), each def with line and first docstring line; show/find search it all, a film's own files first on a tie; (2) handover.py end flags a chat that edited a file the page does not cover, or edited files the show calls never pointed to; (3) kittest on chat 39's note 26: show "It's not a nod, it's a head-bob" must reach views.py's nod drawing; (4) tell Sam in plain words when done. Opus medium; about 1% of a week.

- **R14 DONE (chat R14, 27 Nov): `source/toolhealth.py`: 14 tools (13 + R13 listed as not built), each with a plain promise, a reach test worked out from the project now and a real-use test on the last 7 days' records; one line per tool, printed with the kit tests at a film's start (kitfilm.at_start first chat, begin) and end (lessons), saved to notes/logs/toolhealth.txt; kittests tool_health_report, tool_health_finder_head_bob (R12's note 26, chat 39's edits), tool_health_plain_words_misses, tool_health_handover_records, tool_health_guard_and_saving; watcher promises for toolhealth.py and reach_faults. First run (27 Nov): 7 of 14 working; partly: handover (chain and system messages saved as Sam's; 3 asks made twice), finder reminder (film's own code only), film page (5 of 24 note rounds read whole files), cost records (29 rows with no chat id), plain words (replies only), body check (GTA vertical has no record); limits not built. Fixes put to Sam as numbered questions; none made unasked.** **R14. Tool health check: is every essential tool still reaching all it should? (Sam, 26 Nov, chat R12: "In light of learning that this essential tool was only slightly working (just like the communication tool), how can I know if all essential tools are working?"; then "List our essential tools for usage reduction."; then "Y" to building it next, before the Open Wounds animatic.) NEXT.** Why: the code finder and the plain-words checker both passed their own tests on frozen old examples while the project grew around them (code moved into shared files; new kinds of messages), so each worked on only part of its job; the watcher checks a tool is on and ran, never that it still covers everything. The job: (1) one list of the essential tools, each with a one-sentence promise in plain words (start with the nine usage tools listed to Sam: handover, cost watch, model guard, code finder, finder reminder, film page, job packs, kit tests only when needed (kitfilm, kitstamps), cost records (ledger, stepcost); then the plain-words checker, saving to GitHub, the body and cast checks); (2) per tool a reach test computed from the project as it is now, not a frozen example (e.g. the finder searches every file a film imports; every reply went through plainwords; every chat's work reached the main line); (3) a real-use test on the last week's real records (Sam's notes, messages, show log, ledger) scored against what actually happened; (4) runs at each film's start with the kit tests, one plain line per tool to Sam: working / partly (what it misses) / broken; each part with its kittest on a saved example (R12's head-bob note, chat 39's edits; the plain-words misses). Also: R13 (printout and picture limits) is NOT built; the health check should list it as missing. Lost: about one chat (1-2% of a week). Added: a tool report at each film's start. Opus high to design and build.

- **R13 DONE, PROVEN LIVE (chat R13, 9 Dec; plan notes/plans/r13-limits.md):** seen working in a real chat: a 270-line printout came back as 70 + 30 lines with the 'lines cut' line; a whole read of a 285-line file came back as 120 lines; a search was capped at 80; a second picture was refused once with 'one sheet'. So Claude Code obeys 'updatedInput'. Finished: commands that call exit now run in a sub-shell and are cut too (status kept); every real cut and refusal goes in a live log (~/.claude/limits/live.log) and tool health's real-use test reads it (now 'working'); faults in the middle were already kept (7 Dec). Kittest limits_proven_live. Still out of reach, said plainly: commands run in the background (cutting would hide progress), a picture from a web browser (none here); the cut-off stays 120 (Sam, 5 Dec). Earlier record: **R13 PARTLY DONE (5 Dec, a helper chat; switched on, not yet seen running in a real chat): `.claude/hooks/limits.py`, a step that runs BEFORE every tool (PreToolUse, matcher "*").** Honest limits first: Claude Code lets a hook that runs AFTER a step only add words; it cannot shorten what the step printed (only an outside MCP tool's answer can be replaced). So the cut is made by changing the step before it runs ('updatedInput'): (1) a shell command is wrapped (run in the same shell, so cd and exit status carry; both streams kept in /tmp/claude-limits/print-*.txt) and a printout past 120 lines comes back as its first 70 and last 30 lines plus one line: how many were cut, where the whole is kept, `sed -n 'A,Bp' FILE` to ask for a part, `# all` in a command to print it whole; a whole-file Read (no offset/limit) of a text file past 120 lines reads lines 1-120 with the same kind of line (an explicit offset/limit is obeyed). (2) a picture file opened with Read within 3 steps of the last picture is refused ONCE with "put these on one sheet" and the one-step command `python3 .claude/hooks/limits.py sheet OUT A.png B.png ...` (new: any picture files, labelled; `source/sheet.py` stays for a film's frames); opening the same picture again goes through; sheets are never refused. (3) kittests limits_cut_chat39_printouts (the whole of views.py, chat 39's nod fix, and Open Wounds' whole cost records; a 100-line part, status, cd, `# all`, the whole-read limit) and limits_pictures_one_sheet (the four side-on nod zooms and the before/after outlines replayed); tool health now reads 'partly' with what it can't reach; watcher promise added. **What it can't do:** cut search results (Grep/Glob), web pages or outside tools' answers; see pictures that don't come from a picture file (a browser screenshot); cut to the FAULTS (it keeps first and last lines; rule 19's "only the faults" still needs each check to print only its faults); wrap a background command or one that calls exit (they run as they were). Chat 39's 60-100 line code prints are UNDER the 120 line limit the job set, so they still pass whole (Sam may want a lower number). Not proven live: this helper chat could not reload the settings, so the next real chat is the first run; if Claude Code ignores 'updatedInput' without a permission answer, the watcher shows limits.py ran but printouts are not cut (check the first long printout). Original bullet: **R13. Automatic limits on printouts and pictures (Sam, 26 Nov, Open Wounds chat 39: asked "Why not?" (one sheet of pictures, rule 48) and "Why would you only partly keep to it?" (printouts cut to the faults, rule 19), then "Add to reserve jobs").** Why: both rules are kept by hand ("by hand is not a check"); chat 39 looked at 20+ separate pictures (four side-on zooms, before/after outlines that could have been one sheet) and printed 60-100 lines of code and whole cost tables. The job, prevention not a reminder: (1) a tool hook cuts any printout past ~120 lines to its first and last lines, with how many were dropped and how to ask for a part; (2) a second picture looked at within a few steps of the last gets the prompt "put these on one sheet" (the sheet tool to make one in a step); (3) each with its kittest on chat 39's own examples. Lost: now and then a second ask for part of a printout. Added: less clutter in every chat without relying on memory. Best built with R12 (the code search covers everything). Opus medium.

- **R15 fix DONE (chat Wb1iBEsj, 17 Dec, Opus medium, about 0.3% of a week): film chats handed to Sonnet that ran on Opus.** Built as planned: chainguard.handed_model + the refusal; kittest chain_model_lock holds the DWP'd case; toolhealth 'chainguard' reads ok/ok. Left: a chat Sam opens by hand still opens on the app's model (only the stop line inside it can catch that); the cheaper-model test stays N.
  Finding: the DWP'd case (chat 14, 4 Dec) was opened by chat 13 with create_session model "opus" while the notes'
  newest Next line still said "chat 11, Sonnet" (stale). The chain guard only refused a create_session with NO model;
  any model passed was taken, so the opening chat's choice and the notes' Next line could disagree unseen. The new
  chat then got a stop line it could not act on (its real job, Sam's notes, was Opus work) and carried on.
  Plan: (a) chain guard, PreToolUse on create_session: the model passed must be the family the film's newest Next line
  names (film from the prompt's `--film X`, else this chat's film); a mismatch is refused with "pass MODEL, or first
  rewrite the Next line to say the model this chat needs and why"; no Next line or no model on it: allowed as now;
  Sam's "Override" skips it (logged). (b) kittest chain_model_lock gains the real DWP'd case (Next "chat 11, Sonnet",
  model "opus": refused; "sonnet": allowed). (c) toolhealth gets a chain guard line: reach = the DWP'd replay; use =
  chainguard.log switch lines in the last week after the fix (a chat opened on the wrong family).
  Gate (Statement One and Right first time):
  - S1 Statement One: no drawing changes; saves the Opus price on Sonnet stages (the 9 cases cost 20% of a week).
  - 1 proven methods: the same PreToolUse hook that already refuses a missing model; next_model() already reads the newest Next line.
  - 2 the tools hold the limits: the fix is in the hook that opens chats, so the wrong model cannot be passed at all.
  - 3 look as a viewer while building: not a drawing; the refusal text is read as the chat will read it, in the kittest.
  - 4 views the drawing can carry: not a drawing job; no views change.
  - 5 physical things behave physically: not a drawing job; nothing physical changes.
  - 6 a note given twice: the first fix (27 Nov) checked only that a model was passed, not which; this checks which.
  - 7 choices are not mistakes: a chat that really needs Opus is not blocked; it rewrites the Next line, so the choice is written down.
- **R15 STEP 1 DONE, STEP 2 READY, NOT RUN (chat R15, 5 Dec, Opus): (1) `source/stagelabel.py` labels every Opus chat in the cost records from its handover's Next line (else its Done line, else its cost row); table in notes/model-test/opus-stages.md: 436 Opus chats, 891% of a week: tools and rules 39%, fixing from Sam's notes 18%, building from a plan 17%, kit jobs 7%, unknown 6%, people 4%, routine renders 4%, learning 3%, planning 2%; a hand check of 25 labels found about 3 in 4 right. Also: 9 film chats handed to Sonnet ran on Opus (20% of a week; 2 after the chain guard: Huwbris 30 Nov, DWP'd 4 Dec). (2) The repeat test is written ready to run in notes/model-test/repeat-test-plan.md: four saved notes rounds (Open Wounds chats 30, 37, 38; DWP'd chat 13), 14 of Sam's notes, Opus's own record 8 right first time and 6 noted again; the Sonnet prompt and the blind judge's prompt are there. Not run: a blind judge must be a fresh chat, and the test costs about 4% of a week (two rounds) to 8% (all four), not the 0.5-1% guessed below, so it waits for Sam's Y (the plan's one question). (3) Nothing switched to Sonnet; modelguard unchanged. The 15-20% saving is still an estimate: the test can at most free fixing and people work (about 22% of Opus spend, about 11% off it at half price); building from a plan needs its own test.** R15. Sonnet or Opus: which film jobs can move to Sonnet? (Sam, 28 Nov: "Reserve job", after the analysis of which Opus jobs Sonnet could do.)** Why: about 4 in 10 of the Opus chats (fixing from a clear list, building from an agreed plan, people-file entries, clips for Sam's notes) may be doable on Sonnet; only about 5% (animatic and final renders, filing, sending) is clearly safe today, and the cost records label 60% of Opus chats "auto", so the split is a rough estimate. Expected saving if it holds: roughly 15-20% off Opus spend (Sonnet is about 2x cheaper a word; the big saving on routine jobs was short chats). The job: (1) label each Opus chat's stage from its handover Next line (the same step as session-value Learn (c)); (2) a repeat test: Opus and Sonnet each get the same set of fix jobs from earlier notes rounds, a reviewer not told which model drew which picks the better result, and count how many need a second try; (3) move only the job kinds where Sonnet matches Opus on every saved example, through modelguard. Quality is never cut to save cost (Statement One). Lost: nothing. Added: one test chat (about 0.5-1% of a week). Sonnet for the labelling, Opus medium to set up the test.

- **R17. Lines that loop back: DONE (5 Dec, Sam's go).** An open line (a crease, strand of hair, neckline, chain,
  nose or mouth line) drawn with the closed curve ran back from its end to its start as an extra line. A finder
  (source/openlines.py) reads the people kit's code (people_parts, the people files, every film's cast) and lists
  each such line: it found 202. All 202 were open lines and now use the open curve (one, the senior officer's
  dropped jaw in Power Crime, kept half a line across the cheeks after an older cut; cut now at the jaw's end). Left
  closed on purpose, not listed: outlines of filled shapes (mouth shapes, jackets), lines taken back to their start,
  and curves already cut short by hand (~30). Kit test kit_lines_open (202 before, 0 now) and face_lines_open pass.
  Before/after sheet: notes/r17/lines-loop-back-before-after.png (10 people; the stray lines are gone, e.g. Tice's
  second mouth line and the doubled bridge of the turned nose). Not fixed / honest: an open line's ends now bend a
  touch differently (the closed curve shaped them from the far end), so creases shift a dot or two near their ends;
  places and props files (places_rooms, blessed_sets, blessed.py, 6 lines) and older drawing tools outside the people
  kit were not looked at; Midterminal's Trump was not on the sheet (his own head would not draw outside the film).
  Tests: the 110 kit tests that reach the changed code were run. Andy's, Kemi's and Walliams's held heads changed
  only by the stray line under the nostrils going, so they were re-held. **Still red, needs a decision:**
  hair_fits_photos (Jensen Huang's hair against his photos): the hair is unchanged, but the face finder lines the
  turned face up by its nose, and the turned nose lost its doubled bridge line, so the fit now reads 0.188 against a
  0.18 limit on one photo (0.154 before). Next Huang chat: re-check his hair on the clean nose (limit not loosened).
  Red before R17 too (not R17's): people_from_a_description, huw_closed_mouth_level, shoulder_cap_seen,
  disgraced_animatic3_beats, far_collar_wing_turned (no soundfile on this machine).
## Kit tests per film (rule 90), where things stand (tool job chat 1, 25 Nov, Opus high)
Sam (25 Nov, word for word): "Make the kit check happen at the beginning and the end of every film. If something major changes in the kits, then you can manually suggest making one to me. Currently, it is wasting usage and time to do this with every chat. We do so many chats." Then "1 y y".
- **Rules that bite next:** 90 (kit tests at a film's first chat and final only), 86 (every tool has a kittest), 85.
- **Done:** proposal route (judge picked helper A's V2; notes/proposals/kit-tests-per-film.md, "Built"); `source/kitfilm.py`;
  handover start/end, setup.sh (no run), finish.py; fixes 1 (stale run only under Override) and 3 (85 tests re-ran on
  any kitstamps edit); kittest `kit_tests_per_film`; rulebook row 90; catalogue row; watcher promise. kittest-resume dropped.
- **Next:** none in the chain. Then a tool chat (Opus medium): fix 2, the crashing
  `people_from_a_description` on a fresh machine; Step 0's count if Sam wants it.
- **Needs Sam:** nothing. Q1 answered Y (25 Nov, after asking: "wouldn't it be a waste ... if we haven't changed a kit"; told only changed tests run): the check stays before every animatic.
- **Read:** guides/job-packs.md "A tool job"; the proposal's "Built".
- **Open rule requests:** none.
- **Named:** branches claude/gta-v5-sound-draft, claude/gta-chat46-build, claude/dreamy-fermi-vkhutz, claude/gta-chat31 not merged (outside this job); SENTENCE lost (34f49840, 0945cc85: earlier chats'); COST: a tool job, no film estimate.
- **For Claude:** first chat = a start row with this chat's id (kitfilm.started_here); the record was seeded with every
  notes/ledger/*.json name so films already under way are not "first"; Sam's Y to a suggested full run:
  `python3 source/kittests.py --stale`.

## Item 5, places from a description (ranking item 5; overnight run; Opus high; 8%, stop 12%)
Design (chat 5, 14 Nov): a place is plain lines in `story/FILM-places.txt` (language in `places.py` MAP): `# place:`
with its colours, then `## view: NAME` per camera (`camera: up, horizon, lens`: a level camera, Blessed's `Level`;
`people: who depth` sets the layers), then one line per piece, back to front: `KIND: x A to B, z C to D, depth E,
params (name)`. Pieces are lifted unchanged in look into `places_parts.py`, each drawn in its own units (px at its
REF px per metre from its front face's top-left, through `B.Local`), so any level camera draws it at true size (trim
scales with distance). Looks hold Blessed's exact trims (door 'court' / 'jury room', chair 'witness view' / 'close',
panelled fronts x5) each with the ref it was drawn at. Layers: back (behind all the view's people), mid, front
(nearer than all) from depth; overall lights `layer front`. Boxes for rule 83 come from the pieces (bands and pieces
wider than 80% of the frame are not things); overlaps between pieces 0.2 m apart in depth are meant. Points are
snapped to 1e-6 px (float noise moved a whole row). Honest scope: level cameras at any height, distance and lens;
a turned (yawed) camera is not supported by these painted fronts (Blessed has none).
1. **Done:** core, courtroom pieces (panels, block, row, carpet, royal arms, clock, door, chair back, bench,
   microphone, witness box, book, window, panelled, notepad, water jug, papers, gavel block, gavel, glass screen);
   court_box 0.00%.
2. **Done (5b, 5c):** court_bench, court_jury, court_dock, court_out, gates (5b); van, cell, cot_top, phone, tvroom, tv (5c, `places_rooms.py`). Was: court_bench, court_jury, court_dock (pieces exist; cameras: horizon so the wall's foot is z 0 at depth
   6; dock: brand 2.5, guards 3.75), then court_out and gates (already in metres: `OUT`, `GATE` Levels; lift facade,
   entrance, sign band, planted wall, steps, rails, tree, lamp post, pavement, sky; gatehouse pieces), cell, cot_top,
   van (room walls run from the back wall's corners to the canvas corners (-300, -400)/(1380, 2400): a `room` piece
   with that mode), phone (booth, notices, signs), tvroom (pool table, chairs, `tv flicker` light), tv (`studio_feed`
   stays newsdesk_set's; a `tv` piece showing a feed).
3-5. **Done (5d):** replicate 0.004% worst (13 paintings, 12 frames); set_boxes: 36 of 40 hand boxes have their
   piece, 4 hand boxes were stale; 94 kit boxes; kittest, catalogue, page, sheet, report (1,491 lines -> 226).

## Item 4, people from a description (ranking item 4; overnight run; Opus high design, medium build; 8%, stop 12%)
Design (chat 4, 14 Nov): a person is a block of plain lines in `story/FILM-people.txt` (language in `people.py` MAP);
the kit turns it into the engine's person (views.person) and hangs LIFTED parts on it (`people_parts.py`, copied
unchanged in look from `blessed_cast.py`; the face card rides in the person, `kit_face`, not in a table by name).
No film imports the kit until Sam approves (kittest refuses one). The pass mark is `people.py replicate FILM`: the
finished frames beside the same frames with the kit's people swapped in; 0.05% of pixels is the bar.
1. **Done:** invented people (front face, 10 haircuts, stubble, boxed beard, glasses, freckles, outfits, wig, robe,
   officer kit): Blessed's 16 at 0.00%. Page lines. Sheet `people.py sheet blessed OUT.jpg`.
2. **Done (chat 4c): Brand (4 looks) and Walliams:** famous faces as `head: measured CARD` (the likeness card's measures,
   P4.MEASURED/PUSH/TUNE from lines `push 1.6`, `tune eyes_apart 2.0, ...`), `beard: full` (moustache, cheek, chin
   colours: brand_beard lifted, colours from lines), `hair: long curls` with `knot` (brand_hair, bun, turned hair
   lifted), `moods:` lines (a mood = brow, frown, lid, squint, mouth, smile), looks as `like: brand` + outfit lines,
   torso extras (open shirt and crucifix, scarf, tracksuit zip). Walliams: his own head file is one part
   (`blessed_walliams`) or lifted the same way; pick by size. Frames: arrive 2.0, oath 5.6, dock 16, phone 33,
   tvroom 38, gates2 55. Bar 0.05%.
3. **The press pack:** a crowd line (`crowd: press, 10, styles ..., seed`) using the lifted turned press heads.
4. **Turned heads for invented people (rule: drawn in every view):** the press pack's turnhead route for any front
   face, so a kit person turns (the sheet's side and back now use the engine's plain heads: curly reads long from
   behind, the wig is front only). Check: the sheet at 0/45/90/135/180.
   **Chat 4c notes for steps 3-4:** `blessed.press_sp(i, seed)` is looked up at draw time: replicate can swap it for a
   kit wrapper that keeps the film's staging (`kit`, `yaw`, `eye`) and takes the look from the crowd line. The film
   registers one turnhead Person per 'press%d' with the FIRST journalist's skin (skins differ per i and seed): key the
   kit's by who AND skin; if that differs from the film, it is a film fault fixed (report it). Lift PRESS_STYLES,
   _press_layout/_cap/_profile/_hair/_mood/_rest from blessed_cast (no lift: from behind the neck shows long; Big
   only; blessed_cast's _th_draw_big passes 'kit:' names through). Colour lists in a crowd line: items split by ';'.
   Kit hair to turned style: crop crop, bald bald, side side, bob bob, long long, curly curly, bun (new: a knot),
   receding bald, none (new: no hair). Turned invented people in Blessed frames may now differ from the film's plain
   turned heads: report which frames, as an improvement, not a fail.
5. **Done (chat 4d): the morning report:** `notes/morning/people-kit-replicate.jpg` (13 frame pairs), `-cast.jpg`
   (everyone at five turns, the press pack's first 8), `-changes.jpg` (the three frames that change, close up).
**Chat 4d results:** steps 3-4 done. The crowd language: `crowd: press`, then `FACT (3i+s): a; b; c` (member i takes
item 3i+s), `when hair ...: FACTS`, `when job ...: FACTS`, `taller`, `seed: 600 + i`, `hair seed`, `hair colour`,
`brows: darker hair 0.8`, `trousers: darker jacket 0.6`. All 31 journalists' looks equal the film's. Keyed the film's
way the press matches 0.00% everywhere; keyed per look (the kit's way) gates 50 s differs 0.53%: the film's journalists
9+ wore the first same-haircut journalist's hair colour (a film fault, fixed). Turned invented heads: escort 24 s
(the officer, 0.62%) and tvroom 38 s (inmate 2 tipped down, 0.27%); both bigger than the film's plain heads (they
match the person's own front head now). The judge's wig is still front only (turned: bald, as the film was);
Walliams' turned head is still the engine's (test only).
Cost per film once approved: a new invented person ~10 lines (was ~60-120 lines of face table and code); Blessed's
cast code 1,661 lines -> about 200 lines of descriptions plus Brand's own parts.

## Job Q, the handover check (Sam: Y, 13 Nov; Opus medium, ~1.5%; beside the face tool)
Why: Blessed's handovers dropped things (notes 8-11 sat unread when chat 5 broke before writing them and chat 6 read
only the notes file; Walliams' face, open in note 47, fell out of two handovers; chat 5 read "don't stop for any Y" as
a cost override). Closest: CLAUDE.md "Fresh chats and the handover", rule 30, `ledger.py`; nothing checks a handover.
One tool, two moments (Statement 1: quality, fewer notes and faults, cost; kittested; about $0.10 a chat to run):
- **End of a chat, before it hands over:** list every message Sam sent in that chat (`list_events kinds=["user"]`,
  filtered); flag any with no fix or reply, any open note the handover does not carry, any "clip sent" with no file.
- **Start of the next chat:** read Sam's messages in the chat before, to catch one that broke before handing over.
Saves about 2-4% on any film where a chat breaks or drops a note. Lost: nothing. Reads: `guides/job-packs.md` "A tool job".

## Logged 13 Nov (Sam: log for now; not started). The one aim: films at 15% of a week, or as close as honestly possible
- **Job O, true weekly figure (Sonnet, ~0.5%).** Sam: Blessed spent 80% of a week; our ledger counted 50.92% (WEEK_USD
  290). Set `WEEK_USD` in `.claude/hooks/costwatch.py` so Blessed's recorded dollars read 80% (first check the ledger
  has every Blessed chat: 11 Nov rows are estimates); restate every film's ledger and every quoted % with it.
  **DONE 13 Nov (chat 1 of 8, Sonnet):** found Blessed's record missed two chats (chat 5 of 8, $5.08, and chat 6 of 8,
  $2.11: added to `app-costs.tsv`) and carried five duplicate transcript-estimate rows for chats the app already
  showed (dropped by `ledger.py app`). Real Blessed = $100.79 from the app + $36.05 estimated (six 11 Nov chats
  the app cannot show, kept) = $136.84. `WEEK_USD` 290 -> **171** so that reads 80.02%. Every film's estimate rows were
  rescaled x290/171 and app rows recomputed: Blessed 80.02%, Remakes 51.54%, Protest Tiers 14.44%, Link trial 1.9%.
  Film estimates and stage plans (Blessed 19%, Remakes 14.5%) are NOT rescaled: they were guesses on the old ruler;
  Job N redoes them. Rule 85's 3%/5% chat limits are unchanged in % (now $5.13/$8.55, tighter than before): Sam to say
  if he wants them kept in dollars ($8.7/$14.5 = 5.1%/8.5%). Kittest `estimate_forecast_and_alarm` passes.
- **Job N, honest fit at planning (Opus high, ~1-2%).** Widen rule 24: before any building, the plan states whether the
  script fits 15% (from KNOWN vs NEW and real past costs on the true ruler); if not, why (people, places, likeness
  faces), and which tool improvements would bring it closer (never trimming the joke or reusing
  old content: CLAUDE.md, Sam 13 Nov). Blessed (7 people, 8 places, one
  likeness face) is the test case: the plan should have said "about 25-35%, here is why, and these tools would close the gap".
- **Job P, the ranking job: DONE 13 Nov (chat 2 of 8, Opus high): `notes/ranking-list.md`.** Order: 1 roughs of
  every new thing (rule 11), 2 likeness in one sitting, 3 critique test bench and Sonnet critic, 4 people from a
  description (tested on Protest Tiers' cast), 5 places, 6 rounds read a page, 7 moves; N at the next new film's plan.
  All built ~29%; a Blessed-sized film then ~20-26%, a typical one ~15-18%. Sam's numbered message sent. The entry as logged:
- **Job P (as logged, Opus high, ~2-3%).** One chat; output one ranked list of jobs to bring
  films toward 15%, from the real record (every note, every fault caught or missed, every chat's cost, stage cost vs
  plan, on the true weekly figure, Job O). Headings: catch faults before Sam sees them; better tools that work less hard;
  making new people, places and moves faster and surer; reading less. Each job: build cost, saving per film (measured),
  films to pay back, "Lost:" line. Ends with what a Blessed-sized film would cost if all were done. Never: trimming the
  joke or repeating old content (CLAUDE.md). **Headline item: describe, don't code.** Blessed needed ~5,500 lines of its
  own code (cast 1,144, sets 1,491, film 2,050, others); a new person, place or common move should be a short description
  the engine draws from tested parts (figure kit, likeness, set painter joined up). Price it honestly, what it would have
  saved on Blessed and the last 10 films, and a staged plan, people first.
  **Also on the list (Sam: Y, 13 Nov):** (a) a rough of every new person, place and move sent to Sam before its build
  (widens rule 11 from 3-4 key shots to every new thing); (b) test Sonnet as the critique helper (rule 89, now Opus,
  ~a quarter of a build chat) against past films' faults; switch only if it catches as much. (Parallel build chats
  dropped: already how we work.)

Cost line (recorded every handover; shown to Sam only on a problem): film so far 0% of 15%; forecast not yet planned (2026-11-25)

## Neck that flows into the torso, every person, every angle (Sam, 6 Dec, after Huang-derful was posted; tool job, Opus high to design)
Sam, word for word: "Make sure all human characters have a neck that flows into the torso like our arms flow into the shoulders and torso. No bifurcated segments, from any angle."
- Seen (scene-2 chat 11, 8 s close-up of the dancers): a thin dark line where the neck meets the dress; Huang's own neck (other route) has none. Sam says necks were fixed "long ago": the only fix found is bench_move_d.neck_column (22 Nov, "Fix to human standard neck", a solid 3D tube for the skinned bodies), not the flat people's route (people.py -> views.py). Find where Sam saw a good neck (ask him once, plainly), then reuse that route.
- Plan (Sam, 6 Dec: "Adding checks isn't the same as 'right first time'"): the fix is in the DRAWING, so a split neck cannot be drawn at all: the arm route (one_line: arm and shoulder one part) is the model. Neck, collar and upper torso are ONE outlined shape on every flat person, from front, side, three-quarter and back, built into the kit the people already load (no switch a film could forget: every film gets it, new people and crowds on the same route). First practise on one character at every angle at phone size, then full size where neck meets shoulders; send Sam a before/after close-up; then all the people kits. A checker is only a backstop for a route that bypasses the kit, never the fix (rule 1-2 of Right first time). Kittest on a saved example (the Huang-derful dancers at 8 s) that fails on the old drawing.
- Not Sonnet's job (design); the posted Huang-derful stays as posted (frozen).
- Before building (Sam, 6 Dec, "How were you able to formulate a plan ... without consulting our important primary rules?"): lay this plan against Statement One and each of the seven Right First Time points in CLAUDE.md, one by one, in the first message to Sam's chat notes; points not yet checked here: 3 (phone size then full size where neck meets shoulders), 4 (angles the flat style can carry), 5 (neck behaves physically as the head turns), 6 (a note given twice: Sam's earlier neck notes, 22 Nov and 27 Nov, went into a picture or a 3D-body route, not the flat people's kit).

- Plan through the gate (tool job chat, 6 Dec, session_01GznaASFPxkxCZrvA4B5Gqu): body.neck_flow, the shared join drawn AFTER the clothes on every person whose neck meets skin (body.skin_foot: a dress's open neckline, a bare top): front (body.plain_torso), three-quarter and side (views_c), and from behind a dress is cut in a shallow scoop the neck's flared sides run into (views_c._back_scoop). Practised on the dancers (Mei, Yan): before/after close-up sent. Next: Sam's answer on where he saw a good neck; then the other necklines that meet skin (a woman's open jacket V, the round-necked top, an open collar), then collars over the neck (cloth over skin: the neck's sides run into the collar's edge, Sam to see).
Gate (Statement One and Right first time):
- S1 quality and cost: the neck joined as Sam asked on every person, kept cheap by reusing the bare-top join (GTA chat 9) as one shared kit piece, about 2% of a week.
- 1 proven methods: the bare top's one neck and body (GTA chat 9) and the arm's one line into the shoulder are the proven models, practised on one dancer first.
- 2 tools hold the limits: the join is built into the shared drawing every person loads (body.neck_flow), drawn after the clothes, so a split neck cannot be drawn; the kit test only as backstop.
- 3 look as a viewer: each angle looked at close up where the neck meets the dress, then at phone size on the before/after sheet.
- 4 views the drawing can carry: front, three-quarter, side, three-quarter back and back are the five views the kit already draws; no new view added.
- 5 physical: the neck's foot stays fixed in the body's own drawing as the head turns or tilts, so the join holds in motion as the arm's does.
- 6 note given twice: yes; GTA chat 9's fix went into the vest drawing only, so the dress and other necklines kept the line; now one shared piece for all.
- 7 choices not mistakes: a mistake (Sam described a joined neck and a split one came out); the back scoop is a choice, shown to Sam to say yes or no.
- Found, not fixed (other work): from the side the near sleeve's top pokes above the shoulder line beside the throat (the arm's shoulder cap, people's arm route); kit test named_lines_shared_inputs_milburn was already red before this change.

- **R22. Arms with decent human proportions, every angle (Sam, 17 Dec: "N. These results are a failure. Poor performance and proportions on every angle. Write into a reserve job handover and tell that reserve job it needs to start with better learning and planning"; Opus high).** Handover: notes/r22-arms.md. STARTS WITH LEARNING (references for every angle, both sexes, builds; professional flat styles; measure the arm's proportions, not its lines), then a plan through the plan gate, then ONE sheet to Sam before any helpers, judge or code. The armpit-line work (chats 1-2) stays OFF (people.ARMHOLE_ON False). R1 waits on this job. **Chat 1 (17 Dec, session_01GznaARbA5H3z63tPwGhoef): learning done, plan notes/plans/r22-arms.md (gate passed), sheet notes/proposals/r22/sheet/arm-today-vs-real.jpg sent; waiting on Sam's Y for step (a), the trial sheet of the planned look.** **Chat 2 (17 Dec, session_01GznaAVPM2mQ2jghWyoVLQo): built into the kit for new films ('arm_r22'), armpit-line code removed, kittest r22_arm_proportions; Sam: "Y". R22 DONE; R1 is free to start when Sam names it.**
- **R18. Mend the solid-room clipping check (Sam, 8 Dec: "Y add to reserve jobs"; Opus, medium).** Sam says the ~150 faults the check listed on Coplifting animatic 2 (employee and manager hands and arms 2-7 cm into counter tops, oven glass, coffee machine) are false positives. Plan (Sam said Y): sort the 150 as real or false by looking at each picture; find the rule behind the false ones (a hand resting on or touching a surface may sink a few cm; allowed depth taken from the real faults' sizes); MEND the check, do not delete it (it caught real robber faults); prove it both ways (animatic 2's count falls to the real ones; the robber's old known-bad grabs are still caught); send Sam before/after counts and example pictures; permanent only on his yes. Does not touch the film. Waits until Sam names it.
- **R19. True sizes in the solid room, every person and thing in the Satire films (Sam, 9 Dec: "Expand that job so that all measurements of all objects and characters are appropriate for our Satire films"; Opus high to design, medium to build).** R18 DONE 9 Dec (Sam's Y; notes/r18-clipping-mend.md). The job, its plan and gate: notes/r19-true-sizes.md. Sam asked for it to run next (fresh chat).
- **R23. Smooth the shared run (Sam, 18 Dec: "Add to reserve jobs"; Opus, high to design).** Found by the front-walk tool job (notes/learn/front-walk/README.md): the kit's runs (moves.gait 'run', 'front_run', 'sprint') still jolt the body 3-5 cm in a 2000th of a second at the start and end of each leap (the float), as the walk did at each heel strike. Fix the same way inside the tool: a smooth hip curve that never lifts the body off a planted foot (walk_drop_curve's way, with the float as its own rise), the swing foot leaving and landing at rest, the foot roll as the walk's (already shared). Kittests like kittests_walk.py for runs; recheck the finished running films (Terfwarts, Open Wounds) only through their saved copies. About one tool job's size.
## FIRST JOB (Sam's Y, 6 Dec): the plan gate
DONE 6 Dec (session_01GznaASFPxkxCZrvA4B5Gqu): source/plangate.py, a hook on every file edit plus an end-of-turn catch; kittest plan_gate_refuses_habit_plan on notes/plangate/neck-plan-6dec.md; tool health line "The plan gate".
Sam: "How do we prevent you from forgetting again? It doesn't work if you don't use it." -> Y. A tool that refuses to save a plan for a build or fix (next-jobs.md, a notes "plan" row, a film's staging plan) unless it carries a short block answering Statement One and each of the seven Right First Time points in one line apiece (a point about drawing correctly cannot be answered "add a check"). Same kind of gate as the send gate (humancheck.sendgate hook). Needs its kittest on a saved example (the first neck plan of 6 Dec, written from habit with a checker as the fix: it must be refused). Then the neck job above, its plan the first one through the gate.
