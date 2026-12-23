#!/usr/bin/env python3
"""MAP  blocks_reel: the moves, put together and filmed (building-blocks trial, job C, Dec 2026). A trial: no film uses it.

  fall_flat ....... after a trip: hands out, chest down, legs kicked up, a skid, still (posed; no recording has it)
  MOVES ........... name -> how to make it: (who, move facing the way it goes, notes)
  strip / clip .... a picture strip, or a clip with a camera that follows

    python3 source/blocks_reel.py strip OUT.jpg NAME ...
    python3 source/blocks_reel.py clip OUTDIR NAME ...
                                                                NAME+1: with stretched drawings
    python3 source/blocks_reel.py beside OUT.jpg RECORDINGS_FOLDER NAME ...
"""
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import blocks_body as BB                          # noqa: E402
import blocks_moves as M                          # noqa: E402
from blocks_moves import FPS, fit, join, key, move, pose, posed, turned   # noqa: E402

DOWN = ((0, -.15, 1), (0, -1, 0))                 # a palm flat on the floor, fingers ahead


def going(m):
    """The way a move travels, in degrees (0 towards us, 90 to our right)."""
    v = m.root[-1] - m.root[0]
    return math.degrees(math.atan2(v[0], v[2]))


def ahead(m, i=0):
    """The move set down at the middle, travelling straight ahead (+z)."""
    return m.turn(-going(m)).place(0, 0, i=i)


def fall_flat(z0, speed, lead='L'):
    """Key poses of falling flat, hips at z0 when it starts, speed (m/s) carried in. The foot 'lead' was the one caught."""
    o, a = ('L', 'R') if lead == 'L' else ('R', 'L')
    z = lambda t: z0 + speed * t * (1 - .42 * t)
    P = lambda t, y, **k: (t, y, k)
    A = [
        P(.15, .80, spine=(36, 46, 54), head=20, legL=(-38, -72), legR=(34, -34), armL=(96, 118), armR=(62, 96), out=(26, 30), footL=78, footR=44, g='spread'),
        P(.29, .60, spine=(62, 66, 64), head=16, legL=(-52, -84), legR=(-8, -78), armL=(104, 92), armR=(98, 84), out=(16, 18), footL=80, footR=74, g='spread'),
        P(.40, .37, spine=(82, 76, 66), head=20, legL=(-72, -92), legR=(-58, -88), armL=(92, 34), armR=(88, 30), out=(20, 20), footL=80, footR=74, g='spread'),
        P(.48, .16, spine=(94, 90, 82), head=48, legL=(-92, -146), legR=(-86, -126), armL=(100, 66), armR=(96, 60), out=(44, 44), footL=150, footR=130, g='spread'),
        P(.60, .15, spine=(98, 88, 78), head=70, legL=(-98, -128), legR=(-92, -150), armL=(118, 108), armR=(108, 100), out=(48, 52), footL=135, footR=152, g='spread'),
        P(.76, .13, spine=(92, 91, 90), head=80, legL=(-88, -94), legR=(-90, -100), armL=(126, 122), armR=(116, 118), out=(46, 50), footL=80, footR=88, g='spread'),
    ]
    out = []
    for t, y, k in A:
        if lead == 'R':
            for n in ('leg', 'arm', 'foot'):
                k[n + 'L'], k[n + 'R'] = k[n + 'R'], k[n + 'L']
            k['out'] = k['out'][::-1]
        out.append((t, pose(root=(0, y, z(t)), yaw=0, **k)))
    return out


def trip_fall(run_t=.75, getup=True):
    """Run, catch a foot, two lurching steps, fall flat, lie, get up."""
    r = ahead(move('run'))
    r = join(r, r.cut(0, run_t), .2) if run_t > 0 else r
    st = move('stumble').cut(1.02, 1.62)
    st = st.turn(-st.yaw(0))
    a = join(r, st, .30)
    v = np.linalg.norm((a.root[-1] - a.root[-4])[[0, 2]]) * FPS / 3
    keys = fall_flat(a.root[-1, 2], max(2.2, v), 'L')
    f0 = key(a, len(a) - 1)
    dx = f0['root'][0]
    ks = [(0, f0)] + [(t, dict(F, root=F['root'] + [dx, 0, 0])) for t, F in keys]
    b = posed(ks)
    m = join(a, b, .16, place=False)
    if getup:
        g = move('getup_front').cut(.6, 5.0)
        g = g.turn(-g.yaw(0))
        m = join(m, g.retime([(0, 0), (.5, .75), (4.4, 4.0)]), .5)
    return m


# ------------------------------------------------------------------------------------------------ things
def block(c, size, R=None, col=(176, 128, 84), edge=.8):
    """A box: middle c, size (across, up, deep)."""
    m = BB.Mesh()
    R = np.eye(3) if R is None else R
    h = np.asarray(size, float) / 2
    p = lambda *v: np.asarray(c, float) + R @ (np.array(v) * h)
    for a, tone in ((0, .86), (1, 1.10), (2, 1.0)):
        for s in (-1, 1):
            u, v = [i for i in range(3) if i != a]
            q = []
            for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
                w = [0, 0, 0]
                w[a], w[u], w[v] = s, x, y
                q.append(p(*w))
            m.grid([[q[0], q[1]], [q[3], q[2]]], BB.dk(col, tone), 'prop', closed=False)
            m.line(q + [q[0]], edge)
    return m


def ball(c, r=.05, col=(240, 236, 226)):
    m = BB.Mesh()
    th = np.linspace(0, 2 * np.pi, 16, endpoint=False)
    m.grid([[np.asarray(c, float) + r * np.array([math.cos(t) * math.sin(p), math.cos(p), math.sin(t) * math.sin(p)]) for t in th] for p in np.linspace(.05, math.pi - .05, 9)], col, 'prop')
    return m


