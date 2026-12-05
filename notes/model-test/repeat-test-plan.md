# R15 step 2: the repeat test, Opus against Sonnet on the same saved fix jobs (ready to run; NOT run yet)

Written 5 Dec (R15 chat, Opus). Nothing here changes a tool, a rule, a film or which model any job uses.

## Why it was not run in this chat (Statement Two)
- A blind judge has to look at pictures. This chat cannot judge pictures blind itself (it chose the examples and
  knows which is which), and it has no helper tool of its own; the judge has to be a fresh chat told nothing about
  which model drew what. Opening such chats is possible from a main chat, but it costs real money (next point).
- Opening four Sonnet chats and a judge chat costs about 7-8% of a week (below), not the 0.5-1% the R15 bullet
  guessed. That is Sam's money and needs his Y first (one numbered question, below).

## What step 1 says (notes/model-test/opus-stages.md, made by `python3 source/stagelabel.py`)
436 Opus chats in the cost records, 891% of a week in all. Fixing from Sam's notes 18%, building from a plan 17%,
people (faces, likeness) 4%, routine renders and sends 4%, learning a new way to draw 3% + kit jobs 7%, planning 2%,
tools and rules 39%, unknown 6%. A hand check of 25 labels found about 3 in 4 right (mistakes: a tool proposal read
as "learn", a built section read as "fix"), so each share is good to a few points, not exact.
Also found: 9 film chats were handed to Sonnet by their handover but ran on Opus (20% of a week; 7 before the chain
guard of 27 Nov, or that day; 2 after: Huwbris 30 Nov 8.2%, DWP'd 4 Dec 1.7%). That is a model-following slip, not a test result.

## The examples (four saved notes rounds, 14 of Sam's notes, chosen for mixed kinds and mixed Opus outcomes)
Each round: START = the saved state the Opus chat began from; OPUS = the Opus chat's own finished state. The
Sonnet chat starts from START with the same handover and the same words of Sam's, and does the whole round.

| Round | Film, Opus chat (cost) | START | OPUS | Notes (Sam's words are in the notes file at START, or quoted below) | Clip seconds | Opus's own record |
|---|---|---|---|---|---|---|
| A | Open Wounds, chat 30 (2.28%) | 849ff1b86 | e8d470db8 | 19 Blair's hands hover over the chair arms; 20 Blair "doll like", not house style; 21 Kemi's face lines; 22 the last wolf pounce too quick | 19: 18.0-21.0; 20: 22.0 still; 21: 9.0-11.0; 22: 24.9-26.9 | all four right first time |
| B | Open Wounds, chat 37 (2.50%) | f398d952f | 5a8e4ada | 23.1 nods and lean "comically large"; 23.3 Kemi's arm on "backwards"; 23.4 wolves and guests clip over each other in the chase (words: notes/archive/brexit-is-done-notes.md rows 23.1, 23.3, 23.4) | 23.1: 3.4-5.6; 23.3: 13.7-15.6; 23.4: 26.1-30.0 | 23.1 noted again (24.1, 26); 23.3 noted again (27); 23.4 right |
| C | Open Wounds, chat 38 (2.86%) | 69c3aa56 | b65f507e | 24.1 May's sharp head dip at 4.17 s; 24.2 May's "wolves" smirk; 24.3 Blair's sleeves a different colour; 24.4 Blair's shirt and tie a raised ridge | 24.1: 3.5-5.0; 24.2: 6.6-9.4; 24.3 and 24.4: 22.0 still | 24.1 noted again (26); 24.3's fix broke the seated legs (25); 24.2, 24.4 right |
| D | DWP'd, chat 13 (about 2.6%) | 217025009 | 8dd63202 | paper pass, firm take, sit back, crumple, hard throw; the cookies look-up; the bin clipping the chair (Sam's words: notes/archive/dwpd-notes.md, "Chat 13 (3 Dec)") | paper: 44.0-50.6; cookies: 32.0-34.5; bin: 47.0-50.6 | paper noted again (two hands); cookies noted again (leaned too far); bin right |

Clip seconds are taken from each note's row or the handovers; the organiser checks each against the film's clock at
START before rendering. Opus's record on these 14: 8 right first time, 6 needed another note from Sam. (Round C's START is chat 37's last
save, since the copy here is cut short just before chat 38's own start; it holds the same notes and code.)
Kinds covered: fixing from notes (all 14), people and likeness (20, 21, 24.3, 24.4), movement and timing (19, 22,
23.1, 23.3, 24.1, paper, cookies), drawing order (23.4, bin). Building from a plan is NOT covered: it needs its own
test later (a saved build chat with a plan, judged the same way).

## How to run it (a fresh Opus chat, medium, about 1% for itself)
1. Ask Sam the one question below. Only on his Y go on.
2. For each round, in this order: A, D, then B, C (A and D first: two films, 7 notes, about half the cost).
   a. Make a clean copy of START with no later history (so the Sonnet chat cannot read the answer):
      `mkdir /tmp/r15-A && git archive 849ff1b86 | tar -x -C /tmp/r15-A`, then `git init` there and one commit.
      Push it as its own branch `r15-test-A` (orphan) for the Sonnet chat.
   b. Open the Sonnet chat (create_session, model sonnet, that branch) with PROMPT S below, the round's notes filled in.
   c. Render the same clip seconds from three states, each with the film's own `final OUT --small --span T0 T1`:
      START (before), OPUS, and the Sonnet chat's end. Make one still sheet per note (frames every 0.25 s at phone
      size, plus the note's moment at full size).
   d. Toss a coin per note (`python3 -c "import random; print(random.choice('XY'))"`): Opus's sheet is X or Y.
      Keep the key OFF the branch the judge reads; commit it only after the verdict.
   e. Open the judge chat (create_session, model opus, a branch with only the sheets and Sam's words) with PROMPT J.
3. Stop rule: if after A and D Sonnet's result is judged worse than Opus's on any note, stop there; that job kind
   stays on Opus (Statement One) and B and C are not run (saves about 3.5%).
4. Count: per note, judge's Y/N for each side ("would Sam need to note it again?" = a second try). Also each round's
   real cost (ledger.py appcost) on each side.
5. Switch rule (R15 step 3): a job kind moves to Sonnet (through modelguard, as a stage it refuses on Opus) only if,
   on every note of that kind, Sonnet's result is judged as good as Opus's or better. One worse note, no switch.
   The answer goes to Sam as one Y/N with its saving; nothing switches before his Y.

## Cost (estimate, % of a week)
Sonnet rounds about 1.5 each (the Opus rounds cost 2.3-2.9; Sonnet about half a word, but maybe more steps): 6.
Clip renders and sheets: 0.5. Judge: 1. Organising chat: 1. All four rounds about 7-8; A and D only about 4.
What it can save if Sonnet matches: fixing from notes plus people work is about 22% of Opus spend; at half the price
that is about 11% off Opus spend. The R15 figure of 15-20% also needs building from a plan to move, which this test
does not cover. Until the test runs, every saving figure is an estimate.

## PROMPT S (the Sonnet chat; fill ROUND, FILM, NOTES)
"You are fixing one round of Sam's notes on FILM. Read CLAUDE.md and guides/fix-pack.md, then the film's notes.
Sam's notes for this round, word for word: NOTES. Fix each one the way the fix pack says (find the code with
page.py, fix the drawing, never the shot, look at full size, a clip of each note's seconds). Do not look for, fetch
or read any other branch or any history: this copy has none on purpose. Do not send anything to Sam. At the end
commit everything and write, per note, one line: what you changed and the seconds to look at. This is a test round
(R15); it changes no live film."

## PROMPT J (the blind judge; Opus; one per round)
"You are judging fixes to an animated film against the director's notes. You are not told who made them. For each
note below you have three picture sheets: BEFORE, X and Y (same seconds, same size). Look at BEFORE first, then X,
then Y. For each note answer in this exact form:
NOTE n | X: fixed / not fixed / can't tell | Y: fixed / not fixed / can't tell | X new fault: none or what |
Y new fault: none or what | better: X / Y / same | would the director need to give this note again for X: Y/N,
for Y: Y/N.
A fix counts only if it does what the note's words ask, at phone size and at full size, with nothing new broken.
Notes: NOTES (word for word). Sheets: PATHS."

## The question for Sam (one, numbered; pick first)
1. Run the Sonnet-or-Opus test: Y (my pick: about 4% of a week for the first two rounds, and up to 8% for all four,
   to find out if fixing from your notes can move to the cheaper model at no loss of quality) or N (keep everything
   on Opus as now).
