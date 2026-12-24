# Job: trim the written rules and guides (Sam's Y, 24 Dec; starts once the four jobs of 24 Dec and "build the rules into the tools" are done)

## Sam's words
24 Dec, asked "The written rules and guides run to about 82,000 words, and many still mention checks that are gone. Shall I trim them once these four chats finish?": "Y".
Same day: "Strip everything away that doesn't serve a direct, consistent, and useful purpose."

## Who opens it
Whichever of the five chats (remaining checks; old code and search; picking up a chat; places and props; rules into tools) finishes LAST: when the other four lines in `notes/next-jobs.md`
say DONE, mark this job STARTED there, push, then open the chat (create_session: model opus, effort xhigh as Sam chose for these jobs, this repository, the main line, this page).

## Known on 24 Dec
- `guides/*.md` and CLAUDE.md: about 82,000 words. Largest: rule-history 19,505; kit-catalogue 15,419; satire 6,846; film-quality-rules 6,239; best-practice 6,162; acting-set 4,299.
- Many rows name checks, kit tests and tools taken out on 24 Dec (`notes/archive/check-audit-24-dec.md`; then the four jobs' own pages).
- Contradictions found 22 Dec (`notes/archive/audit-22-dec.md`, "5 Rules"): hair (methods.md), the sign-off (best-practice.md), contact sheets (figure-rig.md).
- The acting and joins chat (session_01J1JB7ZovBZRw2QvezUgLCz) was asked to cut what a chat reads at its start (CLAUDE.md, job-packs.md): read what it did first, and do not redo it.
- Rule 85's row says every reply on amber or red opens with a 'Cost:' line; CLAUDE.md (Sam, 26 Nov, permanent) says never tell him his chats are long. The hook still asks for that line too
  (`notes/archive/pause-cost-job.md`).

## How
1. Which guide sections do chats really open (the chat records)? One nobody opens in ten films goes, or its one useful line moves to where it is read.
2. One rule, one place, one wording: join doubles, settle contradictions by the newest of Sam's words, take out names of things that no longer exist.
3. Sam's own words and permanent rules are never dropped, only moved or joined: list each rule before and after, so none is lost. A rule he might want gone goes to him as a Y/N question.
4. No new check or rule. Report: words before and after, what a chat now reads for each stage, and every "Lost:" line.
Cost: aim under 3% of a week.

## Where things stand
- **DONE 24 Dec** (session_01J1JB7ZjivH65KPERrVMY1K). `guides/*.md` with CLAUDE.md: 81,802 words to about 18,600.
- **CLAUDE.md and the rulebook** went in on Sam's Y, 24 Dec ("Y. 100% confident this will work and not compromise quality?"; answered no, not 100%). His question led to a rule-by-rule comparison first: about twenty small details the short
  versions had dropped were put back (25 degrees for front on, the ways a chain of chats may stop, what is saved online waits for its checks ...). The old pages, whole: `notes/archive/claude-md-to-24-dec.txt`, `notes/archive/rulebook-to-24-dec.md`.
- **Verified on Sam's ask, 24 Dec ("Verify your 'what can go wrong' theories").**
  1. *A lesson lost from the other guides:* true, about twenty small ones. Every old sentence was set beside the new pages by its words, the 414 with no near match read by eye; put back: silence before a hit, a too-small detail reads as a glitch, an invented face
     that looks like a politician, a walk's character, what an ambulance holds, never cut frames to shorten, and so on. The rest were sources, dead tools, the old solid people, or said elsewhere. None was a rule with a number.
  2. *The new pages send a chat wrong:* tried by making a 7-second film from them alone in a throwaway copy (two people, a ready living room, a ready street, a mug, a walk, a nod, three feelings, a kneel): plan, kit list, cast sheet, stills, check, render, finish: all ran, in the house style.
     All 52 commands and flags the pages name exist. Three faults met, all mended: the pages no longer said to start the notes from the form (mine); a person's mark was explained as metres from the camera when it is the place's own plan (older; he stood off the picture and `faults` said only
     NOT MEASURED: it now says NOT IN THE PICTURE); the ready living room's own coffee table was called a fault and stopped the film's check (older; `physical.sized`).
  Not tried: a crowd, a fight, Sam's real recordings, a full-size final, the critique, a notes round on a film he has seen.
- **If the first new film gets a note an old page would have prevented:** find the line in those two pages, or `git show 2790ec4:guides/NAME.md`, and put it back in the page that stage reads.
- **What a chat reads now, in words** (before, now; about): planning 27,600 / 7,000; building 10,300 / 4,100; notes round 5,500 / 3,100; animatic 6,100 / 3,200; final 5,700 / 3,100.
- **Which sections chats opened** (780 chats, `notes/ledger/*.json`): job-packs 304 chats, rulebook 190, catalogue 119, satire 79; reference-pack 4, best-practice 7, methods and pose-gallery 14 each, nearly all word searches.

## Where everything went
| page | words before, now | what happened |
|---|---|---|
| rule-history | 19,733 to 0 | moved whole, word for word, to `notes/archive/rule-history.md` |
| kit-catalogue | 15,379 to about 2,800 | every shared piece kept, one line each; finished films' things are names only, with how to see them in history |
| satire | 6,158 to 1,950 | rewritten for films made from their words; Sam's 23 Dec verdict on the look (what makes a drawing look AI-made) joined "The look" |
| best-practice | 6,162 to 620 | general animation theory gone; the scene lessons kept |
| acting-set | 4,352 to 950 | two tables; the numbers are in `source/actingset.py`, the sources in `notes/learn/acting-library/README.md` |
| figure-rig, reference-pack | 5,210 to 910 | one page on bodies and movement, for the flat people |
| pose-gallery, methods | 4,163 to 0 | the gallery was the old solid people's; the proven ways live in `source/methods.py`, which writes the ones a film needs into its notes, now with the flat people's tools |
| job-packs, preflight, fix-pack, pose-kits, tiktok-design, critique-checklist, beat sheet, notes form | 12,140 to 6,480 | doubles joined, dead checks and tools out |

## Contradictions settled, by the newest of Sam's words
- New films' people: the method list and the start of a pose job still told chats to use the old solid body; now flat (Statement Three, 23 Dec). `methods.py`, `handover.py` (POSE JOB), `kitlist.py`, `catalogue.py` changed to match.
- Hair: three versions to pick from, against "one, never three": one (19 Dec). Sign-off on every film: none (18 Dec). Contact sheets: none (7 Dec). A note means "add a check": mend the tool (24 Dec). Hook Text in the middle and level: the tilted card (18 Nov).
- Weight on one leg "the natural way to stand": no (Sam, 11 Nov). Percent-of-a-week prices in the learn-first list: gone (no predicted prices, 23 Dec).
- In CLAUDE.md and the rulebook: the "Cost:" line on every long chat (against 26 Nov); the three lines at the foot of every message; two waiting-for-a-render rules (20 Dec's stays); 105 used twice (the one about messaging the opener becomes 106).

## Rules, before and after
Every number is in the rulebook: its row, or "Old numbers" at the foot (done by a tool / kept in a guide / joined / ended by Sam). None dropped. Rules 16, 18, 20, 22, S8, S9 had left the rulebook on 9 Dec because a check kept them; those checks went on 24 Dec, so their
words are now in `guides/satire.md` and `guides/figure-rig.md`, where a chat reads them. Sam's own words that left a page: `notes/archive/sams-words-from-the-guides.md`.

**Lost:** the twelve principles and other textbook theory; the table of answers to messages from checks that are gone; the research source lists; the old solid people's pose tables and settings; the story behind each lesson where the lesson says it alone.
**Added:** nothing new; no check, no rule.

## Left for others
- A film's `check` still asks Sam about adding "a faint bed of room sound" under a silence; he ended room tone on 10 Dec. Its words want changing (`QUESTION FOR SAM`).
- `kitfilm.py lookups` still starts the old face tool (`facepick.py --satire`) for a real person; new films use traced heads. Its line in a film's notes can be ignored.
- Comments in drawing code still name pages that are gone (`moves.py`, `views.py`, `posegallery.py`, `dumbsday_v2.py`): left alone, because a changed drawing file makes kept pictures be drawn again. `# BUILT-IN` tags name kit tests that are gone.
