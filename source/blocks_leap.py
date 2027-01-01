#!/usr/bin/env python3
"""MAP  blocks_leap: somebody springs off one thing and lands on another, coming towards us, flat (1 Jan: in Auld Lang Syne all three men jumped in one shape, arms up and knees out like frogs: the legs had been spread sideways in the picture).
  leaps(F, shot, G) ... G: {who: dict(t=he takes off, dx, dd, up: from how far across, away and above his mark, air=seconds in the air, rise=metres, lead='L'|'R'|'both', turn=-1..1)}
  Crouch (.30 s, body folding over the knees), SPRING (long and stretched, the back leg straight), over the top with the leading knee up and the other leg trailing, legs down for the landing, knees give, settle.
  `lead`: which knee comes up ('both': tucked); `turn`: how far he is turned to the way he flies. Give each jumper his own: no two alike (said aloud if two are).
"""
import numpy as np

import blocks_body as B
import blocks_hold as BH


def _phase(t, q):
    """(along the flight 0..1, crouch 0..1, tuck 0..1, give 0..1, in the air)."""
    a, b = q['t'], q['t'] + q.get('air', .6)
    if t < a:
        return 0., BH.ease(t, a - .32, a - .08), 0., 0., False
    if t < b:
        u = (t - a) / (b - a)
        return u, 0., float(np.interp(u, [0, .18, .5, .80, 1.], [0., .25, 1., .45, .05])), 0., True
    return 1., 0., 0., float(np.sin(np.pi * min(1., (t - b + .05) / .50) ** .75)), False


def leaps(F, shot, G):
    import blocks_auld_boats as AB
    looks = [(q.get('lead', 'L'), round(q.get('turn', 0.), 1)) for q in G.values()]
    if len(set(looks)) < len(looks):
        print('CANNOT: two people leap in the same shape: give each his own `lead` and `turn` (blocks_leap)')
    BH.by_degrees()

    def off(w, t):
        if w not in G or F.shot(t)['name'] != shot:
            return None
        q = G[w]
        u, c, _, g, air = _phase(t, q)
        v = u * u * (1.6 - .6 * u) if u < 1 else 1.                   # (slow off the edge, fast down)
        z = q['up'] * (1 - u) + 4 * q.get('rise', .38) * u * (1 - u)
        return q['dx'] * (1 - v), q['dd'] * (1 - v), z
    AB._moved(F, off)
    was = F.frame

    def frame(s, w, mk, t, plain_=False):
        f, *r = was(s, w, mk, t, plain_)
        if w not in G or s['name'] != shot:
            return (f, *r)
        q = G[w]
        u, crouch, tuck, give, air = _phase(t, q)
        if not (crouch or air or give > .01):
            return (f, *r)
        f = dict(f, R=np.array(f['R']))
        R, low = f['R'], max(crouch, .8 * give)
        turn = lambda m, M: R.__setitem__(B.B[m], M @ R[B.B[m]])      # noqa: E731
        fold = 30. * low + (14. * tuck if air else 0.)                # the body over the knees; stretched as he springs
        for m, k in (('abdomen', .5), ('chest', 1.), ('neck', .5), ('head', .15)):
            turn(m, B.Rx(fold * k))
        if air:
            turn('chest', B.Rz(-9. * q.get('turn', 0.) * (1 - u)))         # leaning the way he goes
            lead = q.get('lead', 'L')
            for sd in 'LR':
                up = lead == 'both' or sd == lead
                th, sh = (-88. * tuck, 78. * tuck) if lead == 'both' else (-60. * tuck, 40. * tuck) if up else (22. * min(1., u / .2) * (1 - u) ** .5, 52. * tuck)      # the knee comes up in front; the other leg trails behind him, bent at the top
                out = B.SG[sd] * (30. * tuck + 6. if up else 12.)
                turn('thigh' + sd, B.Rz(out) @ B.Rx(th))
                turn('shin' + sd, B.Rz(out * (-.35 if up else 1.)) @ B.Rx(sh))
                turn('foot' + sd, B.Rx(sh * .8 + (18. if not up else 0.)))
        elif low > .01:                                               # feet where they are, the hips down between them, knees out over the toes
            J = B.joints(w, f)
            at = {sd: J['an' + sd].copy() for sd in 'LR'}
            f['root'] = np.asarray(f['root'], float) - [0, .17 * low, 0]
            for sd in 'LR':
                B.reach(f, w, 'leg' + sd, at[sd])
        tn = q.get('turn', 0.) * (1. if air else max(crouch, give if t > q['t'] else 0.))
        if abs(tn) > .05 and r[0] == 'front':
            f['turned'] = round(tn, 2)
        return (f, *r)
    F.frame = frame
