#!/usr/bin/env python3
"""HUANG-DERFUL, the 2D redesign test (Sam, 5 Dec, word for word: "Redesign the imagery and movements of this film to
work as a 2D execution. Try it on shot 1 all the way to the end of the first line"). Shot 1 (0-12.3 s) as flat painted
backdrops in layers, the people moving across them, the camera only sliding and zooming (a multiplane camera: each
flat layer at its own distance, so nearer layers slide and grow faster than far ones).

Same film as v13 in everything but the world and the camera: the same cast, dances, Jensen's walk and arms, the faces,
the title and the sing-along words (all borrowed from huangderful.py, untouched), the same beats (doors burst at
6.5 s, Jensen steps out and walks to his mark by "time", the big V on "year").

The main layer is ONE painting seen straight on: the NVIDIA front as a flat elevation, the forecourt and red carpet
painted in one-point perspective below it (eye height EH, painted from D0 metres in front of the doors). Everyone
stands on that painting: a person's size comes from where their feet are on it (the cartoon rule: eyes on the
horizon), so nobody slides on the painted floor whatever the camera does.

Usage: huangderful_2d.py OUTDIR [FPS] [first_frame last_frame]      frames as OUTDIR/fNNNNN.png
       huangderful_2d.py stills OUTDIR T [T ...]                    full frames at those times

MAP
  camera ........ KEYS, cam(t): (cx, cy, ppu); Cam: a world point on any layer to the screen
  painter ....... Group: a set piece drawn twice size and shrunk (clean edges), recorded at its depth for the
                  clipping check (cover.thing)
  sky, layers ... sky(), clouds(), far_layer(), towers(), the building(), forecourt(), doors(), wings()
  people ........ person() (v13's one route, placed on the painting), cast_items()
  frame ......... picture(t), frame_image(t), people_at, clip_check
"""
import math
import os
import random
import sys

import numpy as np
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import huangderful as HD          # noqa: E402  the cast, poses, faces, title and words: borrowed, never changed
import nvidia_swoop as NS         # noqa: E402  door timing and the logo
import cover                      # noqa: E402  the clipping check's record of every piece and person
from satire_style import rough    # noqa: E402  hand-cut corners

W, H = 1080, 1920
INK = (24, 20, 22)
D0, EH = 9.5, 1.8                 # the painting's eye: 9.5 m in front of the doors, 1.8 m up (the dancers' eye level)
F2 = 1600.0                       # the multiplane camera's lens (px); the main painting sits at Z = 0
SS = 2                            # pieces drawn at twice size, then shrunk: clean edges
DW, DH = NS.DW, NS.DH             # the doorway: half-width, height (as v13)
END = HD.END


def ground(x, z):
    """Painting point (u, v) of the floor at x metres across, z metres out from the doors (toward us)."""
    s = D0 / (D0 - z)
    return x * s, EH - EH * s


def scale_at(z):
    return D0 / (D0 - z)


# ---------------------------------------------------------------------------------------------------- camera
# (t, cx, cy, log ppu): a crane down out of the sky with the title, then in to the doors as they burst (6.5 s), then
# on in to Jensen as he walks out, slowing to a near stop on the held "year" (v13's beats and end framing).
KEYS = [(0.0, (0.0, 20.0, math.log(24))), (2.2, (0.0, 15.0, math.log(28))), (4.2, (0.0, 7.5, math.log(44))),
        (5.7, (0.0, 3.6, math.log(74))), (6.5, (0.0, 2.6, math.log(98))), (8.8, (0.0, 1.55, math.log(146))),
        (10.8, (0.0, 1.42, math.log(156))), (END, (0.0, 1.38, math.log(159)))]


def cam(t):
    cx, cy, lp = NS.hermite(KEYS, t)
    return float(cx), float(cy), math.exp(float(lp))


class Cam:
    def __init__(self, t):
        self.t = t
        self.cx, self.cy, self.ppu = cam(t)
        self.cz = -F2 / self.ppu

    def k(self, Z):
        return F2 / (Z - self.cz)

    def pt(self, X, Y, Z=0.0):
        k = self.k(Z)
        return (W / 2 + k * (X - self.cx), H / 2 - k * (Y - self.cy))


