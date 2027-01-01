#!/usr/bin/env python3
"""MAP  blocks_bend: somebody doubled over, flat (1 Jan: Brand's helpless laugh in Auld Lang Syne was folded straight at us, so the body only got SHORTER: legs straight, the slap on his hip, nobody saw a bend).
  doubled(F, who, t0, slaps) ... THE WAY TO DO IT, Sam's choice, 1 Jan: "I actually think the 'front on' Brand looks better" (said of Brand in the posted Auld Lang Syne). He stays facing us (front(), below)
  doubled(..., to='right' | 'left') ... the same laugh seen from the side; NOT Sam's choice: only when a shot has him side on already. Never for a bearded face, which it refuses, saying so, and draws from the front:
        the jumper's line came out over his beard and the far side of his jaw was bare (Sam, 1 Jan, of that drawing: "That's not good"). Neither fault is mended yet.
        side on, in full: deg=62, back=.16: from t0 seconds he folds at the hips with laughter: he comes round side on in two drawings (turned in, then side), face still to us, and NOW the bend is seen:
        back level, hips back and down, both knees bent, feet where they stand; the near hand comes down ON his own knee at each time of `slaps`, wherever the knee is; the far arm holds his belly; he heaves with every ha.
  Nothing here changes anybody who does not ask.
"""
import math

import numpy as np

import blocks_body as B
import blocks_hold as BH
import blocks_poses as PO


def front(F, who, t0, slaps, end=None):
    """`who` doubled over with laughter from t0, facing us: he folds at the hips (the trunk really shortens: f['fold']), knees giving, tipped towards the knee he slaps, and heaves up and down with each ha; at each time of `slaps` he goes deepest."""
    was = F.frame

    def frame(s, w, mk, t, plain_=False):
        out = was(s, w, mk, t, plain_)
        if w != who or t < t0:
            return out
        f = dict(out[0])
        on = min(1., (t - t0) / .45)
        on = on * on * (3 - 2 * on)
        near = min(abs(t - q) for q in slaps)
        hit = max(0., 1 - near / .22)
        ha = .5 - .5 * math.cos(2 * math.pi * (t - t0) * 4)
        deg = on * (47 + 12 * hit + 5 * ha)
        tip = on * (5 + 3 * hit)
        f['R'] = np.array(f['R'])
        for m, part in (('abdomen', .55), ('chest', 1.), ('neck', .75), ('head', .25)):
            f['R'][B.B[m]] = B.Rz(tip * part) @ B.Rx(deg * part) @ f['R'][B.B[m]]
        f['fold'] = .30
        f['ex'] = dict(f['ex'], jaw=on * (1.5 + .9 * ha), blink=0.)          # his mouth goes wide with every ha, to the very end
        J = B.joints(who, f)
        f['root'] = np.asarray(f['root'], float) - [0, on * (.13 + .035 * hit + .015 * ha), 0]      # the hips lower, both feet where they stand
        for sd in 'LR':
            B.reach(f, who, 'leg' + sd, J['an' + sd])
        return (f, *out[1:])
    F.frame = frame


