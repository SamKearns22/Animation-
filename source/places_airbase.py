#!/usr/bin/env python3
"""MAP  places_airbase: a US-run air base in the UAE just after sunrise, and a Shahed swarm coming at it out of the sun (This Again, shot 4, 2 Jan 2027). From the photos named in
references/this-again/sources.tsv (Al Dhafra from above, a Patriot and its crew, a tracer gun). Flat paper cut-outs on one plan in metres; a still camera 15 m up. No badge, flag or name anywhere.

  scene(img, t) ........... the whole shot on a PIL page (1080 wide, or bigger) t seconds after its first drawing. Every picture is made alone from t
  the kind `airbase` ...... the same as one piece of a place: story/this_again-places.txt, `# place: airbase`. Words: `start` (the film's second of the shot's first drawing: move it with the cut), `guns`, `strike`
  CLOCK ................... when things happen, seconds after the first drawing: guns (the tracer guns open up), launch (each Patriot), strike (the drone meets the roof), blast (seconds after that the
                            door and the hole spit fire). Hand in others: scene(img, t, guns=3., launch=(3.75, 4.5, 5.25), strike=6.)
What happens: 0 specks on the sunrise, alarm lights turning, people running | 3 guns, then Patriots; drones burst in the air | 6 one drone dives through the warehouse roof, the next beat its door vomits fire
and dust and so does the hole it made | after: the hole, the torn door, the fire and the smoke stay.
From Sam's photo (written out in notes/this-again.md): the wall and razor wire near us, the long line of sheds, the round tower with its green glass, the two masts, smoke leaning right.
Parts: camera 40 | sky, ground 75 | far base 130 | jets, launcher, gun 200 | warehouse 330 | swarm 440 | guns and rockets 530 | the fire out of the door 620 | scene 700
    python3 source/places_airbase.py OUT.jpg [seconds ...]     stills side by side;   ... clip OUT.mp4     the shot by itself
"""
import functools
import math
import os
import random
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.modules.setdefault('places_airbase', sys.modules[__name__])
import blast as B                                                                # noqa: E402
import drone as DR                                                               # noqa: E402
import rustic                                                                    # noqa: E402
from ink import INK                                                              # noqa: E402

CLOCK = dict(guns=3., launch=(3.75, 4.5, 5.25), strike=6., blast=.1875)
EYE, LENS, HORIZON = (0., 15., 0.), 1150., 760.
LINE = B.LINE

SKY = [(0, (96, 108, 138)), (250, (132, 126, 146)), (430, (178, 146, 142)), (575, (216, 168, 132)), (675, (238, 192, 136))]          # flat bands, high to low
CLOUD, CLOUD2, SUN = (152, 134, 146), (226, 176, 136), (252, 230, 178)
SAND, APRON, APRON2, TAR, SHADE = (190, 158, 124), (166, 150, 134), (150, 135, 121), (176, 164, 148), (122, 110, 106)
WALL, WALL2, RIB, ROOF, ROOF2, DOOR, DARK = (186, 172, 148), (168, 154, 132), (146, 132, 112), (204, 186, 156), (190, 172, 142), (150, 144, 132), (52, 48, 50)
RED, REDLIT, LAMP = (206, 46, 40), (232, 74, 58), (120, 42, 38)
JET, JET2, GLASS = (150, 156, 162), (128, 134, 142), (74, 86, 102)
TAN, TAN2, TYRE, STEEL, WHITE = (182, 160, 120), (160, 138, 100), (54, 52, 54), (110, 112, 116), (222, 218, 208)
FAR = (196, 160, 130)
TRACE, TRACE2 = (222, 62, 34), (255, 226, 150)


def mix(a, b, f):
    return tuple(int(round(p + (q - p) * f)) for p, q in zip(a, b))


def view(w):
    return B.View(EYE, LENS, HORIZON, 540., 3., w)


class Pen:
    """Flat shapes in metres on the page's array: q([(x, y up, z away)], colour)."""

    def __init__(self, a, V):
        self.a, self.V = a, V

    def q(self, P, c, w=1., ink=INK):
        B.poly(self.a, self.V.xy(P), c, LINE * w if w else 0, ink)

    def up(self, x0, x1, y0, y1, z, c, w=1.):
        self.q([(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)], c, w)

    def flat(self, x0, x1, z0, z1, c, w=1., y=0.):
        self.q([(x0, y, z0), (x1, y, z0), (x1, y, z1), (x0, y, z1)], c, w)

    def line(self, P, c=INK, w=.7):
        B.poly(self.a, self.V.xy(P), None, LINE * w, c, False)

    def sil(self, pts, x, z, c, w=1., k=1., y=0.):
        """A cut-out side on: pts (across, up) in metres from x at z."""
        self.q([(x + u * k, y + v * k, z) for u, v in pts], c, w)

    def ring(self, x, y, z, r, c, w=1., n=18):
        self.q([(x + r * math.cos(2 * math.pi * i / n), y + r * math.sin(2 * math.pi * i / n), z) for i in range(n)], c, w)


# ------------------------------------------------------------------------------------------------ sky and ground
def sky(a, V):
    k, w = V.k, a.shape[1]
    hz = int(round(HORIZON * k))
    r = random.Random(4)
    for i, (y, c) in enumerate(SKY):
        if not i:
            a[:hz + 2] = c
            continue
        xs = np.linspace(-20, w / k + 20, 24)                                              # each band's edge torn by hand, never a fade
        edge = [(x, y + 9 * math.sin(x / 190 + i * 2) + r.uniform(-4, 4)) for x in xs]
        B.poly(a, np.array(edge + [(w / k + 20, HORIZON + 2), (-20, HORIZON + 2)]) * k, c, 0)
    for x, y, wide, tall, c in ((190, 395, 330, 17, CLOUD), (900, 300, 300, 20, CLOUD), (760, 500, 300, 12, CLOUD2), (110, 560, 230, 11, CLOUD2), (1010, 610, 190, 9, CLOUD2)):
        q = [(x + wide * math.cos(g) * r.uniform(.9, 1.08), y + tall * math.sin(g) * r.uniform(.7, 1.25)) for g in np.linspace(0, 2 * math.pi, 22)[:-1]]
        B.poly(a, np.array(q) * k, c, 0)
    B.poly(a, np.array([(628 + 62 * math.cos(g), 742 + 62 * math.sin(g)) for g in np.linspace(0, 2 * math.pi, 44)[:-1]]) * k, SUN, .8 * LINE, mix(SUN, (200, 130, 80), .6))


