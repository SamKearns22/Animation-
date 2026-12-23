#!/usr/bin/env python3
"""MAP  blocks_scene_body: the test scene (blocks_scene, job A's version 0) with the new body (building-blocks trial, job C,
part 7, Dec 2026). A trial: no film uses it. Same room, cameras, shots, lines and moments: only the two people change.

  LEN / DOT ....... each shot's acting: a move (blocks_moves) set down in the cafe, in metres (x across, 0 floor, z = -distance)
  RoomCam ......... version 0's level camera, for blocks_body
  hook ............ blocks_scene.HOOKS: hands each person's drawing to the new body

    python3 source/blocks_scene_body.py frames OUT.jpg T ... [both]     both: version 0 below
    python3 source/blocks_scene_body.py render OUT.mp4 [--small]
"""
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import blocks_body as BB                          # noqa: E402
import blocks_extras as X                         # noqa: E402
import blocks_moves as M                          # noqa: E402
import blocks_reel as RR                          # noqa: E402
import blocks_scene as S                          # noqa: E402
from blocks_moves import FPS, fit, pose, posed    # noqa: E402

D = S.FLOOR_D
CUPR, CUPH = .055, .135
SEAT = .455


class RoomCam(BB.Cam):
    """version 0's LevelCam as a blocks_body camera: standing at 0, looking straight ahead, the horizon where it puts it."""
    def __init__(self, L, ss=2, size=(1080, 1920)):
        super().__init__((0, L.up, 0), (0, L.up, -D), 1.0, size, ss)
        self.foc, self.cx, self.hz = L.L * ss, L.c * ss, L.hz * ss

    def pts(self, P):
        q = super().pts(P)
        q[..., 0] += self.cx - self.W / 2
        q[..., 1] += self.hz - self.H / 2
        return q


# ------------------------------------------------------------------------------------------------ the acting
WARM = dict(lookx=.8, mc=.10, mw=.26, brow=.2, open=.9)
PROUD = dict(lookx=.75, mc=.12, mw=.26, brow=.55, open=.5)
ALARM = dict(open=1.4, brow=1.1, brow_in=.6, mo=.9, mw=.18, teeth=.4)
DIGNITY = dict(lookx=.5, open=.62, brow=.75, mc=-.03, mw=.2)
GRIN = dict(lookx=-.7, open=.75, squint=.6, brow=.6, mc=.18, mw=.34, mo=.35, teeth=1.6)
LAUGH = dict(open=.06, squint=1, brow=.6, mc=.18, mw=.34, mo=.85, teeth=1.3)
SMILE = dict(lookx=-.75, mc=.09, mw=.25, open=.95, brow=.1)
LOOK_DOWN = dict(lookx=-.8, open=.72, looky=-1, brow=.3, brow_in=.3, mc=-.03, mw=.2)


def breathe(m, k=1.0, ph=0.):
    m = m.add('chest', lambda t: (1.3 * k * math.sin(2 * math.pi * (t / 3.1 + ph)), 0, 0)).add('clavL', lambda t: (0, 0, 1.2 * k * math.sin(2 * math.pi * (t / 3.1 + ph)))).add('clavR', lambda t: (0, 0, -1.2 * k * math.sin(2 * math.pi * (t / 3.1 + ph))))
    return m


