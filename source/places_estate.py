#!/usr/bin/env python3
"""MAP  The places kit's country house (Christmas Preach, 25 Dec: Highgrove, from Sam's photos sam-1 and sam-3): its hall at Christmas and its front door with the drive.
Every piece is flat, at its real size, on one plan in metres, true from any camera (the Fr of places_furniture.py does the shapes).

INDOORS (use with `dressed room`, style grand)
  carved mantel: at X 0, depth WALL   a white carved marble chimneypiece, fluted jambs, medallions; the fire is lit and moves; `garland 1`: greenery, lights that twinkle, red flowers, a dark urn
  lit tree: at X 0, depth D           a full natural fir with warm white lights (each on its own slow, uneven twinkle), red and gold baubles, a star; `star 0`: none; `pokeballs 5`: that many of the baubles are Poke Balls, bigger (at most 6)
  hall painting: at X Z, depth WALL   an old dark landscape in a deep gilt frame
  hall doorway: at X 0, depth WALL    a tall cream door case, open on a dim room
  hall chair: at X 0, depth D         a green upholstered chair with an arched back 1.03 m high, to rest a hand on
OUTDOORS
  highgrove drive: x -30 to 30, z -0.05 to 0, depth -6 to 60       the pale gravel, the sky, trees round the edge. THE ONE LINE THE FILM CHANGES; every piece outdoors here reads it:
      dark 0 to 1        the daylight goes to deep blue, the stars come out one by one, three windows light up
      lean 0 to 1        wreaths, ribbons, creeper, bushes and box balls lean towards `lean to X Z D` (metres on the plan)
      grooves X D X D ..   heel marks dragged from one point to another, four numbers each; dug 0 0 0 to 1 1 1: how much of each is there yet
      so, in a plan:     changes: the drive dark 0 to 1, from TIME by TIME
  highgrove front: at X 0, depth D, door -1.6      the honey stone front (door: metres along it from its middle)
  box ball pot: at X 0, depth D       clipped box in a carved stone pot;   shrub bed: at X 0, depth D, wide 3, high 1.4      mixed shrubs
  nightfall(img, dark)                the same darkness laid on a person's own drawing (RGBA), so people and place go dark together

Map: dusk and lean 45 | leaves 105 | tree 150 | lights, garland, mantel 215 | painting, doorway, chair 350 | drive 440 | front 540 | pots, shrubs 690
"""
import math
import random

import numpy as np

from body import INK
from places_furniture import DT, LW, Fr, lt, piece
from places_parts import kind
from setparts import dk, mix

STONE = (208, 190, 152)
MARBLE = (236, 230, 218)
CREAM = (222, 208, 180)
GILT = (196, 150, 62)
FIRS = ((34, 74, 50), (44, 90, 58), (56, 106, 66))
LEAF = ((58, 92, 48), (76, 112, 54), (98, 130, 66))
WARM, CORE, LOW = (255, 190, 84), (255, 244, 208), (196, 132, 58)


# ================================================================================================ dusk and lean
def night(c, k):
    """A colour with the daylight gone by k (0 to 1): deep blue, light things still the lightest."""
    if c is None or k <= 0:
        return c
    r, g, b = c[:3]
    y = .3 * r + .59 * g + .11 * b
    return mix((r, g, b), (4 + .12 * r + .1 * y, 9 + .14 * g + .14 * y, 36 + .19 * b + .25 * y), min(1., k))


def nightfall(img, dark):
    """night() over a drawing already made (a person's own RGBA tile): the see-through parts stay see-through."""
    from PIL import Image
    if dark <= 0:
        return img
    a = np.asarray(img.convert('RGBA')).astype(np.float32)
    y = a[..., :3] @ np.float32([.3, .59, .11])
    to = np.stack([4 + .12 * a[..., 0] + .1 * y, 9 + .14 * a[..., 1] + .14 * y, 36 + .19 * a[..., 2] + .25 * y], -1)
    a[..., :3] += (to - a[..., :3]) * min(1., dark)
    return Image.fromarray(a.round().clip(0, 255).astype(np.uint8), 'RGBA').convert(img.mode)


class Dusk:
    """The pen with the daylight gone by k: every colour that goes through it is dimmed the same way."""

    def __init__(self, p, k):
        self.p, self.k, self.cam = p, k, p.cam

    def poly(self, pts, fill, line=INK, lw=4):
        self.p.poly(pts, night(fill, self.k), night(line, self.k) if line else line, lw)

    def line(self, pts, colr=INK, lw=4):
        self.p.line(pts, night(colr, self.k), lw)

    def ell(self, cx, cy, rx, ry, fill, line=INK, lw=4, rot=0, n=40):
        self.p.ell(cx, cy, rx, ry, night(fill, self.k), night(line, self.k) if line else line, lw, rot, n)


def scene(a):
    """What the drive says now (dark, lean, where to), for every piece of the view it is in."""
    pc = a['piece']
    raw = next((i['raw'] for i in pc.view['items'] if i['kind'] == 'highgrove drive'), {})
    num = lambda k, d: float(raw.get(k, d))                                                  # noqa: E731
    to = [float(v) for v in str(raw.get('lean to', '0.6 5.5 8.5')).split()]
    return dict(dark=num('dark', 0), lean=num('lean', 0), to=to)


class Yard:
    """World drawing for what grows: points are plan metres (x, z, d); a leafy thing is drawn square to the lens. pull: leaning towards the drive's point."""

    def __init__(self, a, p, s=None):
        self.pc, self.s = a['piece'], s or scene(a)
        self.p = Dusk(p, self.s['dark']) if self.s['dark'] > 0 else p
        self.r = self.pc._r

    def at(self, x, z, d, side, up):
        return (x + side * self.r[0], z + up, d + side * self.r[1])

    def pull(self, q, root, k=.5):
        """Where point q of a plant rooted at `root` is when it leans: the further from its root, the further it goes."""
        L = self.s['lean']
        if L <= 0:
            return q
        t = self.s['to']
        v = [t[0] - root[0], t[1] - root[1], t[2] - root[2]]
        away = (v[0] * self.pc._f[0] + v[2] * self.pc._f[1]) * .7                             # a lean straight at the lens cannot be seen: most of it is shown across the picture
        v = [v[0] - away * self.pc._f[0], v[1], v[2] - away * self.pc._f[1]]
        n = math.sqrt(sum(c * c for c in v)) or 1.
        h = math.dist(q, root)
        m = L * k * h * min(1.6, .55 + .5 * h)
        return tuple(c + m * e / n for c, e in zip(q, v))

    def poly(self, pts, fill, line=INK, lw=LW):
        q = self.pc.poly3(pts)
        if q:
            self.p.poly(q, fill, line, lw)

    def line(self, pts, col=INK, lw=DT):
        if all(self.pc.cam_d(x, d) > .1 for x, _, d in pts):
            self.p.line([self.pc.P(*q) for q in pts], col, lw)

    # ---------------------------------------------------------------------------------------- leaves
    def bush(self, x, z, d, rs, ru, cols, seed, root=None, k=.5, leaves=1., bumps=9, dome=False, line=INK):
        """A leafy mass: one lumpy outline, then small hard-edged leaves in two more greens. rs, ru: half its width and its height either side of z."""
        rnd = random.Random(seed * 97 + 5)
        root = root or (x, z - ru, d)
        ph = [rnd.uniform(0, 6.28) for _ in range(3)]

        def edge(e, q=1.):
            w = 1 + .055 * abs(math.sin(bumps * e / 2 + ph[0])) + .03 * math.sin(3 * e + ph[1]) + .02 * math.sin(17 * e + ph[2])
            s, u = math.cos(e), math.sin(e)
            if dome:                                                                          # clipped box: a flat foot, a slightly pointed crown
                u = u if u > 0 else u * .35
                s *= 1 - .16 * max(0, u) ** 2
            return self.pull(self.at(x, z, d, rs * s * w * q, ru * u * w * q), root, k)
        self.poly([edge(2 * math.pi * i / 72) for i in range(72)], cols[0], line)
        size = .075 if not dome else .05
        n = int(leaves * 5 * rs * ru / size ** 1.6)
        for i in range(min(n, 420)):
            e, q = rnd.uniform(0, 6.283), rnd.uniform(0, 1) ** .55 * .93
            c = edge(e, q)
            w = size * rnd.uniform(.7, 1.25)
            t = rnd.uniform(-.6, .6) + math.pi / 2 * (rnd.random() < .3)
            u, v = math.cos(t) * w, math.sin(t) * w
            leaf = [(c[0] + s * self.r[0], c[1] + h, c[2] + s * self.r[1]) for s, h in ((-u, -v), (-v * .4, u * .4), (u, v), (v * .4, -u * .4))]
            up = (c[1] - z) / max(.01, ru)
            self.poly(leaf, cols[2] if rnd.random() < .32 + .3 * up else dk(cols[0], .8) if rnd.random() < .4 else cols[1], None)