def ground(P):
    a, V = P.a, P.V
    a[int(round(HORIZON * V.k)):] = SAND
    r = random.Random(9)
    far = [(-900 + i * 60, r.uniform(0, 7) + 5 * math.sin(i * .7)) for i in range(31)]                  # low dunes and sheds on the skyline
    P.q([(x, y, 1100) for x, y in far] + [(900, -2, 1100), (-900, -2, 1100)], mix(FAR, (150, 122, 116), .5), .6)
    P.flat(-400, 400, 128, 190, TAR, .7)                                                                    # the runway
    for x in np.arange(-190, 200, 16):
        P.flat(x, x + 8, 156, 159.5, (228, 220, 204), 0)
    P.flat(-60, 60, 8, 112, APRON, .8)                                                                      # the apron and its slabs
    for z in (16, 20, 25, 31, 39, 49, 62, 80):
        P.line([(-60, 0, z), (60, 0, z)], APRON2, .8)
    for x in range(-48, 54, 8):
        P.line([(x, 0, 8), (x, 0, 112)], APRON2, .8)
    P.q([(3.4, 0, 112), (4.0, 0, 112), (4.0, 0, 8), (3.4, 0, 8)], (212, 172, 74), 0)                            # the yellow taxi line
    for s in (18, 24, 34, 46, 78):                                                                          # old tyre marks and patches
        x = r.uniform(-4, 14)
        P.q([(x, 0, s), (x + r.uniform(1, 3), 0, s + .2), (x + r.uniform(1.4, 3), 0, s + 1.6), (x + .2, 0, s + 1.2)], APRON2, 0)


def shadow(P, x0, x1, z, long, c=SHADE, skew=-.06):
    """Everything's shadow falls towards us: the sun is behind it, a little to the right."""
    z1 = max(4., z - long)
    P.q([(x0, 0, z), (x1, 0, z), (x1 + skew * (z - z1), 0, z1), (x0 + skew * (z - z1), 0, z1)], c, 0)


# ------------------------------------------------------------------------------------------------ the base behind
def beacon(P, x, y, z, t, ph=0., size=.3):
    """A red alarm lamp that turns once in three quarters of a second: a domed glass on a foot, and its beam going round level, seen from above. The beam is light, not a thing: what it falls on turns red,
    in two flat hard-edged steps (a plain red wedge read as a flag: 2 Jan)."""
    import cv2
    q = ((t + ph) / .75) % 1
    g = 2 * math.pi * q + math.pi * 1.1                                                                        # left, at us, right, away
    (X, Y), (_, _, s) = P.V.xy((x, y + size, z)), P.V.at((x, y + size, z))
    H, W = P.a.shape[:2]
    for far, wide, much in ((15., .34, .36), (8.5, .24, .36)):
        L = far * size * s
        tip = [(X + L * math.cos(h), Y + L * .42 * -math.sin(h)) for h in np.linspace(g - wide, g + wide, 9)]
        n = size * s * .5
        pts = np.array([(X - n * math.sin(g) * .5, Y - n * .5)] + tip + [(X + n * math.sin(g) * .5, Y + n * .5)])
        x0, y0 = np.maximum(pts.min(0).astype(int) - 2, 0)
        x1, y1 = np.minimum(pts.max(0).astype(int) + 3, (W, H))
        if x1 > x0 and y1 > y0:
            m = np.zeros((y1 - y0, x1 - x0), np.uint8)
            cv2.fillPoly(m, [B._i(pts - (x0, y0))], 255, cv2.LINE_AA, B.SH)
            m = m[..., None] / 255. * much
            P.a[y0:y1, x0:x1] = (P.a[y0:y1, x0:x1] * (1 - m) + np.array((246, 70, 52)) * m).astype(np.uint8)
    P.up(x - size * 1.15, x + size * 1.15, y - size * .5, y + size * .15, z, STEEL, .7)
    P.q([(x - size, y + size * .15, z), (x + size, y + size * .15, z)] + [(x + size * math.cos(h), y + size * (1.1 + math.sin(h)), z) for h in np.linspace(0, math.pi, 11)], REDLIT, .8)
    f = -math.sin(g)                                                                                         # its bright bulb goes round inside the glass
    if f > -.35:
        u = math.cos(g) * size * .5
        P.q([(x + u + size * .34 * math.cos(h), y + size * 1.05 + size * .6 * math.sin(h), z) for h in np.linspace(0, 2 * math.pi, 13)[:-1]], (255, 214, 184), 0)


def backdrop(P, t):
    r = random.Random(31)                                                                                   # across the runway one long low line of sand-coloured sheds and arched hangars (Sam's photo, 2 Jan)
    x, z = -118., 225.
    for i in range(13):
        w = (15, 21, 13, 24, 17)[i % 5] + r.uniform(-1, 2)
        c, h = mix((WALL2, WALL, TAN)[i % 3], FAR, .35), r.uniform(6.5, 9)
        m = x + w / 2
        if i % 3 == 1:                                                                                      # an arch
            P.q([(m + w / 2 * math.cos(g), (h + 2.5) * math.sin(g) ** .8, z) for g in np.linspace(0, math.pi, 15)], c, .6)
        else:
            P.q([(x, 0, z), (x + w, 0, z), (x + w, h, z), (m, h + 1.8, z), (x, h, z)], c, .6)
        if i % 4 != 2:                                                                                       # its mouth, open and dark, or a plain door and a row of windows
            P.up(m - w * .26, m + w * .26, 0, h * .66, z, mix(DARK, FAR, .25 if i % 2 else .5), .5)
        else:
            for u in (-.3, -.1, .1, .3):
                P.up(m + u * w - .8, m + u * w + .8, h * .45, h * .72, z, mix(GLASS, FAR, .3), .4)
        x += w + r.uniform(.5, 3)
    for x, top in ((53., 39.), (61., 35.)):                                                                  # two red and white lattice masts
        z = 222.
        n = 7
        W_ = lambda y: 1.7 - 1.1 * y / top                                                                   # noqa: E731
        for i in range(n):
            y0, y1, c = top * i / n, top * (i + 1) / n, (196, 62, 50) if i % 2 == 0 else (232, 224, 210)
            P.line([(x - W_(y0), y0, z), (x - W_(y1), y1, z)], c, 1.5), P.line([(x + W_(y0), y0, z), (x + W_(y1), y1, z)], c, 1.5)
            P.line([(x - W_(y0), y0, z), (x + W_(y1), y1, z)], c, 1.), P.line([(x + W_(y0), y0, z), (x - W_(y1), y1, z)], c, 1.)
    for x, w in ((-27., 1), (24., -1), (66., 1)):                                                                # small white cars and a van on the runway's far side
        z = 180.
        shadow(P, x - 2.3, x + 2.3, z, 5)
        P.q([(x + w * u, y, z) for u, y in ((-2.3, .5), (2.3, .5), (2.3, 1.3), (1.3, 1.45), (.7, 2.3), (-2.2, 2.3))], (226, 222, 212), .5)
        P.q([(x + w * u, y, z) for u, y in ((.55, 1.45), (1.1, 1.45), (.6, 2.1), (.2, 2.1))], GLASS, 0)
        for u in (-1.4, 1.4):
            P.ring(x + u, .5, z, .5, TYRE, 0, 9)
    x, z = 41., 120.                                                                                         # the tower: tall, round, sand-coloured, a green glass top
    c, d = mix(WALL, TAN, .35), (74, 116, 98)
    shadow(P, x - 2.6, x + 2.6, z, 50)
    O = lambda y, a, k=.16: [(x + a * math.cos(g), y - a * k * math.sin(g), z) for g in np.linspace(0, math.pi, 13)]          # noqa: E731  the near half of a round edge (right to left)
    T = lambda y0, a0, y1, a1, col, w=.8: P.q(O(y0, a0) + O(y1, a1)[::-1], col, w)                                       # noqa: E731
    T(0, 2.5, 22.5, 2.2, c)
    for y in (6, 12, 18):
        P.line(O(y, 2.35), RIB, .6)
        P.up(x - .4, x + .4, y + 1.2, y + 2.9, z, DARK, .5)
    T(22.5, 2.3, 24.2, 3.9, mix(c, INK, .14))
    T(24.2, 3.6, 28.2, 4.3, d)
    for u in (-.72, -.27, .27, .72):
        P.line([(x + 3.6 * u, 24.2 - .5 * (1 - u * u) ** .5, z), (x + 4.3 * u, 28.2 - .6 * (1 - u * u) ** .5, z)], INK, .6)
    T(28., 4.7, 29.4, 4.7, c)
    P.line([(x, 29.4, z), (x, 34, z)], INK, .8)
    beacon(P, x + 2.6, 29.5, z, t, .2, .8)
    for x in (-52, -30, -8, 14, 62):                                                                         # lamps along the runway's edge, red
        on = ((t + x * .01) / .75) % 1 < .5
        P.up(x - .6, x + .6, 0, 1.7, 126, REDLIT if on else LAMP, .5)