# ---------------------------------------------------------------------------------------------------- painter
class Group:
    """Shapes collected in world units on one layer (Z), then drawn at twice size into a crop and shrunk onto the
    frame, inside cover.thing so the clipping check knows its depth."""

    def __init__(self, cam_, Z=0.0):
        self.c, self.Z, self.ops = cam_, Z, []
        self.k = cam_.k(Z)

    def lw(self, base=0.022, lo=1.3, hi=4.2):
        return max(lo, min(hi, self.k * base))

    def S(self, pts):
        return [self.c.pt(x, y, self.Z) for x, y in pts]

    def poly(self, pts, fill, ink=True, lw=None, seed=None, rough_amt=0.0):
        if seed is not None and rough_amt:
            pts = rough(pts, rough_amt, seed)
        self.ops.append(('poly', self.S(pts), fill, INK if ink else None, lw or self.lw()))

    def rect(self, x0, y0, x1, y1, fill, ink=True, lw=None, seed=None, rough_amt=0.0):
        self.poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill, ink, lw, seed, rough_amt)

    def disc(self, x, y, r, fill, ink=True, lw=None):
        (sx, sy), rr = self.c.pt(x, y, self.Z), r * self.k
        self.ops.append(('ell', (sx - rr, sy - rr, sx + rr, sy + rr), fill, INK if ink else None, lw or self.lw()))

    def ring(self, x, y, r, thick, col, lw=None):
        (sx, sy), rr, th = self.c.pt(x, y, self.Z), r * self.k, thick * self.k
        self.ops.append(('ring', (sx, sy, rr, th), col, INK, lw or self.lw()))

    def line(self, pts, col, width_m, ink=True, lw=None):
        self.ops.append(('line', self.S(pts), col, INK if ink else None, (width_m * self.k, lw or self.lw())))

    def image(self, im, x0, y0, x1, y1):
        a, b = self.c.pt(x0, y1, self.Z), self.c.pt(x1, y0, self.Z)
        self.ops.append(('img', im, (a[0], a[1], b[0], b[1])))

    def raw(self, fn, box):
        """fn(draw, img, f) draws in screen px through f(x, y) -> canvas px; box: its screen box (x0, y0, x1, y1)."""
        self.ops.append(('raw', fn, box))

    def _box(self):
        xs, ys = [], []
        for op in self.ops:
            k = op[0]
            if k in ('poly', 'line'):
                pad = op[4][0] / 2 + op[4][1] if k == 'line' else op[4]
                xs += [p[0] - pad for p in op[1]] + [p[0] + pad for p in op[1]]
                ys += [p[1] - pad for p in op[1]] + [p[1] + pad for p in op[1]]
            elif k == 'ell':
                xs += [op[1][0] - op[4], op[1][2] + op[4]]; ys += [op[1][1] - op[4], op[1][3] + op[4]]
            elif k == 'ring':
                sx, sy, rr, th = op[1]; e = rr + th / 2 + op[4]
                xs += [sx - e, sx + e]; ys += [sy - e, sy + e]
            else:
                xs += [op[2][0], op[2][2]]; ys += [op[2][1], op[2][3]]
        if not xs:
            return None
        x0, y0 = max(0, int(math.floor(min(xs))) - 2), max(0, int(math.floor(min(ys))) - 2)
        x1, y1 = min(W, int(math.ceil(max(xs))) + 2), min(H, int(math.ceil(max(ys))) + 2)
        return (x0, y0, x1, y1) if x1 > x0 and y1 > y0 else None

    def draw(self, img):
        b = self._box()
        if b is None:
            return
        x0, y0, x1, y1 = b
        cw, ch = (x1 - x0) * SS, (y1 - y0) * SS
        can = Image.new('RGBA', (cw, ch), (0, 0, 0, 0))
        d = ImageDraw.Draw(can)
        f = lambda p: ((p[0] - x0) * SS, (p[1] - y0) * SS)
        for op in self.ops:
            k = op[0]
            if k == 'poly':
                pts = [f(p) for p in op[1]]
                if len(pts) < 3:
                    continue
                d.polygon(pts, fill=op[2])
                if op[3]:
                    d.line(pts + [pts[0]], fill=op[3], width=max(1, int(round(op[4] * SS))), joint='curve')
            elif k == 'ell':
                a, c = f(op[1][:2]), f(op[1][2:])
                d.ellipse((a[0], a[1], c[0], c[1]), fill=op[2], outline=op[3],
                          width=max(1, int(round(op[4] * SS))) if op[3] else 0)
            elif k == 'ring':
                sx, sy, rr, th = op[1]; (sx, sy) = f((sx, sy)); rr *= SS; th *= SS; lw = op[4] * SS
                ro = rr + th / 2
                d.ellipse((sx - ro, sy - ro, sx + ro, sy + ro), outline=op[3], width=max(1, int(round(th))))
                ri = ro - lw
                if th - 2 * lw > 1:
                    d.ellipse((sx - ri, sy - ri, sx + ri, sy + ri), outline=op[2], width=max(1, int(round(th - 2 * lw))))
            elif k == 'line':
                pts = [f(p) for p in op[1]]; wpx, lw = op[4]
                if op[3]:
                    d.line(pts, fill=op[3], width=max(1, int(round((wpx + 2 * lw) * SS))), joint='curve')
                    for p in (pts[0], pts[-1]):
                        r = (wpx / 2 + lw) * SS
                        d.ellipse((p[0] - r, p[1] - r, p[0] + r, p[1] + r), fill=op[3])
                d.line(pts, fill=op[2], width=max(1, int(round(wpx * SS))), joint='curve')
                for p in (pts[0], pts[-1]):
                    r = wpx / 2 * SS
                    d.ellipse((p[0] - r, p[1] - r, p[0] + r, p[1] + r), fill=op[2])
            elif k == 'img':
                a, c = f(op[2][:2]), f(op[2][2:])
                w_, h_ = int(round(c[0] - a[0])), int(round(c[1] - a[1]))
                if w_ > 0 and h_ > 0 and c[0] > 0 and c[1] > 0 and a[0] < cw and a[1] < ch:
                    can.alpha_composite(op[1].convert('RGBA').resize((w_, h_), Image.LANCZOS), (int(round(a[0])), int(round(a[1]))))
                    d = ImageDraw.Draw(can)
            elif k == 'raw':
                op[1](d, can, f, SS)
                d = ImageDraw.Draw(can)
        small = can.resize((x1 - x0, y1 - y0), Image.LANCZOS)
        img.alpha_composite(small, (x0, y0))


def piece(img, name, near, far=None, flat=False, build=None, cam_=None, Z=0.0):
    if Z - cam_.cz < 3.0:                     # a near layer the camera has come up to (long out of the frame by then)
        return
    g = Group(cam_, Z)
    build(g)
    with cover.thing(img, name, near, far, flat=flat):
        g.draw(img)


# ---------------------------------------------------------------------------------------------------- the world
SKY = (150, 196, 236)
SNOW, SNOW_SH, SNOW_E = (246, 248, 252), (214, 224, 240), (150, 166, 192)


def cloud(g, x, y, r, seed):
    """A flat puffy cloud: a row of round lumps on a flat base; an ink rim round the whole, a pale blue underside."""
    rnd = random.Random(seed)
    lumps = []
    n = 4 + rnd.randint(0, 2)
    for i in range(n):
        u = i / (n - 1) - .5
        lumps.append((x + u * r * 3.2, y + r * (.55 - 1.4 * u * u) * rnd.uniform(.8, 1.15), r * rnd.uniform(.55, .9)))
    base = [(x - r * 1.9, y - r * .25), (x + r * 1.9, y - r * .25)]
    lw = g.lw(.03, 1.2, 3.2) / g.k
    for cx, cy, rr in lumps:                                     # the rim: every lump a touch bigger, in ink
        g.disc(cx, cy, rr + lw, INK, ink=False)
    g.rect(base[0][0] - lw, y - r * .25 - lw, base[1][0] + lw, y + r * .2, INK, ink=False)
    for cx, cy, rr in lumps:
        g.disc(cx, cy, rr, (252, 253, 255), ink=False)
    g.rect(base[0][0], y - r * .25, base[1][0], y + r * .2, (252, 253, 255), ink=False)


def at_start(Z, sx, sy):
    """World (X, Y) on layer Z that the opening frame shows at screen (sx, sy): far layers are laid out by eye."""
    c = Cam(0.0); k = c.k(Z)
    return c.cx + (sx - W / 2) / k, c.cy - (sy - H / 2) / k


CLOUD_Z, FAR_Z, TOWER_Z = 400.0, 160.0, 45.0
CLOUDS = [(at_start(CLOUD_Z, x, y), r, s) for (x, y, r, s) in
          ((170, 560, 26.0, 1), (850, 420, 30.0, 2), (560, 800, 20.0, 3), (980, 880, 17.0, 4), (110, 930, 15.0, 5),
           (430, 120, 24.0, 6), (1010, 90, 20.0, 7))]