# ================================================================================================ the tree indoors
def _twinkle(t, i, seed=0):
    """How bright light i is at t, 0 to 1: long bright holds and a slow dip, each light on its own clock."""
    r = random.Random(i * 7919 + seed * 31)
    a, b, f = r.uniform(3.1, 6.7), r.uniform(4.3, 9.1), r.uniform(0, 9)
    v = math.sin(2 * math.pi * (t + f) / a) + .8 * math.sin(2 * math.pi * (t + 2 * f) / b)
    return max(0., min(1., .5 + .75 * (v + .75)))


def bulb(p, P, s, k):
    """One warm light: two flat discs, a hard edge; dim, it is smaller and amber."""
    r = s * (.0085 + .0055 * k)
    p.ell(P[0], P[1], r * 1.35, r * 1.35, mix(LOW, WARM, k), None, 1, n=12)
    p.ell(P[0], P[1], r * .95, r * .95, mix(WARM, CORE, k), None, 1, n=10)


def spray(F, c, ang, L, w, col, r, line=INK):
    """One bough end seen flat: a drooping, notched spray of needles from c, pointing along ang (radians, 0 right, pi/2 up). F: anything with poly(points) and `lay`."""
    ca, sa = math.cos(ang), math.sin(ang)
    out = []
    for q, h in ((0, .3), (.12, .85), (.2, .5), (.32, 1.), (.4, .55), (.52, .95), (.6, .5), (.72, .75), (.79, .36), (.9, .4), (1, 0)):
        out.append((q, h * r.uniform(.85, 1.15)))
    ring = out + [(q, -h * r.uniform(.85, 1.15)) for q, h in reversed(out[:-1])]
    F.poly([F.lay(c, L * q * ca - w * h * sa, L * q * sa + w * h * ca) for q, h in ring], col, line, DT)
    F.line([F.lay(c, 0, 0), F.lay(c, L * .8 * ca, L * .8 * sa)], dk(col, .68), .9)


class _Flat:
    """Drawing square to the lens at a piece's middle."""

    def __init__(self, a, p, d=None):
        self.pc, self.p = a['piece'], p
        x, d0, z = self.pc.mid
        self.x, self.d, self.z = x, d0 if d is None else d, z

    def lay(self, c, s, u):
        rx, rd = self.pc._r
        return (c[0] + s * rx, c[1] + u, c[2] + s * rd)

    def q(self, s, u):
        return self.lay((self.x, self.z, self.d), s, u)

    def poly(self, pts, fill, line=INK, lw=LW):
        q = self.pc.poly3(pts)
        if q:
            self.p.poly(q, fill, line, lw)

    def line(self, pts, col=INK, lw=DT):
        if all(self.pc.cam_d(x, d) > .1 for x, _, d in pts):
            self.p.line([self.pc.P(*q) for q in pts], col, lw)

    def disc(self, c, r, fill, line=INK, lw=DT):
        P = self.pc.P(*c)
        s = self.pc.L.ppm(max(.1, self.pc.cam_d(c[0], c[2]))) / self.pc.k
        self.p.ell(P[0], P[1], r * s, r * s, fill, line, lw, n=22)
        return P, s


_TREES = {}


def pokeball(G, s, u, R, tilt):
    """A Poke Ball hung as a bauble (Sam, 27 Dec: "a few pokeball baubles on the tree"): red over white, a black band, a white button; its gilt cap and loop on top. tilt: degrees, each its own."""
    P, k = G.disc(G.q(s, u), R, (246, 244, 238))
    c, d, r = math.cos(math.radians(tilt)), math.sin(math.radians(tilt)), R * k
    at = lambda x, y: (P[0] + (x * c - y * d) * r, P[1] + (x * d + y * c) * r)                                  # noqa: E731
    arc = lambda a, b, q=1.: [at(q * math.cos(t), -q * math.sin(t)) for t in np.linspace(a, b, 19)]              # noqa: E731
    e = math.asin(.13)
    G.p.poly(arc(e, math.pi - e), (214, 40, 44), INK, DT)
    G.p.poly(arc(-e, e)[::6] + arc(math.pi - e, math.pi + e)[::6], INK, None)
    for q, col in ((.36, INK), (.21, (250, 249, 245))):
        G.p.poly([at(q * math.cos(t), q * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 17)[:-1]], col, None)
    G.p.poly([at(-.20, -1.22), at(.20, -1.22), at(.24, -.95), at(-.24, -.95)], GILT, INK, .9)


@piece('lit tree', (1.9, 1.7, 2.8), {'star': 'n', 'lights': 'n', 'pokeballs': 'n'}, {'star': 1, 'lights': 120, 'pokeballs': 0})
def lit_tree(p, img, cam, a, t):
    """The hall's fir: boughs laid from the bottom up, each its own; baubles and warm lights among them."""
    G = _Flat(a, p)
    if G.pc.cam_d(G.x, G.d) < .3:
        return
    w, h = G.pc.real[0] / 2, G.pc.real[2]
    r = random.Random(int(a.get('seed', 0)) * 13 + 21)
    half = lambda z: w * max(.02, 1 - (z / h)) ** .82 * (1 if z > .3 else .8 + .67 * z)          # noqa: E731
    G.poly([G.q(s * .06, u) for s, u in ((-1, 0), (1, 0), (1, .5), (-1, .5))], (86, 58, 40))
    G.poly([G.q(.62 * w * math.cos(k) * (1 + .05 * math.sin(7 * k)), .09 + .1 * math.sin(k)) for k in np.linspace(0, 6.283, 40)], (150, 34, 38))      # the red cloth round its foot
    body = [G.q(half(u) * .86, u) for u in np.linspace(.22, h - .1, 24)] + [G.q(-half(u) * .86, u) for u in np.linspace(h - .1, .22, 24)]
    G.poly(body, dk(FIRS[0], .72), INK, LW)
    rows = 17
    for j in range(rows):
        u = .24 + (h - .42) * (j / (rows - 1)) ** .96
        b = half(u)
        n = max(2, int(round(2 * b / .165)))
        for i in sorted(range(n + 1), key=lambda i: -abs(i - n / 2)):                            # the outer boughs first, the ones towards us over them
            s = -1 + 2 * i / n + r.uniform(-.05, .05)
            L, q = r.uniform(.24, .34) * (.6 + .5 * b / w), s * b * .84
            ang = -math.pi / 2 + s * 1.15 + r.uniform(-.14, .14)
            spray(G, G.q(q - .1 * math.cos(ang), u + .1 + r.uniform(-.03, .03)), ang, L * 1.12, L * .27, FIRS[r.choice((0, 1, 1, 2))], r)
    for i in range(3):
        spray(G, G.q(0, h - .3), math.pi / 2 + (i - 1) * .5, .28, .07, FIRS[1], r)
    spots = []
    for i in range(900):
        u = .2 + (h - .3) * (1 - r.random() ** .62) if i % 2 else r.uniform(.2, h - .3)
        s = r.uniform(-.93, .93) * half(u)
        if all(math.hypot(s - e, u - f) > .068 for e, f in spots):
            spots.append((s, u))
    n = min(int(a['lights']), max(0, len(spots) - 56))
    balls = [(q * half(v * h), v * h) for q, v in ((.30, .47), (-.34, .37), (.52, .27), (-.06, .62), (.02, .24), (.20, .74))[:int(a['pokeballs'])]]      # where each shows: spread over the front, clear of the edges
    for i, (s, u) in enumerate(spots[n:n + 56]):
        if any(math.hypot(s - e, u - v) < .125 for e, v in balls):
            continue
        col = ((176, 30, 40), (206, 160, 62), (176, 30, 40), (226, 214, 190), (140, 24, 48))[i % 5]
        R = r.uniform(.034, .05)
        P, k = G.disc(G.q(s, u), R, col)
        p.poly([(P[0] - .010 * k, P[1] - (R + .014) * k), (P[0] + .010 * k, P[1] - (R + .014) * k), (P[0] + .012 * k, P[1] - R * k * .9), (P[0] - .012 * k, P[1] - R * k * .9)], GILT, INK, .9)
    for i, (s, u) in enumerate(spots[:n]):
        c = G.q(s, u)
        bulb(p, G.pc.P(*c), G.pc.L.ppm(max(.1, G.pc.cam_d(c[0], c[2]))) / G.pc.k, _twinkle(t, i, 3))
    for i, (s, u) in enumerate(balls):
        pokeball(G, s, u, .070, (-14, 11, -6, 16, 8, -10)[i])
    if a['star']:
        G.poly([G.q((.15 if i % 2 == 0 else .062) * math.sin(i * math.pi / 5), h - .03 + (.15 if i % 2 == 0 else .062) * math.cos(i * math.pi / 5)) for i in range(10)], (232, 190, 88))