F16 = dict(
    far=[(.016, .012), (-.022, .044), (-.040, .044), (-.040, .012)], ftail=[(-.066, .008), (-.088, .024), (-.100, .024), (-.094, .008)], pipe=[(-.086, -.0105), (-.108, -.0075), (-.108, .0085), (-.086, .0125)],
    fin=[(-.034, .015), (-.050, .024), (-.080, .068), (-.100, .068), (-.092, .012)],
    body=[(-.090, .0125), (-.040, .0165), (.012, .0185), (.052, .0125), (.084, .0065), (.108, .0005), (.084, -.0065), (.050, -.0085), (.046, -.0195), (.012, -.0205), (-.040, -.0165), (-.090, -.0105)],
    mouth=[(.0475, -.0080), (.0540, -.0110), (.0520, -.0205), (.0420, -.0215), (.0385, -.0150)], glass=[(.060, .0112), (.050, .0235), (.036, .0280), (.022, .0250), (.010, .0180), (.032, .0145)],
    wing=[(.022, -.0040), (-.026, -.0240), (-.047, -.0240), (-.046, -.0060)], tail=[(-.066, -.0030), (-.094, -.0160), (-.108, -.0160), (-.098, -.0040)])


def jet(P, x, z, way=1, k=68.):
    """A parked fighter side on, 15 m long, on its wheels (the shape: toys.JET, made from photos of an F-16)."""
    shadow(P, x - 7, x + 7, z, 9)
    y = 2.35
    for u in (.056, -.012, -.028):
        P.up(x + u * k * way - .09, x + u * k * way + .09, .4, 1.5, z, STEEL, .5)
        P.ring(x + u * k * way, .36, z, .36, TYRE, .6, 12)
    for n, c in (('ftail', JET2), ('far', JET2), ('pipe', DARK), ('fin', JET), ('body', JET), ('mouth', DARK), ('glass', GLASS), ('tail', JET2), ('wing', JET2)):
        P.sil([(u * way, v) for u, v in F16[n]], x, z, c, .75, k, y)


TUBES = (9.6, 46.)                                                       # where the Patriot launcher stands
TILT = math.radians(40)


def _tube(u, v, x, way=-1):
    """A point on the raised box: u along it from its hinge, v up off its floor."""
    return x + way * (u * math.cos(TILT) - v * math.sin(TILT)), 1.9 + u * math.sin(TILT) + v * math.cos(TILT)


def patriot(P, x, z, fired=0):
    """A Patriot launcher side on: a flat trailer, its four boxes raised, pointing up and left towards the swarm."""
    shadow(P, x - 4.5, x + 5.2, z, 9)
    B2 = lambda q, c, w=.8: P.q([(*_tube(u, v, x + 2.4), z) for u, v in q], c, w)                                      # noqa: E731
    P.up(x - 4.6, x + 4.8, 1.05, 1.6, z, TAN2, .8)
    for u in (-3.5, -2.3, 3.0, 4.1):
        P.ring(x + u, .58, z, .58, TYRE, .8), P.ring(x + u, .58, z, .26, TAN2, .5, 10)
    P.up(x + 2.9, x + 4.8, 1.6, 3.0, z, TAN, .8)                                                              # its generator
    for u in (3.3, 3.8, 4.3):
        P.line([(x + u, 1.9, z), (x + u, 2.7, z)], INK, .5)
    for s in (-4.2, 1.4):
        P.up(x + s - .12, x + s + .12, 0, 1.1, z, STEEL, .6), P.up(x + s - .5, x + s + .5, 0, .16, z, STEEL, .6)
    P.q([(x - 1.9, 1.6, z), (x - 1.5, 1.6, z), (*_tube(3.1, 0, x + 2.4), z), (*_tube(2.7, 0, x + 2.4), z)], STEEL, .7)       # the ram that lifts it
    B2([(-.2, 0), (5.9, 0), (5.9, .28), (-.2, .28)], TAN2)
    for v in (.28, 1.35):
        B2([(0, v), (5.8, v), (5.8, v + 1.02), (0, v + 1.02)], TAN)
        for u in (.9, 2.3, 3.7, 5.1):
            B2([(u, v), (u + .16, v), (u + .16, v + 1.02), (u, v + 1.02)], TAN2, .5)
    for i, v in enumerate((.28, 1.35)):                                                                      # the mouths: a lid, or a black hole once it has gone
        B2([(5.8, v + .06), (6.02, v + .06), (6.02, v + .96), (5.8, v + .96)], DARK if i < fired else WHITE, .7)


GUN = (5.6, 23.)                                                         # the near tracer gun
PIVOT = 3.15


def muzzle(ang):
    return GUN[0] + .1 + 2.5 * math.cos(ang), PIVOT + 2.5 * math.sin(ang), GUN[1]


