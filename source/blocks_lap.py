#!/usr/bin/env python3
"""MAP  blocks_lap: one person leaping onto a seated person's lap and sitting there (The Patriot Christmas Special, Dec 2026).

  Chair ........... a big padded armchair as solid pieces (seat height, back, arms); tilts as one piece when it rocks
  seated .......... a person sitting in it, feet flat on the floor, hands on its arms (their own bones; nothing stretches)
  lap ............. the place on a seated person's thighs where somebody else's hips rest
  leap_lap ........ the run (a recorded one), the gather, a long split leap that turns in the air, the landing across the lap:
                    the hips' path is a thrown thing's path and ends exactly on the thighs; both bodies, the cushion and the
                    chair give under the weight, then settle
  on_lap .......... the pose sat across a lap, for the talking after it

    python3 source/blocks_lap.py strip OUT.jpg [T0 T1 n]
    python3 source/blocks_lap.py clip OUT.mp4
"""
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import blocks_body as BB                          # noqa: E402
import blocks_moves as M                          # noqa: E402
import blocks_reel as RR                          # noqa: E402
import blocks_extras as X                         # noqa: E402
from blocks_moves import FPS, fit, join, key, move, pose, posed   # noqa: E402

SEAT = .50                                                # the cushion's top when nobody is on it, metres
ARM_H, ARM_X = .74, .40                                   # the chair arms' tops, and how far each is from the middle


def Rz(a):
    return BB.Rz(a)


# ------------------------------------------------------------------------------------------------ the chair
def slab(m, out, z0, z1, col, part='prop', side=None, round_=.02):
    """A flat shape (x, y points, any outline) made z0 to z1 thick, its edge a little rounded."""
    o = np.asarray(out, float)
    c = o.mean(0)
    n = len(o)
    e = np.roll(o, -1, 0) - np.roll(o, 1, 0)
    nr = np.stack([e[:, 1], -e[:, 0]], 1)
    nr /= np.linalg.norm(nr, axis=1, keepdims=True) + 1e-9
    if ((o - c) * nr).sum() < 0:
        nr = -nr
    rg = []
    for z, g in ((z0, round_), (z0 + round_ * .8, 0), (z1 - round_ * .8, 0), (z1, round_)):
        q = o - nr * g
        rg.append(np.column_stack([q, np.full(n, z)]))
    ce = lambda r: np.repeat(r.mean(0)[None], n, 0)
    V = np.array([ce(rg[0])] + rg + [ce(rg[-1])])
    m.grid(V, [col, col, side or col, col, col], part)


def arc(cx, cy, rx, ry, a0, a1, n=14):
    a = np.radians(np.linspace(a0, a1, n))
    return np.column_stack([cx + rx * np.cos(a), cy + ry * np.sin(a)])


def dense(p, d=.05):
    """Points added along straight edges, so a rounded edge stays a line and not a fan."""
    p = np.asarray(p, float)
    out = []
    for a, b in zip(p, np.roll(p, -1, 0)):
        k = max(1, int(np.linalg.norm(b - a) / d))
        out += [a + (b - a) * i / k for i in range(k)]
    return np.array(out)


class Chair:
    """A big red armchair for a grotto. sink: how far the cushion is pressed down; tilt: degrees it rocks to our right."""
    RED, DEEP, GOLD = (176, 34, 40), (138, 24, 32), (206, 162, 72)

    def mesh(self, sink=0.0, tilt=0.0):
        m = BB.Mesh()
        gold, red, deep = self.GOLD, self.RED, self.DEEP
        back = np.vstack([[(-.36, .40)], [(-.40, 1.10)], arc(0, 1.28, .40, .30, 180, 0, 25)[1:-1], [(.40, 1.10)], [(.36, .40)]])
        slab(m, dense(back), -.42, -.33, gold)
        b2 = np.vstack([[(-.30, .44)], [(-.335, 1.10)], arc(0, 1.27, .335, .235, 180, 0, 25)[1:-1], [(.335, 1.10)], [(.30, .44)]])
        slab(m, dense(b2), -.35, -.27, red, 'patch')
        slab(m, dense([(-.38, .20), (.38, .20), (.38, .36), (-.38, .36)]), -.36, .27, gold)              # the frame under the seat
        y = SEAT - sink
        cush = np.vstack([arc(-.27, y - .06, .06, .06, 180, 90, 5), arc(.27, y - .06, .06, .06, 90, 0, 5), [(.33, .36)], [(-.33, .36)]])
        slab(m, dense(cush), -.28, .30, red, 'belt', round_=.035)
        for sg in (-1, 1):
            x = sg * ARM_X
            post = [(x - .035, .20), (x + .035, .20), (x + .035, ARM_H - .06), (x - .035, ARM_H - .06)]
            slab(m, dense(post), .20, .27, gold)
            slab(m, dense(post), -.36, -.29, gold)
            roll = arc(x, ARM_H - .035, .062, .040, 0, 360, 19)[:-1]
            slab(m, roll, -.34, .31, red, 'seat', round_=.02)
            for z in (-.33, .24):
                slab(m, dense([(x - .045 - sg * .03, 0), (x + .045 - sg * .03, 0), (x + .035 - sg * .03, .21), (x - .035 - sg * .03, .21)]), z - .035, z + .035, gold)
        if tilt:
            T = Rz(-tilt)
            p = np.array([ARM_X, 0, 0])
            m.P = [(q - p) @ T.T + p for q in m.P]
        return m


