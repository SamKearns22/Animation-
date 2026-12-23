#!/usr/bin/env python3
"""MAP  people_christmas: Christmas and winter clothes for the people kit (The Patriot Christmas Special, 23 Dec), drawn
from references/patriot-christmas/ (santa/, elf/). People-file extras, each in every view the kit wraps:

  TORSO  santa suit (white fur front, collar and hem, black belt, gold buckle), elf tunic (red and green halves swapped
         below the belt, pointed collar edged gold, jagged hem, name badge), puffer (quilted, zip), parka (fur-edged
         hood lying back, zip flap, pockets), overcoat (wide lapels, buttons), winter scarf (wound round, two ends; sp['scarf_c'])
  ARM    fur cuffs, elf sleeves (jagged end, black top showing below)
  HAT    santa hat (santa_hat.py's), elf hat (pointed, jagged brim, bell), bobble hat (rib cuff, pompom; sp['hat_c'])
  SHOES  shoe_style 'santa boot' (black shaft up the shin, white fur over its top), 'elf shoe' (curled toe, bell,
         striped tights up the leg): views_b.shoe calls SHOES
  beard  santa_beard: facehouse's beard style 'santa' (`beard: santa C`): full and white to the breastbone, the moustache
         parted over the mouth, the lips drawn after it, so his talking mouth is never hidden

Map: helpers 28 | santa 55 | elf 125 | coats 200 | arms 265 | hats 300 | shoes 365 | beard 425
"""
import math

import numpy as np

import people_parts as PP
import turnhead as TH
from ink import INK, curve, open_curve
from people_work import _outline, _inside

B, V = PP.B, PP.V
FUR, FUR_D = (250, 250, 248), (206, 210, 216)
RED, GREEN = (200, 30, 40), (34, 122, 66)
GOLD, GOLD_D = (228, 180, 66), (168, 120, 36)
BLACK = (28, 26, 30)
dk = lambda c, k=0.72: tuple(max(0, min(255, int(v * k))) for v in c)   # noqa: E731
lt = lambda c, d=30: tuple(min(255, int(v + d)) for v in c)              # noqa: E731


# ================================================================================================ helpers
def _puffed(a, b, amp, step=24.0, side=1):
    """Points from a to b with soft scallops bulging to `side`: a fur edge."""
    n = max(1, int(round(math.dist(a, b) / step)))
    ux, uy = (b[0] - a[0]) / n, (b[1] - a[1]) / n
    L = math.hypot(ux, uy) or 1.0
    nx, ny = -uy / L * side, ux / L * side
    out = []
    for i in range(n):
        for v in (0.0, 0.25, 0.5, 0.75):
            h = amp * math.sin(math.pi * v)
            out.append((a[0] + ux * (i + v) + nx * h, a[1] + uy * (i + v) + ny * h))
    return out + [b]


def fur(p, a, b, w0, w1=None, amp=4.0, lw=2.0):
    """A band of white fur from a to b, half widths w0 to w1, both long edges scalloped."""
    w1 = w0 if w1 is None else w1
    L = math.dist(a, b) or 1.0
    nx, ny = -(b[1] - a[1]) / L, (b[0] - a[0]) / L
    A0, A1 = (a[0] + nx * w0, a[1] + ny * w0), (b[0] + nx * w1, b[1] + ny * w1)
    B0, B1 = (a[0] - nx * w0, a[1] - ny * w0), (b[0] - nx * w1, b[1] - ny * w1)
    p.poly(_puffed(A0, A1, amp) + _puffed(B1, B0, amp), FUR, INK, lw)


def _band(p, edge, y0, y1, col, lw=1.8, grow=0.0, n=9):
    """A band round the body between two heights, following its sides."""
    top = [((-1 + 2 * k / n) * (edge(y0) + grow), y0 + 7 * (1 - (-1 + 2 * k / n) ** 2)) for k in range(n + 1)]
    low = [((-1 + 2 * k / n) * (edge(y1) + grow), y1 + 7 * (1 - (-1 + 2 * k / n) ** 2)) for k in range(n + 1)]
    p.poly(top + low[::-1], col, INK, lw)
    return top, low


# ================================================================================================ Santa's suit
def _santa_belt_hem(p, edge, bottom, back=False):
    y = bottom * 0.735
    _band(p, edge, y, y + 46, BLACK, 2.0, 1.0)
    if not back:
        p.poly([(-40, y - 3), (40, y - 3), (40, y + 60), (-40, y + 60)], GOLD, INK, 2.0)
        p.poly([(-25, y + 11), (25, y + 11), (25, y + 46), (-25, y + 46)], BLACK, INK, 1.6)
        p.poly([(-4, y + 11), (4, y + 11), (4, y + 34), (-4, y + 34)], GOLD, INK, 1.2)
    n = 12
    e = edge(bottom - 24) + 5
    low = [(-e + 2 * e * k / n, bottom + 8) for k in range(n + 1)]
    pts = _puffed((-e, bottom - 42), (e, bottom - 42), -5, 26) + [(e + 5, bottom - 16)] + _puffed(low[-1], low[0], -5, 26) + [(-e - 5, bottom - 16)]
    p.poly(pts, FUR, INK, 2.0)


def santa_suit(img, p, sp, t):
    """The front: deep fur collar, fur down the opening, a fold each side of the belly, belt, buckle, fur hem."""
    sw, bottom, out, edge = _outline(sp)
    col = tuple(sp.get('jacket', RED))
    fur(p, (0, 34), (0, bottom - 30), 31, 36, 5)
    for sg in (-1, 1):
        p.line(open_curve([(sg * edge(300) * .8, bottom * .66), (sg * edge(300) * .62, bottom * .7), (sg * 60, bottom * .72)], 3), dk(col, .62), 2.0)
        p.line(open_curve([(sg * edge(120) * .74, 120), (sg * edge(180) * .7, 180), (sg * edge(200) * .74, 230)], 3), dk(col, .62), 1.8)
    _santa_belt_hem(p, edge, bottom)
    ax = min(118.0, sw * .68)
    pts = curve([(-34, -10), (-ax * .7, -8), (-ax, 14), (-ax * .82, 62), (-34, 88), (0, 82), (34, 88), (ax * .82, 62), (ax, 14), (ax * .7, -8), (34, -10), (0, 6)], 4)
    p.poly(pts, FUR, INK, 2.0)