def len_s1():
    """He stands with the full cup, tells her how good he is: the cup beats the words, the free hand goes to his heart."""
    def st(beat=0., heart=0., sway=0., sit=0.):
        return pose(root=(.02 * sway, .935, .01 * beat), roll=(2.5 * sway, 1.5 * sway), spine=(0, -2 - 4 * heart, -1 - 6 * heart + 3 * beat), head=(-2 - 5 * heart + 9 * beat, 0, 4 * heart), twist=-6 * heart, legL=(6 + 3 * sway, -4), legR=(-3, -8 - 5 * sway), splay=(6, 6),
                    armL=(20 + 6 * beat, 98 + 14 * beat, 26), armR=(4 + 26 * heart, 20 + 100 * heart, 12 - 62 * heart), out=(16, 12), gL='hold', gR='flat' if heart > .5 else 'loose')
    ks = [(0, st(0, 0, 1)), (.22, st(0, 0, 1)), (.36, st(1, 0, 1)), (.62, st(.1, 0, 1)), (.80, st(1, 0, .8)), (1.12, st(0, 0, .2)), (1.32, st(-.3, 0, -.4)), (1.58, st(.8, 1, -1)), (1.84, st(0, 1, -1)), (2.02, st(1, 1, -1)), (2.3, st(0, .9, -1)), (2.6, st(0, .5, -1)), (3.9, st(0, 0, -1))]
    m = breathe(posed(ks))
    return m.turn(45).mood([(0, WARM), (1.2, WARM), (1.5, PROUD), (2.4, PROUD), (3.9, WARM)]), dict(at=0., x=S.LEN_X)


def len_s3():
    """A stroll with his eyes on her; the swinging foot meets the bag; three catching steps, the cup arm always out, upright."""
    k = 1 / 1.02
    f = lambda z, y=0., p=0.: np.array([0, .085 + y, z * k])
    q = lambda t, z, y, L, R, e=None, **a: (t, pose(root=(0, y, z * k), twist=-20, anL=L + [.088, 0, 0], anR=R - [.088, 0, 0], gL='hold', **a)) + ((e,) if e else ())
    calm = dict(armL=(24, 100, 4), out=(14, 12))
    ks = [
        q(0, 0, .925, f(.02), f(-.06), spine=(1, 1, 1), armR=(-4, 14), **calm),
        q(.20, .08, .935, f(.12, .06), f(-.06), spine=(1, 1, 1), armR=(-10, 4), footL=8, footR=6, **calm),
        q(.40, .17, .915, f(.30), f(-.06, .035), spine=(2, 2, 1), armR=(-20, -6), footL=-12, footR=26, **calm),
        q(.62, .27, .935, f(.30), f(.16, .075), spine=(2, 2, 1), armR=(2, 18), footR=16, **calm),
        q(.85, .37, .925, f(.30), f(.36, .05), 'line', spine=(4, 3, 2), armR=(18, 40), footR=-6, footL=8, armL=(24, 100, 4), out=(14, 12)),
        q(.96, .47, .905, f(.30, .02), f(.37, .07), 'out', spine=(16, 20, 24), head=(8,), armR=(60, 100), footR=22, footL=26, armL=(58, 96, 6), out=(14, 34), gR='spread'),
        q(1.12, .60, .85, f(.31, .06), f(.62, .05), spine=(26, 34, 40), head=(4,), armR=(118, 150), footR=6, footL=46, armL=(84, 96, 6), out=(14, 52), gR='spread'),
        q(1.22, .68, .80, f(.33, .09), f(.72), 'in', spine=(28, 38, 44), head=(-2,), armR=(96, 128), footR=0, footL=52, armL=(90, 98, 6), out=(14, 64), gR='spread'),
        q(1.42, .80, .80, f(.80, .12), f(.72), spine=(24, 32, 38), head=(-2,), armR=(40, 70), footR=18, footL=6, armL=(82, 96, 6), out=(16, 76), gR='spread'),
        q(1.56, .87, .79, f(1.06), f(.72, .03), 'in', spine=(16, 24, 30), head=(4,), armR=(-10, 20), footR=34, footL=-4, armL=(72, 94, 6), out=(16, 80), gR='spread'),
        q(1.74, .93, .86, f(1.06), f(.88, .08), spine=(2, 4, 8), head=(6,), armR=(-26, -4), footR=20, armL=(56, 92, 6), out=(18, 66), gR='spread'),
        q(1.90, .96, .90, f(1.06), f(.98), 'in', spine=(-6, -10, -8), head=(4,), armR=(10, 50), armL=(44, 92, 6), out=(18, 56), gR='spread'),
        q(2.12, .98, .915, f(1.06), f(.98), spine=(3, 4, 5), head=(6,), armR=(6, 30), armL=(34, 98, 4), out=(14, 26), gR='spread'),
        q(2.45, .985, .92, f(1.06), f(.98), spine=(0, 0, -1), head=(2,), armR=(2, 14), armL=(28, 100, 4), out=(14, 12))]
    m = posed(ks).turn(90, about=(0, 0, 0))
    return m.mood([(0, WARM), (.84, WARM), (.94, ALARM), (1.7, ALARM), (2.05, dict(DIGNITY, looky=-.6)), (2.45, DIGNITY)]), dict(at=3.9, x=S.LEN_X, plant=.5)


