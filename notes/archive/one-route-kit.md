# One route to the current kit (tool job; Grand Theft Autism paused for it)

## Brief checklist (Sam's words, 20 Nov)
- [x] "there should be one route to the right kit, the best kit, the most updated kit" (measured; through the proposal route)
- [x] "you shouldn't be able to find all of the previous kits from previous films because they're done now" (Option 1, change 3)
- [x] "should the outdated things be completely isolated or deleted?" Answer sent: isolated, never deleted (recuts need them)
- [x] "should this be the case throughout the project?" Answer sent: yes, every kind of kit (people, places, sound, checks)
- [x] Sam's pick (20 Nov): "1" (freeze old films, then one clean kit; each change still gets its own yes)
- [x] Sam (20 Nov 11:38, chat Vqz9UpsK): "Please inform me once the kit produces our best quality product (represented by the models in Milburn, aside from the 3/4 pose tools that have been produced since then) so I can continue with the film." Test: the kit redraws Milburn's people as the posted Milburn (people.py replicate milburn, from its bookmark), plus the 3/4 tools.
- [x] Sam (20 Nov 11:38): "I don't like those tiny chips in the shoulders that are throughout the jury picture." (Blessed jury; the live code differs from posted Blessed by up to 1.92%: drift-baseline.json.) Fix in the kit's shoulder join, checked on the reference cast.

## Estimate
Whole job about 12-14% of a week once, as tool work (judge's figure, unmeasured). This proposal chat: about 3%.

## Measured (proposal chat 1, 20 Nov; scripts in notes/proposals/one-route-kit/measure/)
52 of 117 kit files load an old film's file; the people and places kits reach 40 old films' files; Grand Theft
Autism's cast loads 12 at start and 15 basic drawing steps (arm, person, head, body, leg, hair, mouth) are run by old
films' code; 67 of 108 catalogue entries are one film's file; all 41 finished films' code still loads. The reverse harm
too: Grand Theft Autism's kit additions made Milburn's frame stop matching (kittest focus_front_heads).

## Learn step results (chat 2, 20 Nov, Sonnet)
Full history fetched (3,448 saves; it was shallow). For each posted video, its save = the last save that changed that video file; one frame re-drawn from that save in a separate copy at 40% of the film, compared with the posted video (sheet: notes/sheets/one-route-kit-recut-check.png).
- 32 films compared. 27 draw the same picture (differences only captions, mouth shape, small timing).
- 5 differ, all look like time-mapping or a later edit, not broken code: halo-no-no (different shot at that time), remakes (different shot), protest-tiers (same scene, crowd placed differently), poker-mon (same scene, different pose), press-secretary (same picture; the re-draw carries a time label). Not proven; one frame each only.
- Could not re-draw: bayeux and strictly-crabs (their working data folders are not saved to GitHub: gitignored, so a save alone cannot recut them); king-in-the-north (only storyboard stills, no timed frame); channel-trailer, bingo-bingo, yuletide test, dam/flying-whales/prepper variants and story-size copies (no single-frame tool found; not tried).
- Finding for Change 1: bookmark alone is not enough for bayeux and strictly-crabs; their data folders need saving first. Also several videos' last save is a re-title (9707503c, 26 Sep, five early films): the save is a proxy.
- 15 swapped steps (notes/sheets/one-route-kit-15-swapped-steps.png): 4 meet the rules (turned head, limbs arm, limbs legs, circle hands); 11 are one film's patch or drawing (Ad-Vanced Notice arm/torso, MidTerminal wings, Patriots 3 boots, Patriots 4 back hair, Mossad's six face/body steps).
- Cost: about 1.5%, as estimated. Changed nothing in the kit or any film.

