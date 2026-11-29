# Instruction clean-up (Sam's Y, 29 Nov: cut what every chat reads, for cost)

Kind: tool job. Parent: chat session_01GznaAT8iQsLBfrwhEzbCf5 (Sam: "Do 1."). This is chat 2.

## Brief checklist
| # | Asked | done? |
|---|---|---|
| 1 | One-page CLAUDE.md: Statements One and Two, Fix the drawing, Seeing like Sam (short), plain words, message essentials, pointers | yes (draft, 1,136 words, was 3,274) |
| 2 | Every other CLAUDE.md sentence moved word for word to the rulebook (Working with Sam, by stage) or the packs; duplicates deleted | yes (sentence check: none lost) |
| 3 | Each rule cut to one or two lines; history, dates, full checks and the two history tables to guides/rule-history.md | yes (all 76 rule numbers kept, check types unchanged) |
| 4 | Light trim of the job packs | yes (the find-code line once, not three times; "moved from" labels to the history) |
| 5 | No rule or test removed; readers pointed at the new places (sentences.py FILES and dates table, ruleproofs anchors, watcher switches) | yes |
| 6 | Draft on its own branch, sent to Sam with word counts; main line only after his Y | branch claude/instructions-cleanup-ch2; Sam: Y (29 Nov); chat 3 makes it live |

Locked by Sam: no film content changes; every rule and test is kept.

## Where things stand
- Rules that bite next: 86 (nothing goes live before Sam's Y), 30, 19.
- Done: the one-page draft, the short rulebook, guides/rule-history.md, the readers updated; kit tests and handover check run (results in the chat 2 reply).
- Next (Sonnet): on Sam's Y, merge claude/instructions-cleanup-ch2 into the main line and push; on N, his changes first (Opus, medium).
- Needs Sam: nothing (Sam: Y, 29 Nov, to make it live).
- Read: this file only.
- Open rule requests: none.
- For Claude: source/sentences.py FILES and tag_rows; source/ruleproofs.py moved_part, claude_anchors; source/watcher.py SWITCHES.


## Branches named (chat 2)
- Merged: claude/cool-mccarthy-iu3mp2 (the plain-words log only).
- claude/vigilant-mendel-jstxim: real work (a new check that repeated "still waiting" messages are a fault, waitcheck.py and its kittest) and a CLAUDE.md edit; not merged here because it would clash with the draft; the chat that makes the draft live merges it first and moves its CLAUDE.md line into the new places word for word.
- Logs or settings only, left for their own jobs: claude/r16-floor-all, claude/r16-floor-deny, claude/trusting-babbage-a1n892, claude/festive-archimedes-c2uemp, claude/lucid-archimedes-z91suc, claude/jolly-ramanujan-2lcl2o, claude/upbeat-dirac-w16tn9, claude/gta-v5-sound-draft, claude/gta-chat46-build, claude/dreamy-fermi-vkhutz.

## Test results (chat 2)
- Sentence check, rule proofs, tool watcher: pass. Full kit tests: all pass except 6 drawing and movement tests (turned_heads_for_anyone, head_moves_not_comic, early_move_size, movers_never_meet_head_on, side_by_side_out_of_reach, window_seen_through) that fail the same way on the untouched main line: not caused by this change; left for their own fix job.
- RECORD line from the handover check: no pre-flight was run by this chat (the kit tests run pre-flight on test films); nothing to save.

Cost line (recorded every handover; shown to Sam only on a problem): film so far 1.18% of a week (2026-11-29)