def sidebyside(F, who, i0, i1, half, col=(176, 128, 84), size=None, rest=None, after=None, fwd=.03):
    """Hold a box between both hands from picture i0 to i1. Before: where it lies; after: where it is left. -> props(i)."""
    s = size or (half * 2, .34, .34)
    C = {}
    for i in range(i0, i1 + 1):
        J = BB.joints(who, F[i])
        y = math.degrees(math.atan2(*J['R'][BB.B['chest']][[0, 2], 2]))
        R = BB.Ry(y)
        c = (J['palmL'] + J['palmR']) / 2 + R @ np.array([0, 0, fwd])
        C[i] = [c, R]
    # the box moves as one heavy thing: its path is smoothed, and it never dips into the floor
    from scipy.ndimage import gaussian_filter1d
    P = gaussian_filter1d(np.array([C[i][0] for i in range(i0, i1 + 1)]), 1.5, axis=0, mode='nearest')
    for n, i in enumerate(range(i0, i1 + 1)):
        P[n, 1] = max(P[n, 1], s[1] / 2 + .002)
    if rest is not None:
        P[0, 1] = s[1] / 2 + .002
    for n, i in enumerate(range(i0, i1 + 1)):
        R = C[i][1]
        C[i][0] = P[n]
        J = BB.joints(who, F[i])
        for sd, sg in BB.SG.items():
            pal = P[n] + R @ np.array([sg * (half + .012), -s[1] * .18, -fwd])
            BB.reach(F[i], who, 'arm' + sd, pal + (J['wr' + sd] - J['palm' + sd]))
            x, y_, z = M._limb(R @ np.array([0, -.15, 1.0]), R @ np.array([0, 1.0, .15]))
            F[i]['R'][BB.B['hand' + sd]] = np.stack([x * sg, -np.cross(x * sg, z), z], 1)
            F[i]['grip'][sd] = BB.GRIP['flat']
            if i == i0:                                    # the hands come to the box over a third of a second, not in one drawing
                for q in range(1, 9):
                    if i0 - q >= 0:
                        w, f = M.smooth(1 - q / 9), F[i0 - q]
                        BB.reach(f, who, 'arm' + sd, BB.joints(who, F[i0])['wr' + sd], w)
                        h = f['R'][BB.B['hand' + sd]]
                        f['R'][BB.B['hand' + sd]] = M.expR(M.logR(F[i0]['R'][BB.B['hand' + sd]] @ h.T) * w) @ h

    def props(i):
        if i < i0:
            c, R = C[i0]
        elif i > i1:
            c, R = C[i1]
        else:
            c, R = C[i]
        return [block(c, s, R, col)]
    props.C = C
    return props


# ------------------------------------------------------------------------------------------------ the moves
def across(m, x=0.):
    """Set down travelling to our right, the first drawing at x."""
    return m.turn(90 - going(m)).place(x, 0)


CALM = {}
STRAIN = dict(open=.45, squint=.8, brow=-.7, brow_in=-.6, mw=.26, mc=-.04, mo=.25, teeth=1.6)
FRIGHT = dict(open=1.35, brow=1.0, brow_in=.6, mo=.9, mw=.17, teeth=.5)
PAIN = dict(open=.05, squint=1, brow=-.5, brow_in=.7, brow_out=-.5, mo=.45, mw=.25, teeth=1.6, mc=-.05)
DAZED = dict(open=.55, brow=.3, brow_in=.6, mo=.18, mw=.15, looky=.3)
CROSS = dict(open=.75, brow=-.8, brow_in=-.9, brow_out=.4, mc=-.10, mw=.2)
SMILE = dict(open=1., brow=.3, mc=.12, mw=.30)
EFFORT = dict(open=.7, brow=-.6, brow_in=-.7, mo=.3, mw=.22, teeth=1.5)


def stop_dead():
    r = ahead(move('run'))
    m = join(r.cut(0, 1.1), ahead(move('skidstop')).cut(0, 2.3), .2).push(1.15, win=1.2)
    m = m.retime([(0, 0), (1.05, 1.05), (1.75, 1.75), (1.95, 2.25), (3.3, 3.6)])
    return dict(who='tom', m=across(m).mood([(0, EFFORT), (1.1, EFFORT), (1.5, FRIGHT), (2.4, FRIGHT), (2.9, DAZED)]).hands('fist', 'fist'), tall=2.3)


def trip():
    m = across(trip_fall())
    return dict(who='grey', m=m.mood([(0, CALM), (1.75, CALM), (1.95, FRIGHT), (2.5, FRIGHT), (2.62, PAIN), (3.6, PAIN), (4.6, DAZED), (6.2, DAZED), (6.8, CROSS)]), tall=2.8)


def get_up():
    g = move('getup_side').cut(.2, 4.2)
    g = g.turn(90 - g.yaw(len(g) - 1)).place(0, 0)
    return dict(who='nell', m=g.mood([(0, dict(open=.05, mo=.05)), (1.2, dict(open=.05)), (1.6, DAZED), (4, DAZED)]), tall=2.2, stay=True)


