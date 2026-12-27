#!/usr/bin/env python3
"""MAP  places_library: the Royal Library at Windsor as set pieces, and the rare cards and their binder lying or standing on things (Sam, 26 Dec; notes/royal-library-cards-job.md).
Drawn from references/props/royal-library-cards/library-windsor-royal-library-arthistoryfestival.jpg. The whole room in one line: `ready: royal library` (story/ready-places.txt).

  oak bookcase ....... wide, high; bays: how many cases side by side; shelves; old leather books on every one (`at X 0` on the floor, `at X 2.95` up on the gallery)
  library gallery .... the walkway over the cases: its oak edge, its underside, its iron railing (wide; deep: how far it stands out)
  library window ..... the tall bright window in its oak recess (arched stone bars)
  ebony case ......... black, inlaid with ivory leaves, books in its foot, a glass top; shows manuscripts | cards | nothing; sides 4 | 8
  library carpet ..... the long red carpet: a border and small lozenges
  library chair ...... carved black, dark red leather
  bracket clock ...... the small arched clock that stands on a case
  miniatures panel ... an upright gilt board of round portraits (n)
  rare card .......... card cindermoth | tidebell | lampowl | goldhorn | mosshog, or charizard | blastoise | pikachu | kangaskhan | arceus; cased 1; lies face | back | stands      (cards.py draws them)
  card binder ........ lies open | shut; page 0 to 1: a leaf turning; first: which two pages (0: the King's own 18 finished cards, cards.HIS18)

Lines and shapes: places_furniture.Fr. Nothing here has letters on it.
"""
import math
import random

import cards as C
from body import INK
from places_furniture import DT, LW, Fr, lt, piece
from setparts import dk, mix

OAK, EBONY, IVORY, RED = (176, 116, 62), (44, 38, 42), (232, 222, 196), (142, 38, 44)
GILT, FELT = (206, 166, 82), (150, 44, 54)
OLD = ((122, 70, 44), (98, 56, 40), (146, 92, 54), (134, 44, 42), (104, 34, 42), (58, 84, 66), (52, 68, 92), (188, 158, 110), (74, 54, 48), (168, 112, 60))


def tint(img, cam, q, colour, alpha):
    """A flat see-through patch with a smooth edge (light on a glass top)."""
    from PIL import Image, ImageDraw
    if not q:
        return
    P = [cam.P(*c) for c in q]
    x0, y0 = max(0, int(min(c[0] for c in P)) - 1), max(0, int(min(c[1] for c in P)) - 1)
    x1, y1 = min(img.width, int(max(c[0] for c in P)) + 2), min(img.height, int(max(c[1] for c in P)) + 2)
    if x1 <= x0 or y1 <= y0:
        return
    m = Image.new('L', ((x1 - x0) * 4, (y1 - y0) * 4), 0)
    ImageDraw.Draw(m).polygon([((c[0] - x0) * 4, (c[1] - y0) * 4) for c in P], fill=int(255 * alpha))
    img.paste(Image.new(img.mode, (x1 - x0, y1 - y0), tuple(colour) + ((255,) if img.mode == 'RGBA' else ())), (x0, y0), m.resize((x1 - x0, y1 - y0), Image.BOX))


def _row(F, r, u0, u1, v, z, high, tall):
    """One shelf of old books: sets of the same binding side by side, gold bands on their backs, a few lower ones. Only what stands at the front is drawn."""
    u, small = u0, F.near(0, v, z) > 9.
    while u < u1 - .02:
        c, n = r.choice(OLD), r.randint(3, 9)
        bw, bh = r.uniform(.030, .052), min(high - .035, tall * r.uniform(.78, .98))
        if r.random() < .06:                                                          # a gap, and the shelf's dark back
            u += r.uniform(.04, .09)
        for _ in range(n):
            if u + bw > u1:
                u = u1
                break
            h = bh * r.uniform(.985, 1.015)
            b = (u, u + bw, v, v + .01, z, z + h)
            F.poly([(u, v, z), (u + bw, v, z), (u + bw, v, z + h), (u, v, z + h)], mix(c, dk(c, .85), r.random()), INK, DT * (.7 if small else .9))
            for q, k in ((.10, .13), (.80, .84)) + (((.60, .72),) if bw > .038 else ()):
                F.poly([(b[0] + .003, v, z + h * q), (b[1] - .003, v, z + h * q), (b[1] - .003, v, z + h * k), (b[0] + .003, v, z + h * k)], GILT if k - q < .1 else mix(c, (200, 60, 50), .4), None)
            u += bw


