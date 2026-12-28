# First Strike practice: a falling tower and a missile swarm (Sam's Y, 28 Dec; question 5 of notes/first-strike-beats.md)

**What Sam said yes to:** "First, a short practice clip of one tower falling and one missile swarm, as we've never drawn either (about 2% of a week)." And, the same day: "I'd build all assets from scratch as you are on a better setting and model for it now."
**State:** STARTED 28 Dec, its own chat. The film's main chat ("First Strike satire screenplay") draws the people, the press room, the drone and the places meanwhile: draw none of those here.

## The clip (one, about 6 seconds, 1080 x 1920, house look by source/practice.py)
1. **Day, about 3 s: one tower.** A cream and glass Miami tower (references/first-strike/sam-1 and sam-3) among two or three plain neighbours. A small missile hits it two thirds up; a burst; the top breaks off along a ragged line, tips by its own weight, slides and falls in pieces that keep their windows; the stump burns; dust rolls out at the foot. The neighbours stay whole.
2. **Night, about 3 s: one swarm.** Missiles streak in to a plain low quay and shed across dark water, from left, right, high and straight over our heads: one, then about ten, then far too many to count, still coming when nothing is left. Each lands where it points and does something where it lands. Flames and smoke build up and stay.

## How it must be built (it goes straight into the film: shots 1, 2 and 4)
- Drawn new. Do not reuse fxsprites.py, cosmic.py or any finished film's effects; the engine, rustic.py and practice.py are shared as they are.
- Guides: guides/satire.md "The look" first. Flat 2D: one flat colour a shape, one thin even line, hard-edged light. Explosions, smoke and dust are many irregular lumpy pieces that thin out: no stars, no white flash, no glow, no gradient. No 3D.
- Everything is a function of time from a seed, so any one drawing can be made alone and comes out the same: draw(img, t), positions in metres through a camera, far to near.
- Three shared pieces, each with a MAP at its top and a catalogue row: **source/swarm.py** (things that fly along paths: how many over time, from which sides, to which targets, no two in step, with trails; the thing drawn is handed in, so the film's drone uses it too), **source/blast.py** (burst, fire that stays, smoke, dust, falling pieces), **source/towers.py** (a building from a few numbers; hit at a point, breaks, falls, leaves a stump).
- It must stay quick: hundreds of missiles in one drawing. Write the seconds a drawing takes on this page.
- By weight: a falling top starts slowly and speeds up (9.8 m/s2; a 150 m tower's top takes over 5 s to reach the ground, so the clip may start with it already going or play the fall about twice as fast: say which).

## When done
- Look at it in motion at phone size, mend it (two goes), then send Sam the clip in that chat, with one question at most. Push to that chat's branch and the main line; write what was learned and how to call each piece here, under "For the film". Do not message the main chat.
- Never tell Sam anything about the rest of the film: its main chat does.
- Cost: aim under 2% of a week.

## For the film
(the practice chat fills this in)
