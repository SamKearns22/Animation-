# Draft: Dumbsday lessons, second run (20 Dec)

Repo: /home/user/Animation- (main line checked out). Sam's question (word for word): "Based on our production of
Domesday, please suggest the most effective and powerful improvements to our tools and processes in order to increase
the quality, speed, and cost effectiveness of our productions. ... the best way to improve is to produce more
intelligent tools that make less mistakes. ... run them through several rounds of independent scrutiny so that you
can answer the question, am I confident about what I'm suggesting, with 100% accuracy. Anything less than that is not
worth suggesting."

Already built from the first run (do not re-suggest): handover reads Sam's typed notes; one kit route (no old drawing
for new films); no title / no sign-off by default; listeners turn to the speaker; every cast member needs a build.
Also already done since: swear gate (swearcheck.py in finish.py), render PROGRESS lines (film_engine.py:495).

Evidence: Sam's Dumbsday messages are in notes/ledger/sam/ (bcnrjaky, gcpcyqyj, sy93jwrx, ze3u2nn5, tzzvolk4,
v2jgrhjt, hd6suy73, etpjtnyg, vttqm6rt, wymkusux, qcne4fzt, bti7wru6, 98sm2szb). Film notes: notes/dumbsday.md,
notes/archive/dumbsday-handovers.md. Probe scripts and logs: notes/learn/dumbsday-lessons/run2/
(hookprobe.py + hook.log, probeold.py + pp-old.log, cutprobe.py + cutprobe.log, probeprobe.py + pp-now.log, probeold.py).

## Point 1. The Hook Text check passed Dumbsday's Hook Text over the heroes because the template's empty list switched it off
- Sam, 20 Dec 16:19 (98sm2szb): "Move hook text up ... currently it is pasted on the characters which should not be
  allowed according to our rules."
- Rule 105 (Sam, 17 Dec): no film should have to switch a check on or list what it contains. Since 18 Dec,
  hookcheck.faults reads every face, held thing and words from the drawing when a film has NO KEEP_CLEAR
  (source/hookcheck.py:90, `keep = getattr(film, 'KEEP_CLEAR', None)`; `if keep is None:` read from the drawing).
- But the satire template ships `KEEP_CLEAR = []` (source/satire_template.py:115), and Dumbsday kept it
  (source/dumbsday.py:176). An empty list is not None, so the check looked at nothing and finish.py printed "Hook Text
  check: clear of everything listed".
- Proof (hookprobe.py, run today on Dumbsday with its first HOOK, until 3.9, default place): with `KEEP_CLEAR = []`:
  "clear of everything listed"; with the line removed: 7 faults, the Hook Text covers Gambit, Nightcrawler, Sam Wilson,
  Shang-Chi, Steve, Thor and Yelena's heads at 0.00 s. 553 s and 543 s on two runs.
- Same check, second gap: finish.py ~line 274: `faults = hookcheck.faults(film) if (hook, extra) == (ftext, fflags)
  else []`, then `if not faults: print('Hook Text check: clear of everything listed')`: a Hook Text typed on the
  command line (Sam often gives it late) is never checked, yet the line says "clear".
- Fix (corrected after rounds 1 and 2): hookcheck checks the faces, held things and words read from the drawing
  WHENEVER the film draws (has a picture), and a film's KEEP_CLEAR only ADDS boxes. A film with no picture (the kit
  tests' fake films: kittests.py:250 kt_film, kittests_faces.py:363 hook_text_planned) keeps today's behaviour
  exactly. Delete the template's `KEEP_CLEAR = []`. ready.py (~118-124) reads the drawing on the same rule (whenever
  the film has a picture, list or not), so the card and finish agree. finish.py gives hookcheck and
  cover.readable_faults the Hook Text it actually puts on (typed or HOOK). When the drawing gives nothing (no face in
  the Hook Text's time, or a frame fails to draw), the film's own list is still checked and the COULD NOT TEST line is
  added to its result, never put in its place (today hookcheck.py:94 returns before looking at the list).
- Reach: every film with a picture and a Hook Text is now checked against faces too, not only the 7 with an empty
  list (dumbsday, dwpd, patriots3, poker_mon, prepper, midterminal, remakes) but also those with their own list
  (14, e.g. milburn, coplifting, blessed). All are finished: nothing is redrawn; only a re-finish of one would see
  new advice lines (checks only advise, rule 93).
- Cost: the drawing read is ~18 frames over the Hook Text's seconds (543-553 s on Dumbsday's 10-person line-up). It
  is kept, keyed by film_engine._code_print (the .py files in source/; like the render's kept frames, it does not see
  source/data or source/models) plus the Hook Text and its place, so pre-flight, the ready card and finish share one
  read until the drawing code or the Hook Text changes. "Prevented" means: the fault is printed and must go on the
  Checks line before Sam sees it.
