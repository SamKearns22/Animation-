"""setparts: the small drawing helpers every painted set is built from (shared kit, tool audit stage 2, 3 Dec 2026).

Lifted word for word from two finished films' set files, so the places kit (places*.py) loads no old film:
  from Remakes' sets (remakes_sets.py): mix, dk (colours), Level (the level camera), blob, wob, quad (shapes),
      leaf_marks, clump (bushes and canopies);
  from Blessed's sets (blessed_sets.py): sign (lettering drawn once large, scaled to an exact width), gavel_block,
      gavel.
The kit test setparts_same_as_the_films (kittests_store.py) draws each one both ways: the same to the pixel.

MAP
  mix() dk() ......... colours: part way from one to another; darker by a share
  class Level ........ a level camera (verticals stay vertical, as a flat painting wants): x right, d away, z up, m
  blob() ............. a scalloped clump outline (canopy, bush, cloud, moss)
  wob() .............. long edges broken into short nudged runs: a hand-drawn edge, the same every frame
  quad() ............. a rectangle's four corners
  leaf_marks() ....... a few leaf strokes inside a clump
  clump() ............ a canopy or bush: the scalloped mass, a darker lower half, leaf strokes
  sign() ............. lettering drawn once large, then scaled to an exact width
  gavel_block() gavel()  the round sound block; a gavel
  tables: HERE, SANS, _GLYPHS
"""
import math
import os
import random

from PIL import Image, ImageDraw, ImageFont

from ink import INK, open_curve

HERE = os.path.dirname(os.path.abspath(__file__))


def mix(a, b, u):
    return tuple(int(round(x + (y - x) * u)) for x, y in zip(a, b))


def dk(c, k=0.75):
    return tuple(int(v * k) for v in c)


class Level:
    """A level camera (verticals stay vertical, as a flat painting wants): x right, d away, z up, in metres."""
    def __init__(self, h, hz, f, cx=540.0):
        self.h, self.hz, self.f, self.cx = h, hz, f, cx

    def p(self, x, d, z=0.0):
        return self.cx + self.f * x / d, self.hz - self.f * (z - self.h) / d

    def ppm(self, d):
        return self.f / d

    def d_at(self, y):
        """The ground depth seen at screen row y (below the horizon)."""
        return self.f * self.h / max(1e-3, y - self.hz)


def blob(cx, cy, rx, ry, n=12, bump=0.16, seed=0, flat_bottom=False):
    """A scalloped clump (canopy, bush, cloud, moss): an oval whose edge is a row of round bulges."""
    r = random.Random(seed)
    pts = []
    for i in range(n):
        a0, a1 = 2 * math.pi * i / n, 2 * math.pi * (i + 1) / n
        amp = bump * r.uniform(0.6, 1.3)
        for k in range(6):
            u = k / 6
            a = a0 + (a1 - a0) * u
            g = 1 + amp * math.sin(math.pi * u)
            y = cy + ry * g * math.sin(a)
            if flat_bottom and math.sin(a) > 0.3:
                y = cy + ry * 0.3 + (y - cy - ry * 0.3) * 0.25
            pts.append((cx + rx * g * math.cos(a), y))
    return pts


def wob(pts, amt, seed, step=36.0):
    """Long edges broken into short runs, each point nudged: a hand-drawn edge, the same every frame."""
    r = random.Random(seed)
    out = []
    for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]):
        n = max(1, int(math.hypot(x1 - x0, y1 - y0) / step))
        for i in range(n):
            u = i / n
            out.append((x0 + (x1 - x0) * u + r.uniform(-amt, amt), y0 + (y1 - y0) * u + r.uniform(-amt, amt)))
    return out


