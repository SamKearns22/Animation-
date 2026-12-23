#!/usr/bin/env python3
"""The two places of Dumbsday V2, tidied for the flat people (Sam, 23 Dec: "Y"): the grey square and the bright funfair.

House style: one flat colour a shape, one thin even line, nothing see-through piling up. The layout, cameras, horizon and
the murky joke stay V2's (dumbsday_v2_plan, dumbsday_v2_set, dumbsday_v2_coaster: imported, never changed).

    render(img, c, t, people=None, extra=None)   the square, in place of dumbsday_v2_set.render (same img, camera, people);
                                      `extra`: more [(world point, draw(img, c))] sorted in by depth: V2's robots go here,
                                      dumbsday_v2_set.sentinels(t, sag_k): this file does not draw or change them
    park(cam, cs)                     the funfair, in place of dumbsday_v2_coaster.background (same size and camera);
                                      visitors stroll by dumbsday_v2_coaster._NOW as before
    python3 source/dumbsday_places.py sheet OUT.jpg     both places, empty, today's above and these below
"""
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import burnham as B                 # noqa: E402
import dumbsday_v2_plan as P        # noqa: E402
import dumbsday_v2_set as DS        # noqa: E402
from ed import INK                  # noqa: E402

LINE = 1.8                          # every outline in the square, near or far (frame px)
HAZE, MUD, MUD_D = DS.HAZE, DS.MUD, DS.MUD_D
STONE, STONE_D, STONE_L = DS.STONE
PEBBLE = ((116, 108, 94), (104, 97, 86), (126, 118, 103))
PUDDLE = (104, 101, 95)               # standing water, the sky's grey in it (dark, it read as a shadow with nobody over it)
_mix, _poly = DS._mix, DS._poly


def _k(c, p):
    return DS._hz(c, p)


def _line(kk):
    return _mix(INK, HAZE, min(1.0, kk * 0.85))


def _soft(cx, cy, rx, ry, seed, n=48, lump=0.10):
    """A smooth, slightly uneven round shape (low waves only, so no corners)."""
    ph = np.random.default_rng(seed).uniform(0, 6.3, 2)
    out = []
    for a in np.linspace(0, 2 * math.pi, n, endpoint=False):
        k = 1 + lump * (0.6 * math.sin(2 * a + ph[0]) + 0.4 * math.sin(3 * a + ph[1]))
        out.append((cx + rx * k * math.cos(a), cy + ry * k * math.sin(a)))
    return out


# ------------------------------------------------------------------------------------------------ the square: sky, ground
def sky(img, c):
    """Three flat bands with a slow wave between them, three solid smoke banks, and the hazy sun as two flat rings."""
    hy = DS.horizon_y(c)
    _poly(img, [(-50, -50), (1130, -50), (1130, 1970), (-50, 1970)], DS.SKY_TOP)
    toward = float(np.dot(np.asarray(c.f), DS._unit(DS.SUN_DIR))) > 0.4
    for off, col in ((-620, _mix(DS.SKY_TOP, DS.SKY_MID, 0.6)), (-300, _mix(DS.SKY_MID, HAZE, 0.4)), (-90, HAZE)):
        top = [(x, hy + off + 18 * math.sin(x / 170.0 + off)) for x in range(-40, 1141, 20)]
        _poly(img, top + [(1140, 2000), (-40, 2000)], col)
    if toward:
        (x, y), _ = c.project(tuple(np.asarray(c.pos) + DS._unit(DS.SUN_DIR) * 2000.0))
        for r_, col in ((330, (164, 148, 120)), (170, (212, 192, 150)), (70, (246, 232, 200))):
            _poly(img, _soft(x, y, r_, r_, int(r_), n=72, lump=0.03 if r_ > 70 else 0.0), col)
    for k, (dx, dy, rx, ry) in enumerate(((-330, -700, 400, 62), (470, -640, 300, 44), (-390, -330, 280, 34))):
        _poly(img, _soft(540 + dx, hy + dy, rx, ry, 40 + k), _mix(DS.SKY_TOP, (60, 58, 56), 0.4))


