"""MAP  places_auld_kyiv: a Ukrainian command bunker as set pieces (Auld Lang Syne, 31 Dec 2026). References: references/auld-lang-syne/kyiv/bunker-1-npr2024.jpg (screens, a plywood table, cables), uniform-4-bbc2023.jpg (painted wall).
One plan in metres, seen front on; each piece at its real size. The maps are made up: no real place, no unit, no word.

  bunker vault ....... the end of a low concrete vault and the vault itself coming towards us: painted to shoulder height, its rings, strip lights, two pipes, a cable tray, a steel door, the floor
                       (spring: how high the side walls stand before they curve; ahead: how far vault and floor come towards us)
  bunker screens ..... six flat screens on the end wall: made-up maps, a field from the air, plain bars
  bunker flag ........ the blue and yellow flag on its pole
  bunker rack ........ a steel rack of radio sets with a small case on top
  bunker table ....... a long plywood table on trestles, end on: a big paper map, two laptops, mugs, two field radios, pencils
"""
import math
import random

from body import INK
from places_furniture import DT, LW, Fr, lt, piece
from setparts import dk

BLUE, YELLOW = (52, 104, 176), (240, 202, 76)
WALL, END, PAINT, FLOOR = (164, 162, 152), (176, 174, 163), (104, 122, 130), (118, 117, 112)


# ------------------------------------------------------------------------------------------------ the vault
def _arch(w, h, s, v, n=30, r=0.):
    """The vault's outline at v: up the left wall, over, down the right. r: that far inside it."""
    q = [(-w + r, v, 0), (-w + r, v, s)]
    q += [(-(w - r) * math.cos(math.pi * i / n), v, s + (h - s - r) * math.sin(math.pi * i / n)) for i in range(1, n)]
    return q + [(w - r, v, s), (w - r, v, 0)]