@piece('oak bookcase', (3.0, .36, 2.75), {'bays': 'n', 'shelves': 'n'}, {'bays': 3, 'shelves': 6})
def oak_bookcase(p, img, cam, a, t):
    """A run of oak cases to the ceiling of their floor: posts between the bays, a cornice, a plinth, the biggest books at the bottom."""
    F = Fr(a, p)
    w, d, h = F.w / 2, F.d / 2, F.h
    c = a['colour'] or OAK
    whole = (-w, w, -d, d, 0, h)
    F.box(whole, c)
    if not F.seen(whole, 'front'):
        return
    r = random.Random(int(a.get('seed', 0)) * 31 + 7)
    n, m = max(1, int(a['bays'])), max(2, int(a['shelves']))
    foot, top, post = .14, .16, .045
    bw = 2 * w / n
    hs = [1.35 - .5 * i / (m - 1) for i in range(m)]
    k = (h - foot - top) / sum(hs)
    back = -d + .10                                                                   # how far in the books' backs stand
    for i in sorted(range(n), key=lambda i: -abs(-w + (i + .5) * bw - F.lens[0])):
        u0, u1 = -w + i * bw + post, -w + (i + 1) * bw - post
        F.poly([(u0, back, foot), (u1, back, foot), (u1, back, h - top), (u0, back, h - top)], dk(c, .34), INK, DT)
        z = foot
        for s in hs:
            _row(F, r, u0 + .004, u1 - .004, back, z, s * k - .03, s * k - .05)
            z += s * k
        for u, sees in ((u0, F.lens[0] > u0), (u1, F.lens[0] < u1)):                     # the inside of a post
            if sees:
                F.poly([(u, -d, foot), (u, back, foot), (u, back, h - top), (u, -d, h - top)], dk(c, .72), INK, DT)
        z = foot
        for j, s in enumerate(hs):
            if j:
                if F.lens[2] > z:
                    F.poly([(u0, -d, z), (u1, -d, z), (u1, back, z), (u0, back, z)], lt(c, .1), INK, DT)
                elif F.lens[2] < z - .03:
                    F.poly([(u0, -d, z - .03), (u1, -d, z - .03), (u1, back, z - .03), (u0, back, z - .03)], dk(c, .6), INK, DT)
                F.poly([(u0, -d, z - .03), (u1, -d, z - .03), (u1, -d, z), (u0, -d, z)], lt(c, .06), INK, DT)
            z += s * k
    at = F.on(whole, 'front')
    for i in range(n):
        for q in (i * bw, (i + 1) * bw - post):
            F.rect(at, q, q + post, foot, h - top, c)
            F.line([at(q + post / 2, foot + .06), at(q + post / 2, h - top - .06)], dk(c, .7), .9)
    F.rect(at, 0, 2 * w, 0, foot, dk(c, .9))
    F.rect(at, 0, 2 * w, h - top, h, lt(c, .08))
    F.rect(at, 0, 2 * w, h - .05, h, lt(c, .2))
    F.line([at(0, h - top + .035), at(2 * w, h - top + .035)], dk(c, .7), .9)


