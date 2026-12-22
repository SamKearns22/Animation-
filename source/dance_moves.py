#!/usr/bin/env python3
"""MAP  dance_moves: poses, moves and their timing for source/dancer.py (Birthday, made again, 22 Dec 2026). Any film.

  POSES ........... key poses, each taken from a real dancer's key moment (references/birthday2/key-moments.jpg)
  Line ............ one dancer's dance: keys (time, pose, how) -> the pose at any time. The hips arrive first, then the
                    chest, then the hands ON the beat, then the head; each arrival overshoots a touch and settles. A
                    planted foot does not move: a foot that must be elsewhere is picked up, carried and put down.
  how ............. d: how long the change takes (s); smooth: no snap (rolls, sinks); hop: height (units) of a jump that
                    lands on the key; spin: whole turns made on the way; groove: the bounce's size (0: held breath)

    python3 source/dance_moves.py proof OUT.jpg REFS      the six signature moves beside their references
    python3 source/dance_moves.py clip OUT.mp4            Farage alone, the six moves, moving
"""
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import dancer as D                              # noqa: E402
from dancer import pose, mirror                 # noqa: E402

W = 205                                          # half a wide stance (units)
wide = dict(fL=(-W, 0, -38, 0, 0), fR=(W, 0, 38, 0, 0))
ROLL = dict(fL=(-118, -20, 0, 0, 0), fR=(92, 26, 46, 0, 0))
STAND = pose(hh=522, fL=(-80, 0, -14, 0, 0), fR=(80, 0, 14, 0, 0))