@piece('bunker vault', (4.6, .05, 3.1), {'spring': 'n', 'ahead': 'n', 'paint': 'c', 'floor': 'c'}, {'spring': 1.45, 'ahead': 7.6, 'paint': PAINT, 'floor': FLOOR}, wall=True, band=True)
def bunker_vault(p, img, cam, a, t):
    F = Fr(a, p)
    w, h, s, near = F.w / 2, F.h, float(a['spring']), -float(a['ahead'])
    wall, paint, floor = a['colour'] or WALL, a['paint'], a['floor']
    A, Z = _arch(w, h, s, near), _arch(w, h, s, 0)
    for i in range(1, len(A) - 2):                                                    # the vault: one flat colour, no line between its strips
        F.poly([A[i], A[i + 1], Z[i + 1], Z[i]], wall, None)
    F.poly([(-w, near, 0), (w, near, 0), (w, 0, 0), (-w, 0, 0)], floor, None)
    dado = 1.25
    for sg in (-1, 1):                                                                # the side walls, painted to shoulder height
        F.poly([(sg * w, near, 0), (sg * w, 0, 0), (sg * w, 0, s), (sg * w, near, s)], wall, None)
        F.poly([(sg * w, near, 0), (sg * w, 0, 0), (sg * w, 0, dado), (sg * w, near, dado)], paint, INK, DT)
    for v in (-1.5, -3.0, -4.5, -5.7):                                                # joints of the floor slabs, one long crack
        F.line([(-w, v, 0), (w, v, 0)], dk(floor, .80), DT)
    F.line([(-.95, 0, 0), (-.95, near + .8, 0)], dk(floor, .80), DT)
    F.line([(.95, 0, 0), (.95, near + .8, 0)], dk(floor, .80), DT)
    F.poly(Z, a['second'] or END, INK, LW)                                            # the end wall
    F.poly([(-w, 0, 0), (w, 0, 0), (w, 0, dado), (-w, 0, dado)], paint, INK, DT)
    for z in (1.62, 2.24, 2.86):                                                      # the marks of the boards it was cast against
        x = w * math.sqrt(max(0, 1 - ((z - s) / (h - s)) ** 2)) - .02
        F.line([(-x, 0, z), (x, 0, z)], dk(END, .88), DT)
    for v in (-1.0, -2.0, -3.0, -4.0, -5.0, -6.0):                                    # the rings it is built in
        F.line(_arch(w, h, s, v)[1:-1], dk(wall, .74), DT)
    r = random.Random(4)
    for i in range(26):                                                               # small chips and pits: irregular, few
        k, v = r.uniform(.10, .90) * math.pi, r.uniform(-5.4, -.3)
        c = lambda dk_, dv: (-w * math.cos(k + dk_), v + dv, s + (h - s) * math.sin(k + dk_))                # noqa: E731, B023
        e = r.uniform(.006, .018)
        F.poly([c(-e, -.02), c(e * .4, -.05), c(e, .01), c(e * .2, .05), c(-e * .8, .03)], dk(wall, .84), None)
    _door(F, 1.30, .86, 1.92)
    # pipes on the left, a cable tray on the right, held at every ring
    far, cut = -.02, near + .7
    ring = lambda x, z, q, v: [(x + q * math.cos(j * math.pi / 8), v, z + q * math.sin(j * math.pi / 8)) for j in range(16)]      # noqa: E731
    for x, z, q, c in ((-1.88, 2.02, .062, (128, 138, 132)), (-1.70, 2.24, .040, (170, 128, 70))):
        F.hull(ring(x, z, q, cut) + ring(x, z, q, far), c, INK, LW)
        F.hull(ring(x, z, q + .045, far) + ring(x, z, q + .045, far - .03), dk(c, .78), INK, DT)      # where it goes into the end wall
        F.hull(ring(x, z, q, far - .20) + ring(x, z, q, far - .03), c, INK, DT)
        for v in (-1.0, -2.0, -3.0, -4.0, -5.0):
            F.hull(ring(x, z, q + .014, v - .025) + ring(x, z, q + .014, v + .025), dk(c, .78), INK, DT)
    F.hull([(x, v, z) for x in (1.58, 1.92) for v in (cut, far) for z in (2.10, 2.15)], (134, 136, 136), INK, LW)
    for x, c in ((1.65, (52, 52, 58)), (1.71, (52, 52, 58)), (1.78, (150, 72, 58)), (1.85, (52, 52, 58))):
        F.line([(x, cut, 2.098), (x, far, 2.098)], c, 1.6)
    for v in (-1.0, -2.0, -3.0, -4.0, -5.0):
        F.line([(1.56, v, 2.095), (1.94, v, 2.095)], INK, DT)
    F.line([(1.72, -.02, 2.10), (1.70, -.02, 1.95), (1.24, -.02, 1.92), (1.24, -.02, 1.88)], (52, 52, 58), 1.6)     # one lead down to the screens
    for x in (-.60, .60):                                                             # strip lights, two rows, hung on rods
        for v in (-1.55, -3.25, -4.95):
            for e in (.2, 1.1):
                F.line([(x, v + e, 2.70), (x, v + e, 3.02)], INK, DT)
            F.box((x - .085, x + .085, v, v + 1.3, 2.64, 2.70), (198, 200, 196))
            F.poly([(x - .062, v + .05, 2.638), (x + .062, v + .05, 2.638), (x + .062, v + 1.25, 2.638), (x - .062, v + 1.25, 2.638)], (250, 247, 230), INK, DT)


def _door(F, x, w, h):
    """The steel door, its wheel and hinges, in the end wall."""
    c = (142, 148, 142)
    q = lambda u0, u1, z0, z1, e=.05: [(u0 + e, -.03, z0), (u1 - e, -.03, z0), (u1, -.03, z0 + e), (u1, -.03, z1 - e), (u1 - e, -.03, z1), (u0 + e, -.03, z1), (u0, -.03, z1 - e), (u0, -.03, z0 + e)]      # noqa: E731
    F.poly(q(x - .07, x + w + .07, .02, h + .07), dk(c, .78), INK, LW)
    F.poly(q(x, x + w, .08, h, .08), c, INK, LW)
    for z in (.45, 1.50):
        F.poly([(x + w - .02, -.04, z - .06), (x + w + .09, -.04, z - .06), (x + w + .09, -.04, z + .06), (x + w - .02, -.04, z + .06)], dk(c, .66), INK, DT)
    m, z = x + w * .5, 1.02
    F.poly([(m + .16 * math.cos(i * math.pi / 14), -.06, z + .16 * math.sin(i * math.pi / 14)) for i in range(28)], None, (70, 72, 72), 2.4)
    for i in range(3):
        k = math.pi * (i / 3 + .1)
        F.line([(m - .16 * math.cos(k), -.06, z - .16 * math.sin(k)), (m + .16 * math.cos(k), -.06, z + .16 * math.sin(k))], (70, 72, 72), 1.6)