def clouds(img, c):
    def b(g):
        for (x, y), r, s in CLOUDS:
            cloud(g, x + 1.0 * c.t, y, r, s)                     # they drift a little to the right
    piece(img, 'the clouds', 2000, build=b, cam_=c, Z=CLOUD_Z)


def far_layer(img, c):
    """Snow-capped blue mountains and the golden California hills, far beyond the building."""
    def b(g):
        k0 = Cam(0.0).k(FAR_Z)
        X = lambda sx: (sx - W / 2) / k0
        base = -40.0
        peaks = [(-120, 0), (-60, 23), (-25, 15), (0, 27), (28, 17), (62, 25), (120, 0)]
        for i, (sx, hgt) in enumerate([(-60, 23), (0, 27), (62, 25), (-25, 15), (28, 17)]):
            px = X(W / 2) + sx; w_ = 30 + 4 * (i % 3)
            g.poly([(px - w_, base), (px - w_ * .25, hgt * .82), (px, hgt), (px + w_ * .3, hgt * .78), (px + w_, base)],
                   (122, 146, 178), seed=40 + i, rough_amt=.6)
            g.poly([(px - w_ * .36, hgt * .62), (px - w_ * .25, hgt * .82), (px, hgt), (px + w_ * .3, hgt * .78),
                    (px + w_ * .4, hgt * .58), (px + w_ * .18, hgt * .66), (px + w_ * .05, hgt * .56), (px - w_ * .14, hgt * .66)],
                   (246, 248, 252), seed=60 + i, rough_amt=.3)
        hills = [(-90, 9), (-55, 13), (-20, 8), (15, 12), (50, 9), (85, 13)]
        for i, (hx, hh) in enumerate(hills):
            col = (212, 188, 116) if i % 2 else (196, 174, 104)
            pts = [(hx - 30 + 60 * q / 16, hh * math.sin(math.pi * q / 16) ** .7 + 0.0) for q in range(17)]
            g.poly([(hx - 30, base)] + pts + [(hx + 30, base)], col, seed=80 + i, rough_amt=.4)
        for i, (hx, hh) in enumerate([(-38, 7), (2, 6), (36, 7.5)]):      # green hills nearer, in front of the gold
            pts = [(hx - 22 + 44 * q / 14, hh * math.sin(math.pi * q / 14) ** .8) for q in range(15)]
            g.poly([(hx - 22, base)] + pts + [(hx + 22, base)], (122, 168, 92), seed=90 + i, rough_amt=.3)
    piece(img, 'the far hills', 400, build=b, cam_=c, Z=FAR_Z)


def towers(img, c):
    """Silicon Valley behind the campus: a few glass towers of different heights peeking over the roof."""
    def b(g):
        y0 = -20.0
        blocks = [(-31, 7, 25.5, 0), (-22, 5, 30.0, 1), (-15.5, 6, 23.5, 2), (17, 8, 26.5, 3), (25.5, 5.5, 31.5, 4), (32, 6, 24.0, 5)]
        cols = [(150, 170, 196), (176, 192, 212), (132, 156, 186), (168, 186, 206), (142, 164, 192), (180, 196, 214)]
        for i, (bx, bw, bh, kind) in enumerate(blocks):
            col = cols[i]
            if kind % 3 == 1:                                        # a stepped top with a mast
                g.rect(bx - bw / 2, y0, bx + bw / 2, bh - 2.4, col, seed=100 + i, rough_amt=.12)
                g.rect(bx - bw / 3, bh - 2.5, bx + bw / 3, bh, col, seed=120 + i, rough_amt=.1)
                g.line([(bx, bh), (bx, bh + 2.2)], (90, 96, 110), .18, ink=False)
                g.disc(bx, bh + 2.3, .3, (235, 60, 60), lw=g.lw(.01, .8, 1.6))
                top = bh - 2.4
            else:
                g.rect(bx - bw / 2, y0, bx + bw / 2, bh, col, seed=100 + i, rough_amt=.12)
                top = bh
            for row in range(int((top - 15) / 1.5)):                 # bands of window
                yy = 15.6 + row * 1.5
                if yy + .65 > top - .5:
                    break
                g.rect(bx - bw / 2 + .5, yy, bx + bw / 2 - .5, yy + .65, tuple(min(255, cc + 34) for cc in col), ink=False)
            g.poly([(bx - bw / 2 - .25, top - .1)] + [(bx - bw / 2 + bw * q / 8, top + .35 + .12 * math.sin(q * 2.1 + i)) for q in range(9)] +
                   [(bx + bw / 2 + .25, top - .1)], SNOW, lw=g.lw(.012, .8, 2.0))
    piece(img, 'the city behind', 150, build=b, cam_=c, Z=TOWER_Z)


# ---------------------------------------------------------------- the main painting (Z = 0): the NVIDIA front
GLASS = [(86, 122, 150), (104, 140, 168), (150, 178, 198)]
WALL = (56, 64, 76)
BULBS = [(235, 60, 60), (255, 214, 72), (90, 170, 250), (90, 200, 110)]


def logo(g, x, y, h):
    """The NVIDIA logo at its own shape (never stretched), h tall, centred on (x, y)."""
    w = h * NS.LOGO.width / NS.LOGO.height
    g.image(NS.LOGO, x - w / 2, y - h / 2, x + w / 2, y + h / 2)


def bulbs(g, pts, r, phase=0.0, t=0.0):
    for i, (x, y) in enumerate(pts):
        col = BULBS[i % 4]
        lit = .5 + .5 * math.sin(t * 3.0 + i * 1.7 + phase)            # a gentle twinkle, never on/off
        col = tuple(int(cc + (255 - cc) * .28 * lit) for cc in col)
        g.disc(x, y, r, col, lw=g.lw(.012, .8, 2.0))


def wreath(g, x, y, r, t=0.0):
    g.ring(x, y, r, r * .42, (40, 140, 66), lw=g.lw(.014, 1.0, 2.6))
    bulbs(g, [(x + r * math.cos(q * .785 + .3), y + r * math.sin(q * .785 + .3)) for q in range(8)], r * .1, 1.0, t)
    g.disc(x, y - r * 1.0, r * .22, (205, 28, 40), lw=g.lw(.014, 1.0, 2.6))
    for sd in (-1, 1):
        g.poly([(x, y - r * .95), (x + sd * r * .45, y - r * .7), (x + sd * r * .45, y - r * 1.25)], (205, 28, 40), lw=g.lw(.012, .9, 2.4))