# ================================================================================================ the mantel, its garland, its fire
def _fire(F, at, w, h, t):
    """A log fire in an iron basket: flat tongues in three colours, each growing and sinking on its own slow, uneven clock."""
    for k, (s0, s1, y, col) in enumerate(((-.42, .30, .10, (96, 62, 44)), (-.26, .44, .15, (76, 48, 36)), (-.36, .36, .21, (112, 72, 48)))):
        F.poly([at(s0 * w, y - .035), at(s1 * w, y - .02), at(s1 * w + .02, y + .02), at(s1 * w, y + .05), at(s0 * w, y + .035), at(s0 * w - .02, y)], col, INK, DT)
    for tone, (col, k, n) in enumerate((((214, 78, 28), 1., 5), ((246, 148, 38), .7, 4), ((255, 222, 120), .42, 3))):
        r = random.Random(40 + tone)
        top = []
        for i in range(n):
            s = (-.40 + .80 * (i + .5) / n) * w * (1 - .16 * tone)
            a, b, f = r.uniform(1.9, 3.1), r.uniform(3.7, 6.1), r.uniform(0, 6)
            v = .66 + .2 * math.sin(2 * math.pi * t / a + f) + .16 * math.sin(2 * math.pi * t / b + 2 * f)
            tall = h * k * v * (1 - 1.5 * (s / w) ** 2) * r.uniform(.8, 1.1)
            wide = .5 * .80 * w / n * (1 - .16 * tone)
            sway = .025 * math.sin(2 * math.pi * t / b + f)
            bend = (1 if i % 2 else -1) * wide * .5
            top += [(s - wide, .13 + .3 * tall), (s - wide * .74 + sway * .3, .13 + .5 * tall), (s - wide * .42 + bend * .8 + sway * .7, .13 + .78 * tall), (s + bend * 1.2 + sway, .13 + tall),
                    (s + wide * .42 + bend * .6 + sway * .7, .13 + .74 * tall), (s + wide * .66 + sway * .3, .13 + .5 * tall)]
        from ink import open_curve
        F.poly([at(-.42 * w * (1 - .16 * tone), .13)] + [at(*q) for q in open_curve([(-.42 * w * (1 - .16 * tone), .2)] + top + [(.42 * w * (1 - .16 * tone), .2)], 4)] + [at(.42 * w * (1 - .16 * tone), .13)], col, INK if tone == 0 else None, DT)
    iron = (44, 42, 46)
    for y in (.07, .17):                                                                         # the basket in front of it
        F.poly([at(-.5 * w, y), at(.5 * w, y), at(.5 * w, y + .018), at(-.5 * w, y + .018)], iron, INK, .9)
    for i in range(8):
        s = -.5 * w + w * i / 7
        F.poly([at(s - .008, .02), at(s + .008, .02), at(s + .008, .2 + .05 * (i in (0, 7))), at(s - .008, .2 + .05 * (i in (0, 7)))], iron, INK, .9)


class _Wall:
    """spray() and leaves on a plane of a piece facing the room, standing v out from the wall."""

    def __init__(self, F, v):
        self.F, self.v = F, v

    def lay(self, c, s, u):
        return (c[0] + s, c[1], c[2] + u)

    def poly(self, pts, fill, line=INK, lw=LW):
        self.F.poly(pts, fill, line, lw)

    def line(self, pts, col=INK, lw=DT):
        self.F.line(pts, col, lw)


def _garland(F, W, z, v, t, seed=5):
    """Greenery along a mantel shelf, W either side of its middle: it hangs over the edge, thicker at its ends; red flowers, orange berries, warm lights."""
    r = random.Random(seed)
    G = _Wall(F, v)
    n = int(W / .03)
    for layer in range(2):
        for i in range(n):
            s = -W + 2 * W * (i + .5) / n + r.uniform(-.03, .03)
            e = abs(s) / W
            ang = r.choice((-1.9, -1.2, -.7, -2.4, .5, 2.6, 1.0, 2.1)) if layer == 0 else r.uniform(-.4, 3.5)
            spray(G, (s, v, z + .035 + .02 * e), ang, r.uniform(.13, .2) * (1 + .35 * e), .055, (FIRS[1], (70, 104, 62), (92, 118, 74), FIRS[0])[r.randrange(4)], r)
    for i in range(int(W / .07)):
        s, u = r.uniform(-W, W), z + r.uniform(-.06, .13)
        for q in range(3):
            F.oval(lambda x, y: (x, v - .005, y), s + .022 * math.cos(2.1 * q), u + .022 * math.sin(2.1 * q), .015, None, (206, 104, 42), .9, n=10)
    for i, s in enumerate((-.93, -.82, -.86, -.45, .1, .52, .8, .92, .87)):                       # red flowers: five round petals and a gold eye
        u = z + (.24, .29, .15, .07, .1, .08, .25, .15, .33)[i]
        for q in range(5):
            F.oval(lambda x, y: (x, v - .008, y), s * W + .034 * math.cos(1.257 * q + i), u + .034 * math.sin(1.257 * q + i), .03, None, (190, 34, 40) if (q + i) % 3 else (214, 56, 52), .9, n=12)
        F.oval(lambda x, y: (x, v - .01, y), s * W, u, .015, None, (232, 184, 84), .9, n=10)
    for i in range(int(W / .023)):
        s = -W + 2 * W * r.random()
        c = (s, v - .012, z + .04 + .055 * math.sin(9 * s) + r.uniform(-.09, .11) + .1 * (abs(s) / W) ** 4)
        x, zz, d = F.W(*c)
        if F.pc.cam_d(x, d) > .1:
            bulb(F.p, F.pc.P(x, zz, d), F.pc.L.ppm(F.pc.cam_d(x, d)) / F.pc.k, _twinkle(t, i, 8))