def ground(img, c):
    """One flat mud, one paler far band and the haze behind it; a few smooth dark puddles."""
    f, r, base = DS._ground_frame(c)
    here = np.array([c.pos[0], 0.0, c.pos[2]])
    for d1, kk in ((3000, 0.80), (75, 0.42), (26, 0.0)):
        W = d1 * 2.5 + 30
        far = [base + f * d1 * (1 + 0.03 * math.sin(6 * u + d1)) + r * u * W for u in np.linspace(-1, 1, 80)]
        near = [here + f * 0.2 + r * W, here + f * 0.2 - r * W]
        _poly(img, [c.P(tuple(q)) for q in far + near], _mix(MUD, HAZE, kk))
    rr = np.random.default_rng(12)
    for d, u in ((6.5, -1.9), (8.6, 1.7), (11.5, -3.6), (15.0, 3.2), (19.0, -1.0)):
        rx, rz, ph = rr.uniform(1.0, 1.7), rr.uniform(0.35, 0.6), rr.uniform(0, 6.3)
        cen = base + f * d + r * u
        ring = [tuple(cen + r * rx * math.cos(a) * (1 + 0.16 * math.sin(2 * a + ph) + 0.10 * math.sin(3 * a))
                      + f * rz * math.sin(a) * (1 + 0.30 * math.sin(3 * a + ph)))
                for a in np.linspace(0, 2 * math.pi, 48, endpoint=False)]
        q = c.clip(ring)
        if len(q) >= 3:
            _poly(img, q, PUDDLE, _mix(INK, MUD, 0.45), LINE * 0.7)


def pebbles(img, c, seed=6):
    """About a tenth of the old stones, each one rounded flat shape, never two touching; fixed to the world."""
    f, r, base = DS._ground_frame(c)
    rr, put = np.random.default_rng(seed), []
    for k in range(420):
        d = 1.6 + rr.uniform(0, 1) ** 1.2 * 20
        u, sz, wide = rr.uniform(-1, 1) * (d * 0.55 + 1), rr.uniform(0.035, 0.085), rr.uniform(0.42, 0.56)
        if len(put) >= 150 or any(math.hypot(d - a, u - b) < 0.45 + 0.05 * d for a, b in put):
            continue
        put.append((d, u))
        cen = tuple(base + f * d + r * u)
        if c.depth(cen) < 0.3:
            continue
        (x, y), ppm = c.project(cen)
        rad = sz * ppm
        if rad < 2.2 or not (-60 < x < 1140 and -60 < y < 1980):
            continue
        _poly(img, _soft(x, y, rad, rad * wide, 900 + k, n=28, lump=0.14), PEBBLE[k % 3],
              _mix(INK, MUD, 0.35) if rad > 7 else None, LINE * 0.7)


# ------------------------------------------------------------------------------------------------ the square: standing things
def tufts(c, seed=9):
    """A few tufts of dead grass, five clean blades each."""
    f, r, base = DS._ground_frame(c)
    rr, out = np.random.default_rng(seed), []
    for k in range(16):
        d = 3.5 + rr.uniform(0, 1) * 20
        cen = tuple(base + f * d + r * rr.uniform(-1, 1) * (d * 0.55 + 1))
        h = rr.uniform(0.16, 0.26)
        if math.dist((cen[0], cen[2]), P.FOUNTAIN) < 3.4:           # never against the fountain's wall
            continue

        def draw(img, c, cen=cen, h=h, k=k):
            (x, y), ppm = c.project(cen)
            hh = h * ppm
            if hh < 7:
                return
            pts = [(x - hh * 0.35, y)]
            for b, (lean, tall) in enumerate(((-0.55, 0.7), (-0.25, 0.95), (0.03, 0.8), (0.3, 1.0), (0.55, 0.65))):
                bx = x + hh * (-0.28 + 0.14 * b)
                pts += [(x + hh * lean, y - hh * tall), (bx + hh * 0.08, y - hh * 0.22)]
            _poly(img, pts + [(x + hh * 0.35, y)], _mix(DS.GRASS[k % 3], HAZE, _k(c, cen)), _line(_k(c, cen)), LINE * 0.7)
        out.append((cen, draw))
    return out


