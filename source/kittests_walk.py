"""kittests_walk: the shared walk (moves.gait's walks, moves.front_walk) and the knee (views.knee_of) move like a body.
Front-walk tool job (Sam's Y, 18 Dec; found by the Dumbsday capes practice, notes/learn/capes/README.md). Each limit
is measured on the old code in its docstring, so the test would have caught it.

MAP
  walk_hips_never_jump() .... the hips never drop or rise in an instant (old: 0.9-9 cm in a 2000th of a second)
  walk_knee_never_snaps() ... the knee moves no faster than a real one, never backwards (old: up to 34 m/s)
  walk_feet_roll_heel_to_toe() heel first, off the toes, never through the floor, leaving and landing at rest

    python3 source/kittests.py --names walk_hips_never_jump,walk_knee_never_snaps,walk_feet_roll_heel_to_toe
"""
import math

from kittests import test  # noqa: F401  (the shared helpers stay in kittests.py)

DT = 1 / 2000                                       # s between samples
FRONT = ((0.4, 1.7), (0.6, 1.7), (0.75, 1.8), (1.0, 2.0))   # (m/s, steps a second): Vetoed's and the capes' walks
KINDS = ('stroll', 'walk', 'brisk')                 # the kit's walks (runs have their own float; not these tests)
SP = {'height': 1.75}


def _poses(secs=2.4):
    """(label, [(t, pose)]) for every walk the tests cover, sampled every DT."""
    import moves as MV
    out = []
    for v, sps in FRONT:
        out.append((f'front_walk {v} m/s', [(i * DT, MV.front_walk(SP, v * i * DT, v, sps=sps))
                                            for i in range(int(secs / DT))]))
    for kind in KINDS:
        out.append((f'gait {kind}', [(i * DT, MV.gait(SP, i * DT, kind)) for i in range(int(secs / DT))]))
    return out


@test
def walk_hips_never_jump():
    """Fault 1 (Sam's Y, 18 Dec): the hips were set from the planted feet alone, so at every heel strike they fell in an
    instant (front_walk at 0.6 m/s: 1.9 cm in a 2000th of a second; 1.0 m/s: 4.1 cm; gait brisk: 9.2 cm), a limp,
    and rose again as the back foot left. Now: the hips never move more than 0.1 cm in a 2000th of a second (a smooth
    rise and fall of a few cm a step), and in the gait a planted foot is always within the leg's reach (so the smooth
    curve never lifts the hips off a foot: moves.walk_drop_curve)."""
    import views as V
    bad, worst = [], {}
    cm = V.M_PER_UNIT * 100
    reach = 0.99 * (V.THIGH + V.SHIN) + 1.0
    for label, ps in _poses():
        jump = max(abs(b['bob'] - a['bob']) for (_, a), (_, b) in zip(ps, ps[1:])) * cm
        worst[label] = round(jump, 3)
        if jump > 0.1:
            bad.append(f'{label}: hips moved {jump:.2f} cm in a 2000th of a second')
        if label.startswith('gait'):
            for t, j in ps:
                for sd in 'LR':
                    if j['planted'][sd] and math.dist(j['hip' + sd], j['foot' + sd]) > reach:
                        bad.append(f'{label} {t:.3f} s: planted foot {sd} out of the leg\'s reach')
                        break
    return not bad, '; '.join(bad[:4]) or f'largest hip move per 2000th of a second (cm): {worst}'


