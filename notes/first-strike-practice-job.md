# First Strike practice: a falling tower and a missile swarm (Sam's Y, 28 Dec; question 5 of notes/first-strike-beats.md)

**What Sam said yes to:** "First, a short practice clip of one tower falling and one missile swarm, as we've never drawn either (about 2% of a week)." And, the same day: "I'd build all assets from scratch as you are on a better setting and model for it now."
**State:** DONE 28 Dec: animations/first-strike-practice.mp4 (8.3 s: day 4.4, night 3.9) made and sent to Sam in the practice chat. **PASSED by Sam, 28 Dec: "Yes!" to "Do the tower and the swarm go into the film as drawn?"** Use both as they are; change neither without asking him. The film's main chat ("First Strike satire screenplay") draws the people, the press room, the drone and the places meanwhile: draw none of those here.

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
**How to call it** (each file's MAP has every setting; `source/strike_practice.py` is the worked example of both shots):
```
import blast as B, swarm, towers
V = B.View(eye=(0,150,0), f=4750, horizon=330, w=page width)     # metres: x right, y up, z away; a sliding camera = a new View for each drawing (move eye)
T = towers.Tower(1, x, z, 27, 22, 122, 'flats', turn=-24).hit(t, up=.66, fall=1, quick=2.4)      # how='blown' flings a low building apart
S = swarm.Swarm(9, targets, [(.7, 1), (1.95, 11), (2.8, 90)], view=V, look='night', thing=my_drone)   # targets: points, or a function(i, r)
things += [B.Burst(i, p, t, 9, look='night') for t, p, i in S.arrivals]                          # so each lands where it points
B.scene(img, V, t, things)                                                                      # paints on the PIL page, far to near
```
- **The drone:** hand it in as thing(array, f): f.nose, f.tail, f.at (dots), f.px (dots to a metre), f.turn, f.ahead, f.away, f.lean. Set weave= (metres of wander), trail=None, and leave=True if it flies past instead of hitting. Not tried yet with a drone, only with missiles.
- **The film's own places** join as anything with items(view, t) -> [(how far, paint(array))]; they must use the same View, or things will not land on them.
- **Speed of the fall:** the clip plays it 2.4 times faster than life (quick=2.4): hit to first piece down about 2.4 s, dust full a second later. A shot needs about 3.5 s from the hit.
- **Leave the falling side free** by about the height of the part that falls: a tower does not know its neighbours. It is kept clear of its own stump by itself.
- **Seconds a drawing takes:** 0.1 to 0.2 by day, 0.4 with 270 missiles in the air; the paper look adds about 2 whatever is in it. At a 2160 page, 0.6 (one test scene). Any one drawing made alone came out the same as in sequence (tested).
- **Learned:** a missile that hits a tower comes from high (sides=dict(high=1)), or it is on the page for only two or three drawings; the first missile of a swarm comes from the side (first='left'), or it is seen end on and only its smoke shows; a round orange tail reads as an eye, so it is dark with ragged fire over it; trails drawn as spikes read as spears, so they are small lumps close together; the break is hidden by the burst's first drawing.
- **Not done:** no sound; neighbours do not shake or get hit by the falling pieces; no street catching fire yet (B.Fire along it will do it).
- **Branches the start listed,** other films' own jobs, not merged: claude/dumbsday-v2-beards, freeze/dumbsday-v2, claude/dumbsday-v2-final (Dumbsday V2), claude/patriots-2-new-chat5 (The Patriots 2).
