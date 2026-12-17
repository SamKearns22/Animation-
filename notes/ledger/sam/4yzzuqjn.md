# Sam's messages, chat cse_01GznaAUqd4Kkf8X4YZZuQJN (handover.py log)

### 2026-12-17T10:13:25
Practice job for the film Vetoed, chat 2 (Opus, high). Read CLAUDE.md, then notes/learn/vetoed-props/handover.md (the whole thing) before anything else.

# Handover: Vetoed practice moves, chat 1 to chat 2 (17 Dec). READ THIS FIRST.

## Sam's verdict on chat 1's clips, his words
"It's abundantly clear that you haven't used any of the visualizing / glow tools that we've built and used, or whether
you've even used the mathematics that we agreed on from coplifting. I don't think any of those have been used in the
axe tool, in the axe shot, because what you've just provided is laughably inadequate. Every swing clips through his
entire body, his head, and the fact that you aren't noticing that you're providing that is a serious problem."

**The three clips (axe, pour, match) are REJECTED. Do not reuse their poses or send them again.** The catalogue rows and
tiles 38-40 that chat 1 added are marked failed (guides/kit-catalogue.md, source/catalogue.py).

## What chat 1 did NOT use (said plainly)
Chat 1 used none of the tools the project built for exactly this kind of move:
1. **Moves by numbers (rule 102, Coplifting, `source/moveplan.py`)**: the agreed order is room as solids
   (`world.measure`), every target tried from every spot (`sweep`), judged by the standard tests (`judge_with`: the
   figure guard, then `world` THROUGH / LAYER / LOOK: nothing passes through anything, nobody drawn over someone
   nearer), `assign` / `timeline`, `arm_to` / `rest_on`, `scan` every 12th of a second, `record` to notes/moves/.
   Chat 1 took ONE piece of it (`moveplan.arm_to`, for the elbows) and skipped the rest: no solids for the axe, his
   head or his body, no THROUGH test, no scan, no record. The axe's path was keyframes picked by hand, with only a
   home-made test of hand-to-shoulder distance. Nothing ever asked "does the axe pass through his head or body?", so
   it did, on every swing.
2. **The seeing tools (`source/seeing.py`: whereis, outlines, the every-frame watch, close-ups of the busiest part)**:
   not run once. Chat 1 looked at small contact sheets of a few frames and judged by eye.
3. **The clipping check (`cover.py` / `clipcheck.py`, stamped on every clip by `clipstamp.py`)**: not run. The
   send step warned "clipping check DID NOT RUN" on all three clips; chat 1 sent them anyway and told Sam on a
   "Checks:" line instead of running it.
4. **The body check (`humancheck.py`)** and the critique pack: not run.

## Why (so the next chat does not repeat it)
- **The job said "grey practice clips: no film checks, no critique", and chat 1 read that as leave to skip the
  checking tools.** It meant the film's own gates and the critic. It never meant drop the method (rule 102) or
  the clipping and seeing tools. Getting it right first time (CLAUDE.md, points 1-3) still applies to practice.
- **Chat 1 built its own small tools** (reach search, a two-pass desk mask, a "pull it in" step) instead of opening
  moveplan's whole order and world.py first. Each fix answered the last thing it noticed (hands floating, elbows
  folded, a mirrored arm), never "what crosses what".
- **It looked at pictures too small to see a crossing**, saw hands over the face at the swing, and called it
  "acceptable for a swing". That was the fault itself, seen and waved through.
- **Its "every frame passes" claim was only the figure check** (arm lengths, elbow angles). That check cannot see
  a prop passing through the body. Chat 1 reported it as if it covered more.

## What chat 2 does (Opus, high; ledger stage "learn", job "vetoed-props", `--film vetoed`)
1. Read CLAUDE.md, notes/learn/vetoed-props/job.md (whole), this file, `source/moveplan.py`'s header (THE ORDER OF
   WORK), `source/world.py` (measure, THROUGH, LAYER, check), `source/seeing.py`'s header. Find with
   `python3 source/page.py vetoed find "..."` before opening code.
2. Rebuild the axe by moveplan's order: his body, head and arms and the axe (haft and head) as solids in metres; the
   desk as a solid; every pose of the swing judged by THROUGH (axe vs head, body, arms, desk) before anything is
   drawn; only paths that pass are planned; `scan` every 12th of a second, finer round a fault; `record`.
   The swing that passes may need the body to move (lean back, step, shoulders turn); if the flat person cannot
   carry a swing that clears the head from straight on, say so plainly, in words Sam can follow (Statement Two).
   Don't hide it. The camera and shot are locked.
3. Run the seeing tools and the clipping check on every clip before sending; send nothing with a check unrun.
4. Then the pour and the match the same way (the bottle and arm vs body, the match hand).
5. Reusable from chat 1 with care: notes/learn/vetoed-props/practice.py has the room camera, the desk-top physics
   (blade stopped at the surface, gash, drops falling under gravity, wet patch, fire spreading from where the match
   lands) and three traps worth keeping (its README, point 6: body.SS, the mirrored square-on facing, 'wrap'
   props drawing no arm). Its axe poses are NOT reusable.

Do not touch notes/vetoed.md or source/vetoed.py (the film chat owns them). Item 4 of job.md (turned views): Sam N,
do not build.

### 2026-12-17T10:17:53
Do you need to wait for the set/filn to be built to practice these clips?

### 2026-12-17T10:18:48
go ahead with the axe

### 2026-12-17T11:35:01
That's weird as I told that chat to let you build it in the proper way?

### 2026-12-17T11:36:36
2. I want these movements to be done in alignment with our Right First Time rule. That means we use our best tools for the job and run the full process.

