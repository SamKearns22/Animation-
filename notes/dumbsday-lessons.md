# Dumbsday lessons: what to change in the tools (20 Dec, process job; Sam's question of 20 Dec)

Sam asked for the most powerful improvements from Dumbsday, each checked by independent rounds until certain.
Method: Sam's own words for the film (notes/ledger/sam/, 18-19 Dec, and the animatic-5 batch in
notes/archive/dumbsday-handovers.md), the cost ledgers, and the code. Five draft points went to two fresh reviewers
(round 1, told to disprove them), were corrected, and went to a third (round 2). Only what survived both is here.

Why fewer notes is the whole game on cost: across the 17 ledgers with 10+ chats, a chat costs 1.15-2.43% of a week
(Dumbsday 1.97; 24 chats, 47.3% against a 15% aim). Every round of notes is several chats.

## Suggested (survived both rounds)
1. **The end-of-chat checks cannot see Sam's messages.** handover.py turns() drops every message carrying an origin
   kind; the app stamps Sam's typed messages origin "human" (the message saver got this fix on 17 Nov, turns() did
   not). Proved on this chat's own record: 0 of Sam's messages read. So the notes-table gate, the ledger's note count
   and its repeat finder get nothing: notes counted per film fall from DWP'd 5 to Huang-derful 0, Coplifting 1,
   Vetoed 0, Dumbsday 0, and repeats went unflagged (Thor's cape twice; line-up too distant three times, after three
   times in Vetoed; beard at the chin twice; brows "seen before"). Fix: turns() uses the saver's TYPED/ROBOT test and
   also drops parent-chat seeds (SEED/CHAIN_RE; a seed is saved as Sam's in nxtzghzw.md); kittest on a record shaped
   like this one. Round 2: the "every ask carried" check is not a STOP, so this does not stall handovers.
2. **One kit route (Sam's own 20 Nov plan, notes/one-route-kit.md: freeze old films, then one clean kit).** 11 live
   old-film lists (people.py 10, hair3d.py 1) plus acting.FILMS_BEFORE_SET, and new-film flags that default OFF
   (people.new_film_flags), so anyone not loaded through people.load falls back to old drawing. Dumbsday: bald crowns
   on nods for Reed, Steve and Thor (people.py, BEFORE_TIP3D comment); the new hair needed Sam to ask. Every posted
   film named is redrawn from its saved copy (proved: freeze.py recut vetoed drew from its saved copy). Kittest
   old_sides_only_for_finished_films is red today, waived to 25 Dec. Fix: delete the lists and the flag-off branches;
   extend that kittest to every list, never waived; move the "kit redraws Milburn as posted" test to freeze recut;
   re-baseline kit tests that load old films live ('huang', 'open-wounds', 'facetool' have no saved copy: test casts).
3. **House decisions as defaults, not things to remember.** The template still turns a title card on
   (satire_template.py:71) though "no title" has been the rule since 15 Oct; 9 films switched it off by hand and
   Dumbsday got one. finish.py adds the sign-off unless told not to, and the rulebook (film-quality-rules.md ~161)
   still says every video ends with it. Fix: template TITLE = (); finish.py no sign-off unless asked; rulebook line
   corrected; kittests finish_delivers_at_one_point_one and follow_line_on_signoff updated.
4. **Listening carried out by the kit from the word timings.** Sam picked "glances at whoever speaks" (Q4, 18 Dec), yet
   heads turned in perfect sync and Yelena didn't look at who spoke. Both fixes went into Dumbsday's own files only
   (312fbdc64, b22d305b8). Fix: the kit turns each listener to the speaker on the word timings, each with their own
   delay and a small sway, carrying out the crowd-variety pick Sam makes (rule 94); a film's own keys still win;
   unison.py (crowds only today) also checks named groups.
5. **Every person in a new film gets a build.** Heroes had only height and sex until Sam saw the coaster (19 Dec); a
   missing build word silently gives the default shape (bodyshape.py:118). castsheet.build_faults exists but no gate
   calls it (rule-history says the end check does: stale). Fix: the cast step's readiness card (ready.card, the film
   being made only, so no exemption list) lists any person with no build word.

## Not suggested (not certain)
- is_note's keyword list passes about 1-4 of ~30 Dumbsday notes; "every message needs a row" would add 20-50 stops per
  notes chat. Needs its own design once 1 is in.
- Likeness gate: it passed 8 of 9 heads Sam failed 7 of; no measure that agrees with Sam is proven to exist yet.
- Framing size: "too distant" came back three times, but Sam said N to the size tool on 18 Dec (vetoed-lessons-job 7).
- The animatic-5 batch (~20 notes) is missing from the saved message log; cause not found.

## Where things stand (the ONE handover)
- **Sam, 20 Dec: "Y to all. Once verified fixed and functional, run this exercise again."**
- **Next, chat 1 (Opus, high; tool job, ledger name dumbsday-lessons):** build and verify, in order: 1 (turns() reads
  Sam's typed messages, drops seeds; kittest on a record shaped like session 8421f59b's: origin "human", promptSource
  "sdk"); 3 (template TITLE = (); finish.py no sign-off unless asked, flag kept as --signoff; rulebook ~161 corrected;
  the two kittests updated); 5 (ready.card lists a new film's person with no build word; rule-history's stale lines
  corrected); 4 (listening from word timings carrying out the rule-94 pick; film keys win; unison.py on named groups).
  Each: a kittest that fails the old way and passes the new; proof on Dumbsday's own data (its notes now counted, a
  listener's head on a Dumbsday frame). Then chat 2: point 2 (one kit route: lists and flag-off branches out, kittest
  old_sides_only_for_finished_films over every list and unwaivable, Milburn test moved to freeze recut, re-baselines
  named; freeze.py check on the posted films). Then chat 3: run this exercise again (Sam's question of 20 Dec in
  notes/ledger/sam/ksvpgemc.md, independent rounds, only certain points) and send Sam the result.
- **Needs Sam:** nothing until chat 3's result (Lost/Added lines for anything a change takes away).
- **Read:** this file only; guides/job-packs.md "Tool job" if it exists.