@piece('library gallery', (6., .95, 1.25), {'rail': 'n'}, {'rail': 1})
def library_gallery(p, img, cam, a, t):
    """The walkway over the cases: an oak edge with its mouldings, a panelled underside, and an iron railing of crossed bars."""
    F = Fr(a, p)
    w, d = F.w / 2, F.d / 2
    c, iron = a['colour'] or OAK, a['second'] or (62, 60, 66)
    thick = .22
    b = (-w, w, -d, d, 0, thick)
    F.box(b, c)
    if F.seen(b, 'bottom'):
        n = max(2, int(round(F.w / .9)))
        for i in range(n):
            u0, u1 = -w + (i + .1) * F.w / n, -w + (i + .9) * F.w / n
            F.poly([(u0, -d + .14, 0), (u1, -d + .14, 0), (u1, d - .1, 0), (u0, d - .1, 0)], dk(c, .8), INK, DT)
    if F.seen(b, 'front'):
        at = F.on(b, 'front')
        F.rect(at, 0, F.w, thick - .05, thick, lt(c, .22))
        F.rect(at, 0, F.w, 0, .035, dk(c, .84))
    if a['rail']:
        v, z0, z1 = -d + .06, thick + .05, F.h
        n = max(1, int(round(F.w / .85)))
        s = F.w / n
        for i in range(n):
            u = -w + i * s
            for q in (((u, z0), (u + s, z1 - .12)), ((u, z1 - .12), (u + s, z0))):
                F.leg((q[0][0], v, q[0][1]), (q[1][0], v, q[1][1]), .009, iron, DT * .7)
            F.oval(lambda x, y: (x, v, y), u + s / 2, (z0 + z1 - .12) / 2, .055, fill=mix(iron, GILT, .55))
        for z in (z0, z1 - .12):
            F.leg((-w, v, z), (w, v, z), .012, iron, DT * .7)
        for i in range(n + 1):
            F.leg((-w + i * s, v, thick), (-w + i * s, v, z1), .016, iron, DT * .8)
        F.box((-w, w, v - .03, v + .03, z1 - .04, z1), dk(c, .8), DT)


@piece('library window', (1.5, .12, 2.6), {'glass': 'c'}, {'glass': (246, 246, 232)}, wall=True)
def library_window(p, img, cam, a, t):
    """The tall window of a castle: an oak surround, cream stone, three arched lights with a bar across, and pale daylight behind."""
    F = Fr(a, p)
    w, d, h = F.w / 2, F.d / 2, F.h
    c, stone, g = a['colour'] or OAK, a['second'] or (222, 212, 188), a['glass']
    b = (-w, w, -d, d, 0, h)
    F.box(b, c)
    if not F.seen(b, 'front'):
        return
    at = F.on(b, 'front')
    F.rect(at, .10, F.w - .10, .08, h - .10, stone, LW)
    n = 3
    s = (F.w - .28) / n
    top = h - .42
    for i in range(n):
        u0, u1 = .14 + i * s + .03, .14 + (i + 1) * s - .03
        m, q = (u0 + u1) / 2, (u1 - u0)
        arch = [at(u0, .13), at(u1, .13), at(u1, top)] + [at(u1 - q * (1 - math.cos(e)), top + q * .95 * math.sin(e)) for e in (.25, .5, .75, 1.0)] + [at(u0 + q * (1 - math.cos(e)), top + q * .95 * math.sin(e)) for e in (1.0, .75, .5, .25)] + [at(u0, top)]
        F.poly(arch, g, INK, DT)
        F.poly([at(u0, .13), at(u1, .13), at(u1, .62), at(m, .74), at(u0, .66)], (190, 206, 176), INK, .8)                          # the park below
        F.rect(at, u0, u1, h * .52, h * .52 + .05, stone)
        for e in (.3, .78):
            F.line([at(u0, .13 + (top - .13) * e), at(u1, .13 + (top - .13) * e)], (150, 146, 134), .8)
        F.line([at(m, .13), at(m, top)], (150, 146, 134), .8)


