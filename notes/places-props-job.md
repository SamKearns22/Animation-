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

## Where things stand
- Opened 24 Dec from the check audit's chat (session_01J1JB7YvGtmrAfpvJqe5QM7). Nothing done yet.