## Change 1 results (chat 3, 20 Nov, Sonnet)
- Built source/freeze.py + source/data/freeze/films.json: `tag` (bookmarks `film/NAME`, 39 films + extra bookmarks for variant videos, 61 in all), `recut NAME` (draws from the saved copy in a separate folder), `check` (redraw vs posted video), `count` (baseline in count-baseline.json: old-film files loaded 12, steps swapped 15, kit files loading a film file 52, old films reached 40; may never rise). Count and bookmark check run in handover.py start and end; kittest finished_films_keep_their_bookmark.
- Registry: 39 films with a posted video in animations/ (the "41" was a loose count). Not in it: Shocking Behaviour (video never on GitHub, Sam 18 Oct); Grand Theft Autism (not finished).
- Five early films (Dam, The Salt, Andrew, Sam, Listening & Learning): bookmark is on the true source save (the last save that changed the raw video, 24-26 Sep), not the re-title 9707503c.
- Bayeux and Strictly Crabs: their data folders exist nowhere (gitignored, lost with old containers), so nothing to save. Both rebuild exactly from files in the repo; the rebuild steps ("regen", "fixups" for tool paths) are in films.json and run on each recut (Bayeux about 2.5 min, Strictly Crabs about 3 min). Both now redraw and match.
- Result: 38 of 39 redraw from their saved copy and match the posted video (sheets notes/sheets/one-route-kit-freeze-check-1/2.jpg). Exception named: channel-trailer (a cut of other finals plus clips redrawn from other films' copies; draws no picture of its own).
- The 5 that differed in the Learn check (Halo No No, Remakes, Protest Tiers, Poker-Mon, Press Secretary), at 4 times each (sheet one-route-kit-freeze-five-films.jpg): all match. The earlier "differences" were the posted video being sped up (Halo ~1.3x, Remakes 1.1x) plus captions; Poker-Mon pose differences were one frame, same pose in the other three.
- Blessed test: now draws the film's picture from its saved copy and reports how far the live code is from the posted film. FINDING: live Blessed differs from the posted film by up to 1.92% of pixels (jacket shoulder shading, since the moves-kit saves of 14 Nov). Not loosened; the number may not rise (drift-baseline.json). The places test is untouched (it already failed before: milburn.py uses the kit).
- Not done: places replicate still reads live film code. Next time Change 2 touches it.

## Change 2 results, part 1: the people steps (chat 4, 20 Nov, Opus high)
- Three new kit files hold every step a person is drawn with, each step in one place: `ink.py` (line and shading
  helpers, from An Honest Chat's ed.py), `body.py` (camera, pen, body and outfits, arm poses, the plain test head, head
  tilt, the head/torso/hair-behind hooks HEADS, TORSOS, HAIR_BEHIND; house limbs and circle hands installed once), and
  `faces.py` (the measured face layout from The Patriots 4's cast, the eye and clip from The Traitors', ears, tufts and
  the house mouths from Ad-Vanced Notice's, vance_mouth renamed house_mouth). views.py now owns the arm with short
  sleeves (from MidTerminal) and one list of turned-head kits (TURNED_HEADS) instead of four files rewrapping head_view.
- Dropped (old films' own, stay at their bookmarks): Hope Again's armour, swords, crowns, hall; Mossad's apron, coat,
  tee and extra brows/mouths/hair; Patriots 3 boots, gaiters, cargo, patches; Prepper's rolled/torn sleeves; Vance's
  own torso and arm; MidTerminal's Satan wings and Epstein head; Romesh/Bash/Claudia measures.
- Proof: the people kit redraws every person in five people files (Grand Theft Autism 9, Milburn 7, Blessed 27,
  facetool 2, Protest Tiers 11) at five turns: PIXEL-IDENTICAL to before (hash per film). GTA's cast sheet and opener
  frames (2.0 s, 6.0 s): identical. Script: notes/proposals/one-route-kit/measure/refcast.py.
- Count: GTA cast loads 0 old-film files (from 12), 0 steps swapped (from 15), also 0 after the cast is set up;
  kit files loading a film file 20 (from 52: every kit file now uses body.py, not burnham.py); old films reached 40
  (people.py's Blessed replicate, places, tools).
- Kit tests (full run vs an untouched copy): the same 7 fail as before (round_page, people_from_a_description,
  places/moves (milburn's Y), outfit_every_view (passes alone), focus_front_heads, watcher). 2 NEW, named:
  lopsided_invented_only and turned_heads_for_anyone test Ad-Vanced Notice's own man, Vance and driver through the live
  kit; their heads were that film's hooks, which the kit no longer carries. Next chat moves both onto the reference
  cast (an invented person drawn uneven; a turned head from a front design), or onto the film's frozen copy.
- Also changed: milburn.py and protest_tiers_cast.py (finished, frozen) one line each (V = PPt.V), so kit tests that
  draw them live still run; mouths.install and satire_style.install_circle_hands do nothing on body (built in).
- Not done yet (next chat): the other 20 kit loads (kittests 19 films, places/blessed_sets, people.py replicate,
  ai_tells_lab, checks, signoff/voices/satire_template (mossad_audio, burnham_film), subtitles, reel...), the 2 tests
  above, the catalogue rows for body/ink/faces, old films reached,
  the reference-cast kit test (man, woman, short sleeves, jacket; hand, seam, body checks; people file
  story/kit-reference-people.txt), the load-map check, the before/after sheet of the steps (pictures are identical, so
  a table of moved/dropped steps with one reference row), Sam's Milburn-look test and the jury shoulder chips.

## Chat 5 results (20 Nov, Opus high): the shoulder chips and the Milburn-look check
- Chips, cause: the body's front (and back) outline sloped to a corner at (0.8 sw, 12); the arm's round top (joint at
  sw - 14, 60, half width 34.5) sat lower, so the outline stepped down, then bumped up over the arm. And limbs._fillet
  copied its box's edge rows outward, which at a shoulder near the box top made a false notch and painted the line out.
- Fix: body.front_outline (front and back: the slope just touches the arm's top, rounds on the arm's own outline,
  ink_units keeps the two lines from fighting); _fillet gets the real body mask past its box (pad). Turned views
  (45/90/135 degrees) unchanged, except a gap at the arm two 3/4 Milburn people had, now mended (turns5.py).
- Sent Sam: the jury before/after (same code bar the fix). Milburn-look check (measure/milburn_look.py, 12 moments,
  bookmark vs today's kit): 0.00-0.09% of pixels differ, all at the shoulders (the fix). Sent with a picture.
- Found, fixed: since chat 4 the live blessed.py drew all its own people (jurors, Brand, judge...) as the plain test
  head: the engine reads body.HEADS, the film hangs its heads on MidTerminal's TC.HEADS. One line in blessed.py hands
  them over. Found, NAMED (not fixed): live Blessed faces now draw with heavier lines than posted (drift from chat 4;
  the bookmark draws the posted look). Other finished films that hang heads on TC.HEADS likely lost theirs the same
  way: Change 2 part 2's drift check covers them.
- Found, NAMED: refcast.py (chat 4's "pixel-identical at five turns") passed radians to views.person, which takes
  degrees: all five turns were the front. Its proof covers front views only; turns5.py uses degrees.
- Handover check (end, chat 5), named: blessed.py was touched (one line, the HEADS hand-over), so its old quick checks
  show (no brief-checklist section, 14 exceptions without reasons, no SHOT_MARKS): the finished film's own, unchanged.
  Branches freeze/halo-no-no, freeze/milburn, freeze/milburn+milburn-story, freeze/protest-tiers, freeze/blessed are
  the finished films' bookmarks (freeze.py, chat 3): kept off the main line on purpose, never merged.
- Watcher UNLISTED (start check): freeze.py, freeze_faults, record_faults, tag_faults have no promise: Change 2 part 2.

## Chat 6 results (3 Dec, Opus high): measured; story posts drawn from the saved copy
- Measured: 43 films bookmarked. Kit files loading a film file 8 (acting, ai_tells_lab, catalogue, checks, kittests,
  people, places, reel). Old films reached 35: ALL through Blessed (places.py loads blessed/blessed_sets, people.py
  blessed/_cast/_jury/_walliams for the Blessed comparison); cut those two and reach is 0. The rise 34 -> 35 is
  whale.py, through blessed -> blessed_checks -> audit -> ... -> kittests (a tool chain, not drawing): gone with the
  same cut. 47 kit tests draw 12 finished films live (patriots5 x20, patriots3 x6, remakes, AdVN, milburn, blessed...).
- OVERLAP: Tool audit chat 4 (session ...R27CjX8BsXaoXmPmrC, running at 22:27) is doing exactly that cut (the
  Blessed bench, the switches' old sides) and next the kit tests' old subjects and the catalogue tiles. So this job
  does NOT do them (no double work, no clash); its "next" list is theirs. Branch claude/tool-audit-chat4: theirs, live.
- Found, not covered by anyone: story posts (rule 96: huwbris, patriots5, gta_delight) draw the finished film from
  TODAY's code. Huwbris frame 1.5 s: live vs its saved copy differs 0.005% (faces); with the Hook Text card 1.35%
  (the card changed 2 Dec, Sam: always diagonal).
- Built: `freeze.py run NAME SCRIPT ARGS` (the film's saved copy + only files ADDED since + LAYERS = today's
  hook_text.py; media outputs get OUT.frozen.json); `finish.py` refuses a story post of a finished film without that
  stamp (Override skips); kittest story_post_drawn_in_saved_copy. Proof: Huwbris story frame through `run` = live
  except the film's own 0.005% drift. Also: an animatic in animations/ is not a finished film (bookmark check skips
  "-animatic"), so the dwpd-animatic flag is gone.
- The re-check of the last 5 films from their saved copies after each change can stop: a saved copy cannot change
  (it is a fixed save); only the computer's picture tools could move it. Run it only when those change.
- Kit tests (--changed, 12): 11 pass; finished_films_keep_their_bookmark fails only on the 34 -> 35 reach (named
  above; clears with the tool audit's Blessed cut). FREEZE end-check line (reach 34 -> 35): the same, named here.
- Branches (named, not merged; none hold this job's work): claude/tool-audit-chat4 (tool audit, live),
  claude/right-first-time-step0 (the Right first time chat's, live), claude/gifted-cray-7gnb65 (DWP'd's page work),
  and only logs or settings: claude/wizardly-fermi-27yl91 claude/optimistic-hopper-u0w6tg claude/r16-floor-all
  claude/r16-floor-deny claude/trusting-babbage-a1n892 claude/festive-archimedes-c2uemp claude/lucid-archimedes-z91suc
  claude/jolly-ramanujan-2lcl2o claude/upbeat-dirac-w16tn9 (named by the tool audit chat 3 too).
- Next for this job (one chat, about 2% of a week, after Huang's cast; Sam may say no): a small fix to a finished
  film (rule 47 splice) drawn in the saved copy with only the film's fixed file from today; film_engine refuses a live
  render of a finished film. Spent so far: see the cost line.

## Where things stand (3 Dec, one-route-kit chat 6 ends, Opus high)
- Rules that bite next: the proposal route (one change per yes), 47, 96, 24 (cost watch).
- Done: measured what is left; story posts of finished films are drawn in the film's saved copy (freeze.py run) and
  finish.py refuses one that is not; animatics no longer flagged as unbookmarked films.
- Next: Jensen Huang, chat 6 (Opus high, notes/archive/huang.md: cast v6 with hair version 2, Sam's pick). After the Huang
  cast: one-route-kit chat 7 (Opus high), small fixes to a finished film drawn in its saved copy (see Chat 6 results).
- Needs Sam: nothing (told: the fix-route chat comes after the Huang cast unless he says no).
- Read (chat 7): this file's "Chat 6 results"; source/freeze.py cmd_run, copy_faults; film_engine.render --nostamp.
- Open rule requests: none found.
- For Claude: the Blessed cut, kit tests' old subjects and catalogue tiles belong to the tool audit job (chat 4 on it;
  told by message, with the re-check point). Huang chat 6 opened (session ...R23AtcrxNmPKc489LS).
- COST end-check: get_session gives no usage figure for this chat (no external_metadata.usage), so no app cost could
  be recorded; named.

## Where things stood (20 Nov, one-route-kit chat 5, Opus high)
- Rules that bite next: the proposal route (one change per yes), 24 (cost watch), 30.
- Done: shoulder chips fixed in the kit (body.py, limbs.py) and shown on the jury; Milburn-look check: today's kit
  draws Milburn as posted (only the shoulders differ). Both pictures sent to Sam.
- Next: Grand Theft Autism's characters (Sam's "hurry": the film first), Opus high, notes/grand-theft-autism.md.
  After the film: Change 2 part 2 (20 kit loads, 2 named tests, reference-cast test, load-map check, live-film drift
  incl. Blessed's heavier face lines and other TC.HEADS films, refcast in degrees, 4 watcher promises).
- Needs Sam: nothing. Open: Y/N bookmark Shocking Behaviour (answered 'later').
- Read (for part 2): this file; notes/proposals/one-route-kit.md "Final version" Change 2; guides/job-packs.md Build.
- Open rule requests: none found.
- For Claude: body.front_outline/ink_units/ARM_TOP; limbs._fillet(body_big, pb); measure/milburn_look.py, turns5.py.
  Chat 4's late end-check items (69 QUICK CHECKs of milburn.py, protest_tiers_cast.py, satire_template.py: those
  films' own old faults) stay named as chat 4 wrote them; branches.py scan should skip freeze/* (part 2).

Cost line (recorded every handover; shown to Sam only on a problem): film so far 8.14% of a week (2026-12-03)