def climb():
    """Over a wall as high as the chest: hands on top, up on one knee, the other leg across, drop, land (posed)."""
    h, wz = 1.02, .62                                     # its height, and how far ahead of the start it is
    top = lambda x, dz=0.: np.array([x, h + .025, wz + dz])
    P = [
        (0.0, pose(root=(0, .93, .02), spine=(4, 6, 8), legL=(16, 4), legR=(-10, -22), armL=(40, 74), armR=(30, 66), footR=20)),
        (.28, pose(root=(0, .86, .20), spine=(10, 18, 24), head=(-6,), legL=(38, -8), legR=(-6, -40), footR=30, handL=top(.24, -.07), handR=top(-.24, -.07), palmL=DOWN, palmR=DOWN, g='flat')),
        (.46, pose(root=(0, .70, .22), spine=(18, 30, 34), head=(-16,), legL=(52, -26), legR=(20, -58), footL=10, footR=36, handL=top(.24, -.07), handR=top(-.24, -.07), palmL=DOWN, palmR=DOWN, g='flat'), 'out'),
        (.66, pose(root=(0, 1.16, .30), spine=(20, 28, 34), head=(4,), legL=(2, -30), legR=(-10, -34), footL=56, footR=60, handL=top(.24, -.05), handR=top(-.24, -.05), palmL=DOWN, palmR=DOWN, g='flat'), 'in'),
        (.92, pose(root=(-.04, 1.40, .42), spine=(44, 48, 46), head=(22,), roll=(10, 4), legL=(112, 4), legR=(-16, -46), splay=(26, 6), footL=20, footR=64, handL=top(.30, .02), handR=top(-.24, 0), palmL=DOWN, palmR=DOWN, g='flat')),
        (1.12, pose(root=(-.02, 1.38, .60), spine=(52, 56, 52), head=(26,), yaw=-14, legL=(104, -20), legR=(20, -88), splay=(20, 10), footL=20, footR=70, handL=top(.30, .06), handR=top(-.20, .10), palmL=DOWN, palmR=DOWN, g='flat')),
        (1.34, pose(root=(.0, 1.36, .84), spine=(38, 44, 44), head=(30,), yaw=-8, legL=(46, 8), legR=(98, -8), splay=(10, 14), footL=30, footR=26, handL=top(.28, .08), handR=top(-.22, .10), palmL=DOWN, palmR=DOWN, g='flat')),
        (1.52, pose(root=(0, 1.18, 1.10), spine=(12, 18, 22), head=(30,), legL=(34, 4), legR=(44, 8), armL=(-38, -20), armR=(-34, -14), out=(34, 34), footL=26, footR=22, handL=top(.26, .08), handR=None, g='spread'), 'line'),
        (1.66, pose(root=(0, .93, 1.30), spine=(10, 14, 18), head=(26,), legL=(26, -2), legR=(34, 4), armL=(20, 60), armR=(24, 66), out=(46, 46), footL=14, footR=10, g='spread'), 'in'),
        (1.82, pose(root=(0, .52, 1.42), spine=(38, 44, 46), head=(22,), legL=(84, -44), legR=(80, -48), armL=(48, 70), armR=(44, 70), out=(40, 40), footL=6, footR=8, g='spread'), 'out'),
        (2.02, pose(root=(0, .56, 1.44), spine=(34, 40, 40), head=(10,), legL=(80, -40), legR=(76, -44), armL=(40, 62), armR=(36, 60), out=(30, 30))),
        (2.42, pose(root=(0, .93, 1.50), spine=(2, 4, 6), head=(0,), legL=(6, -4), legR=(4, -8), armL=(6, 24), armR=(6, 20))),
        (2.9, pose(root=(0, .94, 1.50), spine=(0, 0, 2), head=(0,), legL=(4, -3), legR=(3, -5), armL=(3, 14), armR=(3, 12)))]
    walk = ahead(move('walk')).cut(.1, 1.6)
    b = posed(P)
    m = join(walk, b, .3)
    x0 = walk.root[-1, 2] - 0 + 0
    m = m.turn(90, about=(0, 0, 0))
    wx = x0 + wz - P[0][1]['root'][2]
    wall = block((wx, h / 2, 0), (.16, h, 1.6), col=(170, 104, 82))
    return dict(who='tall', m=m.mood([(0, CALM), (1.5, CROSS), (1.9, EFFORT), (3.0, EFFORT), (3.25, FRIGHT), (3.6, SMILE)]), tall=2.6, props=lambda i: [wall], plant=.45, wall=(wx, h))


def throw():
    from blocks_extras import calm_hands
    m = calm_hands(move('pitch').cut(1.9, 4.6), 2.5)
    v = m.cut(1.0, 1.7)
    m = m.turn(90 - going(v)).place(0, 0)
    m = m.retime([(0, 0), (.95, 1.0), (1.15, 1.35), (1.75, 1.90), (2.7, 3.1)])
    d = dict(who='tom', m=m.mood([(0, CROSS), (1.2, CROSS), (1.6, EFFORT), (2.0, EFFORT), (2.6, SMILE)]).hands('soft', [(0, 'grab'), (1.62, 'grab'), (1.75, 'spread')]), tall=2.5)

    def props(F, who):
        P = [BB.joints(who, f)['palmR'] for f in F]
        sp = [float((P[min(i + 1, len(P) - 1)] - P[i])[0]) for i in range(len(P))]
        k = int(np.argmax(sp))
        v = np.array([17.0, 1.2, 0])
        return lambda i: [ball(P[i] + [0, 0, 0] if i <= k else P[k] + v * (i - k) / FPS - [0, 4.9 * ((i - k) / FPS) ** 2, 0])]
    d['make'] = props
    return d


def spin():
    from blocks_extras import calm_hands
    m = calm_hands(move('spin'), 3)
    m = m.turn(20 - m.yaw(0)).place(0, 0).push(1.1, win=1.0)
    m = m.retime([(0, 0), (.35, .5), (1.35, 1.35), (1.9, 2.1)]).hold(.5)
    return dict(who='rose', m=m.mood([(0, SMILE)]), tall=2.3, yaw=0)


def heavy():
    """A crate too heavy for him: grip, a held strain, up in stages, then he leans back under it, shaking."""
    a = move('lift').cut(.35, 1.75)
    a = a.turn(66 - a.yaw(0)).place(0, 0)
    m = a.retime([(0, 0), (.42, .5), (.60, .95), (.72, 1.7), (.90, 2.2), (1.02, 2.6), (1.16, 2.95), (1.28, 3.5), (1.34, 4.2)])
    sh = lambda t: math.sin(t * 36) * float(np.interp(t, [1.0, 1.3, 4.2], [0, 1, 1.3]))
    e = lambda t: float(np.interp(t, [.9, 1.6, 2.4, 3.2, 4.2], [0, .5, .7, 1.2, 1.5]))
    m = m.add('pelvis', lambda t: (-5 * e(t) * (t > 2.0) * min(1, (t - 2.0) if t > 2 else 0), 0, 0))
    m = m.add('abdomen', lambda t: (-8 * e(t) + sh(t) * .6, 0, sh(t + .7) * .5)).add('head', lambda t: (-8 * e(t) + sh(t), 0, 0))
    d = dict(who='big', m=m.mood([(0, CALM), (.8, CROSS), (1.1, STRAIN), (4.2, STRAIN)]), tall=2.3, stay=True)
    d['make'] = lambda F, who: sidebyside(F, who, int(.82 * FPS), len(F) - 1, .25, size=(.52, .40, .40), rest=1, fwd=.10, col=(186, 142, 92))
    return d


