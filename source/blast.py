"""MAP  blast: everything that blows up, burns, smokes or crumbles, in the house look: flat lumpy paper pieces that thin out. No stars, no white flash, no glow, no gradient, nothing see-through.
Every thing is a function of time from a seed: any one drawing can be made alone and comes out the same. Places are metres (x right, y up, z away from us), times are the shot's own seconds.

  View(eye, f, horizon) ........ the camera: metres to dots. Upright lines stay upright. A moving camera is a new View for each drawing. page/w: 1080 dots wide, or bigger
  scene(img, view, t, things) .. paints every thing on a PIL page, far to near. A thing has items(view, t) -> [(how far, paint(array))]; a film's own thing joins in the same way
  Burst(seed, p, t0, size) ..... one explosion, size = how far it reaches in metres; kind 'fire' or 'splash' (a hit on water)
  Fire(seed, p, wide, t0, tall)  flames that stay; grow: how strong it is at time t (0 to 1 and over), handed in
  Smoke(seed, p, wide, t0) ..... a column that keeps rising and thins out at the top; until: when it stops being fed
  Dust(seed, p, t0, reach) ..... rolls out along the ground both ways
  Debris(seed, p, t0, n, size) . chunks thrown, each falls by its own weight, lands and stays
  Shine(seed, p, wide, t0) ..... a fire's light on water in front of it: loose flat flecks that shift; long: how far down the page, in metres at p
  poly, heap ................... the two ways of painting: one shape with its line; many lumps as one cloud with one line round it
  PAL .......................... the colours, 'day' and 'night'
    python3 source/blast.py OUT.jpg     all of them on one sheet
"""
import os
import sys

import cv2
import numpy as np

import houseline               # noqa: E402
import rustic                  # noqa: E402

INK = (24, 20, 22)
G = 9.8
PAL = {
    'day': dict(fire=[(150, 52, 34), (214, 92, 38), (240, 164, 62)], smoke=[(74, 68, 68), (104, 97, 95), (136, 128, 124)], dust=[(168, 150, 126), (192, 175, 150), (214, 200, 177)],
                chunk=[(150, 140, 126), (196, 184, 162), (112, 106, 102)], water=[(120, 160, 172), (176, 204, 208), (214, 228, 226)]),
    'night': dict(fire=[(138, 42, 30), (206, 84, 34), (238, 160, 58)], smoke=[(50, 50, 62), (68, 66, 78), (92, 86, 92)], dust=[(78, 72, 74), (98, 90, 88), (118, 108, 102)],
                  chunk=[(70, 66, 68), (98, 90, 86), (52, 50, 56)], water=[(48, 72, 92), (82, 110, 128), (132, 156, 166)]),
}


# ------------------------------------------------------------------------------------------------ the camera
class View:
    def __init__(self, eye=(0., 10., 0.), f=3000., horizon=900., cx=540., near=3., w=1080):
        self.eye, self.f, self.horizon, self.cx, self.near, self.k = np.asarray(eye, float), f, horizon, cx, near, w / 1080

    def at(self, p):
        """Metres (..., 3) to dots x, y and dots to a metre there."""
        q = np.asarray(p, float) - self.eye
        s = self.f / np.maximum(q[..., 2], self.near) * self.k
        return self.cx * self.k + q[..., 0] * s, self.horizon * self.k - q[..., 1] * s, s

    def xy(self, p):
        x, y, _ = self.at(p)
        return np.stack([x, y], -1)

    def far(self, z):
        return z - self.eye[2]


def scene(img, view, t, things):
    from PIL import Image
    a = np.array(img.convert('RGB'))
    todo = [it for th in things for it in th.items(view, t)]
    for _, paint in sorted(todo, key=lambda it: -it[0]):
        paint(a)
    img.paste(Image.fromarray(a))
    return img


# ------------------------------------------------------------------------------------------------ painting
SH = 4                                      # cv2's parts of a dot
LINE = 2.4                                  # `an outline` here, dots at 1080 wide: First Strike's own width. A new film's: houseline.py


def _i(p):
    return np.round(np.clip(np.asarray(p), -9000, 9000) * (1 << SH)).astype(np.int32)


def poly(a, pts, fill=None, line=LINE, ink=INK, shut=True):
    q = _i(pts)
    if fill is not None:
        cv2.fillPoly(a, [q], fill, cv2.LINE_AA, SH)
    if line:
        cv2.polylines(a, [q], shut, ink, max(1, int(houseline.line(line, LINE, a.shape[1] / 1080, True) + .49)) if rustic.fine() else max(1, int(round(line * a.shape[1] / 1080))), cv2.LINE_AA, SH)


