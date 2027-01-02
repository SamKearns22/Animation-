#!/usr/bin/env python3
"""MAP  places_mideast: the Middle East from very high up at dawn, missiles crossing both ways until the whole map is arcs (This Again shot 7, 2 Jan 2027). Flat shapes, one line, a still camera, no words, no flags.
Coasts, borders, lakes, rivers and mountains are true: source/mideast_map.json, from Natural Earth (public domain). The dawn is true too: where the sun stood at 03:45 world time on 2 January (up over Dubai, on the
horizon at Tehran, Tel Aviv still dark), laid on in hard-edged steps.

  paint(img, t) ........ the whole picture, t = seconds of the shot (0 to about 9.5)
  START ................ [seconds on the film's clock when the shot begins]; or the word `start` in the places file: `mideast: x -1 to 1, z 0 to 2, depth 3, start 47.5`
  CAM .................. where we look from: degrees east, degrees north, km up; the place looked at; dots of lens; where that place sits on the page
  page(lon, lat, up) ... degrees (and km up) to dots on the 1080 page, and whether it is this side of the world's edge
  PER_BEAT ............. how many are launched on each beat of .375 s, from three beats before the cut. Every launch and every landing is on a beat; late ones spread a little round it
  IRAN, BASES, ISRAEL .. where they fly from and to: (degrees east, degrees north, how often, how far they spread)
  arcs() ............... every missile: launch, landing, its way through the air, whose it is
    python3 source/places_mideast.py OUT.jpg T [T ...]      stills in the house look, side by side
"""
import functools
import json
import os
import sys

import cv2
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import blast as B                                              # noqa: E402
import rustic                                                  # noqa: E402
from ink import INK                                            # noqa: E402
from places_telaviv import Pen, VIEW_K, turned, zoomed         # noqa: E402

START = [0.]
BEAT = .375
W, H = 1080, 1920
R = 6371.
CAM = dict(eye=(47., 18., 4600.), to=(47., 31.), lens=1900., put=(522, 930))

SEA, SHOAL = (86, 128, 146), (112, 152, 162)
LAND = [(206, 182, 138), (190, 166, 124), (216, 196, 156), (178, 160, 122), (200, 172, 128)]
GREEN = (150, 152, 112)
TONES = {'Iran': (204, 150, 104), 'Israel': (226, 212, 176), 'Palestine': (206, 190, 154), 'Saudi Arabia': (216, 194, 150), 'Iraq': (188, 166, 124), 'Turkey': (172, 160, 116), 'Egypt': (212, 190, 142), 'Yemen': (190, 162, 116),
         'Oman': (204, 176, 130), 'United Arab Emirates': (224, 204, 164), 'Qatar': (232, 214, 176), 'Bahrain': (232, 214, 176), 'Kuwait': (228, 208, 168), 'Syria': (204, 184, 140), 'Jordan': (184, 164, 124), 'Lebanon': (170, 156, 114),
         'Afghanistan': (184, 158, 118), 'Pakistan': (196, 172, 126), 'Turkmenistan': (212, 190, 146), 'Sudan': (198, 172, 124), 'Ethiopia': (164, 154, 110), 'Eritrea': (184, 158, 114), 'Somalia': (198, 174, 130), 'Djibouti': (206, 184, 140),
         'Georgia': (150, 148, 110), 'Armenia': (176, 158, 118), 'Azerbaijan': (162, 154, 114), 'Kazakhstan': (186, 172, 130), 'Uzbekistan': (198, 178, 134), 'Russia': (152, 150, 116), 'Ukraine': (160, 156, 116), 'India': (166, 156, 112)}
DAY = [(-90, (.46, .51, .66)), (-13.5, (.60, .62, .73)), (-7, (.79, .74, .79)), (-1.5, (.97, .87, .80)), (4.5, (1.06, 1.0, .88))]      # the sun's height in degrees, and what it does to every colour
SPACE, AIR = (17, 19, 30), [(118, 150, 170), (72, 98, 128), (38, 50, 76)]
SUN = (-22.9, 124.8)                                           # the point it stands over at 03:45, 2 January
THEIRS, OURS = [(.16, (255, 232, 190), 5), (.9, (244, 120, 58), 4), (2.3, (214, 84, 44), 3), (6.5, (168, 62, 42), 2)], [(.16, (255, 255, 246), 5), (.9, (236, 240, 232), 4), (2.3, (196, 212, 218), 3), (6.5, (150, 172, 186), 2)]

