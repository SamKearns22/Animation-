#!/usr/bin/env python3
"""MAP  Havana's naval yard at night, seen across black water, and its end (First Strike shot 4, 28 Dec 2026). From references/first-strike/sam-5 and havana/. Flat paper cut-outs, each standing at its
own distance in metres (story/first_strike-places.txt, `# place: havana`: that block is the ONE list of what stands where); one flat colour a shape, one line; light is one hard-edged shape.

  havana sky      the dark sky, torn flat clouds; their undersides take the fire's colour           havana hill    the dark hill with its palms; the palms burn
  havana hut      a small white gabled shed, worn lettering (words, lamp 1)                         havana fence   the yard's gate and fence, a lamp on a pole over the bus
  havana crane    the tall yellow jib crane on its green base; hit, the jib drops                   havana bus     the school bus, parked, EMPTY. No child, no figure and no face, before, during or after (Sam's Y)
  havana works    the blue-sided shed, doors open on the "drone factory": drones on trestle benches  havana ship    a tired grey patrol ship (number 21; far 1: only its upper works show)
  havana launch   a rusty little boat tied to the quay                                              havana quay    the long pale quay wall
  havana water    the black-green water: slow ripples, broken reflections of every lamp and every fire

THE END OF IT. Every thing is whole, then hit, burning, gone, by the film's own clock:
  HITS = {name: (hit, burning, gone)} ... seconds. Empty: asleep for ever. begin(t0, long=1.) fills it with the order chosen here, from the first missile at t0; long stretches it. Or set any name yourself.
  state(name, t) -> (0 whole | 1 hit | 2 burning | 3 gone, seconds since)       heat(t) -> 0 to 1, how much of the yard is alight
  targets() -> [dict(name, x, d, z, wide, high, hit)] ... where each thing is, metres, and when its first missile must land (for swarm.py)       page(x, d, z) -> its dot on the 1080 x 1920 page
  fires(t) -> [dict(x, d, z, wide, since, size)] ... what is alight at t, and where (for blast.py)
  marks: on(t) is a number that changes with every drawing: an extra() must hand it on, or the film may think two pictures are one
Map: the clock 45 | the cut-out 110 | sky, hill 220 | huts, fence, bus 290 | crane 400 | the works 450 | ships 520 | quay, water 610 | the pictures 690
"""
import math
import os
import random
import sys

import cv2
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.modules.setdefault('places_havana', sys.modules[__name__])      # run by itself it is still the one copy the kit uses
import houseline               # noqa: E402
import rustic                  # noqa: E402
from drone import _hull, bench, cut, draw as drone_draw, fill, stroke, tone      # noqa: E402
from ink import INK                                                              # noqa: E402
from places_parts import kind                                                    # noqa: E402  (first: it loads the rest)
from places_furniture import piece                                               # noqa: E402

SKY, CLOUD, CLOUD2, HILL, WATER = (40, 58, 60), (50, 69, 70), (33, 49, 53), (24, 36, 36), (24, 42, 41)
WARM, FIRE, FIRE2, EMBER = (244, 208, 134), (232, 126, 44), (250, 190, 74), (150, 58, 32)
SOOT = (30, 27, 27)

# ------------------------------------------------------------------------------------------------ the clock
HITS = {}
ORDER = {   # seconds after the first missile: hit, burning, gone. The great threat goes first, the last thing left is the quay
    'works': (0., 1.5, 4.4), 'crane': (1.3, 3.0, 5.0), 'launch': (1.7, 2.3, 3.2), 'hut b': (2.0, 2.8, 4.1), 'ship 21': (2.3, 3.4, 6.0), 'fence': (2.6, 3.2, 4.6), 'bus': (2.7, 3.3, 5.3),
    'hut a': (3.0, 3.8, 5.2), 'ship 14': (3.3, 4.2, 6.5), 'hill': (3.7, 4.6, 7.0), 'quay': (3.5, 5.2, 7.2)}


def begin(t0, long=1.):
    HITS.clear()
    HITS.update({k: tuple(t0 + long * q for q in v) for k, v in ORDER.items()})


def state(name, t):
    h = HITS.get(name)
    if not h or t < h[0]:
        return 0, 0.
    n = sum(t >= q for q in h)
    return n, t - h[n - 1]


def heat(t):
    """How much is alight: it grows with every thing hit and stays."""
    return min(1., sum((0, .2, .7, .95)[state(k, t)[0]] for k in ORDER) / (len(ORDER) * .92))


def on(t):
    return round(t * 24)


_KEPT = {}


def _pieces():
    import places as PL
    at = os.path.getmtime(PL.places_file('first_strike'))
    if _KEPT.get('at') != at:                    # read again only when the places file has changed
        with open(PL.places_file('first_strike'), encoding='utf-8') as f:
            _KEPT.update(at=at, ps=PL.pieces(PL.parse(f.read()), 'yard'))
    return _KEPT['ps']


def targets():
    out = []
    for p in _pieces():
        n = p.it['name']
        if n in ORDER and p.kind.get('size'):
            w, _, h = p.real
            z = p.mid[2]
            out.append(dict(name=n, x=p.mid[0], d=p.mid[1], z=z, wide=w, high=h, hit=(HITS.get(n) or (None,))[0]))
    return out


def page(x, d, z):
    p = _pieces()[0]
    return p.L.p(*p.cam_xd(x, d), z)


def fires(t):
    out = []
    for g in targets():
        n, s = state(g['name'], t)
        if n:
            h = HITS[g['name']]
            tall = g['high'] * (.8, .45, .14)[n - 1]
            out.append(dict(x=g['x'], d=g['d'], z=g['z'] + tall * .6, wide=g['wide'] * (.4, .8, 1.)[n - 1], since=t - h[0], size=(.45, 1., .8)[n - 1], name=g['name']))
    return out


