#!/usr/bin/env python3
"""fxsprites: fire, smoke, puffs, lumps and flying pieces, flat house style, in metres through any camera, each a cropped
sprite (shared kit, tool audit stage 2, 3 Dec 2026). Lifted word for word from Flying Whales' effects
(flying_whales_fx.py: the sprites Grand Theft Autism's chase uses and everything they need; the Sprite holder from
whale.py), so no film in work or kit file loads that film. The outline weight and the dusk tint come from seascape.py
(LINE, SIZE, DUSK_TINT), as they came from the film's sea. Left with the film: the whale's water burst and its sheet.
Kittest fxsprites_same_as_flying_whales: the same sprites, pixel for pixel.
"""
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import seascape as SEA                                # noqa: E402  (LINE, SIZE, DUSK_TINT)


class Sprite:
    def __init__(self, img, xy, blowhole, bbox, depth, outline):
        self.img, self.xy, self.blowhole, self.bbox, self.depth = img, xy, blowhole, bbox, depth
        self.outline = outline            # screen polygon points of the silhouette (rough), for contact tests

    def paste(self, frame):
        frame.alpha_composite(self.img, (int(self.xy[0]), int(self.xy[1])))


G = 9.8


INK = (20, 16, 16)                                   # the house outline colour (whale.INK)


WATER = ((242, 228, 232), (200, 184, 206))            # lit, shadow: white water in the pink dusk light


SIZE = SEA.SIZE


def _teardrop(x, y, tx, ty, rp, seed):
    """A smooth drop: round front of radius rp at (x, y), tapering to a point at (tx, ty) (where it was a moment ago,
    so the tail follows its arc and grows with its speed); a still drop is simply round. The edge is a little uneven
    (seeded), so no two are alike."""
    dx, dy = x - tx, y - ty
    L = math.hypot(dx, dy)
    if L < rp * 0.6:
        n = 20
        return [(x + rp * (1 + 0.06 * math.sin(seed * 17 + k * 2.1)) * math.cos(2 * math.pi * k / n),
                 y + rp * (1 + 0.06 * math.sin(seed * 17 + k * 2.1)) * math.sin(2 * math.pi * k / n)) for k in range(n)]
    ux, uy = dx / L, dy / L
    px, py = -uy, ux
    pts = []
    for k in range(17):                                           # the round front, one side round to the other
        a = -math.pi / 2 + math.pi * k / 16
        w = rp * (1 + 0.06 * math.sin(seed * 31.0 + k * 1.9))
        pts.append((x + (ux * math.cos(a) + px * math.sin(a)) * w, y + (uy * math.cos(a) + py * math.sin(a)) * w))
    # the front ends on the +p side; go down that side to the tip, then back up the -p side
    for k in range(1, 9):
        f = k / 8
        w = rp * (1 - f) ** 1.6
        pts.append((x - ux * L * f + px * w, y - uy * L * f + py * w))
    for k in range(7, 0, -1):
        f = k / 8
        w = rp * (1 - f) ** 1.6
        pts.append((x - ux * L * f - px * w, y - uy * L * f - py * w))
    return pts


def _crop(polys, pad, margin=60):
    """The screen box (x0, y0, x1, y1) round some polygons, padded, kept near the frame; None if empty."""
    pts = [np.asarray(p, float).reshape(-1, 2) for p in polys if len(p)]
    if not pts:
        return None
    allp = np.concatenate(pts)
    x0, y0 = np.floor(allp.min(0) - pad)
    x1, y1 = np.ceil(allp.max(0) + pad)
    x0, y0 = max(x0, -margin), max(y0, -margin)
    x1, y1 = min(x1, SIZE[0] + margin), min(y1, SIZE[1] + margin)
    if x1 - x0 < 2 or y1 - y0 < 2:
        return None
    return int(x0), int(y0), int(x1), int(y1)