def cannon(P, ang, firing, t):
    """A radar-aimed tracer gun on its trailer (no maker's mark): the white dome, the sand-coloured housing, six thin barrels. ang: which way the barrels point, on the page."""
    x, z = GUN
    shadow(P, x - 3.2, x + 3.6, z, 4.6)
    for u in (-2.3, -1.2, 2.5):
        P.ring(x + u, .52, z, .52, TYRE), P.ring(x + u, .52, z, .24, TAN2, .6, 10)
    P.up(x - 3.2, x + 3.5, .95, 1.35, z, TAN2)
    P.up(x - 3.1, x - 1.1, 1.35, 2.55, z, TAN)                                                                  # the generator box
    for u in (-2.8, -2.45, -2.1, -1.75):
        P.line([(x + u, 1.6, z), (x + u, 2.3, z)], INK, .6)
    P.up(x + 2.0, x + 3.4, 1.35, 2.2, z, TAN)
    P.q([(x - .75, 1.35, z), (x + 1.25, 1.35, z), (x + 1.0, 2.0, z), (x - .5, 2.0, z)], TAN2)
    lean = (ang - math.pi / 2) * .35
    c, s = math.cos(lean), math.sin(lean)
    T = lambda q, col, w=1.: P.q([(x + .35 + u * c - v * s, 2.0 + u * s + v * c, z) for u, v in q], col, w)                 # noqa: E731
    T([(-.62, 2.3), (.62, 2.3)] + [(.62 * math.cos(g), 2.9 + .62 * math.sin(g)) for g in np.linspace(0, math.pi, 12)], WHITE)     # the dome
    T([(-.62, 2.3), (.62, 2.3), (.62, 2.45), (-.62, 2.45)], STEEL, .6)
    T([(-.72, 0), (.72, 0), (.66, 2.3), (-.66, 2.3)], TAN)
    T([(.1, 1.25), (.62, 1.25), (.62, 1.95), (.1, 1.95)], TAN2, .7)
    a, b = math.cos(ang), math.sin(ang)
    G = lambda q, col, w=.9: P.q([(x + .1 + u * a - v * b, PIVOT + u * b + v * a, z) for u, v in q], col, w)                  # noqa: E731
    G([(-.5, -.3), (.75, -.3), (.75, .3), (-.5, .3)], STEEL)
    G([(.7, -.16), (2.5, -.13), (2.5, .13), (.7, .16)], DARK)
    roll = (t * 24) % 3 / 3 if firing else 0.
    for v in (-.5, 0., .5):
        G([(.8, (v + roll * .4 - .2) * .22), (2.5, (v + roll * .4 - .2) * .2), (2.5, (v + roll * .4 - .2) * .2 + .02), (.8, (v + roll * .4 - .2) * .22 + .02)], STEEL, 0)
    G([(2.3, -.2), (2.5, -.2), (2.5, .2), (2.3, .2)], STEEL, .7)
    if firing:                                                                                               # the flash: a fresh torn tongue each drawing
        r = random.Random(int(t * 12 + .5) * 7)
        L = r.uniform(.8, 1.35)
        G([(2.5, -.12), (2.7, -.3 * r.uniform(.6, 1.2)), (2.5 + L * .6, -.2), (2.5 + L, r.uniform(-.1, .1)), (2.5 + L * .55, .24), (2.7, .3 * r.uniform(.6, 1.2)), (2.5, .12)], (240, 150, 56), .7)
        G([(2.5, -.07), (2.5 + L * .55, 0), (2.5, .07)], TRACE2, 0)


# ------------------------------------------------------------------------------------------------ the warehouse
WX0, WX1, WZ0, WZ1, WH, RIDGE = -13.8, .7, 30., 46., 7.6, 11.6             # the near side is the one with the door; the ridge runs across
DX0, DX1, DH = -11.6, -1.5, 6.                                             # the hangar door
HIT = (.46, .50)                                                         # where the drone goes in: across the roof, and up it


def roof(u, v):
    return (WX0 + (WX1 - WX0) * u, WH + (RIDGE - WH) * v, WZ0 + (WZ1 - WZ0) * v)


def hole(wide, n=15, seed=3):
    r = random.Random(seed)
    out = []
    for i in range(n):
        g = 2 * math.pi * i / n
        q = wide * (r.uniform(.66, 1.) if i % 2 else r.uniform(1., 1.34))
        out.append(roof(HIT[0] + q * math.cos(g) / (WX1 - WX0) / 2, HIT[1] + q * math.sin(g) / (WZ1 - WZ0) / 2))
    return out


def warehouse(P, t, since, blown):
    """since: seconds since the drone went in (under 0: whole); blown: seconds since it went up."""
    shadow(P, WX0 - .4, WX1 + .4, WZ0, 9.5)
    burning = blown >= 0
    lit = (224, 122, 52)
    fl = int(t * 12 + .5) % 3
    P.q([roof(0, 0), roof(1, 0), roof(1, 1), roof(0, 1)], ROOF)
    for i in range(8):                                                                                          # its sheets, two colours, as in the photo
        if i % 3 == 1:
            P.q([roof(i / 8, 0), roof((i + 1) / 8, 0), roof((i + 1) / 8, 1), roof(i / 8, 1)], ROOF2, 0)
    for i in range(1, 8):
        P.line([roof(i / 8, 0), roof(i / 8, 1)], RIB, .6)
    P.line([roof(0, .5), roof(1, .5)], RIB, .5)
    P.q([roof(0, 0), roof(1, 0), roof(1, 1), roof(0, 1)], None)
    for u in (.12, .86):                                                                                        # two vents on the ridge
        x, y, z = roof(u, .93)
        P.up(x - .55, x + .55, y, y + .8, z, WALL2, .8), P.up(x - .7, x + .7, y + .8, y + 1.05, z, RIB, .7)
    if since >= 0:
        big = 3.1 if not burning else 5.9
        if burning:                                                                                              # scorched round it, in two flat torn shapes
            P.q(hole(big * 1.42, 17, 8), mix(ROOF2, (70, 60, 56), .55), 0)
        P.q(hole(big), DARK if not burning or blown > 1e9 else (150, 52, 34))
        if burning:
            P.q([tuple(np.array(q) * .72 + np.array(roof(*HIT)) * .28) for q in hole(big)], (224, 104, 40), 0)
            r = random.Random(5)
            for i, q in enumerate(hole(big)):                                                                  # its sheets peeled up round the edge
                if i % 2:
                    c = np.array(roof(*HIT))
                    q = np.array(q)
                    o = (q - c) * .42 + np.array([0, r.uniform(.5, 1.5), 0])
                    s = np.array([r.uniform(.35, .7), 0, 0])
                    P.q([q - s, q + s, q + o + s * .4, q + o * .9 - s * .5], mix(ROOF, (64, 54, 50), r.uniform(.3, .7)), .8)
    P.up(WX0, WX1, 0, WH, WZ0, WALL)
    for x in np.arange(WX0 + .8, WX1, .8):
        if not DX0 - .3 < x < DX1 + .3:
            P.line([(x, 0, WZ0), (x, WH, WZ0)], RIB, .5)
    for x in np.arange(DX0, DX1, .8):
        P.line([(x, DH + .3, WZ0), (x, WH, WZ0)], RIB, .5)
    P.up(WX0 - .25, WX1 + .25, WH - .3, WH + .05, WZ0, WALL2, .8)                                                   # gutter
    P.up(DX0, DX1, 0, DH, WZ0, DARK if not burning else (150, 52, 34))                                             # the mouth
    if not burning:                                                                                              # what is inside: racks, crates, one strip light
        z = WZ0 + 5
        for x in (-10.6, -7.9, -3.2):
            for y in (0, 1.7, 3.3):
                P.up(x - 1.1, x + 1.1, y, y + 1.15, z, mix(DARK, TAN, .42 - .05 * y), .6)
            P.line([(x - 1.2, 0, z), (x - 1.2, 4.7, z)], STEEL, .6), P.line([(x + 1.2, 0, z), (x + 1.2, 4.7, z)], STEEL, .6)
        P.up(-6.3, -4.6, 0, 1.5, WZ0 + 2, mix(DARK, (190, 150, 60), .6), .7)
    else:
        q = [(DX0 + .5, 0), (DX0 + .9, 3.1), (-9.1, 2.3 + fl * .4), (-8, 4.7 - fl * .3), (-6.6, 3.4 + fl * .3), (-5.2, 5.0 - fl * .4), (-3.7, 3.0 + fl * .5), (-2.3, 3.9 - fl * .3), (DX1 - .4, 0)]
        P.q([(x, y, WZ0) for x, y in q], lit, 0)
        P.q([(x * .8 - 1.3, y * .62, WZ0) for x, y in q], (246, 186, 82), 0)
        for x, y in ((-10.6, 4.0), (-7.9, 3.1), (-3.2, 3.6)):                                                         # the racks, black against it
            P.up(x - 1.05, x - .9, 0, y, WZ0, DARK, 0), P.up(x + .9, x + 1.05, 0, y * .8, WZ0, DARK, 0), P.up(x - 1.05, x + 1.05, 1.5, 1.68, WZ0, DARK, 0)
    for s, x0, x1 in ((-1, DX0 - 1.7, DX0), (1, DX1, DX1 + 1.7)):                                                   # its two sliding doors, pushed back; the blast bends them out
        if burning:
            e = .9 * (1 - math.exp(-blown * 9))
            q = [(x0 if s < 0 else x1, 0, WZ0), (x0 if s < 0 else x1, DH, WZ0), ((x1 if s < 0 else x0) + s * e * .5, DH - e * .6, WZ0 - e * 2.3), ((x1 if s < 0 else x0) + s * e * .1, 0, WZ0 - e * 1.2)]
            P.q(q, mix(DOOR, (70, 58, 52), .45))
        else:
            P.up(x0, x1, 0, DH, WZ0 - .05, DOOR)
            P.line([(x0, DH / 2, WZ0), (x1, DH / 2, WZ0)], RIB, .6), P.line([((x0 + x1) / 2, 0, WZ0), ((x0 + x1) / 2, DH, WZ0)], RIB, .6)
    if burning:                                                                                                  # soot up the wall over the door
        r = random.Random(12)
        xs = np.linspace(DX0 - .3, DX1 + .3, 15)
        P.q([(x, DH + r.uniform(.4, 1.45) * min(1., blown * 1.5), WZ0) for x in xs] + [(DX1 + .2, DH, WZ0), (DX0 - .2, DH, WZ0)], (70, 58, 54), .6)
    P.up(DX0 - .1, DX1 + .1, DH, DH + .28, WZ0, STEEL if not burning else (62, 54, 54), .7)
    beacon(P, WX1 - 1.0, WH + .1, WZ0, t, 0., .34)
    beacon(P, WX0 + 1.3, WH + .1, WZ0, t, .375, .34)