def swag(g, x0, x1, y, sag, col, thick):
    pts = [(x0 + (x1 - x0) * q / 12, y - sag * math.sin(math.pi * q / 12)) for q in range(13)]
    g.line(pts, col, thick, lw=g.lw(.012, .9, 2.4))


def building(img, c, t):
    def b(g):
        g.poly([(-44, -.05), (-DW - .18, -.05), (-DW - .18, DH + .18), (DW + .18, DH + .18), (DW + .18, -.05), (44, -.05),
                (44, 13.8), (-44, 13.8)], WALL, ink=False)                 # the wall, open at the doorway
        for i in range(-11, 11):                                     # three storeys of glass, 4 m panes
            for k in range(3):
                x0, x1, y0, y1 = i * 4, i * 4 + 4, k * 4.6, k * 4.6 + 4.6
                tint = GLASS[1] if (i + k) % 2 else GLASS[0]
                if k == 2 and i % 3 == 0:
                    tint = GLASS[2]
                if k == 0 and i in (-1, 0):                          # the doorway is an opening: glass beside and above
                    lo, hi = (x0, -DW - .15) if i == -1 else (DW + .15, x1)
                    g.rect(lo + .12, y0 + .55, hi - .12, y1 - .12, tint, seed=200 + i, rough_amt=.02)
                    a_, b_ = (-DW - .15, x1) if i == -1 else (x0, DW + .15)
                    g.rect(a_ + .12, DH + .3, b_ - .12, y1 - .12, tint, seed=210 + i, rough_amt=.02)
                    continue
                g.rect(x0 + .12, y0 + (.55 if k == 0 else .12), x1 - .12, y1 - .12, tint, seed=220 + i * 3 + k, rough_amt=.02)
                g.line([(x0 + .7, y1 - .6), (x0 + 1.6, y1 - 1.5)], (190, 214, 230), .14, ink=False)   # a glint
        g.rect(-44, 0, -DW - .18, .5, (60, 66, 74)); g.rect(DW + .18, 0, 44, .5, (60, 66, 74))   # plinth, open at the doors
        g.rect(-44, 13.8, 44, 14.6, (58, 64, 72))                    # roof edge
        g.poly([(-44.4, 14.5)] + [(x, 14.85 + .18 * math.sin(x * 1.7)) for x in np.linspace(-44, 44, 60)] + [(44.4, 14.5)],
               SNOW, lw=g.lw(.016, 1.0, 3.0))                         # snow along the roof
        g.rect(13.5, 9.9, 25.5, 12.9, (14, 14, 14))                  # the second NVIDIA sign high on the right
        logo(g, 19.5, 11.4, 2.4)
        wreath(g, -19.5, 11.4, 1.35, t)                              # a big wreath on the upper left, the sign's partner
        bulbs(g, [(x, 4.0) for x in np.arange(-43, 44, 1.2) if abs(x) > 7.6], .16, 0.0, t)   # lights along the ground floor
    piece(img, 'the building', D0 + .05, build=b, cam_=c)


def lobby(img, c, t):
    """What shows through the open doorway: a warm lobby with its tree (hidden until the doors open, note 23)."""
    open_ = NS.door_angle(t) > .5
    if not open_:
        return
    def b(g):
        g.rect(-DW, 0, DW, DH, (255, 228, 168), ink=False)
        g.rect(-DW, 0, DW, .55, (236, 206, 150), ink=False)
        g.rect(-DW, 1.9, DW, DH, (250, 214, 150), ink=False)
        tx = .35
        for i, (w_, y_) in enumerate(((1.05, .35), (.82, .85), (.58, 1.3))):     # the lobby tree
            g.poly([(tx - w_, y_), (tx + w_, y_), (tx, y_ + .75)], (40, 130, 66), lw=g.lw(.014, 1.0, 2.6))
        g.rect(tx - .1, .2, tx + .1, .38, (120, 80, 40), lw=g.lw(.012, .8, 2.2))
        bulbs(g, [(tx - .5, .62), (tx + .45, .7), (tx - .25, 1.1), (tx + .3, 1.08), (tx, 1.5)], .07, 2.0, t)
        g.poly([(tx - .12, 2.05), (tx + .12, 2.05), (tx, 2.24)], (255, 214, 72), lw=g.lw(.01, .8, 2.0))
    piece(img, 'the lobby', D0 + 3.0, D0 + 6.0, build=b, cam_=c)


def doors(img, c, t):
    """The two glass doors, hinged at the doorway's sides. Shut, they fill it; as they burst open (6.5 s) each leaf
    swings toward us: drawn flat, it narrows to its hinge, its free edge a touch taller as it comes nearer, then shows
    as a slim panel beyond the hinge (v13's timing, NS.door_angle)."""
    ang = math.radians(NS.door_angle(t))
    def b(g):
        g.rect(-DW - .18, 0, -DW, DH + .15, (30, 32, 38))            # the frame
        g.rect(DW, 0, DW + .18, DH + .15, (30, 32, 38))
        g.rect(-DW - .18, DH, DW + .18, DH + .18, (30, 32, 38))
        for sd in (-1, 1):
            hx = sd * DW
            w_ = DW * math.cos(ang)                                  # its width as drawn (negative past square: outside)
            grow = .22 * math.sin(ang)                               # the free edge, nearer, is drawn a touch bigger
            fx = hx - sd * w_
            top, bot = DH - .06 + grow * .9, .0 - grow * .5
            if abs(w_) < .02:
                continue
            g.poly([(hx, .02), (fx, bot), (fx, top), (hx, DH - .06)], (124, 168, 204) if ang < math.pi / 2 else (96, 132, 166))
            if ang < math.pi / 2:
                mid = (hx + fx) / 2
                g.rect(min(hx, fx) + .1 * abs(w_), .92, max(hx, fx) - .1 * abs(w_), 1.0, (210, 214, 222), lw=g.lw(.01, .8, 2.0))
                sq = abs(math.cos(ang))
                ox, oy, r = mid, 1.62 + grow * .2, .3
                g.ops.append(('ring', (*c.pt(ox, oy), r * g.k, r * .42 * g.k), (40, 140, 66), INK, g.lw(.014, 1.0, 2.6)) if sq > .85 else
                             ('ell', (c.pt(ox - r * sq, oy + r)[0], c.pt(ox, oy + r)[1], c.pt(ox + r * sq, oy - r)[0], c.pt(ox, oy - r)[1]),
                              (40, 140, 66), INK, g.lw(.014, 1.0, 2.6)))
                g.disc(ox, oy - r, .07, (205, 28, 40), lw=g.lw(.01, .8, 2.0))
    piece(img, 'the doors', D0 - .1, D0 + .05, build=b, cam_=c)