def _sprite(img, x0, y0, depth):
    bb = img.getbbox()
    if not bb:
        return None
    return Sprite(img, (x0, y0), None, (bb[0] + x0, bb[1] + y0, bb[2] + x0, bb[3] + y0), depth, None)


def shape_sprite(tones, depth, ss=2, ol=5.0):
    """One flat shape in a few tones, cropped to its box: tones = [(colour, [screen polygons])]; the first tone is the
    whole silhouette, each later one is painted over it (inside); one ink outline round the silhouette. A Sprite or
    None. (Rule S7 and the house look: flat tones, one outline, no glow, no see-through.)"""
    if not tones or not tones[0][1]:
        return None
    olp = ol * SEA.LINE * SIZE[0] / 1080
    box = _crop([p for _, ps in tones for p in ps], olp * 2 + 4)
    if box is None:
        return None
    x0, y0, x1, y1 = box
    w, h = (x1 - x0) * ss, (y1 - y0) * ss
    tr = lambda p: [((x - x0) * ss, (y - y0) * ss) for x, y in p]
    mask = Image.new('L', (w, h), 0)
    dm = ImageDraw.Draw(mask)
    for p in tones[0][1]:
        if len(p) > 2:
            dm.polygon(tr(p), fill=255)
    rgb = Image.new('RGB', (w, h), tones[0][0])
    dr = ImageDraw.Draw(rgb)
    for col, ps in tones[1:]:
        for p in ps:
            if len(p) > 2:
                dr.polygon(tr(p), fill=col)
    m = np.asarray(mask) > 0
    k = max(3, int(round(olp * ss)) | 1)
    outer = np.asarray(mask.filter(ImageFilter.MaxFilter(k))) > 0
    arr = np.asarray(rgb).copy()
    arr[outer & ~m] = INK
    img = Image.fromarray(np.dstack([arr, (outer * 255).astype(np.uint8)]), 'RGBA')
    if ss > 1:
        small = np.asarray(img.resize((x1 - x0, y1 - y0), Image.LANCZOS)).copy()
        small[..., 3][small[..., 3] < 10] = 0
        img = Image.fromarray(small, 'RGBA')
    return _sprite(img, x0, y0, depth)


def pieces_sprite(items, depth, ss=2, ol=4.0):
    """Separate flat pieces, each with its OWN ink outline, drawn in order (far first): items = [(screen polygon,
    colour, inner polygon or None, inner colour)]. Smoke clumps, flying bits: they overlap as separate things, never
    melting into one cloud. A Sprite or None."""
    items = [it for it in items if len(it[0]) > 2]
    if not items:
        return None
    olp = ol * SEA.LINE * SIZE[0] / 1080
    box = _crop([it[0] for it in items], olp * 2 + 4)
    if box is None:
        return None
    x0, y0, x1, y1 = box
    w, h = (x1 - x0) * ss, (y1 - y0) * ss
    img = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    for pts, col, inner, icol in items:
        P = np.asarray(pts, float)
        c = P.mean(0)
        v = P - c
        L = np.linalg.norm(v, axis=1, keepdims=True) + 1e-6
        ink = c + v * (L + olp) / L                     # the outline: the piece grown by one line's width
        d.polygon([((x - x0) * ss, (y - y0) * ss) for x, y in ink], fill=INK + (255,))
        d.polygon([((x - x0) * ss, (y - y0) * ss) for x, y in P], fill=tuple(col) + (255,))
        if inner is not None and len(inner) > 2:
            d.polygon([((x - x0) * ss, (y - y0) * ss) for x, y in inner], fill=tuple(icol) + (255,))
    if ss > 1:
        small = np.asarray(img.resize((x1 - x0, y1 - y0), Image.LANCZOS)).copy()
        small[..., 3][small[..., 3] < 10] = 0
        img = Image.fromarray(small, 'RGBA')
    return _sprite(img, x0, y0, depth)


