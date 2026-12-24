# Job: places and props, reviewed and made better

## Sam's words
Sam, 24 Dec, word for word: "Acting and joins has started. Please go through remaining checks one by one. Old film code audit, refining and stripping
sounds great, and anything else that helps our search tool performance. Cost of picking up a chat -- what can be reasonably done about this? Sometimes
it's just better to talk to the older chat that was managing the specific problem as starting a new chat takes longer and also has a start up cost and
doesn't have as much context. Places and props -- definitely run this as well. Run all tasks simultaneously on Opus Extra."

## What is asked
Places and props have had no review since the big one on 22 Dec, which looked at people, faces, the engine, rules and costs. Do for them what the human body kit did for people:
find what lets them down, then improve the tools so every new film gains.

## In this order
1. **Sam's own words first:** every note about a place, a set, furniture, a view, light, depth, lettering or a held or standing thing, over all films (`notes/ledger/sam/`, the films'
   notes tables, live and archived). Count them by kind, mark what came back in a later film, and say which are already cured in a tool.
2. **Look:** a sheet of our places beside their references, and of our props beside real photos, across a broad spread of films, at phone size and then full size. Judge as a viewer,
   honestly: what looks thin, empty, wrong in size, inconsistent between two views, off the house style.
3. **The tools:** which ways of making a place and a prop exist (places kit, 3D sets, hand-painted, one film's own), what each new film really uses, how long a place takes to build
   and to draw, and what is doubled. Aim for one good road for places and one for props.
4. **Improve, worst first:** the few changes that would have prevented the most notes. Prove each on one place or prop drawn before and after. Flat 2D, one flat colour a shape, one thin
   even line, paper look (`guides/satire.md` "The look") before anything else.
5. Show Sam one before-and-after picture sheet, numbered, with your picks. What is a matter of taste is his.
The House of Commons is that film's chat's: learn from it, do not change it. The old code chat may ask you to take over pieces it moves out of finished films' files.

## Six chats run at once: who may change what (24 Dec)
| Chat | Its own files |
|---|---|
| Remaining checks | the check functions inside shared files (only those functions), `source/checkaudit.py`, `notes/checks/`, preflight, finish's and the send step's check calls |
| Old code and search | finished films' files in `source/`, `source/page.py`, `touch.py`, `projectmap.py`, `maps.py`, `codemap.py`, `guides/project-map.md`, the story look-up pages, `guides/kit-catalogue.md` |
| Picking up a chat | `.claude/hooks/costwatch.py` and the other cost hooks, `source/stepcost.py`, `costbook.py`, `meter.py` |
| Places and props | `source/places*.py`, `sets.py`, `props.py`, `propsheet.py`, `sizes.py` and their guides |
| Acting and joins (already running, session_01J1JB7ZovBZRw2QvezUgLCz) | the acting files, and everything a chat reads as it starts: `CLAUDE.md`, `handover.py`, `guides/job-packs.md` |
| Patriot Christmas final (already running), House of Commons | their own film files (`patriot_christmas*`, `commons_*`, `blocks_chamber.py`): nobody else touches them |
Need a change in another chat's file: send that chat one short message, do not make it. Small commits, merge the main line before every push, push often.

## Bounds (every one of the four)
- Finished films are never redrawn or changed; each has its saved copy (`source/freeze.py`). Anything deleted stays in git: say which commit.
- **No new check, kit test, stamp or lock** (Sam, 24 Dec; `guides/preflight.md` Stage 3). Prove a change by running the real thing and looking.
- Count from the records before proposing; say "no record" where there is none. House style first (Statement Three).
- Take out or mend straight away what the evidence settles, with a "Lost:" line each kind. A matter of taste, or anything Sam has asked for by name, goes to him as
  one numbered Y/N list, your pick first, about 10 lines, everyday words, no file names.
- Cost: aim under 4% of a week each. The week's allowance starts again today at 17:00 UTC with most of it unspent, so work done before then costs Sam least;
  the five-hour allowance (starts again 16:30 UTC) is shared by every chat, so no idle loops and no helper chats.
- No finish.py or whole-film render here (the model guard sends those to a Sonnet chat).
- When your line in `notes/next-jobs.md` is DONE and the other three AND "Build the rules into the tools" are too, you open the guides job: `notes/trim-guides-job.md` says how (Sam's Y, 24 Dec).
- End: this page's "Where things stand" filled in, the main line pushed, the job's line in `notes/next-jobs.md` closed, one message to Sam.

## Where things stand (24 Dec, 12:28, chat session_01J1JB7YdGSumKrMVqoNGc6k; stopped by the cost guard's red limit; carried on by session_01J1JB7VTxHP9TE5HL91dVcn)
**Built and on the main line:** `source/places_furniture.py` (22 shared pieces), `story/ready-places.txt` (five furnished rooms), and in `source/places.py`: `ready: office` and
`without: the plant; the bin` under `## plan` (without only removes pieces listed above it), pieces placed by their middle and the way they face at their real size, the order of furniture that
overlaps a little, rugs and sunlight under everything, and the still set kept as one picture (`_kept_back`: 0.27-0.47 s down to 0.06-0.08 s a drawing, same picture dot for dot in five views; not
where a moving piece such as Coplifting's shop front comes first).
**NOT usable by a film yet:** four pieces have no reference photo, so `propsheet.need_photo` refuses to draw them, and with them every ready room: filing cabinet, radiator, wall clock, pot plant
(also pendant lamp). Every test here ran with PROPSHEET_OFF=1. Wikimedia answered 429 to every request from about 12:07 to 12:25; Geograph forbids automated searching, so leave it. The other 17 kinds were matched
to photos already in the project (references/props.txt), looked at only as small pictures.

### Next, in order
1. Photos for those five kinds: `python3 notes/learn/places-props/find.py` (slow on purpose: one search, then minutes of waiting), save under references/props/rooms/, add to references/props.txt.
   Still refused: ask Sam for them (a numbered question), never draw round the rule.
2. Look at `notes/learn/places-props/office-before-after.jpg` full size: made at the end, NOT looked at. Then draw a ready room with PROPSHEET_OFF unset.
3. `story/satire-template-places.txt` still gives every new film the blank room: put a ready room there, with one of its cameras, and run `python3 source/film_plan.py faults satire-template`.
4. `guides/satire.md` "One set, one plan" still sends a new film to the 3D set code first: say the one road is the places file (a ready room, or pieces under ## plan).
5. Outdoors has had nothing yet (the blank street, yard and sky notes below): the street is the next worst.
6. One numbered before-and-after sheet to Sam with picks, the line in notes/next-jobs.md closed, one message.

### 1. Sam's notes on places and props (my count, about 84 faults; the kinds are one reader's judgement)
Read from: notes/ledger/sam (14 Nov to 24 Dec, lines picked by about 110 words, so some may be missed), craft-census/notes.tsv (Blessed, European Protests, Remakes), the films' note tables.
| Kind | Notes | Films | Came back in a later film? | Tool that already holds it |
|---|---|---|---|---|
| Drawn crude, or not from the real thing | 15 | Blessed, EPR, Swindon, Milburn, Coplifting, DWP'd, Huang, Vetoed | yes, to 17 Dec (the bill, "a flat yellow rectangle") | propsheet: a photo first (7 Dec) |
| Things through things, or in the wrong order | 14 | EPR, Remakes, GTA, Huang, DWP'd, Coplifting, Commons, Vetoed | yes, the most often | places.turned_order; cover.nearest (24 Dec, other chat) |
| Empty: blank wall, floor, sky, nothing outside | 13 | Blessed, EPR, GTA, Patriots 5, Disgraced, DWP'd, Huang, Commons | yes, eight films | nothing until now: the ready rooms (indoors only) |
| Two views disagree, or something pops | 12 | Blessed, Remakes, Patriots 5, Disgraced, Huang | yes | one ## plan a place; until now few ordinary pieces could go in one |
| Wrong size | 9 | EPR, Milburn, Huang, Vetoed, Dumbsday | yes | propsheet real sizes (18 Dec); now each furniture piece has its own |
| In a hand, then gone (or floating) | 6 | Poker Mon, GTA, DWP'd, Coplifting, Vetoed | yes | not looked into |
| Light from nowhere, too dark | 6 | EPR, Swindon, Remakes, Patriots 5, Dumbsday | yes | not looked into |
| Looks like card, or 3D mixed with flat | 5 | Poker Mon, Huang, Disgraced | yes | house style first (23 Dec) |
| Lettering | 4 | EPR, GTA | no record | not looked into; `_words` in places_furniture fits words to a board in perspective |

### 2. What I saw (14 films as small frames; Greggs, jobcentre, Cabinet Room, Huwbris, Prepper larger, three beside photos)
Good: places are recognisable, the places-kit rooms look like one hand drew them. Weak: ceilings and floors are big plain areas in most wide shots; furniture is plain boxes; the older 3D rooms (Prepper, DWP'd) look
like computer drawings beside the flat ones. The worst was today's own starting point: a new film began in a blank grey room with one brown box. The nine things a flat person can hold (mug, phone, paper ...) look right in size and shape: left alone.

### 3. The tools
Places: the kit had 133 kinds in 8 files, but nearly every ordinary thing (window, door, bookcase, desk as `block`) could only face one camera. sets.py (3D) is loaded by 64 files, all but the engine's own from older films;
18 films' own set files hold 19,331 lines (the old code chat's). Cost of the sets stage, where recorded: Patriots 5 2.3% of a week, Brexit Is Done 3.19%; the rest: no record.
Props: held things are `HELD` in blocks_poses. `source/props.py` is NOT dead: source/shots/s1_chop.py and s2_daughter.py load it, with shot, kitchen, mother, daughter, graphite, materials: one old 3D film, for the old code chat to judge as a family.
