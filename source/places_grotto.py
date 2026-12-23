#!/usr/bin/env python3
"""MAP  The places kit's Santa's grotto pieces (The Patriot Christmas Special, 23 Dec): a shopping-centre grotto in the
flat house look, ONE plan in metres for every camera that looks along +depth (side on along the queue, front on at the
chair). Drawn from references/patriot-christmas/ (features.md lists what makes it a grotto). Every kind is a plan kind.

Pieces: `mall shops` (two floors of lit shop fronts, the upper one behind a glass balustrade), `hung stars` (big baubles
and stars on wires), `grotto hut` (plank wall, striped posts, snowy gable, garland, the sign), `red stage` (low carpeted
platform, gold edge), `floor carpet`, `throne` (gold carved frame, buttoned red plush; `rock` degrees, `sink` metres for
a landing), `christmas tree` (baubles, lights, star, or `snowy 1`), `presents` (a heap), `picket fence` (white, snow at
its foot, garland `garland 1`), `rope line` (brass posts, red ropes), `candy cane`.

Map: helpers 25 | mall 60 | hung stars 135 | hut 165 | stage, carpet 245 | throne 280 | tree 395 | presents 455 |
     fence, rope, cane 520
"""
import math
import random

from ink import INK, curve, open_curve
from places_parts import kind, mix, dk


def Face(*a, **k):          # asked for when drawn: places_shop loads this file's own family first (either may be imported first)
    import places_shop
    return places_shop.Face(*a, **k)


def _text(*a, **k):
    import places_shop
    return places_shop._text(*a, **k)



GOLD, GOLD_D, GOLD_L = (222, 172, 62), (170, 122, 38), (246, 212, 120)
RED, RED_D, RED_L = (190, 28, 36), (142, 18, 28), (214, 62, 62)
FIR, FIR_D, FIR_L = (38, 92, 58), (26, 68, 44), (62, 120, 78)
SNOW, SNOW_D = (248, 250, 252), (212, 222, 232)
WHITE = (255, 255, 255)
LIGHT = (255, 226, 140)
BAUBLES = [(200, 34, 40), (226, 178, 66), (200, 34, 40), (232, 190, 84), (240, 240, 236)]     # red and gold, as the photo's trees


def _g(a):
    """(piece, P(x, z, d) -> own units, size(d) -> own units per metre)."""
    pc = a['piece']
    xm = (pc.x0 + pc.x1) / 2
    return pc, pc.P, (lambda d: pc.L.ppm(max(0.1, pc.cam_d(xm, d))) / pc.k)


def _rect(p, P, x0, x1, z0, z1, d, col, lw=1.6, line=INK):
    p.poly([P(x0, z0, d), P(x1, z0, d), P(x1, z1, d), P(x0, z1, d)], col, line, lw)


def _flat(p, pc, x0, x1, d0, d1, z, col, lw=1.6, line=INK):
    q = pc.poly3([(x0, z, d0), (x1, z, d0), (x1, z, d1), (x0, z, d1)], near=0.3)
    if q:
        p.poly(q, col, line, lw)


def _on(pc, x0, x1, d, pad=0.3):
    """Whether any of x0..x1 at depth d is in the picture (1080 wide): a long queue draws only what is seen."""
    a, _ = pc.L.p(*pc.cam_xd(x0 - pad, d), 0.0)
    b, _ = pc.L.p(*pc.cam_xd(x1 + pad, d), 0.0)
    return b > 0 and a < 1080


# ================================================================================================ the shopping centre
@kind('mall shops', params={'wall': 'c', 'unit': 'n', 'floor': 'n', 'names': 's', 'seed': 'n', 'lettering': 'n'},
      defaults={'wall': (226, 222, 216), 'unit': 3.4, 'floor': 3.3, 'seed': 3, 'lettering': 1.9,
                'names': 'SHOES;TOY BOX;GIFTS;HOMEWARE;CARDS;MENSWEAR'}, plan=True)