def _urn(F, u, v, z, h):
    """A dark bronze urn with a lid and two handles, on a square foot (the dark shape on sam-1's mantel)."""
    c = (66, 56, 50)
    at = lambda s, y: (u + s * h, v, z + y * h)                                               # noqa: E731
    for q in (-1, 1):
        ring = [at(q * (.2 + .13 * math.sin(k)), .62 + .13 * math.cos(k)) for k in np.linspace(.1, math.pi - .1, 12)]
        F.line(ring, INK, 5.4)
        F.line(ring, c, 3.4)
    F.poly([at(-.15, 0), at(.15, 0), at(.15, .07), at(-.15, .07)], dk(c, .8), INK, DT)
    half = ((.1, .07), (.05, .13), (.045, .2), (.09, .26), (.17, .36), (.22, .5), (.22, .62), (.17, .72), (.19, .77))
    F.poly([at(s, y) for s, y in half] + [at(-s, y) for s, y in reversed(half)], c, INK, DT)
    F.poly([at(.2, .77), at(.2, .8), at(.13, .86), at(.05, .9), at(.05, .93), at(0, 1.), at(-.05, .93), at(-.05, .9), at(-.13, .86), at(-.2, .8), at(-.2, .77)], lt(c, .08), INK, DT)
    F.poly([at(-.222, .52), at(.222, .52), at(.222, .59), at(-.222, .59)], (150, 116, 62), INK, .9)
    for i in range(5):
        F.line([at(-.1 + .05 * i, .29), at(-.16 + .08 * i, .5)], dk(c, .62), .9)


@piece('carved mantel', (1.95, .32, 1.36), {'garland': 'n', 'marble': 'c', 'lit': 'n'}, {'garland': 1, 'marble': MARBLE, 'lit': 1}, wall=True)
def carved_mantel(p, img, cam, a, t):
    """The hall's white marble chimneypiece (sam-1): fluted jambs, a frieze with two medallions and a swag, a stepped shelf, a black hearth with the fire lit."""
    F = Fr(a, p)
    if F.lens[1] > 0:
        return
    w, h, M = F.w / 2, F.h, a['marble']
    o, top, j = w * .54, h * .72, w * .31                                                        # half the opening, its height, a jamb's width
    F.poly([(-o, -.02, 0), (o, -.02, 0), (o, -.02, top), (-o, -.02, top)], (30, 25, 26))
    F.poly([(-o * .62, -.021, .02), (o * .62, -.021, .02), (o * .62, -.021, top * .8), (-o * .62, -.021, top * .8)], (52, 40, 38), INK, .9)      # the iron back
    F.poly([(-w * 1.05, -.62, .004), (w * 1.05, -.62, .004), (w * 1.05, 0, .004), (-w * 1.05, 0, .004)], (188, 178, 166))        # the hearth stone
    if a['lit']:
        F.poly([(-o * .7, -.5, .006), (o * .55, -.56, .006), (o * .8, -.1, .006), (-o * .8, -.1, .006)], (226, 176, 116), None)
        _fire(F, lambda s, y: (s, -.1, y), o * 1.15, top * .62, t)
    front = lambda u0, u1, z0, z1, v, col, lw=DT: F.poly([(u0, v, z0), (u1, v, z0), (u1, v, z1), (u0, v, z1)], col, INK, lw)       # noqa: E731
    for q in (-1, 1):
        a0, a1 = sorted((q * o, q * (o + j)))
        F.box((a0, a1, -.13, 0, 0, top), M)
        front(a0 - .0, a1 + .0, 0, .13, -.14, lt(M, .3))                                          # the plinth
        for i in range(4):                                                                       # flutes, each a flat darker reed with a round top
            c = a0 + (a1 - a0) * (.2 + .2 * i)
            F.poly([(c - .018, -.131, .17), (c + .018, -.131, .17)] + [(c + .018 * math.cos(k), -.131, top - .1 + .018 * math.sin(k)) for k in np.linspace(0, math.pi, 7)], dk(M, .82), dk(M, .6), .9)
        front(a0 - .012, a1 + .012, top - .05, top, -.145, lt(M, .3))
    F.box((-o - j, o + j, -.15, 0, top, h - .09), M)                                              # the frieze
    y = (top + h - .09) / 2
    H = h - .09 - top
    at = lambda s, z: (s, -.151, z)                                                            # noqa: E731
    for q in (-1, 1):                                                                            # a medallion over each jamb
        s = q * (o + j / 2)
        F.oval(at, s, y, .105, H * .42, dk(M, .9))
        F.oval(at, s, y, .075, H * .29, lt(M, .3))
        for k in range(8):
            F.line([at(s + .02 * math.cos(k * .785), y + .02 * math.sin(k * .785)), at(s + .066 * math.cos(k * .785), y + H * .25 * math.sin(k * .785))], dk(M, .7), .9)
        for i in range(5):                                                                       # reeding between it and the middle
            c = q * (o - .05 - i * .035)
            F.line([at(c, y - H * .34), at(c, y + H * .34)], dk(M, .72), 1.)
    front(-o * .56, o * .56, y - H * .38, y + H * .38, -.165, lt(M, .25))
    F.line([(-o * .5 + o * k / 14, -.166, y + H * .22 - H * .42 * math.sin(math.pi * (k % 7) / 7)) for k in range(15)], dk(M, .62), 1.2)      # a carved swag
    for q in (-1, 0, 1):
        F.oval(lambda s, z: (s, -.167, z), q * o * .5, y + H * .22, .02, None, dk(M, .84), .9, n=12)
    for i in range(27):                                                                          # dentils under the shelf
        s = -w * .93 + (w * 1.86) * i / 26
        front(s - .014, s + .014, h - .1, h - .06, -.19, lt(M, .15) if i % 2 else dk(M, .9), .9)
    F.box((-w, w, -F.d, 0, h - .06, h - .025), lt(M, .2))
    F.box((-w - .015, w + .015, -F.d - .02, 0, h - .028, h), M)
    if a['garland']:
        F.drum(-w * .86, -F.d * .55, h, h + .13, .05, .07, (240, 236, 226))                       # the white pot the red flowers stand in
        _urn(F, -w * .4, -F.d * .4, h, .56)
        _garland(F, w * .98, h, -F.d - .02, t)


@piece('hall painting', (1.6, .07, 1.2), wall=True)
def hall_painting(p, img, cam, a, t):
    """An old, dark landscape in a deep carved gilt frame: a pale evening sky, great trees, a river, two small figures (one in red)."""
    F = Fr(a, p)
    if F.lens[1] > 0:
        return
    w, h, g = F.w, F.h, a['colour'] or GILT
    r = F.rnd
    b = (-w / 2, w / 2, -.07, 0, 0, h)
    F.box(b, g)
    f = F.on(b, 'front')
    e = .13
    F.rect(f, .03, w - .03, .03, h - .03, dk(g, .72))
    F.rect(f, .05, w - .05, .05, h - .05, lt(g, .22))
    for i in range(int(w / .075)):                                                               # carved leaves along the frame
        for y in (.072, h - .072):
            F.oval(f, .075 + (w - .15) * i / int(w / .075 - 1), y, .022, .014, g, .9, n=10)
    for i in range(int(h / .075)):
        for x in (.072, w - .072):
            F.oval(f, x, .075 + (h - .15) * i / int(h / .075 - 1), .014, .022, g, .9, n=10)
    at = lambda x, y: f(e + x * (w - 2 * e), e + y * (h - 2 * e))                             # noqa: E731
    F.rect(at, 0, 1, 0, 1, (168, 156, 122))
    F.poly([at(0, .74), at(.3, .8), at(.62, .72), at(1, .84), at(1, 1), at(0, 1)], (110, 112, 100), None)
    F.poly([at(0, .3)] + [at(x, .42 + .06 * math.sin(6 * x + 1)) for x in np.linspace(0, 1, 16)] + [at(1, .3)], (92, 104, 88), INK, .9)
    F.poly([at(0, 0), at(1, 0), at(1, .3), at(.6, .36), at(0, .33)], (74, 74, 46), INK, .9)
    F.poly([at(.34, 0), at(.62, 0), at(.56, .2), at(.7, .34), at(.63, .35), at(.44, .2)], (146, 150, 136), INK, .9)
    for cx, cy, q in ((.2, .68, .17), (.4, .55, .1), (.88, .62, .15)):
        F.poly([at(cx - .016, .16), at(cx + .02, .16), at(cx + .012, cy), at(cx - .006, cy)], (56, 42, 32), INK, .9)
        for k in (-1, 1):
            F.poly([at(cx, cy - q * 1.2), at(cx + k * q * .5, cy - q * .5), at(cx + k * q * .52, cy - q * .42), at(cx, cy - q * 1.05)], (56, 42, 32), None)
        ph = r.uniform(0, 6)
        F.poly([at(cx + q * (1 + .1 * abs(math.sin(3.5 * k + ph))) * math.cos(k), cy + q * 1.1 * (1 + .12 * abs(math.sin(4 * k + ph))) * math.sin(k)) for k in np.linspace(0, 6.283, 48)], (54, 62, 40), INK, .9)
        F.poly([at(cx - .03 + q * .55 * math.cos(k), cy + .06 + q * .5 * math.sin(k)) for k in np.linspace(0, 6.283, 20)], (76, 82, 50), None)
    for x, c in ((.76, (166, 44, 36)), (.81, (206, 190, 158))):
        F.poly([at(x - .014, .2), at(x + .014, .2), at(x + .008, .29), at(x - .008, .29)], c, INK, .9)
        F.oval(at, x, .305, .008, .016, (204, 164, 130), .9, n=10)