def lumps_sprite(cam, lumps, depth, ss=2, ol=5.0, cols=None, floor=None):
    """Lumps [(world centre, radius m, lit?, velocity)] as one flat shape (a Sprite, cropped), or None. Each lump is
    a teardrop: round at the front, drawn out into a tail behind it by its speed (thrown water streams; a falling
    drop points down), so the water reads as water, never as cotton wool or a row of coins."""
    cols = cols or WATER
    sil, lit = [], []
    for p, r, is_lit, v in lumps:
        p = np.asarray(p, float)
        s, d = cam.screen(p)
        if d < 1.0:
            continue
        rp = cam.focal * r / d
        x, y = s[0], s[1]
        if x < -rp * 4 - 60 or y < -rp * 4 - 60 or x > SIZE[0] + rp * 4 + 60 or y > SIZE[1] + rp * 4 + 60:
            continue
        q = p - np.asarray(v) * (0.13 if v[2] > 0 else 0.07)       # where it was a moment ago
        if floor is not None and q[2] < floor:                       # never below its source (GTA v5 note 3: a
            q = p + (q - p) * max(0.0, (p[2] - floor)) / max(1e-6, p[2] - q[2])   # jet's tail went through the
        tx, ty = cam.screen(q)[0]                                    # pavement): cut back along its own line
        sil.append(_teardrop(x, y, tx, ty, rp, r))
        if is_lit:                       # the lit side faces the sunset (left) and the sky: smaller, up and left
            o = rp * 0.28
            lit.append(_teardrop(x - o, y - o, tx - o, ty - o, rp * 0.6, r))
    if not sil:
        return None
    return shape_sprite([(cols[1], sil), (cols[0], lit)], depth, ss, ol)


FIRE = ((172, 48, 40), (246, 126, 40), (255, 214, 96))     # edge, middle, core


PUFF_COLS = {'smoke': ((92, 78, 88), (46, 40, 50)),       # (lit, shadow): the lit side faces the sunset (left)
             'steam': ((242, 232, 238), (196, 182, 206)),
             'dust': ((206, 186, 168), (156, 140, 134))}


WIND = np.array([3.0, 0.0, 0.0])                          # m/s: the flare's flame leans right; smoke drifts right


def _blob(x, y, r, seed, n=11, squash=1.0, rough=0.22):
    """A lumpy round outline (screen): n soft lobes of different sizes, hand-cut, never points (rule S7)."""
    rng = np.random.default_rng(int(seed) % (1 << 31))
    a0 = rng.uniform(0, 2 * math.pi)
    rad = rng.uniform(1 - rough, 1.0, n)
    pts = []
    for i in range(n * 3):
        f = i / 3
        i0, i1 = int(f) % n, (int(f) + 1) % n
        w = f - int(f)
        rr = rad[i0] + (rad[i1] - rad[i0]) * (3 * w * w - 2 * w * w * w) + 0.06 * math.sin(math.pi * w)
        a = a0 + 2 * math.pi * f / n
        pts.append((x + r * rr * math.cos(a), y + r * rr * squash * math.sin(a)))
    return pts


def _scaled(pts, k, dx=0.0, dy=0.0):
    P = np.asarray(pts, float)
    c = P.mean(0)
    return [tuple(q) for q in c + (P - c) * k + (dx, dy)]


