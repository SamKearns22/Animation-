#!/usr/bin/env python3
"""Dumbsday: the props, solid 3D things drawn through the real camera (held3d's way: world metres in, so a hand can
take the grip from any camera), each from its own photo (rule 100; references/props.txt):

- MJOLNIR (Steve holds it, shot 1; photo references/props/dumbsday/mjolnir-replica.jpg): a brushed-steel head, a
  block 20 x 12 x 10 cm with bevelled long edges and a raised panel on each end engraved with knotwork, a band round
  its middle; the handle 23 cm, dark brown leather wound with a silver strip in a spiral, a steel collar under the
  head, a steel pommel and the brown leather wrist strap hanging from it. Real size, drawn at real size.
- GAMBIT'S STAFF (shot 1 and 9, the line-up; photo references/props/dumbsday/gambit-staff.jpg, cut from Sam's
  trailer still): a plain bo staff 1.5 m long, 2.5 cm thick, charged: the whole rod glows hot magenta with a near-
  white core and a soft pink haze round it. Real size, drawn at real size (through Cutout, at his own scale).
- THE SHIELD (Sam Wilson, shots 1, 7, 9; photo references/props/dumbsday/shield-replica.jpg): a round dish 76 cm
  across: a red outer ring, a silver ring, a red ring, a blue middle, a silver five-pointed star in two facets per
  point (lit and shadow halves); a dark rim. Real size, drawn at real size.

    python3 source/dumbsday_props.py sheet OUT.jpg     each prop alone, close, from three angles, beside its photo
"""
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import burnham as B              # noqa: E402
import sets as S                 # noqa: E402
from ed import INK               # noqa: E402

RED, SILVER, SILVER_L, SILVER_D, BLUE = (178, 32, 40), (196, 198, 200), (226, 228, 230), (150, 152, 156), (36, 58, 132)
STEEL, STEEL_L, STEEL_D = (150, 152, 152), (188, 190, 190), (104, 106, 108)
LEATHER, LEATHER_D = (92, 64, 46), (62, 42, 30)
SHIELD_R = 0.38
HEAD = (0.20, 0.12, 0.10)
HANDLE = 0.23


def _ss(pts):
    return [(x * B.SS, y * B.SS) for x, y in pts]


def _poly(img, pts, fill, line=INK, lw=2.0):
    if len(pts) < 3:
        return
    d = ImageDraw.Draw(img)
    q = _ss(pts)
    if fill is not None:
        d.polygon(q, fill=tuple(fill))
    if line is not None:
        d.line(q + [q[0]], fill=tuple(line), width=max(1, int(round(lw * B.SS))), joint='curve')


def _unit(v):
    v = np.asarray(v, float)
    return v / (np.linalg.norm(v) or 1.0)


def _basis(normal, up):
    n = _unit(normal)
    u = _unit(np.asarray(up, float) - n * float(np.dot(up, n)))
    r = np.cross(u, n)
    return n, r, u


class Cutout:
    """The camera a held prop is drawn through so it matches the flat person holding it (19 Dec, the line-up shield
    a third too big): the kit's people are flat drawings sized by their neck-to-sole height ON SCREEN, so under a
    camera looking steeply down they come out smaller than a true 3D thing beside them (heights foreshorten, widths
    do not). The prop is drawn through the real camera, then scaled about its anchor by k, the person's own drawn
    pixels per metre over the camera's at that depth (cutout_k). A level camera gives k = 1: nothing changes."""

    def __init__(self, cam, anchor, k):
        self.cam, self.k = cam, float(k)
        self.a = cam.P(tuple(anchor))

    def P(self, q):
        x, y = self.cam.P(q)
        return (self.a[0] + (x - self.a[0]) * self.k, self.a[1] + (y - self.a[1]) * self.k)

    def project(self, q):
        _, ppm = self.cam.project(q)
        return self.P(q), ppm * self.k

    def __getattr__(self, name):
        return getattr(self.cam, name)


def cutout_k(cam, s, m_per_unit, at):
    """A flat person's drawn size against a true 3D thing at `at`: (s / m_per_unit) / (camera pixels per metre)."""
    _, ppm = cam.project(tuple(at))
    return (s / m_per_unit) / ppm if ppm else 1.0