@test
def walk_knee_never_snaps():
    """Fault 2 (Sam's Y, 18 Dec): the 'knee flip'. The standing knee snapped from bent to straight in an instant as the
    back foot left (the hips jumped up), the swinging foot changed direction in an instant at toe-off, and knee_of
    straightened a nearly straight leg over a narrow band (0.95 to 0.985 of full reach): the knee point jumped 3.6-17
    cm in a 2000th of a second (front_walk 0.6 m/s: 9.6 cm; gait brisk: 17 cm). Now, in the body's own frame (the walk
    forward taken out): a knee moves at most 4 m/s in the front walks, stroll and walk (a real one swings 1-3), 5.5 in
    the brisk walk, and never bends backwards."""
    import views as V
    bad, worst = [], {}
    for label, ps in _poses():
        lim = 5.5 if 'brisk' in label else 4.0
        top, prev = 0.0, None
        for t, j in ps:
            now = {}
            for sd in 'LR':
                k = V.knee_of(j, sd)
                now[sd] = (k[0], k[1] + j['bob'], k[2])
                h, f = j['hip' + sd], j['foot' + sd]
                d = [f[a] - h[a] for a in range(3)]
                n = math.sqrt(sum(x * x for x in d))
                p = [k[a] - h[a] for a in range(3)]
                along = sum(p[a] * d[a] for a in range(3)) / n
                fwd = p[2] - along * d[2] / n
                if fwd < -1.0:
                    bad.append(f'{label} {t:.3f} s: knee {sd} bent backwards {fwd:.0f} units')
            if prev:
                top = max(top, max(math.dist(now[sd], prev[sd]) for sd in 'LR') * V.M_PER_UNIT / DT)
            prev = now
        worst[label] = round(top, 1)
        if top > lim:
            bad.append(f'{label}: knee at {top:.1f} m/s (limit {lim})')
    return not bad, '; '.join(bad[:4]) or f'fastest knee (m/s): {worst}'


@test
def walk_feet_roll_heel_to_toe():
    """Found with fault 2 (18 Dec): the walk's foot roll had the drawn shoe's sign the wrong way round (+ = toes UP), so
    the toes lifted 3.5 cm as the foot pushed off and pointed down at the heel strike, and the toes went through the
    floor; the ankle never rose as the heel peeled, which kept the leg full length until toe-off (the knee snap). Now,
    every walk: toes up as the heel meets the floor, toes down (heel up) as the foot leaves, no point of a planted
    sole more than 1 unit (1.5 mm) below the floor nor 3 above it at its lowest, and a foot leaves and lands at the speed of a
    planted one (no instant change of direction: old 4.2 m/s at a brisk toe-off)."""
    import views as V
    bad, notes = [], []
    floor = V.ANKLE_Y + 36
    for label, ps in _poses():
        land = off = None
        top_dv = 0.0
        for (t0, a), (t1, b), (t2, c) in zip(ps, ps[1:], ps[2:]):
            for sd in 'LR':
                if not a['planted'][sd] and b['planted'][sd]:
                    land = b['toe' + sd]
                    if land <= 0:
                        bad.append(f'{label} {t1:.3f} s: lands toes {land:.0f} (wanted up)')
                if a['planted'][sd] and not b['planted'][sd]:
                    off = a['toe' + sd]
                    if off >= 0:
                        bad.append(f'{label} {t1:.3f} s: leaves toes {off:.0f} (wanted down)')
                v1 = (b['foot' + sd][2] - a['foot' + sd][2]) / DT
                v2 = (c['foot' + sd][2] - b['foot' + sd][2]) / DT
                top_dv = max(top_dv, abs(v2 - v1) * V.M_PER_UNIT)
                if b['planted'][sd]:
                    pt = V.shoe_frame(b, sd)
                    low = max(pt(0, 36, dz)[1] for dz in (-28, 0, 30, 62, 92)) + b['bob']
                    if not floor - 3 <= low <= floor + 1.0:
                        bad.append(f'{label} {t1:.3f} s: planted sole {sd} {low - floor:+.1f} units off the floor')
        if top_dv > 0.05:
            bad.append(f'{label}: a foot changed speed by {top_dv:.2f} m/s in a 2000th of a second')
        notes.append(f'{label}: lands {land:.0f}, leaves {off:.0f}' if land is not None and off is not None else label)
    return not bad, '; '.join(sorted(set(bad))[:4]) or '; '.join(notes[:3])