def tilted(f, a):
    """A person carried round with the rocking chair."""
    if abs(a) < 1e-6:
        return f
    T, p = Rz(-a), np.array([ARM_X, 0, 0])
    return dict(f, root=T @ (f['root'] - p) + p, R=T @ f['R'])


# ------------------------------------------------------------------------------------------------ sitting
def hip_rest(who):
    """How far a person's hip joints are above what they sit on."""
    s = BB.CAST[who]
    return .108 * s['size'] * (s['hips'] * .5 + .5)


def thigh_top(J, u, x=0.0):
    """A point on top of a seated person's thighs, u of the way from hips to knees, x (-1 to 1) from their right thigh to their left."""
    a = J['hipL'] * (1 - u) + J['knL'] * u
    b = J['hipR'] * (1 - u) + J['knR'] * u
    w = (x + 1) / 2
    return a * w + b * (1 - w) + np.array([0, (.088 - .018 * u) * J['s']['limb'] * J['k'], 0])


def seated(who, sink=0.0, lean=(-6, -4, 2), head=(4, 0, 0), knees=.17, lift=0.0, arms='rest', twist=0, z=-.10, roll=0):
    """Sitting back in the chair facing us. lift: metres both feet come off the floor."""
    s, k = BB.CAST[who], BB.CAST[who]['size']
    f = pose(root=(0, 0, z), spine=lean, head=head, legL=(80, 2), legR=(80, 2), splay=(9, 9), twist=twist, roll=roll,
             armL=(12, 62), armR=(12, 62), out=(26, 26), g='soft')
    f['root'] = np.array([0, SEAT - sink + hip_rest(who), z])
    for sd in 'LR':
        sg = BB.SG[sd]
        J = BB.joints(who, f)
        a = np.array([sg * knees, (s['ankle'] + s.get('heel', 0)) * k + lift, J['hip' + sd][2] + (s['thigh'] * .98) * k + .02 + lift * .8])
        BB.reach(f, who, 'leg' + sd, a, pole=(sg * .16, 1, .5))
        f['R'][BB.B['foot' + sd]] = BB.Ry(sg * 14) @ BB.Rx(-lift * 160)
        if arms == 'rest':
            BB.reach(f, who, 'arm' + sd, (sg * (ARM_X + .005), ARM_H + .045, .17), pole=(sg * 1.0, -.3, -.6))
            f['R'][BB.B['hand' + sd]] = f['R'][BB.B['farm' + sd]].copy()
    f['floor'] = 0.0
    return f


def on_lap(who, yaw=-56, look=30, lean=(-15, -8, -1), kneel=(80, 72), shins=(6, 16), arms=((22, 74), (16, 62)), nod=2, tilt=0, roll=(5, 9)):
    """Sat across a lap like a small child: hips and legs across, chest and face brought round to us. Its hips are put on the lap by the caller."""
    f = pose(root=(0, .95, 0), yaw=yaw, twist=look, spine=lean, roll=roll, head=(nod, 14, tilt), legL=(kneel[0], shins[0]), legR=(kneel[1] + 12, shins[1]),
             splay=(4, 4), armL=arms[0], armR=arms[1], out=(12, 12), g='soft', footL=18, footR=26)
    return f


def put_hips(f, who, at):
    f['root'] = np.asarray(at, float) + np.array([0, hip_rest(who) * .92, 0])
    return f


# ------------------------------------------------------------------------------------------------ the leap
def spring(t, down=.22, rate=3.2):
    """A blow's give: 0, a quick press to 1, then a few dying bounces to rest at 0."""
    if t <= 0:
        return 0.0
    return (1 - math.exp(-t / .03)) * math.exp(-t / down) * math.cos(2 * math.pi * rate * max(0, t - .03))