def _leaf(F, at, s, t, L, up=False):
    """The ivory inlay: a stem with a flower in its middle and pairs of leaves."""
    q = (lambda x, y: at(s + y, t + x)) if up else (lambda x, y: at(s + x, t + y))
    F.line([q(-L, 0), q(L, 0)], IVORY, 1.1)
    n = max(2, int(L / .035))
    for i in range(1, n + 1):
        for g in (-1, 1):
            x = g * L * i / n
            for e in (-1, 1):
                F.poly([q(x, 0), q(x - g * .012, e * .016), q(x - g * .032, e * .018), q(x - g * .022, e * .004)], IVORY, IVORY, .5)
    F.poly([q(.017 * math.cos(k * math.pi / 5) * (1 if k % 2 else .55), .017 * math.sin(k * math.pi / 5) * (1 if k % 2 else .55)) for k in range(10)], IVORY, IVORY, .5)


def _shows(F, what, w, d, z, r, seed):
    """What lies on the red felt under the glass."""
    top = lambda s, t: (s, t, z)                                                      # noqa: E731
    if what == 'cards':
        n = max(2, int((2 * w - .1) / .15))
        names = [C.HIS[(i + seed) % 4] for i in range(n)]
        px = F.pc.L.ppm(max(.3, F.near(0, 0, z)))
        for j, v in enumerate((-.5, .16) if d > .24 else (-.3,)):
            for i, m in enumerate(names):
                u = -w + .05 + (i + .5) * (2 * w - .1) / n
                C.lay(F, lambda s, t_, u=u, v=v: top(u - C.SLAB[0] / 2 + s, v * d + t_), C.slab(m if not j else C.HIS[(i + seed + 2) % 4], px), .8)
    elif what == 'manuscripts':
        n = max(1, int(2 * w / .52))
        for i in range(n):
            u, v = -w + (i + .5) * 2 * w / n, r.uniform(-.03, .03)
            g = math.radians(r.uniform(-7, 7))
            at = lambda x, y, u=u, v=v, g=g: top(u + x * math.cos(g) - y * math.sin(g), v + x * math.sin(g) + y * math.cos(g))      # noqa: E731
            F.poly([at(-.175, -.125), at(.175, -.125), at(.175, .125), at(-.175, .125)], (112, 62, 42), INK, DT)
            for q in (-1, 1):
                F.poly([at(0, -.112), at(q * .160, -.118), at(q * .160, .112), at(0, .118)], (240, 230, 200), INK, DT)
                for k in range(6):
                    if q > 0 or k > 2:
                        F.line([at(q * .022, .082 - k * .032), at(q * r.uniform(.11, .14), .082 - k * .032)], (128, 104, 82), .9)
                if q < 0:
                    F.poly([at(-.135, .015), at(-.03, .015), at(-.03, .095), at(-.135, .095)], (74, 104, 142), INK, .8)
                    F.poly([at(-.105, .030), at(-.06, .030), at(-.082, .080)], GILT, None)


