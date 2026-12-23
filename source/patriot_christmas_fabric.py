#!/usr/bin/env python3
"""MAP  patriot_christmas_fabric: shots 8 and 9 (The Patriot Christmas Special, 23 Dec), flat 2D, 12 drawings a second. He
tears the paper off, pulls the black fabric to its width, lifts it high and bounces; it falls open facing him; he reads it in
silence; then he turns it round, and the word is square to us.

  WORDS, YANKS, HOPS ..... the clock: a stand-in for Sam's voice (mouth shapes), the three tears, the landings of the bounces
  FALL, READ, TURN ....... seconds: he lets it go; he starts to read; he starts to turn it
  drop(t) ................ how much cloth hangs from his hands (its own weight, a bob at the bottom, still)
  angle(t, v) ............ how far round the row at v is (0 its top, 1 its hem): the hem follows the hands late
  cloth(...) ............. the drawing of it, any width, drop and turn: rows of one flat colour, its back or its front by the
                           row's own angle, the hands closed over the corners. patriot_christmas.fabric draws with it too
  parcel(t), scraps(t) ... the present coming apart in his hands; the torn paper in the air (thrown, slowed, falling)
  patriot(t), santa(t) ... the two of them; picture(t): the frame at t (the clip's own clock)

    python3 source/patriot_christmas_fabric.py clip OUT.mp4 | strip OUT.jpg [T0 T1 N] | at T OUT.png
"""
import math
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import patriot_christmas as P           # noqa: E402
import patriot_christmas_leap as L      # noqa: E402
from ink import INK, open_curve         # noqa: E402
from patriot_christmas_leap import keys, smooth    # noqa: E402

FILM, V = P.FILM, P.V
FPS = 12
CUT, DUR = 5.75, 11.0
SHOTS = [('8', 0.0, CUT), ('9', CUT, DUR)]
_setup = L._setup

YANKS = [(.25, 'R'), (.58, 'L'), (.92, 'R')]
SPREAD = 1.17                           # he takes its corners and pulls it to its width
HOP = 1 / 3
HOPS = [3.75, 4.08333, 4.41667, 4.75, 5.08333, 5.41667]
HIGH = [.030, .040, .075, .085, .075, 0.0]                # how high he goes after each landing, metres
FALL = CUT + .42
READ = FALL + .55
TURN = 8.83
ROUND = .50                             # how long the turn takes
WORDS = [(1.50, 1.67, 'O'), (1.67, 1.83, 'AI'), (1.83, 2.08, 'O'), (2.25, 2.42, 'etc'), (2.42, 2.58, 'E'), (2.58, 2.75, 'O'),     # oh my god, traitor
         (2.92, 3.0, 'E'), (3.0, 3.08, 'etc'), (3.17, 3.42, 'AI'), (3.42, 3.67, 'U'),                                          # is this a brand new
         (3.75, 3.92, 'E'), (3.92, 4.08, 'etc'), (4.08, 4.33, 'AI'), (4.33, 4.42, 'etc'),                                      # militant fascist
         (4.50, 4.67, 'AI'), (4.67, 4.75, 'etc'), (4.75, 5.08, 'O'), (5.08, 5.25, 'AI'),                                       # balaclava
         (8.83, 8.92, 'E'), (9.0, 9.17, 'E'), (9.33, 9.5, 'E'), (9.58, 9.83, 'E'), (9.92, 10.0, 'O'), (10.0, 10.17, 'E')]        # it says dickhead on it
UNIT = 0.00152 * 1.78 / 1.75            # metres to one unit of his body
WIDE, PACK, OPEN = 146.0, 84.0, 320.0   # the fabric's half width, its folded and its open height, his units


WORD_V = (.31, .92)                     # the word on the front, top to bottom (shares of the cloth's height)


def shot_of(t):
    return '8' if t < CUT - 1e-6 else '9'


# ------------------------------------------------------------------------------------------------ the cloth
def drop(t):
    q = t - FALL
    if q <= 0:
        return PACK
    fell = PACK + .5 * 9.81 / UNIT * .62 * q * q            # its own weight, the air and the folds holding it back a little
    if fell < OPEN:
        return fell
    q -= math.sqrt((OPEN - PACK) * 2 * UNIT / 9.81 / .62)
    return OPEN + 20 * math.exp(-q / .16) * math.sin(2 * math.pi * 2.6 * q + .5)