def seated(y=None, z=0., lean=(-4, 0, 3), k=.985, **a):
    """Sat on a cafe chair, hips at z, feet flat ahead."""
    y = (SEAT + .112 * k) / k if y is None else y
    a = dict(dict(anL=(.13, .085, z + .40), anR=(-.13, .085, z + .37), armL=(26, 74), armR=(26, 74), out=(8, 8)), **a)
    return pose(root=(0, y, z), spine=lean, **a)


def len_s5():
    """Turns, sits down as though nothing had happened, waits, and lifts the cup."""
    A = dict(anL=(.13, .085, .40), anR=(-.13, .085, .37), gL='hold')
    cup = lambda up: dict(armL=(32 + 56 * up, 116 + 12 * up, 4 + 8 * up), armR=(24, 66, 4), out=(14 + 6 * up, 9))
    y1 = (SEAT + .112 * .985) / .985
    ks = [(0, pose(root=(0, .93, .36), spine=(1, 1, 2), head=(-2,), **cup(0), **A)),
          (.16, pose(root=(0, .925, .35), spine=(3, 3, 4), head=(0,), **cup(0), **A)),
          (.52, pose(root=(0, .80, .20), spine=(30, 34, 34), head=(12,), **dict(cup(0), armR=(34, 40)), **A)),
          (.86, pose(root=(0, y1 + .03, .02), spine=(24, 32, 34), head=(12,), **dict(cup(0), armR=(30, 60)), **A)),
          (.98, pose(root=(0, y1 - .012, -.01), spine=(8, 18, 22), head=(8,), **cup(0), **A), 'in'),
          (1.24, pose(root=(0, y1, 0), spine=(-5, -5, -3), head=(-3,), **cup(0), **A)),
          (1.34, pose(root=(0, y1, 0), spine=(-3, -1, 2), head=(2,), **cup(-.12), **A)),
          (1.58, pose(root=(0, y1, 0), spine=(-6, -9, -9), head=(-7,), **cup(1.05), **A), 'out'),
          (1.72, pose(root=(0, y1, 0), spine=(-6, -8, -8), head=(-6,), **cup(1), **A)),
          (2.6, pose(root=(0, y1, 0), spine=(-6, -8, -8), head=(-5,), **cup(.98), **A))]
    return breathe(posed(ks)).turn(45, about=(0, 0, 0)).mood([(0, DIGNITY), (1.2, DIGNITY), (1.55, PROUD), (2.6, dict(PROUD, mc=.16))]), dict(at=7.4, x=S.CHAIR_X, mid=True, plant=.5)