@piece('ebony case', (1.7, .85, .92), {'shows': 's', 'sides': 'n'}, {'shows': 'manuscripts', 'sides': 4})
def ebony_case(p, img, cam, a, t):
    """A black display table: a plinth, an open foot with books in it, ivory leaves let into its sides, red felt under a flat glass top."""
    F = Fr(a, p)
    F.shadow(img, cam)
    w, d, h = F.w / 2, F.d / 2, F.h
    c = a['colour'] or EBONY
    r = random.Random(int(a.get('seed', 0)) * 17 + 3)
    k = min(w, d) * .55 if a['sides'] == 8 else 0.

    def ring(q, z):
        W_, D_ = w - q, d - q
        if not k:
            return [(-W_, -D_, z), (W_, -D_, z), (W_, D_, z), (-W_, D_, z)]
        e = k - q * .4
        return [(-W_ + e, -D_, z), (W_ - e, -D_, z), (W_, -D_ + e, z), (W_, D_ - e, z), (W_ - e, D_, z), (-W_ + e, D_, z), (-W_, D_ - e, z), (-W_, -D_ + e, z)]
    n = len(ring(0, 0))
    lo, hi = .10, h - .24

    def walls(q, z0, z1, col, deco=None):
        A, B = ring(q, z0), ring(q, z1)
        faces = []
        for i in range(n):
            j = (i + 1) % n
            (x0, y0, _), (x1, y1, _) = A[i], A[j]
            nx, ny = y1 - y0, -(x1 - x0)
            if (F.lens[0] - x0) * nx + (F.lens[1] - y0) * ny > 0:
                faces.append((-F.near((x0 + x1) / 2, (y0 + y1) / 2, z0), i, j))
        for _, i, j in sorted(faces):
            F.poly([A[i], A[j], B[j], B[i]], dk(col, 1. if abs(A[i][1] - A[j][1]) < 1e-6 else .86), INK, LW)
            if deco:
                L = math.dist(A[i], A[j])
                deco(lambda s, t_, P=A[i], Q=A[j], L=L, z0=z0: (P[0] + (Q[0] - P[0]) * s / L, P[1] + (Q[1] - P[1]) * s / L, z0 + t_), L, z1 - z0)

    def foot(at, L, H):
        if L < .3:
            return
        m = .11
        F.rect(at, m, L - m, .03, H - .03, dk(c, .55), DT)                             # the open foot, old books inside
        u, rr = m + .012, random.Random(int(L * 1000))
        while u < L - m - .05:
            q, bw, bh = rr.choice(OLD), rr.uniform(.03, .05), (H - .1) * rr.uniform(.78, .98)
            F.rect(at, u, u + bw, .035, .035 + bh, q, .9)
            F.rect(at, u + .004, u + bw - .004, .035 + bh * .82, .035 + bh * .86, GILT, line=None)
            u += bw
        for x in (m / 2, L - m / 2):
            _leaf(F, at, x, H / 2, H * .34, up=True)

    def frieze(at, L, H):
        if L > .25:
            F.line([at(.03, .02), at(L - .03, .02)], (110, 100, 100), .9)
            _leaf(F, at, L / 2, H * .52, min(.26, L * .28))
    walls(-.012, 0, lo, c)
    walls(.03, lo, hi, c, foot)
    walls(0., hi, h - .03, c, frieze)
    walls(-.012, h - .03, h, lt(c, .12))
    if F.lens[2] > h:
        F.poly(ring(-.012, h), lt(c, .16), INK, LW)
        F.poly(ring(.045, h), mix(c, GILT, .5), INK, DT)
        F.poly(ring(.055, h), FELT, INK, DT)
        _shows(F, a['shows'], w - .10 - k * .45, d - .08, h, r, int(a.get('seed', 0)))
        G = ring(.055, h)                                                             # the glass: two hard-edged slants of light
        x0, x1 = min(q[0] for q in G), max(q[0] for q in G)
        y0, y1 = min(q[1] for q in G), max(q[1] for q in G)
        lim = k * .95
        for s0, s1 in ((.14, .24), (.28, .31), (.70, .77)):
            u0, u1 = x0 + (x1 - x0) * s0, x0 + (x1 - x0) * s1
            tint(img, cam, F.two([(u0, y0, h), (u1, y0, h), (min(x1, u1 + .22 - lim * .2), y1, h), (min(x1, u0 + .22 - lim * .2), y1, h)]), (255, 255, 255), .26)