# ------------------------------------------------------------------------------------------------ the wall near us
CONCRETE, CONCRETE2, WIRE = (158, 156, 150), (146, 144, 139), (74, 74, 78)


def perimeter(P):
    """The base's own wall right across the foot of the picture, seen from outside and above it: plain grey concrete slabs, coils of razor wire on dark posts leaning out at us (Sam's photo, 2 Jan)."""
    z, h = 14.2, 2.1
    for i in range(-5, 6):
        x = i * 1.62 - .5
        P.q([(x, 0, z), (x + 1.58, 0, z), (x + 1.58, h, z), (x, h, z)], CONCRETE if i % 2 else CONCRETE2, .9)
        P.q([(x, h, z), (x + 1.58, h, z), (x + 1.58, h, z + .28), (x, h, z + .28)], mix(CONCRETE, (232, 214, 184), .4), .8)
        P.q([(x + .74, h - .3, z), (x + .85, h - .3, z), (x + .85 + .05 * i, h + .86, z - .16), (x + .76 + .05 * i, h + .86, z - .16)], WIRE, .6)          # its post
    for k, y in ((0, h + .2), (.2, h + .74)):                                                                    # two straight strands and the coil between
        P.line([(-9, y, z - .15 - .25 * k), (9, y, z - .15 - .25 * k)], WIRE, .7)
    pts, n = [], 760
    for i in range(n):
        g = i * 2 * math.pi / 20
        pts.append((-8.6 + i * .0226 + .33 * math.cos(g), h + .48 + .36 * math.sin(g), z - .1))
    P.line(pts, WIRE, .7)
    for i in range(0, n, 10):                                                                                    # its blades
        x, y, zz = pts[i]
        P.q([(x - .055, y, zz), (x, y + .035, zz), (x + .055, y, zz), (x, y - .035, zz)], (196, 194, 188), .4)


# ------------------------------------------------------------------------------------------------ the swarm
class Swarm:
    """n drones out of the sunrise, each down its own lane at us and over our heads; some are shot down on the way; number -1 is the one that goes through the roof."""

    def __init__(self, n=300, seed=5, guns=3., strike=6., speed=150.):
        r = np.random.default_rng([41, seed])
        self.n, self.v = n, speed
        self.come = 4.1 + 8.4 * r.uniform(0, 1, n) ** .6                                                            # when each passes over us
        self.x1, self.h1 = r.uniform(-26, 26, n), 19 + 33 * r.uniform(0, 1, n) ** 1.3
        self.x0, self.h0 = 70 + r.normal(0, 165, n), 20 + 130 * r.uniform(0, 1, n) ** 1.6                                # at 1500 m: round the sun
        self.wob, self.wf = r.uniform(0, 6.3, (n, 2)), r.uniform(1.6, 3.4, (n, 2))
        self.killed = {}
        want = [guns + .55 + i * .375 + r.uniform(-.1, .1) for i in range(15)]
        for i, k in enumerate(want):                                                                                # each gets one that is well in sight and not too near
            far = np.array([self.at(j, k)[2] for j in range(n)])
            x, y, s = view(1080).at(np.array([self.at(j, k) for j in range(n)]))
            ok = [j for j in range(n) if j not in self.killed and 95 < far[j] < 420 and 60 < x[j] < 1000 and 200 < y[j] < 700]
            if ok:
                self.killed[int(r.choice(ok))] = k
        self.strike = strike
        h = np.array(roof(*HIT))
        self.path = [(-2.6, h + [64, 52, 330]), (-1.5, h + [34, 47, 190]), (-1.0, h + [15, 35, 92]), (-.5, h + [6., 19, 42]), (0., h)]         # level, then over and down on to the roof
        from scipy.interpolate import PchipInterpolator
        self.way = PchipInterpolator([q[0] for q in self.path], np.array([q[1] for q in self.path]))

    def at(self, i, t):
        d = self.v * (self.come[i] - t) + 8.
        q = np.clip(d / 1500., 0, 1.4) ** .85
        g = self.wob[i] + self.wf[i] * t
        h = self.h1[i] + (self.h0[i] - self.h1[i]) * q
        up = min(1., max(0., (1000. - d) / 330.))                                                                  # they come up over the edge of the world, never pop into the sky
        return np.array([self.x1[i] + (self.x0[i] - self.x1[i]) * q + 1.3 * math.sin(g[0]), 14. + (h - 14.) * up * (2 - up) + .8 * math.sin(g[1]), d])

    def killer(self, t):
        """Where the one that hits is."""
        q = t - self.strike
        return self.way(max(q, -2.6)) + (np.array([20., 2., 127.]) * (-2.6 - q) if q < -2.6 else 0)

    def items(self, V, t):
        out = []
        for i in range(self.n):
            if t >= self.killed.get(i, 1e9):
                continue
            p = self.at(i, t)
            if 7 < p[2] < 985:
                out.append(self.one(V, p, self.at(i, t + .04) - p, i, t))
        return [q for q in out if q]

    def one(self, V, p, d, i, t):
        x, y, s = (float(v) for v in V.at(p))
        if not -300 * V.k < x < 1380 * V.k or not -300 * V.k < y:
            return None
        flat = math.hypot(d[0], d[2])
        turn = math.degrees(math.atan2(d[0], d[2]))                                                                  # 180 is at us
        look = math.degrees(math.atan2(p[1] - EYE[1], math.hypot(p[0], p[2])))                                         # how far up we look at it
        return dict(x=x, y=y, scale=s, side=(turn, look), bank=8 * math.sin(self.wob[i % self.n][0] + t * 2), climb=math.degrees(math.atan2(d[1], flat)), seed=int(i), t=t, kind='shahed', coat='dark', far=p[2])