PER_BEAT = [1, 1, 1] + [1, 1, 1, 2, 1, 2, 2, 3, 3, 4, 4, 5, 6, 6, 7, 8, 10, 11, 13, 14, 16, 17, 18, 18]
IRAN = [(47.1, 34.4, 3, .7), (46.3, 37.9, 2, .6), (48.4, 33.4, 3, .6), (51.5, 32.7, 3, .8), (52.5, 29.6, 3, .7), (50.9, 34.7, 2, .6), (53.4, 35.6, 2, .7), (55.6, 30.6, 1, .9), (56.2, 27.4, 2, .6), (54.3, 31.9, 1, .8), (48.9, 31.3, 2, .5), (51.3, 35.6, 2, .5), (58.6, 33.2, 2, 1.1), (58.9, 35.9, 2, .7), (60.3, 29.6, 1, .6), (57.3, 30.0, 2, .8)]
ISRAEL = [(34.85, 32.05, 4, .1), (34.95, 31.1, 3, .22), (35.25, 32.75, 3, .12)]
BASES = [(47.6, 29.25, 3, .28), (50.58, 26.08, 2, .07), (51.25, 25.2, 3, .2), (54.5, 24.2, 3, .55)]
TOWNS = [(31.2, 30.0), (29.9, 31.2), (31.3, 30.6), (32.3, 31.2), (32.6, 29.9), (31.2, 27.2), (32.7, 25.7), (32.9, 24.1), (34.8, 32.1), (35.0, 32.8), (34.6, 31.6), (35.2, 31.8), (35.9, 31.9), (35.5, 33.9), (36.3, 33.5), (37.1, 36.2), (36.7, 34.7),
         (35.8, 35.5), (33.4, 35.2), (32.9, 39.9), (29.0, 41.0), (35.3, 37.0), (37.4, 37.1), (40.2, 37.9), (41.3, 39.9), (39.7, 41.0), (36.3, 41.3), (35.5, 38.7), (39.2, 21.5), (39.8, 21.4), (39.6, 24.5), (36.6, 28.4), (38.0, 24.1), (41.7, 27.5),
         (44.4, 33.3), (43.1, 36.3), (44.0, 36.2), (47.8, 30.5), (44.3, 32.0), (45.3, 35.5), (44.8, 41.7), (44.5, 40.2), (49.9, 40.4), (46.3, 38.1), (32.5, 15.6), (38.9, 15.3), (38.7, 9.0), (37.2, 19.6), (42.5, 18.2), (44.2, 15.4), (30.7, 46.5), (39.7, 47.2), (41.0, 45.0), (47.5, 42.9), (48.0, 46.3)]


# ------------------------------------------------------------------------------------------------ the camera
def ball(lon, lat, up=0.):
    lon, lat = np.radians(lon), np.radians(lat)
    return np.stack([np.cos(lat) * np.cos(lon), np.cos(lat) * np.sin(lon), np.sin(lat)], -1) * (1 + np.asarray(up, float) / R)[..., None]


@functools.lru_cache(None)
def _cam():
    e = ball(np.array(CAM['eye'][0]), np.array(CAM['eye'][1]), np.array(CAM['eye'][2]))
    f = ball(np.array(CAM['to'][0]), np.array(CAM['to'][1])) - e
    f /= np.linalg.norm(f)
    r = np.cross(f, (0, 0, 1.))
    r /= np.linalg.norm(r)
    return e, f, r, np.cross(r, f)


def put(v):
    """Points in space (the world is 1 across from its middle) to the page."""
    e, f, r, u = _cam()
    d = v - e
    z = np.maximum(d @ f, 1e-3)
    return np.stack([CAM['put'][0] + CAM['lens'] * (d @ r) / z, CAM['put'][1] - CAM['lens'] * (d @ u) / z], -1)


def seen(v):
    return v @ _cam()[0] > 1.


def page(lon, lat, up=0.):
    v = ball(np.asarray(lon, float), np.asarray(lat, float), np.asarray(up, float))
    return put(v), seen(v)


def edge(v):
    """What is round the back is moved up to the world's edge, so a land that goes over it is still one shape."""
    e = _cam()[0]
    far = np.linalg.norm(e)
    n = e / far
    c = v @ n
    hid = c < 1 / far
    if hid.any():
        s = v[hid] - c[hid, None] * n
        s /= np.maximum(np.linalg.norm(s, axis=1), 1e-9)[:, None]
        v = v.copy()
        v[hid] = n / far + s * np.sqrt(1 - 1 / far ** 2)
    return v, hid