def heap(a, shapes, fill, line=LINE):
    """Many lumps [(points round 0, x, y, wide, tall)] in dots, one colour, one line round the lot. Lumps off the page or under a dot are left out."""
    h, w = a.shape[:2]
    e = houseline.line(line, LINE, w / 1080)
    keep = [s for s in shapes if s[3] > 1.2 and -s[3] * 2 < s[1] < w + s[3] * 2 and -s[4] * 2 < s[2] < h + s[4] * 2]
    for grow, c in ((e, INK), (0., fill)):
        for u, x, y, rx, ry in keep:
            cv2.fillPoly(a, [_i(u * (rx + grow, ry + grow) + (x, y))], c, cv2.LINE_AA, SH)


def _lumps(n=36):
    """Cloud pieces: uneven scallops round a lopsided middle."""
    out = []
    for i in range(n):
        r = np.random.default_rng([77, i])
        m = r.integers(5, 9)
        cuts = np.cumsum(r.uniform(.6, 1.5, m))
        cuts = np.r_[0, cuts / cuts[-1]] * 2 * np.pi
        th = np.linspace(0, 2 * np.pi, 40, endpoint=False)
        k = np.searchsorted(cuts, th, 'right') - 1
        q = (th - cuts[k]) / (cuts[k + 1] - cuts[k])
        rad = .82 + r.uniform(.1, .3, m)[k] * np.sin(np.pi * q) ** .8 + .1 * np.sin(th + r.uniform(0, 6)) + .06 * np.sin(2 * th + r.uniform(0, 6))
        out.append(np.stack([np.cos(th), np.sin(th)], 1) * rad[:, None])
    return out


def _tongues(n=16):
    """Flames: a fat foot, a bent point. 0,0 is the foot; one wide each way, one tall."""
    out = []
    for i in range(n):
        r = np.random.default_rng([78, i])
        v = np.linspace(0, 1, 15)
        wide = np.sin(np.pi * np.clip(v, 0, 1) ** .55) ** .8 * (1 - v) ** .35 * 1.12 + .35 * (1 - v) ** 4
        bend = r.uniform(-.55, .55) * v ** 2 + r.uniform(.05, .16) * np.sin(v * 7 + r.uniform(0, 6)) * v
        side = wide * (1 + r.uniform(-.12, .12))
        out.append(np.r_[np.stack([bend - side, -v], 1), np.stack([bend + wide, -v], 1)[::-1][1:]])
    return out


def _chunks(n=16):
    out = []
    for i in range(n):
        r = np.random.default_rng([79, i])
        m = r.integers(4, 7)
        th = (np.arange(m) + r.uniform(-.3, .3, m)) / m * 2 * np.pi
        out.append(np.stack([np.cos(th), np.sin(th)], 1) * r.uniform(.65, 1.15, m)[:, None])
    return out


LUMP, TONGUE, CHUNK = _lumps(), _tongues(), _chunks()


def _turn(p, th):
    c, s = np.cos(th), np.sin(th)
    return p @ np.array([[c, s], [-s, c]])