def fireball_lumps(centre, size, age, seed):
    """The fireball at `age` s: [(world centre, radius m)]. It bursts out fast (most of its size in 0.15 s), taller
    than wide, rising; it is gone by 1.0 s (its smoke, spawned by the film, carries on)."""
    if not (0.0 <= age <= 1.0):
        return []
    rng = np.random.default_rng(seed)
    n = 15
    d = rng.normal(0, 1, (n, 3))
    d[:, 2] = np.abs(d[:, 2]) * 2.0 + 0.6                 # mostly up: a tall column, taller than wide
    d[:, :2] *= 0.7
    d /= np.linalg.norm(d, axis=1, keepdims=True)
    D = size * rng.uniform(0.25, 1.25, n)
    r = size * rng.uniform(0.32, 0.55, n)
    e = 1 - math.exp(-age / 0.07)
    end = 1.0 if age < 0.78 else max(0.0, (1.0 - age) / 0.22)   # it burns out: the lumps shrink away
    c = np.asarray(centre, float) + np.array([0, 0, 5.0 * age])
    return [(c + d[i] * D[i] * e, r[i] * (0.45 + 0.55 * e) * (1 + 0.35 * age) * end) for i in range(n) if end > 0]


def fireball_sprite(cam, centre, size, age, seed, depth):
    """The fireball as one flat shape: dark red edge, orange, a yellow core that burns down first."""
    lumps = fireball_lumps(centre, size, age, seed)
    if not lumps:
        return None
    blobs = []
    for i, (p, r) in enumerate(lumps):
        s, d = cam.screen(p)
        if d < 1.0 or r <= 0:
            continue
        blobs.append(_blob(s[0], s[1], cam.focal * r / d, seed * 31 + i, n=9))
    if not blobs:
        return None
    ko = max(0.0, 0.78 - 0.55 * age)                      # the orange shrinks as it cools
    ky = max(0.0, 0.8 * (1 - age / 0.42))                 # the yellow core goes first
    cy = max(y for b in blobs for _, y in b) - min(y for b in blobs for _, y in b)
    tones = [(R_tint(FIRE[0]), blobs)]
    if ko > 0.05:
        tones.append((R_tint(FIRE[1]), [_scaled(b, ko, 0, cy * 0.06) for b in blobs]))
    if ky > 0.3:              # one joined core from the middle lumps (smaller, it would break into yellow freckles)
        mid = np.mean([np.mean(b, 0) for b in blobs], 0)
        core = sorted(blobs, key=lambda b: np.linalg.norm(np.mean(b, 0) - mid))[:6]
        tones.append((FIRE[2], [_scaled(b, ky, 0, cy * 0.1) for b in core]))
    return shape_sprite(tones, depth, ol=5.0)


def R_tint(c):
    """Dusk tint, as the rig's (fires keep their heat: a light touch)."""
    tr, tg, tb, tk = SEA.DUSK_TINT
    tk *= 0.35
    return tuple(int(c[i] * (1 - tk) + (tr, tg, tb)[i] * tk) for i in range(3))


class Puff:
    """One clump of smoke, steam or dust: born at t0 at p0 (world) thrown at v0 (slowed by the air, k per s), rising
    at `rise` m/s and drifting with the wind, growing from r0 to r1 m; at the end of its life it shrinks away."""
    __slots__ = ('t0', 'p0', 'v0', 'rise', 'r0', 'r1', 'tau', 'life', 'kind', 'seed', 'k')

    def __init__(self, t0, p0, v0, rise, r0, r1, life, kind, seed, tau=0.8, k=2.5):
        self.t0, self.p0, self.v0 = t0, np.asarray(p0, float), np.asarray(v0, float)
        self.rise, self.r0, self.r1, self.life, self.kind, self.seed, self.tau, self.k = \
            rise, r0, r1, life, kind, seed, tau, k

    def at(self, t):
        u = t - self.t0
        if u < 0 or u > self.life:
            return None
        g = (1 - math.exp(-self.k * u)) / self.k
        wind = WIND * (0.5 if self.kind == 'dust' else 1.0)
        p = self.p0 + self.v0 * g + wind * u + np.array([0, 0, self.rise * u])
        r = self.r0 + (self.r1 - self.r0) * (1 - math.exp(-u / self.tau))
        r *= min(1.0, (self.life - u) / 0.7)
        if p[2] + r < 0 or r <= 0.05:                     # a dust clump sinking into the sea is gone
            return None
        return p, r