def press(t, up=.05):
    return 0.0 if t <= 0 else 1 - math.exp(-t / up)


RUN, AIR = 1.0, .75                                       # seconds of running, seconds in the air


def leap_lap(a='patriot', b='santa0', after=2.4, start=-3.3, peak=.52):
    """a leaps onto b's lap from our left. Returns the two people's frames, the chair for every picture, and the moments."""
    r = RR.across(move('run')).cut(0, RUN + .1)
    g = lambda **k: k
    up = [(0, pose(root=(0, .80, 0), yaw=90, spine=(16, 14, 10), head=(-4,), legL=(46, -34), legR=(-14, -70), armL=(-42, 10), armR=(-30, 24), out=(18, 18), g='soft', footL=6, footR=40)),
          (.13, pose(root=(.3, .90, 0), yaw=84, spine=(6, 0, -8), head=(-10,), legL=(-24, -34), legR=(74, -6), armL=(96, 104), armR=(60, 84), out=(22, 30), g='flat', footL=52, footR=26)),
          (.36, pose(root=(1.0, 1.2, 0), yaw=56, twist=-6, spine=(2, -8, -14), head=(-8, 6, 0), legL=(-62, -78), legR=(88, 72), armL=(120, 124), armR=(104, 96), out=(44, 62), g='flat', footL=60, footR=48)),
          (.52, pose(root=(1.4, 1.2, 0), yaw=2, twist=8, spine=(-4, -4, -6), head=(-2, 6, 0), legL=(38, -12), legR=(80, 48), armL=(104, 112), armR=(96, 100), out=(58, 62), g='flat', footL=46, footR=40)),
          (.13 + AIR, on_lap(a, kneel=(88, 80), shins=(40, 52), arms=((70, 96), (64, 92)), nod=0)),
          (.13 + AIR + .10, on_lap(a, lean=(2, 10, 20), kneel=(72, 64), shins=(-6, 2), arms=((44, 70), (40, 64)), nod=20), 'out'),
          (.13 + AIR + .34, on_lap(a, lean=(-12, -4, 2), kneel=(86, 80), shins=(30, 44), arms=((30, 82), (24, 72)), nod=-4)),
          (.13 + AIR + .62, on_lap(a, shins=(16, 24)))]
    fl = posed(up)
    m = join(r, fl, .16, turn=False)
    n0 = len(r) - 1
    t0 = n0 / FPS + .13                                   # his last foot leaves the floor
    hit = t0 + AIR
    m = m.hold(max(0, hit + after - len(m) / FPS), .8)
    F = fit(a, m, keepoff=False, hands=False)
    n = len(F)
    i0, i1 = int(round(t0 * FPS)), int(round(hit * FPS))
    # the seated one, and the chair, for every picture
    G, chair = [], []
    for i in range(n):
        t = i / FPS - hit
        see = float(np.clip((i / FPS - (t0 - .45)) / .3, 0, 1))        # he sees it coming
        q = spring(t)
        w = press(t, .10)
        sink = .012 + .055 * w + .030 * q
        fold = 30 * spring(t, .26, 1.3) + 7 * w
        nod = 34 * spring(t - .05, .24, 1.5)
        back = 9 * see * (1 - press(t, .04))
        f = seated(b, sink=sink, lean=(-6 + fold * .25 - back * .3, -4 + fold * .8 - back, 2 + fold - back), head=(4 + nod - 6 * see * (t < 0), -34 * see * (t < 0) + 4 * w, -5 * w),
                   lift=.17 * max(0, spring(t - .02, .20, 1.25)), arms='rest', twist=6 * w, roll=(-4 * w, -20 * w))
        G.append(f)
        chair.append((sink, 5.0 * max(0.0, spring(t - .03, .30, 1.15))))
    J = [BB.joints(b, f) for f in G]
    lap = [thigh_top(j, .52, .72) for j in J]
    # his hips: carried by the run, then thrown, then resting on the thighs
    p0 = F[i0]['root'].copy()
    F2 = []
    shift = lap[i1] + [0, hip_rest(a) * .92, 0]
    x0 = start - F[0]['root'][0]
    dist = shift[0] - AIR * 3.1 - p0[0]                   # where the run must start for the leap to land on the lap
    for i in range(n):
        f = F[i]
        if i <= i0:
            f['root'] = f['root'] + [dist, 0, lap[i1][2] * 0 + .55 * (1 - i / max(1, i0)) + .30]
        elif i <= i1:
            u = (i - i0) / (i1 - i0)
            a0 = p0 + [dist, 0, .30]
            f['root'] = a0 * (1 - u) + shift * u + [0, 4 * peak * u * (1 - u), 0]
        else:
            f['root'] = lap[i] + [0, hip_rest(a) * .92 + .055 * max(0, -spring(i / FPS - hit, .18, 2.2)), 0]
        f['floor'] = 0.0
        F2.append(f)
    # the seated one's hands: up in alarm, then round the man in his lap so that he does not slide off
    for i in range(n):
        t = i / FPS - hit
        ja = BB.joints(a, F2[i])
        al = float(np.interp(t, [-.30, -.08, .12, .45], [0, 1, 1, 0]))
        ho = M.smooth(np.interp(t, [.18, .55], [0, 1]))
        for sd in 'LR':
            sg = BB.SG[sd]
            jb = BB.joints(b, G[i])
            up_ = jb['at'](.36) + [sg * .42, .16, .22]
            hold = BB.on_body(ja, .135, .17, .045) if sd == 'L' else ja['knR'] * .72 + ja['hipR'] * .28 + [-.02, .118, .015]
            tgt = jb['wr' + sd] * (1 - al) + up_ * al
            tgt = tgt * (1 - ho) + hold * ho
            if al > 0 or ho > 0:
                BB.reach(G[i], b, 'arm' + sd, tgt, pole=(sg * 1.0, -.6, .1))
                G[i]['R'][BB.B['hand' + sd]] = G[i]['R'][BB.B['farm' + sd]].copy()
    mood = lambda K: M.Move(np.zeros((n, 3)), np.repeat(np.eye(3)[None, None], M.NB, 1).repeat(n, 0)).mood(K).face
    fa = mood([(0, RR.CROSS), (t0 - .1, RR.EFFORT), (t0 + .3, RR.SMILE), (hit, RR.JOY), (hit + 3, RR.JOY)])
    fb = mood([(0, RR.SMILE), (t0 - .4, RR.SMILE), (t0 - .1, RR.FRIGHT), (hit, RR.FRIGHT), (hit + .08, dict(RR.PAIN, mo=1.0, mw=.18, teeth=.3)), (hit + .7, dict(RR.PAIN, mo=.8, mw=.18, teeth=.3)), (hit + 1.3, RR.STRAIN), (hit + 3, RR.STRAIN)])
    for i in range(n):
        F2[i]['face'], G[i]['face'] = dict(BB.FACE, **fa[i]), dict(BB.FACE, **fb[i])
        F2[i], G[i] = tilted(F2[i], chair[i][1]), tilted(G[i], chair[i][1])
    X.look_at(F2, a, lambda j: BB.joints(b, G[j])['H'], lambda j: .55 * M.smooth((j / FPS - hit - .5) / .4), 40)
    return dict(cast=[(a, F2), (b, G)], chair=chair, t0=t0, hit=hit)