def rocks():
    """V2's boulders and slabs, in V2's places, fewer of the small ones; a boulder is one rounded shape, one colour."""
    out = []
    rr = np.random.default_rng(21)
    keep, n = list(P.HEROES.values()) + [P.DOOM_AT, P.FOUNTAIN], 0
    while n < 55:                                                   # (V2's own draw, so each stays where it was)
        x, z = rr.uniform(-40, 40), rr.uniform(-70, 75)
        if any(math.dist((x, z), q) < 2.6 for q in keep):
            continue
        s = rr.uniform(0.15, 0.7) * (1 + abs(z) / 40)
        n += 1
        if s < 0.45:
            continue

        def draw(img, c, x=x, z=z, s=s, n=n):
            if c.depth((x, 0, z)) < 1.5:
                return
            kk = _k(c, (x, s * 0.35, z))
            (cx, cy), ppm = c.project((x, s * 0.3, z))
            foot = c.P((x, 0.0, z))[1]
            pts = [(a, min(b, foot)) for a, b in _soft(cx, cy, s * ppm, s * 0.62 * ppm, 300 + n, lump=0.0)]
            pts = [(a + 0.22 * s * ppm * (foot - b) / (s * ppm), b - 0.10 * s * ppm * math.sin((a - cx) / (s * ppm) * 4 + n)
                    if b < foot - 1 else b) for a, b in pts]
            pts = [(a, min(b, foot)) for a, b in pts]
            _poly(img, pts, _mix(STONE_D, HAZE, kk), _line(kk), LINE)
        out.append(((x, s * 0.35, z), draw))
    return out + DS.slabs()


def mounds():
    """A low rise of earth at each dead tree's foot, so it stands on something in the haze."""
    out = []
    for ref, _ in DS.trees():
        x, z = ref[0], ref[2]

        def draw(img, c, x=x, z=z):
            kk = _k(c, (x, 0, z))
            (cx, cy), ppm = c.project((x, 0.0, z))
            top = [(cx + u * 3.4 * ppm, cy + 0.12 * ppm - 0.5 * ppm * math.cos(u * math.pi / 2) ** 2) for u in np.linspace(-1, 1, 40)]
            _poly(img, top, _mix(MUD, HAZE, min(1, kk * 0.9)))
        out.append(((x, 0.2, z + (0.3 if z < 0 else -0.3)), draw))
    return out


def _tube(img, c, x, z, r0, r1, y0, y1, col, kk, top=None):
    """An upright round part (r0 at the foot, r1 at the top): one flat colour, one line, its rim a paler flat ring."""
    an = np.linspace(0, 2 * math.pi, 72, endpoint=False)
    lo = [c.P((x + r0 * math.cos(a), y0, z + r0 * math.sin(a))) for a in an]
    hi = [c.P((x + r1 * math.cos(a), y1, z + r1 * math.sin(a))) for a in an]
    _poly(img, DS._hull(lo + hi), _mix(col, HAZE, kk), _line(kk), LINE)
    if top is not None and c.pos[1] > y1:
        _poly(img, hi, _mix(top, HAZE, kk), _line(kk), LINE)


def fountain():
    """The dry fountain: the same size and tiers; each part one stone colour, smooth, no shadow wedges or streaks."""
    x, z = P.FOUNTAIN

    def draw(img, c):
        kk = _k(c, (x, 1.0, z))
        _tube(img, c, x, z, 2.2, 2.2, 0.0, 0.7, STONE, kk, STONE_L)
        if c.pos[1] > 0.7:
            q = [c.P((x + 1.95 * math.cos(a), 0.7, z + 1.95 * math.sin(a))) for a in np.linspace(0, 2 * math.pi, 72, False)]
            _poly(img, q, _mix(MUD_D, HAZE, kk), _line(kk), LINE)
        for r0, r1, y0, y1, col, top in ((0.5, 0.36, 0.62, 0.8, STONE, None), (0.34, 0.34, 0.8, 1.55, STONE_D, None),
                                         (0.36, 1.2, 1.55, 2.0, STONE, STONE_L), (0.2, 0.2, 2.0, 2.55, STONE_D, None),
                                         (0.18, 0.6, 2.55, 2.85, STONE, STONE_L)):
            _tube(img, c, x, z, r0, r1, y0, y1, col, kk, top)
        (fx, fy), ppm = c.project((x, 3.02, z))
        _poly(img, _soft(fx, fy, 0.2 * ppm, 0.2 * ppm, 61, lump=0.0), _mix(STONE, HAZE, kk), _line(kk), LINE)
        lean = math.atan2(c.pos[2] - z, c.pos[0] - x)              # one crack, down the wall the lens sees (to the left: on the right it met Shang-Chi's hair like a wire)
        w = [c.P((x + 2.2 * math.cos(lean + a), y, z + 2.2 * math.sin(lean + a)))
             for a, y in ((-0.42, 0.66), (-0.46, 0.45), (-0.41, 0.30), (-0.45, 0.14))]
        ImageDraw.Draw(img).line(DS._ss(w), fill=_line(kk), width=max(1, int(round(LINE * B.SS))), joint='curve')
    return (x, 1.0, z), draw