- Kittest hook_text_reads_the_drawing (seconds, not minutes): a small test film with a picture that draws one kit
  person, KEEP_CLEAR = [] and a Hook Text over the head: named (the old way: "clear"); the same with a typed Hook
  Text; a fake film with no picture unchanged. The Dumbsday proof (hook.log) is kept as the record, not re-run.

## Point 2. A check that paints on the picture shows only in renders: guard it once for every check
- Sam's note on Thor's cape came twice (18 Dec 23:13 "Thor's cape seems to be on his front"; 19 Dec 11:50 "still on
  the front"; 19 Dec 14:03 "Did you fix Thor's cape?").
- Cause found then (notes/archive/dumbsday-handovers.md line 34): the hand check (handcheck) redraws each person to
  test the hands; the cape's "draw behind first" step painted onto the real picture, so in every animatic (checks on)
  the cape went over Thor's front; stills (checks off) never showed it. Fixed inside handcheck only
  (source/handcheck.py ~631: `keep = img.copy()` ... `img.paste(keep, (0, 0))`). No kit test guards this; the render
  installs four probes (kitchecks, posecheck, handcheck, waivers) plus turnhead (source/preflight.py:93-110) and any future one
  could do the same.
- Proof (today, Dumbsday, line-up frames 2.0 s and 47.5 s, Thor with cape): drawn plain vs through the render's probes
  (preflight.install_probes + preflight.probe): 0.00% of pixels differ (pp-now.log). The old way (handcheck's
  paste-back taken out, probeold.py): 1.33% and 1.21% differ. ~3 minutes a run.
- Correction after round 1: turnhead.install (preflight.py:108; turnhead.py:1208) is NOT a probe: it is a drawing step
  (turned heads drawn from a person's own turned head) that only the render installs. So the plain draw must have it
  too, or the test would flag films whose people are registered without it (blessed_cast.py:546, 636: finished).
  Also the render's per-frame cover.begin('read') and the body check (humancheck, BODYCHECK=1, film_engine.py:276-283)
  are outside install_probes.
- Fix: kittest `checks_never_change_the_picture`: frames with people from the film in production drawn twice, both
  with turnhead installed, once plain and once exactly as the render draws a frame (install_probes + probe, inside
  cover.begin('read'), with the body check on, compared after the body check's frame end, as the render saves); the plain draw comes
  first in the same process (the installs are permanent); pixel-identical (round 2 measured 0 pixels differing at any
  level at 2.0 s); the film in production, or with none, the newest film; a finished film's saved copy in its own process.
  Red proof: handcheck's paste-back taken out (pp-old.log). Runs when any probe file changes (--touching).
  The 9% in the handover was the then chat's measure on its own frame; this run's figures are in pp-old.log.

## Not suggested (not certain)
- Cut continuity (Sam, 19 Dec: "no continuity between Cap America's dialogue pose and his pose in the previous scene";
  the same kind of note as Patriots 5 note 45): source/cutmatch.py compares each person's pose across every cut but
  only patriots5.py calls it. On today's Dumbsday, cut L -> samw (52.42 s) it names 9 people (cutmatch.log), including
  Sam Wilson after his fix and heroes Sam passed: its tolerances are unproven against Sam's eye.
- Thor's beard (4 notes, 19-20 Dec): each fix was tuned by eye at the angle Sam named (commits 731c70915, 3278dc231,
  c46ca9ede); a bare-skin measure across all angles would hold it, but no such measure is proven yet.
- The opening shot's slide: the cause was the film's own ground code (laid from the moving camera), fixed there;
  no kit-wide way to catch it is proven.
- The freeze count says the kit "reaches" 29 finished films: through a chain of imports (places -> cover -> placed ->
  sets -> audit -> report -> ledger -> handover ...); likely the measure, not drawing; not proven.