# ------------------------------------------------------------------------------------------------ the cut-out
class Cut:
    """One thing as a flat sheet standing at its distance: u across from the middle of its foot, z up from its foot, metres. Painted on a copy of its piece of the picture, then burnt or torn if it has been hit."""

    def __init__(self, img, cam, a, name=None, t=0., margin=3., turn=0., sink=0., box=None):
        cam = getattr(cam, 'cam', cam)                          # the kit hands a piece its own frame: here everything is placed on the page itself
        self.img, self.cam, self.a, self.pc = img, cam, a, a['piece']
        pc = self.pc
        self.x, self.d, self.z = pc.mid if hasattr(pc, 'mid') else (0., pc.d0, 0.)
        self.n, self.since = state(name, t) if name else (0, 0.)
        self.r = random.Random(int(a.get('seed') or 0) * 31 + 7)
        self.ss = img.size[0] / 1080.
        c, s = math.cos(math.radians(turn)), math.sin(math.radians(turn))
        self.t2 = (c, s, sink)
        self.k = pc.L.ppm(pc.cam_d(self.x, self.d)) * cam.z * self.ss
        self.pen = max(1.3, 1.9 * self.ss * cam.z ** .5)
        w, h = (pc.real[0], pc.real[2]) if hasattr(pc, 'real') else (0, 0)
        if box is None:
            q = np.array([self.at0(u, z) for u in (-w / 2 - margin, w / 2 + margin) for z in (-margin, h + margin)])
            box = (*q.min(0), *q.max(0))
        W, H = img.size
        self.x0, self.y0, self.x1, self.y1 = max(0, int(box[0])), max(0, int(box[1])), min(W, int(box[2]) + 1), min(H, int(box[3]) + 1)
        self.off = self.x1 <= self.x0 or self.y1 <= self.y0
        if not self.off:
            self.arr = np.array(img.crop((self.x0, self.y0, self.x1, self.y1)).convert('RGB'))
            self.was = self.arr.copy()

    def at0(self, u, z):
        c, s, sink = self.t2
        u, z = u * c + z * s, z * c - u * s - sink
        pc = self.pc
        return self.cam.P(*pc.L.p(*pc.cam_xd(self.x + u, self.d), self.z + z))

    def at(self, pts):
        return np.array([self.at0(*q) for q in pts], float) - (self.x0, self.y0)

    def poly(self, pts, col, line=INK, lw=1., rough=True):
        q = self.at(pts)
        if rough:
            q = cut(q, self.r, .9 * self.ss)
        if col is not None:
            fill(self.arr, q, col)
        if line:
            stroke(self.arr, q, houseline.line(self.pen * lw / self.ss, self.pen / self.ss, self.ss), self.r, line)

    def rect(self, u0, u1, z0, z1, col, line=INK, lw=1.):
        self.poly([(u0, z0), (u1, z0), (u1, z1), (u0, z1)], col, line, lw)

    def line(self, pts, lw=.6, col=INK):
        stroke(self.arr, self.at(pts), max(1.1, houseline.line(self.pen * lw / self.ss, self.pen / self.ss, self.ss, True)), self.r, col, shut=False)

    def bar(self, a, b, w, col, lw=.8, w2=None):
        """A straight beam from a to b, w metres thick."""
        (ax, az), (bx, bz) = a, b
        n = math.hypot(bx - ax, bz - az) or 1.
        nx, nz, w2 = -(bz - az) / n / 2, (bx - ax) / n / 2, w if w2 is None else w2
        self.poly([(ax + nx * w, az + nz * w), (bx + nx * w2, bz + nz * w2), (bx - nx * w2, bz - nz * w2), (ax - nx * w, az - nz * w)], col, INK if lw else None, lw)

    def disc(self, u, z, r, col, lw=1., n=16):
        self.poly([(u + r * math.cos(2 * math.pi * i / n), z + r * math.sin(2 * math.pi * i / n)) for i in range(n)], col, INK if lw else None, lw, rough=False)

    def words(self, text, u0, u1, z0, z1, col, font='LiberationSans-Bold.ttf', worn=.35):
        """Lettering drawn once, large, then laid on; worn: this much of it flaked off."""
        m = _letters(text, font, worn)
        q = self.at([(u0, z1), (u1, z1), (u1, z0), (u0, z0)]).astype(np.float32)
        h, w = m.shape
        small = float(np.linalg.norm(q[1] - q[0])) / w
        if small < .5:
            m = cv2.resize(m, None, fx=2 * small, fy=2 * small, interpolation=cv2.INTER_AREA)
            h, w = m.shape
        M = cv2.getPerspectiveTransform(np.float32([(0, 0), (w, 0), (w, h), (0, h)]), q)
        f = cv2.warpPerspective(m, M, self.arr.shape[1::-1], flags=cv2.INTER_AREA)[..., None] / 255.
        self.arr[:] = (self.arr * (1 - f) + np.array(col) * f).astype(np.uint8)

    def light(self, pts, gain=1.35, add=(34, 27, 8), only=None):
        """A pool of light: one hard-edged flat shape in which everything is brighter and warmer."""
        m = np.zeros(self.arr.shape[:2], np.uint8)
        fill(m, self.at(pts), 255)
        m = (m > 127) if only is None else (m > 127) & only
        self.arr[m] = np.clip(self.arr[m] * gain + np.array(add), 0, 255).astype(np.uint8)

    def drawn(self):
        return (self.arr != self.was).any(2)

    # -------------------------------------------------------------------------------- burnt and torn
    def ruin(self, high, wide, frac=(.86, .50, .17), step=.8, low=0., glow=True):
        """What is left standing: hit, a bite out of it and scorched; burning, half of it, black; gone, a stump. The torn edge is cut in jags and has its own line."""
        if not self.n:
            return
        n = self.n - 1
        q = random.Random(int(self.a.get('seed') or 0) * 97 + 13)
        us, tall, h_ = [-wide / 2 - 2], [high * frac[n]], frac[n]
        while us[-1] < wide / 2 + 2:                                                               # stretches of wall still standing, sudden drops, single spikes: never an even row of teeth
            us.append(us[-1] + step * q.choice((.25, .5, 1., 1.8, 2.6)))
            h_ += q.choice((0., .02, -.04, .30, -.34)) * frac[n] + (frac[n] - h_) * .45
            tall.append(high * max(.05, h_))
        if n == 0:                                                                                 # one great bite where it was struck
            c = q.uniform(-.22, .22) * wide
            tall = [high * 1.3 if abs(u - c) > wide * .17 else high * (.42 + .3 * q.random()) for u in us]
        cutline = [(u + q.uniform(-.25, .25) * step, max(low, h)) for u, h in zip(us, tall)]
        mask = self.drawn()
        keep = np.zeros(mask.shape, np.uint8)
        fill(keep, self.at(cutline + [(us[-1], -40), (us[0], -40)]), 255)
        keep = keep > 127
        soot = (.62, .34, .22)[n]
        burnt = self.arr * soot + np.array(SOOT) * (1 - soot) * (.55, .85, 1.)[n]
        self.arr[mask] = burnt[mask].astype(np.uint8)
        edge = self.arr.copy()
        if glow and n:
            stroke(edge, self.at([(u, h - .12) for u, h in cutline]), self.pen * 2.6, q, (EMBER, FIRE, EMBER)[n], shut=False)      # the torn edge still burns
        stroke(edge, self.at(cutline), self.pen, q, INK, shut=False)
        near = mask & keep
        self.arr[near] = edge[near]
        self.arr[mask & ~keep] = self.was[mask & ~keep]
        if n:                                                                                      # its rubble at its foot
            for i in range(3 if n == 1 else 6):
                u, w = q.uniform(-.46, .46) * wide, q.uniform(.07, .16) * wide
                h = min(1.7, high * .3) * q.uniform(.5, 1.)
                self.poly([(u - w, 0), (u - w * .7, h * .5), (u - w * .2, h * q.uniform(.7, 1.)), (u + w * .3, h * .7), (u + w * .5, h), (u + w, 0)], tone((70, 60, 54), .55 + .3 * q.random()), INK, .7)

    def done(self):
        if self.off:
            return
        from PIL import Image
        p = Image.fromarray(self.arr)
        if self.img.mode == 'RGBA':
            p.putalpha(255)
        self.img.paste(p, (self.x0, self.y0))


_LET = {}