# ------------------------------------------------------------------------------------------------ the things
class Burst:
    """The middle stays hot longest; each lump goes yellow, orange, red, then smoke, each a flat colour, and breaks up small."""

    def __init__(self, seed, p, t0, size=10., kind='fire', look='day', n=None, slow=1., near=0.):
        r = np.random.default_rng([1, seed])
        n = n or int(np.clip(10 + size * 1.6, 12, 40))
        self.p, self.t0, self.size, self.kind, self.pal, self.slow, self.near = np.asarray(p, float), t0, size, kind, PAL[look], slow, near
        th, d = r.uniform(-.25 * np.pi, 1.25 * np.pi, n), np.sqrt(r.uniform(0, 1, n))
        d[:2] = .1
        d[2::5] = r.uniform(1.05, 1.5, len(d[2::5]))                      # a few small ones thrown clear, so the edge is never a neat ball
        self.dir = np.stack([np.cos(th) * d, np.sin(th) * d * (.9 if kind == 'fire' else 2.2)], 1) * size * .75
        if kind == 'splash':
            self.dir[:, 0] *= .55
            self.dir[:, 1] = np.abs(self.dir[:, 1])
        self.r = size * r.uniform(.24, .42, n) * np.maximum(1.15 - .6 * d, .2)
        self.shape, self.rot, self.spin = r.integers(0, len(LUMP), n), r.uniform(0, 6.3, n), r.uniform(-.7, .7, n)
        self.hot = np.maximum(.34 - .2 * d, .1) * r.uniform(.75, 1.25, n) * (1 + size / 40)      # seconds in each hot colour
        self.life = r.uniform(.75, 1.6, n) * (1 + size / 40)
        self.late = r.uniform(0, .07, n) * (np.arange(n) > 2)

    def end(self):
        return self.t0 + float((self.life + self.late).max()) * self.slow

    def items(self, view, t):
        if not self.t0 <= t < self.end():
            return []
        return [(view.far(self.p[2]) - self.near, lambda a: self.paint(a, view, t))]

    def paint(self, a, view, t):
        age = (t - self.t0) / self.slow - self.late + .03
        x, y, s = view.at(self.p)
        go = 1 - np.exp(-np.maximum(age, 0) * 7)
        wet = self.kind == 'splash'
        up = self.dir[:, 1] * go + (-4.9 * age ** 2 * 1.6 if wet else self.size * .35 * age)
        left = np.clip((self.life - age) / (self.life * .4), 0, 1)             # it breaks up small
        rad = self.r * (.35 + .65 * go) * left ** .7 * (age > 0) * (.55 if wet else 1)
        q = age / self.hot
        stage = np.where(q < 1, 5, np.where(q < 2.1, 4, np.where(q < 3, 3, self.shape % 3)))
        rad = np.where(rad < self.size * .045, 0, rad)                         # crumbs only speckle the picture
        cols = self.pal['smoke'] + self.pal['fire'] if not wet else self.pal['water'] * 2
        for c in range(6):
            on = [i for i in np.flatnonzero((stage == c) & (rad > 0)) if not wet or up[i] > -rad[i]]
            heap(a, [(_turn(LUMP[self.shape[i]], self.rot[i] + self.spin[i] * age[i]), x + self.dir[i, 0] * go[i] * s, y - up[i] * s, rad[i] * s, rad[i] * s) for i in on], cols[c])


class Smoke:
    """Fed at the foot for ever (or until `until`): each lump rises, leans with the wind, swells, then breaks up small and is gone. Three flat greys, the darkest behind."""

    def __init__(self, seed, p, wide, t0, rise=9., wind=2.5, life=5., every=.1, big=None, look='day', until=1e9, grow=None, near=0.):
        r = np.random.default_rng([2, seed])
        self.p, self.t0, self.rise, self.wind, self.life, self.every, self.until, self.near = np.asarray(p, float), t0, rise, wind, life, every, until, near
        self.pal, self.grow = PAL[look]['smoke'], grow
        n = self.n = 997
        self.x, self.r = r.uniform(-.5, .5, n) * wide, (big or wide * .45) * r.uniform(.6, 1.3, n)
        self.v, self.l = r.uniform(.8, 1.2, n), r.uniform(.7, 1.1, n) * life
        self.shape, self.rot, self.spin, self.sway = r.integers(0, len(LUMP), n), r.uniform(0, 6.3, n), r.uniform(-.35, .35, n), r.uniform(0, 6.3, n)

    def items(self, view, t):
        return [(view.far(self.p[2]) - self.near, lambda a: self.paint(a, view, t))] if t > self.t0 else []

    def paint(self, a, view, t):
        last = int((min(t, self.until) - self.t0) / self.every)
        k = np.arange(max(0, int((t - self.t0 - self.life * 1.1) / self.every)), last + 1)
        i = k % self.n
        born = self.t0 + k * self.every
        age = t - born
        on = (age > 0) & (age < self.l[i])
        k, i, age, born = k[on], i[on], age[on], born[on]
        q = age / self.l[i]
        power = 1. if self.grow is None else np.array([self.grow(b) for b in born])
        rad = self.r[i] * (.45 + 1.1 * q ** .7) * np.clip(age / .25, 0, 1) * np.clip((1 - q) / .45, 0, 1) ** .7 * power ** .5
        x, y, s = view.at(self.p)
        px = x + (self.x[i] * (1 + q) + self.wind * age ** 1.3 + self.r[i] * .3 * np.sin(age * 1.4 + self.sway[i])) * s
        py = y - self.rise * self.v[i] * age ** .9 * (.6 + .4 * power) * s
        for c in range(3):
            heap(a, [(_turn(LUMP[self.shape[j]], self.rot[j] + self.spin[j] * age[m]), px[m], py[m], rad[m] * s, rad[m] * s) for m, j in enumerate(i) if k[m] % 3 == c], self.pal[c])