def shape(ring):
    a = np.asarray(ring, float)
    v, hid = edge(ball(a[:, 0], a[:, 1]))
    return None if hid.all() else put(v)


def rim(k=1.):
    """The world's edge (k a little over 1: the air round it)."""
    e = _cam()[0]
    far = np.linalg.norm(e)
    n = e / far
    a = np.cross(n, (0, 0, 1.))
    a /= np.linalg.norm(a)
    b = np.cross(n, a)
    th = np.linspace(0, 2 * np.pi, 720, endpoint=False)[:, None]
    q = put(n * k * k / far + (a * np.cos(th) + b * np.sin(th)) * k * np.sqrt(max(1e-6, 1 - (k / far) ** 2)))
    return np.clip(q, -9000, 9000)


def sun_height(w, h, k):
    """Degrees of the sun above the horizon at every dot of the page."""
    e, f, r, u = _cam()
    X, Y = np.meshgrid(np.arange(w) / k, np.arange(h) / k)
    d = f + ((X - CAM['put'][0]) / CAM['lens'])[..., None] * r - ((Y - CAM['put'][1]) / CAM['lens'])[..., None] * u
    d /= np.linalg.norm(d, axis=-1, keepdims=True)
    b = d @ e
    q = np.maximum(b * b - (e @ e - 1), 0)
    v = e + d * (-b - np.sqrt(q))[..., None]
    s = ball(np.array(SUN[1]), np.array(SUN[0]))
    return np.degrees(np.arcsin(np.clip(v @ s, -1, 1)))


# ------------------------------------------------------------------------------------------------ the map
@functools.lru_cache(None)
def data():
    return json.load(open(os.path.join(HERE, 'mideast_map.json')))


def cloud(p, x, y, w, h, seed):
    r = np.random.default_rng([6, seed])
    v = np.linspace(0, 1, 40)
    f = lambda: 1 + .35 * np.sin(v * r.uniform(9, 20) + r.uniform(0, 6)) + .2 * np.sin(v * 31 + r.uniform(0, 6))          # noqa: E731
    top, low = np.sin(np.pi * v) ** .6 * f(), np.sin(np.pi * v) ** .6 * f() * .6
    bend = h * 1.3 * np.sin(np.pi * v * .9 + r.uniform(-.5, .5))
    return np.r_[np.stack([x - w + 2 * w * v, y + bend - h * top], 1), np.stack([x - w + 2 * w * v, y + bend + h * low], 1)[::-1]]