@piece('library chair', (.56, .56, 1.12))
def library_chair(p, img, cam, a, t):
    """A carved black chair: turned legs, a red leather seat, a red panel in a black frame, a carved crest and two knobs."""
    F = Fr(a, p)
    F.shadow(img, cam, .01)
    w, d, h = F.w / 2, F.d / 2, F.h
    c, s = a['colour'] or EBONY, a['second'] or RED
    items = []
    for q in (-1, 1):
        for v in (-d + .04, d - .05):
            b = (q * (w - .04) - .026, q * (w - .04) + .026, v - .026, v + .026, 0, .43)

            def leg(b=b, u=q * (w - .04), v=v):
                F.drum(u, v, 0, .43, .020, .024, c)
                for z in (.08, .22, .34):
                    F.drum(u, v, z - .014, z + .014, .032, .032, lt(c, .1), lw=DT)
            items.append((b, leg))
        b = (q * (w - .04) - .025, q * (w - .04) + .025, d - .07, d - .02, .47, h - .08)

        def post(b=b, u=q * (w - .04)):
            F.box(b, c)
            F.drum(u, d - .045, h - .08, h - .055, .02, .034, lt(c, .1), lw=DT)
            F.drum(u, d - .045, h - .055, h, .034, .008, c, lw=DT)
        items.append((b, post))
    b = (-w + .03, w - .03, -d + .03, d - .03, .13, .16)
    items.append((b, lambda: [F.box((q * (w - .04) - .012, q * (w - .04) + .012, -d + .04, d - .05, .13, .16), c, DT) for q in (-1, 1)]))
    k = (-w, w, -d, d - .01, .40, .44)
    items.append((k, lambda: F.box(k, c)))
    e = (-w + .02, w - .02, -d + .015, d - .08, .44, .50)
    items.append((e, lambda: F.cushion(e, s, .025)))
    m = (-w + .065, w - .065, d - .062, d - .028, .60, h - .10)

    def panel():
        F.box(m, c)
        for f in ('front', 'back'):
            if F.seen(m, f):
                at, L, H = F.on(m, f), m[1] - m[0], m[5] - m[4]
                F.rect(at, .035, L - .035, .035, H - .06, s)
                if f == 'front':
                    for i in range(5):
                        for z in (.05, H - .075):
                            F.oval(at, .05 + i * (L - .1) / 4, z, .006, fill=GILT, lw=.6, n=8)
                crest = [at(L * i / 24, H - .02 + .055 * math.sin(math.pi * i / 24) + .014 * abs(math.sin(i * math.pi / 4))) for i in range(25)]
                F.poly([at(0, H - .045)] + crest + [at(L, H - .045)], lt(c, .06), INK, LW)
                for i in range(5):
                    F.oval(at, L * (.18 + .16 * i), H - .012 + .02 * math.sin(math.pi * (.18 + .16 * i)), .014, fill=lt(c, .22), lw=.8, n=12)
    items.append((m, panel))
    F.parts(items)


@piece('bracket clock', (.30, .20, .46))
def bracket_clock(p, img, cam, a, t):
    """A small silver-grey clock with an arched top on four feet."""
    F = Fr(a, p)
    w, d, h = F.w / 2, F.d / 2, F.h
    c = a['colour'] or (196, 196, 190)
    F.box((-w, w, -d, d, 0, .05), dk(c, .55))
    b = (-w + .025, w - .025, -d + .02, d - .02, .05, h - .13)
    F.box(b, c)
    arch = lambda v: [(-w + .025, v, h - .13)] + [((w - .025) * -math.cos(math.pi * i / 12), v, h - .13 + .09 * math.sin(math.pi * i / 12)) for i in range(13)] + [(w - .025, v, h - .13)]      # noqa: E731
    F.hull(arch(-d + .02) + arch(d - .02), dk(c, .84))
    f = 'front' if F.seen(b, 'front') else 'back'
    F.poly(arch(-d + .02 if f == 'front' else d - .02), c, INK, LW)
    F.drum(0, 0, h - .045, h, .018, .006, GILT, lw=DT)
    if f == 'front':
        at = F.on(b, 'front')
        L, m = b[1] - b[0], .165
        F.oval(at, L / 2, m, .092, fill=GILT)
        F.oval(at, L / 2, m, .078, fill=(248, 244, 230))
        for i in range(12):
            e = math.pi * i / 6
            F.line([at(L / 2 + .062 * math.cos(e), m + .062 * math.sin(e)), at(L / 2 + .072 * math.cos(e), m + .072 * math.sin(e))], INK, 1.)
        F.line([at(L / 2, m), at(L / 2 - .030, m + .028)], INK, 1.8)
        F.line([at(L / 2, m), at(L / 2 + .038, m + .044)], INK, 1.4)
        for u in (.025, L - .025):
            F.line([at(u, .01), at(u, .24)], GILT, 1.6)