def candy_cane(g, x, z, h=2.6, hook=1):
    s = scale_at(z); bx, by = ground(x, z)
    r = .32 * s; top = by + h * s
    pts = [(bx, by), (bx, top - r)] + [(bx + hook * (r - r * math.cos(math.pi * q / 10)), top - r + r * math.sin(math.pi * q / 10)) for q in range(11)]
    pts = [pts[0]] + [(pts[1][0], pts[1][1] - (pts[1][1] - pts[0][1]) * q / 8) for q in range(8, 0, -1)] + pts[1:]
    wid = .26 * s
    g.line(pts, (252, 252, 250), wid)
    for i in range(0, len(pts) - 1, 2):
        g.line([pts[i], pts[i + 1]], (214, 30, 44), wid, ink=False)


def shrub(g, x, z, w=1.2, seed=0):
    s = scale_at(z); bx, by = ground(x, z); w *= s
    rnd = random.Random(seed)
    lumps = [(bx + (q - 1) * w * .32, by + w * (.32 + .1 * rnd.random()), w * (.3 + .06 * rnd.random())) for q in range(3)]
    lw = g.lw(.02, 1.2, 3.6) / g.k
    for cx, cy, rr in lumps:
        g.disc(cx, cy, rr + lw, INK, ink=False)
    for cx, cy, rr in lumps:
        g.disc(cx, cy, rr, (52, 120, 62), ink=False)
    for cx, cy, rr in lumps:
        g.poly([(cx - rr * .85, cy + rr * .3), (cx - rr * .4, cy + rr * .86), (cx + rr * .4, cy + rr * .86), (cx + rr * .85, cy + rr * .3),
                (cx + rr * .4, cy + rr * .45), (cx, cy + rr * .3), (cx - rr * .4, cy + rr * .45)], SNOW, lw=g.lw(.01, .8, 2.0))
    bulbs(g, [(cx + rr * .3 * math.cos(i * 2.1), cy - rr * .15 + rr * .25 * math.sin(i * 1.3)) for i, (cx, cy, rr) in enumerate(lumps)], .05 * s, seed)


def palm(g, x, z, h=8.0, lean=1, seed=0):
    s = scale_at(z); bx, by = ground(x, z)
    top = (bx + lean * .7 * s, by + h * s)
    trunk = [(bx + lean * .7 * s * (q / 10) ** 2, by + h * s * q / 10) for q in range(11)]
    g.line(trunk, (150, 108, 70), .36 * s)
    for q in range(1, 10, 2):                                       # the trunk's rings
        p = trunk[q]; g.line([(p[0] - .16 * s, p[1]), (p[0] + .16 * s, p[1] + .1 * s)], (110, 76, 46), .05 * s, ink=False)
    for i in range(7):                                              # fronds: drooping leaves round the top
        a = math.pi * (.08 + .84 * i / 6)
        L = (2.3 + .4 * (i % 2)) * s
        tip = (top[0] + math.cos(a) * L, top[1] + math.sin(a) * L * .45 - .9 * s * abs(math.cos(a)))
        mid = (top[0] + math.cos(a) * L * .55, top[1] + math.sin(a) * L * .55 + .25 * s)
        n = (-(tip[1] - top[1]), tip[0] - top[0]); nl = math.hypot(*n) or 1; n = (n[0] / nl * .26 * s, n[1] / nl * .26 * s)
        g.poly([top, (mid[0] + n[0], mid[1] + n[1]), tip, (mid[0] - n[0], mid[1] - n[1])], (70, 150, 74) if i % 2 else (56, 132, 62),
               lw=g.lw(.012, .9, 2.4))
    g.disc(top[0], top[1], .22 * s, (120, 86, 50), lw=g.lw(.012, .9, 2.4))
    bulbs(g, [trunk[q] for q in (2, 4, 6, 8)], .07 * s, seed)                     # a string of lights up the trunk


def porch(img, c, t):
    """The porch on its two columns, the big NVIDIA sign on it, garlands, lights and wreaths (v13's dressing)."""
    def b(g):
        for sd in (-1, 1):                                           # columns
            g.rect(sd * 6.6, 0, sd * 7.2, 4.0, (210, 214, 220), seed=300 + sd, rough_amt=.02)
            g.rect(sd * 6.5, 3.85, sd * 7.3, 4.05, (190, 194, 202))
        g.rect(-7.6, 4.0, 7.6, 4.55, (210, 214, 222))                # soffit
        g.rect(-7.6, 4.55, 7.6, 5.05, (50, 56, 64))                  # fascia
        g.poly([(-7.8, 5.0)] + [(x, 5.2 + .07 * math.sin(x * 2.3)) for x in np.linspace(-7.6, 7.6, 30)] + [(7.8, 5.0)], SNOW,
               lw=g.lw(.012, .9, 2.4))
        g.rect(-3.0, 5.15, 3.0, 7.45, (14, 14, 14))                  # the big sign (narrow enough to stay whole at the end)
        logo(g, 0, 6.3, 1.95)
        for sd in (-1, 1):                                           # lights down both sides of the sign
            bulbs(g, [(sd * 3.25, 5.35 + q * .32) for q in range(7)], .1, sd, t)
        cols = [(240, 196, 40), (40, 150, 70), (214, 30, 44), (240, 196, 40)]
        for i, x0 in enumerate(np.arange(-7.4, 7.4, 2.95)):          # garland swags under the porch
            swag(g, x0, x0 + 2.95, 4.42, .38, cols[i % 4], .14)
        bulbs(g, [(x, 4.42) for x in np.arange(-7.4, 7.5, 1.475)], .09, 3.0, t)
        bulbs(g, [(x, 3.72) for x in np.arange(-6.3, 6.4, .55)], .075, 5.0, t)   # a string across the glass
        wreath(g, 0, 3.22, .42, t)                                   # wreaths: over the door and either side
        for sd in (-1, 1):
            wreath(g, sd * 2.85, 2.75, .42, t)
    piece(img, 'the porch', D0 - 1.5, D0 + .05, build=b, cam_=c)