def mall_shops(p, img, cam, a, t):
    """Two floors of shops across the back of a shopping centre: lit glass fronts under named fascias, pale pilasters;
    the upper walkway's edge and glass balustrade, its shops quieter behind. Kept pale so people stand out from it."""
    pc, P, S = _g(a)
    d, z0, z1, w, fl = pc.d0, pc.z0, pc.z1, a['unit'], a['floor']
    names = a['names'].split(';')
    n = int(math.ceil((pc.x1 - pc.x0) / w))
    hues = [(196, 92, 84), (86, 122, 152), (120, 146, 110), (206, 160, 96), (140, 108, 146), (92, 100, 112)]
    pale = lambda c, k: mix(c, a['wall'], k)
    for lvl in (1, 0):
        b = z0 + lvl * fl
        top = z1 if lvl else z0 + fl
        k = 0.45 if lvl else 0.25
        for i in range(n):
            x0 = pc.x0 + i * w
            x1 = min(pc.x1, x0 + w)
            if not _on(pc, x0, x1, d):
                continue
            hue = hues[(i * 5 + lvl * 2 + int(a['seed'])) % len(hues)]
            _rect(p, P, x0, x1, b, top, d, a['wall'], 1.2)
            g0, g1, gz = x0 + 0.28, x1 - 0.28, b + 2.45
            _rect(p, P, g0, g1, b, gz, d, pale((255, 236, 196), k), 1.4)                     # the lit shop inside
            r = random.Random(i * 7 + lvl * 31 + int(a['seed']))
            for s in range(3):                                                              # shelves of goods
                zz = b + 0.55 + s * 0.6
                for xa, xb in ((g0 + 0.08, g0 + 0.95), (g1 - 0.95, g1 - 0.08)):
                    x = xa
                    while x < xb - 0.12:
                        ww, hh = r.uniform(0.12, 0.24), r.uniform(0.16, 0.38)
                        _rect(p, P, x, min(xb, x + ww), zz, zz + hh, d, pale(hues[r.randrange(6)], k + 0.2), 0.7,
                              pale(INK, 0.45))
                        x += ww + 0.03
                    _rect(p, P, xa, xb, zz - 0.05, zz, d, pale((170, 140, 104), k), 0.7, pale(INK, 0.45))
            mid = (g0 + g1) / 2                                                             # the doorway, a lit gap
            for x in (mid - 0.55, mid + 0.55):
                _rect(p, P, x - 0.03, x + 0.03, b, gz, d, pale((110, 114, 120), k), 1.0)
            _rect(p, P, x0 + 0.16, x1 - 0.16, gz, gz + 0.55, d, pale(hue, k * .45), 1.4)     # the fascia, stronger than its shop: its name is read (Patriot Christmas note 27)
            F = Face(pc, '-d', 0, pc.x1 - pc.x0, 0)
            nm = names[(i + lvl * 3) % len(names)]
            _text(img, cam, pc, F, nm, mid - pc.x0, 0.0, gz + 0.27, min(a['lettering'], 0.27 * len(nm)), WHITE)
    b = z0 + fl                                                                             # the walkway above
    e = d - 1.4
    _flat(p, pc, pc.x0, pc.x1, e, d, b, pale((190, 184, 176), 0.2), 1.2)
    _rect(p, P, pc.x0, pc.x1, b - 0.42, b + 0.02, e, (240, 238, 234), 1.8)
    from PIL import Image
    import body as B
    lay = Image.new('RGBA', img.size, (0, 0, 0, 0))
    lp = B.Pen(lay, cam)
    lp.poly([P(pc.x0, b, e), P(pc.x1, b, e), P(pc.x1, b + 1.0, e), P(pc.x0, b + 1.0, e)], (214, 232, 240, 90), None)
    img.alpha_composite(lay)
    x = pc.x0
    while x <= pc.x1:
        if _on(pc, x, x, e):
            _rect(p, P, x - 0.02, x + 0.02, b, b + 1.0, e, (170, 176, 182), 0.9)
        x += 1.2
    _rect(p, P, pc.x0, pc.x1, b + 1.0, b + 1.07, e, (178, 184, 190), 1.3)
    x = pc.x0 + 0.3                                                                         # swags of tinsel along it
    while x < pc.x1 - 1.0:
        if _on(pc, x, x + 1.2, e):
            pts = [P(x + 1.2 * u, b + 0.02 - 0.22 * math.sin(math.pi * u), e - 0.02) for u in (0, .25, .5, .75, 1)]
            p.line(open_curve(pts, 5), FIR, 9)
            for u in (.15, .38, .62, .85):
                q = P(x + 1.2 * u, b + 0.02 - 0.22 * math.sin(math.pi * u), e - 0.02)
                p.ell(q[0], q[1], S(e) * 0.03, S(e) * 0.03, LIGHT, None)
        x += 1.2


@kind('hung stars', params={'at xs': 'nums', 'drops': 'nums', 'size': 'n'},
      defaults={'at xs': (0.0,), 'drops': (1.2,), 'size': 0.32}, plan=True)
def hung_stars(p, img, cam, a, t):
    """Big gold stars and red baubles hung on wires from the ceiling (z1), by turns, at `at xs`, `drops` metres down."""
    pc, P, S = _g(a)
    for i, x in enumerate(a['at xs']):
        drop = a['drops'][i % len(a['drops'])]
        if not _on(pc, x - 0.4, x + 0.4, pc.d0):
            continue
        z, r = pc.z1 - drop, a['size'] * S(pc.d0)
        p.line([P(x, pc.z1, pc.d0), P(x, z, pc.d0)], (120, 120, 124), 1.0)
        cx, cy = P(x, z, pc.d0)
        cy += r
        if i % 2:
            p.ell(cx, cy, r * 0.8, r * 0.8, RED, INK, 1.8)
            p.poly([(cx - r * .16, cy - r * .74), (cx + r * .16, cy - r * .74), (cx + r * .13, cy - r), (cx - r * .13, cy - r)], GOLD, INK, 1.4)
        else:
            _star(p, cx, cy, r)