def santa_back(img, p, sp, t):
    sw, bottom, out, edge = _outline(sp)
    p.line([(0, 70), (0, bottom * .73)], dk(tuple(sp.get('jacket', RED)), .7), 1.6)
    _santa_belt_hem(p, edge, bottom, back=True)
    ax = min(112.0, sw * .66)
    p.poly(curve([(-ax * .6, -14), (0, -22), (ax * .6, -14), (ax, 16), (ax * .7, 56), (0, 70), (-ax * .7, 56), (-ax, 16)], 4), FUR, INK, 2.0)


# ================================================================================================ the elf
def _half(edge, y0, y1, sg, grow=0.0, n=8):
    ys = [y0 + (y1 - y0) * k / n for k in range(n + 1)]
    return [(0, y0)] + [(sg * (edge(y) + grow), y) for y in ys] + [(0, y1)]


def _elf_halves(p, out, edge, bottom, red_side):
    y = bottom * .66
    p.poly(_inside(out, edge, [(0, 0)] + [(red_side * (edge(max(q, 41)) - .5), q) for q in (0, 14, 40, 90, 160, 230, y)] + [(0, y)]), RED, None)
    p.line([(0, 30), (0, y)], INK, 1.8)
    drop, n = 34, 4
    for sg, col in ((red_side, GREEN), (-red_side, RED)):               # the skirt, colours swapped, a jagged hem
        e0, e1 = edge(y), edge(bottom - 2) + 12
        pts = [(0, y), (sg * e0, y), (sg * e1, bottom + 4)]
        for k in range(n):
            x0 = e1 * (1 - k / n)
            x1 = e1 * (1 - (k + 1) / n)
            pts += [(sg * (x0 * .72 + x1 * .28), bottom + drop), (sg * x1, bottom + 2)]
        p.poly(pts, col, INK, 2.0)
    _band(p, edge, y - 14, y + 18, BLACK, 1.8, 1.0)


def _points(p, side, col, far=132.0):
    """Half a jester collar: three long points lying over one shoulder, a gold edge."""
    raw = [(4, 6), (34, -8), (62, -6), (far, 26), (far * .8, 40), (far * .86, 92), (far * .56, 70), (far * .38, 122), (18, 74), (2, 86)]
    pts = [(side * x, y) for x, y in raw]
    p.poly(pts, GOLD, INK, 2.0)
    cx, cy = side * 44, 38
    p.poly([(cx + (x - cx) * .84, cy + (y - cy) * .84) for x, y in pts], col, GOLD_D, 1.0)


def elf_tunic(img, p, sp, t):
    sw, bottom, out, edge = _outline(sp)
    _elf_halves(p, out, edge, bottom, 1)
    y = bottom * .66
    p.poly([(-22, y - 18), (22, y - 18), (22, y + 26), (-22, y + 26)], GOLD, INK, 1.8)
    p.poly([(-12, y - 7), (12, y - 7), (12, y + 14), (-12, y + 14)], BLACK, INK, 1.2)
    p.poly([(-30, -8), (30, -8), (24, 26), (-24, 26)], BLACK, INK, 1.8)                      # the black top at the neck
    far = min(132.0, sw * .92)
    _points(p, -1, RED, far)
    _points(p, 1, GREEN, far)
    p.poly([(-84, 140), (-30, 140), (-30, 166), (-84, 166)], (250, 250, 250), INK, 1.4)      # the name badge
    p.line([(-76, 153), (-40, 153)], (150, 156, 166), 3.0)


def elf_back(img, p, sp, t):
    sw, bottom, out, edge = _outline(sp)
    _elf_halves(p, out, edge, bottom, -1)
    far = min(132.0, sw * .92)
    _points(p, 1, RED, far)
    _points(p, -1, GREEN, far)


# ================================================================================================ winter coats
def _zip(p, col, y0, y1):
    p.line([(0, y0), (0, y1)], dk(col, .5), 3.0)
    p.poly([(-5, y0 + 4), (5, y0 + 4), (4, y0 + 22), (-4, y0 + 22)], (196, 200, 206), INK, 1.0)


def _pockets(p, edge, bottom, col):
    for sg in (-1, 1):
        x = edge(bottom - 120)
        p.line([(sg * x * .42, bottom - 150), (sg * x * .72, bottom - 92)], dk(col, .55), 3.0)


def puffer(img, p, sp, t, back=False):
    """A quilted puffer: seams across it that sag between the sides, a stand collar, a zip, a drawn-in hem."""
    sw, bottom, out, edge = _outline(sp)
    col = tuple(sp.get('jacket', (60, 80, 120)))
    y = 74
    while y < bottom - 30:
        e = edge(y) - 2
        p.line(open_curve([(-e, y - 5), (-e * .5, y + 5), (0, y + 1), (e * .5, y + 5), (e, y - 5)], 4), dk(col, .62), 2.0)
        y += 58
    if not back:
        _zip(p, col, 20, bottom - 4)
        _pockets(p, edge, bottom, col)
    p.poly(curve([(-44, -22), (0, -12 if not back else -26), (44, -22), (50, 14), (0, 28), (-50, 14)], 4), lt(col, 16), INK, 2.0)
    if not back:
        p.line([(0, -12), (0, 28)], dk(col, .5), 2.4)
    p.line([(-edge(bottom - 20) + 2, bottom - 20), (edge(bottom - 20) - 2, bottom - 20)], dk(col, .62), 2.0)