# ------------------------------------------------------------------------------------------------ the screens
def _easy(P, n=10):
    """An easy curve through points."""
    Q, out = [P[0]] + list(P) + [P[-1]], []
    for a, b, c, d in zip(Q, Q[1:], Q[2:], Q[3:]):
        out += [tuple(.5 * (2 * q + (r - p) * k + (2 * p - 5 * q + 4 * r - s) * k * k + (3 * q - p - 3 * r + s) * k ** 3) for p, q, r, s in zip(a, b, c, d)) for k in (i / n for i in range(n))]
    return out + [P[-1]]


def _blob(r, x, y, q, n=40):
    """A soft uneven patch of land, on a screen (its height counts 1.7 times)."""
    a = [r.uniform(0, 6.28) for _ in range(3)]
    e = lambda k: q * (1 + .20 * math.sin(2 * k + a[0]) + .12 * math.sin(3 * k + a[1]) + .07 * math.sin(5 * k + a[2]))      # noqa: E731
    return [(x + e(k) * math.cos(k), y + 1.5 * e(k) * math.sin(k)) for k in (2 * math.pi * i / n for i in range(n))]


def _screen(F, u, z, w, h, kind, seed):
    """One flat screen with its own made-up picture."""
    r = random.Random(seed)
    v = -.09
    F.poly([(u - .022, v, z - .022), (u + w + .022, v, z - .022), (u + w + .022, v, z + h + .022), (u - .022, v, z + h + .022)], (42, 43, 48), INK, LW)
    P = lambda q: [(u + x * w, v - .002, z + y * h) for x, y in q]                                 # noqa: E731
    box = P([(0, 0), (1, 0), (1, 1), (0, 1)])
    clip = lambda q: [(min(1, max(0, x)), min(1, max(0, y))) for x, y in q]                        # noqa: E731
    if kind == 'map':
        F.poly(box, (62, 84, 92), None)
        for x, y, q, c in ((r.uniform(.1, .35), r.uniform(.1, .4), .30, (84, 110, 104)), (r.uniform(.65, .95), r.uniform(.55, .9), .34, (84, 110, 104)), (r.uniform(.55, .85), r.uniform(.05, .3), .18, (104, 128, 112))):
            b = _blob(r, x, y, q)
            F.poly(P(clip(b)), c, None)
            for e in (.72, .44):
                F.line(P(clip([(x + (X - x) * e, y + (Y - y) * e) for X, Y in b + b[:1]])), dk(c, .82), DT)
        x0, k = r.uniform(.35, .62), r.uniform(0, 6)
        F.line(P(clip([(x0 + (i_ / 24 - .5) * .35 + .07 * math.sin(k + i_ * .52) + .03 * math.sin(i_ * 1.13), i_ / 24) for i_ in range(25)])), (142, 186, 206), 2.0)
        for i in range(4):
            x, y = r.uniform(.12, .88), r.uniform(.15, .85)
            F.poly(P([(x - .024, y - .04), (x + .024, y - .04), (x + .024, y + .04), (x - .024, y + .04)]), (232, 206, 110) if i % 2 else (196, 222, 232), INK, DT)
    elif kind == 'rings':
        F.poly(box, (58, 74, 70), None)
        for k in range(1, 5):
            F.line(P([(.5 + .066 * k * math.cos(i * math.pi / 16), .5 + .112 * k * math.sin(i * math.pi / 16)) for i in range(33)]), (110, 146, 124), DT)
        F.line(P([(.5, .02), (.5, .98)]), (110, 146, 124), DT), F.line(P([(.02, .5), (.98, .5)]), (110, 146, 124), DT)
        F.poly(P([(.5, .5), (.66, .86), (.73, .73)]), (92, 124, 104), None)
    elif kind == 'field':                                                             # a field from the air: two crops, a track, a line of trees
        F.poly(box, (132, 134, 104), None)
        F.poly(P([(0, .42), (1, .66), (1, 1), (0, 1)]), (156, 148, 108), None)
        F.poly(P([(.30, 0), (.40, 0), (.66, 1), (.60, 1)]), (186, 176, 146), None)
        for i in range(9):
            x = .03 + i * .118 + r.uniform(-.02, .02)
            y, q = .42 + .24 * x, r.uniform(.045, .070)
            F.poly(P(clip([(x + q * .72 * math.cos(j * .785) * r.uniform(.8, 1.15), y + q * 1.2 * math.sin(j * .785) * r.uniform(.8, 1.15)) for j in range(8)])), (78, 92, 70), INK, DT)
    else:                                                                             # plain bars
        F.poly(box, (50, 56, 68), None)
        for i in range(6):
            y = .86 - i * .145
            F.poly(P([(.06, y - .035), (.14, y - .035), (.14, y + .035), (.06, y + .035)]), (196, 166, 92) if i in (1, 4) else (110, 150, 128), None)
            e = r.uniform(.40, .92)
            F.poly(P([(.19, y - .025), (e, y - .025), (e, y + .025), (.19, y + .025)]), (128, 138, 152), None)
    F.line(box + box[:1], INK, DT)