def hit_back(power=1.0, travel=1.6):
    """A blow to the face from our right: the head goes first, then the shoulders, then the feet must catch up."""
    b = move('backstep').cut(0, 2.4)
    b = b.turn(-going(b) + 180).place(0, 0)               # facing +z, travelling -z
    b = b.push(1.45, bones=('thighL', 'thighR', 'shinL', 'shinR'))
    b.root[:, 2] *= travel
    b.root[:, 1] -= .05
    idle = posed([(0, key(b, 0)), (.45, key(b, 0))])
    s = b.retime([(0, 0), (.5, .20), (1.5, .72), (2.0, 1.15), (2.35, 1.8)]).add('pelvis', lambda t: (-11 * math.exp(-t / .6) * min(1, t / .1), 0, 0))
    m = join(idle, s, .15)
    h = .45
    k = lambda t, up, down: 0.0 if t < h else power * (1 - math.exp(-(t - h) / up)) * math.exp(-max(0, t - h) / down)
    m = m.add('abdomen', lambda t: (-20 * k(t, .05, .55), 0, 6 * k(t, .05, .5)))
    m = m.add('chest', lambda t: (-16 * k(t, .06, .45), -26 * k(t, .06, .35), 0))
    m = m.add('neck', lambda t: (-24 * k(t, .025, .30), -18 * k(t, .025, .25), 0))
    m = m.add('head', lambda t: (-22 * k(t, .02, .28) + 9 * k(t - .35, .1, .3), -28 * k(t, .02, .25), 9 * math.sin(max(0, t - 1.4) * 14) * k(t - .9, .1, .3)))
    wind = lambda t: float(np.interp(t, [h, h + .12, h + .5, h + 1.0, h + 1.5], [0, 1, .9, .45, 0])) * power
    for sd, sg, ph in (('L', 1, 0), ('R', -1, 1.4)):
        m = m.add('uarm' + sd, lambda t, sg=sg, ph=ph: (0, sg * -46 * wind(t) * math.cos((t - h) * 7.5 + ph), sg * (62 + 26 * math.sin((t - h) * 7.5 + ph)) * wind(t)))
        m = m.add('farm' + sd, lambda t, sg=sg: (0, sg * -14 * wind(t - .06), sg * 10 * wind(t - .08)))
    return m


def nose_of(who, f, d=(0, 0, 0)):
    J = BB.joints(who, f)
    if J['s'].get('face'):
        return BB.on_head(J, (0, 62, 74)) + J['R'][BB.B['head']] @ np.asarray(d) * J['k']
    return J['H'] + J['R'][BB.B['head']] @ (np.array([0, -.03, .16 * J['s']['head']]) + d) * J['k']


def flight(F, who, path, r=.11, col=(236, 120, 52)):
    """A ball along path [(seconds, point or None: this person's nose then)], falling in an arc between them."""
    ks = [(t, np.asarray(nose_of(who, F[int(t * FPS)], (0, 0, r * .8)) if p is None else p, float)) for t, p in path]

    def at(i):
        t = i / FPS
        for (a, p), (b, q) in zip(ks, ks[1:]):
            if a <= t <= b:
                u = (t - a) / (b - a)
                return [ball(p + (q - p) * u + np.array([0, 4.9 * (b - a) ** 2 * u * (1 - u), 0]), r, col)]
        return []
    return at


def stagger():
    """A football in the face: the head goes, he reels back, catches his balance on wide feet and holds his nose."""
    h = hit_back().cut(0, 1.75).turn(90)
    st = lambda s, y=.86, l=0: pose(root=(0, y, -.02 * s), spine=(2 + 2 * l, 8 + 4 * l, 14 + 6 * l), head=(12 + 8 * l, 12 * s, 6 * s), roll=(2 * s, 4 * s), legL=(24, -10), legR=(-22, -34), splay=(8, 8), armL=(18, 40), armR=(30, 118, -30), out=(34, 18), gL='spread', gR='soft', footR=12)
    y0 = h.yaw(-1)
    e = posed([(0, st(1)), (.35, st(-1, .84, 1)), (.70, st(1, .85)), (1.05, st(-.5, .86, 1)), (1.6, st(0, .865))])
    m = join(h, e, .34)

    def make(F, who):
        n = len(F)
        for i in range(n):                                 # the hand comes up to the nose and stays
            w = M.smooth((i / FPS - 1.45) / .30)
            if w > 0:
                q = nose_of(who, F[i], (-.02, -.07, .03))
                J = BB.joints(who, F[i])
                BB.reach(F[i], who, 'armR', q + (J['wrR'] - J['palmR']), w)
        X = F[0]['root'][0]
        z = F[0]['root'][2]
        return flight(F, who, [(.05, (X + 3.6, 1.35, z)), (.46, None), (1.05, (X + 1.7, .11, z + .5)), (1.6, (X + 2.9, .11, z + .8))])
    return dict(who='big', m=m.mood([(0, SMILE), (.38, SMILE), (.47, PAIN), (1.0, PAIN), (1.3, FRIGHT), (1.9, PAIN), (3.4, PAIN)]).hands([(0, 'loose'), (.45, 'loose'), (.6, 'spread'), (3, 'spread')], [(0, 'loose'), (.45, 'loose'), (.6, 'spread'), (1.5, 'spread'), (1.75, 'soft')]), tall=2.4, make=make, noise=[(.46, 'slap'), (.46, 'thud'), (1.05, 'step')])


def dive():
    r = ahead(move('run'))
    m = across(join(r.cut(0, .9), ahead(move('diveroll')), .2))
    return dict(who='tom', m=m.mood([(0, EFFORT)]), tall=2.3)


def leap():
    r = ahead(move('run'))
    m = across(join(r.cut(0, .7), ahead(move('jumpover')), .2)).push(1.1, win=1.)
    return dict(who='nell', m=m.mood([(0, EFFORT), (1.0, EFFORT), (1.3, dict(FRIGHT, mc=.1)), (1.9, SMILE)]), tall=2.6, make=hurdle)


def hurdle(F, who):
    J = [BB.joints(who, f) for f in F]
    k = int(np.argmax([min(j['ballL'][1], j['ballR'][1]) for j in J]))
    b = block((J[k]['P'][0], .24, 0), (.36, .48, 1.3), col=(150, 160, 120))
    return lambda i: [b]


def kick():
    m = move('kick').cut(.45, 2.2)
    m = m.turn(90 - m.yaw(0)).place(0, 0)
    return dict(who='nell', m=m.mood([(0, CROSS), (.8, EFFORT), (1.4, CROSS)]).hands('fist', 'fist'), tall=2.4)


