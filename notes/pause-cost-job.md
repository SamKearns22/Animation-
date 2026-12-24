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
- **Measured and written up (24 Dec, chat session_01J1JB7YtgtiVi8q4Yopo2ML).** Nothing in how chats behave has changed yet: the hook edit was refused, see "Waiting".
- **Done:** `source/stepcost.py` no longer counts the app's own copies of tool answers as "our hooks" (on this chat 12.8% before, 0.2% after; its test passes). Older ledger rows keep the
  high figure: their transcripts are gone.
- **Taken out:** the "routine words" warning in stepcost.py (Sam's Y of 29 Nov, R16 C3). Nothing had called it for some time (found by the remaining-checks chat, looked up here); its last copy
  is in commit b897e75. The remaining-checks chat asks Sam about the model guard and the note-step counter; not asked again here.
- **Waiting, 1: the hook edit.** The permission check refused a change to `.claude/hooks` (Self-Modification). The whole change is `notes/patches/pause-cost-hooks.patch`, NOT applied; it
  passes the guard's own test on a copy. Today's cost watch also told the remaining-checks chat to stop at step 39, at 1.5% of a 4% job, against the rulebook's 100 to 150 steps. It does three things: the right prices in costwatch.py; nothing about cost or length is shown to Sam any more (his 26 Nov rule); a chat opened by
  another is told not to message its opener when done (chainguard.py `opening`), unless the opener asks for something back. Sam allowed that one command on 24 Dec; the check refused it again (Auto-Mode Bypass), nothing was changed. His permission was for one run
  of that exact command in this chat: do not try it another way or in another chat without asking him.
- **Waiting, 2: Sam's Y or N** to letting a long chat finish a short job on its own problem (rule 85 makes it hand over). Y: `SAME_PROBLEM_HERE = True` in the patched costwatch.py, and the
  sentence "Back after more than an hour ..." in the rulebook's "Fresh chats and the handover" changed to match.
- **Waiting, 3: Sam's Y or N** to chats waking themselves while they wait for him. His rule today is "No scheduled check-ins unless I ask", and the permission check refused it in the test chat.
- **When Sam has answered:** mark this job DONE in `notes/next-jobs.md`, then look at the other four lines named in `notes/trim-guides-job.md`; if all are DONE, this chat opens that job.
- **Not done:** no live test of a scheduled wake or of compacting, so whether a wake buzzes his phone is not known. The week's allowance in dollars (366) was not re-checked.

## What was measured (24 Dec)
**Known, from Claude's documentation** (code.claude.com/docs: prompt-caching, costs, settings-reference; the claude-api skill): on a subscription the main conversation is kept for one hour, and
every use starts the hour again. Opus 5.5/5.6, dollars a million: loading 8.00, re-reading 0.20 (40 times less), output 20. Changing the model loads everything again; changing the effort on these
models does not. The app's own slimming of idle chats works only in chats running on a person's own machine, not in cloud chats like ours. Compacting a chat that has gone cold has to load it first.
**The prices are right:** the app's bill for an Opus chat ($22.0529) and a Sonnet one ($0.1189) comes out of them to the cent.

| Asked | Answer | From |
|---|---|---|
| How much goes on loading chats again | $110 of $1,513 since 2 Dec, 7.3% (all 510 recorded chats: 5.0%) | ledger `split`, joined to Sam's saved messages |
| How often Sam comes back after about an hour or more | 130 times in 469 chats; middle gap 2.9 h; 51 under 2 h, 70 under 3 h, 105 under 8 h. Measured from his last message, so a little long | notes/ledger/sam |
| Who caused it | $68 in 36 chats where he had been away; $42 in 27 chats where he had not | the same |
| What woke the others | Opened three finished chats: four messages from chats they had opened, $3.17, $3.23, $3.54, $3.55 (3.7% of a week in one night). The other 24 chats were not opened: no record of the cause | list_events, `result` |
| Coming back to an old chat | 0.22% of a week for each 100k of history: 200k 0.4%, 300k 0.7%, 450k 1.0%. Within the hour: about 0.01% to 0.03% a step | prices above |
| A new chat, up to its first real work | middle $1.35, 0.37% of a week; half between 0.2% and 0.5%; 21 steps. The old chat's handover comes on top, and it still knows less | 213 Opus chats since 2 Dec |
| When a new chat wins | once the reload is paid, a new chat is cheaper only after about 60 more steps at 250k, 40 at 300k, 30 at 370k, 20 at 450k | $1.35 / (history less 130k) x 0.20 |
| Does a wake keep the history | Yes: Patriot Christmas chat 10 loaded 496k at 08:05, was woken at 08:46 for $0.23, and at 09:10, 65 minutes after loading, still had all of it | list_events, `result` |
| Would waking itself pay | Chats not handed over: 34% were come back to. Two wakes each would have cost $12 and saved $44: $31 net, 2% of the spend. Chats already handed over: $10 net. An estimate from old gaps, not a trial | /tmp simulation over the same records |
| What fills a long chat (174 over 200k) | thinking 17%, writing code 15%, start-up reading 13%, reading kit code 8%, commands 7%, pictures 6%, loading again 5.5%, notes 4%. Our own hooks showed 6.5%, which was the counting fault above | ledger `split` |

**In plain words:** the same problem goes back to its old chat, whenever that is; a different job gets a new chat. The pause itself is the smaller half of the story: finished chats being woken is the waste.