def dot_all():
    """Seated all through: listens, sees the bag and points, starts back with both hands up, grins, and laughs at the shirt."""
    k = .92
    B0 = dict(anL=(.10, .085, .36), anR=(-.10, .085, .33), k=k)
    rest = lambda **a: seated(**dict(dict(B0, armL=(22, 66, -8), armR=(22, 66, -8), out=(8, 8), g='soft', lean=(-3, 0, 4)), **a))
    pt = lambda u, tw=0: rest(lean=(2, 8 * u, 12 * u), head=(16 * u, 0, 0), twist=-16 * u, armL=(22 + 30 * u, 66 - 12 * u, 26 * u + tw), out=(8 + 14 * u, 8), g=None, gL='point' if u > .1 else 'soft', gR='soft')
    up = lambda s=1.: rest(lean=(-8 * s, -14 * s, -14 * s), head=(-6 * s, 0, 0), armL=(22 + 22 * s, 66 + 82 * s, 14 * s), armR=(22 + 20 * s, 66 + 80 * s, 12 * s), out=(8 + 26 * s, 8 + 26 * s), g='spread' if s > .4 else 'soft')
    mouth_ = lambda d=0.: rest(lean=(-3, 3 + d, 8 + d), head=(8 + d, 0, 5), armR=(48, 138, -34), out=(10, 14), gR='soft')
    lf = lambda d: rest(lean=(-6, -8 + d, -8 + 1.6 * d), head=(-12 + 1.4 * d, 0, 5), armL=(26, 92, -34), armR=(36, 128, -30), out=(12, 14), g='soft')
    ks = [(0, rest()), (1.0, rest()), (1.14, rest(head=(10, 0, 0))), (1.34, rest()), (2.0, rest(head=(2, 0, 7))), (2.6, rest(head=(2, 0, 6))),
          (2.70, rest(head=(4, 0, 0))), (2.84, pt(.15)), (2.92, pt(-.12)), (3.10, pt(1.08), 'out'), (3.24, pt(.97)), (3.42, pt(1.05)), (3.75, pt(1)), (3.95, pt(1)), (4.35, rest(lean=(-3, 2, 6))), (4.88, rest(lean=(-2, 3, 8), head=(6, 0, 0))),
          (5.04, up(1.12), 'out'), (5.2, up(1)), (6.0, up(.95)), (6.62, up(.92)), (6.95, mouth_()), (7.4, mouth_(2)), (7.9, rest(head=(4, 0, 4))), (8.9, rest(head=(2, 0, 3))), (9.06, rest(lean=(0, 6, 11), head=(18, 0, 0))), (9.42, rest(lean=(0, 6, 11), head=(18, 0, 0))), (9.54, lf(0), 'out')]
    ks += [(9.54 + .09 * (i + 1), lf(9 if i % 2 == 0 else 0)) for i in range(6)]
    m = breathe(posed(ks), 1, .35)
    m = m.turn(-45, about=(0, 0, 0))
    return m.mood([(0, SMILE), (1.6, dict(SMILE, open=.7)), (2.62, SMILE), (2.74, LOOK_DOWN), (2.95, dict(LOOK_DOWN, open=.9, brow=.6)), (3.9, dict(lookx=-.7, brow=.4, open=1)), (4.9, dict(lookx=-.8, brow=.5, open=1.1, looky=-.3)), (5.02, ALARM), (6.66, ALARM), (6.85, GRIN), (7.4, GRIN), (7.6, SMILE), (8.9, dict(SMILE, mc=.03)),
                   (9.05, dict(lookx=-.8, open=1.1, looky=-.9, brow=.9, mc=0, mw=.2)), (9.44, dict(lookx=-.8, open=1.1, looky=-.9, brow=.9, mc=.05, mw=.24)), (9.54, LAUGH), (10.2, LAUGH)]), dict(at=0., x=S.DOT_X + .02, mid=True, plant=.4)


VIS = {'AI': (.75, .24, 1), 'E': (.5, .27, 1.2), 'O': (.65, .16, 0), 'U': (.35, .12, 0), 'WQ': (.25, .10, 0), 'etc': (.3, .22, 1.5), 'L': (.42, .22, 1), 'FV': (.16, .21, 2.5), 'MBP': (0., .2, 0)}


