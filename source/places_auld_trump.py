#!/usr/bin/env python3
"""MAP  places_auld_trump: the Oval Office as set pieces (Auld Lang Syne, 31 Dec 2026), drawn new from references/midterminal/oval-1 to -5 and our film Midterminal. One plan in metres, seen front on; each piece at its
real size. The flags are the press room's own (press flag: shows us | blue).

  oval room ........ the curved wall in pale stripes, its white cornice, the ceiling; three tall windows with gold curtains and swags; the wood floor and the blue carpet with its flowered border
                     (sky: night | day, what is outside; ahead: how far the floor and ceiling come towards us)
  oval desk ........ the big carved oak desk, front on: panelled ends, a plain oval in the middle, a telephone, a pen stand (`top bare`: nothing on it)
  oval chair ....... the tall leather chair behind it
"""
import math

from body import INK
from places_furniture import Fr, piece
from setparts import dk, mix

LW, DT = 1.1, .75
GOLD, CREAM, WHITE = (204, 158, 70), (230, 219, 190), (240, 236, 224)
BLUE, OAK, LEATHER = (44, 62, 118), (126, 74, 44), (92, 52, 40)
OUT = dict(night=dict(sky=(40, 50, 82), far=(30, 40, 62), near=(24, 34, 48), lawn=(38, 54, 58), trunk=(18, 24, 34)), day=dict(sky=(168, 200, 216), far=(112, 146, 112), near=(80, 122, 82), lawn=(116, 158, 92), trunk=(78, 62, 50)))
WIN, GAP = .56, 1.72                             # half a window's glass, and from one window to the next, metres
FOOT, HEAD = .42, 3.62                           # the bottom and the top of the glass


def _v(u):
    """How far the oval wall has come towards us at u."""
    return -5.5 * (1 - math.sqrt(max(0., 1 - (u / 4.4) ** 2)))


def _span(a, b, n=8):
    return [a + (b - a) * i / n for i in range(n + 1)]


def _band(F, a, b, z0, z1, col, line=INK, lw=LW, out=0., n=10):
    """A piece of the curved wall between two heights, `out` metres in front of it."""
    U = _span(a, b, n)
    F.poly([(u, _v(u) - out, z0) for u in U] + [(u, _v(u) - out, z1) for u in reversed(U)], col, line, lw)


@piece('oval room', (6.4, .1, 5.5), {'ahead': 'n', 'sky': 's', 'carpet': 'c', 'curtain': 'c'}, {'ahead': 7.4, 'sky': 'night', 'carpet': BLUE, 'curtain': GOLD}, wall=True, band=True)
def oval_room(p, img, cam, a, t):
    F = Fr(a, p)
    near, w, top, corn = -float(a['ahead']), 4.3, F.h, 4.55
    wall, cur = a['colour'] or CREAM, a['curtain']
    F.poly([(-w, near, 0), (w, near, 0), (w, 0, 0), (-w, 0, 0)], (150, 104, 66), None)                              # the wood floor
    for i in range(-14, 15):
        F.line([(i * .3, 0, 0), (i * .3, -1.9, 0)], dk((150, 104, 66), .82), DT)
    _carpet(F, near, a['carpet'])
    F.poly([(-w, near, top), (w, near, top), (w, 0, top), (-w, 0, top)], (238, 233, 219), None)
    _band(F, -w, w, 0, top, wall, INK, LW, n=40)
    for i in range(-21, 22):                                                                                        # the wallpaper's quiet stripes
        u = i * .16 + .08
        if abs(u) < 3.5:
            F.line([(u, _v(u), .2), (u, _v(u), corn)], dk(wall, .925), DT)
    _band(F, -w, w, corn + .30, top, (238, 233, 219), INK, DT, n=40)                                                 # the cove, the cornice, the skirting
    _band(F, -w, w, corn, corn + .30, WHITE, INK, LW, .10, 40)
    _band(F, -w, w, corn + .19, corn + .30, WHITE, INK, DT, .16, 40)
    for i in range(-27, 28):
        u = i * .12
        _band(F, u - .028, u + .028, corn + .075, corn + .135, dk(WHITE, .86), None, DT, .11, 1)
    _band(F, -w, w, 0, .20, WHITE, INK, LW, .03, 40)
    F.line([(u, _v(u) - .035, .155) for u in _span(-w, w, 40)], dk(WHITE, .72), DT)
    for i, c in enumerate((-GAP, 0., GAP)):
        _window(F, c, OUT.get(a['sky'], OUT['night']), i)
    for i, c in enumerate((-GAP, 0., GAP)):
        _curtains(F, c, cur, i)