@piece('bunker screens', (2.5, .1, 1.02), {}, {}, wall=True)
def bunker_screens(p, img, cam, a, t):
    F = Fr(a, p)
    w, h = (F.w - .10) / 3, (F.h - .06) / 2
    for z in (h * .5, h * 1.5 + .06):                                                 # the two rails they hang on
        F.poly([(-F.w / 2 - .06, -.04, z - .03), (F.w / 2 + .06, -.04, z - .03), (F.w / 2 + .06, -.04, z + .03), (-F.w / 2 - .06, -.04, z + .03)], (96, 98, 100), INK, DT)
    kinds = [['bars', 'map', 'field'], ['map', 'rings', 'map']]
    for j in range(2):
        for i in range(3):
            _screen(F, -F.w / 2 + i * (w + .05), j * (h + .06), w, h, kinds[j][i], 11 + 7 * i + 31 * j)
    for x, s in ((-.42, 1), (.40, -1)):                                               # leads hanging in a bow under them
        F.line([(x + .10 * s * k, -.05, -.02 - .20 * math.sin(math.pi * k / 6)) for k in range(7)], (44, 44, 50), 1.6)


# ------------------------------------------------------------------------------------------------ the flag, the rack
@piece('bunker flag', (.62, .3, 2.2), {}, {})
def bunker_flag(p, img, cam, a, t):
    """Blue over yellow, hanging from its pole in a few long folds."""
    F = Fr(a, p)
    F.shadow(img, cam, grow=-.08, round_=True)
    F.drum(0, 0, 0, .05, .15, .13, (120, 96, 60))
    F.leg((0, 0, .04), (0, 0, F.h - .08), .014, (150, 118, 72))
    F.poly([(0, 0, F.h + .02), (.026, 0, F.h - .05), (.010, 0, F.h - .10), (-.010, 0, F.h - .10), (-.026, 0, F.h - .05)], (206, 164, 74), INK, DT)
    top, n, share = F.h - .12, 4, [0, .27, .52, .76, 1]
    drop = [.98, .80, .90, .76, .92]
    L, R = -.26, .36

    def edge(i, k):
        u = (L + (R - L) * share[i]) * (.12 + .88 * k ** .72) + (0, .014, -.014, .012, 0)[i] * math.sin(k * 5 + i)
        return u, -.02, top - (top - drop[i]) * k - .03 * (1 - k) * abs(share[i] - .45)
    row = [0, .08, .2, .36, .54, .72, .88, 1]
    for i in range(n):
        k_ = .50 + (.045, -.03, .05, -.02)[i]                                         # the cloth hangs by a corner: each fold shows the two colours meeting at its own height
        for c, a0, a1 in ((BLUE, 0, k_), (YELLOW, k_, 1)):
            ks = [a0] + [q for q in row if a0 < q < a1] + [a1]
            F.poly([edge(i, k) for k in ks] + [edge(i + 1, k) for k in ks[::-1]], dk(c, .86) if i in (1, 3) else c, None)
        F.line([edge(i, k_), edge(i + 1, k_)], INK, DT)
        if i:
            F.line([edge(i, k) for k in row], INK, DT)
    F.line([edge(0, k) for k in row] + [edge(i, 1) for i in range(1, n + 1)] + [edge(n, k) for k in row[::-1]] + [edge(0, 0)], INK, LW)


