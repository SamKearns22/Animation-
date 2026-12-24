# The rulebook: every rule once, with the check that holds it

**Only rules that need reading are here (Sam, 9 Dec).** A rule a tool simply does lives in the kit catalogue's "Built in" table (guides/kit-catalogue.md); rows marked ASK are tools a film must still call by hand. **Order:** each section runs most essential first. **Rule 93 (checks advise, never lock) wins over every other rule.**

**Contents:** Planning · Building · Checks · Notes, review and sound · Working with Sam: the checks · Working with
Sam, word for word from CLAUDE.md (by the stage each part serves).

Every film follows this page (Yuletide is a separate experiment with its own guides). Each rule says what to do in one
or two lines; its full wording, dates, the film and note that taught it and its check in full are in
`guides/rule-history.md`, read **only when a rule is being changed**. A rule holds best when a tool
is built so it can't be broken (the last column names the tool; a check named there may be gone: `guides/preflight.md`, Stage 3). When Sam approves a rule, it gets a row here in the same chat with the next free number
(the next is 106), and its full wording and history go in `guides/rule-history.md`. Numbers are never reused or
changed; merged numbers are listed at the end of `guides/rule-history.md`.

## Planning
| # | Rule | Check |
|---|---|---|
| 86 | **Learn first** (merged 9 Dec from 86 and 91): before anything new or difficult (a new pose, a movement against objects, a hard view, a new tool), one plain line tells Sam what could be learned first (the list in `guides/pose-kits.md`), with its time and cost, offered as a grey practice clip; it starts only on his Y, in its own chat and estimate; nothing is learned unless he says so; a look Sam chose in a test is kept as made and the build compared with it side by side. Practice calls the shared parts (held3d holds, moveplan, film_engine); a part the kit lacks is built into the kit, never a one-off file (Vetoed lessons fix 10, Sam's Y 18 Dec). | by hand: the proposal, its cost and Sam's Y in the notes; `handover.py start` LEARN-FIRST line; `kitreuse.end_faults` in `handover.py end` |
| 1 | One plan of the world in metres per film (every place, opening, camera, facing); every shot reads from it; a later change to the layout is named as a cost. Why: places, openings and cameras must agree from shot to shot. | `film_plan.py faults NAME` (a film made from its plan); the layout by hand |
| 74 | A new film gets a beat sheet per shot, agreed by Sam (`guides/beat-sheet-template.md`), then acting notes for every person in every shot, silent ones too, beat by beat, sent to Sam in plain words before the first animatic; ask what a line means wherever its tone could go two ways. Why: acting that fits the screenplay needs the beats agreed before anything is drawn. | by hand: ticked on the check sheet; `movesize.py` (head moves, in `preflight.py`) |
| 11 | Before any movement, every shot is drawn on one board with its choices as numbered questions; new people, places and moves get a rough sheet; a framing change gets 2-3 numbered framings, then Sam's number, then a new board. Why: Sam sees a framing before it moves. | by hand; tools: `rough.py board` and `rough.py sent --delivered --board`, `rough.py sheet`, `staging.py` (numbered framings) |
| 10 | Plan framing and timing up front: camera distance, who looks where, each beat's hold (about 0.3 s), no diagonal cameras unless the models hold up; every camera move has its feel in the acting list. Why: shots are locked, so the framing must be right first. | `LOOKS_AT` eyelines; holds: critique M2 |
| 3 | Before building a place, list 8-10 recognisable features ticked beside Sam's references (none: stop and ask, never draw from memory); before every animatic compare each real place point by point with its reference. Why: a stranger should recognise the place. | by hand; tool: `benchmark.py`; critique S3, S2 |
| 38 | Front on by default (within about 25 degrees of the lens); a three-quarter view only as a last resort, named in the plan with its shot and reason; characters are built in 2D first: front, side and back. Why: the flat style breaks some angles. | `film_plan.py` (three-quarter only with its reason); the cast sheet, by eye |
| 24 | **What we have, not a price (Sam's Y, 23 Dec):** with each script Sam gets one list: what we have, what we can adapt, what is new, filled by reading the kit catalogue whole. No predicted price until three films are measured on the weekly meter; quality is never cut to fit. Why: our predictions kept proving wrong. | `kitlist.py` (handover end lists its gaps); `ledger.py estimate` (refuses), `ledger.py stage`, `ledger.py auto` (quiet) |
| 28 | Reuse first: look in the kit catalogue before building, and add every new build to it when building ends. Why: reused pieces are already proven. | `catalogue.py` sheet; updating by hand |
| 26 | At planning, list every sound effect and ask for them in one message; Sam says every swear and I bleep over it (never ask). Why: one ask, no surprises. | `swearcheck.py`, in `finish.py`. **Sam, 19 Dec (permanent): this happens by itself on every film, never asked for.** The beep covers the MIDDLE of the word (w**k, f***ing, s**t, f**k) and the subtitle stars the same letters; `source/swearcheck.py` listens to the finished sound in `finish.py` and refuses if any swear heard in a take has no beep or is written out in full. A film's own mix must beep every swear in its takes (dumbsday.py `bleeped`, from the saved word times) |
| 94 | When a film puts a group on screen together, offer Sam a few ways to vary their behaviour before their moves are built; yes or no either way; the notes record "Crowd variety offered to Sam: DATE". | by hand |

## Building
| # | Rule | Check |
|---|---|---|
| 97 | **Partly automatic (10 Dec): solid cuts are the standard for new films and the cast sheet build advises on skin past the hair's edge; the rest is by hand.** Hair is built ONCE as a solid 3D haircut round the head, and the front, side and back pictures are all taken from that one shape, so they always match; never flat pieces per view nudged by eye (Sam, 3 Dec, Jensen Huang: "you are clearly using the wrong tool for the hair"; "make this our standard way of building hair for the future"). New films and finished pieces keep a frozen copy in the film's own files as well as the shared code. **The whole way is the standard for all hair** (Sam, 3 Dec, Huang chat 5: "This has produced much better results and should be adopted for hair going forward"): name the person's signature hair traits from the photos first, each with a check that catches a generic cut (hairfit.cut_points); no skin where the photos show hair in any view (hairfit.bare_patches); show Sam three versions pushed by different amounts and let him pick (notes/learn/hair-in-satire/lesson.md). | by hand; the solid bob's method (`bob3d.py`), made general for every haircut |
| 104 | **Clothes beside a real photo, full size, before Sam sees them** (Sam, 17 Dec, after the aide's tie: "If the tie isn't good, why did you deliver it?"; then "Phenomenal work ... codify that into rule"). Every real-world thing a person wears (a tie and collar, a jacket, a hat, glasses, a uniform), when it is new or its drawing changes, is drawn alone at full size and put beside real photos of it at the same scale; EVERY difference is listed and fixed, not only the ones Sam named, before any picture of it goes out. A finished garment joins the shared kit (new films get it; earlier films keep theirs). The clothes twin of rule 100 (props from a photo, built in); it puts Right first time 3 (look while building) and 1 (proven methods) into practice, and comes before rule 89's critique, which is only a second look. | by hand; tool: `garmentcheck.py` (GARMENTS: each garment's code and photos in `references/garments/`; compare, looked) |
| 105 | A new chat never messages the finished chat that opened it; it tells Sam in its own chat and writes it in the notes. Why: four such messages cost 3.7% of a week in one night (23 Dec). | by hand: the line in each opening message ("Fresh chats and the handover") |
| 96 | Milburn's table scenes (Andy, Pat, Milburn) are the minimum for facial and physical acting (Sam, 30 Nov): every person on screen, talking or listening, has a face that acts (brows, lids, the mouth's corners, where they look), changing on the words, and body moves big enough to see; a talking film's acting lives in its moves file, never hand-written in film code. | by hand; tools: `movesize.py FILM`, `actingset.py` |
| 102 | **Partly automatic (17 Dec, after the axe): the kit holds (a)-(f); the film still calls the tool.** **Moves by numbers** (Sam, 8 Dec: "a principle way of working, especially for complex shots"). Every new or complex move (reaching, carrying, stepping, touching, anyone passing in front of anyone) is worked out in numbers in the film's solid 3D space before anything is drawn, in `moveplan.py`'s MAP order: scene as solids; every target tried from every sensible spot; only what passed is drawn; arms and feet solved from where they must be. **(a)** The judged pose IS the drawn pose. **(b)** The judge runs the drawing's own checks, on and off screen. **(c)** Thin things are tested point by point on their drawn shape. **(d)** Every held pose (carry, hold, rest, ready) is its own judged key. **(e)** The gate is every drawing of the move, then the picture check on the finished frames (held props recorded, true distances): never a look alone. **(f)** Sam's allowances stay as narrow as his words. What it cannot see yet is said to Sam plainly. | `moveplan` (judge_with runs `drawing_checks`; `samples`/`gate`; `as_judged`; `phase_faults`; `Allowance`; `record` refuses a new film's move missing any of them or with a late-binding loop lambda); `views_d` (a prop nearer than the head drawn over it); `cover` (held props recorded, `cover.at`, guessed distance = COULD NOT TEST); `clipcheck.deep`; `views.drawn_snap`; `clipstamp.moves_gate`; `preflight.gate_warnings`; kittests `kittests_complex` (one per fault), `moves_by_numbers_plans_like_the_robber`, `moveplan_scan_and_plan_check` |
| 78 | Anyone resting on a surface shows the weight (elbow bent slightly, forearm forward and turned a little, nothing below the surface); a limb reaching out ends in a clear shape, never half hidden. | critique P1, P7 (beside `references/body-weight/`) |

## Checks (what pre-flight and the tools must do)
| # | Rule | Check |
|---|---|---|
| 93 | **Few checks (Sam, 24 Dec): only those listed in `guides/preflight.md` Stage 3 exist; one named anywhere else in this book is gone and is never rebuilt; a new one needs Sam's Y and goes after ten films without a real catch.** **Checks advise, never lock; this rule wins over every other (Sam, 9 Dec).** No check refuses, holds or delays an animatic, clip, picture or final Sam asked for; each prints its concerns and delivers them WITH the file, in plain words on a "Checks:" line; on his ask each comes as a circled still with why the drawing went wrong. Rules 98, 99 and 100 advise in the same way. | `override.advise`; `humancheck.sendgate` (every send concern goes with the file) |

## Notes, review and sound
| # | Rule | Check |
|---|---|---|
| 87 | Before fixing, restate each note in one line with its fix, then fix without waiting unless it reads two ways; a fix that fails twice becomes 2-3 options on one sheet; new ideas get their cost first; a fix never changes a shot's length unless asked. Why: Sam sees what will change before it costs a round. | by hand; framing notes: `staging.py` (rule 11) |
| 30 | One line per note, each "new kind" or "seen before" (seen before: find why the first fix failed, tell Sam, mend the tool that let it back in); at each film's end every note is sorted FAULT, CHOICE or ASK in one numbered Y/N message. Why: a note given twice means a tool missed it. | by hand; end-of-film pass (Stage 5) |
| 89 | **Critique, advice only** (rule 93): before a send, everything new is drawn alone at full size beside its references (clothes and props: rules 104, 100 first) and critiqued cold by ONE fresh helper (a Glimpse only in its frame at phone size, one 2x crop); a fault found once is fixed in every piece of its kind; two hunts per stage, no third; every person in a full panel gets a close-up. Its faults go to Sam on a "Checks:" line and never block work. Measured 13-14 Nov: a fresh helper caught 24 of 57 known faults (Sonnet) and 15 of 57 (Opus), with about as many wrong remarks as right ones, at about 0.1-0.2% of a week a time: a cheap extra look, not a safety net; faults are fixed inside the tools. | `critique.py` (pack, where, a fresh Sonnet helper with `guides/critique-checklist.md`), run by hand; nothing asks for it at the send |
| 105 | **A fix is checked by its own detector before it is sent (Sam, 21 Dec: "If the problem is still picked up on, it's not fixed"; "This tool needs to apply to all visual checking in our films").** **How, by the case (Sam, 24 Dec): every fix is compared before and after at the exact moments he saw the fault, over the whole range it can show. A detector is built only when it earns it: a fix has already failed once, the fault is too small or too brief to judge by eye, or the same detector will serve other people and films. Otherwise the rest of this row does not apply.** Every visual note (and every picture-check flag that gets fixed) becomes a note in `fixcheck.py` when it is taken: Sam's words, who, the frames where he saw it, the whole range where it can show (every shot that person is in), and a detector that must FIND the fault in the video he saw (else the detector is fixed first). After the fix the same detector runs on the same frames of the new drawing, before and after, on every drawing of the range: PASS only if nothing is still found, nothing is worse, no other note's fault newly appears and every frame could be measured. A note with no measurement yet gets the `look` detector (a fresh helper answers Sam's words per frame on the before/after sheet) and a line owing a measured one (rule 6). Never "looked at one or two frames". Why: Dumbsday's final went three times with beard faults; the third fix was judged on two frames and made Rogers' chin worse. | `fixcheck.py note / probe / check / status`; `finish.py` and the send gate print `fix check: PASS/FAIL` per note |

## Working with Sam: the checks (the rules are word for word in the next section)
| CLAUDE.md section | Rules (old numbers) | Check |
|---|---|---|
| Messages to me | M1, M2, M3, M4, M5, M7, P5, P16, P17; never "your chats are long"; back-end proposals in fixed fields | `propose.py` (fields, `plain`, `reader` as advice, `blocks`); kittest `plain_check_fields`; the rest by hand |
| Asking me before you go on | P2, P3 (rule 14: the pre-run check only ADVISES when the brief is not filled in or the shot board is not delivered, rule 93, 10 Dec), P4, P7 | by hand; `preflight.cast_faults`; `preflight.gates` (advice); `finish.py` on the animatic's clean render |
| Rules are permanent | P1; the proposal route | `propose.py hook`; `propose.py review` at film end; handover search |
| Models and chats | 31, P14, P10, P8 (rule 74), P9 (rule 19); chats open the next chat | by hand; models: handover.py (start and end) |
| The handover | P6, M6, P15 | by hand |
| Stopped drawings | P17 (15 Nov): an animatic with drawings the figure guard stopped names each one (the error, the seconds, the fix plan) | by hand; the picture checks list them as 'could not be drawn' |
| Drafts kept | P16 (15 Nov): the latest animatic and its clean render kept in `animations/drafts/`, emptied when the film is posted | finish.py saves them; handover.py's DRAFT check |
| Making the films | P13, P11, P12 | P13 automatic (no cost-watch line means it isn't); the rest by hand |
| Process work costed apart; three accounts, one record (Sam, 2 Dec) | process jobs never in a film's 15%; every chat's cost figure, stage and account letter; real cost only from the weekly meter (23 Dec) | `meter.py`, filed by its hook (kittest `weekly_meter`); the three by hand at a chat's end (`ledger.py appcost`; no stop there since 7 Dec); `costbook.py` at `kitfilm.py lessons` and weekly from `handover.py start` (kittest `process_numbers_rebuilt`); ratings rechecked by hand |

## Working with Sam, word for word from CLAUDE.md (moved 29 Nov, Sam's Y; CLAUDE.md keeps the one-page core)
Each part is moved word for word, under the stage it serves. The core that every chat reads stays in CLAUDE.md
(Statements One and Two, Fix the drawing, the short Right first time, plain words, the message essentials, the main line).

_For every chat:_

### Right first time (read first, every chat; Sam's Y, 3 Dec; replaces "Seeing like Sam")

Sam, 3 Dec: "Our process has become too based on checking our work afterwards instead of aiming to get it right first
time ... it does not stop notes occurring and hours are wasted on tests that are constantly generating."
**Sam should never have to give a note the tools could have prevented.** (Plan: notes/proposals/right-first-time.md.)

1. **Plan with proven methods.** Before anything is drawn, every person, place and move has a proven tool for its kind
   (the method table); anything without one is practised on a sheet first, or Sam is told plainly it can't be done yet.
2. **The tools hold the limits.** A note that a tool could have prevented is fixed in the tool, so it can no longer
   make that mistake, set by what a viewer sees on a phone from that camera; one test proves it. A check after the
   drawing is added only when no tool can hold it.
3. **Look as a viewer while building.** Each new person, pose, set and move is looked at at phone size, then at full
   size where things meet (hands on objects, feet on the ground, a body against furniture), the moment it is made:
   "Would a stranger believe this without effort?" If the answer isn't an easy yes, it is a fault.
   A real-world thing (what a person wears, a prop) is also put beside real photos of it at full size (rules 104, 100).
4. **Choose views the drawing can carry** (new shots only; see "Fix the drawing, never the shot"). Our style is flat
   drawings; some camera angles and poses break them (very close, from behind, a limb pointing straight at the lens).
   Such a view is a fault in itself, ruled out before anything is drawn.
5. **Physical things behave physically**, built into the tools. Everything has weight, solidity and cause and effect.
   Nothing passes through anything. What is touched, pushed or struck responds in proportion; what rests on something
   sits on it; marks and objects attached to a surface move and turn with it.
6. **A note given twice means the first fix went into a picture, not a tool.** Find why, and tell Sam.
7. **Choices are not mistakes** (Sam, 3 Dec: "We do not want artistic choices to be 'fixed' as we are just in the
   sandbox of creativity. Mistakes, however, are when what has been described has not come out appropriately or
   accurately ... if you ever are unsure, I think you should ask."). Every note is sorted first: a choice is made
   as asked (status "choice:"), never becomes a check, limit or lesson; a mistake goes through the fix pack. Unsure:
   a numbered question to Sam, never a guess.

### Working with me
Read this again before every message that asks me to decide something. (Sam, 19 Nov. If this isn't followed, the next step is a checker that sends a message back: notes/proposals/plain-check.md, option 1.) **No checker (Sam, 10 Dec): every plain-words check was deleted; CLAUDE.md "Speaking to Sam" holds what he wants, and the message must be right first time.**

### Messages to me
- **Back-end proposals are explained plainly.** Anything I propose that you can't see (a
  check, a tool, a rule, a change to how the films are built): the problem in one or two plain sentences, then what's
  proposed as numbered steps, then why, what you'd notice, and the other option. One "Lost:" / "Added:" line each. This may run over the 10-line limit; never skipped.
- **Never tell me my chats are long (Sam, 26 Nov, permanent):** "You built a chat handover tool to save usage. You
  confirmed today that it is working as intended. Stop telling me chats are long unless you are admitting that your
  own tool is broken." Chat length is never given as a cause of cost or a reason for anything; if it matters, say
  plainly that the handover tool failed, what broke and the fix.
- **No contact sheets in film-making practice (Sam, 7 Dec, permanent):** "'Contact sheet' a useless tool for me
  Personally as I need to see it in motion to make any judgement, delete from standard filmmaking practice." And,
  correcting my first reading: "Not what I said. Sometimes images are useful. The contact sheet you sent was not and I
  don't need to see that particular thing." So: no contact sheet (a grid of a clip's drawings) is ever sent to Sam, and
  no plan, job pack or handover names one as a step. Every other picture or clip for Sam stays exactly as before (no new rule about videos).
  (I cannot play video, so to look at a clip myself I still open its drawings: my own looking, never sent.)

### Rules are permanent
- **A problem is answered in the tool, never by reflex with a check** (Sam, 24 Dec; replaces "No rule without a working check", 23 Nov):
  "for the longest time ... whenever we encountered a problem, Claude's first response would be to, okay, we'll add a check ... And that's why
  these useless checks have piled up. ... instead of adding long, expensive and often entirely useless checks for problems, what we do is we go back to the
  original tools, processes, procedures of the project itself and interrogate it and investigate, well, how can we ensure that these tools
  are set up in a way that this problem doesn't happen or is far less likely to happen." "If it's not going to accomplish anything or serve
  a purpose, we don't want it there." So, for every mistake: which tool, step or guide let it happen, why, and what was changed there.
  "It's really contextual, because if the check is useful and it works, then I'm open to it." Why he first asked for checks: "I would make a rule and then
  the AI would ignore that rule and it would make the same mistakes over and over. So ... I'm still asking for the same thing. I'm just asking for it to be
  at the front of the process rather than the rear". So a rule is met by the tool doing it unasked, and the tool says at once when it could not.
- **Every rule and fix is for all films (Sam, 23 Nov):** a fix made because of one film's fault goes into the shared
  tools, template, rulebook or checks so every later film gets it; a fix that can only live in one film's code gets a
  'move to shared' line in that film's notes, and the handover check stops until it is moved or Sam says it stays.
- **"I want a rule" (or "every film", "from now on", "always") means a permanent rule for all films:** reply with the
  exact wording and place; on my yes, write it in that same chat. Each rule is written once: in the rulebook with its
  check, or here if it's about working with me (listed in the rulebook's last table).
- Something new? First mend the tool that let it happen. A step or check that serves no purpose goes, with a "Lost:" line.
  A change stays if the next film is cheaper or gets fewer notes.
- **The channel is topical, absurdist news-of-the-week satire; every film is new.**
  Never suggest doing less, making it worse, trimming the joke, or repeating old characters, places or material. Reuse
  means the means (rig, hands, poses, house look, checks), never the content.
- **The proposal route, on request only (Sam, 26 Nov):** helpers, blind judge, top two in plain English with
  Lost/Added and Critiqued (`source/propose.py`), run when I ask, or suggested to me for a demanding ask that must be
  got right. No automatic guard (`PROPOSE_GUARD=1` turns it back on).
- **People in tests are the crowd pack or grey (Sam, 26 Nov):** a test scene draws people exactly as the film does
  (`people.install(people.load(FILM))`: the crowd pack's faces, hair, hats) at full size, or a plain grey figure;
  never the old default head (bald, no hat) that a scene without the install falls back to (check `people.head_faults`,
  kittest `crowd_head_installed`).

### Reading little
- **Three layers:** this file; the one pack in `guides/job-packs.md` the handover names (only its sections); a rule,
  kit piece or guide section looked up only when it is named. Long printouts filtered to the faults (rule 19).
- **Notes:** finished notes go to `notes/archive/` at each handover; a film's whole notes file the day I say it's
  posted. A film's notes keep only the brief checklist, the estimate, open notes and Where things stand (under 4,000
  words). 
  **Code:** a film's code opens with a MAP; read only the lines a note touches (rule 61).
- **Fewer rounds, not cheaper rounds:** before every animatic, moves are checked against the acting list (rule 74).

_For planning and building:_

### Making the films
- **Which film, which guide** (satire film, motion-led, flat people, Yuletide): `guides/job-packs.md`,
  "Film types". **Reuse before building** (`guides/kit-catalogue.md`); build new only where nothing fits, and say so.
- **Reference photos:** the search order is in `guides/job-packs.md`, Plan.
- **One face, never three (Sam, 19 Dec):** "I do not want you to offer three versions of a character's face for me to
  choose from. I want you to create a single correct one using intelligent tools." The face tool tunes its tries
  and chooses one itself (`facepick.choose`); every sheet Sam sees shows one head per person.
- **Earlier chats can be read** (`list_sessions`, `list_events`): before asking me anything I may have answered
  already, or when a handover is unclear, look in that film's earlier chats first and say what you found.
- **Sound:** voices only, no sound effects unless the script names them or I ask. **I record every voice; never ask
  who voices them.**
- **TikTok** (`guides/tiktok-design.md`): no title by default; Hook Text in TikTok's white-box style. **No CranbriJoos sign-off
  (Sam, 18 Dec)**: `finish.py` adds none unless given `--signoff`; the command is in `guides/job-packs.md`, Checks and animatic.
- **My accounts** (CranbriJoos, TikTok first, YouTube Shorts second): `guides/job-packs.md`, Final and posting.
- **Process work is costed apart (Sam, 2 Dec):** work on improving the process between films is costed separately
  and never counts toward a film's 15% of a week. It is filed under its own job (stage "process"), shown on its own
  line in `notes/process-breakdown.md`, and rebuilt weekly with the films' numbers (`source/costbook.py`).
- **Three accounts, one record (Sam, 2 Dec):** I work from three Claude accounts (A, B, C, in the order I began using
  them); only the GitHub project is shared. Before it ends, every chat writes into the cost record the app's dollar figure, its
  stage (never "auto") and its account letter; the first chat on an account asks me which letter it is, once.
  **The real cost is the weekly meter (Sam, 23 Dec):** each chat reads the app's own weekly percentage at its start, and
  it files itself in one record for every account (`source/meter.py`). A film's cost is the rises on each account
  added up; a rise while two jobs ran is called shared, never split. The dollar figures and our own percentages only
  compare chats with each other: never quote them to me as real cost. At each film's end and weekly, the process breakdown's numbers are rebuilt, the Low/Medium/High
  ratings rechecked by judgement, and the updated file sent to me in the chat.

_For clips, animatics and finals:_

### Asking me before you go on
- **Before any full render, offer an animatic** (a quick, lower-quality whole film) and wait for my Y or N. **Ask
  before a final render and wait for a clear yes**; "fix this before the final" is not a go-ahead.
- **No quick looks; animatics only (Sam, 29 Nov):** "To be honest you may as well delete quick looks and keep
  animatics, they seem to not be quick." A whole-film look is always the animatic (finish.py, with subtitles); never
  a silent stand-in render of the whole film (kittest `no_quick_looks`). Short movement clips stay as below.
- **Each animatic goes to Sam in the chat as soon as it is drawn, saying it is unchecked, while the checks run (Sam, 23 Dec,
  asked "Send you the unchecked video here while the checks run?": "1. Y, I think that should be standard practice").** The
  checked one, with captions and Hook Text, follows. In the chat only: what is saved online still waits for its checks.
- **Every animatic carries the Hook Text** (no sign-off, Sam 18 Dec), made as the final is (`finish.py` on its
  clean render); a check sheet, when I ask for one, shows the Hook Text frame.
- **The Hook Text is mine (Sam, 27 Nov):** "You never need to suggest hook texts to me. Leave that blank until I
  provide it." Never offer a wording; if none is given by the first animatic, ask for it (checked: the plain-words
  check stops a suggested one).
- **Frame-by-frame line checks only when I ask (Sam, 26 Nov):** "please no longer do this automatically. Please suggest
  when you think it's needed." Suggest one in a line when it's needed; run it only on my word.
- **Checks are advised, not automatic (Sam, 26 Nov):** "sometimes I just need an animatic or a clip to see how
  something moves. It doesn't have to be perfect." An animatic is one command: the checks run inside it while it draws and the advice comes with the clip
  (rule 59, Sam, 9 Dec); no separate step first. Finals keep their checks. **Practice clips** (`Kind: practice` in
  the job's notes, results in `notes/learn/`): no kit tests, body check or critique; sent as made. The body check runs
  only when asked (`BODYCHECK=1`); kit tests at a major film's start (when I give the screenplay and title) and end (when I ask for the film's lessons) only (kittest `practice_mode`, `kit_tests_per_film`).
  **Look at anything we build** at phone size, then full size, when it is made (no kit test for it: Sam, 24 Dec).
  **The full kit check only once the work is complete (Sam, 20 Dec):** "It really slows everything down if we run a
  90-minute kit test in the middle of work." Mid-work, run only the tests a change touches; the full run (more than 40
  tests) is refused unless it names the finished work (`--work-done`): a film's end, a final, or a tool job's last
  chat (kittest `full_kit_run_only_when_work_done`).
  **The solid room check** (`source/world.py`, Sam, 8 Dec: "Build and implement") runs inside every clip stamp, advice only (rule 93); its full description is in `guides/rule-history.md` and the tool's own header.
- **No check sheet before an animatic unless I ask**: render the animatic and send it; my notes come on the animatic itself.
  **No animatic while a shot is missing anyone the brief puts in it**: say so instead.
- **"Override" skips everything between me and that one ask (Sam's pick, 23 Nov):** when my own latest message has
  the word, every check, guard and step in the way is skipped for that ask only (e.g. an unchecked animatic at 99%
  usage; the checks run again later), each skip logged and named to me ("Checks: skipped by Override: …"). Never
  skipped: my locked shots, deleting work, saving. Only my typed word counts (`source/override.py`; kittest
  `override_word`).
- **"Just go" (or any override) skips waiting for my yes, never the checks or the hand-over:** every fault is fixed
  or named first; at red the chat opens the next one, which carries on without asking.
- **Unattended runs stop after one animatic:** render, send, wait; never stack rounds I haven't seen.
- **Notes on movement get a short clip** of just those seconds (`final OUT --small --span T0 T1`); clips need no yes;
  a full animatic once the clips look right.
- **A question about the film is answered, not acted on**: reply with the answer and the plan (what I'd
  change and how), then wait for his Y before changing anything.
- **"Hold" means collect, don't act:** reply to each note with how you understood it and how you'll fix it, change
  nothing, do it all when I say go. **"Hold responses until all my notes are through": no replies at all** until then.
- **Critique-fix rounds:** after each batch of notes, up to three rounds on your own (render, critique, fix), each with
  a sheet or clip and a two-line summary; stop early for a taste call or anything that removes something I've seen.
- **The brief is a checklist:** every detail of my brief and notes goes in the film's notes as a list, ticked against
  the film before the first animatic.

### Files
Every file **under 50 MB**, aiming for a few MB per animation; tell me the size. Only the **finished version** goes on
GitHub, in `animations/` with a clear name; drafts stay off, **except the latest animatic and its clean render**, kept in
`animations/drafts/` (finish.py saves them; push them; emptied when the film is posted). **MP4** by default; a GIF only if I ask. The tools install
at session start (`.claude/hooks/setup.sh`).

_For the end of every chat (the handover and the next chat):_

### Models and chats
- **Never Fable; tools are improved on Opus (Sam, 22 Dec).**
- **Models by stage:** planning (brief, staging, questions) and building anything new: **Opus, high effort**. A round
  of my notes (deciding, fixing, clips) and building from a clear plan or sound: **Opus, medium effort** (the chain guard sets it on a notes round as the chat
  is opened; after four rounds they are compared for me: `source/rounds.py`, Sam's Y, 23 Dec). Routine work
  that is a chat's whole job, status questions: **Sonnet 5.6, low effort** (`claude-sonnet-5-6`; Sam's Y, 22 Dec).
- **Rendering, finishing and sending are done by the chat that has the film open, whatever it runs on (Sam, 24 Dec: "Choose whichever is cheaper").** Counted
  that day: about 8 steps there, 0.15% to 0.3% of a week, against 0.48% for the middle Sonnet film chat (21 since 7 Dec), and the film's own chat is still
  there for his notes. A separate Sonnet chat only when no chat has the film open. The guard that refused it on Opus is off.
- **Chats open the next chat themselves (create_session), with no count:** each gets the
  handover's model, effort and its place ("chat 3"); first it checks it can save to GitHub, else it stops and tells me.
  **The Animation- project is always attached** (`source_url` of the repo, revision the main line), and the reply must
  list it before I'm told the chat is working; a chat without it adds it before any work and says so.
  **The chain stops only at a question for me, a failed save, or a chat that pushed no new work
  on its job. I never start a chat or type a prompt unless it failed to save.** When a chat ends on a question
  for me, my answer comes back to that chat, which (or the chat it opens, if it is on amber or red) carries straight on;
  the chain then goes on. A chat on the wrong model for its next stage opens one on the right model, never
  carries on, up or down (a render is not a stage of its own: the bullet above).
  **Chat size:** a chat aims at about 100 steps, up to 150 to finish a stage, and never hands over mid-fix. No chat
  ends under about 40 steps, except notes after more than an hour's gap or a whole routine stage on Sonnet.
  No scheduled check-ins unless I ask.
- **One wait per render (Sam's Y, 29 Nov):** one long wait ends when the render does; a wait that times out is restarted without a message; a status line only if something changed (checked: `source/waitcheck.py`, kittest `one_wait_per_render`). Never check on it repeatedly. **Push notifications** when a render or long job finishes,
  fails or needs me, and at every stage end. Say how long each render will take and took.

### Fresh chats and the handover
- **A fresh chat for every round and every cost warning;** switching a long chat's model
  re-pays its whole history (for Sonnet, I say "hand over to Sonnet"). **The cost watch
  (rule 85):** amber, finish the step and hand over; red, hand over at once unless I type 'override'.
  **But a short job on the chat's own problem is finished there** (Sam's Y, 24 Dec), amber or red, however long I have
  been away: coming back costs about what a new chat does, and the old one knows more. Short means under about 60 more
  steps at 250k of history, 40 at 300k, 30 at 370k, 20 at 450k. A longer job, or a different one, gets a new chat. The
  cost watch's own words still say hand over; this line wins.
- **A new chat never messages the finished chat that opened it** (rule 105; Sam's Y, 24 Dec): being woken loads that chat's
  whole history again, up to 1% of a week. It tells me in its own chat and writes it in the notes. Every opening message
  says so in one line, unless the chat writing it is really waiting for the result.
- **The handover** is the film's ONE "Where things stand" (old ones to `notes/archive/NAME-handovers.md`), **15 lines at
  most**, in order: Rules that bite next (3, by number); Done; Next (model and effort, a stage not listed above gets your pick and one line why; what it does); Needs Sam; Read
  (the pack in `guides/job-packs.md`, and any extra sections); Open rule requests (searched for in the film's notes); a "For Claude" line for code names.
  Update `story/status.md` (3 lines), commit and push. **The handover check:** `python3 source/handover.py end
  --film NAME` before every handover; first thing in a chat, `handover.py start PARENT_SESSION --film NAME`; every
  fault it lists is fixed, written in the notes or answered first. **The 3 lines at the bottom** of every message to me say what's
  done and what's next, never a request to start a chat or type anything unless the chain has stopped for good (no save).