def scrub():
    """The dark hedges at the edges, smooth-edged, in V2's places."""
    out = []
    for k, (x, z, w, h) in enumerate(((-12, -17, 5, 1.4), (9, -19, 6, 1.6), (-25, -22, 7, 1.8), (24, -24, 6, 1.5),
                                      (-14, 22, 6, 1.5), (15, 24, 7, 1.7), (-30, 28, 8, 2.0), (31, 30, 7, 1.8))):
        def draw(img, c, x=x, z=z, w=w, h=h, k=k):
            kk = _k(c, (x, h / 2, z))
            (cx, cy), ppm = c.project((x, h * 0.45, z))
            foot = c.P((x, 0, z))[1]
            pts = [(a, min(b, foot)) for a, b in _soft(cx, cy, w * 0.5 * ppm, h * 0.55 * ppm, 700 + k, lump=0.14)]
            _poly(img, pts, _mix((62, 64, 50), HAZE, kk), _line(kk), LINE)
        out.append(((x, h / 2, z), draw))
    return out


def smoke(t=0.0):
    """Four low banks instead of eight, each one solid flat shape with a slow wavy top, drifting as before."""
    out = []
    for k, (x, z, w, h, tone) in enumerate(((-4, -27, 70, 2.6, 0.55), (6, -62, 150, 7.0, 0.8),
                                            (4, 30, 80, 2.4, 0.55), (-6, 72, 170, 7.0, 0.8))):
        def draw(img, c, x=x, z=z, w=w, h=h, tone=tone, k=k):
            xx = x + 0.25 * t * (1 if k % 2 else -1)
            if c.depth((xx, h / 2, z)) < 2:
                return
            us = np.linspace(-0.5, 0.5, 90)
            top = [c.P((xx + u * w, h * (0.62 + 0.24 * math.sin(u * 17 + k) + 0.14 * math.sin(u * 41 + 2 * k)), z)) for u in us]
            _poly(img, top + [c.P((xx + 0.5 * w, 0, z)), c.P((xx - 0.5 * w, 0, z))], _mix((128, 119, 104), HAZE, tone))
        out.append(((x, h / 2, z), draw))
    return out


def render(img, c, t=0.0, people=None, extra=None):
    sky(img, c)
    ground(img, c)
    pebbles(img, c)
    things = rocks() + DS.trees() + mounds() + scrub() + [fountain()] + smoke(t) + tufts(c) + list(extra or []) + list(people or [])
    for ref, fn in sorted(things, key=lambda it: -c.depth(it[0])):
        if c.depth(ref) > 0.3:
            fn(img, c)
    return img


# ------------------------------------------------------------------------------------------------ the funfair
PATH = (226, 208, 168)
PINK = (44, 48, 52)                 # the funfair's one line colour


def _blobs(g, blobs, fill, w):
    """Several rounds as ONE shape: outlined first, then filled together, so no line crosses it."""
    for grow, col in ((w, PINK), (0, fill)) if w else ((0, fill),):
        for x, y, rx, ry in blobs:
            g.ellipse([x - rx - grow, y - ry - grow, x + rx + grow, y + ry + grow], fill=col)


