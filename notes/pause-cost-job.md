# Job: what picking a chat up again costs, and what can be done

## Sam's words
Sam, 24 Dec, word for word: "Acting and joins has started. Please go through remaining checks one by one. Old film code audit, refining and stripping
sounds great, and anything else that helps our search tool performance. Cost of picking up a chat -- what can be reasonably done about this? Sometimes
it's just better to talk to the older chat that was managing the specific problem as starting a new chat takes longer and also has a start up cost and
doesn't have as much context. Places and props -- definitely run this as well. Run all tasks simultaneously on Opus Extra."

## What is asked
"Cost of picking up a chat -- what can be reasonably done about this? Sometimes it's just better to talk to the older chat." He is right that an old chat holds what a new one
has to find again. So the aim is NOT "always open a new chat": it is to make going back to an old chat cheap, and to say honestly when each is the better choice.

## Known today
- A chat's history is kept ready for about an hour; after that, the next message pays to load all of it again. 12% of Patriot Christmas went on this (24 Dec).
- By the cost watch's own figures (fitted to this account in November, so check them): loading again costs about 8.0 a million, re-reading what is still kept about 0.18,
  some 40 times less. A fresh chat starts on about 90,000 pieces of reading, plus the steps spent finding things again.
- The cost watch tells every chat to push Sam to a new chat after an hour, and at "red". That advice may be wrong for the same problem, and CLAUDE.md forbids telling him chats are long.

## In this order
1. Measure over the last ten films' and tool chats' records: how many pauses over an hour, how long, what each cost, and what a new chat on the same matter cost up to the point
   where it knew as much. Give the break-even in plain words (same problem or a new one; how long the old chat's history is).
2. Try, on a small test chat of your own, and measure from the meter, never from belief:
   a. **Keeping it warm:** a chat that ends on a question to Sam wakes itself for a few seconds before the hour is up (send_later), a set number of times, then stops.
      Does it keep the history ready? What does a whole evening cost? Does it buzz his phone or fill the chat with lines? If it does either, find a quiet way or drop it.
   b. **A slimmer history before the pause:** the app's own compacting, just before a chat goes quiet or on coming back, against what it forgets.
   c. **Less piled into a chat at all:** which printouts and pictures make up most of a long chat's history, and which could stay out.
3. Read the current Claude documentation before relying on how the hour or the prices work (the claude-api skill; `read_documentation` for this app). Say what is known and what is measured.
4. Build only what the measuring shows is worth it, set the cost watch's advice right (it should name the cheaper choice for THIS case, briefly, and never nag Sam), and tell Sam the
   result: when to go back to the old chat, when to open a new one, and what it now costs.
Not yours: what a new chat reads as it starts; the acting chat was asked for that by Sam. Swap findings with it by message.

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