def speak(F, who, at):
    """The mouth from version 0's own voice track."""
    for i, f in enumerate(F):
        v = S.mouth(who, at + i / FPS)[2:]
        if v in VIS:
            o, w, te = VIS[v]
            f['face'] = dict(f['face'], mo=o, mw=w, teeth=te, mc=min(f['face'].get('mc', 0), .06))


def blinks(F, at, times):
    for i, f in enumerate(F):
        if any(0 <= at + i / FPS - b < .125 for b in times):
            f['face'] = dict(f['face'], open=.04)


_ALL = {}


def everyone():
    """{(who, shot group): (start, joints)}: every picture of both people."""
    if _ALL:
        return _ALL
    S.cast()
    G = {}
    for nm, who, fn in (('s1', 'len', len_s1), ('s3', 'len', len_s3), ('s5', 'len', len_s5), ('all', 'dot', dot_all)):
        m, o = fn()
        F = fit(who, m, speed=o.get('plant', .5), hands=False, keepoff=False)
        # set down in the cafe: the pose's own (0, 0) is where he starts, or the middle of his chair
        c0 = m.root[0] * [1, 0, 1]
        s = BB.CAST[who]
        r = (s['thigh'] + s['shin'] + s['ankle']) * s['size'] / M.LEG
        zero = c0 - c0 * r
        for f in F:
            f['root'] = f['root'] - zero + [o['x'], 0, -D]
        G[nm] = [who, o['at'], F]
    H = lambda nm, i: BB.joints(G[nm][0], G[nm][2][i])['H']
    dn = G['all'][2]
    head = lambda t: H('all', min(len(dn) - 1, int(t * FPS)))
    for nm, w in (('s1', lambda t: .22), ('s3', lambda t: .5 * (1 - M.smooth((t - 4.72) / .16)) + .3 * M.smooth((t - 6.0) / .3)), ('s5', lambda t: .30 * M.smooth((t - 8.3) / .4))):
        who, at, F = G[nm]
        X.look_at(F, who, lambda i, at=at: head(at + i / FPS), lambda i, at=at, w=w: w(at + i / FPS), 60)
    bag = np.array([S.BAG_X, .12, -D])

    def her(i):
        t = i / FPS
        lw = lambda n: H(n, int(np.clip((t - G[n][1]) * FPS, 0, len(G[n][2]) - 1)))
        if 2.68 <= t < 3.6:
            return bag
        if 8.95 <= t < 9.46:                              # the shirt
            return lw('s5') - [0, .42, 0]
        return lw('s1' if t < 3.9 else 's3' if t < 7.4 else 's5')
    P = np.array([her(i) for i in range(len(dn))])
    from scipy.ndimage import gaussian_filter1d
    P = gaussian_filter1d(P, 1.6, axis=0, mode='nearest')
    X.look_at(dn, 'dot', lambda i: P[i], lambda i: .34 + .16 * M.smooth((i / FPS - 2.66) / .1) * M.smooth((3.7 - i / FPS) / .2) + .2 * M.smooth((i / FPS - 8.95) / .1) * M.smooth((9.5 - i / FPS) / .1), 60)
    # hands that rest lie on her thighs
    on = lambda sd, t: (M.smooth((2.95 - t) / .15) if sd == 'L' else 1.0) * M.smooth((4.98 - t) / .1) if t < 5 else (M.smooth((t - 7.55) / .3) * M.smooth((9.55 - t) / .1))
    for i, f in enumerate(dn):
        for sd in 'LR':
            w = float(on(sd, i / FPS)) if not (sd == 'L' and 3.9 < i / FPS < 4.99) else float(M.smooth((i / FPS - 4.0) / .3) * M.smooth((4.98 - i / FPS) / .1))
            if w > 0:
                J = BB.joints('dot', f)
                th = J['hip' + sd] * .42 + J['kn' + sd] * .58 + np.array([0, .098, 0])
                BB.reach(f, 'dot', 'arm' + sd, th - BB.unit(J['kn' + sd] - J['hip' + sd]) * .07, w)
                x, y, z = M._limb(J['kn' + sd] - J['hip' + sd] + np.array([0, -.03, 0]), np.cross(J['kn' + sd] - J['hip' + sd], (0, 1.0, 0)) * -BB.SG[sd])
                R = np.stack([x * BB.SG[sd], -np.cross(x * BB.SG[sd], z), z], 1)
                R = R if R[1, 1] > 0 else np.stack([R[:, 0], -R[:, 1], -R[:, 2]], 1)     # palm down
                h = f['R'][BB.B['hand' + sd]]
                f['R'][BB.B['hand' + sd]] = M.expR(M.logR(R @ h.T) * w) @ h
    # she points straight at the bag
    for i, f in enumerate(dn):
        t = i / FPS
        w = M.smooth((t - 2.98) / .12) * M.smooth((4.12 - t) / .18)
        if w > 0:
            J = BB.joints('dot', f)
            d = BB.unit(bag - J['shL'] + [0, .62, .25])
            BB.reach(f, 'dot', 'armL', J['shL'] + d * .455, w, pole=(0, -1, .3))
            d = BB.unit(bag - J['wrL'] + [0, .12, 0])
            x, y, z = M._limb(d, (0, 1, 0))
            R = np.stack([x, -np.cross(x, z), z], 1)
            h = f['R'][BB.B['handL']]
            f['R'][BB.B['handL']] = M.expR(M.logR(R @ h.T) * w) @ h
    for nm, bl in (('s1', [1.2, 2.5]), ('s3', []), ('s5', [8.2, 9.6]), ('all', [.9, 2.62, 5.9, 8.92])):
        who, at, F = G[nm]
        speak(F, who, at)
        blinks(F, at, bl)
        _ALL[nm] = (who, at, M.loosen(who, F))
    return _ALL