def _window(F, c, o, i):
    W = lambda u, z, out=0.: (c + u, _v(c + u) - out, z)                                                             # noqa: E731
    _band(F, c - WIN - .13, c + WIN + .13, .20, HEAD + .16, WHITE, INK, LW, .03)
    _band(F, c - WIN, c + WIN, FOOT, HEAD, o['sky'], None)
    U = _span(-WIN, WIN, 28)
    line = lambda k, z, big: [W(u, z + big * (.55 * math.sin((c + u) * 1.9 + k) + .30 * math.sin((c + u) * 4.7 + 2 * k) + .10 * math.sin((c + u) * 17. + k))) for u in U]      # noqa: E731
    for tone, k, z, big in (('far', .4, 2.02, .34), ('near', 2.1, 1.62, .26)):                                       # trees over the garden wall, further and nearer; the lawn
        F.poly([W(-WIN, FOOT), W(WIN, FOOT)] + line(k, z, big)[::-1], o[tone], None)
    F.poly([W(-WIN, FOOT), W(WIN, FOOT), W(WIN, 1.12), W(-WIN, 1.12)], o['lawn'], None)
    bar = lambda u0, u1, z0, z1, lw=DT: F.poly([W(u0, z0, .01), W(u1, z0, .01), W(u1, z1, .01), W(u0, z1, .01)], WHITE, INK, lw * .8)      # noqa: E731
    for k in range(1, 6):
        z = FOOT + (HEAD - FOOT) * k / 6
        bar(-WIN, WIN, z - (.034 if k == 3 else .013), z + (.034 if k == 3 else .013))
    for k in (1, 2):
        u = -WIN + 2 * WIN * k / 3
        bar(u - .013, u + .013, FOOT, HEAD)
    F.line([W(u, z) for u, z in ((-WIN, FOOT), (WIN, FOOT), (WIN, HEAD), (-WIN, HEAD), (-WIN, FOOT))], INK, LW)


FOLDS = (0., .16, .30, .47, .60, .78, 1.)