def forecourt(img, c, t):
    """The ground, painted in perspective: snow with grass showing (California), a grey apron, the red carpet from the
    doors to us with one grey paving tile each side (note 10), little clumps of snow (notes 2, 14)."""
    ZN = 9.35
    def b(g):
        g.poly([(-200, -200), (200, -200), (200, EH + .02), (44, EH + .02), (44, 0), (-44, 0), (-44, EH + .02), (-200, EH + .02)],
               SNOW, ink=False)                                          # the far snow shows only beyond the building
        rnd = random.Random(7)
        for i in range(60):                                          # grass patches through the snow
            x = rnd.uniform(-30, 30) * (1 if rnd.random() < .5 else -1); z = rnd.uniform(.5, 9.0)
            if abs(x) < 5.5:
                continue
            s = scale_at(z); u, v = ground(x, z); w_ = rnd.uniform(.5, 1.3) * s; h_ = w_ * .18 * (1 - z / 12)
            g.poly([(u - w_, v), (u - w_ * .5, v + h_), (u + w_ * .4, v + h_ * .8), (u + w_, v), (u + w_ * .3, v - h_ * .7), (u - w_ * .6, v - h_ * .6)],
                   (128, 166, 86) if i % 3 else (150, 176, 96), ink=False)
        a0, a1 = ground(-44, 0), ground(-44, 1.0)                    # the paved apron along the front
        g.poly([(-44, 0), (44, 0), (ground(44, 1.0)), ground(-44, 1.0)], (190, 192, 200), lw=g.lw(.014, 1.0, 2.6))
        for sd in (-1, 1):                                           # one grey paving tile each side of the carpet
            g.poly([ground(sd * 2.6, 0), ground(sd * 3.6, 0), ground(sd * 3.6, ZN), ground(sd * 2.6, ZN)], (176, 178, 186),
                   lw=g.lw(.014, 1.0, 2.6))
        for z in (1.0, 2.2, 3.4, 4.6, 5.8, 7.0, 8.2):                 # the paving's joints
            for sd in (-1, 1):
                g.line([ground(sd * 2.6, z), ground(sd * 3.6, z)], (150, 152, 160), .03 * scale_at(z), ink=False)
        g.poly([ground(-2.6, 0), ground(2.6, 0), ground(2.6, ZN), ground(-2.6, ZN)], (196, 26, 38), lw=g.lw(.014, 1.0, 2.6))
        for sd in (-1, 1):                                           # the carpet's woven edge
            g.poly([ground(sd * 2.6, 0), ground(sd * 2.45, 0), ground(sd * 2.45, ZN), ground(sd * 2.6, ZN)], (168, 18, 30), ink=False)
        if NS.door_angle(t) > .5:                                    # warm light spilling out of the lobby
            op = min(1.0, (t - NS.DOOR_T) / .3)
            g.ops.append(('raw', _spill(c, op), (0, 0, W, H)))
        for (x, z, w_) in TUFTS:                                     # little clumps of snow on the carpet
            s = scale_at(z); u, v = ground(x, z); w_ *= s; h_ = w_ * .42
            g.poly([(u - w_, v), (u - w_ * .7, v + h_ * .7), (u - w_ * .2, v + h_), (u + w_ * .35, v + h_ * .85), (u + w_ * .8, v + h_ * .45), (u + w_, v)],
                   SNOW, lw=g.lw(.01, .8, 2.2), seed=int(x * 100 + z * 10), rough_amt=w_ * .05)
    piece(img, 'the floor', .3, D0 + .2, flat=True, build=b, cam_=c)


TUFTS = [(-2.1, .6, .16), (1.9, 1.1, .14), (-1.7, 2.6, .18), (2.2, 3.4, .15), (-2.3, 4.4, .17), (1.6, 5.6, .16),
         (-1.9, 7.2, .2), (2.1, 7.9, .18), (-2.25, 8.6, .22), (1.4, 8.9, .2), (-1.1, 8.3, .12), (.9, 7.6, .1),
         (-1.4, 9.05, .1), (2.3, 9.1, .12), (.7, 9.2, .08), (-.8, 9.25, .07), (1.9, 8.55, .11), (-2.2, 8.95, .09)]


def _spill(c, op):
    def fn(d, can, f, ss):
        ov = Image.new('RGBA', can.size, (0, 0, 0, 0))
        pts = [f(c.pt(*ground(-DW, 0))), f(c.pt(*ground(DW, 0))), f(c.pt(*ground(2.4, 6.5))), f(c.pt(*ground(-2.4, 6.5)))]
        ImageDraw.Draw(ov).polygon(pts, fill=(255, 220, 140, int(70 * op)))
        can.alpha_composite(ov)
    return fn


def frontage(img, c, t):
    """Set dressing standing on the forecourt by the building: the candy canes framing the doors (a matched pair),
    snowy shrubs along the front, palm trees (California)."""
    def b(g):
        for x, lean, seed in ((-11.5, -1, 1), (11.5, 1, 2), (-19.5, 1, 3), (19.5, -1, 4), (-27, -1, 5), (27, 1, 6)):
            palm(g, x, .5, 8.5 if abs(x) < 15 else 7.5, lean, seed)
        for i, x in enumerate((-9.0, -5.2, 5.2, 9.0, -14.5, 14.5, -17.0, 17.0, -23, 23)):
            shrub(g, x, .45, 1.3, i)
        candy_cane(g, -3.5, .55, 2.6, 1)
        candy_cane(g, 3.5, .55, 2.6, -1)
    piece(img, 'the canes, shrubs and palms', D0 - .6, D0 - .35, build=b, cam_=c)


# ---------------------------------------------------------------- the near layers: wings that slide out as we go in
def xmas_tree(g, x, y, h, t):
    w = h * .36
    for i, (ww, yy) in enumerate(((1.0, .12), (.8, .38), (.58, .6))):
        g.poly([(x - w * ww, y + h * yy), (x + w * ww, y + h * yy), (x + w * ww * .3, y + h * (yy + .16)), (x, y + h * (yy + .3)),
                (x - w * ww * .3, y + h * (yy + .16))], (36, 126, 64), seed=500 + i, rough_amt=h * .006)
    g.rect(x - h * .05, y, x + h * .05, y + h * .13, (120, 80, 40))
    rnd = random.Random(3)
    for q in range(14):
        yy = rnd.uniform(.16, .78); ww = w * (1 - yy) * .95
        g.disc(x + rnd.uniform(-ww, ww), y + h * yy, h * .022, BULBS[q % 4], lw=g.lw(.012, .9, 2.2))   # baubles, all colours
    st = (x, y + h * 1.0)
    g.poly([(st[0] + h * .07 * math.cos(math.pi / 2 + q * math.pi / 5) * (1 if q % 2 == 0 else .45),
             st[1] + h * .07 * math.sin(math.pi / 2 + q * math.pi / 5) * (1 if q % 2 == 0 else .45)) for q in range(10)], (255, 214, 72))