@functools.lru_cache(4)
def swarm(guns, strike):
    return Swarm(guns=guns, strike=strike)


# ------------------------------------------------------------------------------------------------ guns and rockets
class Tracer:
    """One gun's stream: every round flies straight from where the barrels pointed when it left, so a swinging gun draws a bent whip."""
    V0, EVERY, LIFE = 430., 1 / 40., .9

    def __init__(self, S, at, t0, t1, seed, which, rest=.3):
        self.S, self.p, self.t0, self.t1, self.seed, self.rest = S, np.asarray(at, float), t0, t1, seed, rest
        k = sorted((v, i) for i, v in S.killed.items())
        self.todo = k[which::3] or k                                                                                 # the ones this gun gets

    def target(self, t):
        for i, (k, j) in enumerate(self.todo):
            if t < k or i == len(self.todo) - 1:
                was = self.todo[i - 1] if i else (self.t0 - .6, j)
                u = min(1., max(0., (t - was[0]) / .45))
                u = u * u * (3 - 2 * u)
                a, b = self.S.at(was[1], min(t, was[0] + .1)), self.S.at(j, min(t, k))
                return a + (b - a) * u
        return np.array([0., 60., 300.])

    def firing(self, t):
        return self.t0 <= t < self.t1 and ((t - self.t0) / 1.5 + self.seed * .31) % 1 < 1 - self.rest * .5

    def aim(self, t):
        """Where the barrels point: a little ahead of what it is after."""
        g = self.target(t)
        lead = np.linalg.norm(g - self.p) / self.V0
        d = self.target(t + lead * .6) - self.p
        return d / np.linalg.norm(d)

    def draw(self, a, V, t, start=None):
        n0, n1 = int((max(self.t0, t - self.LIFE) - self.t0) / self.EVERY), int((min(t, self.t1) - self.t0) / self.EVERY)
        for n in range(n0, n1 + 1):
            b = self.t0 + n * self.EVERY
            if not self.firing(b) or not 0 <= t - b < self.LIFE:
                continue
            r = np.random.default_rng([43, self.seed, n])
            d = self.aim(b) + r.normal(0, .006, 3)
            m = self.p if start is None else np.asarray(start(b))
            age = t - b + .004
            p = [m + d * self.V0 * q + np.array([0, -4.9 * q * q, 0]) for q in (age, max(0., age - .021))]
            (x0, y0, s0), (x1, y1, s1) = [tuple(float(v) for v in V.at(q)) for q in p]
            if p[0][2] < 6 or age > np.linalg.norm(self.target(b) - m) / self.V0 + .05:
                continue
            w = float(np.clip(s0 * .22, 3.6 * V.k, 9. * V.k)), float(np.clip(s1 * .2, 2.4 * V.k, 7.5 * V.k))
            q = np.array([x0 - x1, y0 - y1])
            L = float(np.linalg.norm(q))
            if L < 11 * V.k:
                q = q / max(L, 1e-6) * 11 * V.k if L > .01 else np.array([0, -11. * V.k])
                x1, y1, L = x0 - q[0], y0 - q[1], 11 * V.k
            u = np.array([-q[1], q[0]]) / L
            tip, tail = np.array([x0, y0]), np.array([x1, y1])
            B.poly(a, [tail + u * w[1] / 2, tip + u * w[0] / 2, tip + q / L * w[0] * .7, tip - u * w[0] / 2, tail - u * w[1] / 2], TRACE, 0)
            if w[0] > 2.6 * V.k:
                B.poly(a, [tail + u * w[1] * .18, tip + u * w[0] * .2, tip - u * w[0] * .2, tail - u * w[1] * .18], TRACE2, 0)


class Rocket:
    """A Patriot: out of its box, up and over into the swarm, a drone gone at the end of it; its smoke hangs where it flew."""

    def __init__(self, S, at, t0, seed, secs=1.35):
        self.S, self.t0, self.secs, self.seed = S, t0, secs, seed
        free = [j for j in range(S.n) if j not in S.killed]
        V = view(1080)
        k = t0 + secs
        P = np.array([S.at(j, k) for j in free])
        x, y, _ = V.at(P)
        ok = [j for j, p, a, b in zip(free, P, x, y) if 200 < p[2] < 560 and 640 < a < 960 and 260 < b < 640] or free
        self.j = ok[seed % len(ok)]
        S.killed[self.j] = k
        self.a, self.b = np.asarray(at, float), S.at(self.j, k)
        self.c = self.a + np.array([-16., 84., 60.])
        r = np.random.default_rng([44, seed])
        self.r, self.shape, self.rot, self.off = r.uniform(.7, 1.3, 400), r.integers(0, len(B.LUMP), 400), r.uniform(0, 6.3, 400), r.normal(0, .35, (400, 3))

    def at(self, t):
        q = np.clip((t - self.t0) / self.secs, 0, 1) ** 1.6
        o = self.a + np.array([-math.cos(TILT), math.sin(TILT), .25]) * 17.                                          # out the way its box points, then up
        return (1 - q) ** 3 * self.a + 3 * q * (1 - q) ** 2 * o + 3 * q * q * (1 - q) * self.c + q ** 3 * self.b

    def things(self):
        return [B.Burst(60 + self.seed, tuple(self.b), self.t0 + self.secs, 15.)]

    def draw(self, a, V, t):
        if t < self.t0:
            return
        L = [[], [], []]
        q = np.linspace(0, 1, 110)
        for i, u in enumerate(q):                                                                                 # a lump every so far along its way, each left where it was made
            b = self.t0 + u ** (1 / 1.6) * self.secs
            age = t - b
            if age < .03 or age > 3.4:
                continue
            p = self.at(b) + self.off[i] + np.array([-1.6 * age, .5 * age, 0])
            x, y, s = (float(v) for v in V.at(p))
            rad = max((.5 + 1.1 * min(1., age * 1.5)) * self.r[i] * s, 2.2 * V.k) * min(1., (3.4 - age) / 1.6)
            L[2 if age < .12 else i % 2].append((B._turn(B.LUMP[self.shape[i]], self.rot[i]), x, y, rad, rad))
        for c, S_ in zip(((206, 190, 176), (224, 210, 194), (244, 176, 84)), L):
            B.heap(a, S_, c, LINE * .6)
        if t < self.t0 + self.secs:
            p, d = self.at(t), self.at(t + .02) - self.at(t - .02)
            d = d / max(np.linalg.norm(d), 1e-6)
            (x0, y0, s), (x1, y1, _) = [tuple(float(v) for v in V.at(q)) for q in (p + d * 2.6, p - d * 2.6)]
            q = np.array([x0 - x1, y0 - y1])
            n = max(float(np.linalg.norm(q)), 9 * V.k)
            q = q / max(float(np.linalg.norm(q)), 1e-6)
            u, w, m = np.array([-q[1], q[0]]), max(.42 * s, 2.4 * V.k), np.array([x0 + x1, y0 + y1]) / 2
            h, e = m + q * n / 2, m - q * n / 2
            B.poly(a, [e - q * n * .5, e + u * w * .8, e - u * w * .8], (250, 190, 74), LINE * .5)
            B.poly(a, [e + u * w / 2, h - q * n * .22 + u * w / 2, h, h - q * n * .22 - u * w / 2, e - u * w / 2], WHITE, LINE * .7)
            B.poly(a, [e + u * w * 1.1, e + q * n * .2 + u * w * .4, e + q * n * .2 - u * w * .4, e - u * w * 1.1], TAN2, LINE * .6)