POSES = {
    'stand': STAND,
    # 1 the slut drop: a wide stance; straight down, knees over the toes, back upright; up hips first; the flip
    'drop_top': pose(hh=452, **wide, h_fwd=6, c_fwd=4, on_thigh=1., nod=-3, mood='smug', kL=4, kR=4),
    'drop_low': pose(hh=272, fL=(-W, 0, -40, 24, 0), fR=(W, 0, 40, 24, 0), k=6, h_fwd=4, c_fwd=6, cz=8, on_knee=1., nod=-7, neck=8, mood='sing'),
    'drop_arm': pose(hh=272, fL=(-W, 0, -40, 24, 0), fR=(W, 0, 40, 24, 0), k=6, h_fwd=4, c_fwd=4, c_side=-7, c_yaw=10, kneR=1., aL=(.16, .97, .1),
                     eL=(1, 0, -.2), gL='jazz', pL=(0, 0, 1), nod=-8, side=-6, mood='sing'),
    'drop_rise': pose(hh=408, **wide, h_fwd=40, c_fwd=44, cz=20, hz=-55, on_knee=1., nod=16, neck=-6, k=2, mood='pout'),
    'drop_flip': pose(hh=468, **wide, h_fwd=-8, c_fwd=-14, cz=22, on_thigh=1., nod=-14, neck=12, mood='bliss'),
    # 2 the hip pop: weight on one leg, that hip up and out, the other heel off the floor, the chest the other way
    'pop_R': pose(hx=74, hh=488, h_side=-17, h_yaw=22, c_side=13, c_yaw=-24, cx=-18, fL=(-92, 18, -8, 42, 0), fR=(66, 0, 20, 0, 0), kL=-10,
                  hipR=1., aL=(.90, -.06, .30), eL=(.2, -.8, -.4), wL=(.1, .7, .1), gL='flat', pL=(0, -1, .2), side=8, yaw=6, mood='grin'),
    'pop_hold': pose(hx=26, hh=516, h_side=-5, h_yaw=6, c_side=4, c_yaw=-8, fL=(-92, 18, -8, 24, 0), fR=(66, 0, 20, 0, 0),
                     hipR=1., aL=(.66, -.35, .4), eL=(.5, -.7, -.3), gL='soft', side=2, mood='smug'),
    # 3 the body roll, hands behind the head, a quarter turned so the back's curve shows: chest, ribs, hips through, sink
    'roll_1': pose(hh=506, **ROLL, h_yaw=34, c_yaw=30, h_fwd=20, hz=-30, hx=-22, c_fwd=-20, cx=26, cz=34, nekL=1., nekR=1., nod=-13, neck=8, side=-5, mood='bliss'),
    'roll_2': pose(hh=488, **ROLL, h_yaw=32, c_yaw=26, h_fwd=6, hx=4, c_fwd=8, cx=12, cz=16, nekL=1., nekR=1., nod=2, mood='smug'),
    'roll_3': pose(hh=462, **dict(ROLL, fL=(-118, -20, 0, 26, 0)), h_yaw=30, c_yaw=22, h_fwd=-24, hz=40, hx=34, c_fwd=26, cx=-22, cz=-30, nekL=1., nekR=1., nod=9, neck=-10, side=5, k=10, mood='pout'),
    'roll_4': pose(hh=424, **ROLL, h_yaw=34, c_yaw=24, h_fwd=26, hz=-36, hx=-30, c_fwd=22, cx=10, cz=8, nekL=1., nekR=1., nod=3, k=12, mood='smug'),
    # 4 the hair whip: folded low over one bent leg, flung round and up to the other side
    'whip_dn': pose(hh=418, hx=-66, hz=-30, fL=(-190, 0, -32, 0, 0), fR=(170, 0, 30, 20, 0), h_yaw=-14, h_side=8, h_fwd=34, c_yaw=-24, c_fwd=48, c_side=-18, cx=-16,
                    aL=(.82, -.42, .1), aR=(.95, .2, -.2), eL=(.2, .7, -.6), eR=(.2, .6, -.6), g='jazz', side=-34, nod=22, yaw=-12, mood='sing'),
    'whip_mid': pose(hh=452, hx=0, fL=(-190, 0, -32, 6, 0), fR=(170, 0, 30, 6, 0), h_fwd=14, c_fwd=20, c_yaw=4, aL=(.95, .1, .1), aR=(.95, .1, .1), g='jazz', side=0, nod=16, mood='sing'),
    'whip_up': pose(hh=470, hx=74, fL=(-190, 0, -32, 34, 0), fR=(170, 0, 30, 0, 0), h_yaw=16, h_side=-10, h_fwd=0, c_yaw=22, c_side=14, c_fwd=-8, cx=10,
                    aL=(.86, .5, .05), aR=(.55, .82, .1), eL=(.3, -.8, -.3), eR=(.9, 0, -.4), g='jazz', side=24, nod=-14, neck=10, yaw=10, mood='bliss'),
    # 5 the twerk: folded forward, hands on the knees, a third turned away so the hips are seen snapping up and under
    'twerk_up': pose(hh=440, fL=(-185, -30, 0, 0, 0), fR=(150, 40, 52, 0, 0), h_yaw=42, h_side=-14, h_fwd=56, hx=-48, hz=-70, c_yaw=26, c_fwd=50, c_side=4, cx=22, cz=20,
                     on_knee=1., nod=-12, neck=10, side=8, k=2, mood='grin'),
    'twerk_dn': pose(hh=372, fL=(-185, -30, 0, 8, 0), fR=(150, 40, 52, 8, 0), h_yaw=36, h_side=8, h_fwd=6, hx=8, hz=-26, c_yaw=30, c_fwd=40, c_side=-3, cx=-4, cz=-6,
                     on_knee=1., nod=-8, neck=2, side=-6, k=6, mood='sing'),
    # the rest of the routine
    'point_R': pose(hx=50, hh=500, h_side=-12, h_yaw=-14, c_side=8, c_yaw=24, c_fwd=8, cx=-10, fL=(-96, 6, -10, 34, 0), fR=(70, 0, 20, 0, 0), kL=-8,
                    hipL=1., aR=(.0, .12, .96), eR=(.6, -.8, 0), gR='point', pR=(0, -1, 0), side=-7, nod=2, yaw=-4, mood='smug'),
    'vogue_R': pose(hx=-44, hh=470, h_side=10, h_yaw=-20, c_side=-12, c_yaw=16, fL=(-118, 0, -24, 0, 0), fR=(120, 10, 14, 30, 0), kR=-8,
                    aL=(.02, .72, .16), eL=(1, .3, .2), wL=(-.8, -.1, .3), gL='flat', pL=(0, -1, .4), aR=(-.22, .02, .46), eR=(1, .1, .3), wR=(-.4, .2, 0), gR='flat', pR=(0, -1, 0),
                    side=-8, yaw=-6, mood='pout'),
    'crown': pose(hh=510, h_fwd=6, c_fwd=-8, cz=16, fL=(-100, 0, -18, 0, 0), fR=(100, 0, 18, 0, 0), a=(.16, .86, .1), e=(1, .1, .1), w=(-.7, .3, 0), g='soft', p=(0, 1, 0), nod=-10, neck=8, mood='bliss'),
    'slam': pose(hh=404, **wide, h_fwd=10, c_fwd=22, cz=-6, a=(-.02, -.62, .38), e=(1, .1, -.1), g='fist', w=(0, -.2, .2), p=(0, 0, -1), nod=12, neck=-10, mood='pout'),
    'vee': pose(hh=470, **wide, h_fwd=6, c_fwd=-10, cz=20, a=(.62, .78, .06), e=(.5, -.6, -.4), g='jazz', p=(0, 0, 1), sL=10, sR=10, nod=-13, neck=10, mood='sing'),
    'coil': pose(hh=362, fL=(-150, 0, -30, 14, 0), fR=(150, 0, 30, 14, 0), h_fwd=18, hz=-20, c_fwd=30, cz=-14, a=(.02, -.28, .42), e=(1, -.1, 0), g='fist', p=(0, 0, -1), nod=13, neck=-14, mood='smug'),
    'shim_R': pose(hh=452, hx=22, fL=(-130, 0, -24, 0, 0), fR=(130, 0, 24, 0, 0), h_yaw=-8, h_fwd=14, c_yaw=30, c_side=6, c_fwd=16, cx=16, sR=26, sL=-10, a=(.72, -.52, .22), e=(.4, .2, -.9),
                   w=(.3, .8, 0), g='flat', p=(0, -1, 0), side=6, nod=-2, mood='grin'),
    'sweep_R': pose(hx=88, hh=452, fL=(-190, 0, -26, 38, 0), fR=(130, 0, 36, 0, 0), h_yaw=22, h_side=-12, c_yaw=26, c_side=16, cx=12, aL=(.2, .72, .3), aR=(.90, .02, .30), eL=(.9, .2, -.2), eR=(.2, -.8, -.4),
                    wL=(-.6, 0, 0), g='soft', pL=(0, 0, 1), pR=(0, 0, 1), side=12, yaw=12, nod=-4, mood='sing'),
    'strut_R': pose(hx=54, hh=506, h_side=-15, h_yaw=-20, c_side=9, c_yaw=18, fL=(-60, -34, -10, 40, 0), fR=(34, 42, 12, 0, 0), kL=-6, hipL=1., aR=(.22, -.82, .42), eR=(.5, -.2, -.8), gR='soft', side=6, nod=-5, neck=6, mood='smug'),
    'kick_R': pose(hx=-34, hz=-10, hh=520, h_side=16, h_yaw=-14, h_fwd=-12, c_side=-10, c_fwd=-8, c_yaw=12, fL=(-46, 0, -20, 0, 0), fR=(330, 250, 30, 62, 385), kR=6,
                   aL=(.85, .42, .05), aR=(.9, .1, -.2), eL=(.2, -.8, -.3), eR=(.2, -.7, -.5), g='jazz', nod=-6, side=-8, mood='sing'),
    'brush_R': pose(hx=-40, hh=488, h_side=11, h_yaw=16, c_side=-9, c_yaw=-14, fL=(-90, 0, -20, 0, 0), fR=(100, 14, 14, 36, 0), kR=-8, hipL=1., aR=(.3, .42, .24), eR=(1, .7, .1), wR=(-.5, .5, -.3),
                    gR='flat', pR=(-1, 0, 0), side=-12, yaw=-10, nod=-6, mood='pout'),
    'diva': pose(hx=70, hh=462, fL=(-175, 0, -20, 44, 0), fR=(90, 0, 28, 0, 0), h_yaw=26, h_side=-15, c_yaw=-20, c_side=10, cx=-12, cz=10, hipR=1., aL=(.12, .92, .12), eL=(1, .2, 0), wL=(-.9, .1, 0),
                 gL='jazz', pL=(0, 0, 1), side=9, nod=-10, neck=8, mood='grin'),
    # surprise and stumbling (the ending)
    'reel_back': pose(hx=-34, hz=-24, hh=500, h_side=-16, h_fwd=-12, h_yaw=-10, c_side=-24, c_fwd=-18, c_yaw=-18, fL=(-110, 0, -20, 34, 90), fR=(30, 10, 14, 0, 0), aL=(.72, .62, -.2), aR=(.84, .5, .3),
                      eL=(.4, -.8, -.4), eR=(.4, -.7, -.4), g='jazz', side=-12, nod=-10, mood='scared'),
    'hook': pose(hx=30, hz=24, hh=486, h_side=12, h_fwd=12, c_side=22, c_fwd=30, c_yaw=14, fL=(-150, -30, -20, 58, 60), fR=(66, 0, 20, 8, 0), aL=(.9, .34, .1), aR=(.7, -.1, .62), eL=(.2, -.8, -.4), eR=(.6, -.6, 0),
                 g='jazz', side=10, nod=10, mood='alarm'),
    'run_1': pose(hx=26, hh=462, h_side=16, h_yaw=36, h_fwd=6, c_side=30, c_yaw=32, c_fwd=10, fL=(-120, -20, 20, 40, 70), fR=(70, 10, 40, 0, 0), aL=(.74, .66, .1), aR=(.62, -.3, .6), eL=(.4, -.7, -.4), eR=(.5, -.7, -.3),
                  g='jazz', side=12, nod=-2, mood='scared'),
    'run_2': pose(hx=40, hh=446, h_side=20, h_yaw=30, h_fwd=8, c_side=34, c_yaw=26, c_fwd=14, fL=(52, 20, 24, 0, 0), fR=(-60, -30, 30, 44, 60), aL=(.66, -.4, -.5), aR=(.5, .8, .2), eL=(.4, -.6, .4), eR=(.6, -.6, -.4),
                  g='jazz', side=12, nod=-6, mood='alarm'),
    'ram': pose(hx=60, hh=430, h_side=30, h_yaw=30, h_fwd=6, c_side=52, c_yaw=24, c_fwd=14, fL=(-130, -30, 24, 56, 60), fR=(10, 10, 40, 30, 0), aL=(.9, .3, .1), aR=(.52, .34, .6), eL=(.2, -.8, -.4), eR=(.4, -.8, 0),
                g='jazz', side=26, nod=-8, mood='alarm'),
    'whoa': pose(hx=-20, hh=508, h_side=4, c_side=9, c_fwd=-10, c_yaw=-14, fL=(-90, 0, -16, 0, 0), fR=(80, 0, 16, 14, 0), a=(.52, .22, .55), e=(.8, -.6, 0), g='jazz', p=(0, .2, 1), side=6, nod=-6, yaw=-14, look=-1., mood='alarm'),
    'spun': pose(hx=6, hh=506, h_side=-6, c_side=12, c_fwd=-6, fL=(-20, 0, -10, 20, 0), fR=(110, 0, 30, 30, 150), a=(.86, .46, .1), e=(.3, -.8, -.3), g='jazz', side=12, nod=-6, mood='scared'),
    'teeter': pose(hx=20, hh=516, h_side=8, c_side=20, c_fwd=-14, fL=(-10, 0, -10, 24, 0), fR=(150, 40, 40, 40, 240), aL=(.8, .62, 0), aR=(.9, .16, .2), eL=(.3, -.8, -.3), eR=(.3, -.8, -.3), g='jazz', side=-10, nod=-8, mood='scared'),
    # 6 the lunge and punch: a deep side lunge, one arm to the sky, hips and chest wrung against each other
    'punch_R': pose(hx=74, hh=440, fL=(-205, 0, -30, 26, 0), fR=(150, 0, 34, 0, 0), h_yaw=24, h_side=-7, c_yaw=-16, c_side=-12, cx=8, sR=16,
                    aR=(.12, 1.0, .06), eR=(1, 0, -.3), gR='fist', hipL=1., nod=-9, side=-9, yaw=8, neck=6, mood='sing'),
    'punch_w': pose(hx=-34, hh=402, fL=(-205, 0, -30, 0, 0), fR=(150, 0, 34, 10, 0), h_yaw=-16, h_side=5, c_yaw=20, c_side=8, c_fwd=14,
                    aR=(.42, -.12, .42), eR=(.7, -.7, -.3), gR='fist', hipL=1., nod=9, side=6, neck=-8, mood='pout'),
}