@functools.lru_cache(4)
def ground(w, h):
    """Everything that never moves."""
    a = np.zeros((h, w, 3), np.uint8)
    a[:] = SPACE
    p = Pen(a)
    r = np.random.default_rng(3)
    for x, y in r.uniform((0, 0), (W, 420), (34, 2)):
        p.dot(x, y, r.uniform(1., 1.8), (150, 156, 170))
    for c, k in zip(AIR[::-1], (1.03, 1.018, 1.008)):
        p.fills([rim(k)], c)
    world = np.zeros((h, w), np.uint8)
    cv2.fillPoly(world, [p.q(rim())], 255, cv2.LINE_8, 4)
    m = np.zeros_like(a)
    q = Pen(m)
    m[:] = SEA
    D = data()
    lands = [(n, s) for n, rings in D['lands'].items() for s in (shape(g) for g in rings) if s is not None]
    dry = np.zeros((h, w), np.uint8)
    for _, s in lands:
        cv2.fillPoly(dry, [q.q(s)], 255, cv2.LINE_8, 4)
    lakes = [s for s in (shape(g) for g in D['lakes']) if s is not None]
    e = int(13 * p.k) | 1
    near = cv2.dilate(dry, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * e + 1, 2 * e + 1)))
    m[near > 0] = SHOAL
    for i, (n, s) in enumerate(lands):
        q.fills([s], TONES.get(n, LAND[sum(map(ord, n)) % 5]))
    for n, rings in D['hills'].items():                                     # mountains: one darker flat shape, and short ridges down its length
        if n in ('ETHIOPIAN HIGHLANDS', 'Hadhramaut', 'DECCAN PLATEAU', 'WESTERN GHATS', 'Satpura Range', 'Vindhya Range'):
            continue
        for g in rings:
            s = shape(g)
            if s is None:
                continue
            lay = np.zeros((h, w), np.uint8)
            cv2.fillPoly(lay, [q.q(s)], 255, cv2.LINE_8, 4)
            on = (lay > 0) & (dry > 0)
            m[on] = (m[on] * .875).astype(np.uint8)
            x0, y0, x1, y1 = s[:, 0].min(), s[:, 1].min(), s[:, 0].max(), s[:, 1].max()
            rr = np.random.default_rng([9, len(n), int(x0) + 9999])
            for yy in np.arange(y0 + 9, y1, 21):
                for xx in np.arange(x0 + rr.uniform(4, 20), x1, 29):
                    X, Y, z = xx + rr.uniform(-6, 6), yy + rr.uniform(-4, 4), rr.uniform(6, 10)
                    if 4 < X < W - 4 and 4 < Y < H - 4 and on[int(Y * p.k), int(X * p.k)] and on[int(Y * p.k), int(min(W - 1, X + z) * p.k)]:
                        c = tuple(int(v * .78) for v in m[int(Y * p.k), int(X * p.k)])
                        q.line([(X - z, Y + z * .6), (X - z * .1, Y - z * .55), (X + z, Y + z * .6)], c, dots=2)
    for s in lakes:
        q.poly(s, SHOAL, 1)
    for n, g in D['rivers']:
        g = np.asarray(g, float)
        v, hid = edge(ball(g[:, 0], g[:, 1]))
        if not hid.any():
            q.line(put(v), SEA, dots=4 if 'Nile' in n or 'Euphrates' in n or 'Tigris' in n else 2)
    hi = sun_height(w, h, p.k)
    wave = np.sin(np.arange(h)[:, None] / p.k / 47.) * .35 + np.sin(np.arange(h)[:, None] / p.k / 19. + 1) * .15
    tint = np.ones((h, w, 3), np.float32) * DAY[0][1]
    for low, c in DAY[1:]:
        tint[hi + wave > low] = c
    m[:] = np.clip(m * tint, 0, 255).astype(np.uint8)
    for n, s in lands:                                                      # borders first, in a soft line; the coast over them in ink
        q.line(np.r_[s, s[:1]], (92, 74, 62), 1)
    coast, _ = cv2.findContours(dry, cv2.RETR_LIST, cv2.CHAIN_APPROX_NONE)
    lw = q.wide(2)
    for c in coast:
        if len(c) > 7:
            cv2.polylines(m, [cv2.approxPolyDP(c, .8, True)], True, INK, lw, cv2.LINE_AA)
    for x, y in TOWNS:
        (X, Y), on = page(x, y)
        if on and 0 < X < W and 0 < Y < H and hi[int(Y * p.k), int(X * p.k)] < -3:
            q.dot(X, Y, 2.6, (246, 204, 124))
    for i, (x, y, cw, ch) in enumerate(((900, 1590, 150, 13), (770, 1640, 110, 9), (560, 1800, 190, 14), (1010, 1290, 90, 8), (80, 690, 110, 8), (300, 430, 130, 7))):
        s = cloud(q, x, y, cw, ch, i)
        c = tuple(int(v) for v in np.clip(np.array((222, 218, 208)) * tint[min(h - 1, int(y * p.k)), min(w - 1, int(x * p.k))], 0, 255))
        q.fills([s], c)
    a[world > 0] = m[world > 0]
    p.line(np.r_[rim(), rim()[:1]], INK, 2)
    return a


# ------------------------------------------------------------------------------------------------ what flies
class Arc:
    N = 90

    def __init__(self, a, b, t0, t1, theirs, seed):
        self.t0, self.t1, self.theirs, self.seed = t0, t1, theirs, seed
        va, vb = ball(np.array(a[0]), np.array(a[1])), ball(np.array(b[0]), np.array(b[1]))
        om = np.arccos(np.clip(va @ vb, -1, 1))
        u = np.linspace(0, 1, self.N + 1)[:, None]
        v = (np.sin((1 - u) * om) * va + np.sin(u * om) * vb) / np.sin(om)
        r = np.random.default_rng([31, seed])
        up = om * r.uniform(.15, .62) * min(1, .22 / om) * (4 * u * (1 - u)) ** .9
        side = np.cross(va, vb)
        v = v + side / np.linalg.norm(side) * om * r.uniform(-.16, .16) * (4 * u * (1 - u))      # no two take quite the same way, so the map fills
        self.way = put(v * (1 + up))
        self.end = self.way[-1]

    def i(self, t):
        return float(np.clip((t - self.t0) / (self.t1 - self.t0), 0, 1)) * self.N

    def bit(self, a, b):
        """The way between two places on it (they may fall between its points)."""
        q = [self.way[int(a)] + (self.way[min(self.N, int(a) + 1)] - self.way[int(a)]) * (a % 1)]
        q += list(self.way[int(a) + 1:int(np.ceil(b))])
        return np.array(q + [self.way[int(b)] + (self.way[min(self.N, int(b) + 1)] - self.way[int(b)]) * (b % 1)])

    def trail(self, p, t):
        if t <= self.t0:
            return
        bits, young = [], 0.
        for old, col, wide in THEIRS if self.theirs else OURS:
            a, b = self.i(t - old), self.i(t - young)
            if b > a:
                bits.append((self.bit(a, b), col, wide))
            young = old
        for q, _, wide in bits:
            p.line(q, INK, dots=wide + 2)
        for q, col, wide in bits[::-1]:
            p.line(q, col, dots=wide)

    def head(self, p, t):
        if not self.t0 <= t < self.t1:
            return
        i = self.i(t)
        x, y = self.bit(i, i)[0]
        d = self.way[min(self.N, int(i) + 2)] - self.way[max(0, int(i) - 1)]
        th = float(np.arctan2(d[1], d[0]))
        p.poly(turned([(-8, -3), (-27, 0), (-8, 3)], x, y, th, 1.), (250, 186, 84), 1)
        p.poly(turned([(-9, -4), (-14, -8), (-2, -4), (9, -3.5), (19, 0), (9, 3.5), (-2, 4), (-14, 8), (-9, 4)], x, y, th, 1.), (176, 58, 44) if self.theirs else (240, 240, 232), 1)


