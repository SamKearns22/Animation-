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