def sit_down_hard(z0, x0=0.):
    """Backwards off the feet: seat first, roll back, legs up, then flat (posed, facing +z, falling to -z)."""
    q = lambda t, y, z, **k: (t, pose(root=(x0, y, z0 + z), **k))
    return [
        q(.15, .70, -.20, spine=(12, 22, 30), head=(24,), legL=(48, -14), legR=(66, 24), armL=(86, 104), armR=(80, 100), out=(26, 26), footL=-6, footR=-24, g='spread'),
        q(.28, .14, -.46, spine=(-24, 0, 14), head=(34,), legL=(82, 22), legR=(94, 52), armL=(64, 96), armR=(58, 92), out=(38, 38), footL=-30, footR=-50, g='spread') + ('in',),
        q(.42, .15, -.60, spine=(-66, -50, -34), head=(-4,), legL=(116, 74), legR=(128, 98), armL=(24, 40), armR=(20, 36), out=(62, 62), footL=-70, footR=-90, g='spread'),
        q(.56, .16, -.68, spine=(-90, -88, -84), head=(-70,), legL=(142, 104), legR=(152, 128), armL=(12, 16), armR=(10, 14), out=(74, 74), footL=-96, footR=-112, g='spread'),
        q(.74, .13, -.70, spine=(-88, -90, -90), head=(-92,), legL=(118, 58), legR=(126, 80), armL=(4, 6), armR=(4, 8), out=(70, 70), footL=-50, footR=-70, g='spread'),
        q(.95, .13, -.70, spine=(-90, -90, -90), head=(-86,), legL=(116, 34), legR=(122, 40), armL=(2, 6), armR=(2, 6), out=(56, 58), footL=0, footR=0)]


def back_down(a):
    """a, then falling back onto the seat and flat out."""
    f0 = key(a, len(a) - 1)
    y = a.yaw(-1)
    ks = [(0, f0)] + [(k[0], turned(k[1], y, f0['root'][0], f0['root'][2])) + tuple(k[2:]) for k in sit_down_hard(0)]
    return join(a, posed(ks), .16, place=False)


def sit_up_stand(a):
    """From flat on the back: up on the elbows, sits, tucks a foot, pushes off the floor, rises, sways (posed, the way it lies)."""
    f0 = key(a, len(a) - 1)
    f = lambda z, y=0.: (.0, .085 + y, z)
    L, R = (.12, .085, .42), (-.12, .085, .40)
    P = lambda t, y, z, *e, **k: (t, pose(root=(0, y, z), **k)) + e
    ks = [P(.45, .14, 0, spine=(-68, -46, -28), head=(-6,), anL=L, anR=R, handL=(.30, .05, -.38), handR=(-.30, .05, -.36), g='flat'),
          P(.95, .145, .0, spine=(-22, 0, 18), head=(26,), anL=L, anR=R, handL=(.30, .04, -.24), handR=(-.32, .04, -.22), g='flat'),
          P(1.30, .15, .01, spine=(-18, 4, 22), head=(30, 0, 6), anL=L, anR=R, handL=(.30, .04, -.22), handR=(-.32, .04, -.20), g='flat'),
          P(1.65, .30, .10, spine=(16, 30, 36), head=(16,), roll=(-6, -8), anL=L, anR=(-.13, .13, .12), footR=34, handR=(-.36, .04, -.05), armL=(60, 84), gR='flat'),
          P(1.95, .46, .24, spine=(34, 42, 44), head=(12,), anL=L, anR=(-.13, .14, .10), footR=38, handR=(-.30, .06, .16), armL=(58, 74), gR='flat'),
          P(2.35, .74, .30, spine=(34, 40, 40), head=(16,), anL=L, anR=(-.13, .12, .14), footR=26, armL=(48, 50), armR=(44, 46), out=(12, 12)),
          P(2.80, .915, .30, spine=(4, 8, 10), head=(10, 0, 6), anL=L, anR=(-.13, .09, .18), footR=4, armL=(8, 26), armR=(6, 24), out=(18, 18)),
          P(3.15, .915, .29, spine=(-2, -1, 2), roll=(3, 4), head=(6, 0, -6), anL=L, anR=(-.13, .085, .18), armL=(2, 18), armR=(4, 20), out=(14, 16)),
          P(3.7, .92, .30, spine=(2, 3, 5), head=(6,), anL=L, anR=(-.13, .085, .18), armL=(4, 18), armR=(4, 18), out=(10, 10))]
    y = a.yaw(-1)
    ks = [(0, f0)] + [(k[0], turned(k[1], y, f0['root'][0], f0['root'][2])) + tuple(k[2:]) for k in ks]
    return join(a, posed(ks), .16, place=False)


def sequence_ball():
    """Run, skid to a stop, throw a ball at something; it comes straight back: hit, stagger, down hard, get up."""
    a = stop_dead()['m']
    a = a.cut(0, 3.3)
    from blocks_extras import calm_hands
    p = calm_hands(move('pitch').cut(2.3, 4.3), 2.5)
    p = p.turn(90 - going(p.cut(.6, 1.3)))
    m = join(a, p.retime([(0, 0), (.55, .6), (.75, .95), (1.35, 1.5), (2.0, 2.3)]), .4, turn=False)
    t1 = len(m) / FPS
    hb = hit_back().cut(.40, 1.75)
    hb = hb.turn(90 - hb.yaw(0))
    m = join(m, hb, .30, turn=False)
    t2 = len(m) / FPS
    m = back_down(m)
    t3 = len(m) / FPS
    m = m.hold(.5)
    m = sit_up_stand(m)

    def make(F, who):
        """The ball: in her hand, thrown at a wall, straight back into her face, away along the floor."""
        P = np.array([BB.joints(who, f)['palmR'] for f in F])
        i1 = int(t1 * FPS)
        a0 = i1 - int(1.6 * FPS)
        k = a0 + int(np.argmax(np.gradient(P[a0:i1, 0])))
        hit = t1 + .10
        wx = P[k, 0] + 1.9
        go = P[k]
        fl = flight(F, who, [(k / FPS, go), (k / FPS + .16, (wx - .1, 1.75, go[2])), (max(hit, k / FPS + .36), None), (hit + .55, (go[0] + .9, .1, .5)), (hit + 1.6, (go[0] + 1.7, .1, .9))], r=.095)
        w = block((wx + .08, 1.05, 0), (.16, 2.1, 1.5), col=(170, 104, 82))
        make.at = (k / FPS, hit)
        return lambda i: [w] + ([ball(P[i] + [0, .03, 0], .095, (236, 120, 52))] if a0 - 14 <= i < k else fl(i))
    return dict(who='nell', m=m, t=(t1, t2, t3), tall=2.4, make=make)


