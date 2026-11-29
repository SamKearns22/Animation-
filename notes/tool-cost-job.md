# Tool cost job (tool job, shared, every film; Sam's Y 29 Nov)

## Where things stand (chat 2, 29 Nov)
- **Locked by Sam:** no film content, shot, camera or beat changes; every check is kept.
- **Done (chat 2):** measured two Opus fixing chats of The Patriot 5 (below); built `source/look.py` (draw, check,
  small labelled picture in one step) and `source/fn.py` (one function's code by name); fixing chats told to use
  them (guides/fix-pack.md steps 2 and 6). Kit tests look_one_step, fn_one_def (pass); related tests pass
  (could_not_test_cover, cover_angled_order, painter_orders_by_lens, checks_follow_the_drawing, fix_pack_named).
  Merged claude/cool-mccarthy-iu3mp2 (logs only).
- **Next:** the next film's fixing chats compare their cost with notes/ledger/app-costs.tsv (The Patriot 5's Opus
  fixing chats: $3.70-11.29, typical $7-9) and count their look.py / fn.py uses against hand stills and greps.
- **Read:** guides/fix-pack.md (steps 2 and 6 name the new tools); this file only for the figures.
- **Open rule requests:** none.
- **Branches named, not merged** (not this job's; old logs or other jobs' work): claude/patriots5-chat27,
  claude/r16-floor-all, claude/r16-floor-deny (R16 job), claude/trusting-babbage-a1n892, claude/festive-archimedes-c2uemp,
  claude/lucid-archimedes-z91suc, claude/jolly-ramanujan-2lcl2o, claude/upbeat-dirac-w16tn9, claude/gta-v5-sound-draft,
  claude/gta-chat46-build, claude/dreamy-fermi-vkhutz.
- **Cost:** the app gave no cost figure for this chat (get_session has no usage yet); not recorded, not guessed.

## Not done, said plainly
the tools' own printouts were already short (see below), so "print only faults" had
  little left to win; folding handover end's repeated lines saves ~nothing (printed at the end, hardly re-read) and
  would change an existing test, so it was dropped.

## What was measured (list_events of the whole chat, saved to files, never read into the chat)
Chats: 01GznaARQ5LLeWY4QPH8R2zi (chat 17, fixing pre-flight faults, app cost $8.85) and 01GznaASuXAESM1EYFNuR3Ar
(fixing notes, $6.90). Prices: costwatch (Opus: re-read 0.18 $/M, write 8 $/M).

| | chat 17 | the other |
|---|---|---|
| steps (calls to the model) | 159 | 124 |
| average chat size re-read each step | 191k tokens | 200k tokens |
| re-reading cost | $5.48 | $4.46 |
| tool calls | 163 | 120 |
| everything tools printed | 145k chars (~$0.83 all-in) | 153k chars (~$0.70) |
| of which hand code reading (grep + sed) | 60 calls, 93k chars (64%) | 36 calls, 73k chars (48%) |
| pictures opened | 12, ~5.4k tokens (largest 1800x640) | 13, ~20k tokens (1320x1210 x4, 2000x1398, 1080x1920) |

Main finding: **steps, not printouts, are the cost.** Each step re-reads the whole chat (~$0.035 a step at 190k);
the tools' printouts add only ~$0.7-0.8 a chat. So the fixes cut steps first and printed text second.

Worst five, ranked:
1. Looking at a frame: `FILM.py stills` (1 step), a hand-written PIL crop (1 step), open the picture (1 step), often
   a hand-written probe of the cover check too (1 step, 0.3-1k chars). 12 looks in chat 17.
2. Finding then reading code by hand: grep for the def's line, then sed a range 60-100 lines wider than the def
   (chat 17: `sed -n 400,500p source/cover.py`, 4.6k chars). The single biggest printout in both chats.
3. Big pictures: whole sheets opened at 1320x1210 and 2000x1398 (2-3.7k tokens each, re-read every later step).
4. The start summary (`handover.py start`): 5.6-11.9k chars, printed twice in the second chat. Left as is: each part
   is something Sam asked to be told; ~$0.05-0.1 a chat.
5. End-of-chat check lines (5 "finder missed" lines alike): ~1k chars at the very end, so ~nothing to save. Left.
The start-up reading (17-44% of a fixing chat, ledger) is the R16 job's, already under way, not this one's.

## What changed, before and after
| | before | after |
|---|---|---|
| a look at a frame (draw, check, picture) | 3-4 steps; ~700 chars of hand-written code + output; picture as made | 2 steps (`look.py`, open the picture); ~300-700 chars printed |
| its picture | stills at 1080x1920 cropped by hand; sheets up to 2000x1398 (~3.7k tokens) | frame at phone size 360x640 + each meeting point at full size: one time with one fault 844x658 (~740 tokens); two times, three faults 1057x1320 (~1.9k) |
| one function's code | 2 steps (grep, sed); sed ranges ~2-5k chars | 1 step (`fn.py MODULE.NAME`); the def only (cover._excused: 10 lines) |
| checks | the same cover check, run by hand | the same `cover.faults` call, unchanged; a drawing that stops is a FAULT; no depth is COULD NOT TEST |

Proof it sees what the pre-flight saw: on The Patriot 5 as it was before chat 17 (commit 2eae1d8e), `look.py
patriots5 20 11` printed the same six pass-throughs the pre-flight log names (arm over Tommo's head, cell, window;
body and arm over the wall, the drainpipe), in 35 s, the close-up on the hand where it crosses the window.

## Estimated saving per Opus fixing chat (to be checked on the next film)
- look.py: ~10 looks x 1.5 steps saved + ~5 probes = ~20 steps x ~$0.04 = **~$0.80**
- smaller pictures: ~10k fewer picture tokens written and re-read = **~$0.20**
- fn.py: ~10 grep-then-sed pairs become one step, and ~40% less code text = **~$0.45**
- **Total ~$1.45 of a typical $7-9 fixing chat (about 15-20%)**, if chats use the tools; quality unchanged (same checks,
  full size kept wherever two things meet).

## Sam's answers (29 Nov, chat 2)
- Measure the add-ons' share of the start-up reading: dropped. This chat started at 54k tokens against ~100k for the
  morning's fixing chats (the R16 job's add-on block, very likely); the next film's chats confirm it.
- "Chats hand over before a long wait instead of staying open": Sam said N. Do not ask again.