def swing(t):
    """How much the hem is still moving: after the fall, after the turn."""
    a = t - FALL - .25
    b = t - TURN - ROUND - .05
    return (math.exp(-a / .30) if a > 0 else 0.0) + (.6 * math.exp(-b / .22) if b > 0 else 0.0)


def _turned(q):
    if q <= 0:
        return 0.0
    if q >= 1:
        return math.pi
    return math.pi * smooth(q)


def angle(t, v):
    late = .08 * v
    q = t - TURN - late
    a = _turned(q / ROUND)
    if q > ROUND:                                           # the hem runs past square and comes back
        r = q - ROUND
        a += .42 * v * math.exp(-r / .14) * math.sin(2 * math.pi * 2.4 * r)
    return a


def _runs(vs, side):
    """The rows in runs that show one side: [(front?, [row numbers])]."""
    out = []
    for i in range(len(vs)):
        if out and out[-1][0] == side[i]:
            out[-1][1].append(i)
        else:
            out.append((side[i], [i]))
    return out


def _lay(img, cam, art, at, s0, s1, v0, v1):
    """The word laid on the cloth: at(s, v) is where a place on the front is drawn; every dot asks which part of the word it is."""
    import numpy as np
    from PIL import Image
    from scipy.interpolate import LinearNDInterpolator
    ss, vv = np.meshgrid(np.linspace(s0, s1, 9), np.linspace(v0, v1, 15))
    pts = np.array([cam.P(*at(s, v)) for s, v in zip(ss.ravel(), vv.ravel())])
    lo, hi = np.floor(pts.min(0)).astype(int) - 1, np.ceil(pts.max(0)).astype(int) + 2
    lo, hi = np.maximum(lo, 0), np.minimum(hi, img.size)
    if (hi - lo < 3).any():
        return
    W, H = art.size
    f = LinearNDInterpolator(pts, np.stack([(ss.ravel() - s0) / (s1 - s0) * (W - 1), (vv.ravel() - v0) / (v1 - v0) * (H - 1)], 1))
    q = 3                                                   # three dots a dot, then brought down: clean edges at any squeeze
    xs, ys = np.meshgrid(np.arange(lo[0], hi[0], 1 / q) + .5 / q, np.arange(lo[1], hi[1], 1 / q) + .5 / q)
    g = f(xs, ys)
    ok = ~np.isnan(g[..., 0])
    g = np.nan_to_num(g)
    a = np.asarray(art, dtype=np.float32)
    px = a[np.clip(g[..., 1].round().astype(int), 0, H - 1), np.clip(g[..., 0].round().astype(int), 0, W - 1)] * ok[..., None]
    h, w = hi[1] - lo[1], hi[0] - lo[0]
    al = px[..., 3:4] / 255
    rgb = (px[..., :3] * al).reshape(h, q, w, q, 3).sum((1, 3))
    al = al.reshape(h, q, w, q, 1).sum((1, 3))
    rgb = rgb / np.maximum(al, 1e-6)
    top = Image.fromarray(rgb.clip(0, 255).astype('uint8'), 'RGB')
    img.paste(top.convert(img.mode), tuple(int(c) for c in lo), Image.fromarray((al[..., 0] / q / q * 255).clip(0, 255).astype('uint8'), 'L'))