def parka(img, p, sp, t, back=False):
    """A parka: a hood edged with fur lying round the neck, a flap over the zip with poppers, big flap pockets."""
    sw, bottom, out, edge = _outline(sp)
    col = tuple(sp.get('jacket', (84, 92, 66)))
    furc = tuple(sp.get('hood_fur', (186, 162, 130)))
    if not back:
        p.poly([(-13, 26), (13, 26), (13, bottom - 4), (-13, bottom - 4)], lt(col, 10), INK, 1.6)
        for y in range(96, int(bottom) - 30, 84):
            p.ell(0, y, 5, 5, dk(col, .5), INK, 1.0)
        for sg in (-1, 1):
            x0, x1 = edge(bottom - 130) * .3, edge(bottom - 130) * .78
            p.poly([(sg * x0, bottom - 158), (sg * x1, bottom - 158), (sg * x1, bottom - 66), (sg * x0, bottom - 66)], lt(col, 8), INK, 1.6)
            p.poly([(sg * x0, bottom - 160), (sg * x1, bottom - 160), (sg * x1, bottom - 128), (sg * (x0 + x1) / 2, bottom - 118), (sg * x0, bottom - 128)], lt(col, 14), INK, 1.6)
    ax = min(104.0, sw * .68)
    o = curve([(-36, -16), (-ax * .8, -20), (-ax, 8), (-ax * .72, 44), (-26, 66), (0, 58), (26, 66), (ax * .72, 44), (ax, 8), (ax * .8, -20), (36, -16), (0, 12)], 4) if not back else \
        curve([(-ax * .8, -20), (0, -30), (ax * .8, -20), (ax, 20), (ax * .7, 96), (0, 124), (-ax * .7, 96), (-ax, 20)], 4)
    cy = 10 if not back else 40                             # real hood fur is wide and shaggy (references/garments/winter-coats, 23 Dec):
    n = len(o)                                              # tufts of uneven length all round, a few hairs lying in it
    out_ = []
    for i, (x, y) in enumerate(o):
        a, b = o[i - 1], o[(i + 1) % n]
        L = math.hypot(b[0] - a[0], b[1] - a[1]) or 1.0
        nx, ny = (b[1] - a[1]) / L, -(b[0] - a[0]) / L
        if nx * x + ny * (y - cy) < 0:
            nx, ny = -nx, -ny
        h = (6.0 + 3.0 * math.sin(i * 2.3)) if i % 2 else .5
        out_.append((x * 1.07 + nx * h, y + (y - cy) * .10 + ny * h))
    p.poly(curve(out_, 3), furc, INK, 2.0)
    for i in range(1, n, 3):
        (x, y), (u, v) = o[i], out_[i]
        p.line([(x * .86, cy + (y - cy) * .84), (u * .5 + x * .5, v * .5 + y * .5)], dk(furc, .74), 1.6)
    p.poly([(x * .70, cy + (y - cy) * .62) for x, y in o], dk(col, .8), INK, 1.4)


def overcoat(img, p, sp, t, back=False):
    """A wool overcoat: wide lapels, one row of big buttons, welt pockets."""
    sw, bottom, out, edge = _outline(sp)
    col = tuple(sp.get('jacket', (120, 92, 66)))
    if back:
        p.line([(0, 20), (0, bottom)], dk(col, .6), 1.8)
        p.poly(curve([(-60, -14), (0, -26), (60, -14), (66, 22), (0, 34), (-66, 22)], 4), lt(col, 10), INK, 2.0)
        return
    p.line([(16, 190), (16, bottom - 2)], dk(col, .5), 2.2)
    for y in range(214, int(bottom) - 40, 92):
        p.ell(-4, y, 8.5, 8.5, dk(col, .55), INK, 1.4)
    _pockets(p, edge, bottom, col)
    for sg in (-1, 1):
        p.poly([(sg * 26, -8), (sg * 62, -10), (sg * 88, 40), (sg * 74, 66), (sg * 86, 78), (sg * 6, 196), (-sg * 2, 180)], lt(col, 10), INK, 2.0)
        p.line([(sg * 88, 40), (sg * 50, 62)], INK, 1.6)


def winter_scarf(img, p, sp, t, back=False):
    """A knitted scarf wound once round the neck, two ends hanging down one side of the front, stripes and a fringe."""
    c, c2 = sp.get('scarf_c', ((150, 34, 52), (226, 206, 176)))
    if not back:
        for x0, x1, y1, tilt in ((18, 66, 306, 10), (-16, 30, 246, -4)):
            q = lambda u, y: (x0 + (x1 - x0) * u + tilt * (y - 30) / 250, y)          # noqa: E731,B023
            for k in range(6):                                                    # the fringe
                a = q(.08 + .168 * k, y1 - 2)
                p.line([a, (a[0] + 1.5 * (k % 2), y1 + 24)], dk(c, .8), 4.0)
            p.poly([q(0, 26), q(1, 26), q(1, y1), q(0, y1)], c, INK, 2.0)
            for y in (y1 - 26, y1 - 52):
                p.poly([q(.02, y), q(.98, y), q(.98, y + 13), q(.02, y + 13)], c2, None)
            for u in (.25, .5, .75):
                p.line([q(u, 60), q(u, y1 - 58)], dk(c, .8), 1.4)
    lo = 46 if not back else 34
    p.poly(curve([(-54, -44), (-20, -34), (20, -34), (54, -44), (64, -10), (50, lo - 12), (0, lo), (-50, lo - 12), (-64, -10)], 4), c, INK, 2.2)
    p.line(open_curve([(-60, -16), (-24, 4), (24, 6), (61, -8)], 4), dk(c, .66), 2.0)
    p.line(open_curve([(-50, 14), (-10, 26), (30, 22), (52, 12)], 4), dk(c, .72), 1.6)


# ================================================================================================ arms
def _along(a, b, u):
    return (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u)


def fur_cuffs(p, sh, el, wr, w, side, sp):
    if math.dist(el, wr) < 30:
        return
    fur(p, _along(el, wr, .76), _along(el, wr, 1.0), w * 1.16, w * 1.16, 3.5)