def _star(p, cx, cy, r):
    pts = [(cx + (r if k % 2 == 0 else r * 0.44) * math.sin(k * math.pi / 5),
            cy - (r if k % 2 == 0 else r * 0.44) * math.cos(k * math.pi / 5)) for k in range(10)]
    p.poly(pts, GOLD_L, INK, 1.8)


def _garland(p, pts, s, seed, thick=0.07, lights=True):
    """A fir garland along own-unit points: a dark body with short needles breaking its edge, lights and red baubles."""
    r = random.Random(seed)
    line = open_curve(pts, 8)
    for col, k in ((INK, 1.0), (FIR, 0.86)):
        for i, (x, y) in enumerate(line):
            w = thick * s * (1.0 + 0.18 * math.sin(i * 2.4)) * k + (0 if col == FIR else 0.8)
            p.ell(x, y, w, w, col, None)
    for i, (x, y) in enumerate(line):
        if i % 2 == 0:
            an = r.uniform(0, math.tau)
            w = thick * s * 0.7
            p.line([(x, y), (x + w * math.cos(an), y + w * math.sin(an))], FIR_L if i % 4 else FIR_D, 1.2)
    for i in range(2, len(line) - 1, 5):
        x, y = line[i]
        if (i // 5) % 3 == 1:
            p.ell(x, y + thick * s * .3, thick * s * 0.5, thick * s * 0.5, RED, INK, 1.2)
        elif lights:
            p.ell(x, y, thick * s * 0.26, thick * s * 0.26, LIGHT, None)


# ================================================================================================ the hut
@kind('grotto hut', params={'wood': 'c', 'gable': 'n', 'sign': 's', 'plank': 'n'},
      defaults={'wood': (168, 112, 70), 'gable': 0.85, 'sign': "SANTA'S GROTTO", 'plank': 0.26}, plan=True)
def grotto_hut(p, img, cam, a, t):
    """The hut wall behind the chair (x, z: the wall; depth: its plane): upright planks, red and white striped posts at
    its ends, a gable roof thick with snow, a fir garland with lights along the eaves, the grotto's sign in the gable."""
    pc, P, S = _g(a)
    x0, x1, z0, z1, d = pc.x0, pc.x1, pc.z0, pc.z1, pc.d0
    s, xm, zt = S(d), (x0 + x1) / 2, z1 + a['gable']
    wood = a['wood']
    p.poly([P(x0, z0, d), P(x0, z1, d), P(xm, zt, d), P(x1, z1, d), P(x1, z0, d)], wood, INK, 2.2)
    r = random.Random(int(a['seed']) + 4)
    x, i = x0, 0
    while x < x1 - 0.02:                                           # the planks: two browns by turns, a knot here and there
        xb = min(x1, x + a['plank'])
        roof = lambda q: z1 + a['gable'] * (1 - abs(q - xm) / (x1 - xm))
        pts = [P(x, z0, d), P(x, roof(x), d)] + ([P(xm, zt, d)] if x < xm < xb else []) + [P(xb, roof(xb), d), P(xb, z0, d)]
        p.poly(pts, wood if i % 2 else dk(wood, 0.93), dk(wood, 0.6), 1.2)
        if r.random() < 0.5:
            kx, ky = P((x + xb) / 2, r.uniform(z0 + 0.3, z1), d)
            p.ell(kx, ky, s * 0.018, s * 0.03, dk(wood, 0.7), None)
        x, i = xb, i + 1
    for xa in (x0, x1):                                            # striped posts
        w = 0.09
        _rect(p, P, xa - w, xa + w, z0, z1 + 0.1, d - 0.05, WHITE, 1.8)
        z = z0
        while z < z1 - 0.05:
            p.poly([P(xa - w, z, d - .05), P(xa + w, z + 0.14, d - .05), P(xa + w, min(z1 + .1, z + 0.29), d - .05), P(xa - w, z + 0.15, d - .05)], RED, None)
            z += 0.3
        _rect(p, P, xa - w, xa + w, z0, z1 + 0.1, d - 0.05, None, 1.8)
    e, dd = 0.28, d - 0.12                                         # the roof's snow: a thick band, drips along its lower edge
    slope = a['gable'] / (x1 - xm)
    under = []
    n = 26
    for k in range(n + 1):
        x = x0 - e + (x1 - x0 + 2 * e) * k / n
        z = z1 + a['gable'] - slope * abs(x - xm)
        under.append(P(x, z - 0.05 - (0.12 * abs(math.sin(k * 1.9)) + 0.02 * (k % 3)), dd))
    over = [P(x0 - e - .04, z1 - slope * e + 0.12, dd), P(x0 - e + .1, z1 - slope * e + 0.27, dd), P(xm - .12, zt + 0.24, dd), P(xm + .12, zt + 0.24, dd),
            P(x1 + e - .1, z1 - slope * e + 0.27, dd), P(x1 + e + .04, z1 - slope * e + 0.12, dd)]
    p.poly(over + open_curve(under[::-1], 4), SNOW, INK, 2.2)
    g = [P(x0 + 0.1, z1 - 0.06, dd)]                               # the garland in three swags
    for k in range(3):
        xa = x0 + 0.1 + (x1 - x0 - 0.2) * k / 3
        xb = x0 + 0.1 + (x1 - x0 - 0.2) * (k + 1) / 3
        _garland(p, [P(xa + (xb - xa) * u, z1 - 0.06 - 0.2 * math.sin(math.pi * u), dd) for u in (0, .2, .4, .6, .8, 1)], s, 11 + k)
    if a['sign']:                                                  # the sign on two chains
        w, h, zc = 1.62, 0.4, z1 + a['gable'] * 0.34
        for q in (-.6, .6):
            p.line([P(xm + q, zc + h / 2, dd), P(xm + q, zc + h / 2 + 0.2, dd)], GOLD_D, 2)
        pts = curve([P(xm - w / 2, zc - h / 2, dd), P(xm - w / 2 - .05, zc, dd), P(xm - w / 2, zc + h / 2, dd), P(xm, zc + h / 2 + .07, dd),
                     P(xm + w / 2, zc + h / 2, dd), P(xm + w / 2 + .05, zc, dd), P(xm + w / 2, zc - h / 2, dd), P(xm, zc - h / 2 - .05, dd)], 5)
        p.poly(pts, RED, INK, 2.2)
        q0, q1 = P(xm, zc, dd)
        inner = [((x - q0) * .945 + q0, (y - q1) * .84 + q1) for x, y in pts]
        p.poly(inner, None, GOLD_L, 2.0)
        _text(img, cam, pc, Face(pc, '-d', 0, x1 - x0, 0), a['sign'], xm - x0, dd - d, zc, 1.34, (255, 244, 214))


# ================================================================================================ stage and carpet
@kind('red stage', params={'colour': 'c'}, defaults={'colour': RED}, plan=True)
def red_stage(p, img, cam, a, t):
    """The low platform (x, z, depth): red carpet on top and over its front edge, a gold trim, puffs of snow at the ends."""
    pc, P, S = _g(a)
    x0, x1, z0, z1, d0, d1 = pc.x0, pc.x1, pc.z0, pc.z1, pc.d0, pc.d1
    c = a['colour']
    _flat(p, pc, x0, x1, d0, d1, z1, mix(c, RED_L, 0.25), 2.0)
    if pc.sees(x0, z0, d0, -1, 0, 0):
        q = pc.poly3([(x0, z0, d0), (x0, z0, d1), (x0, z1, d1), (x0, z1, d0)])
        p.poly(q, RED_D, INK, 1.8)
    _rect(p, P, x0, x1, z0, z1, d0, dk(c, 0.82), 2.2)
    _rect(p, P, x0, x1, z1 - 0.045, z1, d0, GOLD, 1.5)
    for xa, sg in ((x0, 1), (x1, -1)):
        pts = [P(xa + sg * u, z, d0 - 0.06) for u, z in ((-.35, 0), (-.3, .1), (-.12, .2), (.08, .19), (.24, .12), (.42, .1), (.55, .03), (.6, 0))]
        p.poly(curve(pts, 4), SNOW, INK, 1.8)


@kind('floor carpet', params={'colour': 'c'}, defaults={'colour': RED}, plan=True)
def floor_carpet(p, img, cam, a, t):
    """A red carpet flat on the floor, a thin gold band just inside its edges."""
    pc, P, S = _g(a)
    c = mix(a['colour'], RED_L, 0.12)
    _flat(p, pc, pc.x0, pc.x1, pc.d0, pc.d1, 0.0, c, 1.8)
    q = pc.poly3([(pc.x0 + .1, 0, pc.d0 + .1), (pc.x1 - .1, 0, pc.d0 + .1), (pc.x1 - .1, 0, pc.d1 - .1), (pc.x0 + .1, 0, pc.d1 - .1)], near=0.3)
    if q:
        p.poly(q, None, GOLD, 2.0)


# ================================================================================================ the throne
THRONE = dict(half=0.62, inner=0.41, seat=0.44, arm=0.7, back=1.86)      # metres above its own floor


@kind('throne', params={'rock': 'n', 'sink': 'n', 'plush': 'c'}, defaults={'rock': 0.0, 'sink': 0.0, 'plush': RED},
      plan=True)
def throne(p, img, cam, a, t):
    """Santa's throne seen from the front (x: its width; z: the floor it stands on up to the crest; depth: the seat's
    front to its back). A gold carved frame with rolled shoulders and a crowned crest, buttoned red plush, a deep
    cushion, gold arms ending in scrolls, carved apron and curled feet. `rock`: the whole chair tips sideways
    about its feet, degrees (+ to our right); `sink`: the cushion goes down, metres (a landing)."""
    pc, P0, S = _g(a)
    cx, zf, d0, d1 = (pc.x0 + pc.x1) / 2, pc.z0, pc.d0, pc.d1
    kx, kz = (pc.x1 - pc.x0) / (2 * THRONE['half']), (pc.z1 - pc.z0) / (THRONE['back'] + 0.24)
    ro = math.radians(a['rock'])
    side = (1 if ro > 0 else -1) * 0.5 * kx                              # tips on the feet of the side it goes to

    def P(u, h, d):
        x, z = u * kx - (side if ro else 0), h * kz
        x, z = x * math.cos(ro) + z * math.sin(ro), z * math.cos(ro) - x * math.sin(ro)
        return P0(cx + x + (side if ro else 0), zf + z, d)
    s = S(d1) * kx
    pl, seat, arm = a['plush'], THRONE['seat'], THRONE['arm']

    def both(pts):                                                        # a right-hand half, mirrored
        return pts + [(-u, h) for u, h in pts[::-1]]
    # the back: gold frame, then the plush inside it
    half = [(0.0, 1.86), (0.13, 1.85), (0.27, 1.78), (0.38, 1.66), (0.45, 1.58), (0.55, 1.55), (0.61, 1.47), (0.59, 1.36), (0.52, 1.3), (0.5, 1.15), (0.5, 0.8), (0.47, 0.4)]
    p.poly(curve([P(u, h, d1) for u, h in both(half)], 5), GOLD, INK, 2.4)
    inn = [(0.0, 1.73), (0.13, 1.71), (0.24, 1.64), (0.33, 1.52), (0.4, 1.4), (0.41, 1.15), (0.41, 0.8), (0.39, 0.45)]
    p.poly(curve([P(u, h, d1) for u, h in both(inn)], 5), pl, INK, 1.8)
    rows = ((1.62, (0,)), (1.5, (-.15, .15)), (1.35, (-.3, 0, .3)), (1.2, (-.15, .15)), (1.05, (-.3, 0, .3)), (.9, (-.15, .15)), (.75, (-.3, 0, .3)), (.6, (-.15, .15)))
    shade = tuple(int(c * .72) for c in pl)
    for (h, us), (h2, us2) in zip(rows, rows[1:]):                        # deep buttoning: creases from button to button make diamonds
        for u in us:
            for u2 in us2:
                if abs(abs(u - u2) - .15) < .01:
                    m = ((u + u2) / 2 + .012 * (1 if u2 > u else -1), (h + h2) / 2 + .012)
                    p.line(open_curve([P(u, h, d1), P(*m, d1), P(u2, h2, d1)], 3), shade, 1.7)
    for h, us in rows:
        for u in us:
            q = P(u, h, d1)
            p.ell(q[0], q[1], s * .017, s * .017, tuple(int(c * .82) for c in pl), INK, 1.0)
    bead = [(u * 1.1, h + .028) for u, h in inn[1:5]]                     # a carved bead round the plush
    for sg in (-1, 1):
        for u, h in bead:
            q = P(sg * u, h, d1)
            p.ell(q[0], q[1], s * .013, s * .013, GOLD_L, GOLD_D, 1.0)
        p.line(open_curve([P(sg * u, h, d1) for u, h in ((.50, 1.52), (.565, 1.535), (.59, 1.47), (.565, 1.40), (.515, 1.40), (.505, 1.35))], 4), GOLD_D, 1.5)
    for sg in (-1, 1):                                                    # rolled shoulders, carved lines on the frame
        q = P(sg * 0.545, 1.45, d1)
        p.ell(q[0], q[1], s * .052, s * .052, GOLD_L, INK, 1.4)
        p.ell(q[0], q[1], s * .02, s * .02, GOLD_D, None)
        p.line(open_curve([P(sg * .455, h, d1) for h in (1.25, 1.05, .85)], 3), GOLD_D, 1.5)
        p.line(open_curve([P(sg * u, h, d1) for u, h in ((.1, 1.79), (.23, 1.73), (.34, 1.62))], 4), GOLD_D, 1.5)
    crest = [(0.0, 2.08), (0.045, 2.0), (0.12, 2.04), (0.115, 1.94), (0.21, 1.9), (0.17, 1.8), (0.0, 1.78)]
    p.poly([P(u, h, d1 - .01) for u, h in crest + [(-u, h) for u, h in crest[::-1][1:-1]]], GOLD_L, INK, 1.8)
    q = P(0, 1.9, d1 - .01)
    p.ell(q[0], q[1], s * .042, s * .042, RED, INK, 1.3)
    # the arms' tops run back from the scroll to the frame; red pads on them
    top = lambda u0, u1, h, da, db: [P(u0, h, da), P(u1, h, da), P(u1, h, db), P(u0, h, db)]
    zz = seat - a['sink']
    p.poly([P(-.41, zz + .02, d1 - .02), P(.41, zz + .02, d1 - .02), P(.44, zz - .02, d0), P(-.44, zz - .02, d0)], mix(pl, RED_L, .4), INK, 1.8)
    for sg in (-1, 1):
        p.poly(top(sg * .43, sg * .58, arm, d0 + .02, d1), GOLD, INK, 1.8)
        p.poly(top(sg * .455, sg * .555, arm + .025, d0 + .1, d1), pl, INK, 1.5)
        p.poly([P(sg * .43, .42, d0 + .02), P(sg * .43, arm, d0 + .02), P(sg * .43, arm, d1), P(sg * .43, .42, d1)], RED_D, INK, 1.5)
    # front: the cushion, the carved apron, legs and scrolls
    f = S(d0) * kx
    p.poly(curve([P(u, h, d0) for u, h in ((-.43, zz - .02), (-.2, zz + .015), (.2, zz + .015), (.43, zz - .02), (.455, zz - .1), (.42, .33), (0, .325), (-.42, .33), (-.455, zz - .1))], 5), pl, INK, 2.0)
    ap = [(-.56, .35), (.56, .35), (.56, .23), (.4, .2), (.26, .13), (.12, .2), (0, .12), (-.12, .2), (-.26, .13), (-.4, .2), (-.56, .23)]
    p.poly([P(u, h, d0) for u, h in ap], GOLD, INK, 2.0)
    q = P(0, .26, d0)
    p.ell(q[0], q[1], f * .045, f * .045, GOLD_L, INK, 1.2)
    for sg in (-1, 1):
        p.line(open_curve([P(sg * u, h, d0) for u, h in ((.09, .27), (.2, .24), (.3, .28), (.42, .27))], 4), GOLD_D, 1.6)
        leg = [(.43, .36), (.44, .2), (.47, .1), (.45, .03), (.5, 0), (.6, 0), (.63, .05), (.58, .1), (.59, .22), (.6, .4), (.6, .62), (.44, .62)]
        p.poly(curve([P(sg * u, h, d0 - .01) for u, h in leg], 4), GOLD, INK, 2.0)
        q = P(sg * .515, arm - .055, d0 - .02)
        p.ell(q[0], q[1], f * .105, f * .1, GOLD, INK, 2.0)
        p.line([(q[0] + sg * f * r * math.cos(w), q[1] - f * r * math.sin(w)) for w, r in ((v * .5, .072 * (1 - v / 15)) for v in range(14))], GOLD_D, 1.8)


# ================================================================================================ the tree
@kind('christmas tree', params={'snowy': 'n', 'star': 'n', 'baubles': 'n'}, defaults={'snowy': 0, 'star': 1, 'baubles': 1},
      plan=True)
def christmas_tree(p, img, cam, a, t):
    """A full fir (x: the width of its lowest boughs; z: floor to tip; depth: its trunk): tiers of drooping boughs,
    each shading the one below, warm lights, red, gold and white baubles, a gold star. snowy 1: snow on each tier."""
    pc, P, S = _g(a)
    d, xm = pc.d0, (pc.x0 + pc.x1) / 2
    if not _on(pc, pc.x0, pc.x1, d):
        return
    s, R, H = S(d), (pc.x1 - pc.x0) / 2, pc.z1 - pc.z0
    r = random.Random(int(a['seed']) + 9)
    _rect(p, P, xm - .07 * R, xm + .07 * R, pc.z0, pc.z0 + H * .15, d, (104, 72, 48), 1.6)
    n = max(4, int(round(H / 0.42)))
    spots = []
    for i in range(n):
        zb = pc.z0 + H * (0.08 + 0.86 * i / n)
        zt = min(pc.z1, zb + H * 1.75 / n)
        rb = R * (1 - (i / n) ** 1.08) * 0.97 + 0.03
        rt = rb * 0.24 if i < n - 1 else 0.01
        teeth = max(5, int(round(rb * 9)))
        low = []
        for k in range(2 * teeth + 1):
            u = -1 + k / teeth
            tip = k % 2 == 0
            droop = 0.05 * H / n * 2.2 * (1 - u * u)
            low.append(P(xm + rb * u * (1.0 if tip else 0.97), zb - droop + (0 if tip else 0.16 * H / n * 1.9) + r.uniform(-.012, .012), d))
        body = [P(xm - rt, zt, d)] + [P(xm - rb * .62, zb + (zt - zb) * .36, d)] + low + [P(xm + rb * .62, zb + (zt - zb) * .36, d), P(xm + rt, zt, d)]
        p.poly(body, FIR, INK, 1.8)
        if i:                                                               # the shadow this tier throws on the last
            pass
        sh = [q for q in low]                                               # its darker lower fringe, one flat shape
        up = [P(xm + rb * u * .9, zb + (zt - zb) * (.24 + .1 * (1 - abs(u))), d) for u in (1, .5, 0, -.5, -1)]
        p.poly(sh + up, FIR_D, None)
        for k in range(teeth):
            u = -0.8 + 1.6 * (k + .5) / teeth
            q = P(xm + rb * u * .8, zb + (zt - zb) * .42, d)
            p.line([q, (q[0] + s * .05 * u, q[1] + s * .07)], FIR_L, 1.4)
        if a['snowy']:
            for k in range(0, 2 * teeth + 1, 2):
                q = low[k]
                p.ell(q[0], q[1] - s * .02, s * .055, s * .03, SNOW, None)
        for k in range(teeth):
            u = -0.86 + 1.72 * (k + .5) / teeth + r.uniform(-.05, .05)
            spots.append((xm + rb * u * .9, zb + (zt - zb) * r.uniform(.02, .3), k + i))
        p.poly(low, None, None) if False else p.line(low, INK, 1.6)
    for k, (x, z, i) in enumerate(spots):
        q = P(x, z, d)
        if a['baubles'] and i % 2 == 0:
            b = BAUBLES[(k + i) % len(BAUBLES)]
            rr = s * (.05 if k % 3 else .062)
            p.ell(q[0], q[1], rr, rr, b, INK, 1.3)
            p.ell(q[0] - rr * .35, q[1] - rr * .35, rr * .2, rr * .2, mix(b, WHITE, .6), None)
        else:
            p.ell(q[0], q[1], s * .02, s * .02, LIGHT, None)
    if a['star']:
        q = P(xm, pc.z1, d)
        _star(p, q[0], q[1] - s * .06, s * 0.09 * (H ** .7))


# ================================================================================================ presents
WRAPS = [((190, 30, 38), GOLD_L), ((34, 104, 66), (226, 60, 56)), ((226, 178, 72), (190, 30, 38)), ((244, 240, 230), (190, 30, 38)),
         ((58, 104, 156), (244, 240, 230)), ((150, 24, 40), (244, 240, 230))]


def present(p, F, u, v, z, w, dp, h, i, S1):
    """One wrapped box with its ribbon and bow, on a Face: front left corner u, v; base z; w wide, dp deep, h high."""
    col, rib = WRAPS[i % len(WRAPS)]
    F.box3(p, u, u + w, v, v + dp, z, z + h, col, 1.8, ('front', 'top', 'left', 'right'))
    m, rw = u + w / 2, w * .07
    F.poly(p, [(m - rw, v, z), (m + rw, v, z), (m + rw, v, z + h), (m - rw, v, z + h)], rib, INK, 1.1, (0, -1, 0))
    F.poly(p, [(m - rw, v, z + h), (m + rw, v, z + h), (m + rw, v + dp, z + h), (m - rw, v + dp, z + h)], rib, INK, 1.1, (0, 0, 1))
    if i % 3 == 0:                                                          # spots on some papers
        for k in range(6):
            x, zz = u + w * (.14 + .72 * ((k * 5) % 6) / 5), z + h * (.2 + .6 * (k % 3) / 2)
            if abs(x - m) > rw + w * .06:
                q = F.pc.P(*F.W(x, v, zz))
                p.ell(q[0], q[1], S1 * w * .035, S1 * w * .035, mix(col, WHITE, .45), None)
    q = F.pc.P(*F.W(m, v + dp * .35, z + h))
    b = S1 * min(w, .5) * .24
    for sg in (-1, 1):
        p.poly(curve([(q[0], q[1]), (q[0] + sg * b * .7, q[1] - b * .85), (q[0] + sg * b * 1.25, q[1] - b * .5), (q[0] + sg * b * .9, q[1] + b * .02)], 5), rib, INK, 1.5)
    p.ell(q[0], q[1] - b * .15, b * .26, b * .26, mix(rib, INK, .12), INK, 1.2)


@kind('presents', params={'boxes': 's'}, defaults={'boxes': ''}, plan=True)
def presents(p, img, cam, a, t):
    """A heap of wrapped presents: `boxes` 'x depth base width high; ...' in plan metres, far to near."""
    pc, P, S = _g(a)
    F = Face(pc, '-d', 0, pc.x1 - pc.x0, pc.d1 - pc.d0)
    for i, b in enumerate(a['boxes'].split(';')):
        x, d, z, w, h = [float(q) for q in b.split()]
        present(p, F, x - pc.x0, d - pc.d0, pc.z0 + z, w, min(w, .42), h, i + int(a['seed']), S(d))


# ================================================================================================ fence, rope, cane
@kind('picket fence', params={'garland': 'n', 'every': 'n'}, defaults={'garland': 1, 'every': 0.17}, plan=True)
def picket_fence(p, img, cam, a, t):
    """A white picket fence with drifts of snow at its foot and a lit fir garland along its top rail."""
    pc, P, S = _g(a)
    x0, x1, z1, d = pc.x0, pc.x1, pc.z1, pc.d0
    if not _on(pc, x0, x1, d):
        return
    white, shade = (246, 246, 242), (214, 218, 222)
    for z in (z1 * .3, z1 * .72):
        _rect(p, P, x0, x1, z - .04, z + .04, d + .02, shade, 1.5)
    x, w = x0 + .03, a['every'] * .3
    while x < x1:
        if _on(pc, x, x, d):
            p.poly([P(x - w, 0, d), P(x - w, z1 - .07, d), P(x, z1, d), P(x + w, z1 - .07, d), P(x + w, 0, d)], white, INK, 1.6)
        x += a['every']
    if a['garland']:
        x, k = x0, 0
        while x < x1 - .2:
            xb = min(x1, x + 1.36)
            if _on(pc, x, xb, d):
                _garland(p, [P(x + (xb - x) * u, z1 * .8 - .13 * math.sin(math.pi * u), d - .03) for u in (0, .25, .5, .75, 1)], S(d), 40 + k, .055)
            x, k = xb, k + 1
    x, k = x0 - .1, 0
    while x < x1:
        if _on(pc, x, x + 1.1, d):
            h = .13 + .07 * ((k * 7) % 3) / 2
            p.poly(curve([P(x, 0, d - .1), P(x + .2, h * .7, d - .1), P(x + .55, h, d - .1), P(x + .9, h * .6, d - .1), P(x + 1.15, 0, d - .1), P(x + .55, -.02, d - .1)], 4), SNOW, INK, 1.6)
        x, k = x + .85, k + 1


@kind('rope line', params={'every': 'n', 'first': 'n'}, defaults={'every': 1.5, 'first': 0.0}, plan=True)
def rope_line(p, img, cam, a, t):
    """The queue's barrier: brass posts `every` metres (round foot, ball top) joined by sagging red velvet ropes."""
    pc, P, S = _g(a)
    d, z1, s = pc.d0, pc.z1, S(pc.d0)
    xs, x = [], pc.x0 + a['first']
    while x <= pc.x1 + 1e-6:
        xs.append(x)
        x += a['every']
    for xa, xb in zip(xs, xs[1:]):
        if _on(pc, xa, xb, d):
            pts = open_curve([P(xa + (xb - xa) * u, z1 - .1 - .24 * math.sin(math.pi * u), d) for u in (0, .2, .4, .6, .8, 1)], 5)
            w = .026 * s
            up = [(x, y - w) for x, y in pts]
            p.poly(up + [(x, y + w) for x, y in pts[::-1]], RED, INK, 1.6)
    for x in xs:
        if not _on(pc, x, x, d):
            continue
        q = P(x, .015, d)
        p.ell(q[0], q[1], s * .16, s * .035, GOLD_D, INK, 1.6)
        p.ell(q[0], q[1] - s * .025, s * .13, s * .028, GOLD, INK, 1.4)
        _rect(p, P, x - .024, x + .024, .04, z1 - .05, d, GOLD, 1.7)
        _rect(p, P, x - .04, x + .04, z1 - .14, z1 - .06, d, GOLD_L, 1.4)
        q = P(x, z1 - .02, d)
        p.ell(q[0], q[1], s * .042, s * .042, GOLD_L, INK, 1.6)


@kind('candy cane', plan=True)
def candy_cane(p, img, cam, a, t):
    """A big standing candy cane, its hook to our right (x: its width; z: its height)."""
    pc, P, S = _g(a)
    d, r = pc.d0, (pc.x1 - pc.x0) / 2 * .72
    w = r * .4
    x, zc = pc.x0 + w, pc.z1 - r - w
    mid = [(x, pc.z0 + (zc - pc.z0) * k / 12) for k in range(13)] + [(x + r - r * math.cos(q), zc + r * math.sin(q)) for q in [math.pi * k / 10 for k in range(1, 11)]] + [(x + 2 * r, zc - .06)]

    def edge(i, sg):
        (xa, za), (xb, zb) = mid[max(0, i - 1)], mid[min(len(mid) - 1, i + 1)]
        n = math.hypot(xb - xa, zb - za) or 1
        return P(mid[i][0] - sg * w * (zb - za) / n, mid[i][1] + sg * w * (xb - xa) / n, d)
    L, Rr = [edge(i, 1) for i in range(len(mid))], [edge(i, -1) for i in range(len(mid))]
    p.poly(L + Rr[::-1], WHITE, None)
    for i in range(0, len(mid) - 2, 2):
        p.poly([L[i], L[i + 1], Rr[i + 2], Rr[i + 1]], RED, None)
    p.poly(L + Rr[::-1], None, INK, 1.8)