def walking(yaw, who='tom', name='walk'):
    w = ahead(move(name))
    c = w.cut(.3, 2.5)
    m = join(c, c, .3).turn(yaw).place(0, 0).plain()
    return dict(who=who, m=m.mood([(0, dict(mc=.08))]), tall=2.2, yaw=0, travel=True, tracks=True)


def chair(x, z, yaw=0, h=.46, col=(150, 104, 66)):
    R = BB.Ry(yaw)
    p = lambda a, b, c: np.array([x, 0, z]) + R @ np.array([a, b, c])
    out = [block(p(0, h - .03, 0), (.46, .05, .44), R, col), block(p(0, h + .30, -.21), (.46, .30, .04), R, col)]
    for a in (-.2, .2):
        out += [block(p(a, (h - .05) / 2, .18), (.04, h - .05, .04), R, col), block(p(a, (h + .40) / 2, -.20), (.04, h + .40, .04), R, col)]
    return out


def sit():
    m = move('sitdown').cut(.1, 6.1)
    k = int(np.argmin(m.root[:, 1]))
    m = m.cut(max(0, k / FPS - 1.7), min(6.0, k / FPS + 2.2))
    m = m.turn(58 - m.yaw(0)).place(0, 0)

    def make(F, who):
        J = [BB.joints(who, f) for f in F]
        k = int(np.argmin([j['P'][1] for j in J]))
        P = J[k]['P']
        y = math.degrees(math.atan2(*J[k]['R'][BB.B['pelvis']][[0, 2], 2]))
        c = chair(P[0], P[2], y, max(.3, P[1] - .115 * J[k]['k']))
        return lambda i: c
    return dict(who='elder', m=m.mood([(0, CALM), (1.2, dict(DAZED, mo=.1)), (2.2, dict(mc=.08, open=.8))]), tall=2.2, stay=True, make=make)


def point():
    a = move('sitstand').cut(0, .1)
    b = key(a, 0)
    f = lambda **k: pose(root=(0, .94, 0), legL=(4, -2), legR=(-2, -8), **k)
    ks = [(0, f(armL=(4, 16), armR=(2, 14))), (.5, f(armL=(4, 16), armR=(2, 14))),
          (.72, pose(root=(.03, .91, -.05), spine=(0, -4, -8), twist=-26, head=(4, 10), legL=(6, -6), legR=(-4, -14), armL=(8, 30), armR=(-24, 62), out=(12, 26), gR='fist')),
          (.90, pose(root=(-.02, .93, .10), spine=(5, 8, 10), twist=30, head=(-4, -16), legL=(16, 2), legR=(-14, -26), armL=(-10, 12), armR=(94, 92), out=(14, 4), gR='point', footR=16), 'in'),
          (1.02, pose(root=(-.02, .925, .12), spine=(6, 10, 13), twist=34, head=(-4, -18), legL=(17, 0), legR=(-15, -28), armL=(-14, 10), armR=(97, 95), out=(16, 2), gR='point', footR=18), 'out'),
          (1.25, pose(root=(-.02, .93, .10), spine=(5, 8, 9), twist=29, head=(-3, -15), legL=(16, 2), legR=(-14, -26), armL=(-10, 14), armR=(92, 90), out=(14, 4), gR='point', footR=16)),
          (2.1, pose(root=(-.02, .93, .10), spine=(5, 7, 8), twist=28, head=(-3, -14), legL=(16, 2), legR=(-14, -26), armL=(-9, 14), armR=(91, 89), out=(14, 4), gR='point', footR=16))]
    m = posed(ks).turn(52)
    return dict(who='grey', m=m.mood([(0, CALM), (.6, CROSS), (.95, dict(CROSS, mo=.7, teeth=1)), (1.7, dict(CROSS, mo=.5, teeth=1)), (2.0, CROSS)]), tall=2.2, stay=True)


SAD = dict(open=.55, brow=.1, brow_in=1.0, brow_out=-.8, mc=-.14, mw=.18, looky=-.6)
JOY = dict(open=1.05, brow=.7, mc=.16, mw=.33, mo=.55, teeth=1.3)
LAUGH = dict(open=.06, squint=1, brow=.5, mc=.16, mw=.34, mo=.8, teeth=1.3)
FURY = dict(open=.85, brow=-1.0, brow_in=-1.3, brow_out=.7, mo=.75, mw=.27, teeth=1.7, mc=-.06)
SLY = dict(open=.62, squint=.4, brow=-.2, brow_in=-.5, brow_out=.5, mc=.12, mw=.26, skew=.8)


def feel_sad():
    m = move('sad').cut(1.2, 6.2)
    return dict(who='grey', m=m.turn(38 - m.yaw(40)).place(0, 0).push(1.15, win=2).mood([(0, SAD)]), tall=2.2, yaw=0, travel=True)


def feel_joy():
    m = move('joy').cut(1.1, 4.6)
    return dict(who='nell', m=m.turn(30 - m.yaw(0)).place(0, 0).push(1.15, win=1).mood([(0, SMILE), (.3, JOY), (3.4, JOY)]).hands('spread', 'spread'), tall=2.5, yaw=0, travel=True)


def feel_fear():
    m = move('fear').cut(5.6, 9.0)
    m = m.turn(25 - m.yaw(40)).place(0, 0)
    n = lambda t: math.sin(t * 52) * 1.1
    return dict(who='tom', m=m.add('chest', lambda t: (0, n(t), 0)).add('head', lambda t: (0, n(t + .3), 0)).mood([(0, FRIGHT), (1, dict(FRIGHT, mo=.45, teeth=1.6, mw=.26, mc=-.08)), (3, dict(FRIGHT, mo=.4, teeth=1.6, mw=.26, mc=-.08))]).hands('spread', 'spread'), tall=2.3, yaw=0, travel=True)