# ------------------------------------------------------------------------------------------------ the fire out of the door
class Vomit:
    """Fire and dust spat out of a mouth in a wall, towards us: yellow, orange, red, then black smoke, rolling along the ground and up. Painted in slices by distance, so people stand in front of or behind it."""

    def __init__(self, seed, x0, x1, top, z, t0, secs=1.5, reach=12., n=210, dust=False):
        r = np.random.default_rng([45, seed])
        self.t0, self.n, self.dust, self.z = t0, n, dust, z
        self.b = np.sort(r.uniform(0, 1, n) ** 1.7) * secs
        u = r.uniform(-1, 1, n)
        self.x, self.y = (x0 + x1) / 2 + u * (x1 - x0) * .42, r.uniform(.1, .8, n) * top * (.35 if dust else 1.)
        power = 1 - .55 * self.b / secs
        self.vx, self.reach = u * r.uniform(1.5, 5., n) * (1.2 if dust else 1.), reach * r.uniform(.25, 1., n) * power
        self.r = r.uniform(.45, 1.3, n) * (.85 if dust else 1.) * (.6 + .4 * power)
        self.rise = r.uniform(.6, 2.6, n) * (.35 if dust else 1.)
        self.hot, self.life = r.uniform(.16, .34, n), r.uniform(.8, 1.5, n) * (1.6 if dust else 1.)
        self.shape, self.rot, self.spin = r.integers(0, len(B.LUMP), n), r.uniform(0, 6.3, n), r.uniform(-1, 1, n)

    def items(self, V, t):
        if t < self.t0:
            return []
        age = t - self.t0 - self.b
        on = np.flatnonzero((age > 0) & (age < self.life))
        if not len(on):
            return []
        a_ = age[on]
        go = 1 - np.exp(-a_ * 3.6)
        z = self.z - .2 - self.reach[on] * go
        x, y = self.x[on] + self.vx[on] * go * 1.2, np.maximum(self.y[on] + self.rise[on] * a_ ** 1.5 * 1.6, 0)
        q = a_ / self.life[on]
        rad = self.r[on] * (.4 + 1.1 * go) * np.clip((1 - q) / .5, 0, 1) ** .7 * np.clip(a_ / .08, .4, 1)
        y = np.maximum(y, rad * .55)
        st = a_ / self.hot[on]
        c = np.where(st < 1, 5, np.where(st < 2.1, 4, np.where(st < 3.1, 3, self.shape[on] % 3))) if not self.dust else self.shape[on] % 3
        cols = (B.PAL['day']['smoke'] + B.PAL['day']['fire']) if not self.dust else B.PAL['day']['dust']
        out = []
        for lo in np.arange(self.z - 20, self.z + .1, 3.):
            m = np.flatnonzero((z >= lo) & (z < lo + 3.) & (rad > .1))
            if len(m):
                def paint(a, m=m):
                    X, Y, s = V.at(np.stack([x[m], y[m], z[m]], 1))
                    for k in range(len(cols)):
                        B.heap(a, [(B._turn(B.LUMP[self.shape[on[j]]], self.rot[on[j]] + self.spin[on[j]] * a_[j]), X[i], Y[i], rad[j] * s[i], rad[j] * s[i]) for i, j in enumerate(m) if c[j] == k], cols[k], LINE * .9)
                out.append((lo + 1.5, paint))
        return out


# ------------------------------------------------------------------------------------------------ the shot
@functools.lru_cache(4)
def _cast(guns, launch, strike, blast):
    """Everything that flies, shoots and burns, for one set of times."""
    S = swarm(guns, strike)
    box = _tube(6.1, 1.2, TUBES[0] + 2.4)
    R = [Rocket(S, (*box, TUBES[1]), q, i) for i, q in enumerate(launch)]
    T = [Tracer(S, (GUN[0], PIVOT, GUN[1]), guns, 99., 1, 0, .25), Tracer(S, (-9., 5., 78.), guns + .375, 99., 2, 1, .35), Tracer(S, (30., 3., 118.), guns + .75, 99., 3, 2, .4)]
    F = []
    for i, (j, k) in enumerate(S.killed.items()):
        p = S.at(j, k)
        if j not in [q.j for q in R]:
            F.append(B.Burst(20 + i, tuple(p), k, 7.5))
        F.append(B.Debris(20 + i, tuple(p), k, 9, .8, 16., None, colours=[(84, 82, 86), (60, 58, 62)], stay=False))
        F.append(B.Smoke(20 + i, tuple(p), 3.5, k, 1.5, -2., 1.9, .09, 2.2, until=k + .5))
    for i, q in enumerate(launch):
        F.append(B.Dust(70 + i, (TUBES[0] + 3.6, 0, TUBES[1] + 1), q, 8., 1.9, 16, 2.6))
    b, h = strike + blast, np.array(roof(*HIT))
    D = WZ0
    F += [B.Debris(1, tuple(h), strike, 7, .35, 7., WH, colours=[ROOF, ROOF2, RIB], stay=False),
          B.Burst(2, tuple(h + [0, 1.2, 0]), b, 7.5), B.Burst(3, tuple(h + [.6, 5.5, 0]), b + .1875, 5.5), B.Debris(4, tuple(h + [0, 1, 0]), b, 26, .7, 21., 0., colours=[ROOF, ROOF2, RIB, DARK], near=10., quick=1.15),
          B.Fire(5, tuple(h + [0, -.9, 0]), 4.6, b, 7., near=.6), B.Smoke(6, tuple(h + [0, 2., .2]), 4.2, b + .15, 6.4, 1.3, 4.4, .075, 2.1),
          Vomit(7, DX0, DX1, DH, D, b, 1.6, 7.6), Vomit(8, DX0 - 1, DX1 + 1, DH, D, b + .08, 1.5, 8.4, 190, True),
          B.Debris(9, ((DX0 + DX1) / 2, 2.5, D - 4), b, 18, .45, 13., 0., colours=[DOOR, TAN2, DARK, STEEL], near=0.),
          B.Fire(10, ((DX0 + DX1) / 2, 0., D), 9.2, b + .35, 7.4, near=.7), B.Smoke(11, ((DX0 + DX1) / 2, DH + .2, D), 7., b + .55, 6.5, .6, 2.6, .12, 1.3, near=.1)]
    return S, R, T, F