def present(g, x, y, w, h, col, rib=(250, 214, 80)):
    g.rect(x - w / 2, y, x + w / 2, y + h, col, seed=int(x * 7 + y), rough_amt=w * .02)
    g.rect(x - w * .07, y, x + w * .07, y + h, rib, ink=False)
    g.rect(x - w / 2, y + h * .45, x + w / 2, y + h * .58, rib, ink=False)
    for sd in (-1, 1):
        g.poly([(x, y + h), (x + sd * w * .3, y + h + w * .2), (x + sd * w * .25, y + h - w * .02)], rib)


def drift(g, x0, x1, y, seed):
    """A long low snow drift, rounded down at both ends; its bottom runs well below the frame, so nothing on it ever
    shows a base."""
    L = x1 - x0; hh = L * .06
    top = []
    for q in range(33):
        u = q / 32; x = x0 + L * u
        lift = math.sin(math.pi * min(1.0, u / .22) / 2) * math.sin(math.pi * min(1.0, (1 - u) / .22) / 2)
        top.append((x, y - hh * 2.2 + lift * (hh * 3.2 + hh * .25 * math.sin(q * 1.3 + seed))))
    g.poly([(x0, y - 60)] + top + [(x1, y - 60)], SNOW, lw=g.lw(.016, 1.0, 3.2))
    g.poly([(x0 + L * .2, y - 60)] + [(x0 + L * (.2 + .6 * q / 16), y - hh * 1.6 + hh * .5 * math.sin(math.pi * q / 16)) for q in range(17)] +
           [(x0 + L * .8, y - 60)], SNOW_SH, ink=False)


def snowman(g, x, y, s):
    for (dy, r) in ((.75, .8), (1.75, .6), (2.55, .42)):
        g.disc(x, y + dy * s, r * s, SNOW)
    g.rect(x - .5 * s, y + 2.88 * s, x + .5 * s, y + 2.98 * s, (24, 24, 28))       # the top hat
    g.rect(x - .3 * s, y + 2.95 * s, x + .3 * s, y + 3.55 * s, (24, 24, 28))
    g.rect(x - .3 * s, y + 3.02 * s, x + .3 * s, y + 3.12 * s, (205, 28, 40), ink=False)
    for sd in (-1, 1):
        g.disc(x + sd * .15 * s, y + 2.62 * s, .05 * s, INK, ink=False)
    g.poly([(x, y + 2.52 * s), (x + .42 * s, y + 2.47 * s), (x, y + 2.44 * s)], (240, 130, 40), lw=g.lw(.01, .8, 2.0))
    g.line([(x - .5 * s, y + 2.2 * s), (x + .5 * s, y + 2.2 * s)], (205, 28, 40), .16 * s)                # scarf
    g.line([(x + .3 * s, y + 2.2 * s), (x + .42 * s, y + 1.75 * s)], (205, 28, 40), .14 * s)
    for dy in (1.95, 1.65, 1.35):
        g.disc(x, y + dy * s, .06 * s, INK, ink=False)
    for sd in (-1, 1):                                                              # stick arms
        g.line([(x + sd * .55 * s, y + 1.85 * s), (x + sd * 1.25 * s, y + 2.35 * s)], (110, 76, 46), .06 * s, ink=False)


def monument(g, x, y, k=1.0):
    g.rect(x - 3.0 * k, y, x + 3.0 * k, y + 3.0 * k, (14, 14, 14), seed=600, rough_amt=.04)
    logo(g, x, y + 1.72 * k, 2.05 * k)
    g.rect(x - 3.3 * k, y - .2 * k, x + 3.3 * k, y + .35 * k, (60, 66, 74))
    g.poly([(x - 3.1 * k, y + 2.95 * k), (x - 2.0 * k, y + 3.25 * k), (x, y + 3.15 * k), (x + 2.2 * k, y + 3.3 * k), (x + 3.1 * k, y + 2.95 * k)], SNOW,
           lw=g.lw(.012, .9, 2.4))


NEAR_Z = -12.0


def wings(img, c, t):
    """Wings either side, much nearer than the building, at the bottom corners of the opening frame: they rise and
    slide out of the frame as the camera comes down and in, like passing them (v13 passed the monument sign, the trees
    and the snowmen). Their feet are hidden in their own snow drift, which runs off the bottom of the frame."""
    def near(g):
        c0 = Cam(0.0); k0 = c0.k(NEAR_Z)
        X = lambda sx: (sx - W / 2) / k0
        Y = lambda sy: c0.cy - (sy - H / 2) / k0
        gy = Y(1800)
        drift(g, X(-80), X(400), gy, 1)
        xmas_tree(g, X(95), gy - .3, 21.0, t)
        monument(g, X(330), gy - .2, 1.15)
        present(g, X(200), gy - .2, 2.6, 2.0, (40, 110, 200))
        present(g, X(20), gy - .2, 3.0, 2.3, (214, 30, 44))
        present(g, X(260), gy - .3, 1.8, 1.4, (240, 196, 40), (205, 28, 40))
        gy2 = Y(1820)
        drift(g, X(690), X(1160), gy2, 2)
        xmas_tree(g, X(1010), gy2 - .3, 18.0, t + 1)
        snowman(g, X(800), gy2 - .4, 3.0)
        present(g, X(905), gy2 - .3, 2.4, 1.8, (90, 200, 110), (205, 28, 40))
        present(g, X(1065), gy2 - .3, 2.8, 2.0, (40, 110, 200))
    piece(img, 'the near wings', 2.0, build=near, cam_=c, Z=NEAR_Z)


# ---------------------------------------------------------------- snow falling (three depths, continuous: no pop-in)
FLAKES = [(60.0, .2, 7.5, 300.0), (-1.5, .06, 3.4, 1.0), (-4.0, .04, 3.0, .8)]   # Z, size, spacing, depth for the check


def snowfall(img, c, t, layers):
    """Each layer of flakes drawn where it belongs: the far one behind the building, the near ones in front of all."""
    for li, (Z, r, cell, depth) in enumerate(FLAKES):
        if li not in layers or Z <= c.cz + .5:
            continue
        with cover.thing(img, 'the falling snow', depth):
            _flakes(img, c, t, li, Z, r, cell)