# ------------------------------------------------------------------------------------------------ time
CHAN = {}
for _n in D.POSE:
    CHAN[_n] = ('hips' if _n in ('hx', 'hz', 'hh', 'h_yaw', 'h_side', 'h_fwd', 'kL', 'kR') else 'feet' if _n in ('fL', 'fR') else
                'chest' if _n in ('c_yaw', 'c_side', 'c_fwd', 'cx', 'cz', 'sL', 'sR') else 'head' if _n in ('yaw', 'side', 'nod', 'neck', 'look') else
                'mood' if _n in ('mood', 'mouth') else 'arms')
LEAD = dict(hips=-.055, chest=-.03, arms=0.0, head=.025)
NAMES = {c: [n for n in D.POSE if CHAN[n] == c] for c in ('hips', 'chest', 'arms', 'head')}


def smooth(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


def hit(tau, d, amp):
    """0 before, a small wind-up, 1 at the beat (tau 0), a touch past it, then settled."""
    if tau <= -d:
        return 0.0
    if tau < 0:
        u = 1 + tau / d
        return -.32 * u * (1 - u) ** 3 * 2.2 + u ** 2.6 * (1 + .9 * (1 - u))
    return 1 + amp * math.exp(-tau / .075) * math.sin(tau * 2 * math.pi / .27)


def _polar(a, b, u):
    """A hand's way from a to b round its shoulder (never through it)."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    la, lb = np.linalg.norm(a), np.linalg.norm(b)
    x, y = a / (la + 1e-9), b / (lb + 1e-9)
    c = float(np.clip(x @ y, -1, 1))
    th = math.acos(c)
    if th < 1e-3:
        return a + (b - a) * u
    if th > 2.3:                                         # nearly opposite: round by the front and the outside
        m = D.unit(x + y + np.array([.75, 0, .75]))
        lm = (la + lb) / 2
        return _polar(a, m * lm, u * 2) if u < .5 else _polar(m * lm, b, (u - .5) * 2)
    v = (math.sin((1 - u) * th) * x + math.sin(u * th) * y) / math.sin(th)
    return v * (la + (lb - la) * u)


def _mix(n, a, b, u):
    if n in ('aL', 'aR'):
        return tuple(_polar(a, b, u))
    if isinstance(a, tuple):
        if n in ('gL', 'gR'):
            u = min(1, max(0, u))
        return tuple(x + (y - x) * u for x, y in zip(a, b))
    if n in ('hipL', 'hipR', 'kneL', 'kneR', 'thiL', 'thiR', 'nekL', 'nekR'):
        u = min(1, max(0, u))
    return a + (b - a) * u


class Line:
    """keys: (t, pose, dict(how)). Everything in units from one fixed spot; a pose's own place is added with at=(x, z)."""

    def __init__(self, keys, beat, b0, amp=.09, scale=None):
        self.beat, self.b0, self.amp = beat, b0, amp
        self.k = []
        for t, q, how in sorted(keys, key=lambda a: a[0]):
            q = dict(q)
            if scale:                                    # a dancer's own size of hips and chest (character)
                for n, f in scale.items():
                    q[n] = q[n] * f
            x, z = how.get('at', (0, 0))
            q['hx'], q['hz'] = q['hx'] + x, q['hz'] + z
            for f in ('fL', 'fR'):
                v = q[f]
                q[f] = (v[0] + x, v[1] + z) + tuple(v[2:])
            self.k.append((t, q, how))
        self.t = [a[0] for a in self.k]
        self.steps = {sd: self._steps(sd) for sd in 'LR'}

    def _d(self, i):
        t, q, how = self.k[i]
        gap = t - self.t[i - 1] if i else 1.0
        d = how.get('d', gap if how.get('smooth') else .24)
        return min(d, max(.08, gap * (1.0 if how.get('smooth') else .85)))

    def _steps(self, sd):
        """When this foot is picked up, and where it goes: (t0, t1, from, to, height, i)."""
        out = []
        for i in range(1, len(self.k)):
            a, b = self.k[i - 1][1]['f' + sd], self.k[i][1]['f' + sd]
            other = 'R' if sd == 'L' else 'L'
            t, how = self.t[i], self.k[i][2]
            gap = t - self.t[i - 1]
            dist = math.hypot(b[0] - a[0], b[1] - a[1])
            hop = how.get('hop', 0)
            if dist < 7 and not hop:
                out.append((t - min(.2, gap * .7), t - .01, a, b, 0.0, i))
                continue
            a2, b2 = self.k[i - 1][1]['f' + other], self.k[i][1]['f' + other]
            both = math.hypot(b2[0] - a2[0], b2[1] - a2[1]) >= 7
            if hop:
                T = min(.42, gap * .8)
                out.append((t - T, t, a, b, hop, i))
            elif both:                                   # one foot, then the other; the one on the way goes first
                T = min(gap * .92, .40)
                mv = (b[0] - a[0]) + (b2[0] - a2[0])
                spread = abs(b[0] - b2[0]) - abs(a[0] - a2[0])
                lead = (sd == 'R') == (mv > 0) if abs(mv) > 12 else sd == how.get('first', 'L')
                if how.get('first'):
                    lead = sd == how['first']
                t0, t1 = (t - T, t - T * .52) if lead else (t - T * .5, t - .01)
                out.append((t0, t1, a, b, min(80, 26 + dist * .16), i))
            else:
                T = min(.26, gap * .7)
                out.append((t - T, t - .015, a, b, min(80, 26 + dist * .16), i))
        return out

    def foot(self, sd, t):
        v = self.k[0][1]['f' + sd]
        for t0, t1, a, b, h, i in self.steps[sd]:
            if t < t0:
                break
            u = 1.0 if t >= t1 else (t - t0) / (t1 - t0)
            if h == 0:
                w = smooth(u)
                if math.hypot(b[0] - v[0], b[1] - v[1]) < 7:
                    v = (v[0], v[1]) + tuple(x + (y - x) * w for x, y in zip(v[2:], b[2:]))
                    continue
            w = smooth(u)
            arc = 4 * u * (1 - u)
            v2 = [x + (y - x) * w for x, y in zip(v, b)]
            hop = self.k[i][2].get('hop')
            v2[4] += h * arc
            v2[3] += (34 if hop else 26) * arc
            v = tuple(v2)
        return v

    def spin(self, t):
        a = 0.0
        for (tk, q, how), i in zip(self.k, range(len(self.k))):
            if how.get('spin'):
                d = self._d(i)
                if t > tk - d:
                    a += 360 * how['spin'] * (smooth((t - tk + d) / d) if t < tk else 1.0)
        return a % 360

    def at(self, t):
        q = {}
        n = len(self.k)
        hi = n
        while hi > 0 and self.t[hi - 1] - 1.6 > t:
            hi -= 1
        lo = 0
        for i in range(hi - 1, 0, -1):
            if t > self.t[i] + .75:
                lo = i
                break
        for c, names in NAMES.items():
            tt = t - LEAD[c]
            v = {m: self.k[lo][1][m] for m in names}
            for i in range(lo + 1, hi):
                tk, k, how = self.k[i]
                d = self._d(i)
                if tt <= tk - d:
                    break
                if how.get('smooth'):
                    u = smooth((tt - tk + d) / d)
                else:
                    amp = self.amp * how.get('amp', 1.0) * (1.25 if c == 'arms' else 1.0)
                    if i + 1 < n:                        # settle early when the next move is already coming
                        amp *= min(1.0, (self.t[i + 1] - tk) / .4)
                    u = hit(tt - tk, d, amp)
                for m in names:
                    v[m] = _mix(m, v[m], k[m], u)
            q.update(v)
        q['fL'], q['fR'] = self.foot('L', t), self.foot('R', t)
        i = max([0] + [j for j in range(n) if self.t[j] - .10 <= t])
        q['mood'], q['mouth'] = self.k[i][1]['mood'], 0.
        g = self.k[max([0] + [j for j in range(n) if self.t[j] - .05 <= t])][2].get('groove', 1.0)
        ph = 2 * math.pi * (t - self.b0) / self.beat
        q['hh'] -= g * 7.5 * (1 + math.cos(ph))             # down on every beat, up between
        q['c_fwd'] += g * 1.6 * math.cos(ph - .5)
        q['nod'] += g * 2.4 * math.cos(ph - .8)
        q['h_side'] += g * 1.2 * math.sin(ph / 2)
        lift = 0.0
        for i in range(1, n):                                # in the air: the whole body rises and falls with the feet
            how = self.k[i][2]
            if how.get('hop'):
                T = min(.42, (self.t[i] - self.t[i - 1]) * .8)
                u = (t - self.t[i] + T) / T
                if 0 < u < 1:
                    lift = how['hop'] * 4 * u * (1 - u)
        q['hh'] += lift
        q['lift'] = lift
        q['spin'] = self.spin(t)
        return q


def solve(who, q, spot=(0.0, 0.0)):
    """The joints for a pose out of Line.at (a spin turns the whole body about its own feet)."""
    q = dict(q)
    lift, spin = q.pop('lift', 0.0), q.pop('spin', 0.0)
    root = None
    if spin > .5:
        c = np.array([q['hx'], 0, q['hz']])
        k = D.SPEC[who]['size']
        root = (D.Ry(D.rad(spin)), c * k, c * k)
        q['yaw'], q['side'] = 0, q['side'] * .3
    J = D.skeleton(who, q, root)
    J['spin'] = spin
    return J


# ------------------------------------------------------------------------------------------------ a dance over time
def seq(b, items, beat, b0, at=(0, 0)):
    """items: (beats from b, pose name or pose, how) -> Line keys."""
    out = []
    for it in items:
        o, q, how = it if len(it) == 3 else (it[0], it[1], {})
        out.append((b0 + (b + o) * beat, get(q) if isinstance(q, str) else q, dict(dict(at=at), **how)))
    return out


def get(name):
    return mirror(POSES[name[1:]]) if name[0] == '-' else POSES[name]


S_ = dict(smooth=1)
MOVES = {
    'slut_drop': [(0, 'drop_top'), (1, 'drop_low', dict(d=.28, amp=1.5)), (2, 'drop_rise', dict(smooth=1, d=.34)), (2.6, 'drop_flip', dict(d=.26)), (3, 'drop_top')],
    'hip_pop': [(0, 'pop_R'), (1, '-pop_R'), (2, 'pop_R'), (2.5, 'pop_hold', dict(smooth=1)), (3, 'pop_R')],
    'body_roll': [(.4, 'roll_1', S_), (.95, 'roll_2', S_), (1.4, 'roll_3', S_), (2.0, 'roll_4', S_), (2.5, 'roll_1', S_), (3.0, 'roll_2', S_), (3.4, 'roll_3', S_), (3.9, 'roll_4', S_)],
    'hair_whip': [(0, 'whip_dn', dict(d=.26)), (1, 'whip_up', dict(d=.32)), (2, '-whip_dn', dict(d=.26)), (3, '-whip_up', dict(d=.32))],
    'twerk': [(i * .5, 'twerk_up' if i % 2 == 0 else 'twerk_dn', dict(d=.17, groove=0)) for i in range(8)],
    'punch': [(0, 'punch_R'), (.5, 'punch_w'), (1, 'punch_R'), (1.5, 'punch_w'), (2, '-punch_R', dict(d=.3)), (2.5, '-punch_w'), (3, '-punch_R')],
}


def track(who, line, times, seed=1, moods=None):
    """Everything render() needs for `who` at each of `times` (rising): joints, hair and tie stepped through time, the
    jacket's skirt and the hair lagging the body, blinks."""
    st = D.Strands(who)
    out, hem, lag, prev = [], np.zeros(3), 0.0, None
    vel, lv = np.zeros(3), 0.0
    rng = np.random.default_rng(seed)
    blinks = np.cumsum(rng.uniform(1.4, 3.4, 40)) + times[0]
    for t in times:
        q = line.at(t)
        J = solve(who, q)
        S = st.step(J, t)
        p = J['P'] + np.array([0, 0, 0])
        hx = J['headup'][0] * 150 + J['H'][0]
        if prev is not None:
            dt = max(1e-3, t - prev[0])
            n = 6
            for i in range(n):                           # a soft spring: the cloth arrives late and swings past a little
                vel += ((-hem) * 190 - vel * 15) * dt / n
                hem = hem + vel * dt / n - (p - prev[1]) * .55 / n
                lv += (-lag * 210 - lv * 13) * dt / n
                lag += lv * dt / n - (hx - prev[2]) * .30 / n
        prev = (t, p, hx)
        hem = np.clip(hem, -26, 26)
        lag = max(-26.0, min(26.0, lag))
        J['hem'] = hem * np.array([1, .5, 1])
        J.pop('cam', None)
        face = dict(mood=q['mood'], lag=lag, blink=bool(np.any((t >= blinks) & (t < blinks + .1))))
        if moods:
            face.update(moods(t, q) or {})
        sp = J.get('spin', 0)
        out.append(dict(J=J, X=0.0, Z=0.0, face=face, strands=S, back=100 < sp < 260))
    return out


def measure(who, line, t0, t1, hits=(), fps=24):
    """The dance in numbers: {bone: how far its length strays (share)}, the furthest a planted foot moves (cm), the
    fastest joint (cm a drawing), when the hands land against each beat asked (s), and per bar how far the chest and the
    hips turn and the weight goes from foot to foot."""
    ts = np.arange(t0, t1, 1 / 96)
    Js = [solve(who, line.at(t)) for t in ts]
    k = Js[0]['k']
    bones = dict(thigh=('hip', 'kn', D.THIGH), shin=('kn', 'an', D.SHIN), upper_arm=('sh', 'el', D.UPPER), forearm=('el', 'wr', D.FORE))
    bad = {}
    for n, (a, b, l) in bones.items():
        v = [np.linalg.norm(J[a + s] - J[b + s]) for J in Js for s in 'LR']
        bad[n] = max(abs(x / (l * k) - 1) for x in v)
    tor = [np.linalg.norm(J['P'] - J['B0']) + np.linalg.norm(J['B0'] - J['T0']) + np.linalg.norm(J['T0'] - J['N']) for J in Js]
    bad['torso'] = max(abs(x / tor[0] - 1) for x in tor)
    slide = 0.0
    for s in 'LR':
        a = None
        for J in Js:
            b = J['ball' + s]
            if b[1] < 1.0 and J['spin'] < .5:
                a = b if a is None else a
                slide = max(slide, math.hypot(b[0] - a[0], b[2] - a[2]) * D.U * 100)
            else:
                a = None
    land = []
    for h in hits:                                       # the hands' (or, on a drop, the hips') fastest moment is over by the beat
        w = [(t, sum(np.linalg.norm(Js[i + 1][n] - Js[i][n]) for n in ('wrL', 'wrR', 'P')) * 96) for i, t in enumerate(ts[:-1]) if abs(t - h) < .16]
        pk = max(w, key=lambda a: a[1])
        after = [t for t, v in w if t >= pk[0] and v < pk[1] * .35]
        land.append((after[0] if after else pk[0]) - h)
    bars = []
    b = line.b0
    while b < t1:
        J = [x for x, t in zip(Js, ts) if b <= t < b + 4 * line.beat]
        if len(J) > 60:
            yaw = lambda M: math.degrees(math.atan2(M[0, 2], M[2, 2]))
            c, h = [yaw(x['Rc']) for x in J], [yaw(x['Rp']) for x in J]
            sh = [(x['P'][0] - x['ballL'][0]) / ((x['ballR'][0] - x['ballL'][0]) or 1) for x in J]
            bars.append((round((b - line.b0) / line.beat), max(c) - min(c), max(h) - min(h), min(sh), max(sh)))
        b += 4 * line.beat
    fast = max(np.linalg.norm(Js[i + 4][n] - Js[i][n]) for i in range(len(Js) - 4) for n in ('wrL', 'wrR', 'elL', 'elR', 'knL', 'knR', 'H', 'P')) * D.U * 100
    return dict(bones=bad, slide=slide, fastest=fast, land=land, bars=bars)


def _still(a):
    import cv2
    person, t, i, extra = a
    S = 2
    W, H = 1080, 1920
    cam = D.Cam(scale=S)
    bg = np.full((H * S, W * S, 3), (226, 206, 214), np.uint8)
    bg[int((820 + 1400 * 1.6 / 6) * S):] = (206, 178, 192)
    lay = bg.copy()
    J = person['J']
    for sd in 'LR':
        c = cam.pts(D.to_world(np.array([J['ball' + sd][0], 0, J['ball' + sd][2] - 12]), person['X'], person['Z']))
        r = max(20, 95 - J['ball' + sd][1] * .3)
        k = cam.foc * S * D.U / c[2]
        cv2.ellipse(lay, (int(c[0]), int(c[1])), (int(r * k), int(r * .32 * k)), 0, 0, 360, (150, 118, 134), -1, cv2.LINE_AA)
    c = cam.pts(D.to_world(np.array([J['P'][0], 0, J['P'][2]]), person['X'], person['Z']))
    k = cam.foc * S * D.U / c[2]
    cv2.ellipse(lay, (int(c[0]), int(c[1])), (int(210 * k), int(58 * k)), 0, 0, 360, (172, 140, 156), -1, cv2.LINE_AA)
    cb, ib, _ = D.render((W * S, H * S), cam, [person], t)
    im = D.flat(cb, ib, cv2.addWeighted(lay, .7, bg, .3, 0), S)
    if extra:
        from PIL import ImageDraw
        ImageDraw.Draw(im).text((60, 330), extra, fill=(60, 40, 52), font_size=60)
    return np.asarray(im)


def clip(out, who='farage', small=False):
    """The proof, moving: the six moves in order on the film's song."""
    import subprocess
    from multiprocessing import Pool
    beat, b0, fps = .448, .12, 24
    keys = [(b0 + 4 * beat, POSES['stand'], {}), (b0 + 5 * beat, get('pop_hold'), {}), (b0 + 6 * beat, get('-pop_hold'), {}), (b0 + 7 * beat, POSES['stand'], {})]
    b, names = 8, []
    for n, rep in (('hip_pop', 1), ('body_roll', 1), ('punch', 1), ('hair_whip', 1), ('twerk', 1), ('slut_drop', 2)):
        for _ in range(rep):
            keys += seq(b, MOVES[n], beat, b0)
            names.append((b0 + b * beat - .1, n.replace('_', ' ')))
            b += 4
    keys += seq(b, [(0, 'punch_R')], beat, b0)
    t0, t1 = b0 + 4 * beat, b0 + (b + 2) * beat
    ts = [t0 + i / fps for i in range(int((t1 - t0) * fps))]
    ln = Line(keys, beat, b0)
    tr = track(who, ln, ts)
    for p in tr:
        p['X'], p['Z'] = 0.0, 2.75
    lab = lambda t: next((n for a, n in reversed(names) if t >= a), '')
    jobs = [(p, t, i, lab(t)) for i, (p, t) in enumerate(zip(tr, ts))]
    pr = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1080x1920', '-r', str(fps), '-i', '-', '-ss', str(t0),
                           '-i', os.path.join(os.path.dirname(HERE), 'music', 'beat-up-chanels-slayyyter.m4a'), '-map', '0:v', '-map', '1:a', '-shortest', '-c:v', 'libx264',
                           '-pix_fmt', 'yuv420p', '-crf', '20', '-c:a', 'aac', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    with Pool(4) as pool:
        for i, f in enumerate(pool.imap(_still, jobs, chunksize=2)):
            pr.stdin.write(f.tobytes())
            if (i + 1) * 4 // len(jobs) > i * 4 // len(jobs):
                print(f'PROGRESS {(i + 1) * 100 // len(jobs)}%', flush=True)
    pr.stdin.close()
    pr.wait()
    print('done', out, len(jobs))


# ------------------------------------------------------------------------------------------------ the proof
REFS = [('1 slut drop', '7Je75oqDPz6lWsHSDE', (3, 11, 21, 37), ('drop_top', 'drop_low', 'drop_rise', 'drop_flip')),
        ('2 hip pop', 'XEHT34fdlY1hKiekO1', (0, 87, 69, 78), ('pop_hold', 'pop_R', '-pop_hold', '-pop_R')),
        ('3 body roll', 'eMOBATHB4ppjrfOniN', (3, 6, 13, 17), ('roll_1', 'roll_2', 'roll_3', 'roll_4')),
        ('4 hair whip', 'ipkKaNwMd7aYUn6E28', (4, 7, 15, 31), ('whip_mid', 'whip_dn', 'whip_up', '-whip_dn')),
        ('5 twerk', '3ohhwfAa9rbXaZe86c', (61, 71, 92, 112), ('twerk_up', 'twerk_dn', '-twerk_up', '-twerk_dn')),
        ('6 lunge and punch', 'tPmKMPVgNZuUwtSehZ', (25, 34, 30, 36), ('punch_w', 'punch_R', '-punch_w', '-punch_R'))]


def proof(out, refs, who='farage', cw=300, ch=430):
    """Each signature move: the real dancer's key moments over ours, in order. refs: a folder of the clips (ID.gif)."""
    from PIL import Image, ImageDraw
    S = 2
    cam = D.Cam(scale=S * .42)
    size = (int(1080 * .42) * S, int(1920 * .42) * S)
    bg = np.full((size[1], size[0], 3), (214, 208, 200), np.uint8)
    sheet = Image.new('RGB', (cw * 8 + 30, (2 * ch + 34) * 3), (255, 255, 255))
    d = ImageDraw.Draw(sheet)
    for i, (title, gif, frames, ours) in enumerate(REFS):
        x0, y0 = (i % 2) * (cw * 4 + 30), (i // 2) * (2 * ch + 34)
        d.text((x0 + 8, y0 + 8), title + ':  a real dancer above, Farage below', fill=(0, 0, 0), font_size=18)
        g = Image.open(os.path.join(refs, gif + '.gif'))
        for j, (f, n) in enumerate(zip(frames, ours)):
            g.seek(min(f, g.n_frames - 1))
            r = g.convert('RGB')
            k = max(cw / r.width, ch / r.height)
            r = r.resize((int(r.width * k) + 1, int(r.height * k) + 1), Image.LANCZOS)
            o = (r.width - cw) // 2
            sheet.paste(r.crop((o, 0, o + cw - 4, ch - 4)), (x0 + j * cw, y0 + 34))
            q = get(n)
            J = D.skeleton(who, q)
            cb, ib, _ = D.render(size, cam, [dict(J=J, X=0., Z=2.75, strands=D.Strands(who).step(J, 0.), face=dict(mood=q['mood']))])
            m = D.flat(cb, ib, bg, S)
            c = m.width // 2 + int(q['hx'] * .3)
            sheet.paste(m.crop((c - cw // 2, 290, c + cw // 2 - 4, 290 + ch - 4)), (x0 + j * cw, y0 + 34 + ch))
    sheet.save(out, quality=88)
    print(out, sheet.size)


if __name__ == '__main__':
    if sys.argv[1] == 'proof':
        proof(sys.argv[2], sys.argv[3])
    elif sys.argv[1] == 'clip':
        clip(sys.argv[2])