def cloth(p, img, cam, a, b, h, half=WIDE, turn=None, sway=0.0, phase=0.0, folded=False, word=True, hands=None):
    """a, b: his two hands on the picture (left one first); h: how much hangs; half: its half width when square to us;
    turn(v): how far round the row at v is, radians; sway: its hem moving, 0 to 1; hands: what draws them, over the corners."""
    KNIT, RIB, SEAM = P.KNIT, P.RIB, P.SEAM
    turn = turn or (lambda v: 0.0)
    cx, top = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - 8
    slope = (b[1] - a[1]) / max(40.0, b[0] - a[0])
    n = 28 if h > PACK * 1.2 else 8

    def wide(v):
        c = math.cos(turn(v))
        w = half * (1 - .03 * v) * abs(c)
        return max(11.0, w), c < 0

    def at(s, v):
        """s -1 to 1, left to right as we see it; v 0 to 1, top to hem."""
        w, _ = wide(v)
        near = math.sin(turn(v)) * s                        # the edge swinging towards us hangs a little lower on the picture
        y = top + h * v + 7 * (1 - s * s) * (1 - v) * min(1.0, w / 90) + slope * s * w * (1 - v) + 13 * near * v
        x = cx + s * w + sway * 13 * v * v * math.sin(phase * 1.6 + 2.6 * v)
        lip = 4.5 * math.sin(5.2 * s + .7) + sway * 10 * math.sin(4.4 * s + phase)
        return x, y + lip * v ** 6 * min(1.0, w / 90)

    vs = [i / n for i in range(n + 1)]
    side = [wide(v)[1] for v in vs]
    runs = _runs(vs, side)
    for k, (front, ids) in enumerate(runs):
        rows = [vs[i] for i in ids]
        if k + 1 < len(runs):                               # one side meets the other where the cloth is edge on
            rows.append(vs[runs[k + 1][1][0]])
        if len(rows) < 2:
            rows = [max(0.0, rows[0] - 1 / n), rows[0]]
        v0, v1 = rows[0], rows[-1]
        across_ = [i / 12 * 2 - 1 for i in range(13)]
        edge = [at(s, v0) for s in across_] + [at(1, v) for v in rows[1:]] + [at(s, v1) for s in across_[::-1]][1:] + [at(-1, v) for v in rows[::-1]][1:-1]
        p.poly(edge, KNIT, INK, 2.6)
        w_mid = wide((v0 + v1) / 2)[0]
        ribs = 14 if w_mid > 80 else 8 if w_mid > 36 else 4 if w_mid > 18 else 0
        for i in range(1, ribs):
            s = 2 * i / ribs - 1
            pts = [at(s, v) for v in rows if .045 <= v <= .97]
            if len(pts) > 1:
                p.line(pts, RIB, 1.6)
        if v1 == 1.0 and not folded:
            u = 1 - 14 / h
            p.line([at(s * .97, u) for s in across_], SEAM, 2.0)
        if folded:
            for u in (.34, .67):
                p.line([at(s * .98, u) for s in across_], SEAM, 2.2)
        if front and word:
            lo, hi = max(v0, .10), min(v1, .24)
            if hi - lo > .1:
                hole = []
                for i in range(40):
                    q = i * math.pi / 20
                    hole.append(at(.6 * math.copysign(abs(math.cos(q)) ** .5, math.cos(q)), .17 + .07 * math.copysign(abs(math.sin(q)) ** .6, math.sin(q))))
                p.poly(hole, (14, 14, 17), SEAM, 4.0)
            lo, hi = max(v0, WORD_V[0]), min(v1, WORD_V[1])
            if hi - lo > .05:
                art = P.word_art()
                W, H = art.size
                q0, q1 = ((v - WORD_V[0]) / (WORD_V[1] - WORD_V[0]) * H for v in (lo, hi))
                art = art.crop((0, int(q0), W, max(int(q0) + 2, int(q1))))
                _lay(img, cam, art, at, -.955, .955, lo, hi)
    if hands:
        hands()


# ------------------------------------------------------------------------------------------------ the paper
PAPER, INSIDE, RIBBON = (34, 104, 66), (222, 226, 214), (226, 60, 56)
VT = 1.25                               # how fast torn paper falls once the air has hold of it, metres a second


def _jag(seed, n, amp):
    r = random.Random(seed)
    return [r.uniform(-amp, amp) for _ in range(n)]


def parcel(t):
    """The present between his hands, coming apart: the right end goes, then the left, then what is left of it."""
    def draw(p, img, cam, j, yaw):
        a, b = P._hand(j, 'L', yaw), P._hand(j, 'R', yaw)
        if t < YANKS[0][0]:
            return P.gift('both')(p, img, cam, j, yaw)
        cx, cy = keep(t, a, b)
        s = 44
        p.poly([(cx - s, cy - s * .62), (cx + s, cy - s * .62), (cx + s, cy + s * .72), (cx - s, cy + s * .72)], P.KNIT, INK, 2.2)
        for k in (-.18, .28):
            p.line([(cx - s + 3, cy + s * k), (cx + s - 3, cy + s * k)], P.SEAM, 2.0)
        if t < YANKS[2][0]:
            x0 = cx - s - 3 if t < YANKS[1][0] else cx - s * .30
            x1 = cx + s * .32
            ys = [cy - s * .70 + i * s * 1.5 / 6 for i in range(7)]
            right = [(x1 + d, y) for d, y in zip(_jag(3, 7, 9), ys)]
            left = [(x0, y) for y in ys] if t < YANKS[1][0] else [(x0 + d, y) for d, y in zip(_jag(5, 7, 9), ys)]
            p.poly(left + right[::-1], PAPER, INK, 2.2)
            p.poly([(x + 7, y) for x, y in right] + right[::-1], INSIDE, INK, 1.8)       # the torn edge's white inside
        hands_over(p, j, yaw)
    return draw