def puffs_sprite(cam, puffs, t, depth, ol=4.0):
    """Clumps drawn far to near, each its own lumpy blob with its own outline and a lit side up and to the left."""
    live = []
    for pf in puffs:
        st = pf.at(t)
        if st is None:
            continue
        p, r = st
        s, d = cam.screen(p)
        if d < 1.0:
            continue
        rp = cam.focal * r / d
        if rp < 1.5 or s[1] < -rp - 40 or s[0] < -rp - 40 or s[0] > SIZE[0] + rp + 40 or s[1] > SIZE[1] + rp:
            continue
        live.append((d, s, rp, pf))
    if not live:
        return None
    items = []
    for d, s, rp, pf in sorted(live, key=lambda q: -q[0]):
        lit, shadow = PUFF_COLS[pf.kind]
        b = _blob(s[0], s[1], rp, pf.seed, n=9, squash=0.9)
        items.append((b, shadow, _scaled(b, 0.62, -rp * 0.2, -rp * 0.22), lit))
    return pieces_sprite(items, depth, ol=ol)


def fire_sprite(cam, base, along, half, height, t, seed, depth, n=4):
    """Flames licking out of a hole: n tongues standing on a line (world: base +- along * half m), each its own
    height, leaning right with the wind, flickering (a new shape every 3 frames at 24 fps); orange with a yellow
    heart, one outline round them all."""
    rng = np.random.default_rng(seed * 977 + int(t * 8))
    outer, inner = [], []
    along = np.asarray(along, float)
    for i in range(n):
        f = (i + 0.5) / n * 2 - 1
        b = np.asarray(base, float) + along * half * f * 0.85
        (sx, sy), d = cam.screen(b)
        if d < 1.0:
            continue
        k = cam.focal / d
        h = height * rng.uniform(0.55, 1.0) * (1.0 - 0.3 * abs(f))
        wd = half / n * 1.5 * rng.uniform(0.8, 1.2)
        for shrink, lst in ((0.0, outer), (0.45, inner)):
            hh = h * (1 - shrink * 0.55)
            pts = []
            m = 9
            for side in (1, -1):
                rng2 = np.random.default_rng(seed * 13 + i * 7 + int(t * 8) + (side > 0))
                for j in (range(m) if side > 0 else range(m - 1, -1, -1)):
                    g = j / (m - 1)
                    w = wd * math.sin(math.pi * min(1.0, g * 1.1 + 0.08)) * (1 - shrink) + 0.25
                    lean = 0.55 * hh * g ** 1.5                     # bending over with the wind
                    x = sx + (lean + side * w * (1 + 0.22 * rng2.uniform(-1, 1))) * k
                    pts.append((x, sy - hh * g * k))
            lst.append(pts)
    if not outer:
        return None
    return shape_sprite([(R_tint(FIRE[1]), outer), (FIRE[2], inner)], depth, ol=5.0)


def chunk_poly(cam, p, size, ang, seed):
    """A flying bit of the rig on screen: an uneven 4-6 sided chunk (never a stick: no motion lines), turning."""
    s, d = cam.screen(p)
    if d < 1.0:
        return None
    r = cam.focal * size / d
    if r < 1.2:
        r = 1.2
    rng = np.random.default_rng(seed)
    nv = int(rng.integers(4, 7))
    rad = rng.uniform(0.55, 1.0, nv)
    sq = rng.uniform(0.6, 1.0)
    a = np.linspace(0, 2 * math.pi, nv, endpoint=False) + rng.uniform(-0.3, 0.3, nv)
    ca, sa = math.cos(ang), math.sin(ang)
    pts = []
    for rr, aa in zip(rad, a):
        x, y = r * rr * math.cos(aa), r * rr * sq * math.sin(aa)
        pts.append((s[0] + x * ca - y * sa, s[1] + x * sa + y * ca))
    return pts