def _flakes(img, c, t, li, Z, r, cell):
    d = ImageDraw.Draw(img, 'RGBA')
    if True:
        k = c.k(Z)
        X0, X1 = c.cx - (W / 2 + 40) / k, c.cx + (W / 2 + 40) / k
        Y0, Y1 = c.cy - (H / 2 + 40) / k, c.cy + (H / 2 + 40) / k
        fall = .55 * cell * t
        for i in range(int(math.floor(X0 / cell)), int(math.ceil(X1 / cell)) + 1):
            for j in range(int(math.floor((Y0 + fall) / cell)), int(math.ceil((Y1 + fall) / cell)) + 1):
                h = (i * 73856093) ^ (j * 19349663) ^ (li * 83492791)
                rnd = random.Random(h)
                x = (i + rnd.random()) * cell + .25 * cell * math.sin(t * .9 + rnd.random() * 6)
                y = (j + rnd.random()) * cell - fall
                sx, sy = c.pt(x, y, Z)
                rr = max(1.2, min(9.0, r * k * rnd.uniform(.7, 1.2)))
                d.ellipse((sx - rr, sy - rr, sx + rr, sy + rr), fill=(255, 255, 255, 225), outline=(200, 214, 236, 200))


# ---------------------------------------------------------------------------------------------------- people
def person(img, c, name, x, z, j, mouth, t, hat=False, extra=None):
    """v13's one route for every person (note 15), placed on the painting: feet where the painted floor is, size from
    there (eyes on the horizon), recorded for the clipping check at their depth."""
    sp = dict(HD.CAST[name]); extra = dict(extra or {}); extra.pop('head_nod', 0.0); turn = extra.pop('head_turn', 0.0)
    sp.update(extra)
    if mouth:
        sp['mouth'] = mouth
    if 'kit_face' in sp and sp['kit_face'].get('lip'):
        sp.setdefault('lips', True); sp.setdefault('lip_c', sp['kit_face']['lip'])
    u, v = ground(x, z)
    sx, sy = c.pt(u, v)
    ppm = c.ppu * scale_at(z)
    s = HD.V.M_PER_UNIT * sp['height'] / 1.75 * ppm
    sway = j.pop('_sway', 0.0)
    if hat:
        j = dict(j); j['head_props'] = list(j.get('head_props', [])) + [HD.santa_prop(6 * math.sin(t * 9))]
    with cover.person(img, name, D0 - z):
        HD.shadow(img, sx, sy, 0.7 * ppm * .5)
        sr = max(s, 0.3)
        W2, H2 = int(1500 * sr) + 40, int(1700 * sr) + 40; fx, fy = W2 // 2, int(1550 * sr)
        tile = Image.new("RGBA", (W2, H2), (0, 0, 0, 0))
        rec, cover.REC[0] = cover.REC[0], None    # drawn on its own sheet: the check records the person as pasted
        try:                                       # into the frame (one layer at their depth), never the sheet's
            HD.V_.person(tile, HD.CAM2, fx, fy - 928 * sr, sr, sp, t, 0.0, j, head_yaw=turn)   # own positions
        finally:
            cover.REC[0] = rec
        if sway:
            tile = tile.rotate(sway, resample=Image.BICUBIC, center=(fx, fy))
        if sr > s:
            kk = s / sr; tile = tile.resize((max(1, int(tile.width * kk)), max(1, int(tile.height * kk))), Image.LANCZOS); fx, fy = fx * kk, fy * kk
        img.alpha_composite(tile, (int(round(sx - fx)), int(round(sy - fy))))


def cast_items(t):
    """Everyone at t, as v13 places and poses them: (z, draw args)."""
    out = []
    for idx, (name, x, z, mir) in enumerate(HD.DANCERS):
        watch = HD.WATCH.get(name, 0) * 28 * HD.AS.ease(min(1, max(0, (t - 7.3) / .5))) * (1 - HD.AS.ease(min(1, max(0, (t - 9.4) / .6))))
        face = dict(HD.AS.feeling('proud', HD.SMILE[name]), blink=1.0 if ((t + idx * .7) % 3.4) < .12 else 0.0,
                    head_turn=8 * math.sin(t * 1.1 + idx) + watch)
        out.append((z, (name, x, z, HD.dancer_pose(HD.CAST[name], name, t, mir, idx % 3), 'v:etc', t, False, face)))
    h = HD.huang_state(t)
    if h:
        x, z, j, m, ex = h
        out.append((z, ('huang', x, z, j, m, t, True, ex)))
    return sorted(out, key=lambda a: a[0])


# ---------------------------------------------------------------------------------------------------- frame
def picture(t):
    """The frame without the title and sing-along words (the checks read the clean picture)."""
    c = Cam(t)
    img = Image.new('RGBA', (W, H), SKY + (255,))
    clouds(img, c)
    far_layer(img, c)
    towers(img, c)
    snowfall(img, c, t, (0,))
    forecourt(img, c, t)
    building(img, c, t)
    lobby(img, c, t)
    doors(img, c, t)
    frontage(img, c, t)
    porch(img, c, t)
    for z, args in cast_items(t):
        person(img, c, *args[:5], args[5], hat=args[6], extra=args[7])
    wings(img, c, t)
    snowfall(img, c, t, (1, 2))
    return img.convert('RGB')


def frame_image(t):
    return HD.post(picture(t), t)


# the film's handles for the usual checks (same people, same marks as v13)
NAME = 'huangderful_2d'
HAS = HD.HAS
SHOTS = HD.SHOTS
SHOT_CAST = HD.SHOT_CAST
SHOT_MARKS = HD.SHOT_MARKS
DUR = END; BLACK_AT = END
HOOK = None
people_at = HD.people_at
caption_at = HD.caption_at


def render(args):
    n, fps, outdir = args
    frame_image(n / fps).save(f'{outdir}/f{n:05d}.png')


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == 'stills':
        out = a[1]; os.makedirs(out, exist_ok=True)
        for ts in a[2:]:
            frame_image(float(ts)).save(f'{out}/t{float(ts):05.2f}.png')
        sys.exit()
    out = a[0]; os.makedirs(out, exist_ok=True)
    fps = int(a[1]) if len(a) > 1 else 30
    frames = [(n, fps, out) for n in range(int(END * fps))]
    if len(a) > 3:
        frames = [f for f in frames if int(a[2]) <= f[0] <= int(a[3])]
    from multiprocessing import Pool
    with Pool(4) as p:
        p.map(render, frames, chunksize=2)