BB.CAST['santa0'] = dict(BB.CAST['elder'], wear='jumper', size=.98, wide=1.12, waist=1.45, hips=1.2, belly=.10, limb=1.12, style='beanie', hat=(176, 32, 38), top=(176, 32, 38), legs=(176, 32, 38), shoe=(30, 26, 28),
                         beard=(244, 243, 240), hair=(244, 243, 240), brow=(232, 231, 228), old=1.)       # a stand-in for practice only


def cam(size=(540, 960), tall=3.1, x=-.42, ss=2):
    return BB.Cam((x, 1.25, 7.0), (x, 1.02, 0), tall, size, ss)


def main(a):
    d = leap_lap()
    c = Chair()
    n = len(d['cast'][0][1])
    pr = lambda i: [c.mesh(*d['chair'][i])]
    if a[0] == 'strip':
        from PIL import Image
        t0, t1, k = (float(v) for v in a[2:5]) if len(a) > 4 else (d['t0'] - .5, d['hit'] + 1.6, 12)
        idx = [min(n - 1, int(round(t * FPS))) for t in np.linspace(t0, t1, int(k))]
        Js = [M.loosen(w, F) for w, F in d['cast']]
        C = cam((420, 560), 2.65, -.45)
        ims = [BB.small(M._pic(C, [j[i] for j in Js], pr(i), None), C.ss) for i in idx]
        per = 4
        im = Image.new('RGB', (420 * per, 560 * -(-len(ims) // per)))
        for q, v in enumerate(ims):
            im.paste(v, (q % per * 420, q // per * 560))
        im.save(a[1], quality=88)
        print('off', round(d['t0'], 2), 'lands', round(d['hit'], 2), 'pictures', idx)
    else:
        print(M.play(a[1], d['cast'], cam(), props=pr), 'seconds')


if __name__ == '__main__':
    main(sys.argv[1:]) if len(sys.argv) > 2 else print(__doc__)