def _paste(img, a):
    from PIL import Image
    p = Image.fromarray(a)
    img.paste(p if img.mode == 'RGB' else p.convert(img.mode))


def scene(img, t, guns=None, launch=None, strike=None, blast=None, people=True):
    import body

    import blocks_airbase as CR
    import blocks_people as PE
    c = {k: (v if v is not None else CLOCK[k]) for k, v in dict(guns=guns, launch=launch, strike=strike, blast=blast).items()}
    c['launch'] = tuple(c['launch'])
    strike = c['strike']
    V = view(img.size[0])
    a = np.array(img.convert('RGB'))
    P = Pen(a, V)
    S, R, T, F = _cast(**c)
    b = strike + c['blast']
    sky(a, V)
    ground(P)
    K = S.items(V, t)
    todo = [(float(d['far']), lambda d=d: DR.many(a, [{k: v for k, v in d.items() if k != 'far'}])) for d in K]
    todo.append((200., lambda: backdrop(P, t)))
    for x, z, w in ((9.5, 70., -1), (26.5, 72., -1), (18., 90., -1), (-32, 92., 1)):
        todo.append((z, lambda x=x, z=z, w=w: jet(P, x, z, w)))
    todo.append((TUBES[1], lambda: patriot(P, *TUBES, fired=sum(t >= q for q in c['launch']))))
    todo.append((WZ1, lambda: warehouse(P, t, t - strike, t - b)))

    def near_gun():
        d = T[0].aim(t)
        x0, y0, _ = V.at(T[0].p)
        x1, y1, _ = V.at(T[0].p + d * 60)
        g = math.atan2(-(y1 - y0), x1 - x0)
        cannon(P, g, T[0].firing(t), t)
        T[0].draw(a, V, t, lambda q: muzzle(g))
    todo.append((GUN[1], near_gun))
    todo.append((118., lambda: T[2].draw(a, V, t))), todo.append((78., lambda: T[1].draw(a, V, t)))
    for r in R:
        todo.append((TUBES[1] + .5, lambda r=r: r.draw(a, V, t)))
    for f in F + sum((r.things() for r in R), []):
        todo += [(d if d != V.far(roof(*HIT)[2]) else d, lambda p=p: p(a)) for d, p in f.items(V, t)]
    if t < strike + .083:                                                                                          # the one that goes in, in front of the roof; its last drawing is half through it
        p = S.killer(min(t, strike))
        d = S.killer(min(t, strike - .05) + .05) - S.killer(min(t, strike - .05))
        e = S.one(V, p, d, 7, t)

        def killer(e=e):
            e.pop('far')
            if t >= strike:
                was = a.copy()
                DR.many(a, [e])
                y = int(V.at(np.array(roof(*HIT)))[1]) + int(6 * V.k)
                a[y:] = was[y:]
            else:
                DR.many(a, [e])
        if e:
            todo.append((min(p[2], WZ1 - .5) if p[2] < WZ1 + 30 else p[2], killer))
    if b <= t < 99:                                                                                                 # the fire's light on the ground before the door: one flat torn shape that shifts
        fl = int(t * 12 + .5)
        r = random.Random(fl)
        g = .75 + .25 * math.exp(-(t - b) * 1.5)
        q = [(-6.5 + (6.5 + 2. * g) * math.cos(h) * r.uniform(.92, 1.08), 0, WZ0 - 4.6 * g + 4.6 * g * math.sin(h) * r.uniform(.92, 1.08)) for h in np.linspace(0, 2 * math.pi, 20)[:-1]]
        todo.append((WZ1 + .2, lambda: None))
        todo.append((WZ0 + .01, lambda: P.q([(x, 0, min(z, WZ0 - .05)) for x, _, z in q], (196, 128, 76), 0)))
    todo.append((14.2, lambda: perimeter(P)))
    crew = CR.people(t, strike) if people else []
    cam = body.Cam(1., 540., 960.)

    def person(d, who, f, x, vw):
        X, Y, s = (float(v) for v in V.at((x, 0., d)))
        k = V.k
        P.q([(x - .12, 0, d), (x + .14, 0, d), (x + .2, 0, d - .8), (x + .02, 0, d - 1.15), (x + .04, 0, d - 1.4), (x - .2, 0, d - 1.4), (x - .2, 0, d - 1.15), (x - .36, 0, d - .8)], SHADE, 0)
        if not -60 * k < X < 1140 * k:
            return
        _paste(img, a)
        PE.draw(img, cam, who, f, X / k, Y / k, k / s, vw, shadow=False, shade=lambda q: (q * (.93, .87, .86)).astype(q.dtype))
        a[:] = np.array(img.convert('RGB'))
    for d, who, f, x, vw in crew:
        todo.append((d, lambda q=(d, who, f, x, vw): person(*q)))
    for _, go in sorted(todo, key=lambda q: -q[0]):
        go()
    _paste(img, a)
    return img


if True:
    from places_parts import kind                                                # noqa: E402  (at the foot: it loads this file in its turn)

    @kind('airbase', params={'start': 'n', 'guns': 'n', 'strike': 'n'}, defaults={'start': 0., 'guns': CLOCK['guns'], 'strike': CLOCK['strike']}, plan=True, band=True, still=False)
    def h_airbase(p, img, cam, a, t):
        k = a['strike'] - CLOCK['strike']
        scene(img, max(0., (t or 0.) - a['start']), a['guns'], tuple(q + k for q in CLOCK['launch']), a['strike'])


if __name__ == '__main__':
    import practice as PR
    if sys.argv[1] == 'clip':
        PR.clip(sys.argv[2], lambda im, t: scene(im, t), 9.)
    else:
        ts = [float(v) for v in sys.argv[2:]] or [0., 2., 3.5, 5., 6., 6.3, 7., 8.8]
        from concurrent.futures import ProcessPoolExecutor
        from PIL import Image
        with ProcessPoolExecutor(4) as ex:
            ims = list(ex.map(functools.partial(PR.picture, scene), ts))
        h = 1920 if len(ts) == 1 else 960
        s = Image.new('RGB', (len(ts[:4]) * h * 9 // 16, h * -(-len(ts) // 4)))
        for i, im in enumerate(ims):
            s.paste(im.resize((h * 9 // 16, h), Image.LANCZOS), (i % 4 * (h * 9 // 16), i // 4 * h))
        s.save(sys.argv[1], quality=93)
