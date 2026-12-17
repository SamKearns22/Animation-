# How a film gets made: every stage, check and tool

Dec 2, 2026 · Sam

_Copied into the project on 2 Dec from the Claude Doc made that day (so all three of Sam's accounts can read it); this file is now the one to keep up to date. The numbers at the end are rebuilt from the cost records by a tool at each film's end and weekly for process work; the Low/Medium/High ratings in the stage pages are rechecked by judgement each time._

## How to read this

Every stage below shows what it costs and how well it works. The films, their real costs, the cost per stage, the process work between films and the cost per account are in the last part, **"The numbers, rebuilt from the cost records"**, which a tool rewrites from the cost records kept for every chat (so the figures there are the up-to-date ones; on 2 Dec they put the eight films since Blessed at about 4.3 weeks of allowance, roughly 54% of a week each against the 15% aim, and the process work between films at about 3.8 weeks).

**Usage rating** (what the stage costs per film, as a share of one week):

- **Low:** under 1%.
- **Medium:** 1% to 5%.
- **High:** over 5%.

**Effectiveness rating** (does it stop faults reaching you, or do its job, across these films):

- **High:** does its job nearly every time; you rarely give a note it should have caught.
- **Medium:** helps, but notes of its kind still reach you, or it works only part of the time.
- **Low:** rarely catches what you later notice, or its cost leads to rework.

A few honest limits. Chats before 12 Nov were on an earlier account, so some Blessed costs are estimates. Many chats are labelled only "auto" in the records, so splitting a film's cost between stages is approximate. Only Open Wounds kept a record of what each check caught, so some effectiveness ratings are judgement from your notes, not exact counts.

## The whole process at a glance

A film passes through 14 stages, and the two most expensive (building the movement, and fixing your notes) are also the least reliable. Stages 11 to 13 repeat once for every round of your notes.

| # | Stage | What happens, in one line | Usage | Effectiveness |
| --- | --- | --- | --- | --- |
| 1 | Script arrives | Your brief becomes a tick-list; the drawing kit is tested; old parts that fit are found | Low | High |
| 2 | Planning and questions | Timing, places, cast, sounds, one message of questions, the cost estimate | Medium | Medium |
| 3 | Acting notes and group ideas | Every person's acting, shot by shot, sent to you; ideas to vary a crowd | Low | Medium |
| 4 | Reference photos | Photos of real people and places found online | Low | Medium |
| 5 | Learning something new first | A move or view never drawn before is practised on a grey figure | High | Medium |
| 6 | Cast (the characters) | Faces of real people matched to photos, bodies, clothes, model sheets | High | Medium |
| 7 | Sets and props | Rooms, streets and objects drawn from one floor plan | Medium | Low |
| 8 | Shot board | Every shot drawn still with its real camera before anything moves | Medium | Medium |
| 9 | Building the movement | Poses, walks, hands, heads and faces brought to life | High | Low |
| 10 | Fresh-eye critique | A separate helper looks at new drawings cold and lists faults | Medium | Medium |
| 11 | Pre-flight checks | About a minute of automatic checks before any whole-film render | Low | Medium |
| 12 | Animatic (draft film) | The whole film drawn, with words on screen, the Hook Text and sign-off, sent to you | Medium | High |
| 13 | Your notes rounds | Each note found, fixed, re-checked and sent back as a short clip | High | Medium |
| 14 | Final render and posting | Your clear yes, the full-quality film, saving, filing, the end-of-film lessons | Low | High |

Three things run in every chat, whatever the stage: starting up and handing over (High usage across a film, Medium effectiveness), the checks on each message to you (Low, Medium), and the cost record (Low, High for recording, Low for keeping films on budget). Work on the process itself between films is rated in the last two sections.

## Stage by stage

Each stage lists what happens, every tool and check it uses (with the name it has inside the project, so it can be traced), then its two ratings and the evidence for them.

### Stage 1. The script arrives

Your script, title and brief are turned into a tick-list, so no detail you ask for can be lost. The drawing kit's self-tests start in the background, and the catalogue of old parts is searched for anything that fits.

| Tool or check | What it does | Name in the project |
| --- | --- | --- |
| Film start | Starts the kit's self-tests and writes "kit found at the start" into the film's notes | kitfilm.py begin |
| Kit self-tests (about 290) | Small trials proving each drawing tool still catches the fault that taught it; a full run takes about 44 minutes of machine time | kittests.py |
| Catalogue search | Finds existing people, sets, props and moves that match the brief, in plain words | catalogue.py find |
| Code finder | Finds the right piece of code in one step, across the whole project | page.py find |
| Brief tick-list | Every detail of your brief and notes, ticked off before the first animatic | the film's notes, from the notes template |
| Message saver | Saves every message you type to the project as it arrives, so none is dropped | handover.py log |

**Usage: Low.** Under 1% of a week; the self-tests run on the machine, not in the chat.

**Effectiveness: High.** The message saver caught all four dropped notes on Blessed and has kept every brief since. Reuse is real: the 19 Nov study found only 2 to 3 missed chances to reuse old parts, worth about 0.1-0.2% of a week.

### Stage 2. Planning and the questions to you

The chat works out the length from your speaking pace, every place and what is in it, every person and what they do, every sound, and anything to avoid. It sends one message of numbered questions, each with a suggested answer. It also writes the cost estimate: every person, set, prop and move is marked "already built" (almost free) or "new" (priced from past costs).

| Tool or check | What it does | Name in the project |
| --- | --- | --- |
| Floor plan of the world | One map in metres of every place, door, camera and facing, so all shots show the same place | plan.py |
| Cost estimate | Prices each new thing from what similar things really cost before | ledger.py estimate |
| Stage cost forecast | At each stage's end, says where the film is heading | ledger.py stage |
| Pre-flight guide, stages 1-2 | The list of things to ask in the brief (timing, set dressing, cast, props at real size, sound) | preflight guide |
| Satire guide | How the series' films are made: starting up, getting it right first time, the acting list | satire guide |
| Sound list | Every sound effect asked for in one message; every swear bleeped | voices.py (bleep check) |
| Risky moves list | The 3-4 riskiest moves are named for short rehearsal clips first | rule 8 |

**Usage: Medium.** About 1-4% per film (Patriots 5's plan chat was 3.8%). Protest Tiers spent about 10% on extra planning research.

**Effectiveness: Medium.** The questions and floor plan work well. The estimate does not: every film but Protest Tiers ran over it, by 1.4 times (Disgraced, Milburn) up to 4.4 times (Patriots 5).

### Stage 3. Acting notes and ideas for groups

After your first answers, you get every person's acting, shot by shot, in plain words: face, body, what they react to and the word each move lands on. Silent people are included. If a group is on screen, you are offered a few ways to vary how they behave.

| Tool or check | What it does | Name in the project |
| --- | --- | --- |
| Acting list | Shot-by-shot acting for every person, sent to you before anything moves | rule 74; the hand-over check refuses to end without "Acting notes sent" |
| Head-move size | Every head move in the acting list must be at least 22 dots on the full frame, so a stranger sees it | movesize.py |
| Group variety offer | A few ways to vary a crowd's timing, moves and personalities | rule 94 |
| Milburn standard | Milburn's table scenes are the minimum for face and body acting | rule 96 |

**Usage: Low.** Mostly writing; well under 1% per film.

**Effectiveness: Medium.** It was added because acting notes kept coming back, and it helps. But the check only proves the list was sent, not that the drawing follows it: Patriots 5's notes show this gap, and the Milburn standard was added on 30 Nov because faces still were not acting enough.

### Stage 4. Reference photos

For real people and places, photos are found online: news and press galleries first, free photo libraries after. For a real person, at least 4 front or three-quarter photos from at least 6 different sources are tried before you are ever asked. If a site refuses, you are asked straight away what would let it through.

| Tool or check | What it does | Name in the project |
| --- | --- | --- |
| Photo search order | News, wire and press sites, then free libraries; one failed try per source, then the next | Plan job pack |
| Recognisable-things list | 8-10 things that make each real place recognisable, ticked against the photos | benchmark.py (rule 3) |
| Page reader | Reads a web page when a download is blocked | the web-reading helper |

**Usage: Low.** A few searches per film.

**Effectiveness: Medium.** It works when photos exist. You had to say "the internet is flooded with photos of these people" twice on 29 Nov before the six-source rule was written.

### Stage 5. Learning something new first

Anything the kit has never drawn (a new pose, a move against an object, a hard view) is practised first as a short clip on a plain grey figure, with no film checks. You are reminded of this in one line and choose whether to do it.

| Tool or check | What it does | Name in the project |
| --- | --- | --- |
| Learn-first reminder | Printed at the start of a chat when something new is coming | handover.py start (rule 91) |
| Practice clips | Grey-figure tests with no checks, sent as made; results kept for reuse | practice mode; notes/learn |
| Pose kits guide | The default tool and order of work for a new pose | pose kits guide |
| Test bench | A plain grey space for drawing hard moves cheaply | bench tools |

**Usage: High.** When it is needed it dominates the film. Grand Theft Autism's shot 4 (Jason leaning out of the car: 14 failed tries) cost about 59% of a week. The seated-body job for Open Wounds cost about 31%.

**Effectiveness: Medium.** Done the old way, inside the full film with every check, it was very poor. Once moved to the grey test space, a test clip went from about 80 minutes to about 3 minutes a render. The rule now exists, but no film since has fully proven the saving.

### Stage 6. Cast: the characters

Every person is built: real people's faces matched to their photos, hair, beards, age lines, skin colour, body shape and clothes. Each new person gets a model sheet (front, side and back, plus seated or lying if the script needs it). Everything new is drawn alone at full size and critiqued before the cast sheet goes to you.

| Tool or check | What it does | Name in the project |
| --- | --- | --- |
| Face picker | Makes three heads from a person's photos, tuned until the likeness check passes, and picks the hair piece (about 2 minutes) | facepick.py |
| Likeness check | A famous head must score 60% or more and come 1st in a line-up | rule 49 |
| Blind name test | A separate helper looks at the cartoon head cold and says who it is, then ranks a line-up | nametest.py (the namer) |
| Age lines | Cheek folds, crow's feet, eye bags, forehead and mouth lines | agelines.py |
| Beard tool | Five plain lines (moustache, under the lip, chin, cheeks, colour) you confirm before the cast sheet | beardkit.py (rule 77) |
| Colour check | Flags skin, hair or beard far from the photos | people.colour\_faults |
| House-look checks | Stops a face looking like a doll, or lines that the photos do not show | facehouse (doll check, line check) |
| Women's builds | Every woman reads as a woman in every view; a blind judge must say "woman" 3 times in 5 | castsheet.py build (rule S12) |
| Cast sheet | The sheet of everyone you approve | castsheet.py |
| Cast judge | Fresh helpers judge the cast blind | castjudge.py |
| Eyes inside the outline | Pupils never leave the eye shape | house style eye check (rule S5) |
| Big enough face | Every famous person gets one shot with the face at least 240 dots tall | famous face size check (rule 50) |

**Usage: High** (rechecked 2 Dec: the chats written down as cast give only 3.9% a film, but most cast work was recorded without its stage, so the figures here stand). <!-- kept: stage 6 High --> Open Wounds' cast and sets took about 21% of a week. Walliams' face in Blessed took 5 chats and about 11%. Grand Theft Autism's cast and its cast notes took about 19%.

**Effectiveness: Medium.** The tools now produce a recognisable face far faster than before. But likeness notes still reach you: Kemi's face lines and Blair looking "doll-like" (Open Wounds), and Danny's stubble and jaw (Patriots 5, caught by the critique first).

### Stage 7. Sets and props

Every room, street and object is drawn from the one floor plan, dressed with the everyday things that place would have, at real size and height. Doorways and windows show the real next room.

| Tool or check | What it does | Name in the project |
| --- | --- | --- |
| Set builder | Draws rooms and buildings, with real rooms through every doorway | sets.house, doorway check (rule 2) |
| Painted-object check | No painted object overlaps another unless meant; feet stand on the floor | setcheck.py (rule 83) |
| One-room check | Every camera's view shows the same room, with no huge blank patches | seenchecks.py (room check, from Disgraced) |
| Recognisable-things list | The real place's 8-10 features, compared point by point before each animatic | benchmark.py (rule 3) |
| Set dressing audit | Dressing shown on the sheets and clear of every action | audit.py (rule 22) |
| Joke prop size | Every joke prop at least 40 dots tall at phone size | readability check (rule 18) |

**Usage: Medium.** About 2-5% per film (Patriots 5's sets chat 2.3%; Blessed about 5%).

**Effectiveness: Low.** Your Disgraced room notes (too much blank wall, the bookcase not lining up between views, a rug that looked like a block) were not seen by any check; the one-room check was only built after. Blessed's "pool table reads as a desk" was the same kind of fault.

### Stage 8. The shot board

Before anything moves, every shot is drawn still with its real camera, the cast at their marks and true heights, the start, key moment and end. Your choices on it come as numbered questions. A framing change gets 2-3 options as stills, and you pick one.

| Tool or check | What it does | Name in the project |
| --- | --- | --- |
| Shot board | Draws every shot as stills from the film's own drawing | rough.py board (rule 11) |
| Re-staging | 2-3 numbered framings for a note about where people are or the camera | staging.py |
| Composition sheet | Busy actions spread across the frame; pre-flight refuses without it being sent | rule 14 |
| Front-on rule | Each person within about 25 degrees of the camera unless the plan names a reason | posecheck.py (rule 38) |
| Who is in each shot | A shot missing anyone the brief puts in it fails | cast check (rule 14) |

**Usage: Medium.** Usually 1-2%, but Open Wounds' board was redone unplanned for about 23% of a week.

**Effectiveness: Medium.** It catches framing and staging problems before they cost a render. It does not catch movement faults, which only show in motion.

### Stage 9. Building the movement

Poses come from the tested pose gallery; walks, runs, sitting, hands, heads and faces are animated to the acting list. This is where most of the drawing work happens.

| Tool or check | What it does | Name in the project |
| --- | --- | --- |
| Pose gallery | Tested poses, each with the views it works from | posegallery.py, pose gallery guide |
| Figure rig | How flat cartoon bodies are built and moved | figure rig guide |
| Sitting kit | Seated bodies with knees and lap; no sinking when sitting or rising | sitting.py (rule 80) |
| Turned heads | Faces turning, mouths and eyes on a turned face | turnhead.py |
| Hand check | Every arm ends in a visible hand in every frame | handcheck.py (rule 41) |
| Body check | Looks for arms reaching behind the body, stubs and broken poses | humancheck.py (runs only when you ask) |
| Move check | Walk and run numbers; running at the camera uses the front run | moves.py (rule 63) |
| Acting check | Heads and faces actually move on the words | acting.py, actcheck.py |
| Compare tool | A new drawing beside its reference | compare.py |
| Drawn angle check | The angle drawn matches the plan | posecheck.py |
| Eyelines | Everyone looks at who they are dealing with | eyeline recorder and look sheet (rule 43) |
| Rehearsal clips | 2-3 second clips of the riskiest moves first | rule 8 |

**Usage: High.** The biggest single cost in almost every film: Protest Tiers' moves about 11%, Open Wounds' moves and fixes most of its first 44%, and Grand Theft Autism's shot 4 alone about 59%.

**Effectiveness: Low.** Most of your notes are about bodies and movement: things passing through each other, hands, knees, sitting, heads that barely move, eyes not on the other person. Each check was added after a note, so each new kind of fault still reaches you first.

### Stage 10. The fresh-eye critique

Before anything new is sent to you, a separate helper that has not seen the work looks at it cold, beside its references, and lists faults. Each stage gets one critique pack, two hunts at most, with one fresh helper each.

| Tool or check | What it does | Name in the project |
| --- | --- | --- |
| Critique pack | Puts the pictures, the brief and the checklist together for the helper | critique.py pack |
| Critic helper | The fresh helper that writes what it sees | the critic |
| Critique checklist | The questions every critique asks (poses, hands, faces, sets, movement) | critique checklist guide |
| Record and fixed | Records the faults found and which were fixed | critique.py record, fixed |
| Critic test bench | Measures how many known faults each helper finds | critic-bench record |

**Usage: Medium.** About 0.1-0.2% per pass, but about a quarter of every build chat once the follow-up work is counted.

**Effectiveness: Medium.** On the test bench, helpers found 1 to 9 of 12 known faults, usually 2 to 5 (about a third). In real films it does catch things: Disgraced's knees and hands, Patriots 5's face. On Blessed it saw the pool table fault, but the fix missed it, so it reached you anyway.

### Stage 11. Pre-flight checks

About a minute of automatic checks before any whole-film render. A quicker check of words, mouths, captions and shot lengths runs first, until clean. The film cannot render until pre-flight has passed on the code as it is now. Since 26 Nov, checks advise rather than block: they print their concerns and the work goes ahead.

| Tool or check | What it does | Name in the project |
| --- | --- | --- |
| Quick check | Script, mouths, captions and shot lengths in seconds, with no frame drawn | preflight.py --text |
| Full pre-flight | Runs only the checks for what the film contains, and names the ones skipped | preflight.py |
| Render lock | No animatic or final without a pass on the current code | rule 59 |
| Written exceptions | Every fault left needs its own written reason | waivers.py |
| Collisions | Nothing solid passes through anything solid, on every frame | audit.py (rule 5) |
| Pop-ins | Nobody appears or vanishes in one frame | audit.py (rule 6) |
| In front or behind | Nearer things hide what is behind them; nothing flips between frames | viewchecks, clipcheck (rules 17, 57) |
| Direction across a cut | Movers keep their direction unless the plan swaps it | viewchecks (rule 16) |
| Drawing checks | Kit checks for hands, resting weight, touches, marks, sounds | kitchecks.py |
| Voices and mouths | Takes match the script; mouths open once a syllable | voices.py (rule 7) |
| Captions | Style, timing on the syllable, readable speed | subtitles.py (rule 62) |
| Hook Text place | The Hook Text covers nothing important | hookcheck.py (rule 75) |
| House look | Paper texture, outlines, shadows, 12 drawings a second | house style check (rule S7) |
| Seen-by-Sam checks | Eyelines, one room, closed mouths, armrests (moved into the shared kit from Disgraced) | seenchecks.py |
| Every-frame watch | Shows only frames changed since the last watch; offered before each clip or animatic | seeing.py watch |

**Usage: Low.** Cheap to run (Blessed's whole pre-flight report was tiny). But fixing or answering its faults, and its paperwork refusals, cost whole chats: Patriots 5 spent 2.4% on one.

**Effectiveness: Medium.** It catches many real faults before you see them. But on Open Wounds only 4 of 24 flags answered were real, and one check printed 270 lines in 13 runs. On Blessed it caught your note 1 and then let it through as allowed. The every-frame watch's flags were real only about a third of the time, and in the blind test each way of looking caught only 1 or 2 of 14 of your movement notes.

### Stage 12. The animatic (the draft film)

You are offered an animatic before any full render. It is the whole film at a smaller size, with the time and shot number in the corner, captions, the Hook Text and the CranbriJoos sign-off, delivered at 1.1 times speed. It is sent in the chat so you can watch it on your phone.

| Tool or check | What it does | Name in the project |
| --- | --- | --- |
| Small render | The whole film at 540 by 960 with the time stamp | the film's own final command, small |
| Finishing step | Adds captions, the Hook Text, the sign-off and the 1.1 speed | finish.py (rule 70) |
| Sign-off | The beaver sipping from the carton, 1 second, with the next follow line | signoff.py (rule 52) |
| Frames kept | Each drawn frame is saved, so a re-run draws only what changed | rule 95 |
| One wait | One wait per render, with a phone notification when it ends | waitcheck.py |
| Send gate | Checks a video before it is sent | humancheck.py sendgate |
| Drafts kept | The latest animatic is kept until the film is posted | finish.py |

**Usage: Medium** (rechecked 2 Dec against the cost records: about 1.1% a film over four films). Each of these chats runs on the cheaper model and usually costs 0.1-0.7% of a week, but a film has several.

**Effectiveness: High.** It is the step that shows you the film; every one reached you as intended. A whole-film render now takes about 20 minutes because the seated bodies are heavy.

### Stage 13. Your notes rounds

Each note is restated in one line with its fix, found in the code, fixed, looked at, and sent back as a short clip of just those seconds. Every note also asks why no check saw it, and that check is improved. A note you have given before is treated as a warning: why the first fix failed is found before anything changes.

| Tool or check | What it does | Name in the project |
| --- | --- | --- |
| Fix pack | The one page a fixing chat reads | fix pack guide |
| Note step counter | Asks what is stuck at 12 steps; stops the note at 20 | notesteps.py |
| Show the code | Prints the 40 or so lines a note touches | page.py show, fn.py |
| Who else uses it | Before changing a piece of code, lists every film and check that uses it | touch.py |
| Rerun line | After an edit, names just the self-tests to rerun | touch.py hook, kittests --touching |
| Look | Draws the frame at phone size and every meeting point at full size | look.py |
| Short clips | Just the seconds a note is about | the film's final command with a span |
| Repeat-note rule | A repeat note: find why the first fix failed and tell you | rule 30 |
| Two-fail rule | A fix that fails twice becomes 2-3 options as stills | rule 87 |
| Critique-fix rounds | Up to three rounds on its own after each batch of notes | Asking me before you go on |

**Usage: High.** Blessed's two rounds and Walliams' face came to about 30%. Open Wounds' fault fixing after animatic 1 was about 17%. Patriots 5 drew 52 notes.

**Effectiveness: Medium.** Notes do get fixed, and since 27 Nov each leaves a new check. But repeats keep coming: 8 of Open Wounds' 16 notes, 7 on Patriots 5, 6 on Disgraced and 4 on Grand Theft Autism had been given before.

### Stage 14. Final render and posting

Only after your clear yes, the film is drawn at full size. It is checked against the safe area, finished, kept under 50 MB, sent in the chat and saved. The film is bookmarked at the exact version it came from, and the end-of-film lessons are drawn up.

| Tool or check | What it does | Name in the project |
| --- | --- | --- |
| Clear yes | No final without your clear yes; "fix this before the final" is not one | Asking me before you go on |
| Full render | The film at 1080 by 1920 | the film's own final command |
| Finishing step | Captions, Hook Text, sign-off, 1.1 speed | finish.py |
| Small fixes spliced in | A small fix to a finished film is spliced in, not fully redrawn | rule 47 |
| Film bookmark | Records the exact version each posted film came from | freeze.py |
| Story posts | A scene cut from a finished film, with no new checks | rule 96 (story posts) |
| End-of-film lessons | Every note sorted into fault, choice or ask, sent as one numbered message | rule 30, kitfilm.py lessons |
| Estimate check | The real cost against what was promised, told to you plainly | handover end (estimate check) |

**Usage: Low.** Under 1% per film.

**Effectiveness: High.** Finals reach you as asked. The end-of-film lessons are where most new checks come from.

## Costs that come with every chat

A film now takes 12 to 58 chats, and every chat pays these costs whatever its stage. Every action in a chat re-reads the whole conversation so far: at a typical size each action costs about 5 cents before it does anything. So the number and length of chats matter more than which model runs them.

### Starting a chat

| Tool or check | What it does | Name in the project |
| --- | --- | --- |
| Setup | Installs the drawing tools and rebuilds the code index at the start of each chat | setup.sh |
| Branch scan | Lists other chats' unsaved work so it can be merged or named | branches.py scan |
| Start check | Reads the last hand-over, prints just the sections to read, and checks the model is right for the stage | handover.py start (the start card) |
| Learn-first line | Reminds about anything new coming up | handover.py start |
| Project rules | The core rules, one job pack, and only the rules a note names | the three reading layers |

**Usage: High** across a film. Start-up reading is about 15% of each chat, and a chat now starts at about 97,000 tokens (small chunks of text the model reads) before any work. Over 40 chats that is roughly 9% of a week per film.

**Effectiveness: Medium.** Chats pick up where the last left off and the right model is used. But a start sometimes reads more than it needs (one look at an earlier chat cost about 11,000 tokens for little).

### Watchers on every message and every action

| Tool or check | When it runs | What it does | Name in the project |
| --- | --- | --- | --- |
| Cost watch | Every message and action | Amber at 3% of a week (finish and hand over), red at 5% (hand over now) | costwatch.py (rule 85) |
| Message saver | Every message you type | Saves it so no note is lost | handover.py log |
| Override word | Every message you type | Your typed word "Override" skips the checks for that one ask | override.py |
| Plain-words learner | Every message you type | Learns which words you do not use | plainwords.py learn |
| Note step counter | Every action | Counts steps per note | notesteps.py |
| Chain guard | Every action, and when a chat opens the next | Stops a chat on the wrong model, or opening one without a model | chainguard.py |
| Finder nudge | Every search by hand | Reminds the chat to use the one-step code finder | finderwarn.py |
| Rerun line | Every code edit | Names just the self-tests to rerun | touch.py hook |
| Model guard | Before commands | Guards which model runs | modelguard.py |
| Send gate | Before a video is sent | Checks it first | humancheck.py sendgate |
| Schedule guard | Before a scheduled task is made | Guards against unasked check-ins | triggerguard.py |
| Cost record | End of every reply | Writes the chat's cost into the film's record | ledger.py auto |
| Proposal hook | End of every reply | Watches for rule changes that need the proposal route | propose.py hook |
| Promise watcher | End of every reply | Checks 71 promises the project has made are still kept | watcher.py |
| Plain-words check | End of every reply | Stops a reply to you that uses jargon | plainwords.py |

**Usage: Low.** Each takes about 0.05 seconds. The real cost is the plain-words check: it stopped 77 replies, each needing a rewrite, and 117 of its flags were single everyday words like "guard" or "hook".

**Effectiveness: Medium.** The cost watch and message saver work well. The plain-words check catches real jargon but also blocks harmless words. About 15 watcher entries check nothing.

### Ending a chat and opening the next

| Tool or check | What it does | Name in the project |
| --- | --- | --- |
| Hand-over check | About 28 checks before a chat may hand over (dropped notes, acting notes sent, fixes moved to the shared kit, code maps, estimate checked) | handover.py end |
| Hand-over | Where things stand, in 15 lines at most | the film's notes |
| Saving | Pushes to the chat's own branch and the main line | git push |
| Status | Three lines on where the film is | story status file |
| Next chat | Opens the next chat itself, on the right model, with the project attached | opening a chat |
| Phone notifications | When a render or long job ends, fails, or needs you | push notifications |

**Usage: Medium.** A few steps per chat. The hand-over check stopped hand-overs 102 times (48 of them about the cast sheet), and each stop costs a fix and a rerun.

**Effectiveness: Medium.** It stopped notes being dropped. But most of its roughly 28 checks have never stopped anything.

### The cost record

| Tool or check | What it does | Name in the project |
| --- | --- | --- |
| Ledger | Each chat's real cost, per film and per stage | ledger.py (estimate, stage, appcost, audit) |
| Quiet cost line | Recorded at every hand-over; shown to you only when something is wrong | costline.py |
| Budget stop | Stops at the budget and every 10% over it, for your answer | rule 24 |

**Usage: Low.** Runs on its own.

**Effectiveness: High for recording, Low for steering.** Every film's cost is known. But only Protest Tiers and Disgraced landed near their plan, and 43 of 185 cost rows lacked a chat name at the 29 Nov audit.

## What the ratings tell us

The money goes where the drawing is hardest (movement, faces, and fixing notes), and that is also where the checks see least. The cheap stages at the start and end work well.

**Every stage by usage and effectiveness** (the picture in the original, as a table):

| Effectiveness ↓ / Usage → | Low usage | Medium usage | High usage |
| --- | --- | --- | --- |
| **High** | 1 Script arrives; 14 Final and posting; the cost record (recording) | 12 Animatic | nothing |
| **Medium** | 3 Acting notes; 4 Reference photos; 11 Pre-flight checks; the checks on each message | 2 Planning and questions; 8 Shot board; 10 Fresh-eye critique; ending a chat and opening the next | 5 Learning something new first; 6 Cast; 13 Notes rounds; starting a chat |
| **Low** | the cost record (keeping films on budget) | 7 Sets and props | 9 Building the movement |

Green is cheap and works well; red is costly and works least well. Nothing yet sits in the costly-and-works-well corner.

### Work on the process between films

**Sam, 2 Dec: work on improving the process between films is costed separately and never counts toward a film's 15% of a week.** Since 11 Nov, jobs that improve the process have cost about 3.9 weeks of allowance, about the same as the eight films. Each is counted here because it was paid for.

| Job | Dates | Cost (share of a week) | What it gave | Usage | Effectiveness |
| --- | --- | --- | --- | --- | --- |
| Proposal route (helpers and a blind judge for every change; includes two tool chains run under it) | 15-29 Nov | 155% (78 chats) | Better-judged rule changes; the body check work | High | Low: since 26 Nov it runs only when you ask |
| Overnight runs and morning reports | 13-22 Nov | about 70% | The message saver, the face tool, age lines | High | Medium |
| Cost investigations (diagnosis, fixes, budget, real cost) | 11-29 Nov | about 37% | The fix pack, step counter, who-uses-this tool, chain guard | High | Medium: Disgraced was the cheapest film since |
| Kit building (ranking list, one way of building, house look, line-up and link tests, crowd pack) | 11-26 Nov | about 31% | Shared parts every film reuses | High | Medium |
| Natural seated lower body | 25-26 Nov | 31% | Seated bodies with a bum and real knees | High | Medium: knee notes came back on Disgraced |
| Check audits and repairs | 12-29 Nov | about 29% | Two dead checks deleted; lists of what each check does | High | Low: few checks were removed or merged |
| Start-up trim and instructions clean-up | 29 Nov | about 6% | A shorter start card | High | Not yet proven |
| Seeing test (new ways of looking at frames) | 26-27 Nov | 5% | The every-frame watch | Medium | Low: caught 1-2 of 14 of your notes |
| Small tool jobs | 11-19 Nov | about 3% | Hand-over tools | Medium | Medium |

### Where to act first

- **Building the movement** (High usage, Low effectiveness) is the biggest gap. Most of your notes land here.
- **Your notes rounds** and **repeat notes** come next: about a third of notes in recent films were ones you had given before.
- **Sets** are cheap but miss what you see; your Disgraced room notes had no check.
- **Starting each chat** costs about 9% of a week per film on its own. Fewer, fuller chats would cut it without touching quality.
- **The estimate** is rarely right, so it does not yet keep films within 15%.

<!-- NUMBERS: rebuilt by source/costbook.py; do not edit by hand -->
## The numbers, rebuilt from the cost records

_Rebuilt 2026-12-17 from every chat's cost record, from all three accounts. Costs are shares of one week's allowance. Work on the process between films is counted on its own and never toward a film's 15% (Sam, 2 Dec). The ratings in the stage pages above are judged by a chat each time these numbers change; the worked-out usage below is only a guide for that._

### Films

| Film | Dates | Planned | Spent | Chats | Notes from Sam | Notes given before | Cost with a stage named |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Blessed | 11-13 Nov | 19% | 49% | 24 | not counted | not counted | 0.0% |
| Protest Tiers | 12-16 Nov | 64% | 83% | 60 | not counted | not counted | 0.0% |
| Milburn | 17-18 Nov | 24% | 25% | 20 | not counted | not counted | 0.0% |
| Grand Theft Autism | 19-23 Nov | 53% | 108% | 58 | 23 | 4 | 21% |
| Open Wounds | 23 Nov-2 Dec | 52% | 72% | 45 | 14 | 7 | 32% |
| Patriots 5 | 27 Nov-2 Dec | 15% | 67% | 40 | 52 | 7 | 34% |
| Disgraced | 29 Nov-2 Dec | 15% | 21% | 12 | 34 | 6 | 36% |
| DWPD | 30 Nov-4 Dec | 15% | 25% | 15 | 5 | 1 | 31% |

All films: 449% of a week, about 56% each against the 15% aim.

### Cost per stage

Only chats whose stage was written down count here; older chats were often written down only as "auto".

| # | Stage | Films with it recorded | Average per film | Usage, worked out |
| --- | --- | --- | --- | --- |
| 1 | The script arrives | 0 | - | not enough records |
| 2 | Planning and questions | 1 | 3.8% | Medium |
| 3 | Acting notes and group ideas | 1 | 0.1% | Low |
| 4 | Reference photos | 0 | - | not enough records |
| 5 | Learning something new first | 1 | 2.8% | Medium |
| 6 | Cast | 2 | 3.9% | Medium |
| 7 | Sets and props | 2 | 2.7% | Medium |
| 8 | Shot board | 1 | 2.0% | Medium |
| 9 | Building the movement | 3 | 6.8% | High |
| 10 | Fresh-eye critique | 0 | - | not enough records |
| 11 | Pre-flight checks | 1 | 0.2% | Low |
| 12 | Animatic | 4 | 1.1% | Medium |
| 13 | Notes rounds | 5 | 7.4% | High |
| 14 | Final and posting | 0 | - | not enough records |

### Process work between films (on its own line, never part of a film's 15%)

| Job | Dates | Chats | Cost (share of a week) | In the last 7 days |
| --- | --- | --- | --- | --- |
| Proposal route (helpers and a blind judge for every change) | 15 Nov-17 Dec | 98 | 187% | 9.1% |
| Overnight runs and morning reports | 13 Nov-2 Dec | 31 | 72% | - |
| coplifting | 7-17 Dec | 30 | 51% | 5.2% |
| Check audits and repairs | 12 Nov-4 Dec | 21 | 42% | - |
| Kit building | 11 Nov-3 Dec | 21 | 40% | - |
| Cost investigations | 11 Nov-8 Dec | 25 | 37% | - |
| huangderful | 4-6 Dec | 16 | 35% | - |
| Natural seated lower body | 25 Nov-17 Dec | 18 | 33% | 0.2% |
| vetoed | 17 Dec | 17 | 29% | 29% |
| acting-learning | 3-4 Dec | 9 | 18% | - |
| right-first-time | 4-5 Dec | 9 | 16% | - |
| huang | 3-4 Dec | 7 | 15% | - |
| r20-rules-sort | 10-17 Dec | 12 | 14% | 14% |
| Start-up trim and instructions clean-up | 29 Nov-9 Dec | 10 | 14% | - |
| r18-clipping-mend | 9 Dec | 3 | 7.9% | - |
| r6-turned-heads | 17 Dec | 5 | 7.4% | 7.4% |
| Seeing test | 27 Nov | 3 | 5.1% | - |
| armpit-line | 17 Dec | 1 | 3.9% | 3.9% |
| r1-body-shapes | 17 Dec | 2 | 2.8% | 2.8% |
| tool-health-fix | 7 Dec | 1 | 2.7% | - |
| Small tool jobs | 11 Nov | 3 | 2.0% | - |
| catalogue-finder-job | 3 Dec | 1 | 1.8% | - |
| r7-crossed-legs | 17 Dec | 1 | 1.7% | 1.7% |
| plan-gate-and-neck | 6 Dec | 1 | 1.7% | - |
| r19-true-sizes | 10 Dec | 1 | 1.6% | 1.6% |
| body-shapes | 6 Dec | 1 | 1.5% | - |
| acting-learning-handover | 3 Dec | 1 | 1.3% | - |
| kit-test-marks | 3 Dec | 1 | 1.2% | - |
| acting-review-3-dec | 3 Dec | 1 | 1.1% | - |
| Process breakdown and the shared cost record | 2 Dec | 1 | 1.1% | - |
| r18-clipping-mend-part2 | 9 Dec | 1 | 0.7% | - |
| r15 | 17 Dec | 1 | 0.6% | 0.6% |
| plainwords-captions | 4 Dec | 1 | 0.6% | - |
| r13-limits | 9 Dec | 1 | 0.4% | - |
| tool-health-fix-17dec | 17 Dec | 1 | 0.0% | - |

All process work: 649% of a week; 75% in the last 7 days.

### By account

A, B and C are Sam's three Claude accounts, in the order he began using them.

| Account | Chats | Cost |
| --- | --- | --- |
| A | 9 | 13% |
| B | 18 | 45% |
| C | 24 | 37% |
| not recorded | 600 | 1028% |

<!-- /NUMBERS -->