@piece('bunker rack', (.6, .45, 1.45), {}, {})
def bunker_rack(p, img, cam, a, t):
    """A steel rack: three radio sets, a grey box, a small case on top."""
    F = Fr(a, p)
    F.shadow(img, cam)
    w, d, h = F.w / 2, F.d / 2, F.h
    c = a['colour'] or (116, 122, 116)
    F.box((-w, w, -d, d, 0, h), c)
    f = -d - .004
    R = lambda u0, u1, z0, z1, col, ln=INK, lw=DT: F.poly([(u0, f, z0), (u1, f, z0), (u1, f, z1), (u0, f, z1)], col, ln, lw)      # noqa: E731
    dot = lambda u, z, r, col: F.poly([(u + r * math.cos(i * .524), f, z + r * math.sin(i * .524)) for i in range(12)], col, INK, DT)      # noqa: E731
    for k, z in enumerate((h - .30, h - .58, h - .86)):
        R(-w + .04, w - .04, z, z + .23, (74, 82, 72) if k % 2 == 0 else (88, 90, 86), INK, LW)
        R(-w + .08, -w + .25, z + .12, z + .19, (158, 178, 142))
        for i in range(3):
            dot(.03 + i * .085, z + .155, .026, (40, 42, 44))
        for i in range(5):
            dot(-w + .10 + i * .07, z + .05, .012, (206, 92, 70) if i == k + 1 else (168, 170, 160))
        R(.10, w - .08, z + .03, z + .085, (52, 54, 54))
    R(-w + .04, w - .04, .06, h - .92, dk(c, .9))
    for i in range(3):
        F.line([(-w + .10, f, .16 + i * .06), (w - .10, f, .16 + i * .06)], INK, DT)
    F.box((-.20, .14, -.12, .12, h, h + .16), (96, 104, 88))                           # a grey-green case, its handle
    F.line([(-.10, -.125, h + .10), (-.10, -.14, h + .13), (.04, -.14, h + .13), (.04, -.125, h + .10)], INK, 1.8)