def feel_laugh():
    """Holding his belly, folded over, a slapped knee, up again pointing at what is so funny, helpless."""
    m = move('laugh2').cut(.35, 5.0).push(1.15, win=2)
    m = m.turn(38 - m.yaw(10)).place(0, 0)
    ha = lambda t: abs(math.sin(t * 2 * math.pi * 2.3))    # ha, ha, ha: about four and a half a second
    amp = lambda t: float(np.interp(t, [0, .5, 1, 4.6], [.3, 1, 1, .8]))
    m = m.add('abdomen', lambda t: (3.5 * ha(t) * amp(t), 0, 0)).add('chest', lambda t: (5 * ha(t) * amp(t), 0, 0)).add('head', lambda t: (-9 * ha(t + .05) * amp(t) - 8, 0, 0))
    m.root[:, 1] -= [.014 * ha(i / FPS) * amp(i / FPS) for i in range(len(m))]
    m = m.mood([(0, SMILE), (.3, LAUGH), (4.7, LAUGH)]).hands('soft', [(0, 'soft'), (.75, 'flat'), (1.7, 'flat'), (2.0, 'point'), (3.1, 'point'), (3.4, 'soft')])

    def make(F, who):
        for i, f in enumerate(F):
            J = BB.joints(who, f)
            belly = BB.on_body(J, .03, .17, .05)
            BB.reach(f, who, 'armL', belly, M.smooth((i / FPS - .1) / .4), pole=J['R'][BB.B['chest']] @ np.array([1, -.4, .1]))
            u = i / FPS
            slap = max(0, 1 - abs(u - 1.0) / .14, 1 - abs(u - 1.45) / .14)
            if slap > 0:
                BB.reach(f, who, 'armR', J['knR'] + np.array([0, .10, 0]) + J['R'][BB.B['pelvis']] @ np.array([-.02, 0, .03]), M.smooth(slap))
        return None
    return dict(who='big', m=m, tall=2.4, yaw=0, travel=True, make=make)


def feel_sly():
    m = move('sneak').cut(1.2, 6.4)
    return dict(who='elder', m=m.turn(62 - m.yaw(30)).place(0, 0).mood([(0, SLY), (2, dict(SLY, lookx=.9)), (3.5, SLY)]).hands('soft', 'soft'), tall=2.1, yaw=0, travel=True)


def feel_fury():
    """Fists dragged up, then both slammed down with a stamp, twice; then he leans in and shakes one (posed)."""
    up = lambda s=1: pose(root=(.03, .93, -.04), spine=(-3, -8, -12), head=(-10, 0, 5 * s), twist=8 * s, legL=(12, -8), legR=(38, -30), armL=(128, 196, 10), armR=(122, 190, 10), out=(36, 36), g='fist')
    dn = lambda s=1: pose(root=(0, .84, .06), spine=(14, 24, 32), head=(6, 0, -5 * s), twist=-8 * s, legL=(26, -18), legR=(16, -30), armL=(26, 60, 10), armR=(26, 60, 10), out=(32, 32), g='fist')
    st = pose(root=(0, .94, 0), spine=(2, 4, 6), legL=(5, -3), legR=(4, -6), armL=(2, 40), armR=(2, 40), out=(20, 20), g='fist')
    sh = lambda s: pose(root=(.0, .88, .12), spine=(10, 18, 24), head=(-6, 0, 4 * s), twist=16, legL=(4, -26), legR=(30, 0), armL=(-22, 24), armR=(66 + 7 * s, 118 + 16 * s), out=(26, 14), g='fist')
    ks = [(0, st), (.35, st), (.62, up()), (.72, up()), (.84, dn(), 'in'), (1.02, dn()), (1.30, up(-1)), (1.38, up(-1)), (1.50, dn(-1), 'in'), (1.72, dn(-1)), (2.05, sh(1))] + [(2.05 + .15 * (i + 1), sh((-1) ** (i + 1))) for i in range(7)]
    m = posed(ks).turn(24)
    return dict(who='slim', m=m.mood([(0, CROSS), (.5, CROSS), (.7, FURY), (3.2, FURY)]), tall=2.3, yaw=0, travel=True)


FEELINGS = dict(sad=feel_sad, joy=feel_joy, fear=feel_fear, laugh=feel_laugh, sly=feel_sly, fury=feel_fury)
MOVES = dict(FEELINGS, walk_side=lambda: walking(90), walk_34=lambda: walking(42, 'nell'), walk_front=lambda: walking(0, 'tall'), walk_back=lambda: walking(205, 'rose'), sit=sit, point=point,
             stop=stop_dead, trip=trip, getup=get_up, climb=climb, throw=throw, spin=spin, heavy=heavy, stagger=stagger, dive=dive, leap=leap, kick=kick, ball=sequence_ball)


def ready(name, who=None):
    d = MOVES[name]()
    d['who'] = who or d['who']
    who, m = d['who'], d['m']
    F = fit(who, m, speed=d.get('plant', .55))
    if d.get('tracks'):
        F = M.tracks(who, F)
    pr = d['make'](F, who) if 'make' in d else d.get('props')
    return d, who, m, F, pr


def falls_of(who, F):
    """Pictures where the body hits the floor: the hips or the chest come down fast and stop."""
    J = [BB.joints(who, f) for f in F]
    y = np.array([min(j['P'][1], j['at'](.33)[1]) for j in J])
    v = np.gradient(y) * FPS
    out = []
    for i in range(2, len(y) - 2):
        if y[i] < .24 and v[max(0, i - 4):i].min(initial=0) < -1.1 and v[i] > -.6 and (not out or i - out[-1] > FPS):
            out.append(i)
    return out, J


def dressed(d, who, m, F, pr, stretched=0.0, name=None):
    """Dust where a body lands, a sound for every step, landing and blow, stretched drawings if asked: (Js, props, WAV)."""
    import blocks_extras as X
    hits, J = falls_of(who, F)
    Js = M.loosen(who, F)
    if stretched:
        Js = X.stretch(Js, 2, stretched, [h + h % 2 for h in hits])
    ps = [pr] + [X.dust(J[h]['at'](.2) * [1, 0, 1], h, 8, .09) for h in hits]
    S = X.Sounds(len(F) / FPS)
    if getattr(m, 'contacts', None):
        S.feet(m.contacts)
    for h in hits:
        S.thud(h / FPS, 1.2, 62).scuff(h / FPS + .06, .3)
    for t, kind in d.get('noise', ()):
        getattr(S, kind)(t)
    wav = S.write(f'/tmp/blocks_sound_{os.getpid()}.wav')
    return Js, (X.both(*ps) if any(ps) else None), wav