# ------------------------------------------------------------------------------------------------ things
def cup(J, full):
    """The mug in his left hand: always upright, whatever he does."""
    n = J['R'][BB.B['handL']] @ np.array([0, -1.0, 0])
    c = J['palmL'] + BB.unit(n * [1, 0, 1] + [0, 1e-6, 0]) * (CUPR + .012) * J['k'] + [0, .042, 0]
    m = BB.Mesh()
    up = np.array([0, 1.0, 0])
    m.tube([c - up * CUPH / 2, c, c + up * CUPH / 2], np.array([.86, .95, 1]) * CUPR, S.CUP, 'shoeL', 20, cap=(False, False))
    th = np.linspace(0, 2 * np.pi, 20, endpoint=False)
    m.grid([[c - up * CUPH / 2 + r * CUPR * .86 * np.array([math.cos(t), 0, math.sin(t)]) for t in th] for r in (1, .02)], BB.dk(S.CUP, .8), 'shoeL')
    m.tube([c + np.array([-CUPR * (.9 + .75 * math.sin(a)), CUPH * .30 * math.cos(a), 0]) for a in np.linspace(.0, math.pi, 9)], np.full(9, .010), S.CUP, 'shoeR', 8)     # the handle
    top = c + up * (CUPH / 2 - (.012 if full else .03))
    m.grid([[top + r * CUPR * .93 * np.array([math.cos(t), 0, math.sin(t)]) for t in th] for r in (1, .02)], S.COFFEE if full else (208, 204, 196), 'patch')
    m.line([c + up * CUPH / 2 + CUPR * np.array([math.cos(t), 0, math.sin(t)]) for t in np.linspace(0, 2 * np.pi, 24)], .8)
    return m, c