def quad(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def leaf_marks(p, cx, cy, rx, ry, col, seed, n=10, size=22, lw=1.8):
    """A few leaf strokes inside a clump: small cupped arcs, darker, so the mass reads as leaves."""
    r = random.Random(seed)
    for _ in range(n):
        a, rr = r.uniform(0, 2 * math.pi), r.uniform(0.1, 0.8)
        x, y = cx + rx * rr * math.cos(a), cy + ry * rr * math.sin(a)
        sz = size * r.uniform(0.7, 1.2)
        p.line(open_curve([(x - sz, y - sz * 0.3), (x, y + sz * 0.25), (x + sz, y - sz * 0.3)], 4), col, lw)


def clump(p, cx, cy, rx, ry, col, seed, marks=True, lw=3.0, n=12, bump=0.16, shade=True):
    """A canopy or bush: the scalloped mass, a darker lower half (light from above), leaf strokes."""
    pts = blob(cx, cy, rx, ry, n, bump, seed)
    p.poly(pts, col, INK, lw)
    if shade:
        lo = [q for q in blob(cx, cy + ry * 0.35, rx * 0.92, ry * 0.62, n, bump, seed + 7)]
        p.poly(lo, dk(col, 0.84), None)
    if marks:
        leaf_marks(p, cx, cy, rx, ry, dk(col, 0.7), seed, n=max(4, int(rx * ry / 3000)), size=max(8, rx * 0.12))
    p.poly(pts, None, INK, lw)


SANS = os.path.join(HERE, 'fonts', 'DejaVuSans-Bold.ttf')
_GLYPHS = {}


LETTERS = [None]                 # physical.readable: a list to have every word drawn say (text, how tall in dots, where)


def sign(img, cam, text, cx, cy, width, colr, font=SANS):
    """Lettering drawn once large, then scaled to an exact width (it never pulses or spills: satire.md)."""
    key = (text, colr, font)
    if key not in _GLYPHS:
        f = ImageFont.truetype(font, 200)
        l, t, r, b = f.getbbox(text)
        lay = Image.new('RGBA', (r - l + 16, b - t + 16), colr + (0,))
        ImageDraw.Draw(lay).text((8 - l, 8 - t), text, font=f, fill=colr + (255,))
        _GLYPHS[key] = lay
    src = _GLYPHS[key]
    w = cam.S(width)
    if w < 3:
        return
    k = w / src.width
    im = src.resize((max(1, int(round(w))), max(1, int(round(src.height * k)))), Image.LANCZOS)
    X, Y = cam.P(cx, cy)
    if LETTERS[0] is not None:
        LETTERS[0].append((text, (src.height - 16) * k, (X, Y)))
    img.alpha_composite(im, (int(round(X - im.width / 2)), int(round(Y - im.height / 2))))


def gavel_block(p, x, y):
    """The round sound block: a thick disc of dark wood, its top and its side."""
    p.poly(quad(x - 90, y - 10, x + 90, y + 22), (100, 62, 38), INK, 2.2)
    p.ell(x, y + 22, 90, 20, (100, 62, 38), INK, 2.2)
    p.ell(x, y - 10, 90, 20, (136, 88, 54), INK, 2.2)


def gavel(p, x, y, ang, s=1.0):
    """A gavel: a barrel head with two pale bands, a turned handle; (x, y) the head's middle, ang the handle's
    direction (radians, 0 = to the left)."""
    c, si = math.cos(ang), math.sin(ang)
    hx, hy = x - 150 * s * c, y + 150 * s * si
    p.line([(x, y), (hx, hy)], (120, 76, 44), 12 * s)
    p.line([(x, y), (hx, hy)], INK, 1.4)
    p.ell(hx, hy, 9 * s, 9 * s, (120, 76, 44), INK, 1.4)
    k = lambda u, v: (x + u * s * si + v * s * c, y + u * s * c - v * s * si)      # u along the head, v across
    p.poly([k(-56, -24), k(56, -24), k(56, 24), k(-56, 24)], (110, 66, 40), INK, 2.2)
    for u in (-40, 40):
        p.poly([k(u - 5, -25), k(u + 5, -25), k(u + 5, 25), k(u - 5, 25)], (200, 170, 110), INK, 1.2)
    p.poly([k(-62, -20), k(-56, -20), k(-56, 20), k(-62, 20)], (90, 54, 32), INK, 1.4)
    p.poly([k(56, -20), k(62, -20), k(62, 20), k(56, 20)], (90, 54, 32), INK, 1.4)