def _sleeve_path(sh, el, wr, u0, step=5.0):
    """The middle of the sleeve from u0 of the upper arm to the wrist, its elbow rounded; with the way across it at each point."""
    import numpy as np
    a = _along(sh, el, u0)
    raw = []
    for p0, p1 in ((a, el), (el, wr)):
        k = max(1, int(math.dist(p0, p1) / step))
        raw += [_along(p0, p1, i / k) for i in range(k)]
    raw = np.array(raw + [wr], float)
    m = min(6, max(0, len(raw) // 4))
    if m:
        pad = np.concatenate([raw[:1] * 2 - raw[1:m + 1][::-1], raw, raw[-1:] * 2 - raw[-m - 1:-1][::-1]])
        raw = np.array([pad[i:i + 2 * m + 1].mean(0) for i in range(len(raw))])
    d = np.gradient(raw, axis=0)
    d /= np.maximum(np.hypot(d[:, 0], d[:, 1]), 1e-6)[:, None]
    return raw, np.stack([-d[:, 1], d[:, 0]], 1)


def _coat_colour(sp):
    return V.sleeve_colour(sp, None) if hasattr(V, 'sleeve_colour') else tuple(sp.get('jacket', (60, 80, 120)))


def puffer_sleeve(p, sh, el, wr, w, side, sp):
    """A puffer's sleeve is quilted like its body: padded rings down the arm, fatter than a plain sleeve, an elastic cuff (the photo
    references/garments/winter-coats/6-puffer-back.jpg; before, 23 Dec, the sleeves were smooth and read as a thin jacket)."""
    if math.dist(sh, el) + math.dist(el, wr) < 70:
        return
    q, nv = _sleeve_path(sh, el, wr, .30)
    n = len(q)
    if n < 8:
        return
    rings = max(2, round(5.0 * n / 46))
    col = _coat_colour(sp)
    end = n - max(2, round(14 / 5))
    half = []
    for i in range(end):
        v = i / (end - 1) * rings
        puff = abs(math.sin(math.pi * v)) ** .6
        half.append(w * (1.0 + .06 * min(1.0, i / 6) - .10 * i / end + .20 * puff * min(1.0, i / 6)))
    import numpy as np
    way = np.unwrap(np.arctan2(nv[:, 1], nv[:, 0]))
    bend = np.convolve(np.gradient(way), np.ones(5) / 5, mode='same') / np.maximum(1e-6, np.hypot(*np.gradient(q, axis=0).T))
    inner = lambda i, sg: min(half[i], .92 / (sg * bend[i])) if sg * bend[i] > 1e-6 else half[i]     # inside the elbow the rings press flat  # noqa: E731
    A = [tuple(q[i] + nv[i] * inner(i, 1)) for i in range(end)]
    Z = [tuple(q[i] - nv[i] * inner(i, -1)) for i in range(end)]
    cuff = [tuple(q[end - 2] + nv[end - 2] * w * .86), tuple(q[-1] + nv[-1] * w * .82), tuple(q[-1] - nv[-1] * w * .82), tuple(q[end - 2] - nv[end - 2] * w * .86)]
    p.ell(*q[-1], w * .84, w * .84, dk(col, .74), INK, 2.0)   # over the plain sleeve's round end, under the hand
    p.poly(cuff, dk(col, .74), INK, 2.0)
    cut = [min(end - 1, round(k / rings * (end - 1))) for k in range(rings + 1)]
    for k, (i, m) in enumerate(zip(cut, cut[1:])):          # ring by ring, shoulder to wrist: a nearer ring covers the last one, so a
        seam = []                                           # bent elbow never tangles its own outline
        for at in (i, m):
            d = q[min(end - 1, at + 1)] - q[max(0, at - 1)]
            seam.append(open_curve([A[at], tuple(q[at] + d / (math.hypot(*d) or 1.0) * 5), Z[at]], 4))
        p.poly(A[i:m + 1] + seam[1] + Z[i:m + 1][::-1] + seam[0][::-1], col, None)
        for e in (A, Z):
            p.line(e[i:m + 1], INK, 2.4)
        if k:
            p.line(seam[0], dk(col, .62), 2.0)
    p.line(seam[1], INK, 2.0)


def coat_cuff(p, sh, el, wr, w, side, sp):
    """A winter coat's sleeve end: a turned edge and a strap with a button, on the sleeve as it is (never wider than it)."""
    L = math.dist(el, wr)
    if L < 95:                                              # pointing at us: the hand covers it
        return
    col = _coat_colour(sp)
    nx, ny = -(wr[1] - el[1]) / L, (wr[0] - el[0]) / L
    at = lambda u, h: (el[0] + (wr[0] - el[0]) * u + nx * h, el[1] + (wr[1] - el[1]) * u + ny * h)          # noqa: E731
    p.line([at(.80, w * .66), at(.80, -w * .66)], dk(col, .6), 2.0)
    p.ell(*at(.89, w * .30), 5, 5, dk(col, .5), INK, 1.0)


SLEEVE = {'puffer': puffer_sleeve, 'parka': coat_cuff, 'overcoat': coat_cuff}      # a coat's own sleeves (people.arm_pieces)


def elf_sleeves(p, sh, el, wr, w, side, sp):
    """The tunic's sleeve ends in points above the wrist; the staff member's own black top shows below."""
    n = math.dist(el, wr) or 1.0
    ux, uy = (wr[0] - el[0]) / n, (wr[1] - el[1]) / n
    nx, ny = -uy, ux
    at = lambda u, s: (el[0] + ux * n * u + nx * w * s, el[1] + uy * n * u + ny * w * s)   # noqa: E731
    p.poly(curve([at(.3, 1.0), at(.9, .9), at(1.0, .88), at(1.0 + w * .8 / n, .5), at(1.0 + w * .8 / n, -.5), at(1.0, -.88), at(.9, -.9), at(.3, -1.0)], 3), BLACK, INK, 1.8)   # over the sleeve's round end
    col = GREEN if side == 'R' else RED
    p.poly([at(.12, 1.18), at(.44, 1.36), at(.36, .7), at(.54, .34), at(.38, 0), at(.54, -.34), at(.36, -.7), at(.44, -1.36), at(.12, -1.18)], col, INK, 1.8)


# ================================================================================================ hats
def _box(sp, view):
    from people_hats import head_box                  # measured bare: a hat measuring the head it sits on would loop
    return head_box(dict(sp, kit_extras=[e for e in sp.get('kit_extras', ()) if e not in HAT]), view)


def elf_hat(p, view, sp, hx, hy):
    """A pointed felt hat, red, its tip flopping to her left with a gold bell; a green brim cut in points."""
    l, r, t = _box(sp, view)
    H, w = -t, r - l
    m = -1.0 if view in ('side', 'three_back', 'back') else 1.0
    brow, top, cx = hy + t + .4 * H, hy + t, hx + (l + r) / 2
    raw = [(-.5, brow), (-.5, top + .1 * H), (-.2, top - .42 * H), (.2, top - .68 * H), (.6, top - .5 * H), (.82, top - .06 * H),
           (.66, top - .14 * H), (.5, top - .3 * H), (.5, top + .1 * H), (.5, brow)]
    cone = curve([(cx + u * w * m, y_) for u, y_ in raw], 4)
    p.poly(cone, RED, INK, 2.4)
    p.line(open_curve([(cx + w * .02 * m, top - .38 * H), (cx + w * .24 * m, top - .4 * H), (cx + w * .42 * m, top - .26 * H)], 3), dk(RED, .7), 1.8)
    p.ell(cx + w * .82 * m, top + .03 * H, w * .085, w * .085, GOLD, INK, 1.8)
    p.line([(cx + w * .77 * m, top + .05 * H), (cx + w * .87 * m, top + .05 * H)], INK, 1.4)
    n, lo, hi = 6, [], []
    for k in range(2 * n + 1):
        u = -1 + k / n
        dip = .1 * H * (1 - u * u)
        hi.append((cx + u * w * .59, brow - (.52 * H if k % 2 else .2 * H) + dip))
        lo.append((cx + u * w * .59, brow + dip))
    p.poly(hi + lo[::-1], GREEN, INK, 2.0)
    p.line(lo, GOLD, 3.2)


def bobble_hat(p, view, sp, hx, hy):
    """A knitted hat: a round crown, a ribbed turned-up cuff the widest part of it, knit stripes and a pompom."""
    l, r, t = _box(sp, view)
    H, w, cx = -t, r - l, hx + (l + r) / 2
    col, cuff = sp.get('hat_c', ((62, 92, 138), (44, 68, 106)))
    top, brow, e = hy + t - .10 * H, hy + t + .56 * H, w * .5
    o = {'three': .05, 'three_back': -.05, 'side': -.02}.get(view, 0.0) * w
    p.poly(curve([(cx - e * .98, brow - 6), (cx - e * 1.0, top + .34 * H), (cx - e * .70 + o * .6, top + .09 * H), (cx + o, top), (cx + e * .70 + o * .6, top + .09 * H), (cx + e * 1.0, top + .34 * H), (cx + e * .98, brow - 6)], 4), col, INK, 2.4)
    for u in (-.6, -.2, .2, .6):                       # the knit's ribs running up to the crown
        p.line(open_curve([(cx + u * e, brow - .2 * H), (cx + u * e * .93 + o * .3, top + .26 * H), (cx + u * e * .5 + o * .8, top + .09 * H)], 3), dk(col, .78), 1.6)
    n, d = 8, lambda u: .035 * H * (1 - u * u)         # the cuff dips a little at the front
    E = e * 1.05
    hi = [(cx + E * u, brow - .20 * H + d(u)) for u in np.linspace(-1, 1, n + 1)]
    lo = [(cx + E * u, brow + .05 * H + d(u)) for u in np.linspace(1, -1, n + 1)]
    p.poly(hi + lo, cuff, INK, 2.2)
    for u in np.linspace(-.86, .86, 9):
        p.line([(cx + E * u, brow - .18 * H + d(u)), (cx + E * u, brow + .03 * H + d(u))], dk(cuff, .76), 1.5)
    c = tuple(sp.get('pom_c', (240, 236, 226)))
    x, y, R = cx + o, top - .10 * H, w * .15
    _loose(p, x, y).poly(curve([(x + R * (1 + .10 * (k % 2)) * math.cos(k * math.pi / 9), y + R * (1 + .10 * (k % 2)) * math.sin(k * math.pi / 9)) for k in range(18)], 2), c, INK, 2.0)


def santa_cap(p, view, sp, hx, hy):
    """Santa's hat in this film's line: a soft red crown flopping over his left (behind the head side on), a pompom, a
    thick white fur band sitting at the hairline, so his white brows and eyes stay clear (references: santa/01, 04)."""
    m = -1.0 if view in ('side', 'three_back', 'back') else 1.0
    w = {'side': 113.0, 'three': 104.0, 'three_back': 106.0}.get(view, 96.0)
    o = {'three': 6.0, 'side': 1.0, 'three_back': -4.0}.get(view, 0.0)
    cx, band = hx + o, hy - 101.0
    b = sp.get('hat_bounce', 0.0)
    left = 1.22 if view == 'three' else 1.08
    raw = [(-left + .1, 6), (-left, -36), (-left + .14, -92), (-.52, -134), (.16, -146), (.66, -128), (1.06, -86), (1.34, -30 + b), (1.42, 18 + b), (1.2, 22 + b), (1.0, 14), (.9, 8)]
    p.poly(curve([(cx + u * w * m, band + y) for u, y in raw], 4), RED, INK, 2.4)
    for pts in (((.3, -124), (.62, -104), (.84, -62)), ((.72, -112), (.98, -82), (1.12, -40))):
        p.line(open_curve([(cx + u * w * m, band + y) for u, y in pts], 4), dk(RED, .66), 1.8)
    x, y, R = cx + 1.31 * w * m, band + 34 + b, 23.0
    _loose(p, x, y).poly([(x + R * (1 + .09 * (k % 2)) * math.cos(k * math.pi / 9), y + R * (1 + .09 * (k % 2)) * math.sin(k * math.pi / 9)) for k in range(18)], FUR, INK, 2.0)
    n = 8                                                 # the band: curves down a little at the temples
    e = w * 1.06
    dip = lambda u: 12 * u * u + (10 * -u if view == 'side' else 0)            # noqa: E731
    top = [(cx + u * e, band - 24 + dip(u)) for u in np.linspace(-1, 1, n + 1)]
    low = [(cx + u * e, band + 17 + dip(u)) for u in np.linspace(1, -1, n + 1)]
    up, dn = [], []
    for i in range(n):
        up += _puffed(top[i], top[i + 1], -5, 24)[:-1]
        dn += _puffed(low[i], low[i + 1], -5, 24)[:-1]
    p.poly(up + [top[-1], (cx + e + 7, band - 2 + dip(1))] + dn + [low[-1], (cx - e - 7, band - 2 + dip(1) + (10 if view == 'side' else 0))], FUR, INK, 2.2)
    if view == 'front':
        _brows_over(p, sp)


def _brows_over(p, sp):
    """Santa's bushy white brows, inked, over the hat's fur (Patriot Christmas note 20: white with no edge on pale skin, and
    sliding under the fur when they rose, his brows said nothing at phone size, and they carry most of a bearded face)."""
    if isinstance(p.cam, _HatFrame):                       # they are already where the tipped face has them: tipped again with the hat they
        p = type(p)(p.img, p.cam.L)                        # sat higher than the face's own pair, and he had four (note 30)
    for pts in (sp.get('kit_house') or {}).get('_brows') or ():
        p.poly(pts, sp['brow_c'], INK, 2.2)


def _solid_beard(f, L):
    """The beard as one solid round a turned head (Patriot Christmas notes 6 and 8: on the real jaw the old flat piece
    left his chin bare side on). at(s, v): the screen point s (-1 our left edge .. 1) across it at row v, down past the
    chin to its point; opening(v): how far out from the middle it is parted for the mouth and the cheeks (0: whole)."""
    ny, l0, l13, l17, mw, e = L['nose_y'], L['lip0'], L['lip13'], L['lip17'], L['mw'], L['fw'] * .5
    H = TH.H
    inn = [(.3, e - .045), (.4, e - .05), (.52, e * .8), (ny - .02, e * .62), (l0 - .01, mw * .98), (l13 + .02, mw * .74), (l17 + .03, mw * .42), (l17 + .036, 0.0)]
    end = [(.3, 76.0), (.5, 88.0), (.62, 95.0), (.78, 97.0), (.94, 98.0), (1.6, 100.0)]
    half = [(.94, e * .98), (1.08, e * .86), (1.26, .31), (1.42, .19), (1.55, .08), (1.62, .012)]
    mid, deep = [(.94, .09), (1.08, .17), (1.26, .28), (1.62, .44)], [(.94, .58), (1.08, .47), (1.26, .33), (1.62, .012)]
    ip = lambda t, v: float(np.interp(v, [q[0] for q in t], [q[1] for q in t]))     # noqa: E731

    def body(q, v):
        """(x, z) at q degrees round, row v."""
        if v <= .94:
            x, z = f.ring(q, v)
            k = .035 * min(1.0, (v - .28) / .2)                # it stands off the cheek
            return float(x) * (1 + k * 1.4), float(z) + k * math.cos(math.radians(q))
        r = math.radians(q)
        return ip(half, v) * math.sin(r), ip(mid, v) + ip(deep, v) * math.cos(r)

    def at(s, v):
        q = s * ip(end, v)
        x, z = body(q, v)
        if v > .62:                                             # the cheek's ring eased into the hanging part
            k = min(1.0, (v - .62) / .34)
            k = k * k * (3 - 2 * k)
            x1, z1 = body(q, max(v, .9401))
            x, z = x + (x1 - x) * k, z + (z1 - z) * k
        X, Y, Z = f.screen3(x, v + f.jaw_dy(0.0, min(v, 1.0)), z)
        return f.cx + X * H, f.top + Y * H

    def opening(v):
        u = ip(inn, v) if v < l17 + .036 else 0.0
        return math.degrees(math.asin(min(1.0, u / max(f.a(min(v, .94)), 1e-6)))) / ip(end, v)
    return at, opening


def beard_hang(p, view, sp, hx, hy):
    """A turned head's beard, whole, over the jaw and the chest: one solid, one outline; the moustache over it."""
    bd = (sp.get('kit_house') or {}).get('beard') or {}
    f = sp.get('_tf')
    if bd.get('style') != 'santa' or view not in ('front', 'three', 'side') or f is None or (view == 'front' and f.th):
        return
    with PP._Big():                                                # the head's own size (people_parts.HEAD_K)
        _hang(p, view, bd, f)


def _hang(p, view, bd, f):
    L = f.L
    col = tuple(int(c) for c in bd['colour'])
    line = tuple(int(c * .7) for c in col)
    at, opening = _solid_beard(f, L)
    l17 = L['lip17']
    vs = np.concatenate([np.linspace(.3, L['lip17'] + .036, 16), np.linspace(L['lip17'] + .036, 1.62, 24)[1:]])
    turn = lambda q: sum(x0 * y1 - x1 * y0 for (x0, y0), (x1, y1) in zip(q, q[1:] + q[:1]))     # noqa: E731
    with p.part():
        for v0, v1 in zip(vs, vs[1:]):
            for sg in (-1, 1):
                if sg > 0 and view == 'three' and v0 < l17:        # the far cheek's own thin strip only from the moustache down
                    continue
                a0, a1, n = opening(v0), opening(v1), 14
                for i in range(n):
                    s = [sg * (a + (1 - a) * k / n) for a in (a0, a1) for k in (i, i + 1)]
                    q = [at(s[0], v0), at(s[1], v0), at(s[3], v1), at(s[2], v1)]
                    if turn(q) * sg > 0.0:                         # that bit of it faces us
                        p.poly(q, col, INK, 2.4)
    for s0, v0, s1, v1 in ((-.72, .62, -.5, 1.2), (-.42, .84, -.36, 1.36), (-.12, .92, -.1, 1.46), (.18, .93, .16, 1.4), (-.86, .5, -.74, .92), (.5, .9, .4, 1.25)):
        pts = [at(s0 + (s1 - s0) * k / 8, v0 + (v1 - v0) * k / 8) for k in range(9)]
        a, b = at(s0 - .02, (v0 + v1) / 2), at(s0 + .02, (v0 + v1) / 2)
        if b[0] - a[0] > .8:                                       # only where that part of it faces us
            p.line(open_curve(pts, 3), line, 1.7)
    ny, l0, l13, mw = L['nose_y'], L['lip0'], L['lip13'], L['mw']
    for sg in (1, -1):                                             # the moustache's two lobes, standing off the lip
        if sg > 0 and view == 'side':
            continue
        lobe = [(0.0, ny + .028), (mw * .3, ny + .02), (mw * .8, ny + .05), (mw * 1.22, l0 + .03), (mw * 1.36, l13 + .045), (mw * 1.02, l13 + .03),
                (mw * .6, l0 - .004), (mw * .2, l0 - .012), (0.0, l0 - .02)]
        q = lambda u, v: f.at(sg * u, v, .035)                     # noqa: E731,B023
        p.poly(curve([q(u, v) for u, v in lobe], 4), col, INK, 1.9)
        p.line(open_curve([q(mw * .24, ny + .045), q(mw * .75, ny + .075), q(mw * 1.15, l0 + .045)], 4), line, 1.5)


class _HatFrame:
    """A flat hat drawn on a head that tips (Patriot Christmas, 23 Dec: Santa's hat only slid down his face when he folded).
    Every point of the flat drawing is taken as lying on a dome round the crown, tipped with the head about the head's own
    neck point, and put back on the picture; with the head upright nothing moves. What hangs past the dome (a flopped tip,
    its pompom) is at the dome's middle, so it swings round with the crown."""
    TALL = .70                                                       # the crown over the band, face heights
    def __init__(self, L, f, view, cx, band):
        self.L, self.cam, self.s, self.k, self.flip = L, L.cam, L.s, getattr(L, 'k', 1.0), getattr(L, 'flip', 1)
        self.f, self.cx, self.band, self.pt = f, cx, band, math.degrees(f.pt)
        self.yaw = math.degrees(f.th)
        ring = [f.ring(a, .12) for a in (0.0, 90.0, 180.0)]
        fr, sd, bk = float(ring[0][1]), abs(float(ring[1][0])), float(ring[2][1])
        th = f.th
        self.mid = (fr + bk) / 2                                     # the crown's middle, front to back
        deep, wide = (fr - bk) / 2, sd
        self.deep = deep * 1.06
        self.R = math.hypot(deep * math.cos(th), wide * math.sin(th)) * 1.06     # towards us
        self.W = math.hypot(wide * math.cos(th), deep * math.sin(th)) * 1.30     # across
        self.c = self.mid * math.sin(th)

    def P(self, x, y):
        H, th = TH.H, self.f.th
        X, v = (x - self.f.cx) / H, (y - self.f.top) / H
        a = (X - self.c) / self.W
        b = max(0.0, (self.band - y) / H) / self.TALL
        slack = math.sqrt(max(0.0, 1.0 - a * a - b * b))         # 1 facing us, 0 on the hat's outline
        Z = self.R * slack + self.mid * math.cos(th)
        hx, hz = X * math.cos(th) - Z * math.sin(th), X * math.sin(th) + Z * math.cos(th)
        X0, Y0 = TH.tip_xy(self.yaw, 0.0, hx, v, hz)
        X1, Y1 = TH.tip_xy(self.yaw, self.pt, hx, v, hz)
        # tipped at us or away, the outline is no longer the crown's middle: the back (or front) of the dome rises over it
        t, tall = math.radians(self.pt), self.TALL
        Y1 -= min(b, 1.0) * (1.0 - slack) * (math.hypot(tall * math.cos(t), self.deep * math.cos(th) * math.sin(t)) - tall * math.cos(t))
        return self.L.P(x + (X1 - X0) * H, y + (Y1 - Y0) * H)

    def S(self, v):
        return self.L.S(v)


def _loose(p, x, y):
    """The pen for something round hanging off a hat (a pompom, a bell) centred at (x, y): carried by the hat, never squashed."""
    if not isinstance(p.cam, _HatFrame):
        return p
    (X, Y), (X0, Y0) = p.cam.P(x, y), p.cam.L.P(x, y)
    return type(p)(p.img, V._Shifted(p.cam.L, (X - X0, Y - Y0)))


def hat_pen(p, view, sp, hx, hy):
    """The pen a flat hat is drawn with: the head's own frame, tipped with it."""
    f = sp.get('_tf')
    if f is None or abs(f.pt) < 1e-4:
        return p
    return type(p)(p.img, _HatFrame(p.cam, f, view, hx, hy - 101.0))


def wear(p, view, sp, hx, hy):
    """views.HEAD_WEAR: the hats named in this look's extras."""
    beard_hang(p, view, sp, hx, hy)
    for e in sp.get('kit_extras', ()):
        if e in HAT:
            with PP._Big():
                q = hat_pen(p, view, sp, hx, hy)
                HAT[e](q, view, sp, hx, hy)


# ================================================================================================ shoes and boots
def _shin(j, side, yaw):
    k, f = V.knee_of(j, side), j['foot' + side]
    return V.project(k, yaw)[0], V.project(f, yaw)[0]


def santa_boot(p, j, side, yaw, sp):
    """A black boot: the shoe, a shaft up the shin, white fur over its top where the red trouser leg meets it."""
    V._r7_shoe(p, j, side, yaw, sp)
    kn, an = _shin(j, side, yaw)
    n = math.dist(kn, an) or 1.0
    ux, uy = (kn[0] - an[0]) / n, (kn[1] - an[1]) / n
    nx, ny = -uy, ux
    k = sp.get('leg_k', 1.0)
    h = min(120.0, n * .52)
    at = lambda u, s: (an[0] + ux * u + nx * s, an[1] + uy * u + ny * s)      # noqa: E731
    p.poly(curve([at(-10, 27), at(h * .5, 31 * k), at(h, 35 * k), at(h, -35 * k), at(h * .5, -31 * k), at(-10, -27)], 4), tuple(sp.get('shoe', BLACK)), INK, 2.2)
    fur(p, at(h - 6, 0), at(h + 34, 0), 41 * k, 41 * k, 4.5)


def elf_shoe(p, j, side, yaw, sp):
    """Striped tights up the leg and a green shoe whose toe curls up to a bell."""
    kn, an = _shin(j, side, yaw)
    hip = V.project(j['hip' + side], yaw)[0]
    k = sp.get('leg_k', 1.0)
    for (a, b, wa, wb) in ((hip, kn, 41, 31), (kn, an, 31, 21)):
        n = math.dist(a, b) or 1.0
        nx, ny = -(b[1] - a[1]) / n, (b[0] - a[0]) / n
        q = 14.0
        while q < n - 8:
            u0, u1 = q / n, min(1.0, (q + 15) / n)
            (x0, y0), (x1, y1) = _along(a, b, u0), _along(a, b, u1)
            w0, w1 = (wa + (wb - wa) * u0) * k - 1.5, (wa + (wb - wa) * u1) * k - 1.5
            p.poly([(x0 + nx * w0, y0 + ny * w0), (x1 + nx * w1, y1 + ny * w1), (x1 - nx * w1, y1 - ny * w1), (x0 - nx * w0, y0 - ny * w0)], tuple(sp.get('stripe', RED)), None)
            q += 30
    V._r7_shoe(p, j, side, yaw, sp)
    frame = V._r7_frame(j, side)
    tip = [V.project(frame(0, dy, dz), yaw)[0] for dy, dz in ((30, 74), (22, 104), (2, 116), (-14, 104))]
    p.line(open_curve(tip, 4), INK, 13)
    p.line(open_curve(tip, 4), tuple(sp.get('shoe', GREEN)), 9)
    p.ell(tip[-1][0], tip[-1][1], 9, 9, GOLD, INK, 1.6)


# ================================================================================================ Santa's beard
def santa_beard(p, f, L, skin, bd, ink=True):
    """Full, white, to the breastbone. In the face's own units (u across, v 0 brow line to 1 chin): it starts as thick
    sideburns under the hat, runs down the cheeks to the mouth's corners, leaves the lips free, and hangs in soft
    locks. The moustache is two lobes parted under the nose; the lips are drawn after it by the head."""
    col = tuple(int(c) for c in bd['colour'])
    shade, line = tuple(int(c * .86) for c in col), tuple(int(c * .7) for c in col)
    turned = hasattr(f, 'th')
    if turned and f.tipped and abs(math.degrees(f.th)) < 100:
        return                                                    # turned: beard_hang draws it whole, over the jaw
    ny, l0, l13, l17, mw, e = L['nose_y'], L['lip0'], L['lip13'], L['lip17'], L['mw'], L['fw'] * .5
    c0, c1 = f(0.0, 0.2), f(0.0, 0.95)
    U = math.dist(c0, c1) / 0.75                                  # one face height in pixels
    dn = ((c1[0] - c0[0]) / (0.75 * U), (c1[1] - c0[1]) / (0.75 * U))      # down the face (it nods and tilts)

    def q(u, v):
        """A point of the beard: on the face down to the chin, hanging straight on below it."""
        if v <= .94:
            return f(u, v)
        x, y = f(u, .94)
        return (x + dn[0] * (v - .94) * U, y + dn[1] * (v - .94) * U)
    g = .03 if not turned else .0
    outer = [(e + g, .3), (e + g + .035, .5), (e + g + .03, .72), (e + g - .0, .9), (e - .03, 1.08), (.33, 1.26), (.22, 1.42), (.1, 1.55), (0.0, 1.6)]
    right = []
    for i, (u, v) in enumerate(outer):
        right.append((u, v))
        if i and v > .6 and i < len(outer) - 1:                  # locks: a notch between two soft points
            nu, nv = outer[i + 1]
            right.append(((u + nu) / 2 - .022, (v + nv) / 2 - .03))
    inner = [(0.0, l17 + .035), (mw * .42, l17 + .03), (mw * .74, l13 + .02), (mw * .98, l0 - .01), (e * .62, ny - .02), (e * .8, .52), (e - .05, .4), (e - .045, .3)]
    shape = right + [(-u, v) for u, v in right[::-1][1:]] + [(-u, v) for u, v in inner[::-1]] + inner[1:]
    pts = curve([q(u, v) for u, v in right + [(-u, v) for u, v in right[::-1][1:]]], 4)
    back = open_curve([q(-u, v) for u, v in inner[::-1]] + [q(u, v) for u, v in inner[1:]], 4)
    n = len(pts)
    ring = [x for x in open_curve([q(u, v) for u, v in right + [(-u, v) for u, v in right[::-1][1:]]], 4)]
    p.poly(ring + back, col, INK, 2.4)
    for sg in (-1, 1):                                            # a few long strands, falling in towards the point
        for u0, v0, u1, v1 in ((.42, .66, .3, 1.16), (.33, .86, .2, 1.32), (.2, .92, .1, 1.44), (.46, .5, .44, .84), (.07, .95, .03, 1.36)):
            p.line(open_curve([q(sg * u0, v0), q(sg * (u0 * .62 + u1 * .38 + .015), v0 * .5 + v1 * .5), q(sg * u1, v1)], 4), line, 1.7)
    for sg in (1, -1):                                            # the moustache's two lobes
        lobe = [(0.0, ny + .028), (sg * mw * .3, ny + .02), (sg * mw * .8, ny + .05), (sg * mw * 1.22, l0 + .03), (sg * mw * 1.36, l13 + .045), (sg * mw * 1.02, l13 + .03),
                (sg * mw * .6, l0 - .004), (sg * mw * .2, l0 - .012), (0.0, l0 - .02)]
        p.poly(curve([q(u, v) for u, v in lobe], 4), col, INK, 1.9)
        p.line(open_curve([q(sg * mw * .24, ny + .045), q(sg * mw * .75, ny + .075), q(sg * mw * 1.15, l0 + .045)], 4), line, 1.5)
    if n and shade:
        return


TORSO = {'santa suit': (santa_suit, santa_back), 'elf tunic': (elf_tunic, elf_back),
         'puffer': (puffer, lambda i, p, s, t: puffer(i, p, s, t, True)), 'parka': (parka, lambda i, p, s, t: parka(i, p, s, t, True)),
         'winter scarf': (winter_scarf, lambda i, p, s, t: winter_scarf(i, p, s, t, True)),
         'overcoat': (overcoat, lambda i, p, s, t: overcoat(i, p, s, t, True))}
ARM = {'fur cuffs': fur_cuffs, 'elf sleeves': elf_sleeves}
HAT = {'santa hat': santa_cap, 'elf hat': elf_hat, 'bobble hat': bobble_hat}
SHOES = {'santa boot': santa_boot, 'elf shoe': elf_shoe}