@piece('miniatures panel', (.42, .06, 1.9), {'n': 'n'}, {'n': 5}, wall=True)
def miniatures_panel(p, img, cam, a, t):
    """An upright gilt board of round portraits, each a plain head and shoulders of its own."""
    F = Fr(a, p)
    w, d, h = F.w / 2, F.d / 2, F.h
    b = (-w, w, -d, d, 0, h)
    F.box(b, a['colour'] or EBONY)
    if not F.seen(b, 'front'):
        return
    at, r = F.on(b, 'front'), random.Random(int(a.get('seed', 0)) + 5)
    F.rect(at, .035, F.w - .035, .035, h - .035, a['second'] or (226, 196, 108))
    n = int(a['n'])
    s = (h - .07) / n
    R = min(s * .43, w - .05)
    for i in range(n):
        x, y = w, .035 + (i + .5) * s
        F.oval(at, x, y, R, fill=EBONY)
        bg = r.choice(((96, 126, 146), (112, 132, 108), (128, 112, 132)))
        F.oval(at, x, y, R * .86, fill=bg)
        coat, hair, skin = r.choice(((122, 40, 46), (52, 62, 92), (72, 58, 52), (62, 88, 72))), r.choice(((74, 50, 38), (196, 190, 180), (150, 104, 60))), r.choice(((232, 196, 168), (222, 180, 148)))
        F.poly([at(x + R * .60 * math.cos(math.pi * q / 10), y - R * .60 + R * .48 * math.sin(math.pi * q / 10)) for q in range(11)], coat, INK, .8)
        F.oval(at, x, y + R * .20, R * .33, R * .38, hair, .8)
        F.oval(at, x, y + R * .12, R * .23, R * .30, skin, .8)
        F.poly([at(x - R * .16, y - R * .20), at(x + R * .16, y - R * .20), at(x, y - R * .40)], (246, 242, 230), INK, .7)


# ================================================================================================ the cards and the binder, on things
def _px(F):
    return F.pc.L.ppm(max(.1, F.near(0, 0, 0)))


def _card_size(raw):
    W, H = C.SLAB if float(raw.get('cased', 0)) else C.CARD
    return (W, .075, H) if raw.get('lies') == 'stands' else (W, H, .006 if float(raw.get('cased', 0)) else .002)


@piece('rare card', (.063, .088, .002), {'card': 's', 'cased': 'n', 'lies': 's'}, {'card': 'cindermoth', 'cased': 0, 'lies': 'face'}, sizes=_card_size)
def rare_card(p, img, cam, a, t):
    """One card on a surface: lying face up, lying on its face, or standing (its case on its own edge, a bare one on a little rest)."""
    F = Fr(a, p)
    if a['card'] not in C.RARE + C.POKE:
        raise ValueError(f'no card called "{a["card"]}" ({", ".join(C.RARE + C.POKE)})')
    px, cased = _px(F), bool(a['cased'])
    W, H = C.SLAB if cased else C.CARD
    e = .006 if cased else .0012
    if a['lies'] == 'stands':
        g = math.radians(14)
        at = lambda s, q, v=0.: (s - W / 2, -.02 + q * math.sin(g) + v, .004 + q * math.cos(g))      # noqa: E731
        front = F.lens[1] < 0
        F.box((-W * .32, W * .32, -.03, .035, 0, .006), OAK, DT)
        if not front:
            F.poly([at(W / 2 - .01, H * .7, e), at(W / 2 + .01, H * .7, e), (.01, .035, .004), (-.01, .035, .004)], dk(OAK, .8), INK, DT)
        items = (C.slab(a['card'], px, turned=not front) if cased else C.face(a['card'], px) if front else C.back(px))
        C.lay(F, at if front else (lambda s, q: at(W - s, q, e)), items)
        return
    F.box((-W / 2, W / 2, -H / 2, H / 2, 0, e), (214, 222, 224) if cased else (226, 226, 220), DT, cut=0)
    C.lay(F, lambda s, q: (s - W / 2, q - H / 2, e), C.slab(a['card'], px, turned=a['lies'] == 'back') if cased else C.back(px) if a['lies'] == 'back' else C.face(a['card'], px))


