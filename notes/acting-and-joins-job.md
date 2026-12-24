# Acting and joins (tool job; Sam's Y, 24 Dec 2026): eyes, reactions and cuts put right before anything is drawn

## Sam's words
- 24 Dec: "Yyy" to "a way to catch weak acting and rough joins between shots before Sam sees them", then "Start the acting and joins job."
- 24 Dec: "this current job should comprehensively cover a broad sweep of films not just the most recent in order to get a good picture of where we are with acting (it's already better since 5.6 came into effect)"

## What his notes say (70 notes, 17 films, October to 24 Dec; each one: notes/learn/acting-joins/notes.tsv)
| Kind | Notes | Films | What held it before | Now |
|---|---|---|---|---|
| Too little: nobody reacts, a flat face, stock still | 28 | 15 | the acting set (4 Dec) gives the feelings; nothing said when one was not used | a line with no feeling, a listener or a silent shot with nothing written is a fault in the plan |
| Too much, or the wrong feeling | 16 | 10 | sizes capped in the acting set (4 and 17 Dec): uncanny notes stopped after Coplifting (10 Dec) | nothing new; taste stays Sam's |
| Eyes on the wrong thing or on nobody | 13 | 11 | filmkit.eyeline: each film had to log its own looks, and most never did | the eyes find whoever speaks by themselves (playing.minds) |
| Joins: a pose that jumps, somebody gone or there at once | 13 | 8 | a cut check that no film ever ran (gone in the 24 Dec clear-out) | changes carry over the cut (playing.over_the_cut); what is left is a fault in the plan |

- Since 5.6 (22 Dec): Dumbsday V2 one acting note, Patriot Christmas six (three were joins, one the eyes), against 13 on The Patriots 5. Two films only: a good sign, not proof.
- **Why they came back:** eyes and joins were each left to every film to do by hand. A film that forgot had no tool to notice.

## Measured on the drawings themselves (24 Dec; a picture a second, who is where, faces and hands)
| Film | Speaker's eyes on the other person | A talking face changes (seconds in 100) | Talking hands move | Listeners who did nothing through a line |
|---|---|---|---|---|
| Milburn (Sam, 30 Nov: "the minimum standard") | 7 of 21 (the rest at us, meant) | 12 | 17 | 3 of 10 |
| The Patriots 3 (Sam, 29 Nov: the energy he wants) | 15 of 29 | 32 | 57 | 2 of 11 |
| Patriot Christmas, animatic 1 | 24 of 45 | 63 | 35 | 3 of 18 |
| Patriot Christmas now | 54 of 59 | 56 | 36 | 4 of 19 |
Not measured this way (time): the other 13 films with notes. The numbers say how much moves, never whether it is right.

