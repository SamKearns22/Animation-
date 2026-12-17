# Process job: four partly working tools (Sam's Y, 17 Dec; costed apart, stage "process")

From the tool health lines printed by `kitfilm.py begin vetoed` on 17 Dec. Fix each so the next health run says working;
re-run `python3 source/toolhealth.py` (or whatever kitfilm begin calls) to prove it.
1. The code finder: 0 of 1 of last week's notes led to the code that was fixed ("head turn at Tell us about it" was fixed in people_parts.py).
2. The kit list search: 2 new builds have no catalogue row (e.g. source/coplifting_work.py).
3. The body check on finished films: animations/acting-talking-strip.mp4 has no body check record (a practice clip? then mark it so).
4. The plan gate: one plan got past it without the answers ("Logged 13 Nov (Sam: log for now; not started)").
Tell Sam each in one plain line when done.

## DONE (17 Dec, process chat hxSapdkLP6guLgc4; tool health 16 of 16 working, 09:42)
- Root cause behind three of the four: a short copy. The health check's week-of-history fetch takes ~57 s and was
  stopped at 60 s, leaving a stale lock and a copy whose oldest commit "adds" every file. Fetch limit now 300 s.
1. Code finder: the replay paired the head-turn note (Sam's note 1, waiting on his answer) with the ear fix (note 2);
   an edit now pairs only with a note its save message shares a word with. Real gap also fixed: a "gone / missing /
   hidden" note now lifts the defs that draw the missing part and then what goes over it (people_parts._front_head
   for "the right ear is gone"), first by the film's own drawing path. Kittest finder_layering_and_pairing_17dec.
2. Kit list search: row added for coplifting_work.py (a background worker's chores, seen from behind); the short-copy
   edge commit no longer counts as new builds (catalogue.added_files). The end-of-chat catalogue stop was removed
   on 7 Dec (Sam: only the notes check stays), so only this health line catches a missing row: asked Sam.
3. Body check: the talking strip is a practice reference: renamed acting-talking-strip-practice.mp4; the acting
   library's makers now name every video "-practice". The 47 "new films" on a short copy were the edge commit (fixed).
4. Plan gate: the gate's start was read as the short copy's edge (8 or 10 Dec), so every old plan looked new; now
   a parentless commit is never the start and the history back to the real start (6 Dec) is fetched once.
- Known red marked (not this job): rule_proofs_gate (CLAUDE.md's 10 Dec rule has no rule_proofs entry).
- After merging (09:48): a second acting practice video (acting-startle-retimed.mp4, copied by hand) read as a film:
  humancheck.is_final now treats animations/acting-* as practice (kittest part 3). Health 15 of 16: the one left is
  story/vetoed-people.txt, the Vetoed plan chat's new cast file with no kit list row yet (its chat adds the row;
  this job may not touch Vetoed's files).
- Sam's Y (17 Dec, question 1): the end-of-chat stop for a film's new build with no kit list row is back (handover.py end, films only: tool jobs are not stopped).