def cams(d, F, size, ss=2):
    """Follows the middle of the whole person, heads, hands and feet, so that one lying down is not cut off."""
    from scipy.ndimage import gaussian_filter1d
    X = np.array([f['root'] for f in F])
    for i, f in enumerate(F):
        J = BB.joints(d['who'], f)
        for a in (0, 2):
            v = [J[k][a] for k in ('H', 'ballL', 'ballR', 'P')]
            X[i, a] = X[i, a] * .4 + .6 * (min(v) + max(v)) / 2
    x = gaussian_filter1d(X[:, 0], FPS * .5, mode='nearest') if not d.get('stay') else np.full(len(X), (X[:, 0].min() + X[:, 0].max()) / 2)
    z = float(np.median(X[:, 2]))
    y = d.get('yaw', 12)
    if d.get('travel'):
        zz = gaussian_filter1d(X[:, 2], FPS * .5, mode='nearest')
        return lambda i: BB.Cam.round((x[i], d['tall'] * .43, zz[i]), y, d['tall'], size, away=7, up=.08, ss=ss)
    return lambda i: BB.Cam.round((x[i], d['tall'] * .43, z), y, d['tall'], size, away=7, up=.08, ss=ss)


REAL = dict(stop=('127_05', .3, 2.6), trip=('104_13', .9, 2.2), getup=('139_16', .5, 4.4), throw=('124_01', 2.0, 4.6), spin=('05_11', 1.0, 2.9), heavy=('115_06', .35, 1.75), dive=('127_23', .1, 2.4), leap=('127_25', .1, 1.8),
            kick=('135_07', 5.6, 7.3), walk_side=('07_01', .4, 2.4), stagger=('143_39', .4, 2.4))
OURS = dict(stop=(1.1, 3.3), trip=(1.75, 2.35), dive=(.9, 3.6), leap=(.75, 2.5), stagger=(.4, 2.2))


def beside(out, names, folder, n=10, sz=(150, 200)):
    """Each move under the real person it was learned from (their recorded joints as a stick figure)."""
    from PIL import Image, ImageDraw
    import blocks_mocap as MC
    im = Image.new('RGB', (sz[0] * n, 2 * sz[1] * len(names)), 'white')
    dr = ImageDraw.Draw(im)
    for r, nm in enumerate(names):
        f, a, b = REAL[nm]
        P, R, par, fps = MC.recording(os.path.join(folder, f + '.fbx'), FPS)
        d, who, m, F, pr = ready(nm)
        v = P['hip'][int(b * FPS) - 1] - P['hip'][int(a * FPS)]
        v = v * [1, 0, 1]
        if np.linalg.norm(v) < .6 or nm == 'stagger':
            v = R['hip'][int(a * FPS), :, 2] * [1, 0, 1]
        v /= np.linalg.norm(v)
        k = sz[1] * .43
        for c, t in enumerate(np.linspace(a, b, n)):
            i = min(len(P['hip']) - 1, int(t * FPS))
            o = P['hip'][i]
            q = lambda p: (c * sz[0] + sz[0] / 2 + (p - o) @ v * k, (2 * r + 1) * sz[1] - 14 - p[1] * k)
            for x, y in MC.BONES:
                dr.line([q(P[x][i]), q(P[y][i])], fill=(214, 96, 60) if 'l' in (x[0], y[0]) else (40, 66, 150), width=4)
            for s in 'lr':
                dr.line([q(P[s + 'Foot'][i]), q(P[s + 'Foot'][i] + R[s + 'Foot'][i] @ np.array([0, -.06, .13]))], fill=(214, 96, 60) if s == 'l' else (40, 66, 150), width=4)
            h = q(P['head'][i] + R['head'][i] @ np.array([0, .09, .02]))
            dr.ellipse([h[0] - 9, h[1] - 10, h[0] + 9, h[1] + 10], outline='black', width=2)
        Js = M.loosen(who, F)
        a, b = OURS.get(nm, (0, (len(F) - 1) / FPS))
        for c, t in enumerate(np.linspace(a, b, n)):
            i = min(len(F) - 1, int(t * FPS))
            p = Js[i]['P']
            cam = BB.Cam.round((p[0], d['tall'] * .43, p[2]), d.get('yaw', 12), d['tall'], sz, away=7, up=.08)
            im.paste(BB.small(M._pic(cam, [Js[i]], pr(i) if pr else [], None)), (c * sz[0], (2 * r + 1) * sz[1]))
    im.save(out, quality=86)


if __name__ == '__main__':
    a = sys.argv[1:]
    from PIL import Image
    if a[:1] == ['strip']:
        rows = []
        for n in a[2:]:
            d, who, m, F, pr = ready(n)
            print(n, who, round(len(m) / FPS, 1), M.check(who, F, m))
            Js = M.loosen(who, F)
            N = 14
            sz = (150, 215)
            im = Image.new('RGB', (sz[0] * N, sz[1]))
            for c, i in enumerate(np.linspace(0, len(F) - 1, N).astype(int)):
                p = Js[i]['P']
                cam = BB.Cam.round((p[0], d['tall'] * .43, p[2]), d.get('yaw', 12), d['tall'], sz, away=7, up=.08)
                im.paste(BB.small(M._pic(cam, [Js[i]], pr(i) if pr else [], None)), (c * sz[0], 0))
            rows.append(im)
        o = Image.new('RGB', (rows[0].width, sum(r.height for r in rows)))
        for k, r in enumerate(rows):
            o.paste(r, (0, k * r.height))
        o.save(a[1], quality=90)
    elif a[:1] == ['beside']:
        beside(a[1], a[3:], a[2])
    elif a[:1] == ['clip']:
        for n in a[2:]:
            n, _, k = n.partition('+')                         # 'trip+1': with stretched drawings
            d, who, m, F, pr = ready(n)
            Js, pr, wav = dressed(d, who, m, F, pr, float(k or 0))
            M.play(os.path.join(a[1], f'{n}{"-stretched" if k else ""}.mp4'), [(who, F)], cams(d, F, (720, 720)), props=pr, Js=[Js], sound=wav)
            print(n, 'done')
    else:
        print(__doc__)