# ------------------------------------------------------------------------------------------------ the shield
def shield(img, cam, centre, normal, up=(0, 1, 0), lw=2.2):
    """The shield at `centre` (m) facing `normal` (its front), star point towards `up`. Returns its outline points
    (world) for the checks and for a hand on its straps."""
    c = np.asarray(centre, float)
    n, r, u = _basis(normal, up)
    def ring(rad, k=48):
        return [tuple(c + (r * math.sin(a) + u * math.cos(a)) * rad) for a in np.linspace(0, 2 * math.pi, k, False)]
    front = np.dot(n, np.asarray(cam.pos) - c) > 0
    if not front:                                       # its back: the plain dish, darker, with the straps
        _poly(img, [cam.P(q) for q in ring(SHIELD_R)], (120, 120, 124), INK, lw)
        for dy in (-0.06, 0.06):
            p0, p1 = c + r * -0.12 + u * dy - n * 0.02, c + r * 0.12 + u * dy - n * 0.02
            ImageDraw.Draw(img).line(_ss([cam.P(tuple(p0)), cam.P(tuple(p1))]), fill=LEATHER_D,
                                     width=max(1, int(6 * B.SS)))
        return ring(SHIELD_R)
    rim = [cam.P(q) for q in ring(SHIELD_R + 0.008)]
    _poly(img, rim, (110, 24, 30), INK, lw)
    for rad, col in ((SHIELD_R, RED), (0.30, SILVER), (0.23, RED), (0.155, BLUE)):
        _poly(img, [cam.P(q) for q in ring(rad)], col, INK, lw * 0.7)
    # the star: five points, each split into a lit and a shadow facet (the photo)
    R0, R1 = 0.145, 0.058
    for i in range(5):
        a = 2 * math.pi * i / 5
        tip = c + (r * math.sin(a) + u * math.cos(a)) * R0 + n * 0.004
        l_ = c + (r * math.sin(a - math.pi / 5) + u * math.cos(a - math.pi / 5)) * R1 + n * 0.004
        r_ = c + (r * math.sin(a + math.pi / 5) + u * math.cos(a + math.pi / 5)) * R1 + n * 0.004
        mid = c + n * 0.012
        _poly(img, [cam.P(tuple(mid)), cam.P(tuple(l_)), cam.P(tuple(tip))], SILVER_L, None)
        _poly(img, [cam.P(tuple(mid)), cam.P(tuple(tip)), cam.P(tuple(r_))], SILVER_D, None)
    star = []
    for i in range(10):
        a = math.pi * i / 5
        rad = R0 if i % 2 == 0 else R1
        star.append(cam.P(tuple(c + (r * math.sin(a) + u * math.cos(a)) * rad + n * 0.004)))
    _poly(img, star, None, INK, lw * 0.8)
    for i in range(5):                                  # the ridge down each point
        a = 2 * math.pi * i / 5
        tip = c + (r * math.sin(a) + u * math.cos(a)) * R0
        ImageDraw.Draw(img).line(_ss([cam.P(tuple(c + n * 0.012)), cam.P(tuple(tip))]), fill=SILVER_D,
                                 width=max(1, int(round(lw * 0.5 * B.SS))))
    return ring(SHIELD_R)


# ------------------------------------------------------------------------------------------------ Gambit's staff
STAFF_L, STAFF_R = 1.5, 0.0125
STAFF_GLOW, STAFF_HOT, STAFF_CORE = (236, 70, 196), (226, 52, 178), (255, 222, 246)