@piece('hall doorway', (1.28, .12, 2.75), {'trim': 'c', 'beyond': 'c'}, {'trim': CREAM, 'beyond': (54, 38, 36)}, wall=True)
def hall_doorway(p, img, cam, a, t):
    """A tall cream door case with a cornice, its doors folded back: a dim room beyond with a lamp and a picture."""
    F = Fr(a, p)
    if F.lens[1] > 0:
        return
    w, h, c, B = F.w / 2, F.h, a['trim'], a['beyond']
    j = .17
    o, top = w - j, h - .3
    F.poly([(-o, 0, 0), (o, 0, 0), (o, 0, top), (-o, 0, top)], B)
    F.poly([(-o, 0, .0), (o, 0, 0), (o, 0, .34), (-o, 0, .22)], dk(B, .7), INK, .9)
    F.poly([(-o * .2, 0, 1.45), (o * .5, 0, 1.45), (o * .5, 0, 2.05), (-o * .2, 0, 2.05)], dk(GILT, .66), INK, .9)
    F.poly([(-o * .12, 0, 1.52), (o * .42, 0, 1.52), (o * .42, 0, 1.98), (-o * .12, 0, 1.98)], dk(B, .62), INK, .9)
    for q in (-1, 1):
        a0, a1 = sorted((q * o, q * w))
        F.box((a0, a1, -.05, 0, 0, top + j), c)
        F.line([((a0 + a1) / 2 - .03, -.051, .2), ((a0 + a1) / 2 - .03, -.051, top + .02)], dk(c, .72), 1.)
        F.line([((a0 + a1) / 2 + .03, -.051, .2), ((a0 + a1) / 2 + .03, -.051, top + .02)], dk(c, .72), 1.)
        F.box((a0 - .01, a1 + .01, -.065, 0, 0, .2), lt(c, .2))
    F.box((-w, w, -.05, 0, top, top + j), c)
    F.line([(-o, -.051, top + .06), (o, -.051, top + .06)], dk(c, .72), 1.)
    F.box((-w - .05, w + .05, -.1, 0, top + j, h - .05), lt(c, .15))
    F.box((-w - .09, w + .09, -.14, 0, h - .05, h), c)


@piece('hall chair', (.74, .74, 1.03))
def hall_chair(p, img, cam, a, t):
    """An upholstered chair with an arched back, piped along its edge (sam-1: the green one his hand rests on). Its back is at +v: `faces` is where its sitter looks."""
    F = Fr(a, p)
    F.shadow(img, cam)
    c, wood = a['colour'] or (112, 122, 74), a['second'] or (84, 54, 36)
    w, d, h = F.w / 2, F.d / 2, F.h

    def arch(v, q=1., z0=.3):
        """The back's outline, a round-shouldered arch."""
        return [(-w * q, v, z0)] + [(-w * q * math.cos(k) * (1 if abs(math.cos(k)) < .97 else 1), v, h - .3 + (.3 - (1 - q) * .35) * math.sin(k) ** .72) for k in np.linspace(0.02, math.pi - .02, 26)] + [(w * q, v, z0)]

    def back():
        fr, bk = d - .15, d
        F.hull(arch(fr) + arch(bk), c)
        v = fr if F.lens[1] < fr else bk
        F.poly(arch(v, .9, .34), lt(c, .07) if v == fr else c, dk(c, .55), DT)
        F.line(arch(v, 1.)[1:-1], dk(c, .55), 1.4)
    items = [((-w, w, d - .15, d, .3, h), back), ((-w + .04, w - .04, -d + .02, d - .15, .28, .47), lambda: F.cushion((-w + .04, w - .04, -d + .02, d - .15, .28, .47), c, .05))]
    for q in (-1, 1):
        A = (q * w - (.12 if q > 0 else 0), q * w + (.12 if q < 0 else 0), -d + .1, d - .15, .3, .64)
        items.append((A, lambda A=A: F.cushion(A, c, .055)))
        for v in (-d + .07, d - .07):
            items.append(((q * (w - .07) - .02, q * (w - .07) + .02, v - .02, v + .02, 0, .29), lambda q=q, v=v: F.leg((q * (w - .07), v, 0), (q * (w - .07), v, .3), .02, wood)))
    F.parts(items)


# ================================================================================================ the drive
@kind('highgrove drive', params={'dark': 'n', 'lean': 'n', 'lean to': 'nums', 'grooves': 'nums', 'dug': 'nums', 'gravel': 'c', 'stars': 'n'},
      defaults={'dark': 0., 'lean': 0., 'lean to': (.6, 5.5, 8.5), 'grooves': (), 'dug': (), 'gravel': (214, 198, 164), 'stars': 170}, plan=True, band=True)