def _letters(text, font, worn):
    key = (text, font, worn)
    if key not in _LET:
        from PIL import Image, ImageDraw, ImageFont
        f = ImageFont.truetype(os.path.join(HERE, 'fonts', font), 120)
        x0, y0, x1, y1 = f.getbbox(text)
        im = Image.new('L', (x1 - x0 + 8, y1 - y0 + 8))
        ImageDraw.Draw(im).text((4 - x0, 4 - y0), text, font=f, fill=255)
        m = np.array(im)
        if worn:
            r = np.random.default_rng(len(text) * 7 + 1)
            n = cv2.resize(r.random((max(2, m.shape[0] // 14), max(2, m.shape[1] // 14))).astype(np.float32), m.shape[1::-1], interpolation=cv2.INTER_CUBIC)
            m[n < worn] = 0
        _LET[key] = m
    return _LET[key]


def _cut(img, cam, a, name=None, t=0., **k):
    c = Cut(img, cam, a, name, t, **k)
    return None if c.off else c


def warm(c, f, to=FIRE):
    return tuple(int(p + (q - p) * f) for p, q in zip(c, to))


def lump(r, w, h, n=16, jag=.22):
    """A torn flat cloud: wide, low, lumpy."""
    return [(w * math.cos(2 * math.pi * i / n) * (1 + r.uniform(-jag, jag)), h * math.sin(2 * math.pi * i / n) * (1 + r.uniform(-jag, jag))) for i in range(n)]


# (still=False on every kind: places._still cannot see that a kind reads `t` on Python 3.13, and keeps the first picture for ever)
# ------------------------------------------------------------------------------------------------ sky and hill
@kind('havana sky', params={'colour': 'c'}, defaults={'colour': SKY}, plan=True, band=True, still=False)
def h_sky(p, img, cam, a, t):
    s = img.size[0] / 1080.
    c = Cut(img, cam, a, box=(0, 0, *img.size))
    c.arr[:] = a['colour']
    hot = round(heat(t) * 6) / 6                                                                   # in steps: flat colours, never a fade
    r = random.Random(int(a.get('seed') or 0) + 4)

    def cloud(x, y, w, h, col):
        q = np.array([(x + u + t * 1.6, y + v) for u, v in lump(r, w, h)])
        q = np.array([c.cam.P(*e) for e in q])
        fill(c.arr, cut(q, r, 5 * s), col)
    for x, y, w, h, k in ((250, 180, 520, 70, 1), (860, 330, 430, 58, 0), (330, 520, 380, 46, 0), (800, 640, 520, 60, 1), (120, 760, 420, 48, 0), (700, 850, 640, 62, 1)):
        low = max(0., (y - 250) / 700)
        cloud(x, y, w, h, warm(CLOUD if k else CLOUD2, hot * .42 * low, (176, 74, 40)))
        if hot > .3 and y > 450:
            cloud(x + 30, y + h * .62, w * .72, h * .34, warm(CLOUD, hot * .75 * low, (206, 92, 42)))      # its underside, lit from below
    if hot:                                                                                        # the glare over the yard: one torn flat shape
        cloud(520, 1020, 330 + 420 * hot, 60 + 190 * hot, warm(SKY, .22 + .30 * hot, (190, 78, 40)))
        cloud(520, 1050, 200 + 380 * hot, 30 + 110 * hot, warm(SKY, .34 + .38 * hot, (214, 98, 42)))
    c.done()


@piece('havana hill', (46, 30, 13), {'palms': 'n'}, {'palms': 7}, still=False)
def h_hill(p, img, cam, a, t):
    c = _cut(img, cam, a, 'hill', t, margin=9.)
    if not c:
        return
    r, w, h = c.r, c.pc.real[0], c.pc.real[2]
    top = lambda u: h * (.30 + .70 * math.exp(-((u + w * .16) / (w * .26)) ** 2)) * min(1., max(.0, (w / 2 - u) / (w * .12)) + .12) + .5 * math.sin(u * 1.3)       # noqa: E731
    us = np.linspace(-w / 2, w / 2, 40)
    col = warm(HILL, .28 * round(heat(t) * 4) / 4, (120, 52, 34))
    c.poly([(u, top(u) + r.uniform(-.3, .5)) for u in us] + [(w / 2, -4), (-w / 2, -4)], col, INK, .8)
    for i in range(int(a['palms'])):
        u = -w * .42 + i * w * .82 / max(1, a['palms'] - 1) + r.uniform(-1.4, 1.4)
        z, tall, lean = top(u) - .5, r.uniform(5., 7.6), r.uniform(-1.2, 1.4)
        if c.n >= 2:                                                                               # burnt to poles
            tall *= .62 if c.n == 2 else .3
        dark = tone(col, .80)
        c.poly([(u - .22, z), (u + .22, z), (u + lean + .13, z + tall), (u + lean - .13, z + tall)], dark, INK, .6)
        if c.n < 2:
            for k in range(9):
                g = math.radians(-28 + k * 29.5 + r.uniform(-8, 8))
                l_ = r.uniform(2.1, 3.0)
                e = (u + lean + l_ * math.cos(g), z + tall + l_ * .62 * math.sin(g) - .8)
                m = (u + lean + l_ * .55 * math.cos(g), z + tall + l_ * .50 * math.sin(g) + .55)
                c.poly([(u + lean, z + tall), (m[0], m[1] + .2), e, (m[0], m[1] - .38)], dark, INK, .45, rough=False)
    c.done()


# ------------------------------------------------------------------------------------------------ the shore: huts, the gate, the bus
@piece('havana hut', (5.4, 6, 5.0), {'words': 's', 'lamp': 'n', 'name': 's'}, {'words': '', 'lamp': 0., 'name': 'hut a'}, still=False)
def h_hut(p, img, cam, a, t):
    """A small white shed, gable to the water: worn plaster, a rusty tin roof, a double door, one window."""
    c = _cut(img, cam, a, a['name'], t)
    if not c:
        return
    w, _, h = c.pc.real
    e, b = h * .60, w / 2
    lit = a['lamp'] and c.n == 0
    white, r = (142, 150, 142), c.r
    c.poly([(b, 0), (b + 1.9, .15), (b + 1.9, e - .1), (b, e)], tone(white, .66))                                            # its side, going back
    c.poly([(b + .25, e - .15), (b + 2.2, e - .2), (b + 1.9, h - .3), (0, h + .22), (.1, h)], (92, 68, 58))                    # the roof that way
    c.poly([(-b, 0), (b, 0), (b, e), (0, h), (-b, e)], white)
    for _ in range(4):                                                                                                       # plaster gone
        u, z = r.uniform(-b * .85, b * .7), r.uniform(.4, e * .9)
        c.poly([(u + x * .55, z + y * .4) for x, y in lump(r, 1, 1, 7, .4)], tone(white, .80), None)
    c.poly([(-b - .32, e - .28), (0, h + .10), (b + .32, e - .28), (b + .32, e + .05), (0, h + .46), (-b - .32, e + .05)], (112, 80, 66))
    c.rect(-.95, .95, 0, 2.15, (74, 92, 88))
    c.line([(0, .05), (0, 2.1)])
    c.rect(b * .56, b * .86, 1.15, 1.95, (40, 48, 50), INK, .8)
    if a['words']:
        c.words(a['words'], -b * .80, b * .80, e - .72, e - .02, (58, 74, 92), worn=.24)
    if lit:
        c.light([(-.2, h - .75), (.2, h - .75), (b * .82, 0), (-b * .82, 0)])
        c.disc(0, h - .85, .20, WARM, .7, 9)
    c.ruin(h, w + 2.2)
    c.done()


@piece('havana fence', (11.5, .3, 6.2), {'name': 's'}, {'name': 'fence'}, still=False)
def h_fence(p, img, cam, a, t):
    """The yard's gate: two white posts, one leaf of a wire gate swung open, a length of fence, a no-entry board; and the lamp on its pole that shines on the bus."""
    c = _cut(img, cam, a, 'fence', t)
    if not c:
        return
    w, _, h = c.pc.real
    steel = (108, 116, 112)
    for u in np.arange(-w / 2 + 1.4, w / 2, 1.9):
        c.bar((u, 0), (u, 2.5), .10, steel, .5)
    for k in np.arange(-w / 2 + .6, w / 2 - .5, .62):                                             # the wire, crossed
        c.line([(k, .1), (min(w / 2, k + 1.3), 2.35)], .28, tone(steel, .72))
        c.line([(k + 1.1, .1), (max(-w / 2, k - .2), 2.35)], .28, tone(steel, .72))
    c.bar((-w / 2, 2.42), (w / 2, 2.42), .09, steel, .5)
    for u in (-w / 2, -w / 2 + 1.35):
        c.rect(u - .24, u + .24, 0, 3.0, (150, 152, 140))
        c.rect(u - .32, u + .32, 3.0, 3.2, (120, 124, 114), INK, .7)
    c.bar((1.0, 0), (1.0, h - .2), .17, (92, 98, 96), .8)
    c.bar((1.0, h - .25), (-.6, h), .13, (92, 98, 96), .7)
    c.poly([(-1.1, h - .22), (-.2, h - .12), (-.3, h + .16), (-1.0, h + .10)], (84, 92, 92), INK, .8)
    if c.n == 0:
        c.poly([(-1.02, h - .20), (-.28, h - .12), (-.4, h - .36), (-.95, h - .40)], WARM, INK, .5)
    c.ruin(h, w, (.8, .42, .14), step=.6, glow=False)
    c.done()


@piece('havana bus', (8.2, 2.4, 3.1), {'name': 's', 'pool': 'n'}, {'name': 'bus', 'pool': 1.}, still=False)
def h_bus(p, img, cam, a, t):
    """A Havana school bus side on, facing left: yellow, eight windows with their top lights, a black band lettered TRANSPORTE ESCOLAR, black stripes low down. EMPTY: plain dark glass, not even seats, so that nothing in a window can be taken for a head."""
    c = _cut(img, cam, a, 'bus', t)
    if not c:
        return
    yellow, black, glass = (226, 168, 44), (44, 42, 42), (54, 66, 70)
    b = 4.1
    c.poly([(-b + .3, .3), (b - .3, .3), (b - .5, .02), (-b + .5, .02)], (22, 24, 25), None)                                  # the dark under it
    c.poly([(-b, .42), (-b + .02, 1.5), (-b + .20, 2.80), (-b + .42, 3.02), (b - .25, 3.05), (b - .04, 2.86), (b, .42)], yellow)
    c.poly([(-b + .42, 3.02), (b - .25, 3.05), (b - .3, 3.13), (-b + .7, 3.11)], tone(yellow, .80), INK, .6)                    # the roof's edge
    c.poly([(-b + .05, 1.62), (-b + .20, 2.74), (-b + .34, 2.74), (-b + .22, 1.62)], glass, INK, .7)                           # the windscreen, seen from its edge
    for i in range(8):
        u = -b + .50 + i * .94
        w = .78 if i != 1 else .52
        c.rect(u, u + w, 1.66, 2.36, glass, INK, .7)
        c.rect(u, u + w, 2.44, 2.72, tone(glass, 1.18), INK, .55)
    c.poly([(-b + .03, 1.10), (b - .01, 1.10), (b - .01, 1.55), (-b + .05, 1.55)], black, None)
    c.words('TRANSPORTE ESCOLAR', -2.35, 2.75, 1.17, 1.48, (236, 230, 208), worn=0.)
    c.rect(-b + .02, b - .02, .72, .80, black, None)
    c.rect(-b + .02, b - .02, .58, .64, black, None)
    c.rect(-b - .10, -b + .30, .36, .60, (92, 92, 90), INK, .7)                                                               # bumper, lamp, mirror
    c.disc(-b + .16, .92, .13, (214, 210, 190), .6, 9)
    c.bar((-b + .22, 2.6), (-b - .22, 2.3), .06, black, .4)
    c.rect(-b - .32, -b - .12, 1.92, 2.34, black, INK, .5)
    c.line([(-b + 1.36, .5), (-b + 1.36, 1.6)], .5)                                                                          # its folding door
    c.line([(-b + 1.95, .5), (-b + 1.95, 1.6)], .5)
    for u in (-b + 1.50 + 1.05, b - 2.0):
        c.poly([(u + .62 * math.cos(g), .46 + .62 * math.sin(g)) for g in np.linspace(0, math.pi, 9)], (30, 30, 31), INK, .6, rough=False)
        c.disc(u, .48, .48, (38, 38, 40))
        c.disc(u, .48, .21, (150, 134, 96), .7, 10)
    if state('fence', t)[0] == 0 and a['pool'] and c.n == 0:                                                                  # the lamp over it
        c.light([(-1.5, 3.4), (1.6, 3.4), (3.6, -.3), (-4.6, -.3)], 1.16, (26, 20, 4), c.drawn())
    c.ruin(3.1, 8.2, (.9, .66, .30), step=.55)
    c.done()


# ------------------------------------------------------------------------------------------------ the crane
@piece('havana crane', (5, 5, 30), {'name': 's', 'lean': 'n'}, {'name': 'crane', 'lean': 28.}, still=False)
def h_crane(p, img, cam, a, t):
    """A tall yellow jib crane on a green travelling base: four legs, a turning cab, a long lattice jib leaning up to the left, a folded fly at its top, one hook hanging. Struck, the jib falls by its own weight."""
    hit = HITS.get('crane')
    s = max(0., t - hit[0] - .12) if hit else 0.
    g = min(1., (s / 1.9) ** 2.3)                                                                   # slow, then all at once
    c = _cut(img, cam, a, 'crane', t, margin=20.)
    if not c:
        return
    gone, green, yellow = c.n, (62, 104, 78), (204, 164, 50)
    k = (1., .72, .42, .26)[c.n]
    green, yellow, dk_ = tone(green, k), tone(yellow, k), tone((58, 62, 60), max(.6, k))
    if gone < 3:
        for s_ in (-1, 1):
            c.bar((s_ * 2.3, .5), (s_ * 1.2, 5.2), .50, green)
            c.disc(s_ * 2.3, .35, .36, dk_, .8, 9)
        c.bar((-2.3, 1.7), (2.3, 1.7), .34, green, .8)
        c.line([(-1.9, 2.0), (1.4, 4.9)], .8, INK)
        c.rect(-1.9, 1.9, 5.2, 6.5, green)
        c.rect(-1.0, 1.0, 6.5, 7.3, dk_)
        c.poly([(-2.1, 7.3), (2.9, 7.3), (2.9, 9.7), (.6, 10.3), (-2.1, 9.6)], yellow)                 # the machinery house
        c.rect(-1.8, -.6, 8.1, 9.2, (70, 84, 84) if gone else (206, 196, 140), INK, .8)
        c.rect(1.0, 2.4, 8.0, 8.9, tone(yellow, .78), INK, .6)
        c.bar((2.9, 8.0), (4.1, 7.6), 1.5, dk_, .9)                                                    # its counterweight
    else:
        for u, z in ((-2.3, 2.6), (-1.0, 1.2), (1.4, 1.9), (2.3, 3.1)):
            c.bar((u, 0), (u * .86, z), .5, green)
        c.bar((-2.6, .5), (2.9, 1.1), .5, green)
    ang = math.radians(a['lean'] + g * (100 - a['lean']))                                              # from upright, to the left
    foot = (-.6, 9.4 if gone < 3 else 1.2)
    L = 20.5 * (1. if gone < 2 else .8 if gone == 2 else .5)
    R = lambda l_, o=0.: (foot[0] - math.sin(ang) * l_ + math.cos(ang) * o, foot[1] + math.cos(ang) * l_ + math.sin(ang) * o)      # noqa: E731
    wide = lambda l_: .85 * (1 - .55 * l_ / 20.5)                                                        # noqa: E731
    c.poly([R(0, .85), R(L, wide(L)), R(L, -wide(L)), R(0, -.85)], yellow)
    n = int(L / 1.9)
    for i in range(n):                                                                                  # the lattice: see-through pieces cut out of it
        l0, l1 = L * i / n + .18, L * (i + 1) / n - .18
        a0, a1 = (-1, 1) if i % 2 else (1, -1)
        c.poly([R(l0, a0 * wide(l0) * .62), R(l1, a0 * wide(l1) * .62), R(l1, a1 * wide(l1) * .55)], tone(SKY, .82) if not gone else (52, 36, 34), INK, .4, rough=False)
    if gone < 2:
        T = R(L)
        c.bar(T, (T[0] - 2.6 * math.cos(ang * .6), T[1] - .9 - 2.2 * g), .55, yellow, .9, .35)
        c.bar((1.6, 10.0), R(L * .62, .6), .12, dk_, .4)
        if not g:
            e = (T[0] - 2.4, T[1] - 1.0)
            sway = .16 * math.sin(t * .9)
            c.line([e, (e[0] + sway, e[1] - 7.4)], .45, (30, 32, 32))
            c.poly([(e[0] + sway - .3, e[1] - 7.4), (e[0] + sway + .3, e[1] - 7.4), (e[0] + sway + .2, e[1] - 8.3), (e[0] + sway - .2, e[1] - 8.3)], dk_, INK, .7)
    c.done()


# ------------------------------------------------------------------------------------------------ the drone factory
@piece('havana works', (14.4, 9, 8.6), {'name': 's'}, {'name': 'works'}, still=False)
def h_works(p, img, cam, a, t):
    """The great threat: a blue-sided tin shed, its doors slid open on a warm lit inside: three drones in bits on trestle benches, two hung on the wall."""
    c = _cut(img, cam, a, 'works', t)
    if not c:
        return
    r, b, e, h = c.r, 7.2, 6.4, 8.6
    blue, tin = (62, 98, 134), (96, 104, 102)
    d0, d1, dz = -5.2, 5.2, 5.0
    c.rect(-b, b, 0, e, blue)
    for i in range(1, 24):                                                                          # the ribs of the tin
        u = -b + i * 14.4 / 24
        if not d0 - 1.9 < u < d1 + 1.9:
            c.line([(u, .1), (u, e - .1)], .32, tone(blue, .72))
        c.line([(u, dz + .3), (u, e - .1)], .32, tone(blue, .72))
    for u, w, z in ((-6.6, .8, 2.2), (5.9, .9, 3.4), (-1.5, 1.6, 5.3)):                             # rust and a patch
        c.rect(u, u + w, z, z + .9, (118, 78, 60) if u > 0 else (112, 126, 132), INK, .5)
    c.poly([(-b - .5, e - .1), (b + .5, e - .1), (b - .3, h), (-b + .3, h)], tin)
    for i in range(1, 12):
        c.line([(-b - .4 + i * 15.2 / 12, e), (-b + .3 + i * 13.8 / 12, h - .1)], .32, tone(tin, .7))
    c.poly([(2.2, e + .5), (4.6, e + .5), (4.4, e + 1.6), (2.1, e + 1.6)], (122, 82, 62), INK, .5)
    asleep = c.n == 0
    inside, floor = ((206, 152, 84), (128, 104, 80)) if asleep else ((112, 58, 38), (58, 40, 34))
    c.rect(d0, d1, 0, dz, inside)
    c.rect(d0, d1, 0, .75, floor, None)
    if asleep:
        for u in (-3.4, 0., 3.4):                                                                    # shaded lamps on their wires
            c.line([(u, dz), (u, 4.45)], .4)
            c.poly([(u - .45, 4.2), (u + .45, 4.2), (u + .16, 4.5), (u - .16, 4.5)], (70, 96, 84), INK, .6)
            c.rect(u - .3, u + .3, 4.08, 4.2, (255, 244, 206), None)
        c.rect(-4.9, -3.9, 1.6, 3.3, (150, 122, 86), INK, .6)                                        # shelves, a door, a paper on the wall
        for z in (2.1, 2.7):
            c.line([(-4.9, z), (-3.9, z)], .5)
        x, y = c.at([(1.75, 3.05)])[0]
        drone_draw(c.arr, x, y, c.k * .98, (0, -78), 0, 4, 0., coat='grey')                          # two hung on the wall, whole
        x, y = c.at([(-1.75, 3.05)])[0]
        drone_draw(c.arr, x, y, c.k * .98, (0, -78), 0, 7, 0., coat='cream')
        for i, u in enumerate((-3.45, 0.05, 3.45)):
            x, y = c.at([(u, .30)])[0]
            bench(c.arr, x, y, c.k * 1.0, (1, 6, 3)[i], (1, -1, -1)[i], wide=2.6, turn=38)
    else:                                                                                            # its roof beams down across what was the benches
        for u, w, z in ((-4.6, 3.1, 3.4), (-1.6, 2.2, 4.3), (.6, 3.6, 2.6), (2.4, 1.9, 4.0)):
            c.bar((u, .1), (u + w, z), .24, (40, 32, 30), .7)
        for u in (-3.45, .05, 3.45):
            c.poly([(u - 1.3, .3), (u - 1.1, 1.05), (u + .2, .75), (u + 1.2, 1.2), (u + 1.35, .3)], (52, 42, 38), INK, .7)
    c.rect(d0 - 1.9, d0 + .1, 0, dz + .1, tone(blue, .82))                                           # the doors, slid back
    c.rect(d1 - .1, d1 + 1.9, 0, dz + .1, tone(blue, .82))
    for u in (d0 - .9, d1 + .9):
        c.line([(u - .85, .15), (u + .85, dz - .1)], .5)
        c.line([(u + .85, .15), (u - .85, dz - .1)], .5)
    c.bar((d0 - 2., dz + .18), (d1 + 2., dz + .18), .2, (78, 84, 84), .7)
    if asleep:
        c.light([(d0, 0), (d1, 0), (d1 + 2.4, -1.4), (d0 - 2.4, -1.4)], 1.35, (46, 34, 8), None)      # what falls out of the door
    c.ruin(h, 14.4)
    c.done()


# ------------------------------------------------------------------------------------------------ the ships
@piece('havana ship', (30, 6, 15), {'name': 's', 'number': 's', 'far': 'n'}, {'name': 'ship 21', 'number': '21', 'far': 0.}, still=False)
def h_ship(p, img, cam, a, t):
    """A tired patrol ship, bow to the left: a grey hull streaked with rust, a small gun, a bridge with dark windows, a thin mast with its cross-arms. Struck, it heels over and settles."""
    n, s = state(a['name'], t)
    h0 = HITS.get(a['name'])
    go = min(1., max(0., t - h0[0]) / 4.6) if h0 else 0.
    go = go * go * (3 - 2 * go)
    bob = .5 * math.sin(t * .7 + int(a.get('seed') or 0))
    c = _cut(img, cam, a, a['name'], t, margin=6., turn=-.35 * bob - 9 * go, sink=.05 * bob + 2.2 * go)
    if not c:
        return
    r, w = c.r, c.pc.real[0]
    b, k = w / 2, (.90 if a['far'] else 1.)
    grey, dark, rust = tone((122, 134, 134), k), tone((74, 84, 86), k), tone((132, 82, 58), k)
    mast = lambda u, z0, z1, arms: [c.bar((u, z0), (u, z1), .22, dark, .6, .10)] + [c.bar((u - q, z), (u + q, z + .06), .09, dark, .4) for z, q in arms]      # noqa: E731
    mast(-b + 13.6, 6.5, 15., ((9.4, 1.5), (11.2, 1.0), (13.0, .6)))
    c.line([(-b + 13.6, 14.6), (-b + 3., 3.4)], .3)
    c.line([(-b + 13.6, 14.6), (b - 4., 3.0)], .3)
    mast(b - 9., 4.2, 10., ((7.6, 1.1),))
    c.poly([(-b + 9.0, 2.6), (b - 6.0, 2.6), (b - 6.4, 4.7), (-b + 17., 4.8), (-b + 16.6, 6.9), (-b + 10.6, 6.9), (-b + 9.8, 4.8)], tone(grey, 1.08))
    c.poly([(-b + 10.2, 5.35), (-b + 16.2, 5.35), (-b + 16.2, 6.15), (-b + 10.35, 6.15)], (40, 48, 52), INK, .6)
    for i in range(1, 6):
        c.line([(-b + 10.3 + i, 5.35), (-b + 10.3 + i, 6.15)], .4)
    c.poly([(-b + 18.6, 4.7), (-b + 21.4, 4.7), (-b + 21.1, 7.2), (-b + 19.0, 7.2)], dark)                 # the funnel
    c.rect(-b + 18.9, -b + 21.2, 6.2, 6.6, rust, None)
    for i in range(5):
        c.disc(-b + 14.4 + i * 2.1, 3.7, .24, (44, 52, 56), .5, 9)
    c.poly([(-b + 4.7, 2.7), (-b + 7.7, 2.7), (-b + 7.3, 4.1), (-b + 5.3, 4.1)], dark, INK, .9)              # the gun, pointing nowhere
    c.bar((-b + 5.2, 3.5), (-b + 2.3, 4.0), .22, dark, .6)
    c.poly([(-b, 3.5), (-b + 6., 2.75), (b - .4, 2.5), (b - .7, -.6), (-b + 2.8, -.6)], grey)
    c.poly([(-b + 2.3, .30), (b - .55, .30), (b - .7, -.7), (-b + 2.8, -.7)], rust, INK, .5)
    for _ in range(7):                                                                                   # rust running down from the deck
        u, l_ = r.uniform(-b + 4., b - 2), r.uniform(.6, 1.7)
        c.poly([(u, 2.3), (u + .28, 2.3), (u + .16, 2.3 - l_)], rust, None)
    if a['number']:
        c.words(a['number'], -b + 10.5, -b + 13.0, 2.95, 4.45, (226, 228, 218), worn=.15)
    for u in np.arange(-b + 1.2, b, 1.7):                                                                 # rails
        c.line([(u, 2.7), (u, 3.65 if u < -b + 5 else 3.45)], .28, dark)
    if n:
        kk = (.62, .32, .20)[n - 1]
        m = c.drawn()
        c.arr[m] = (c.arr[m] * kk + np.array(SOOT) * (1 - kk)).astype(np.uint8)
        if n > 1:
            c.ruin(15., w, (.8, .52, .27), step=1.1)
    c.done()


@piece('havana launch', (7.4, 2.4, 3.1), {'name': 's'}, {'name': 'launch'}, still=False)
def h_launch(p, img, cam, a, t):
    """A rusty little launch tied to the quay, lower at one end than it should be."""
    n, _ = state('launch', t)
    c = _cut(img, cam, a, 'launch', t, turn=2.2 + 1.1 * math.sin(t * .9), sink=.06 * math.sin(t * 1.1) + .5 * max(0, n - 1))
    if not c:
        return
    c.poly([(-1.0, .9), (1.5, .9), (1.3, 2.5), (-.8, 2.6)], (150, 156, 144))
    c.rect(-.6, .2, 1.55, 2.2, (42, 50, 52), INK, .7)
    c.rect(.5, 1.1, 1.55, 2.2, (42, 50, 52), INK, .7)
    c.poly([(-1.2, 2.55), (1.6, 2.45), (1.6, 2.65), (-1.2, 2.8)], (118, 74, 56), INK, .8)
    c.bar((1.9, .9), (1.9, 3.1), .08, (90, 96, 94), .4)
    c.poly([(-3.7, 1.35), (-2.4, .95), (3.4, .85), (3.2, -.5), (-2.9, -.5)], (142, 88, 60))
    c.poly([(-3.55, 1.12), (3.36, .66), (3.38, .42), (-3.4, .84)], (176, 172, 152), None)
    for u in (-1.9, .2, 2.4):                                                                          # old tyres for fenders
        c.disc(u, .15, .33, (30, 32, 33), .7, 11)
        c.disc(u, .15, .14, (112, 72, 54), .4, 8)
    c.ruin(3.1, 7.4, (.8, .5, .2), step=.5)
    c.done()


# ------------------------------------------------------------------------------------------------ the quay and the water
@piece('havana quay', (60, 1, 2.2), {'name': 's', 'words': 's'}, {'name': 'quay', 'words': ''}, still=False)
def h_quay(p, img, cam, a, t):
    """The long pale quay wall: patched concrete, a dark weedy foot, bollards along the top; at its left end the rocky shore the huts stand on."""
    c = _cut(img, cam, a, 'quay', t, margin=1.6)
    if not c:
        return
    r, b, h = c.r, 30., 2.2
    pale = (150, 152, 132)
    c.rect(-b, b, -.6, h, pale)
    u = -b
    i = 0
    while u < b:                                                                                        # its slabs, each its own shade, streaks under the joints
        w = r.uniform(2.6, 4.4)
        if i % 3 == 1:
            c.rect(u, u + w, .5, h - .32, tone(pale, r.choice((.86, .92, 1.07))), None)
        c.line([(u, -.4), (u, h - .3)], .4)
        c.poly([(u + .1, h - .3), (u + .55, h - .3), (u + .3, r.uniform(.5, 1.2))], tone(pale, .74), None)
        u += w
        i += 1
    c.rect(-b, b, h - .32, h, tone(pale, 1.10), INK, .7)
    c.poly([(-b, -.6)] + [(q, .34 + .16 * math.sin(q * 2.1) + r.uniform(0, .12)) for q in np.arange(-b, b, .8)] + [(b, -.6)], (54, 66, 50), None)
    if a['words']:
        c.words(a['words'], -4.5, 7.5, .72, 1.72, (92, 74, 66), worn=.27)
    for q in np.arange(-b + 1.5, b, 5.2):
        c.rect(q - .2, q + .2, h, h + .26, (52, 56, 56), INK, .6)
    if c.n:                                                                                             # scorched, then bites out of it, wide and uneven, with rubble in them
        kk = (.80, .52, .36)[c.n - 1]
        m = c.drawn()
        c.arr[m] = (c.arr[m] * kk + np.array(SOOT) * (1 - kk)).astype(np.uint8)
        q = random.Random(5)
        for i in range((3, 6, 9)[c.n - 1]):
            x, w, dp = -23 + 46 * (i * .382 % 1) + q.uniform(-1, 1), q.uniform(1.2, 3.4), q.uniform(.5, 1.5) * (.7, 1., 1.2)[c.n - 1]
            lip = [(x - w, h + .02), (x - w * q.uniform(.7, .9), h - dp * .35), (x - w * q.uniform(.3, .6), h - dp * q.uniform(.7, 1.)), (x + w * q.uniform(0, .3), h - dp * q.uniform(.6, 1.)), (x + w * .6, h - dp * q.uniform(.3, .9)), (x + w, h + .02)]
            hole = np.zeros(m.shape, np.uint8)
            fill(hole, c.at(lip + [(x + w, h + .8), (x - w, h + .8)]), 255)
            c.arr[hole > 127] = tone(SOOT, .8)
            c.line(lip, .8)
            for _ in range(3):
                u, k = x + q.uniform(-.8, .8) * w, q.uniform(.3, .8)
                c.poly([(u - k, h - dp * .8), (u - k * .5, h - dp * .8 + k), (u + k * .4, h - dp * .8 + k * .8), (u + k, h - dp * .8)], tone((84, 74, 66), q.uniform(.6, .9)), INK, .6)
    c.done()


LAMPS = (   # what shines on the water when all is well: metres across, how far off, colour, how strong, whose
    (-17.9, WARM, .5, 'hut a'), (-9.9, WARM, .85, 'fence'), (4.0, (226, 178, 106), 1.3, 'works'), (9.4, (226, 178, 106), 1.3, 'works'))


@kind('havana water', params={'colour': 'c'}, defaults={'colour': WATER}, plan=True, band=True, still=False)
def h_water(p, img, cam, a, t):
    """Black-green water from the quay's foot to the bottom of the picture. Ripples are long thin flat slivers, smaller and closer together far off. A light on the shore is a column of broken slivers under it;
    a fire is a wider one; at the end the water is more fire than water."""
    pc = a['piece']
    d0 = pc.d0
    L = pc.L
    y0 = L.p(0, d0, 0)[1]
    s = img.size[0] / 1080.
    top = int(getattr(cam, 'cam', cam).P(0, y0)[1])
    c = Cut(img, cam, a, box=(0, max(0, top), *img.size))
    if c.off:
        return
    c.arr[:] = a['colour']
    hot = heat(t)
    beat = math.floor(t * 6)                                                                             # the light breaks up anew six times a second
    lens = L.ppm(d0) * d0
    pts = lambda q: np.array([c.cam.P(*e) for e in q]) - (0, c.y0)                                          # noqa: E731

    def sliver(x, y, w, h, col, lean=0.):
        if w > 1:
            fill(c.arr, pts([(x - w, y + lean), (x - w * .4, y - h), (x + w * .45, y - h * .8), (x + w, y - lean), (x + w * .3, y + h * .8), (x - w * .5, y + h)]), col)
    rows = []
    y = y0 + 5
    while y < 1930:
        rows.append(y)
        y += (4.5 + (y - y0) * .038) * (.62 + .76 * ((len(rows) * .618) % 1))
    fire = []
    for g in _HOT(t):
        fire.append(g)
    dark, pale = tone(a['colour'], .70), warm(tone(a['colour'], 1.30), .10 * hot, FIRE)
    sheen = warm(a['colour'], .30, (130, 60, 36))
    for i, y in enumerate(rows):
        near = (y - y0) / (1920 - y0)
        r = random.Random(i * 53 + 1)
        big = 12 + 120 * near
        if i < 5:                                                                                        # the quay's own dark, lying in the water
            c.arr[max(0, int(pts([(0, y - 3)])[0][1])):int(pts([(0, y + 3.2)])[0][1]) + 1] = dark
        for k in range(int(9 - 4 * near)):
            x = (r.uniform(-150, 1230) + (6 + 26 * near) * math.sin(t * .55 + i * .7 + k)) % 1380 - 150
            sliver(x, y + r.uniform(-2, 2), big * r.uniform(.5, 1.25), 1.1 + 5 * near, dark if (i + k) % 2 else pale, 1.2 * near)
        if hot > .25:                                                                                    # the sky's red on every ripple's back
            for k in range(int(1 + 6 * hot * (1 - .5 * near))):
                x = (r.uniform(-150, 1230) + (8 + 26 * near) * math.sin(t * .6 + i + k * 1.7)) % 1380 - 150
                sliver(x, y + r.uniform(-9, 9) * near, big * r.uniform(.4, 1.) * hot, 1.2 + 5.5 * near, sheen, r.uniform(-1.5, 1.5) * near)
    def column(x, wide, strong, col, reach, key):                                                        # noqa: E306
        for i, y in enumerate(rows):
            far = (y - y0) / (1920 - y0)
            if far > reach:
                break
            r = random.Random(hash((key, i, beat + (i * 7 + key) % 3)) & 0xffffff)
            fade = 1 - far / reach
            for _ in range(1 + (strong > 1.2)):
                if r.random() < .32 + .62 * fade:
                    w = wide * (.35 + .75 * r.random()) * (.55 + .45 * fade) * (1 + .8 * far)
                    sliver(x + r.uniform(-.7, .7) * wide * (1 + 1.2 * far), y + r.uniform(-1.5, 1.5), w, 1.3 + 4.6 * far + .5 * strong, col)
    for j, (x, col, strong, who) in enumerate(LAMPS):
        if state(who, t)[0] == 0:
            column(540 + x * lens / d0, 10 + 13 * strong, strong, warm(a['colour'], .80, col), .16 + .20 * strong, j * 911 + 3)
    for j, (x, wide, size) in enumerate(fire):
        X, w = 540 + x * lens / d0, wide * lens / d0 / 2
        column(X, 14 + w * .9, 1.4, warm(a['colour'], .55, EMBER), .30 + .65 * size, j * 77 + 5)
        column(X, 12 + w * .62, 1.3, warm(a['colour'], .90, FIRE), .20 + .55 * size, j * 77 + 6)
        column(X, 8 + w * .30, 1., warm(a['colour'], .95, FIRE2), .10 + .34 * size, j * 77 + 7)
    c.done()


def _HOT(t):
    """Every fire by its place across, for the water: (x, wide, size)."""
    if not HITS or t < min(h[0] for h in HITS.values()):
        return []
    return [(f['x'], min(16., f['wide']), f['size'] * min(1., .35 + f['since'] * .8)) for f in fires(t) if f['name'] not in ('quay', 'hill')]


# ------------------------------------------------------------------------------------------------ the missiles (swarm.py) and what they do (blast.py)
_NOW = {}
SPOT = dict(works=.55, crane=.32, bus=.5, quay=.9, hill=.6)                                              # how far up a thing its first missile strikes; else .45
FLAMES = dict(works=(13, 11), crane=(5, 9), launch=(5, 5), bus=(7.5, 5.5), fence=(5, 3), quay=(26, 5), hill=(20, 9), **{'hut a': (5.5, 7), 'hut b': (5, 7), 'ship 21': (13, 10), 'ship 14': (14, 9)})      # wide, tall


def view(w=1080):
    """The yard's camera as blast.py and swarm.py want it: metres x across, y up, z away, the same as the plan's."""
    import blast as B
    c = _pieces()[0].view['camera']
    return B.View(eye=(0., c['up'], 0.), f=c['lens'], horizon=c['horizon'], w=w)


def strike(t0, long=13., count=430, seed=9):
    """The whole attack, once, at the film's start (or whenever its times change): the first missile lands at t0 on the drone shed; a second; eleven, one for each thing in the yard; then more and more until
    `count` have come in at t0 + long, most of them on rubble. Each thing breaks when its own missile lands (HITS)."""
    import blast as B
    import swarm
    g = {q['name']: q for q in targets()}
    names = sorted(ORDER, key=lambda k: ORDER[k][0])

    def where(i, r):
        if i < len(names):
            q = g[names[i]]
            return q['x'] * (1. if abs(q['x']) < 17 else .8) + (0 if names[i] != 'quay' else 1.), q['z'] + q['high'] * SPOT.get(names[i], .45), q['d'] - .5
        if r.uniform() < .15:
            return r.uniform(-17, 17), 0., r.uniform(72, 96)                                             # short: into the water
        return r.uniform(-21, 20), 2.2 + r.uniform(0, 4) ** 1.2 * (i < 90), r.uniform(100.5, 112)
    V = view()
    S = swarm.Swarm(seed, where, [(t0, 1), (t0 + 1.4, 2), (t0 + 3.0, 11), (t0 + 5.4, 90), (t0 + long, count)], view=V, look='night', sides=dict(left=1, right=1, high=.8, over=.45), first='left', size=4.8)
    HITS.clear()
    things = [S]
    r = np.random.default_rng(seed)
    for t, p, i in S.arrivals:
        if i < len(names):
            n = names[i]
            h, b, e = ORDER[n]
            HITS[n] = (t + .14, t + min(1.3, b - h + .2), t + e - h)                                        # it breaks once the blast is over it, not before
        if p[1] <= 0:
            b = B.Burst(1000 + i, p, t, r.uniform(2.6, 4.4), 'splash', 'night', n=9, near=1)
            b.pal = dict(b.pal, water=[(40, 66, 66), (66, 96, 94), (112, 138, 130)])                      # this water's own colours: pale blue ones read as balloons
            things.append(b)
        else:
            things.append(B.Burst(1000 + i, p, t, r.uniform(8, 11) if i < 12 else r.uniform(4, 8.5), look='night', n=11, slow=.85, near=1.5))
        if p[1] > 0 and i < 70:
            things.append(B.Debris(3100 + i, p, t, 9, .5, throw=15, ground=2.2, look='night', near=2, stay=False))
    for j, n in enumerate(names):
        q, h = g[n], HITS[n]
        w, tall = FLAMES[n]
        k = (lambda h: lambda t: float(np.interp(t, (h[0] + .2, h[1], h[2], h[2] + 3.), (0., .8, 1.1, .75))))(h)
        x = q['x'] if n != 'ship 21' else 17.5
        P = np.array([x, q['z'] if n[:4] != 'ship' else 2.2, q['d']], float)
        things.append(B.Fire(60 + j, P, w, h[0] + .2, tall=tall, look='night', grow=k, near=-.4))         # the big flames stand behind it, so its torn edge shows against them
        if n not in ('hill', 'quay', 'fence'):
            things.append(B.Fire(90 + j, P + (w * .22 * (-1) ** j, 0, 0), w * .34, h[1], tall=tall * .36, look='night', grow=k, near=.4))
        if n in ('works', 'hut a', 'ship 21', 'crane'):
            things.append(B.Smoke(120 + j, P + (0, 4, 3), w * .55, h[0] + .3, rise=15, wind=(2.4, -1.2, 1.8, 3., 1.2)[j % 5], life=4.2, every=.14, big=4.4, look='night', grow=k, near=-1.))
    _NOW.update(things=things, S=S)
    return S


def extra(t):
    """For the film's own extra(t) in this shot: [(metres from the camera, draw(img), a number that changes)]. Everything in the air and alight, in slices, so it goes between the yard's own pieces by distance."""
    import body as Bd
    V = view(1080 * Bd.SS)
    todo = sorted((it for th in _NOW.get('things', ()) for it in th.items(V, t)), key=lambda it: -it[0])
    edges = sorted({p.mid[1] if hasattr(p, 'mid') else p.d0 for p in _pieces()}, reverse=True)
    slices = {}
    for far, paint in todo:
        slices.setdefault(sum(far <= e for e in edges), []).append((far, paint))

    def draw(ps):
        def go(img):
            from PIL import Image
            a = np.array(img.convert('RGB'))
            for _, paint in ps:
                paint(a)
            img.paste(Image.fromarray(a))
        return go
    out = [(ps[0][0] - 1e-3, draw(ps), (on(t), k)) for k, ps in slices.items()]
    return out or [(1., lambda img: None, (on(t), 'still'))]


# ------------------------------------------------------------------------------------------------ the pictures
def picture(t=0., over=None):
    """The yard alone at a time, as a film would show it, before the paper."""
    import body as B
    import places as PL
    d = PL.load('first_strike')
    img = B.canvas((0, 0, 0))
    PL.paint_with(img, d, 'yard', B.Cam(1.0), t, list(over or []), layers=('back', 'mid', 'front'))
    return img


def main(out):
    import time

    import practice as P
    from PIL import Image
    strike(0.)
    T = (-1.5, 2.2, 4.2, 9.)
    s = Image.new('RGB', (1080 * len(T), 1920))
    for i, t in enumerate(T):
        k = time.time()
        im = picture(t, [e[:2] for e in extra(t)])
        print(f't {t}: {time.time() - k:.2f} s')
        s.paste(P.finish(im.convert('RGB').resize((1080, 1920), Image.LANCZOS)), (1080 * i, 0))
    s.save(out)


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else '/tmp/yard.jpg')