def doubled(F, who, t0, slaps, to='front', deg=62., back=.16, hands=True):
    if to != 'front' and (B.face_of(F.cast[who]).P.get('beard') if F.cast[who].get('face') else None):
        BH._say(f'{who} doubled over side on: a bearded face is spoilt there (see the top of blocks_bend), so he is drawn from the front')
        to = 'front'
    if to == 'front':
        return front(F, who, t0, slaps)
    face = 1. if to == 'right' else -1.
    near, far = ('R', 'L') if to == 'right' else ('L', 'R')          # the arm on our side of him
    swap = t0 + 1 / 6.                                               # two drawings turned in, then side on
    BH.by_degrees()
    way, inn, frame = F.way_of, F.turned_in, F.frame

    def way_of(w, mk, s, t):
        return to if w == who and t >= swap - 1e-6 else way(w, mk, s, t)

    def turned_in(w, mk, v, t):
        return face * (.55 if t < t0 + 1 / 12. - 1e-6 else 1.) if w == who and t0 - 1e-6 <= t < swap - 1e-6 and v == 'front' else inn(w, mk, v, t)

    def frame_(s, w, mk, t, plain_=False):
        out = frame(s, w, mk, t, plain_)
        if w != who or t < t0 - 1e-6 or plain_:
            return out
        f = dict(out[0], R=np.array(out[0]['R']))
        side = out[1] in ('left', 'right')
        on = BH.ease(t, t0 - .05, t0 + .42)
        hit = max([0.] + [1 - abs(t - q) / .16 for q in slaps])
        ha = .5 - .5 * math.cos(2 * math.pi * (t - t0) * 4)
        go = on * (deg + 7 * hit - 9 * ha)
        J = B.joints(who, f)
        ahead = B.unit((J['R'][B.B['pelvis']] @ np.array([0, 0, 1.])) * [1, 0, 1])      # which way he faces, in whatever space this frame is
        ax = np.cross([0, 1., 0], ahead)
        fold = lambda a: _about(ax, a)                               # noqa: E731
        for m, part in (('abdomen', .55), ('chest', 1.), ('neck', .40)) + ((('head', .30),) if not side else ()):
            f['R'][B.B[m]] = fold(go * part * (1. if side else .45)) @ f['R'][B.B[m]]
        if side:                                                     # the head: face to us, rolled forward with the fold, thrown a little with every ha
            f['R'][B.B['head']] = B.Rz(-face * on * (16 + 6 * hit - 10 * ha)) @ f['R'][B.B['head']] if _flat(out) else fold(on * (16 + 6 * hit - 10 * ha)) @ f['R'][B.B['head']]
        feet = {sd: J['an' + sd].copy() for sd in 'LR'}
        f['root'] = np.asarray(f['root'], float) - ahead * back * on - np.array([0, on * (.115 + .030 * hit + .012 * ha), 0])
        for sd in 'LR':
            B.reach(f, who, 'leg' + sd, feet[sd])
        f['ex'] = dict(f['ex'], jaw=on * (1.5 + .9 * ha), blink=0.)
        if hands and side:
            f.pop('arms', None)
            J = B.joints(who, f)
            tall = J['k']
            knee = J['kn' + near] + (ahead * .03 + np.array([0, .075, 0])) * tall
            up = knee + (ahead * .17 + np.array([0, .36, 0])) * tall
            u = 0.
            for q in slaps:
                u = max(u, float(np.interp(t, [q - .30, q - .14, q - .07, q], [0, 1, 1, 0])))
            if t < slaps[0]:
                u = max(u, 1. if slaps[0] - t > .07 else 0.)
            belly = (J['hipL'] + J['hipR']) / 2 + (ahead * .20 + np.array([0, .13, 0])) * tall
            for sd, to_, pole in ((near, knee + (up - knee) * u, np.array([0, .7, 0]) - ahead * .5), (far, belly, -ahead * .6 - np.array([0, .8, 0]))):
                go_ = to_.copy()
                for _ in range(3):                                   # the palm comes to the place, not the wrist
                    B.reach(f, who, 'arm' + sd, go_, pole=pole)
                    f['R'][B.B['hand' + sd]] = f['R'][B.B['farm' + sd]].copy()
                    go_ = go_ + (to_ - B.joints(who, f)['palm' + sd])
        return (f, *out[1:])
    F.way_of, F.turned_in, F.frame = way_of, turned_in, frame_


def _flat(out):
    return False


def _about(ax, deg):
    a = math.radians(deg)
    x, y, z = ax
    K = np.array([[0, -z, y], [z, 0, -x], [-y, x, 0]])
    return np.eye(3) + math.sin(a) * K + (1 - math.cos(a)) * K @ K