def stain(J, k):
    """Coffee down his front, running lower as it soaks in."""
    m = BB.Mesh()
    X_ = np.linspace(-.150, .100, 25)
    lo = .33 - k * (.09 + .055 * np.sin(X_ * 95 + .6) + .09 * np.exp(-((X_ - .02) / .022) ** 2) + .05 * np.exp(-((X_ + .05) / .016) ** 2)) * np.sqrt(np.maximum(0, 1 - ((X_ + .025) / .128) ** 2))
    hi = .33 + k * (.05 + .018 * np.sin(X_ * 120)) * np.sqrt(np.maximum(0, 1 - ((X_ + .025) / .128) ** 2))
    m.grid([[BB.on_body(J, x, a + (b - a) * v, .0265) for x, a, b in zip(X_, lo, hi)] for v in np.linspace(0, 1, 9)], S.COFFEE, 'patch', closed=False)
    m.line([BB.on_body(J, x, a, .028) for x, a in zip(X_, lo)], .5, (74, 42, 24))
    return m


def spill(t):
    """The coffee in the air: out of the cup at the trip, back onto his own chest."""
    a, b = S.TRIP + .10, S.SPLASH + .02
    if not a <= t <= b:
        return []
    _, at, Js = everyone()['s3']
    j0, j1 = Js[int((a - at) * FPS)], Js[int((b - at) * FPS)]
    p, q = cup(j0, True)[1] + [0, .07, 0], BB.on_body(j1, 0, .33, .05)
    u = (t - a) / (b - a)
    out = []
    for i, (dx, dy, r) in enumerate([(0, 0, .026), (.05, .04, .017), (-.05, .05, .019), (.02, .09, .013), (-.09, .0, .013), (.08, -.02, .012)]):
        out.append(RR.ball(p + (q - p) * u + np.array([dx * (.4 + u), dy * (1 - u) + .55 * u * (1 - u) + .05, 0]), r, S.COFFEE))
    return out


def draw_new(img, L, st, t, X_, sole, k):
    """blocks_scene's own slot for a tool on trial: this person, in its picture."""
    from PIL import Image
    who = st['new']
    s = S.shot_of(t)
    nm = 'all' if who == 'dot' else 's1' if s in ('s1', 's2') else s
    _, at, Js = everyone()[nm]
    J = Js[int(np.clip(round((t - at) * FPS), 0, len(Js) - 1))]
    cam = RoomCam(L)
    bg = np.repeat(np.repeat(np.array(img.convert('RGB')), 2, 0), 2, 1).copy()
    BB._shadow(cam, J, bg, (None, 0.0))
    props = []
    if who == 'len':
        props.append(cup(J, t < S.TRIP + .1)[0])
        if t >= S.SPLASH:
            props.append(stain(J, float(M.smooth((t - S.SPLASH + .06) / .5)) if s == 's3' else 1.0))
        props += spill(t) if s == 's3' else []
    out = BB.draw(cam, [J], bg=bg, props=props, line=.85)
    img.paste(Image.fromarray(out).resize(img.size, Image.BOX))


def hook(t, s, people):
    for w in ('len', 'dot'):
        people[w].update(draw=draw_new, new=w)


def on():
    everyone()
    if hook not in S.HOOKS:
        S.HOOKS.append(hook)
    drops = S.drops
    if getattr(drops, '__name__', '') == 'drops':
        S.drops = lambda *a, **k: None                    # the new body throws its own coffee


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['frames']:
        from PIL import Image
        from multiprocessing import get_context
        T = [float(x) for x in a[2:] if x != 'both']
        sz, both = (300, 533), 'both' in a
        im = Image.new('RGB', (sz[0] * len(T), (1 + both) * sz[1]))
        for row in ((1, 0) if both else (0,)):
            if row == 0:
                on()
            with get_context('fork').Pool(4) as po:
                for c, q in enumerate(po.map(S.picture, T)):
                    im.paste(q.resize(sz, Image.LANCZOS), (c * sz[0], row * sz[1]))
        im.save(a[1], quality=88)
    elif a[:1] == ['render']:
        on()
        S.render(a[1], (540, 960) if '--small' in a else (1080, 1920), setup=on)
    else:
        print(__doc__)