def highgrove_drive(p, img, cam, a, t):
    """The gravel, the sky and what is round the edge; and what the magic does to the whole place (its `dark` and `lean` are read by every piece outdoors here)."""
    pc = a['piece']
    k = a['dark']
    Y = Yard(a, p)
    ox, od, oz = pc.cam_at
    f, r_ = pc._f, pc._r
    ahead = lambda s, g, z: (ox + f[0] * g + r_[0] * s, z, od + f[1] * g + r_[1] * s)        # noqa: E731
    sky = mix((206, 218, 228), (16, 24, 72), k)
    raw = lambda pts, col, line=None, lw=DT: (lambda q: p.poly(q, col, line, lw) if q else None)(pc.poly3(pts))      # noqa: E731  (already the night's own colour)
    raw([ahead(-900, 400, -40), ahead(900, 400, -40), ahead(900, 400, 900), ahead(-900, 400, 900)], sky)
    rnd = random.Random(8)
    for i in range(9):                                                                           # flat winter clouds, blue-violet drifts by night
        s, z, w, h = (-1 + 2 * (i + rnd.uniform(.3, .7)) / 9) * 330, 150 + 150 * ((i * 5) % 9) / 9, rnd.uniform(34, 62), rnd.uniform(9, 15)
        m = rnd.choice((3, 4, 5))
        raw([ahead(s - w + 2 * w * j / 36, 390, z + h * (1 - (2 * j / 36 - 1) ** 2) ** .5 * (.7 + .3 * abs(math.sin(math.pi * m * j / 36)))) for j in range(37)] + [ahead(s + w * .9, 390, z - h * .25), ahead(s - w * .9, 390, z - h * .25)],
            mix((232, 238, 242), ((42, 38, 104), (24, 52, 104))[i % 2], k))
    for i in range(int(a['stars'])):
        s, z, big, when = rnd.uniform(-190, 190), 30 + 290 * rnd.random() ** .7, rnd.random(), rnd.uniform(.3, .85)
        on = min(1., max(0., (k - when) / .15))
        if on <= 0:
            continue
        R = (.55 + .75 * big) * on
        col = ((255, 255, 246), (206, 222, 255), (255, 236, 190))[i % 3]
        if big > .86:                                                                            # a few with four points (sam-6)
            raw([ahead(s + (2.6 * R if q % 2 == 0 else .62 * R) * math.cos(q * math.pi / 4), 380, z + (2.6 * R if q % 2 == 0 else .62 * R) * math.sin(q * math.pi / 4)) for q in range(8)], col)
        else:
            raw([ahead(s + R * math.cos(q * math.pi / 4), 380, z + R * math.sin(q * math.pi / 4)) for q in range(8)], col)
    for ring, (D, fade) in enumerate(((120., .5), (62., .2))):                                   # the park's trees all the way round
        b = 0.
        while b < 2 * math.pi:
            w, h = rnd.uniform(6, 11), rnd.uniform(8, 15) * (1 if ring else 1.3)
            x, d = D * math.sin(b), 8 + D * math.cos(b)
            c = mix(rnd.choice(((74, 96, 58), (96, 92, 58), (64, 86, 62), (112, 98, 66))), (206, 218, 228), fade)
            m = rnd.choice((3, 4, 5))
            if pc.cam_d(x, d) > 3:
                Y.poly([Y.at(x, 0, d, -w + 2 * w * j / 28, h * (.3 + .7 * (1 - (2 * j / 28 - 1) ** 2) ** .5) * (.86 + .14 * abs(math.sin(math.pi * m * j / 28)))) for j in range(29)] + [Y.at(x, -1, d, w, 0), Y.at(x, -1, d, -w, 0)], c, INK, .9)
            b += w * 1.25 / D
    x0, x1, d0, d1 = pc.x0, pc.x1, pc.d0, pc.d1
    G = a['gravel']
    Y.poly([(-160, 0, -160), (160, 0, -160), (160, 0, 170), (-160, 0, 170)], (122, 138, 84), None)
    Y.poly([(x0, 0, d0), (x1, 0, d0), (x1, 0, d1), (x0, 0, d1)], G, INK, DT)
    for i in range(16):                                                                          # patches where wheels and feet have moved it
        x, d, w, e = rnd.uniform(-7, 7), rnd.uniform(1, 16), rnd.uniform(.8, 2.4), rnd.uniform(.2, .7)
        q0 = rnd.uniform(0, 6)
        Y.poly([(x + w * math.cos(q) * (1 + .12 * math.sin(3 * q + q0)), 0, d + e * math.sin(q) * (1 + .15 * math.sin(4 * q + q0))) for q in np.linspace(0, 6.283, 26)], dk(G, .955) if i % 2 else lt(G, .16), None)
    for i in range(1700):                                                                        # single stones: more of them where we are near
        d = od + 2.2 + 15 * rnd.random() ** 1.5
        x = ox + rnd.uniform(-.5, .5) * (d - od) * 1.0
        R = rnd.uniform(.007, .015) * (1 + .1 * (d - od))
        c = rnd.choice((dk(G, .8), dk(G, .88), lt(G, .45), (188, 164, 124)))
        Y.poly([(x - R, 0, d), (x - R * .3, 0, d - R * .8), (x + R, 0, d - R * .3), (x + R * .4, 0, d + R * .8)], c, None)
    g, dug = list(a['grooves'] or ()), list(a['dug'] or ())
    for i in range(len(g) // 4):                                                                 # two heels dragged: a dark trough each, stones thrown up along both sides
        q = max(0., min(1., dug[i] if i < len(dug) else 0.))
        if q > .02:
            ax, ad, bx, bd = g[4 * i:4 * i + 4]
            L = math.hypot(bx - ax, bd - ad) or 1.
            nx, nd = -(bd - ad) / L, (bx - ax) / L
            R = random.Random(i + 3)
            for side in (-.13, .13):
                n = max(3, int(L * q / .09))
                mid = []
                for m in range(n + 1):
                    e = q * m / n
                    o = side + .05 * math.sin(5 * e * L + i + side * 9) + R.uniform(-.008, .008)
                    mid.append((ax + (bx - ax) * e + nx * o, ad + (bd - ad) * e + nd * o))
                edge = lambda o: [(x + nx * o, 0, d + nd * o) for x, d in mid]               # noqa: E731
                wide = [R.uniform(.05, .066) for _ in mid]
                Y.poly([(x + nx * w * 1.75, 0, d + nd * w * 1.75) for (x, d), w in zip(mid, wide)] + [(x - nx * w * 1.75, 0, d - nd * w * 1.75) for (x, d), w in reversed(list(zip(mid, wide)))], lt(G, .3), dk(G, .6), .9)
                Y.poly([(x + nx * w, 0, d + nd * w) for (x, d), w in zip(mid, wide)] + [(x - nx * w, 0, d - nd * w) for (x, d), w in reversed(list(zip(mid, wide)))], dk(G, .66), INK, DT)
                for x, d in mid[::2]:
                    for s in (-1, 1):
                        o, z = s * R.uniform(.11, .2), .0
                        Y.poly([(x + nx * o - .02, z, d + nd * o), (x + nx * o + .004, z + .02, d + nd * o), (x + nx * o + .024, z, d + nd * o)], dk(G, .84), INK, .8)


# ================================================================================================ the front
def _sash(F, s, z, w, h, v, lamp=0., stone=STONE, sill=True, bars=(3, 4), glow=None):
    """A white sash window in a stone surround, its glass dark with a pale sky in the top panes (lamp 0 to 1: a warm room behind it at night)."""
    R = lambda s0, s1, t0, t1, c, line=INK, lw=DT, vv=v: F.poly([(s0, vv, t0), (s1, vv, t0), (s1, vv, t1), (s0, vv, t1)], c, line, lw)        # noqa: E731
    e = .12
    R(s - w / 2 - e, s + w / 2 + e, z - .02, z + h + e, lt(stone, .22))
    R(s - w / 2, s + w / 2, z, z + h, (246, 245, 240))
    g = .055
    nx, nz = bars
    pw, ph = (w - g) / nx, (h - g) / nz
    for i in range(nx):
        for j in range(nz):
            c = ((74, 88, 100), (86, 100, 112), (66, 78, 92))[(i * 2 + j) % 3]
            if j == nz - 1 or (j == nz - 2 and i == 0):
                c = (150, 168, 180)
            q = [(s - w / 2 + g + i * pw, v, z + g + j * ph), (s - w / 2 + (i + 1) * pw, v, z + g + j * ph), (s - w / 2 + (i + 1) * pw, v, z + (j + 1) * ph), (s - w / 2 + g + i * pw, v, z + (j + 1) * ph)]
            if lamp > 0:
                glow(q, mix(night(c, 1.), (246, 190, 96) if j < nz - 1 else (222, 158, 78), lamp))
            else:
                F.poly(q, c, INK, .9)
    R(s - w / 2, s + w / 2, z + h * .49, z + h * .49 + .05, (250, 249, 244), INK, .9)
    if sill:
        R(s - w / 2 - e - .06, s + w / 2 + e + .06, z - .13, z - .02, lt(stone, .1))


def _wreath(F, Y, pivot, drop, R, seed):
    """A round wreath of mixed evergreen with oranges, on a long dark red ribbon over the door's top; leaning, it swings off the door towards the point."""
    r = random.Random(seed)
    L = Y.s['lean']
    down = np.array([0., 0., -1.])
    u = np.zeros(3)
    if L > 0:
        x, z, d = F.W(*pivot)
        to = Y.s['to']
        v = np.array([to[0] - x, to[2] - d, to[1] - z])
        s, c = F.fw
        u = np.array([v[0] * F.rt[0] + v[1] * F.rt[1], .3 * (v[0] * s + v[1] * c), v[2]])       # (shown across the door, not straight at the lens, where the ring would be edge on)
        u /= np.linalg.norm(u)
    dirn = down * (1 - .92 * L) + u * L * 1.25
    dirn /= np.linalg.norm(dirn)
    side = np.cross(dirn, [0., 1., 0.])
    side = side / (np.linalg.norm(side) or 1.) * (1 if np.cross(dirn, [0., 1., 0.])[0] > 0 else -1)
    piv = np.array(pivot, float)
    mid = piv + dirn * (drop + R)
    at = lambda s, y: tuple(mid + side * s - dirn * y)                                       # noqa: E731  y towards the pivot
    red = (112, 22, 32)
    F.poly([tuple(piv - side * .035), tuple(piv + side * .035), tuple(mid - dirn * (R * .55) + side * .035), tuple(mid - dirn * (R * .55) - side * .035)], red, INK, DT)
    n = 26
    for ring, (q, col) in enumerate(((1., (40, 72, 46)), (.8, (62, 98, 56)), (.62, (48, 82, 52)))):
        for i in range(n):
            e = 2 * math.pi * (i + .5 * ring) / n + r.uniform(-.08, .08)
            c, L_ = (q * R * .72 * math.cos(e), q * R * .72 * math.sin(e)), R * r.uniform(.4, .56)
            k = e + r.uniform(-.5, .5) + .5
            tip = (c[0] + L_ * math.cos(k), c[1] + L_ * math.sin(k))
            nx, ny = -math.sin(k) * R * .11, math.cos(k) * R * .11
            m = ((c[0] + tip[0]) / 2, (c[1] + tip[1]) / 2)
            F.poly([at(*c), at(m[0] + nx, m[1] + ny), at(*tip), at(m[0] - nx, m[1] - ny)], mix(col, (112, 128, 74), .3 * (i % 3 == 0)), INK if ring == 0 else dk(col, .5), .8)
    for i, (e, q) in enumerate(((.3, .72), (1.5, .8), (2.5, .66), (3.6, .8), (4.5, .7), (5.4, .82))):
        F.poly([at(q * R * math.cos(e) + R * .15 * math.cos(k), q * R * math.sin(e) + R * .15 * math.sin(k)) for k in np.linspace(0, 6.283, 14)], (222, 116, 40) if i % 2 else (204, 84, 40), INK, DT)
    for q in (-1, 1):                                                                            # the bow
        F.poly([at(0, R * .62), at(q * R * .34, R * .82), at(q * R * .38, R * .56)], red, INK, DT)
        F.poly([at(q * .01, R * .6), at(q * R * .12, R * .12), at(q * R * .24, R * .16), at(q * R * .07, R * .6)], dk(red, .86), INK, DT)


@piece('highgrove front', (16.4, 9., 10.7), {'door': 'n', 'stone': 'c'}, {'door': 0., 'stone': STONE})
def highgrove_front(p, img, cam, a, t):
    """The entrance front (sam-3; the whole of it in references/places/christmas-preach): three floors of honey stone, white sash windows, round columns either side of a white double door
    of six panels, two wreaths, two stone steps, a creeper, a parapet with stone balls, chimneys."""
    Y = Yard(a, p)
    k = Y.s['dark']
    F = Fr(a, Y.p)
    w, dp, h, S, D = F.w / 2, F.d / 2, F.h, a['stone'], a['door']
    f = -dp                                                                                      # the wall's face
    ink = lambda pts, col: (lambda q: p.poly(q, col, night(INK, k), .9) if q else None)(F.two(pts))      # noqa: E731  what shines at night keeps its own colour
    for s in (-.52, .1, .6):                                                                      # chimney stacks behind the parapet
        F.box((s * w - .55, s * w + .55, -dp + 3, -dp + 4, h - .3, h + 2.7), dk(S, .92))
        F.box((s * w - .65, s * w + .65, -dp + 2.9, -dp + 4.1, h + 2.7, h + 2.85), S)
        for q in (-.3, 0, .3):
            F.drum(s * w + q, -dp + 3.5, h + 2.85, h + 3.25, .11, .09, (190, 122, 84))
    F.box((-w, w, -dp, dp, 0, h - .5), S)
    if not F.seen((-w, w, -dp, dp, 0, h), 'front'):
        return
    r = random.Random(4)
    rect = lambda s0, s1, z0, z1, c, line=INK, lw=DT, v=f: F.poly([(s0, v, z0), (s1, v, z0), (s1, v, z1), (s0, v, z1)], c, line, lw)        # noqa: E731
    e = .36
    n = int((h - .5) / e)
    for j in range(n):                                                                           # squared stones: single ones a shade off, a joint here and there
        for i in range(int(2 * w / .8)):
            s = -w + .8 * (i + .5 * (j % 2))
            if s + .8 > w:
                continue
            q = r.random()
            if q < .16:
                rect(s, s + .8, j * e, (j + 1) * e, dk(S, .95) if q < .08 else lt(S, .16), None)
            if q > .5:
                F.line([(s, f, j * e), (s + .8 * (1 if q > .7 else .5), f, j * e)], dk(S, .84), .9)
            if q > .8:
                F.line([(s, f, j * e), (s, f, (j + 1) * e)], dk(S, .84), .9)
    F.box((-w - .06, w + .06, f - .1, f, 0, .55), dk(S, .94))                                     # plinth, floor lines, cornice, parapet
    for z, o in ((4.05, .1), (7.45, .08)):
        F.box((-w - .04, w + .04, f - o, f, z, z + .22), lt(S, .16))
    lamp = max(0., (k - .45) / .55)
    cols = [D - 5.5, D - 3.05, D + 3.05, D + 5.5, D + 7.95]
    cols = [c for c in cols if abs(c) < w - .7]
    lit = {(0, D + 3.05), (1, D - 3.05), (2, D + 5.5)}
    for s in cols:
        F.poly([(s - .95, f - .005, .55)] + [(s + .95 * math.cos(q), f - .005, 2.95 + .95 * math.sin(q)) for q in np.linspace(math.pi, 0, 20)] + [(s + .95, f - .005, .55)], dk(S, .93), INK, DT)     # the arched recess
        _sash(F, s, .95, 1.15, 2.25, f - .01, lamp if (0, s) in lit else 0., S, glow=ink)
    for s in cols + [D]:
        _sash(F, s, 4.85, 1.1, 1.95, f - .01, lamp if (1, s) in lit else 0., S, glow=ink)
        _sash(F, s, 8.0, 1.05, 1.35, f - .01, lamp if (2, s) in lit else 0., S, bars=(3, 3), glow=ink)
    F.box((-w - .3, w + .3, f - .32, f, h - .95, h - .62), lt(S, .16))
    F.box((-w - .1, w + .1, f - .1, f + .4, h - .62, h), S)
    F.box((-w - .16, w + .16, f - .16, f + .45, h, h + .1), lt(S, .16))
    for s in np.linspace(-w, w, 6):
        F.box((s - .24, s + .24, f - .12, f + .36, h + .1, h + .24), lt(S, .1))
        F.hull([(s + .19 * math.cos(q) * math.cos(b), f + .1 + .19 * math.sin(q) * math.cos(b), h + .4 + .19 * math.sin(b)) for q in np.linspace(0, 6.283, 12) for b in np.linspace(-1.57, 1.57, 7)], S)

    # the doorway: steps, narrow side lights, round columns, a flat hood, the white doors
    st = (176, 168, 150)
    F.box((D - 1.95, D + 1.95, f - .95, f, 0, .16), st)
    F.box((D - 1.65, D + 1.65, f - .55, f, .16, .32), lt(st, .08))
    z0, H, W = .32, 3.05, .95
    rect(D - 1.9, D + 1.9, z0, 3.72, lt(S, .1))
    for q in (-1, 1):                                                                            # a tall thin window each side
        _sash(F, D + q * 1.62, 1.0, .3, 2.1, f - .012, 0., S, sill=False, bars=(1, 5))
    rect(D - W - .12, D + W + .12, z0, z0 + H + .12, (238, 236, 228), INK, LW, f - .015)
    white = (250, 249, 244)
    for q in (-1, 1):
        s0, s1 = sorted((D, D + q * W))
        rect(s0, s1, z0, z0 + H, white, INK, LW, f - .02)
        for b0, b1 in ((.09, .98), (1.13, 1.86), (2.01, 2.9)):                                   # three panels a leaf, six in all
            m = .13
            rect(s0 + m, s1 - m, z0 + b0, z0 + b1, dk(white, .93), INK, DT, f - .021)
            rect(s0 + m + .06, s1 - m - .06, z0 + b0 + .06, z0 + b1 - .06, white, INK, .9, f - .022)
    F.oval(lambda s, z: (s, f - .06, z), D + .1, z0 + 1.055, .05, None, (208, 164, 70), DT, n=16)
    F.oval(lambda s, z: (s, f - .03, z), D + .1, z0 + 1.3, .022, None, (208, 164, 70), .9, n=10)
    for q in (-1, 1):
        c = D + q * 1.27
        F.drum(c, f - .22, z0, z0 + .2, .21, .19, lt(S, .1))
        F.drum(c, f - .22, z0 + .2, 3.42, .155, .13, lt(S, .06))
        F.box((c - .2, c + .2, f - .42, f, 3.42, 3.56), lt(S, .1))
    F.box((D - 1.62, D + 1.62, f - .42, f, 3.56, 3.86), lt(S, .06))
    F.box((D - 1.75, D + 1.75, f - .56, f, 3.86, 4.0), lt(S, .2))
    for q in (-1, 1):
        _wreath(F, Y, (D + q * .47, f - .05, z0 + H - .08), .72, .36, 6 + q)

    # the creeper: a twisted bare stem and its branches, leaves in green, olive and rust; the tips lean
    wd = lambda s, z, v=f - .06: F.W(s, v, z)                                                # noqa: E731
    r = random.Random(12)

    def grow(s, z, ang, L, th, gen):
        pts, q = [(s, z)], ang
        for _ in range(max(3, int(L / .24))):
            q += r.uniform(-.38, .38) + .06 * (math.pi / 2 - q)
            if s + .24 * math.cos(q) > D - 1.5 and z < 4.3:                                      # trained clear of the doorway
                q = math.pi - q if math.cos(q) > 0 else q
            s, z = s + .24 * math.cos(q), z + .24 * math.sin(q)
            pts.append((s, z))
        root = wd(*pts[0])
        P = [Y.pull(wd(*c), root, .1) for c in pts]
        Y.line(P, INK, th + 1.6)
        Y.line(P, (104, 80, 58), th)
        for i, c in enumerate(pts[1:], 1):
            if gen < 2 and r.random() < .42:
                grow(*c, ang + r.choice((-1, 1)) * r.uniform(.5, 1.1), L * r.uniform(.4, .6), th * .6, gen + 1)
            if i > 2 and r.random() < .5:
                tips.append(c)
    tips = []
    grow(D - 1.98, .3, 1.75, 6.2, 5., 0)
    grow(D - 4.3, .3, 1.5, 6.8, 5., 0)
    grow(D - 6.6, .3, 1.35, 6.4, 5., 0)
    for i, (s, z) in enumerate(tips):
        if -w - .3 < s < D - 1.35 or z > 4.25:
            o = [c for c in cols if abs(s - c) < .72]                                            # clipped back from the windows, as a gardener would
            inside = o and (.9 < z < 3.3 or 4.8 < z < 6.9 or 8 < z < 9.4)
            if inside and i % 3:
                continue
            greens = (((58, 84, 44), (82, 108, 52), (112, 126, 62)), ((74, 88, 44), (106, 112, 54), (150, 122, 58)), ((112, 82, 44), (146, 92, 50), (166, 118, 60)))[i % 7 // 3]
            for m in range(3 if inside else 11):
                e, q = r.uniform(0, 6.283), (.1 if inside else .36) * r.random() ** .6
                L, k_ = r.uniform(.15, .25), r.uniform(-2.6, -.5)
                c = (s + q * math.cos(e), z + q * math.sin(e))
                leaf = [(0, 0), (.28, .3), (.42, .22), (.62, .36), (1, 0), (.62, -.36), (.42, -.22), (.28, -.3)]
                Y.poly([Y.pull(wd(c[0] + L * (x * math.cos(k_) - y * math.sin(k_)), c[1] + L * (x * math.sin(k_) + y * math.cos(k_)), f - .1), wd(s, z - .5), .5) for x, y in leaf], greens[r.randrange(3)], INK, .8)


# ================================================================================================ pots and shrubs
@piece('box ball pot', (1.24, 1.24, 1.86))
def box_ball_pot(p, img, cam, a, t):
    """A clipped box dome in a carved stone pot (sam-3): a rolled rim, a swag round it, a stepped foot."""
    Y = Yard(a, p)
    F = Fr(a, Y.p)
    if Y.s['dark'] < .5:
        F.shadow(img, cam, .05, .2, True)
    c = a['colour'] or (190, 172, 140)
    q = F.w / 1.24
    F.drum(0, 0, 0, .09 * q, .33 * q, .33 * q, dk(c, .9))
    F.drum(0, 0, .09 * q, .56 * q, .27 * q, .42 * q, c)
    F.drum(0, 0, .56 * q, .68 * q, .46 * q, .48 * q, lt(c, .1), open_=(70, 58, 44))
    x, d, z = F.x, F.y, F.z
    y = F.pc._f                                                                                  # towards us, so the carving lies on the side we see
    skin = lambda s, h, R: Y.at(x - y[0] * math.sqrt(max(.01, R * R - s * s)), z + h * q, d - y[1] * math.sqrt(max(.01, R * R - s * s)), s, 0)       # noqa: E731
    for j in (-1, 0, 1):
        pts = [skin(q * .36 * (.67 * j + .33 * e) * .95, .47 - .13 * (1 - e * e), .37 * q) for e in np.linspace(-1, 1, 9)]
        Y.line(pts, dk(c, .55), 3.4)
        Y.line(pts, lt(c, .28), 1.6)
    for j in (-1.5, -.5, .5, 1.5):
        P = skin(q * .24 * j * .95, .47, .37 * q)
        Y.poly([Y.at(*P, .03 * math.cos(k), .03 * math.sin(k)) for k in np.linspace(0, 6.283, 12)], lt(c, .2), INK, .9)
    H = F.h - .72 * q
    g = ((50, 82, 44), (68, 104, 52), (92, 126, 62))
    Y.bush(x, z + .72 * q + H * .24, d, F.w * .485, H * .74, g, 3 + int(a.get('seed', 0)), root=(x, z + .6 * q, d), k=.5, leaves=1.5, bumps=14, dome=True)


@piece('shrub bed', (3., 1.2, 1.4), {'sort': 's'}, {'sort': 'mixed'})
def shrub_bed(p, img, cam, a, t):
    """A bed of shrubs, each its own height and green, the grey-leaved ones low in front (sort low: only a low spreading plant)."""
    Y = Yard(a, p)
    x, d, z = a['piece'].mid[0], a['piece'].mid[1], a['piece'].mid[2]
    F = Fr(a, Y.p)
    r = random.Random(int(a.get('seed', 0)) * 5 + 2)
    w, h = F.w, F.h
    greens = (LEAF, ((46, 78, 48), (62, 100, 58), (88, 124, 70)), ((84, 100, 52), (112, 124, 62), (146, 142, 76)), ((62, 82, 58), (84, 106, 76), (110, 130, 98)))
    grey = ((112, 128, 108), (140, 154, 132), (170, 180, 158))
    if a['sort'] == 'low':
        rows = [(0, h, max(4, int(w / .2)), (((78, 104, 60), (102, 128, 72), (132, 150, 92)),))]
    else:
        rows = [(.35, h, max(2, int(w / .85)), greens), (-.05, h * .66, max(2, int(w / .7)), greens[1:]), (-.4, h * .4, max(3, int(w / .5)), (grey, grey, LEAF))]
    for back, tall, n, cols in rows:
        for i in range(n):
            s = (-.5 + (i + .5) / n) * w + r.uniform(-.08, .08)
            hh = tall * r.uniform(.78, 1.08)
            X, _, D = F.W(s, back * F.d, 0)
            Y.bush(X, z + hh * .46, D, w / n * r.uniform(.6, .78), hh * .54, cols[(i + int(a.get('seed', 0))) % len(cols)], r.randrange(9999), root=(X, z, D), k=.55, leaves=.8, bumps=r.choice((7, 9, 11)))