## Tried on the versions Sam gave notes on
- **Joins** (`playing.cuts` on Patriot Christmas's animatics 1, 2 and 3, 33 joins): his notes 26 and 28 (9 to 10, 10 to 11) read 59 to 74 cm; every other join at most 18 cm but one, 7 to 8, 62 cm in all three, which he never named.
- **Patriot Christmas as it stands (24 Dec) still has two:** 7 to 8 (62 cm: side-on with the present, then square to us) and 11 to 12 (48 cm: square to us, then side-on). Looked at: real. Asked Sam.
- **Eyes** (note 19): The Patriot's eyes on Santa 18 of 83 seconds in animatic 1, 88 of 97 now; Santa's on him 75 of 83.
- **One short scene, one thing wrong at a time:** `python3 notes/learn/acting-joins/run.py`: 12 of 12 told right, nothing false on the clean one. An arm change that jumped 47 cm at the cut carries over with no jump.
- **Tried and left out:** a fault for a long line said with a still body. Milburn, the film he calls the standard, does it in 2 of its 5 long lines.
- The Patriots 3 (another way of drawing people, 11 lines on 5 of 8 joins) was not looked at: do not read `playing.cuts` on a finished film as a list of faults without looking.

## What it cannot do
- Say whether the feeling chosen is the right one for the line, or funny: that is the beat sheet and looking.
- Films with their own drawing code (the House of Commons, every finished film) get none of it: `python3 source/playing.py OUT.mp4.look.json` reads a kept record for pose jumps when somebody asks. Nothing runs it by itself (Sam, 24 Dec: a check is never the first answer).
- Not yet used on a new film: the first one written as a plan is the real proof.

## Notes
| # | what | Sam's words | why it got through | kind |
|---|---|---|---|---|
| 1 | the sweep | "comprehensively cover a broad sweep of films not just the most recent" (24 Dec) | I had begun from Patriot Christmas alone | done: 70 notes, 17 films |

## Found on the way
- `source/branches.py`: out of time, its fetch was killed and left a lock, so every later look at the branches failed for the whole chat, and `scan` said "none". Now it stops cleanly and says COULD NOT FETCH.
- Branches named, not merged (not this job's): claude/dumbsday-v2-final (blocks_flat.py, body-kit.md; the body kit's page has it), claude/commons-build-9 (an older Commons test).

## Start-up reading (Sam, 24 Dec: "Is there any more unnecessary content ... that you can cut?")
- This chat began at 45,000 tokens (earlier chats 57,000 to 61,000). A trial with the skills list, the unused helpers and the review and question tools blocked: 21,200 to 11,800 in a bare test chat. Six more app tools and the documents add-on
  were not in the trial. Estimate for a real chat: about 45,000 down to about 30,000; only the next fresh chat proves it.
- The change would be to `.claude/settings.json` permissions.deny (this project only). The app's guard blocked it three times; not done, and not to be tried again without Sam's Y to the corrected list below. **DONE 24 Dec, 22:09 (Sam: "2. Y"): one edit, accepted.**
- **Corrected (24 Dec, on Sam's question): the first list was wrong to call everything on it unused.** `general-purpose` is the helper `critique.py` and `propose.py` start; `add_repo` is the rulebook's way to attach the project to a chat without it;
  Grep and Glob are named in `guides/proposal-route/helper.md`. All off the list. What is left is the app's own (skills, question box, review and chapter tools, Claude Docs, spare helper kinds): nothing in the project calls it, and none of it is ours to delete.
- Sam, 24 Dec: "if you're picking up on them and we don't use them and they're not useful, then the answer isn't to block them, it's to suggest either deleting them or improving them."
- **The light critique helper is switched on (Sam's "Okay", 24 Dec):** three runs each on the same pictures, 15 of 51 of Sam's known notes against the heavy one's 13, at $0.34 a run against $0.71. Scores: notes/critic-bench.tsv; the old bench tool is in git history (deleted 24 Dec).
- Found by the test: `.claude/hooks/limits.py` refuses a second picture within 3 steps once, and a critique pack is several pictures, so the helper asks for most of them twice (12 to 15 refusals a run; six ran at once, so one alone may meet fewer). Mend: let pictures inside a critique pack through. A hook file: Sam's to allow.
- The app's extras, corrected list (register_repo_root goes with add_repo, so it stays too): about 12,000 of 45,000 tokens, an estimate.

## Where things stand (24 Dec)
- Done: the tool, joined to every new film; the guides say so. No kit test added (a new one only on Sam's Y).
- Patriot Christmas's two joins: Sam, 24 Dec: "don't do anything with that" (its final is rendering). Left alone; its film files are the same as the ones pictured, so both turns are in it, and he has been told.
- Done: the Patriot's four eye numbers copied into `source/actingset.py` (Sam's Y): 75 settings identical before and after, and the template film no longer loads finished films' files.
- Waits for Sam: the start-up list. He asked (24 Dec, 12:57) for everything on it to be explained; this chat hit the 5-hour limit before it could answer, so the "Continue all work" chat explains it. The light critique helper is done.
- Next: the cost of pauses (notes/next-jobs.md). The first new film written as a plan is this tool's real proof.
- **Leftovers in this job's files (from the remaining-checks chat, 24 Dec; looked: the lines are there), put to Sam to delete:** `handover.py` kept_report_faults and the SEND GATE lines (they look for the body check, now gone); `guides/job-packs.md` lines 67 and 86-87 (24 Dec, 22:43: handover.py's part is gone too.)
  (posegallery for new poses, the framing stop); `acting.py` check, check_gestures, check_list (no caller found; no catch on record). Sam's Y, 24 Dec: the acting checks and the guide lines are deleted; handover.py's part is DONE 24 Dec, 22:12 (Sam: "3. Y I approve"). Before that: the app's permission check refused it at 12:59 UTC, after Sam's Y ("Logging/Audit Tampering"). The "Continue all work" chat (24 Dec, 21:00) made the same edit before it had found that refusal, then undid it unsaved. Harmless dead lines (they look for a record nothing makes): do not try again, here or in another chat, without a fresh Y from Sam to this one edit.

## 24 Dec, night: is the speaker seen, does anything happen, who is who (Sam's Y)
- Asked after 18 planted mistakes were put through the plan tool: 12 stopped or put right, 5 passed in silence, among them a woman speaking for 8 s hidden behind a man with her back to us.
- Built in `source/playing.py`, told by `film_plan` on every film made from a plan, before anything is drawn (0.2 s a film): `heard` (a speaker with their back to us, out of the picture or with over 40% of the face behind
  something, with the nearest mark that clears it), `dead` (over 2 s with nothing said and nothing written to happen), `alike` (two people in one shot dressed the same; `uniform` in their first line when it is meant).
- Tried on 13 scenes, right on all 13, nothing false on the clean ones, the proof scene or the template; the hidden cases and the marks it gave were drawn and looked at.
- Still silent: a feeling that does not suit its line. That is the stranger test's (notes/stranger-test-job.md).