class Fire:
    """Tongues that keep rising out of the same place: red behind, orange, yellow low in the middle."""

    def __init__(self, seed, p, wide, t0, tall=8., look='day', grow=None, near=0.):
        r = np.random.default_rng([3, seed])
        self.p, self.t0, self.tall, self.pal, self.grow, self.near = np.asarray(p, float), t0, tall, PAL[look]['fire'], grow, near
        n = int(np.clip(wide / tall * 7, 5, 40))
        self.rows = []
        for c, (hi, lo) in enumerate(((1., 1.), (.72, .74), (.42, .5))):
            x = (np.linspace(-.5, .5, n) + r.uniform(-.5, .5, n) / n) * wide * (1 - .1 * c)
            self.rows.append((x, (1 - 1.1 * np.abs(x / wide) ** 1.5) * tall * hi * r.uniform(.7, 1.2, n), tall * .24 * lo * r.uniform(.7, 1.25, n), r.uniform(.34, .62, n), r.uniform(0, 1, n), r.integers(0, 99, n)))

    def items(self, view, t):
        return [(view.far(self.p[2]) - self.near, lambda a: self.paint(a, view, t))] if t > self.t0 else []

    def paint(self, a, view, t):
        g = min(1., (t - self.t0) / .3) * (1. if self.grow is None else self.grow(t))
        if g <= .02:
            return
        X, Y, s = view.at(self.p)
        for c, (x, tall, wide, beat, ph, sh) in enumerate(self.rows):
            got = []
            for i in range(len(x)):
                for half in (0., .5):                                # two in turn on each foot: one is always up
                    q, turn = np.modf((t / beat[i] + ph[i] + half))[::1]
                    k = int(sh[i] + turn * 5 + half * 6)
                    h = tall[i] * g * (.35 + .8 * q)
                    got.append((TONGUE[k % len(TONGUE)], X + x[i] * s, Y - tall[i] * g * .55 * q ** 1.5 * s, wide[i] * min(1, g + .3) * (1 - q ** 2.2) * s, h * (1 - q ** 5) * s))
            heap(a, got, self.pal[c])


class Dust:
    """Rolls out from where something heavy came down, low along the ground, fast at first, then hangs and thins."""

    def __init__(self, seed, p, t0, reach=40., size=8., n=None, life=5., look='day', near=0., tall=1.):
        r = np.random.default_rng([4, seed])
        n = n or int(np.clip(reach * .9, 14, 60))
        self.p, self.t0, self.life, self.pal, self.near = np.asarray(p, float), t0, life, PAL[look]['dust'], near
        far = r.uniform(0, 1, n) ** .8
        self.x, self.r = np.where(np.arange(n) % 2, 1, -1) * far * reach, size * r.uniform(.55, 1.15, n) * (1.15 - .5 * far)
        self.y = r.uniform(.1, 1.5, n) * size * (1 - far) * 1.6 * tall
        self.fast, self.l = r.uniform(1.1, 2.2, n), life * r.uniform(.6, 1., n)
        self.shape, self.rot = r.integers(0, len(LUMP), n), r.uniform(0, 6.3, n)

    def items(self, view, t):
        return [(view.far(self.p[2]) - self.near, lambda a: self.paint(a, view, t))] if self.t0 < t < self.t0 + self.life else []

    def paint(self, a, view, t):
        age = t - self.t0
        go = 1 - np.exp(-age * self.fast)
        rad = self.r * (.25 + .75 * go) * np.clip((self.l - age) / (self.l * .5), 0, 1) ** .7 * min(1, age / .12)
        X, Y, s = view.at(self.p)
        for c in range(3):
            heap(a, [(_turn(LUMP[self.shape[i]], self.rot[i] + np.sign(self.x[i]) * go[i] * 1.2), X + self.x[i] * go[i] * s, Y - (self.y[i] * go[i] + rad[i] * .45) * s, rad[i] * s, rad[i] * .86 * s) for i in range(c, len(rad), 3) if rad[i] > 0], self.pal[c])


