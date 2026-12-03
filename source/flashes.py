"""flashes: a muzzle or impact flash and a bullet's streak, at a world point through a film's 3D camera (shared kit,
tool audit stage 2, 3 Dec 2026). Lifted word for word from Prepper Minister's effects (prepper_fx.flash, tracer), with
the flat pen and camera they drew through (burnham.Pen, burnham.Cam at the full-size scale, SS 2), so Milburn's forest
loads no old film. They draw at the full-size picture's scale, as before; a film drawing at another scale passes its
own pen (pen=). Kittest flashes_same_as_prepper: the same pixels.
"""
import math

import numpy as np
from PIL import ImageDraw

INK = (24, 20, 22)
W, H, SS = 1080, 1920, 2


class Cam:
    """World units are output pixels (1080 x 1920) at zoom 1; (cx, cy) is the world point at frame centre."""
    def __init__(self, z=1.0, cx=W / 2, cy=H / 2):
        self.z, self.cx, self.cy, self.s = z, cx, cy, z

    def P(self, x, y):
        return ((x - self.cx) * self.z + W / 2) * SS, ((y - self.cy) * self.z + H / 2) * SS

    def S(self, v):
        return v * self.z * SS


class Pen:
    """Flat fills with clean black outlines. Line widths grow more slowly than the drawing, so small
    people in a crowd keep readable outlines and close-ups do not get cartoon-heavy ones."""
    def __init__(self, img, cam):
        self.img, self.cam = img, cam
        self.d = ImageDraw.Draw(img)

    def w(self, lw):
        return max(1, int(round(lw * SS * 0.75 * max(0.25, self.cam.s) ** 0.6)))

    def poly(self, pts, fill, line=INK, lw=4):
        q = [self.cam.P(*p) for p in pts]
        if fill is not None:
            self.d.polygon(q, fill=fill)
        if line:
            self.d.line(q + [q[0]], fill=line, width=self.w(lw), joint='curve')

    def ell(self, cx, cy, rx, ry, fill, line=INK, lw=4, rot=0, n=40):
        pts = [(cx + rx * math.cos(a) * math.cos(rot) - ry * math.sin(a) * math.sin(rot),
                cy + rx * math.cos(a) * math.sin(rot) + ry * math.sin(a) * math.cos(rot))
               for a in np.linspace(0, 2 * math.pi, n, endpoint=False)]
        self.poly(pts, fill, line, lw)

    def line(self, pts, colr=INK, lw=4):
        self.d.line([self.cam.P(*p) for p in pts], fill=colr, width=self.w(lw), joint='curve')


FLAT = Cam(1.0, 540, 960)


def _pen(img):
    return Pen(img, FLAT)


COBALT, COBALT_L = (48, 112, 255), (176, 214, 255)

def flash(img, cam, at, size, seed=0, col='yellow', pen=None):
    """A hard-edged impact or muzzle flash at a world point: a lumpy, uneven flat burst of light facing us (never a
    star: Sam, 24 Oct, 'too cartoony'; stars are off-style shorthand, guides/satire.md), for one frame."""
    if cam.depth(at) < 0.2:
        return
    (X, Y), k = cam.project(at)
    rng = np.random.default_rng(seed)
    r = size * k * 0.8
    n = 13                                     # many soft, uneven lobes: a ragged blob, no points
    a0 = rng.uniform(0, 2 * math.pi)
    rad = rng.uniform(0.72, 1.0, n)
    pts = []
    for i in range(n * 3):                     # each lobe a curve between its neighbours (hand-cut, never spiky)
        f = i / 3
        i0, i1 = int(f) % n, (int(f) + 1) % n
        w = f - int(f)
        rr = rad[i0] + (rad[i1] - rad[i0]) * (3 * w * w - 2 * w * w * w) + 0.05 * math.sin(math.pi * w)
        a = a0 + 2 * math.pi * f / n
        pts.append((X + r * rr * math.cos(a), Y + r * rr * 0.92 * math.sin(a)))
    p = pen or _pen(img)
    outer, mid = ((255, 176, 60), (255, 232, 120)) if col == 'yellow' else (COBALT, COBALT_L)
    p.poly(pts, outer, INK, 1.6)
    p.poly([(X + (x - X) * 0.62, Y + (y - Y) * 0.62) for x, y in pts], mid, None)
    p.poly([(X + (x - X) * 0.3, Y + (y - Y) * 0.3) for x, y in pts], (255, 255, 244), None)

def tracer(img, cam, a, b, u, length=1.2, pen=None):
    """A bullet's streak: a short bright line part way (u, 0..1) along the path from a to b."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    L = np.linalg.norm(b - a) or 1.0
    d = (b - a) / L
    head = a + d * min(L, u * L)
    tail = head - d * min(length, u * L)
    if cam.depth(tuple(head)) < 0.2 or cam.depth(tuple(tail)) < 0.2:
        return
    p = pen or _pen(img)
    cam.line(p, [tuple(tail), tuple(head)], (255, 236, 150), 2.6)
    cam.line(p, [tuple(tail + (head - tail) * 0.6), tuple(head)], (255, 255, 240), 1.6)
