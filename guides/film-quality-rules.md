# The rulebook: every rule once

Each rule is written here and nowhere else; the other guides say how. **Rule 93 (checks advise, never lock) wins over every other.** "Kept by" names what keeps the rule by itself on a film made from its plan (`source/film_plan.py`), and says when it
could not; **by hand** means nobody keeps it but you. A film with drawing code of its own (House of Commons, Patriot Christmas) gets none of the plan's help: keep the rules there yourself. When Sam approves a rule it gets a row here in the same chat with
the next free number (107); numbers are never reused, and the old ones are at the foot. Where each came from, in his words: `notes/archive/rule-history.md`, read only when a rule is being changed.

## Planning
| # | Rule | Kept by |
|---|---|---|
| 86 | **Learn first.** Before anything new or difficult (a pose, a movement against objects, a hard view, a tool), one plain line tells Sam what could be learned first (list: `guides/pose-kits.md`), as a grey practice clip, with its time and cost. It starts only on his Y, in its own chat. A look he chose in a test is kept as made and the build compared with it. Practice uses the shared parts; a part the kit lacks is built into the kit. | by hand; the start of a chat prints the list |
| 1 | One plan of each place, in metres; every shot is a camera on it; a later change to the layout is named as a cost. | `film_plan.py`, `physical.py` |
| 74 | **Before any drawing, a beat sheet per shot, agreed by Sam** (`guides/beat-sheet-template.md`). Then, after his first answers and before the first animatic, acting notes in plain words for every person in every shot, silent ones too. Ask what a line means wherever its tone could go two ways: a question costs far less than a fix. | by hand; `film_plan.py faults` names a line with no feeling and anyone doing nothing |
| 11 | **Before any movement, every shot is on one board** with its choices as numbered questions; new people, places and moves get a rough sheet. A framing note gets 2-3 numbered framings (one is the script's own camera line), then Sam's number, then a new board. | by hand: `rough.py board`, `rough.py sheet`, `staging.py` |
| 10 | Framing and timing are planned: camera distance, who looks where, each beat's hold (about 0.3 s), how each camera move feels (eased unless the moment wants a snap). No diagonal cameras unless the drawings hold up. | eyes: `playing.py`; the rest by hand |
| 3 | Before building a place, list 8-10 things that make it recognisable and tick them beside Sam's references; before every animatic, compare each real place point by point again. No reference: stop and ask, never draw from memory. | by hand: `benchmark.py` |
| 38 | Front on by default (within about 25 degrees of the lens). A person is three drawings, front, side and back; a three-quarter view only as a last resort, named in the plan with its shot and reason. | the flat people |
| 24 | **What we have, not a price** (Sam's Y, 23 Dec): with each script Sam gets one list, what we have, can adapt and must build, filled by reading the kit catalogue whole. No predicted price until three films are measured on the weekly meter. | `kitlist.py`; `ledger.py` |
| 28 | Reuse first: look in the catalogue before building, build new only where nothing fits, and say so; every new build gets its row there when its stage ends. Reuse the means (rig, looks, tools), never old jokes or content. | a known person's head, build and clothes come back by themselves (`blocks_people.py`); the rest by hand |
| 26 | Every sound effect is listed at planning: `python3 source/sounds.py find WORDS` first (the store of every one we have used; Sam, 25 Dec), and only what is not there asked for, in one message. Sam says every swear and it is bleeped by itself, on the MIDDLE of the word, and starred the same way in the subtitles (w**k, f***ing, s**t). Never ask (Sam, 19 Dec, permanent). | `finish.py` (`swearcheck.py`); a film's own mix must beep its takes |
| 94 | A group on screen: offer Sam a few ways to vary their behaviour before their moves are built; note "Crowd variety offered to Sam: DATE". | by hand |

## Building
| # | Rule | Kept by |
|---|---|---|
| 97 | **Hair comes from the person's own photos as one shape that every view is taken from,** never pieces nudged per view (Sam, 3 Dec: "you are clearly using the wrong tool for the hair"). Name their signature traits first; no skin where the photos show hair. Sam sees one version, never three (19 Dec). | the traced head (`blocks_face.py`); likeness by eye |
| 104 | **Clothes beside a real photo, full size, before Sam sees them** (17 Dec: "If the tie isn't good, why did you deliver it?"). Anything worn that is new or redrawn: every difference is listed and fixed, not only the ones he named. The finished garment joins the kit. Props the same way (rule 100). | by hand: `garmentcheck.py`; props: `propsheet.py` |
| 96 | Milburn's table scenes are the least we accept for acting (Sam, 30 Nov): everyone on screen, talking or listening, has a face that acts and changes on the words, and body moves big enough to see. The acting is written in the plan, never by hand in film code. | `film_plan.py faults`; feelings: `guides/acting-set.md` |
| 102 | **Moves by numbers:** reaching, carrying, walking past, sitting, handing over are worked out in metres before anything is drawn. What cannot be done is said to Sam. His allowances stay as narrow as his words. | the plan; a move it has no words for: `moveplan.py`, its MAP |
| 78 | Anyone resting on something shows the weight: elbow bent a little, forearm forward, nothing below the surface. A limb reaching out ends in a clear shape. | a hand arrives, lets go and goes back: `physical.py`; the weight by eye |

## Checks
| # | Rule | Kept by |
|---|---|---|
| 93 | **Few checks, and they advise, never lock** (Sam, 9 and 24 Dec). Only those in `guides/preflight.md` Stage 3 exist; a new one needs his Y and goes after ten films without a real catch. None refuses, holds or delays anything he asked for: its concerns go WITH the file, in plain words, on a "Checks:" line; on his ask, each as a circled still with why the drawing went wrong. | the send step |

## Notes and review
| # | Rule | Kept by |
|---|---|---|
| 87 | Before fixing, each note is restated in one line with its fix, then fixed without waiting unless it reads two ways. A fix that fails twice becomes 2-3 options on one sheet. New ideas get their cost first. A fix never changes a shot's length unless asked. | by hand |
| 30 | One line per note, "new kind" or "seen before". Seen before: find why the first fix failed, tell Sam, mend the tool that let it back. At a film's end every note is sorted FAULT, CHOICE or ASK in one numbered Y/N message. | by hand |
| 105 | **A fix is proved before it is sent** (Sam, 21 Dec: "If the problem is still picked up on, it's not fixed"). Compare before and after at the exact moments he saw it, over the whole range it can show, never one or two frames: `beside.py` makes the pair by itself for every row of the notes table (25 Dec), and somebody looks. A detector (`fixcheck.py`) only when it earns it (24 Dec): the fix has failed once, the fault is too small or brief to judge by eye, or it will serve other films. It must find the fault in the video he saw; a FAIL is never called fixed. | `beside.py`, at every clip and finished animatic; `fixcheck.py`, printed by `finish.py` and at the send |
| 89 | **A fresh pair of eyes, advice only:** before a send, everything new is drawn alone, full size, beside its references, and critiqued by one new helper; two goes a stage, no third; a fault in one piece is fixed in every piece of its kind. It catches under half of what Sam does and is wrong about as often as right: a second look, never a safety net. What it finds goes to him on the "Checks:" line. | by hand: `critique.py` |

## Working with Sam
CLAUDE.md holds how to write to him and the Statements. Here is the rest of what he has asked for, by the stage it serves.

_For every chat:_
- **A change he can't see** (a tool, a rule, how films are built) is put to him in plain words: the problem in one or two sentences, what is proposed in numbered steps, why, what he'd notice, the other option. This may run over the 10 lines.
- **No contact sheets** (Sam, 7 Dec, permanent): never send him a grid of a clip's drawings ("I need to see it in motion to make any judgement"). Other pictures and clips stay. (To look at a clip myself I open its drawings.)
- **"I want a rule" (or "every film", "from now on", "always") is a permanent rule for all films:** reply with the exact wording and place; on his yes write it in that same chat, once. If it isn't going to serve a purpose, we don't want it there: a step or check that serves none goes, with a "Lost:" line. A change stays if the next film is cheaper or gets fewer notes.
- **Every fix is for all films** (Sam, 23 Nov): it goes into the shared tools or guides. One that can only live in a film's code gets a "move to shared" line in that film's notes.
- **The channel is topical, absurdist news-of-the-week satire; every film is new.** Never suggest doing less, making it worse, trimming the joke, or repeating old characters, places or material.
- **The proposal route** (helpers, a blind judge, the top two in plain English; `source/propose.py`) runs when he asks, or is suggested for a demanding ask that must be got right.
- **People in tests** are the film's own, invented people of the kit, or plain grey: never the old bald default head.
- **Earlier chats can be read** (`list_sessions`, `list_events`): look there before asking him anything he may have answered.
- **Notes:** a film's notes keep the brief checklist, open notes and Where things stand (under 4,000 words); finished ones go to `notes/archive/` at each handover, the whole file the day he says it is posted.
- **Process work** is costed apart and never counts in a film's 15%. **Three accounts (A, B, C), one record:** the real cost is the app's weekly meter, which files itself at each chat's start (`source/meter.py`); a film's cost is the rises on each account added up, and a rise while two jobs ran is called shared, never split; dollar figures only compare chats, never quoted to him as real cost. Before it ends a chat records the app's dollar figure, its stage and its account letter; a chat on a new account asks him its letter, once.

_For planning and building:_
- **One face, never three** (Sam, 19 Dec): "create a single correct one using intelligent tools". Every sheet he sees shows one head per person.
- **Sound:** voices only, no effects unless the script names them or he asks. He records every voice; never ask who voices them.
- **No title by default; no CranbriJoos sign-off** (18 Dec): `finish.py` adds one only with `--signoff`.
- **The brief is a checklist:** every detail of his brief and notes is a line in the film's notes, ticked against the film before the first animatic.

_For clips, animatics and finals:_
- **Before any full render, offer an animatic** (a quick, lower-quality whole film) and wait for his Y or N. **Ask before a final and wait for a clear yes**; "fix this before the final" is not a go-ahead. A whole-film look is always the animatic, never a silent stand-in (29 Nov). No check sheet before it unless he asks.
- **No animatic while a shot is missing anyone the brief puts in it:** say so instead. If a drawing was stopped, the message names it, the seconds and the plan.
- **Each animatic goes to him the moment it is drawn, marked unchecked** (23 Dec), in the chat only (what is saved online waits for its checks); the finished one, with captions and Hook Text, follows. If he has given no Hook Text by the first animatic, ask for it.
- **Before every animatic the moves are checked against the acting notes:** fewer rounds, not cheaper ones.
- **An animatic is one command:** its checks run while it draws and the advice comes with it (rule 59). Line-by-line frame checks only when he asks; suggest one when it is needed. **Practice clips** are sent as made, with no checks or critique.
- **"Override"** (his own typed word, 23 Nov) skips every check, guard and step in the way of that one ask, each named to him ("Checks: skipped by Override: …"). Never skipped: his locked shots, deleting work, saving. **"Just go"** skips waiting for his yes, never the checks or the handover.
- **Unattended runs stop after one animatic:** never stack rounds he hasn't seen.
- **Notes on movement get a short clip** of just those seconds; clips need no yes; a full animatic once the clips look right. After each batch of notes, up to three rounds on your own (render, critique, fix), each with a clip or sheet and a two-line summary, stopping early for a taste call or anything that removes something he has seen.
- **A question about the film is answered, not acted on:** the answer and the plan, then his Y.
- **"Hold" means collect, don't act:** say how each note was understood and will be fixed, change nothing until he says go. **"Hold responses until all my notes are through": no replies at all** until then.
- **Files:** under 50 MB, a few MB each, MP4 (a GIF only if asked); tell him the size. Only the finished version goes on GitHub, in `animations/`; the latest animatic and its clean render are kept in `animations/drafts/` (`finish.py` saves them; push them) until the film is posted.

_For the end of every chat:_

### Models and chats
- **Never Fable; tools are improved on Opus** (22 Dec). Planning and building anything new: Opus, high effort. A round of his notes, or building from a clear plan: Opus, medium. Routine work that is a chat's whole job, and status questions: Sonnet 5.6, low effort (`claude-sonnet-5-6`).
- **Rendering, finishing and sending are done by the chat that has the film open,** whatever it runs on (24 Dec); a Sonnet chat only when none has it open.
- **Chats open the next chat themselves** (create_session, no count) with the handover's model, effort and place ("chat 3"), the Animation- project attached (`source_url`, the main line); the reply must list it before he is told the chat is working, and a chat without it adds it before any work and says so. A chat on the wrong model for its next stage opens one on the right model, never carries on, up or down. A new chat first checks it can save to GitHub, else stops and tells him.
- **The chain stops only at a question for him, a failed save, or a chat that pushed no new work.** His answer goes back to the chat that asked, which carries straight on. **One question, one chat** (Sam, 25 Dec: "it isn't useful for multiple chats to be asking me the same question"; three had asked him which shop view): a film's main chat asks everything about the film; a side chat asks only about its own drawings, and puts the rest under "For the film"; a chat that hands over a question stops asking it and names the chat that now has it. He never starts a chat or types a prompt unless a save failed.
- **Chat size:** about 100 steps, up to 150 to finish a stage; never hand over mid-fix; not under about 40 unless it is notes after an hour's gap or a whole routine stage. No scheduled check-ins unless he asks.
- **Push notifications** when a render or long job finishes, fails or needs him, and at every stage end. Say how long a render will take, and took.

### Fresh chats and the handover
- **A fresh chat for every round and every cost warning:** amber, finish the step and hand over; red, hand over at once unless he types "override". **But a short job on the chat's own problem is finished there** (24 Dec), however long he has been away: under about 60 more steps at 250k of history, 40 at 300k, 30 at 370k, 20 at 450k. A longer job, or a different one, gets a new chat. Never switch a long chat's model: it pays for its whole history again (for Sonnet, he says "hand over to Sonnet"). The warning says so itself, and is for you only: nothing about cost or length goes to him.
- **A new chat never messages the finished chat that opened it** (rule 106; Sam's Y, 24 Dec): waking it re-loads its whole history, up to 1% of a week. It tells him in its own chat and writes it in the notes; every opening message says so in one line, unless the opener is really waiting for the result.
- **The handover** is the film's ONE "Where things stand", 15 lines at most, old ones to `notes/archive/NAME-handovers.md`: Rules that bite next (3, by number); Done; Next (model and effort, one line why if the stage isn't listed above); Needs Sam; Read (the pack, and any extra sections); Open rule requests; For Claude (code names). Then `story/status.md` (3 lines), commit, push. `python3 source/handover.py end --film NAME` before every handover and `handover.py start PARENT_SESSION --film NAME` first thing in a chat: every fault it lists is fixed, written down or answered first.

## Old numbers (code comments and notes still use them)
- **Done by a tool, nothing to read:** 2 the real next room shows through a door · 7 mouths match the takes · 17 nothing passes through anything, the nearer hides the further · 19 a check says PASS, FAULT or COULD NOT TEST · 29 time and shot in a review copy's corner · 32 fallen pieces lie flat · 37 sounds and references go on GitHub · 43 eyes on whoever they speak to · 47 a small fix is spliced in, a full re-render needs Sam's Y · 49 a famous head passes the likeness check · 52 the sign-off, if asked for: 1 s, with a follow line · 59 an animatic is one command · 66 a failed render leaves no old file · 70 captions, Hook Text and speed (1.1x) are put on by `finish.py` · 77 beards from the photos · 80 seated front on, knees and lap show · 85 the cost watch · 92 a nod is big enough to see and never comic · 95 drawn frames are kept · 98 a touch lands on the other person's drawing · 99 every picture is clipping-checked · 100 a new prop needs its photo · 101 arm and body are one outline · 103 a story post needs no checks or sign-off · S4 joins at 24 a second · S5 pupils stay inside the eye · S7 the paper look, on every picture he sees · S11 the softer voice · S12 every person is marked woman or man.
- **Kept in the guides (`guides/satire.md`, `guides/figure-rig.md`):** 6 nothing pops in or out · 13 one house look, clothes and design kept through a turn · 14 no blank brief rows · 16 crossing the screen keeps its direction over a cut · 18 a joke's prop at least 40 px · 20 held things turn with the holder · 22 my set dressing is on the cast sheet · 41 poses and hands · 61 every code file opens with a MAP · 72 no return to rest just before a cut · S2 the hand moves the thing · S8 bullet holes on real surfaces · S9 one sound per hit · S10 riding · L1 lying down.
- **Joined:** 5, 57, 83 to 17 · 9 to 6 · 12 to 5 · 15 to S7 · 21, 42, 64, 69, 81 to 41 · 23 to 61 · 25 to 10 · 27 to 26 · 31 to Models and chats · 33, 40 to 8 · 34 and S1 to the critique's lines · 35 to 1 · 36, 39, 44, 54, 55 to 24 · 45 to 11 · 46, 56, 76, 79 to 89 · 51 to 49 · 53 to 32 · 58, 67, 73 to 59 · 60 to S3 · 62, 71, 75, 82 to 70 · 68 to 38 · 84 to 3 · 4 to the critique · 91 to 86. 105 was given twice: the one about messaging the opener is now 106. M and P numbers are "Working with Sam".
- **Ended by Sam:** 8, 48, 50, 63, 65, 88, S3, S6 · 90 (the kit tests: three are left).