class Debris:
    """Chunks thrown from p, up to `throw` metres a second; ground: how high the ground is where they land (None: they fall out of the picture). quick: how much faster than life."""

    def __init__(self, seed, p, t0, n=14, size=1.2, throw=22., ground=0., look='day', quick=1., colours=None, near=0., stay=True, back=1.):
        r = np.random.default_rng([5, seed])
        self.p, self.t0, self.ground, self.quick, self.near, self.stay = np.asarray(p, float), t0, ground, quick, near, stay
        cols = colours or PAL[look]['chunk']
        th = r.uniform(.1, np.pi - .1, n)
        v = throw * r.uniform(.25, 1., n)
        self.v = np.stack([np.cos(th) * v * back, np.sin(th) * v], 1)
        self.r, self.spin, self.rot = size * r.uniform(.4, 1.25, n), r.uniform(-7, 7, n), r.uniform(0, 6.3, n)
        self.shape, self.col = r.integers(0, len(CHUNK), n), [cols[i] for i in r.integers(0, len(cols), n)]
        self.o = r.uniform(-1, 1, (n, 2)) * size * (3.5, 2.)                    # they do not all start from one knot
        h = max(0., self.p[1] - (ground or 0.))
        self.down = np.full(n, 1e9) if ground is None else (self.v[:, 1] + np.sqrt(self.v[:, 1] ** 2 + 2 * G * h)) / G

    def items(self, view, t):
        return [(view.far(self.p[2]) - self.near, lambda a: self.paint(a, view, t))] if t > self.t0 else []

    def paint(self, a, view, t):
        age = (t - self.t0) * self.quick
        q = np.minimum(age, self.down)
        X, Y, s = view.at(self.p)
        x, y = X + (self.o[:, 0] + self.v[:, 0] * q) * s, Y - (np.where(age < self.down, self.o[:, 1] * np.clip(1 - q / np.minimum(self.down, 9), 0, 1), 0) + self.v[:, 1] * q - G / 2 * q * q) * s
        for i in range(len(q)):
            if self.r[i] * s < 1. or not -50 < x[i] < a.shape[1] + 50 or not -50 < y[i] < a.shape[0] + 50 or (not self.stay and age > self.down[i]):
                continue
            poly(a, _turn(CHUNK[self.shape[i]], self.rot[i] + self.spin[i] * q[i]) * self.r[i] * s + (x[i], y[i]), self.col[i], LINE if self.r[i] * s > 5 else LINE * .6)


class Shine:
    def __init__(self, seed, p, wide, t0, long=30., n=26, look='night', grow=None, near=0.):
        r = np.random.default_rng([6, seed])
        self.p, self.t0, self.grow, self.near, self.pal = np.asarray(p, float), t0, grow, near, PAL[look]['fire']
        q = np.sort(r.uniform(0, 1, n))
        self.y, self.x, self.w = q * long, r.normal(0, .3, n) * wide * (1 - .3 * q), wide * r.uniform(.12, .4, n) * (1 - .5 * q)
        self.q, self.ph, self.beat, self.c = q, r.uniform(0, 6.3, n), r.uniform(5, 10, n), r.integers(0, 3, n)

    def items(self, view, t):
        return [(view.far(self.p[2]) - self.near, lambda a: self.paint(a, view, t))] if t > self.t0 else []

    def paint(self, a, view, t):
        g = min(1., (t - self.t0) / .2) * (1. if self.grow is None else self.grow(t))
        X, Y, s = view.at(self.p)
        for i in range(len(self.y)):
            w = self.w[i] * (.55 + .45 * np.sin(self.ph[i] + self.beat[i] * t)) * min(g, 1.2)
            if self.q[i] > g or w * s < 3:
                continue
            x, y, tall = X + (self.x[i] + .8 * np.sin(self.ph[i] * 2 + 3 * t)) * s, Y + self.y[i] * s, (.22 + .3 * self.q[i]) * s
            u = np.array([[-1, 0], [-.4, -.8], [.3, -1], [1, .1], [.5, .8], [-.3, 1]])
            poly(a, u * (w * s, tall) + (x, y), self.pal[self.c[i]], 0)


if __name__ == '__main__':
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import practice
    V = View((0, 10, 0), 3000, 700)
    P = lambda x, y: (x, y, 200.)                                    # noqa: E731
    things = [Burst(1, P(-20, 40), 0., 10), Burst(2, P(15, 40), 0., 6, 'splash'), Smoke(3, P(-20, -10), 8, 0.), Fire(4, P(-20, -10), 12, 0., 8), Dust(5, P(10, -10), 0., 25, 5), Debris(6, P(15, 0), 0., ground=-10)]
    practice.strip(sys.argv[1], lambda im, t: scene(im, V, t, things), (.02, .12, .3, .6, 1.2, 2.5), tall=800)