def _curtains(F, c, col, i):
    """Long gold curtains either side of the glass, and the swags over the top with their fringe."""
    dark, C = dk(col, .80), lambda u, z, out=.09: (c + u, _v(c + u) - out, z)                                        # noqa: E731
    for s in (-1, 1):
        a, b = .40, .82
        foot = [.012 * math.sin(7 * q + i + s) for q in FOLDS]
        x = lambda q, z: s * (a + (b - a) * q + (.05 * (1 - q) if z > 3 else 0.) + foot[FOLDS.index(q)] * (z < 1))     # noqa: E731, B023
        F.poly([C(x(q, 0.), .03) for q in FOLDS] + [C(x(q, 4.), HEAD + .20) for q in reversed(FOLDS)], col, INK, LW)
        for q0, q1 in ((.16, .30), (.60, .78)):
            F.poly([C(x(q0, 0.), .035), C(x(q1, 0.), .035), C(x(q1, 4.), HEAD + .18), C(x(q0, 4.), HEAD + .18)], dark, None)
        for q in FOLDS[1:-1]:
            F.line([C(x(q, 0.), .035), C(x(q, 0.), 1.5), C(x(q, 4.), HEAD + .18)], INK, DT)
    lo, hi, half = HEAD - .02, HEAD + .56, .88
    for s in (-1, 1):                                                                                                # the tails, folded, over each end
        P = [(half + .03, hi - .02), (half + .05, lo - .52), (half - .07, lo - .40), (half - .09, lo - .30), (half - .19, lo - .16), (half - .22, hi - .02)]
        F.poly([C(s * u, z, .14) for u, z in P], col, INK, LW)
        F.poly([C(s * u, z, .14) for u, z in ((half - .07, lo - .40), (half - .09, lo - .30), (half - .11, hi - .05), (half - .05, hi - .05))], dark, INK, DT)
        F.line([C(s * u, z, .14) for u, z in ((half + .045, lo - .47), (half - .07, lo - .355))], dk(col, .62), LW)
    n = 3
    for k in range(n):                                                                                               # three swags, each a hanging curve with two folds and a fringe
        u0, u1 = -half + .10 + (2 * half - .20) * k / n, -half + .10 + (2 * half - .20) * (k + 1) / n
        drop = (.40, .46, .40)[k]
        hang = lambda q, d: (u0 + (u1 - u0) * q, hi - .10 - d * math.sin(math.pi * q) ** .8)                          # noqa: E731, B023
        Q = _span(0, 1, 14)
        F.poly([C(*hang(q, drop + .05), .15) for q in Q] + [C(u1, hi, .15), C(u0, hi, .15)], dk(col, .62), INK, LW)
        F.poly([C(*hang(q, drop), .15) for q in Q] + [C(u1, hi, .15), C(u0, hi, .15)], col, INK, DT)
        for d in (.13, .26):
            F.line([C(*hang(q, d), .15) for q in Q[1:-1]], dk(col, .66), DT)
    _band(F, c - half - .03, c + half + .03, hi - .035, hi + .075, dk(col, .88), INK, LW, .17, 6)


def _carpet(F, near, col):
    """The blue oval: a cream border with small red and green flowers, a gold line, and a pale eagle in a ring of stars well in front."""
    mid, A, B = -5.1, 3.55, 4.45
    ring = lambda k, n=96: [(q[0], q[1], 0.) for q in ((((A - k) * math.cos(2 * math.pi * i / n)), mid + (B - k) * math.sin(2 * math.pi * i / n)) for i in range(n)) if q[1] > near]      # noqa: E731
    F.poly(ring(0), dk(col, .72), INK, LW)
    F.poly(ring(.06), (226, 214, 184), INK, DT)
    F.poly(ring(.36), GOLD, INK, DT)
    F.poly(ring(.40), col, INK, DT)
    n = 84
    for i in range(n):
        th = 2 * math.pi * (i + .5) / n
        u, v = (A - .21) * math.cos(th), mid + (B - .21) * math.sin(th)
        if v < near + .3:
            continue
        r = .062 if i % 2 else .080
        F.poly([(u + r * math.cos(q * math.pi / 5), v + r * math.sin(q * math.pi / 5), 0) for q in range(10)], (172, 58, 50) if i % 2 else (84, 116, 76), INK, DT * .7)
    pale, c = mix((188, 192, 200), col, .25), -5.55
    for R, k in ((.86, pale), (.82, dk(col, .86))):
        F.poly([(R * math.cos(2 * math.pi * i / 48), c + R * math.sin(2 * math.pi * i / 48), 0) for i in range(48)], k, INK, DT)
    for i in range(26):
        th = 2 * math.pi * i / 26
        F.poly([(.72 * math.cos(th) + (.040 if j % 2 == 0 else .017) * math.sin(j * math.pi / 5), c + .72 * math.sin(th) + (.040 if j % 2 == 0 else .017) * math.cos(j * math.pi / 5), 0) for j in range(10)], pale, None)
    from places_pressroom import _eagle

    def put(P, fill, lw=1.):
        Q = [(x * 1.15, c + z * 1.15, 0) for x, z in P]
        F.poly(Q, mix(fill, col, .42), dk(col, .55) if lw else None, DT * max(lw, .5))
    _eagle(put, 1., True)


