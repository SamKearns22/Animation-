# Tool health fix (tool job; Sam, 7 Dec: "Sounds like we should fix those first")

Kind: tool job (process work, own cost line: `ledger.py appcost tool-health-fix COST --stage process`).
Asked in Coplifting's plan chat (session_01GznaARi3KVNDuGwoUZpPfZ). Coplifting is held until this is done.
Coplifting's beat sheet: agreed by Sam on 7 Dec (recorded by the Coplifting chat; do not ask again).

## Where things stand (7 Dec, chat 1, session_01GznaAShenHYanuKpFETo2G)
`toolhealth.py` on 7 Dec 09:48 said 9 of 16 working. Since the 7 Dec list was written, the model guard and the cost
records read "working" (nothing to do), and "Saving to GitHub" newly read "partly": that one was a false alarm (this
copy held only the last 71 commits of history, so older chats' work looked missing; with history fetched it reads
working).

## Plan (chat 1)
1. Kit list: add rows for the real new builds (attack, pounce, movesize, appsafe, hat_size, hairsheet, the Open Wounds
   room plan, people_before, framestore, clipstamp, wikifetch, planning, the Huang-derful cast); a "PART OF x.py" file
   counts under its parent; another film's own files are not this film's builds; the film's own one-off files get
   `not kit` lines. Impossible to miss: the handover's stop on unlisted builds fires at every stage of a film, not
   only the four build stages. Also mend the stored list never being read (`text is None` after text was set).
2. Handover: a message from another chat (`<cross-session-message`) and a pasted chain opening ("For Claude: ... chat
   N ... Opus/Sonnet") are never saved as Sam's; one shared pattern in handover.py, used by toolhealth. The 8 wrong
   entries are taken out of the saved logs (git keeps them).
3. Cost watch: (a) the app-cost row takes its step count from the chat's own record at once, and a stray estimate row
   of the same chat filed under another record is folded into it; the health test counts a chat as measured when any
   row of it has steps. (b) At red the warning repeats every 10 steps with the count past red, not once.
4. Plain words: (a) it lets a reply through only after it has itself sent that reply back once (another check
   blocking first no longer waves it through); (b) it learns from Sam's own words (a quoted phrase, "about X", "what
   is X"); (c) "explain why/how ..." (a request for reasons) is not counted as confusion; (d) the refusal gives the
   everyday wording for the commonest slipped words ("main line" 48 times). Real-use test: last week's real
   confusions replayed through the learner.
5. Saving to GitHub: the health test fetches the week's history itself before judging (a short copy reads "broken:
   cannot judge", never a false "partly"); a stale git lock older than 10 minutes is cleared.
6. Body check: counts only films first saved this week; a film Sam sent with his own "Override" is named as his
   choice, not a miss (Huang-derful's final: sent by Override three times on 6 Dec).
7. Printout limits: a cut keeps the fault lines (errors, FAIL, STOP, refused, partly, broken) as well as the first
   and last lines; search results get a cap of 80 lines unless a cap is given; long answers from outside tools are
   cut (tested live; if the app refuses, said plainly). Pictures that come back from a web browser stay out of reach.
8. dwpd-final.mp4 added to the freeze list, `freeze.py tag --push`.
Each fix gets its kittest; toolhealth must read "working" for each on its real-use test.

Gate (Statement One and Right first time):
- S1 quality and cost: process work, aimed at about 4-6% of a week; kept cheap by reusing the existing tests and
  records, one pass per tool, and reading only each tool's own functions.
- 1 proven methods: each fix uses a route already proven in the project (the handover's not-Sam list, the cost
  records' merge, the limits hook's changed step, the catalogue stop); the outside-tool cut is tested live first.
- 2 tools hold the limits: every fix goes into the tool itself (the saver, the cost watch, the catalogue stop at
  handover end, the plain-words hook, the limits hook), so the fault cannot happen again; no after-the-event check.
- 3 look as a viewer while building: no drawing in this job; each message to Sam is run through the plain-words
  check as a draft first, as Sam reads it on his phone.
- 4 views the drawing can carry: no drawing or camera in this job; no views are chosen.
- 5 physical: no drawing in this job; cause and effect is kept in the tools: each finding traced to its real cause
  (a short copy, a missing step count, a wrong pattern) before it is changed.
- 6 note given twice: the plain-words note has come 11 times: the first fixes learned only flagged words, never
  Sam's own words, and another check's block waved replies through; both are mended inside the tool.
- 7 choices not mistakes: Sam's Override sends are his choice and are named as such, never counted as tool misses.

## Not kit (new files that are tools or this film's one-off pieces)