def _pick(r, where):
    q = np.array([w[2] for w in where], float)
    x, y, _, s = where[r.choice(len(where), p=q / q.sum())]
    return x + r.uniform(-s, s), y + r.uniform(-s, s) * .8


@functools.lru_cache(None)
def arcs():
    out, r, n = [], np.random.default_rng(12), 0
    for b, many in enumerate(PER_BEAT):
        for j in range(many):
            theirs = n % 2 == 0 if n < 12 else r.random() < .54
            israel = n % 4 < 2 if n < 12 else r.random() < .5                 # Israel or the Gulf bases, turn about at first so the map is understood
            a, c = _pick(r, IRAN), _pick(r, ISRAEL if israel else BASES)
            beats = (5 if israel else 4) + (r.integers(0, 2) if n > 8 else 0)
            loose = r.uniform(-.14, .14) if many > 4 and j else 0.
            t0 = (b - 3) * BEAT + loose
            out.append(Arc(a if theirs else c, c if theirs else a, t0, t0 + beats * BEAT, theirs, n))
            n += 1
    return out


def paint(img, t):
    """The whole picture on a PIL page."""
    from PIL import Image
    w, h = img.size
    a = ground(w, h).copy()
    p = Pen(a)
    every = arcs()
    for s in every:                                                         # what burns on where one came down
        if t > s.t1 + .25:
            r = np.random.default_rng([41, s.seed])
            x, y = s.end
            g = min(1., (t - s.t1) / .6) * (1 + .18 * np.sin(t * 9 + s.seed))
            z = r.uniform(5., 8.) * g
            p.poly(B.LUMP[s.seed % len(B.LUMP)] * z + (x, y), (206, 84, 34), 1)
            p.fills([B.LUMP[(s.seed + 5) % len(B.LUMP)] * z * .5 + (x, y + 1)], (244, 176, 72))
    for s in every:
        s.trail(p, t)
    for s in every:
        s.head(p, t)
    for s in every:
        if s.t1 <= t < s.t1 + 2.5:
            r = np.random.default_rng([42, s.seed])
            x, y = s.end
            for _, one in B.Burst(700 + s.seed, (x / 10, -y / 10, 1000.), s.t1, r.uniform(2.6, 4.4), look='day', n=9, slow=.75).items(VIEW_K(p.k), t):
                one(a)
    img.paste(Image.fromarray(a))
    rustic.mine(img, (0, 0, w, h), np.ones((h, w), bool))
    return img


# ------------------------------------------------------------------------------------------------ the word for places.py
from places_parts import kind    # noqa: E402


@kind('mideast', params={'start': 'n'}, defaults={'start': None}, band=True)
def mideast(p, img, cam, a, t):
    """All of shot 7 in one line. `start`: the second on the film's clock when it begins."""
    cam = getattr(cam, 'cam', cam)
    zoomed(img, t - (START[0] if a['start'] is None else a['start']), (cam.z, cam.cx, cam.cy), paint)


if __name__ == '__main__':
    import practice
    practice.strip(sys.argv[1], lambda im, t: paint(im, t), [float(v) for v in sys.argv[2:]] or [1., 4., 8.5], tall=1400)