# ------------------------------------------------------------------------------------------------ the table
@piece('bunker table', (1.3, 1.6, .76), {}, {})
def bunker_table(p, img, cam, a, t):
    F = Fr(a, p)
    F.shadow(img, cam)
    w, d, h = F.w / 2, F.d / 2, F.h
    ply, leg = a['colour'] or (198, 164, 118), (176, 140, 96)
    for v in (d - .30, -d + .28):                                                     # two trestles, the far one first
        for sg in (1, -1):
            for e in (.20, -.20):
                F.leg((sg * (w - .16), v, h - .06), (sg * (w - .12), v + e, 0), .032, leg)
        F.box((-w + .10, w - .10, v - .035, v + .035, .24, .31), leg)
        F.box((-w + .10, w - .10, v - .045, v + .045, h - .12, h - .035), leg)
    F.box((-w, w, -d, d, h - .036, h), ply)
    z = h + .002
    X, Y = w / .75, d                                                                 # everything on it is placed for a table of 1.5 x 2 m
    on = lambda q, c, ln=INK, lw=DT: F.poly([(x * X, y * Y, z) for x, y in q], c, ln, lw)           # noqa: E731
    ln = lambda q, c, lw=DT: F.line([(x * X, y * Y, z) for x, y in q], c, lw)                      # noqa: E731
    # the paper map: made up; a river, two roads, woods, a fold down the middle
    m = [(-.50, -.80), (.52, -.76), (.49, .52), (-.53, .50)]
    on(m, (232, 226, 204), INK, LW)
    q_ = random.Random(9)
    for x, y, e, c in ((-.27, -.06, .20, (190, 200, 158)), (.29, -.47, .115, (190, 200, 158)), (.27, .28, .13, (214, 200, 160)), (-.33, -.60, .09, (214, 200, 160))):      # woods and fields
        on(_blob(q_, x, y, e), c, None)
    ln(_easy([(-.49, -.36), (-.28, -.42), (-.08, -.52), (.06, -.30), (.02, -.02), (.16, .12), (.20, .34), (.36, .50)]), (108, 152, 178), 3.2)
    ln(_easy([(-.52, .34), (-.22, .30), (.12, -.06), (.50, -.14)]), (176, 104, 78), 1.8)
    ln(_easy([(-.22, -.78), (-.10, -.34), (.12, -.06), (.06, .51)]), (176, 104, 78), 1.8)
    for y in (-.45, -.13, .19):
        ln([(-.51, y), (.505, y)], (206, 200, 180), DT)
    for x in (-.255, 0, .255):
        ln([(x, -.785), (x, .505)], (206, 200, 180), DT)
    for x, y, c in ((-.28, .02, BLUE), (.02, -.18, BLUE), (.30, .22, BLUE), (.26, -.52, (196, 82, 64)), (-.06, .36, BLUE)):      # plain counters
        F.drum(x * X, y * Y, h, h + .014, .022, .022, c, lt(c, .15), DT)

    def laptop(x, v, s=0.):                                                           # open towards the people behind the table: we see its lid
        c = (92, 94, 100)
        q = lambda u, y, z_: (x + u * math.cos(s) - y * math.sin(s), v + u * math.sin(s) + y * math.cos(s), h + z_)      # noqa: E731
        F.poly([q(-.17, 0, .012), (q(.17, 0, .012)), q(.17, .24, .012), q(-.17, .24, .012)], dk(c, .8), INK, DT)
        F.poly([q(-.17, 0, 0), q(.17, 0, 0), q(.165, -.07, .225), q(-.165, -.07, .225)], c, INK, LW)
        F.poly([q(-.030, -.0395, .115), q(.030, -.0395, .115), q(.030, -.0440, .130), q(-.030, -.0440, .130)], lt(c, .35), None)

    def mug(x, v, c, side=1):
        F.line([(x + side * .040, v, h + .075), (x + side * .072, v, h + .068), (x + side * .072, v, h + .032), (x + side * .040, v, h + .022)], INK, 2.6)
        F.drum(x, v, h, h + .095, .038, .042, c, (92, 62, 44), LW)

    def radio(x, v):
        F.leg((x + .018, v, h + .15), (x + .022, v, h + .34), .006, (44, 46, 44))
        F.box((x - .034, x + .034, v - .02, v + .02, h, h + .155), (74, 82, 66))
        F.poly([(x - .022, v - .022, h + .100), (x + .022, v - .022, h + .100), (x + .022, v - .022, h + .130), (x - .022, v - .022, h + .130)], (160, 176, 140), INK, DT)
        for i in range(3):
            F.line([(x - .020, v - .022, h + .040 + i * .015), (x + .020, v - .022, h + .040 + i * .015)], INK, DT)
    items = [(.80, lambda: laptop(-.50 * X, .66 * Y, .10)), (.72, lambda: mug(.24 * X, .74 * Y, (206, 200, 186))), (.62, lambda: laptop(.50 * X, .62 * Y, -.12)), (.60, lambda: radio(-.04 * X, .70 * Y)),
             (.10, lambda: mug(-.63 * X, .06 * Y, (82, 108, 92), -1)), (-.05, lambda: radio(.62 * X, .02 * Y)), (-.42, lambda: mug(.64 * X, -.40 * Y, (156, 78, 62)))]
    for _, f in sorted(items, key=lambda q: -q[0]):
        f()
    for q, c in (([(-.66, -.42), (-.58, -.24)], (206, 164, 60)), ([(-.62, -.62), (-.60, -.42)], (70, 92, 140))):          # two pencils
        F.line([(x * X, y * Y, h + .008) for x, y in q], INK, 3.4)
        F.line([(x * X, y * Y, h + .008) for x, y in q], c, 2.0)