def keep(t, a, b):
    """The middle of the present: between the hands, or by the one that still holds it."""
    for q, s in YANKS:
        if 0 <= t - q < .25:
            h = a if s == 'R' else b
            return h[0] + (48 if s == 'R' else -48), h[1] - 8
    return (a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - 8


def hands_over(p, j, yaw, order='LR'):
    for s in order:
        q = P._hand(j, s, yaw)
        p.ell(q[0], q[1], 26, 26, P.C.who('patriot')[0]['skin'], INK, 2.4)


def _px(t0):
    """Pixels a metre, and where the middle of the present is on the picture."""
    lens = P.lens('waist')
    k = lens.ppm(P.LAP_D)
    x, y = lens.p(P.across('waist', P.LAP_X), P.LAP_D, 1.056)
    return k, x, y


def _scraps():
    out = []
    for n, (t0, s) in enumerate(YANKS):
        r = random.Random(40 + n)
        sg = 1 if s == 'R' else -1
        for i in range(13 if n < 2 else 16):
            big = i < 2
            out.append(dict(t0=t0 + r.uniform(0.0, .13), x=r.uniform(-.02, .07) * sg, y=r.uniform(-.03, .03), v=(sg * r.uniform(.6, 4.6) if n < 2 else r.uniform(-4.4, 4.4), -r.uniform(1.6, 5.2)),
                            size=r.uniform(.050, .066) if big else r.uniform(.016, .036), spin=r.uniform(5, 11), roll=r.uniform(-4, 4), a=r.uniform(0, 6.3),
                            shape=[r.uniform(.62, 1.1) for _ in range(6)], colour=RIBBON if i % 4 == 3 else PAPER, sway=r.uniform(.015, .04)))
    return out


SCRAPS = _scraps()


def scraps(t):
    def draw(p, img, cam):
        k, cx, cy = _px(t)
        tau = VT / 9.81
        for w in SCRAPS:
            q = t - w['t0']
            if q < 0:
                continue
            e = tau * (1 - math.exp(-q / tau))
            x = w['x'] + w['v'][0] * e + w['sway'] * math.sin(5 * q + w['a']) * min(1.0, q / .3)
            y = w['y'] + w['v'][1] * e + VT * (q - e)
            X, Y, z = cx + x * k, cy + y * k, w['size'] * k
            if Y - z > 1930:
                continue
            thin = math.cos(w['spin'] * q + w['a'])         # it tumbles: thin, then its white inside
            c, s = math.cos(w['a'] + w['roll'] * q), math.sin(w['a'] + w['roll'] * q)
            pts = []
            for i, d in enumerate(w['shape']):
                u = i * math.pi / 3
                px, py = z * d * math.cos(u), z * d * .8 * math.sin(u) * max(.18, abs(thin))
                pts.append((X + px * c - py * s, Y + px * s + py * c))
            p.poly(pts, w['colour'] if thin > 0 or w['colour'] == RIBBON else INSIDE, INK, 2.0)
    return draw


# ------------------------------------------------------------------------------------------------ The Patriot
def hop(t):
    """(how far his hips are off the lap, how far the lap is pressed, how fast he is going up: -1 to 1) at t, metres."""
    for t0, top in zip(HOPS, HIGH):
        q = (t - t0) / HOP
        if 0 <= q < 1 and top:
            up = 4 * top * q * (1 - q)
            sink = .030 * top / .075 * math.exp(-(q * HOP) / .05)
            return up, sink, (1 - 2 * q) * top / .075
    q = t - HOPS[-1]
    if q >= 0:
        return 0.0, .032 * math.exp(-q / .06) * math.cos(12 * q), 0.0
    return 0.0, 0.0, 0.0


GRIP = {'L': (-47, 268, 215), 'R': (47, 268, 215)}


def grip(t):
    """Where his two hands are."""
    if t < SPREAD:
        at = dict(GRIP)
        jolt = 0.0
        for q, s in YANKS:
            u = t - q
            sg = 1 if s == 'R' else -1
            far = (sg * 208, 170 if s == 'R' else 250, 190)
            if -.17 < u < .30:
                k = keys(u, (-.17, 0.0), (-.03, -.10), (.09, 1.0, 'out'), (.15, .95), (.30, 0.0))
                at[s] = tuple(m + (n - m) * k for m, n in zip(GRIP[s], far))
                jolt = keys(u, (-.03, 0.0), (.09, 1.0, 'out'), (.30, 0.0))
                o = 'L' if s == 'R' else 'R'
                at[o] = (GRIP[o][0] - sg * 16 * jolt, GRIP[o][1] + 8 * jolt, GRIP[o][2])
        return at
    half, y, z = keys(t, (SPREAD, (47.0, 268.0, 215.0)), (SPREAD + .32, (WIDE, 205.0, 190.0), 'out'), (3.08, (WIDE, 205.0, 190.0)),
                      (3.42, (WIDE, -14.0, 150.0), 'out'), (3.75, (WIDE, 10.0, 150.0)))
    a = angle(t, 0.0)
    y += 12 * hop(t)[2]                                     # going up his hands trail, coming down they float
    y += 3 * math.sin(math.pi * max(0.0, min(1.0, (t - TURN) / ROUND)))
    half = max(20.0, half * abs(math.cos(a)))
    dz = 34 * math.sin(a)
    return {'L': (-half, y, z - dz), 'R': (half, y, z + dz)}


def cloth_in_hands(t):
    def draw(p, img, cam, j, yaw):
        a, b = P._hand(j, 'L', yaw), P._hand(j, 'R', yaw)
        if a[0] > b[0]:
            a, b = b, a
        folded = t < FALL
        half = max(44.0, (b[0] - a[0]) / 2) if t < TURN else WIDE
        h = drop(t)
        if t < SPREAD + .32:
            h = keys(t, (SPREAD, 59.0), (SPREAD + .32, PACK))
        if folded:
            h -= 9 * hop(t)[2]                              # the loose end trails him
        cloth(p, img, cam, a, b, h, half, turn=lambda v: angle(t, v), sway=swing(t), phase=2 * math.pi * 2.2 * (t - FALL), folded=folded,
              hands=lambda: hands_over(p, j, yaw))
    return draw


def mouth(t):
    return next((s for a, b, s in WORDS if a - 1e-6 <= t < b - 1e-6), None)


def reading(t):
    """His eyes along the word: it faces him, so his left to right is our right to left. Once through, then again, slower."""
    q = t - READ
    if q < 0 or t >= TURN:
        return None
    if q < .85:
        return .42 - .84 * round(q / .85 * 5) / 5
    if q < 1.0:
        return .42
    return .42 - .84 * round(min(1.0, (q - 1.0) / .95) * 4) / 4


def patriot(t):
    up, sink, going = hop(t)
    at = grip(t)
    face = {}
    m = mouth(t)
    if m:
        face['mouth'] = 'v:' + m
    lean = nod = tilt = 0.0
    head = None                                             # which way his head is (None: with his body, square to us)
    if t < SPREAD:                                          # head down over it, all hurry
        nod = 2.2
        for q, s in YANKS:
            k = keys(t - q, (-.05, 0.0), (.08, 1.0, 'out'), (.30, 0.0))
            tilt += (4 if s == 'R' else -4) * k
            lean -= 3 * k
        face.update(gaze_dy=.9, wide=.35, brow_up=.02)
    elif t < CUT + .30:                                     # his comic moment: the widest eyes of the film
        joy = smooth((t - SPREAD) / .2)
        face.update(wide=.35 + .65 * joy, brow_up=.02 + .035 * joy, gaze_dy=.9 * (1 - smooth((t - 1.33) / .1)))
        nod = 2.2 * (1 - joy) - 1.0 * keys(t, (3.08, 0.0), (3.42, 1.0, 'out'), (3.9, 0.0))
        if t < 1.95:                                        # "oh my god": all eyes on it
            face['look'] = 0.0
        elif t < 3.02 or t >= 3.62:                         # "traitor", to Santa, as if it were "mate"; and he is asking him: "militant fascist balaclava?!"
            face.update(look=-.75, gaze_dy=.2)
            head = -45
            tilt = -3.0 * (t < 3.02)
        else:                                               # "brand new": up it goes, and his eyes with it
            face.update(gaze_dy=-.5)
        nod += 1.2 * max(0.0, -going) * (t > 3.7)
        lean = 2.0 * going * (t > 3.7)
    elif t < TURN:                                          # it falls open; he looks; he reads; he does not like it
        n = keys(t, (READ, 0.0), (READ + .5, .45), (READ + 1.0, .6), (READ + 1.5, 1.0))
        w = keys(t, (CUT + .30, 1.0), (READ, 0.0))
        face.update(wide=w, sly=n, squint=.75 * n, frown=.05 * n, brow_up=.055 * (1 - smooth((t - FALL) / .5)), gaze_dy=.75 * smooth((t - FALL) / .2), look=reading(t) or 0.0)
        nod = 1.3 * smooth((t - FALL) / .4)
    else:                                                   # flat, and to Santa: only his narrowed eyes slide round to him (note 19)
        k = smooth((t - TURN - .02) / .22)
        face.update(sly=1.0 - .35 * k, squint=.75 - .3 * k, frown=.05, gaze_dy=.15 * k, look=-1.0 * k, brow_up=0.0)
        nod = 1.3 * (1 - smooth((t - TURN) / .35))
    P_shin = 6 + 26 * max(0.0, going) if 3.7 < t < HOPS[-1] else 6 * math.exp(-max(0.0, t - HOPS[-1]) / .2) * (t > 3.7)
    arms = {s: (at[s], 'down') for s in 'LR'}
    over = (parcel(t),) if t < SPREAD else (cloth_in_hands(t),)
    return P.on_lap(yaw=0, head_yaw=head, up=up - sink, lean=lean, nod=nod, tilt=tilt, shin=P_shin, arms=arms, over=over, **face)


# ------------------------------------------------------------------------------------------------ the two who watch
def santa(t):
    import patriot_christmas_talk as K                      # his four stages (note 20)
    up, sink, going = hop(t)
    if t < CUT + .30:
        ow = 0.0
        for t0, top in zip(HOPS[:-1], HIGH):
            q = t - t0
            if 0 <= q < HOP:
                ow = max(ow, min(1.0, .45 + top / .11) * (1 - .45 * smooth(q / HOP)))
        if t >= HOPS[-1]:
            ow = keys(t, (HOPS[-1], 1.0), (CUT, .65), (CUT + .30, 0.0))
        worry = smooth((t - 3.62) / .4)                     # he hoped it would do; "militant" ends that
        face = K.mix(K.st('kind', smile=.8, corners=1.2), K.st('horrified'), worry)      # still white from what he was told; now it is worse
        face = K.mix(face, dict(K.PALED, corners=-1.4, squint=1.0, frown=.12, brow_up=.0, lip_scale=.75), ow)
        if ow > .8:
            face['mouth'] = 'v:E'
        return P.santa_sits(lean=-4 + 5 * ow, nod=1.4 * ow, tilt=-3.5 * ow, sink=sink, **face)
    d = smooth((t - FALL - .5) / .25)                      # he can see the front of it from where he sits
    s = smooth((t - TURN - .1) / .3)
    face = K.st('horrified', wide=.6 + .4 * d, gaze_dy=.55 * d * (1 - s) if 7.0 < t < TURN - .7 or TURN < t < TURN + .55 else -.2)
    if t > TURN + .55:                                      # the word is out: anywhere but at him
        face.update(look=-.15, gaze_dy=-.3)
    return P.santa_sits(lean=-4 - 2.5 * d, tilt=-1.5 * d - 3.0 * s, sink=0.0, **face)


def actors(t):                               # (she stands a hand further off here: no elbow of hers at the picture's edge)
    worry = smooth((t - 1.9) / .4)
    return [santa(t), patriot(t), P.elf(x=1.12, wide=.5 + .4 * worry, brow_up=.04 + .01 * worry, look=-.6)]


def picture(t):
    _, sink, _ = hop(t)
    return P.frame('waist', actors(t), sink=sink, rock=0.0, over=(scraps(t),) if t < 4.0 else ())


if __name__ == '__main__':
    L.main(sys.modules['__main__'], sys.argv)