def _thing(g, cam, kind, x, z, size, col, w):
    import dumbsday_v2_coaster as DC
    d = cam.depth((x, 1.0, z))
    if d < 4.0 or d > 330:
        return
    (X, Y), ppm = cam.project((x, 0.0, z))
    s = size * ppm
    if kind == 'tree':
        if s < 6:
            return
        tw = 0.045 * s
        g.rectangle([X - tw, Y - s * 0.5, X + tw, Y], fill=(110, 78, 52), outline=PINK, width=w)
        _blobs(g, [(X + dx * s, Y - dy * s, r * s, r * s) for dx, dy, r in
                   ((0, 0.78, 0.27), (-0.2, 0.58, 0.22), (0.2, 0.60, 0.22))], col, w)
    elif kind == 'tent':
        hw, h = s * 0.55, s
        top = Y - h * 0.45
        g.rectangle([X - hw, top, X + hw, Y], fill=(250, 246, 236))
        for k in range(0, 7, 2):                                   # even stripes, edge to edge
            g.rectangle([X - hw + 2 * hw * k / 7, top, X - hw + 2 * hw * (k + 1) / 7, Y], fill=col)
        g.rectangle([X - hw, top, X + hw, Y], outline=PINK, width=w)
        g.line([(X, Y - h * 0.95), (X, Y - h * 1.2)], fill=PINK, width=w)
        g.polygon([(X, Y - h * 1.2), (X + hw * 0.45, Y - h * 1.12), (X, Y - h * 1.04)], fill=(230, 60, 60), outline=PINK)
        g.polygon([(X - hw * 1.15, top), (X + hw * 1.15, top), (X, Y - h * 0.95)], fill=col, outline=PINK, width=w)
    elif kind == 'arches':                                         # the second ride: a humped track on posts
        n, W_ = 60, 2.4 * s
        ys = [Y - s * (0.55 + 0.38 * math.sin(a * 4 * math.pi / n - 1.2)) for a in range(n + 1)]
        xs = [X - W_ + 2 * W_ * a / n for a in range(n + 1)]
        for a in range(2, n, 7):
            g.line([(xs[a], ys[a]), (xs[a], Y)], fill=(250, 250, 250), width=max(2, int(0.22 * ppm)))
        q = list(zip(xs, ys))
        g.line(q, fill=PINK, width=max(3, int(0.6 * ppm)) + 2 * w, joint='curve')
        g.line(q, fill=col, width=max(3, int(0.6 * ppm)), joint='curve')
    elif kind == 'wheel':
        R, cx, cy = s, X, Y - (size + 1.5) * ppm
        lw = max(3, int(0.35 * ppm))
        g.polygon([(cx - R * 0.35, Y), (cx, cy), (cx + R * 0.35, Y), (cx + R * 0.27, Y), (cx, cy + R * 0.2),
                   (cx - R * 0.27, Y)], fill=(130, 134, 144), outline=PINK)
        g.ellipse([cx - R, cy - R, cx + R, cy + R], outline=col, width=lw)
        for a in range(0, 360, 45):                                # eight spokes and cars, each car hanging straight
            ax, ay = cx + R * math.cos(math.radians(a)), cy + R * math.sin(math.radians(a))
            g.line([(cx, cy), (ax, ay)], fill=col, width=max(2, lw // 2))
            b = 0.075 * R + 2
            g.rounded_rectangle([ax - b, ay - b * 0.6, ax + b, ay + b * 1.2], max(1, b * 0.3),
                                fill=((232, 80, 90), (80, 160, 230), (250, 196, 60))[a // 45 % 3], outline=PINK, width=w)
        _blobs(g, [(cx, cy, 0.07 * R, 0.07 * R)], col, w)
    else:                                                          # lamps and the far fun house: V2's own drawing
        DC._draw_thing(g, cam, kind, x, z, size, col)


def park(cam, cs):
    """The funfair at its own size (drawn at double and brought down, so its edges are as clean as the people's)."""
    import dumbsday_v2_coaster as DC
    CP, k = DC.CP, 2

    class Big:                                                     # the same camera, drawing k times as large
        pos = cam.pos
        depth = staticmethod(cam.depth)

        @staticmethod
        def P(p):
            x, y = cam.P(p)
            return x * k, y * k

        @staticmethod
        def project(p):
            (x, y), m = cam.project(p)
            return (x * k, y * k), m * k

    def quad(pts):
        return [(x * k, y * k) for x, y in CP._poly(cam, pts)]
    img = Image.new('RGBA', (CP.W * k, CP.H * k), CP.SKY + (255,))
    g, w, z0, far = ImageDraw.Draw(img), 3, cs.pos[2], 3000.0
    for cx, cz, cy, cw in ((-60, 260, 120, 60), (50, 320, 150, 80), (90, 150, 110, 50), (-90, 120, 100, 55), (0, -250, 120, 60)):
        if cam.depth((cx, cy, cz)) > 5:                            # clouds: one white shape each, a flat foot
            (X, Y), ppm = Big.project((cx, cy, cz))
            u = cw * ppm
            _blobs(g, [(X + dx * u, Y - r * u * 0.5, r * u, r * u * 0.5) for dx, r in ((0, 0.42), (-0.42, 0.26), (0.42, 0.29))],
                   (250, 252, 255), 0)
            g.rounded_rectangle([X - 0.68 * u, Y - 0.2 * u, X + 0.71 * u, Y], 0.1 * u, fill=(250, 252, 255))
    for d, col, amp in ((520.0, (150, 196, 150), 34), (430.0, CP.GROUND_FAR, 20)):
        an = np.linspace(-1.3, 1.3, 120)
        hill = [(d * math.sin(a), amp + 0.5 * amp * math.sin(a * 6.0 + d), z0 + d * math.cos(a)) for a in an]
        q = quad([(hill[0][0], 0.0, hill[0][2])] + hill + [(hill[-1][0], 0.0, hill[-1][2])])
        if len(q) >= 3:
            g.polygon(q, fill=col)
    q = quad([(-far, 0.0, z0 - far), (far, 0.0, z0 - far), (far, 0.0, z0 + far), (-far, 0.0, z0 + far)])
    if len(q) >= 3:
        g.polygon(q, fill=CP.GROUND)
    strips = [((-80, zz), (80, zz + 5)) for zz in np.arange(-240.0, 240.0, 60.0)]
    strips += [((xx - 1.6, -260), (xx + 1.6, 300)) for xx in (-6.0, 6.0)]
    for (x0, a0), (x1, a1) in strips:
        q = quad([(x0, 0.0, a0), (x1, 0.0, a0), (x1, 0.0, a1), (x0, 0.0, a1)])
        if len(q) >= 3:
            g.polygon(q, fill=PATH)
    things = [th for i, th in enumerate(DC._THINGS) if th[0] != 'tree' or i % 2 == 0]      # half the trees
    for kind, x, z, size, col in sorted(things, key=lambda th: -cam.depth((th[1], 1.0, th[2]))):
        _thing(g, Big, kind, x, z, size, col, w)
    DC._draw_crowd(g, Big)
    return img.resize((CP.W, CP.H), Image.LANCZOS)


# ------------------------------------------------------------------------------------------------ the look
def sheet(out, names=('L', 'D1', 'thor', 'Dmid', 'samw'), rides=(1.0, 3.6)):
    """Both places empty (no people, no robots): V2's drawing above, this file's below."""
    import body
    import coaster as CO
    import dumbsday_v2_coaster as DC
    B.SS = body.SS = 2

    def old(img, c, t=0.0):
        DS.sky(img, c), DS.ground(img, c), DS.gravel(img, c)
        things = DS.rocks() + DS.slabs() + DS.trees() + DS.scrub() + [DS.fountain()] + DS.smoke(t) + DS.tufts(c)
        for ref, fn in sorted(things, key=lambda it: -c.depth(it[0])):
            if c.depth(ref) > 0.3:
                fn(img, c)
        return img
    rows = []
    for sq, fair in ((old, DC.background), (render, park)):
        ims = [sq(Image.new('RGBA', (2160, 3840), (0, 0, 0, 255)), DS.cam(n)) for n in names]
        for tc in rides:
            DC._NOW[0] = tc
            cs = CO.car(tc)
            ims.append(fair(CO.camera(cs, DC.SECS), cs))
        rows.append([im.convert('RGB').resize((360, 640), Image.LANCZOS) for im in ims])
    sh = Image.new('RGB', (370 * len(rows[0]) - 10, 1300), (255, 255, 255))
    for j, row in enumerate(rows):
        for i, im in enumerate(row):
            sh.paste(im, (370 * i, 660 * j))
    sh.save(out, quality=92)


if __name__ == '__main__':
    if len(sys.argv) == 3 and sys.argv[1] == 'sheet':
        sheet(sys.argv[2])
    else:
        print(__doc__)