@piece('oval desk', (1.83, 1.05, .81), {'top': 's'}, {'top': 'full'})
def oval_desk(p, img, cam, a, t):
    """Front on: a heavy top, a panelled end either side of a wide middle panel with a plain oval, a stepped foot."""
    F = Fr(a, p)
    w, d, h = F.w / 2, F.d / 2, F.h
    c = a['colour'] or OAK
    F.box((-w + .05, w - .05, -d + .04, d - .04, 0, h - .07), c)
    f = lambda u0, u1, z0, z1, col, lw=DT, v=-d + .035: F.poly([(u0, v, z0), (u1, v, z0), (u1, v, z1), (u0, v, z1)], col, INK, lw)      # noqa: E731
    f(-w + .02, w - .02, 0, .085, dk(c, .84), LW, -d + .01)
    f(-w + .05, w - .05, h - .155, h - .07, dk(c, .92))
    for s in (-1, 1):
        x0, x1 = sorted((s * (w - .08), s * (w - .52)))
        f(x0, x1, .12, h - .18, dk(c, .90))
        for z0, z1 in ((.15, .37), (.40, h - .21)):
            f(x0 + .035, x1 - .035, z0, z1, dk(c, 1.10))
            f(x0 + .075, x1 - .075, z0 + .035, z1 - .035, dk(c, .95))
        for x in (s * (w - .065), s * (w - .565)):
            f(x - .022, x + .022, .085, h - .155, dk(c, 1.06))
    f(-w + .62, w - .62, .12, h - .18, dk(c, .90))
    f(-w + .66, w - .66, .155, h - .215, dk(c, 1.10))
    o = [(.155 * math.cos(q * math.pi / 14), -d + .03, .375 + .165 * math.sin(q * math.pi / 14)) for q in range(28)]
    F.poly(o, dk(c, .86), INK, DT)
    F.poly([(u * .78, v, .375 + (z - .375) * .80) for u, v, z in o], dk(c, 1.02), INK, DT)
    F.box((-w, w, -d, d, h - .07, h), dk(c, 1.08))
    if a['top'] == 'bare':
        return
    F.box((.44, .66, -.18, .04, h, h + .055), (44, 44, 50))                                                           # the telephone, a pen stand
    F.box((.43, .49, -.19, .05, h + .055, h + .095), (58, 58, 66))
    F.box((-.66, -.40, -.16, -.04, h, h + .03), dk(c, .62))
    for u in (-.58, -.48):
        F.line([(u, -.10, h + .03), (u + .03, -.10, h + .17)], INK, LW * 1.6)


@piece('oval chair', (.72, .60, 1.28))
def oval_chair(p, img, cam, a, t):
    """The back of a tall buttoned chair, turned to us over the desk."""
    F = Fr(a, p)
    c, w, h = a['colour'] or LEATHER, F.w / 2, F.h
    F.box((-w * .8, w * .8, -.25, .25, .40, .52), dk(c, .9))
    F.poly([(-w * .86, 0, .50), (w * .86, 0, .50), (w, 0, .78), (w * .94, 0, 1.14), (w * .66, 0, h), (-w * .66, 0, h), (-w * .94, 0, 1.14), (-w, 0, .78)], c, INK, LW)
    F.poly([(-w * .68, -.02, .56), (w * .68, -.02, .56), (w * .78, -.02, .80), (w * .72, -.02, 1.10), (w * .52, -.02, h - .08), (-w * .52, -.02, h - .08), (-w * .72, -.02, 1.10), (-w * .78, -.02, .80)], dk(c, 1.10), INK, DT)
    for i, j in ((-1, 0), (1, 0), (-1, 1), (1, 1), (0, .5)):
        F.drum(i * w * .34, -.025, .74 + .24 * j, .765 + .24 * j, .013, .013, dk(c, .7))