@piece('card binder', (.56, .35, .035), {'lies': 's', 'page': 'n', 'first': 'n'}, {'lies': 'open', 'page': 0., 'first': 0}, sizes=lambda raw: (C.BINDER[0], C.BINDER[1], .038) if raw.get('lies') == 'shut' else (.56, .35, .035))
def card_binder(p, img, cam, a, t):
    """The red leather binder on a table: shut, or open at two pages of nine. page: a leaf on its way over, 0 lying on the right to 1 lying on the left."""
    F = Fr(a, p)
    px, H, first = _px(F), C.BINDER[1], int(a['first'])
    if a['lies'] == 'shut':
        W = C.BINDER[0]
        F.box((-W / 2 + .004, W / 2 - .004, -H / 2 + .004, H / 2 - .004, .004, .034), (38, 34, 38), DT, cut=0)
        F.box((-W / 2, -W / 2 + .012, -H / 2, H / 2, 0, .038), C.LEATHER_D, DT, cut=0)
        C.lay(F, lambda s, q: (s - W / 2, q - H / 2, .038) if q >= 0 else (s - W / 2, -H / 2 + q * .25, .02 + q * .5), C.cover(px))
        return
    W = 2 * C.BINDER[0] + C.SPINE
    F.box((-W / 2, W / 2, -H / 2, H / 2, 0, .022), C.LEATHER, DT, cut=0)
    C.lay(F, lambda s, q: (s - W / 2, q - H / 2, .022), C.spread(px, first, his=not float(a['page'])), img=img)      # (a leaf on its way over still has the old mix on it)
    u = float(a['page'])
    if 0 < u < 1:                                                                     # one stiff leaf on the spine
        PW, PH = C.PAGE
        g = math.pi * u
        right = (F.lens[0] * math.sin(g) - (F.lens[2] - .03) * math.cos(g)) < 0             # which of its sides the lens sees
        at = lambda s, q: ((C.SPINE / 2 + s) * math.cos(g), q - PH / 2, .03 + (C.SPINE / 2 + s) * math.sin(g))      # noqa: E731
        C.lay(F, at if right else (lambda s, q: at(PW - s, q)), C.page(px, first + (1 if right else 2)))


@piece('library carpet', (3., 6.4, .01), {}, {}, flat=True)
def library_carpet(p, img, cam, a, t):
    """A long red carpet: a dark border between two gold lines, and rows of small lozenges, every other row shifted."""
    F = Fr(a, p)
    w, d = F.w / 2, F.d / 2
    c, g = a['colour'] or (150, 40, 52), a['second'] or (206, 158, 92)

    def sheet(q, fill, line=INK, lw=DT):
        F.poly([(-w + q, -d + q, 0), (w - q, -d + q, 0), (w - q, d - q, 0), (-w + q, d - q, 0)], fill, line, lw)
    sheet(0, c, INK, LW)
    sheet(.10, g, None)
    sheet(.125, dk(c, .72), None)
    sheet(.34, g, None)
    sheet(.365, c, None)
    n, m = int((F.w - .9) / .42), int((F.d - .9) / .42)
    for j in range(m + 1):
        for i in range(n + 1 - j % 2):
            u, v = -n * .21 + (i + .5 * (j % 2)) * .42, -m * .21 + j * .42
            if F.near(u, v, 0) > .5:
                for r_, col in ((.095, dk(c, .72)), (.045, g)):
                    F.poly([(u - r_, v, 0), (u, v - r_, 0), (u + r_, v, 0), (u, v + r_, 0)], col, col, .5)
