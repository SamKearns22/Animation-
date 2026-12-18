# A walk seen from the front (learned 17 Dec, Vetoed: the aide's walk-in "looks ridiculous")

What went wrong: the aide used the brisk gait (2.6 steps a second, 0.52 m steps = 1.35 m/s) on a path moving at
0.6 m/s. The legs scissored wide and the feet skated, while head, shoulders and the held bill stayed dead still:
a glide. Seen from the front, you can't see the stride's length, so only the things below make a walk read.

What a front-on approach needs (Williams, *The Animator's Survival Kit*, front-view walk; our own gait kit):
1. **Steps that match the speed**: step = speed / cadence. The phase comes from the distance walked, so a planted foot
   never slides. A careful walk is about 1.7 steps a second; at 0.6 m/s that is 0.35 m steps.
2. **Rise and fall**: lowest just after each heel strike, highest as the free foot passes; about 1 cm each way for a
   careful walk. The planted foot stays on the floor, so the knee bends more at the low point.
3. **Weight from foot to foot**: the body moves over the standing foot (about 2 cm each side), peaking as the other
   foot passes. The hip drops on the free leg's side and the shoulders tilt the other way; the head stays level.
4. **A narrow track**: the feet land nearly in line, never astride. Too narrow and the shins cross once the body turns
   three-quarter.
5. **Held things ride the body**: a sheet held in both hands rises and falls with him, trails the dip slightly, and
   turns with his body (never square to the lens while he turns).

Tool: `moves.front_walk(sp, dist, speed, sps)` (the caller shifts the person across by j['_sway']); first used in
`vetoed._walk_in`.

# A face seen from the side (17 Dec, same chat: the aide's side-on eye "like a fish or a reptile")
The turned-head kit carried the front eye round the head and squashed it: still an almond with the iris in the middle,
so it stared out of the side of the skull. A profile eye is a wedge opening towards the nose (back corner a point,
upper lid sloping back to it, short lower lid), the iris seen edge-on as a tall narrow oval at the very front of the
opening, the white only behind it. Tool: `faces.profile_eye`, used by `turnhead.eyes` for every side-on face.

# The shared walk's hitches (18 Dec, tool job; Sam's Y; found by the Dumbsday capes practice)
Measured every 2000th of a second on the old code; the kit tests `kittests_walk.py` hold each limit.
1. **The hips dropped in an instant at each heel strike** (1.9 cm at 0.6 m/s, 4 cm at 1 m/s, 9 cm brisk): a limp.
   Cause: `gait` set the hips from the planted feet only, so the height switched as a foot landed or left. Fix:
   `moves.walk_drop_curve`: what every foot needs (lift included), the most over a window, smoothed twice; never higher
   than a foot needs, so planted feet stay down. Now under 0.05 cm per 2000th.
2. **The knee "flip"**: the standing knee snapped straight as the back foot left (the hips jumped up), the swinging
   foot changed direction in an instant at toe-off (`1 - (1 - k) ** 1.6` left at full speed), and `views.knee_of`
   straightened a nearly straight leg over a narrow band (0.95-0.985 of reach). Up to 34 m/s. Fixes: the smooth hips;
   the swing leaves and lands at rest (`_walk_swing`, a Hermite curve); `knee_of` eases in from 0.90 (`KNEE_LOCK`).
   Now 2-3.4 m/s (a real knee: 1-3).
3. **The foot rolled the wrong way** (found doing 2): the gait's toe angle had the drawn shoe's sign reversed (+ = toes
   up), so toes lifted at push-off and pointed down at heel strike, and the toes sank into the floor; the ankle never
   rose as the heel peeled, so the leg stayed full length until toe-off. Fix: `stance_toe`, `swing_toe`, `sole_rise`.
Runs (`run`, `front_run`, `sprint`) still jump 3-5 cm at the start and end of each leap (their float): not changed.
Before/after clip: `notes/learn/front-walk/front-walk-fix-before-after.mp4`. Vetoed's posted film is untouched (its
saved copy draws the old walk); a redraw from today's kit moves the aide's legs and hips slightly (about 1% of pixels).