def staff(img, a, b, px_per_m, lw=2.0, length=STAFF_L):
    """Gambit's charged staff on the picture: the rod runs through his two fists a and b (picture points) and on to
    its full length each side, centred between them. px_per_m: the length's pixels per metre ALONG the rod as the
    picture shows it (the fists' picture distance over their true distance: so a rod turned into depth shortens as
    his arms do). Returns the rod's two picture ends."""
    from PIL import ImageFilter
    a, b = np.asarray(a, float), np.asarray(b, float)
    mid, d = (a + b) / 2, b - a
    n = np.linalg.norm(d)
    u = d / n if n > 1e-6 else np.array([1.0, 0.0])
    px_per_m = float(np.asarray(px_per_m).ravel()[0])
    half = length / 2 * px_per_m
    e0, e1 = mid - u * half, mid + u * half
    w = max(3.0, 2 * STAFF_R * px_per_m * 1.0)
    glow = Image.new('RGBA', img.size, (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.line(_ss([tuple(e0), tuple(e1)]), fill=STAFF_GLOW + (150,), width=max(1, int(round(w * 5 * B.SS))))
    glow = glow.filter(ImageFilter.GaussianBlur(w * 2.2 * B.SS))
    img.alpha_composite(glow)
    d_ = ImageDraw.Draw(img)
    d_.line(_ss([tuple(e0), tuple(e1)]), fill=(150, 24, 110), width=max(1, int(round((w + lw * 1.2) * B.SS))))
    d_.line(_ss([tuple(e0), tuple(e1)]), fill=STAFF_HOT, width=max(1, int(round(w * B.SS))))
    d_.line(_ss([tuple(e0 + u * w), tuple(e1 - u * w)]), fill=STAFF_CORE, width=max(1, int(round(w * 0.4 * B.SS))))
    return tuple(e0), tuple(e1)


# ------------------------------------------------------------------------------------------------ Mjolnir
def _box_faces(c, ax, sz):
    """The six faces of a box (centre c, axes ax = (x, y, z) unit vectors, sizes sz), each (corners, normal)."""
    hx, hy, hz = [np.asarray(a, float) * s / 2 for a, s in zip(ax, sz)]
    P = lambda i, j, k: c + hx * i + hy * j + hz * k
    return [([P(1, -1, -1), P(1, 1, -1), P(1, 1, 1), P(1, -1, 1)], ax[0]),
            ([P(-1, -1, -1), P(-1, -1, 1), P(-1, 1, 1), P(-1, 1, -1)], -np.asarray(ax[0])),
            ([P(-1, 1, -1), P(-1, 1, 1), P(1, 1, 1), P(1, 1, -1)], ax[1]),
            ([P(-1, -1, -1), P(1, -1, -1), P(1, -1, 1), P(-1, -1, 1)], -np.asarray(ax[1])),
            ([P(-1, -1, 1), P(1, -1, 1), P(1, 1, 1), P(-1, 1, 1)], ax[2]),
            ([P(-1, -1, -1), P(-1, 1, -1), P(1, 1, -1), P(1, -1, -1)], -np.asarray(ax[2]))]


def _cyl(img, cam, a, b, r0, r1, col, lw, k=14):
    a, b = np.asarray(a, float), np.asarray(b, float)
    d = _unit(b - a)
    ref = np.array([0, 0, 1.0]) if abs(d[2]) < 0.9 else np.array([1.0, 0, 0])
    u = _unit(np.cross(d, ref))
    v = np.cross(d, u)
    pts = []
    for cen, r in ((a, r0), (b, r1)):
        for t in np.linspace(0, 2 * math.pi, k, False):
            pts.append(cam.P(tuple(cen + (u * math.cos(t) + v * math.sin(t)) * r)))
    from dumbsday_sentinel import _hull
    _poly(img, _hull(pts), col, INK, lw)


def mjolnir(img, cam, grip, shaft=(0, 1, 0), face=(1, 0, 0), lw=2.0, light=(-0.4, 0.8, -0.4)):
    """Mjolnir held at `grip` (the handle's middle, m), the handle running along `shaft` towards the head, the head's
    long axis along `face`. Returns the world points of its head and pommel (for the checks and the glow)."""
    g = np.asarray(grip, float)
    sd = _unit(shaft)
    fd = _unit(np.asarray(face, float) - sd * float(np.dot(face, sd)))
    dd = np.cross(fd, sd)
    head_c = g + sd * (HANDLE / 2 + HEAD[1] / 2 + 0.01)
    pommel = g - sd * (HANDLE / 2 + 0.015)
    L = _unit(light)
    def draw_head():
        faces = _box_faces(head_c, (fd, sd, dd), HEAD)
        seen = [(cs, n) for cs, n in faces if np.dot(n, np.asarray(cam.pos) - np.mean(cs, axis=0)) > 0]
        for cs, n in seen:
            lit = float(np.dot(n, L))
            col = STEEL_L if lit > 0.3 else STEEL if lit > -0.2 else STEEL_D
            q = [cam.P(tuple(p)) for p in cs]
            _poly(img, q, col, INK, lw)
            is_end = abs(float(np.dot(n, fd))) > 0.9
            cen = np.mean(cs, axis=0)
            if is_end:                                   # the end panel with knotwork (the photo): a raised panel
                inner = [cam.P(tuple(cen + (p - cen) * 0.74)) for p in cs]
                _poly(img, inner, STEEL_D, INK, lw * 0.6)
                for i in range(4):                           # interlaced loops: an X and a diamond, engraved
                    p0, p1 = cs[i], cs[(i + 2) % 4]
                    a_, b_ = cen + (p0 - cen) * 0.6, cen + (p1 - cen) * 0.6
                    ImageDraw.Draw(img).line(_ss([cam.P(tuple(a_)), cam.P(tuple(b_))]), fill=STEEL_L,
                                             width=max(1, int(round(lw * 0.5 * B.SS))))
                dia = [cam.P(tuple(cen + ((cs[i] + cs[(i + 1) % 4]) / 2 - cen) * 0.5)) for i in range(4)]
                _poly(img, dia, None, STEEL_L, lw * 0.5)
            elif abs(float(np.dot(n, sd))) < 0.9:        # a long side: a groove near each end (the photo)
                e = np.cross(n, fd)
                for sgn in (-1, 1):
                    m = cen + fd * sgn * HEAD[0] * 0.36
                    ext = HEAD[1] / 2 * 0.8 if abs(float(np.dot(e, sd))) > 0.5 else HEAD[2] / 2 * 0.8
                    ImageDraw.Draw(img).line(_ss([cam.P(tuple(m + e * ext)), cam.P(tuple(m - e * ext))]),
                                             fill=INK, width=max(1, int(round(lw * 0.8 * B.SS))))
                    m2 = m + fd * -sgn * 0.004
                    ImageDraw.Draw(img).line(_ss([cam.P(tuple(m2 + e * ext)), cam.P(tuple(m2 - e * ext))]),
                                             fill=STEEL_L, width=max(1, int(round(lw * 0.6 * B.SS))))
    def draw_handle():
        top = head_c - sd * HEAD[1] / 2
        _cyl(img, cam, pommel, top, 0.019, 0.018, LEATHER, lw)
        _cyl(img, cam, top - sd * 0.025, top, 0.022, 0.022, STEEL, lw)          # the collar under the head
        for k in range(7):                                                      # the silver spiral strip
            t0 = HANDLE * (0.08 + k * 0.125)
            a = pommel + sd * t0
            p0 = cam.P(tuple(a + dd * 0.019 - fd * 0.01))
            p1 = cam.P(tuple(a + sd * 0.03 - dd * 0.019 + fd * 0.01))
            ImageDraw.Draw(img).line(_ss([p0, p1]), fill=SILVER_L, width=max(1, int(round(lw * 1.3 * B.SS))))
        _cyl(img, cam, pommel - sd * 0.02, pommel + sd * 0.01, 0.024, 0.022, STEEL, lw)   # the pommel
    def draw_strap():
        a = pommel - sd * 0.02                           # a flat leather loop, 2.5 cm wide, hanging from the pommel
        path = [a + fd * 0.008, a - sd * 0.08 + fd * 0.035, a - sd * 0.16 + fd * 0.015, a - sd * 0.165 - fd * 0.01,
                a - sd * 0.09 - fd * 0.03, a - fd * 0.008]
        q = [cam.P(tuple(p)) for p in path]
        (_, _), ppm = cam.project(tuple(a))
        w = max(2.0, 0.022 * ppm)
        d = ImageDraw.Draw(img)
        d.line(_ss(q), fill=INK, width=max(1, int(round((w + 2 * lw * 0.7) * B.SS))), joint='curve')
        d.line(_ss(q), fill=LEATHER_D, width=max(1, int(round(w * B.SS))), joint='curve')

    head_far = np.dot(head_c - np.asarray(cam.pos), np.asarray(cam.f)) > np.dot(g - np.asarray(cam.pos), np.asarray(cam.f))
    draw_strap()
    if head_far:
        draw_head()
        draw_handle()
    else:
        draw_handle()
        draw_head()
    return [head_c, pommel]


# ------------------------------------------------------------------------------------------------ the sheet
def sheet(out):
    """Each prop alone, close, at three angles, beside its photo (rule 100)."""
    import body
    B.SS = body.SS = 1
    tiles = []
    for yaw in (0, 35, 70):
        im = Image.new('RGB', (600, 600), (176, 170, 160))
        a = math.radians(yaw)
        cam = S.Cam((math.sin(a) * 1.4, 0.15, math.cos(a) * 1.4), (0, 0, 0), focal=900.0)
        cam.shake = (-240, -660)
        shield(im, cam, (0, 0, 0), (0, 0, 1))
        tiles.append(im)
    for yaw in (0, 35, 70):
        im = Image.new('RGB', (600, 600), (176, 170, 160))
        a = math.radians(yaw)
        cam = S.Cam((math.sin(a) * 0.9, 0.12, math.cos(a) * 0.9), (0, 0.06, 0), focal=900.0)
        cam.shake = (-240, -660)
        mjolnir(im, cam, (0, -0.05, 0), (0, 1, 0), (1, 0, 0))
        tiles.append(im)
    refs = [Image.open(os.path.join(HERE, '..', 'references', 'props', 'dumbsday', n)).convert('RGB')
            for n in ('shield-replica.jpg', 'mjolnir-replica.jpg')]
    refs = [r.resize((int(r.width * 600 / r.height), 600)) for r in refs]
    W = max(600 * 3 + refs[0].width, 600 * 3 + refs[1].width) + 60
    sh = Image.new('RGB', (W, 1220), (255, 255, 255))
    for i, t in enumerate(tiles):
        sh.paste(t, ((i % 3) * 610, (i // 3) * 620))
    sh.paste(refs[0], (1840, 0))
    sh.paste(refs[1], (1840, 620))
    sh.save(out, quality=90)


if __name__ == '__main__':
    if len(sys.argv) >= 3 and sys.argv[1] == 'sheet':
        sheet(sys.argv[2])
    else:
        print(__doc__)
