#!/usr/bin/env python3
"""MAP  places_pressroom: the Pentagon press room as set pieces (First Strike, 28 Dec 2026; notes/archive/first-strike-pressroom-job.md). Drawn new from references/first-strike/sam-6 and sam-7, and pressroom-*.jpg (the empty room, its ceiling, its lectern).
One plan in metres, seen front on; each piece at its real size.

  press backdrop ..... the end of the room: a wood panel behind the sign, a grey-blue one each side, wood again, then dark blue curtains; the pale beam over them, the tiled ceiling, the platform's
                       dark carpet up to the lens (panel, bay, side: how far from the middle each of the three ends; ahead: how far carpet and ceiling come towards us)
  stage lights ....... a black rail with square studio lamps (n)
  pentagon sign ...... the dark oval, pale rim, the five-sided building from above, THE PENTAGON, WASHINGTON
  press flag ......... shows us | blue | white: a flag hanging from its pole in folds, gold spike and stand (spread: how far the cloth reaches left and right of the pole, metres)
  press lectern ...... dark blue desk with a light top edge on a wood body, 1.15 m high; its round seal (DEPARTMENT OF WAR, our own eagle) and a thin microphone

The seal, the sign and the eagles are our own simple drawings, never a trace. Lines and shapes: places_furniture.Fr. The reporters in front: blocks_reporters.py.
"""
import math
import random

from body import INK
from places_furniture import Fr, _words, lt, piece
from setparts import dk, mix

LW, DT = 1.1, .75             # an outline, a line inside: First Strike's own widths (Sam, 28 Dec: "understated"). A new film's: houseline.py
GOLD, NAVY, RED, CREAM = (206, 164, 74), (38, 46, 92), (178, 48, 52), (236, 232, 222)


# ------------------------------------------------------------------------------------------------ shapes
def _cut(P, Q):
    """The part of the convex shape P inside the convex shape Q (both lists of (u, z))."""
    n = len(Q)
    turn = sum(Q[i][0] * Q[(i + 1) % n][1] - Q[(i + 1) % n][0] * Q[i][1] for i in range(n)) > 0
    for i in range(n):
        (ax, ay), (bx, by) = Q[i], Q[(i + 1) % n]
        side = lambda p: ((bx - ax) * (p[1] - ay) - (by - ay) * (p[0] - ax)) * (1 if turn else -1)      # noqa: E731, B023
        out = []
        for j in range(len(P)):
            p, q = P[j], P[(j + 1) % len(P)]
            a, b = side(p), side(q)
            if a >= 0:
                out.append(p)
            if (a >= 0) != (b >= 0):
                k = a / (a - b)
                out.append((p[0] + (q[0] - p[0]) * k, p[1] + (q[1] - p[1]) * k))
        P = out
        if not P:
            return []
    return P


def _curve(P, n=8, closed=True):
    """A smooth line through the points P."""
    m, out = len(P), []
    for i in range(m if closed else m - 1):
        g = (lambda k: P[k % m]) if closed else (lambda k: P[min(max(k, 0), m - 1)])
        a, b, c, d = g(i - 1), g(i), g(i + 1), g(i + 2)
        for j in range(n):
            t = j / n
            out.append(tuple(.5 * (2 * b[q] + (c[q] - a[q]) * t + (2 * a[q] - 5 * b[q] + 4 * c[q] - d[q]) * t * t + (3 * b[q] - a[q] - 3 * c[q] + d[q]) * t ** 3) for q in (0, 1)))
    return out if closed else out + [P[-1]]


def _star(u, z, r, turn=0.):
    return [(u + (r if i % 2 == 0 else r * .42) * math.sin(turn + math.pi * i / 5), z + (r if i % 2 == 0 else r * .42) * math.cos(turn + math.pi * i / 5)) for i in range(10)]


def _serif(F, img, text, ring, colour, weight=800, tall=1.):
    """Carved capitals on a flat board: Cinzel at a true bold (places_furniture._words only has its thinnest), drawn once, large, and scaled. ring: bottom left, bottom right, top right, top left."""
    import os
    import cv2
    import numpy as np
    import setparts
    from PIL import Image, ImageDraw, ImageFont
    q = F.two_pts(ring)
    if len(q) < 4:
        return
    font = ImageFont.truetype(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts', 'Cinzel-Variable.ttf'), 120)
    font.set_variation_by_axes([weight])
    x0, y0, x1, y1 = font.getbbox(text)
    m = Image.new('L', (x1 - x0, y1 - y0), 0)
    ImageDraw.Draw(m).text((-x0, -y0), text, font=font, fill=255)
    dst = np.float32([F.p.cam.P(*c) for c in q])
    if setparts.LETTERS[0] is not None:                                               # the set's rough line leaves small words alone
        setparts.LETTERS[0].append((text, float(np.linalg.norm(dst[3] - dst[0])), tuple(float(v) for v in dst.mean(0))))
    X0, Y0 = np.floor(dst.min(0)).astype(int)
    X1, Y1 = np.ceil(dst.max(0)).astype(int)
    k = max(1, m.width // max(1, 3 * (X1 - X0)))
    if k > 1:
        m = m.resize((m.width // k, m.height // k), Image.BOX)
    M = cv2.getPerspectiveTransform(np.float32([[0, m.height], [m.width, m.height], [m.width, 0], [0, 0]]), (dst - (X0, Y0)).astype(np.float32) * 3)
    big = cv2.warpPerspective(np.asarray(m), M, (int(X1 - X0) * 3, int(Y1 - Y0) * 3), flags=cv2.INTER_LINEAR)
    out = Image.fromarray(big).resize((int(X1 - X0), int(Y1 - Y0)), Image.BOX)
    img.paste(Image.new(img.mode, out.size, tuple(colour) + ((255,) if img.mode == 'RGBA' else ())), (int(X0), int(Y0)), out)


# ------------------------------------------------------------------------------------------------ the room
@piece('press backdrop', (6., .05, 2.95), {'panel': 'n', 'bay': 'n', 'side': 'n', 'ahead': 'n', 'wood': 'c', 'curtain': 'c', 'carpet': 'c'},
       {'panel': .44, 'bay': .78, 'side': 1.02, 'ahead': 5.9, 'wood': (128, 62, 44), 'curtain': (38, 62, 104), 'carpet': (92, 98, 114)}, wall=True, band=True)
def press_backdrop(p, img, cam, a, t):
    """The end of the room, square on: ceiling, carpet, walls, the wood panel behind the sign, curtains."""
    F = Fr(a, p)
    w, h, near = F.w / 2, F.h, -float(a['ahead'])
    wall = a['colour'] or (124, 133, 154)
    wood, cur, car = a['wood'], a['curtain'], a['carpet']
    r = random.Random(5)
    up = lambda u0, u1, z0, z1, c, line=INK, lw=DT: F.poly([(u0, 0, z0), (u1, 0, z0), (u1, 0, z1), (u0, 0, z1)], c, line, lw)      # noqa: E731
    F.poly([(-w, near, 0), (w, near, 0), (w, 0, 0), (-w, 0, 0)], car, None)
    for v in (-.62, -1.24, -1.86, -2.48):                                             # carpet squares
        F.line([(-w, v, 0), (w, v, 0)], dk(car, .84), DT)
    for i in range(-7, 8):
        F.line([(i * .62 + .2, 0, 0), (i * .62 + .2, -2.6, 0)], dk(car, .84), DT)
    ceil = (206, 208, 206)
    F.poly([(-w, near, h), (w, near, h), (w, 0, h), (-w, 0, h)], ceil, None)
    for i in range(1, 6):
        F.line([(-w, -.6 * i, h), (w, -.6 * i, h)], dk(ceil, .8), DT)
    for i in range(-6, 7):
        F.line([(i * .6 + .3, 0, h), (i * .6 + .3, near, h)], dk(ceil, .8), DT)
    for i in (-2, 1):                                                                 # two flat lights in the ceiling
        F.poly([(i * .6 + .3, -.6, h), (i * .6 + .9, -.6, h), (i * .6 + .9, -1.2, h), (i * .6 + .3, -1.2, h)], (244, 243, 232), INK, DT)
    beam = h - .33                                                                    # the pale beam under the ceiling, over everything
    P, B, S = float(a['panel']), float(a['bay']), float(a['side'])

    def boards(u0, u1):
        up(u0, u1, 0, beam, wood, INK, LW)
        n = max(1, round((u1 - u0) / .24))
        for i in range(1, n):
            F.line([(u0 + (u1 - u0) * i / n, 0, 0), (u0 + (u1 - u0) * i / n, 0, beam)], dk(wood, .72), DT)
        for i in range(round(18 * (u1 - u0))):                                        # a few long grain lines
            u, z, n = r.uniform(u0 + .03, u1 - .03), r.uniform(.2, beam - .75), r.uniform(.25, .7)
            F.line([(u, 0, z), (u + r.uniform(-.008, .008), 0, z + n / 2), (u + r.uniform(-.006, .006), 0, z + n)], dk(wood, .86), DT)
    boards(-P, P)
    for s in (-1, 1):
        boards(min(s * B, s * S), max(s * B, s * S))
        up(min(s * P, s * B), max(s * P, s * B), 0, beam, wall, INK, LW)
        for z in (.88, 1.76):
            F.line([(s * P, 0, z), (s * B, 0, z)], dk(wall, .84), DT)
    for s in (-1, 1):                                                                 # curtains: uneven folds, floor to ceiling
        u, k = S, 0
        F.poly([(s * S, 0, .02), (s * w, 0, .02), (s * w, 0, beam), (s * S, 0, beam)], cur, INK, LW)
        while u < w - .1 and u < 2.2:
            n = r.uniform(.05, .095)
            foot = r.uniform(-.012, .012)
            if k % 2:
                F.poly([(s * u, 0, .02), (s * (u + n), 0, .02), (s * (u + n + foot), 0, beam), (s * (u + foot), 0, beam)], dk(cur, .76), None)
            F.line([(s * u, 0, .02), (s * (u + foot), 0, beam)], INK, DT)
            u, k = u + n, k + 1
    up(-w, w, beam, h, (176, 184, 196), INK, LW)
    up(-S, S, 0, .09, (52, 54, 64), INK, LW)                                          # a dark skirting: where the wall stops and the carpet starts
    F.line([(-w, 0, beam + .05), (w, 0, beam + .05)], (128, 136, 150), DT)


@piece('stage lights', (2.0, .16, .40), {'n': 'n'}, {'n': 4})
def stage_lights(p, img, cam, a, t):
    """Square studio lamps with black frames, hung in pairs from a thin black rail and tipped down at the stage."""
    F = Fr(a, p)
    c = a['colour'] or (48, 50, 58)
    n = int(a['n'])
    F.box((-F.w / 2 - .4, F.w / 2 + .4, -.015, .015, F.h - .03, F.h), c)
    for i in range(n):
        s = -1 if i < n / 2 else 1
        u = (-.5 + (i + .5) / n) * F.w + (.05 * s * (1 if i % 2 == (0 if s < 0 else 1) else -1))
        g = -s * (.05 + .05 * (i % 2))
        q = lambda x, z: (u + x * math.cos(g) - z * math.sin(g), 0, F.h - .235 + x * math.sin(g) + z * math.cos(g))      # noqa: E731, B023
        F.poly([(u - .013, 0, F.h - .03), (u + .013, 0, F.h - .03), q(.013, .10), q(-.013, .10)], c, INK, DT)
        F.poly([q(-.115, .115), q(.115, .115), q(.128, -.115), q(-.128, -.115)], c, INK, LW)
        F.poly([q(-.093, .088), q(.093, .088), q(.103, -.094), q(-.103, -.094)], (246, 243, 228), INK, DT)


# ------------------------------------------------------------------------------------------------ the sign
@piece('pentagon sign', (1.20, .06, .85), {}, {}, wall=True)
def pentagon_sign(p, img, cam, a, t):
    F = Fr(a, p)
    A, B, zc, v = F.w / 2, F.h / 2, F.h / 2, -F.d / 2
    dark, rim, pale, line = (44, 46, 56), (232, 231, 226), (186, 206, 206), (92, 116, 124)
    k = A / .72                                                                       # everything on it grows and shrinks with it
    at = lambda s, q: (s * k, v, zc + q * k)                                          # noqa: E731
    F.oval(at, 0, 0, .72, B / k, rim, LW, n=60)
    F.oval(at, 0, 0, .672, B / k - .048, dark, DT, n=60)
    # the building: a flat five-sided roof seen from above and in front, its near walls below it
    cz, sq = .185, .40                                                                # the roof's middle; how flat we see it
    ang = [math.radians(90 + 72 * i) for i in range(5)]                                 # a corner at the far side, a flat wall towards us
    five = lambda e, dz=0.: [(e * math.cos(g) * 1.0, cz + e * math.sin(g) * sq + dz) for g in ang]      # noqa: E731
    R, tall = .50, .090
    o, lo = five(R), five(R, -tall)
    put = lambda P, c, lw=DT, ln=INK: F.poly([at(*q) for q in P], c, ln, lw)           # noqa: E731
    for i, j, c in ((1, 2, dk(pale, .80)), (3, 4, dk(pale, .80)), (2, 3, lt(pale, .38))):
        put([o[i], o[j], lo[j], lo[i]], c)
        n = 15 if (i, j) == (2, 3) else 5                                             # its windows, two rows
        for m in range(n):
            for z in (.22, .62):
                e = lambda f, d: (o[i][0] + (o[j][0] - o[i][0]) * f, o[i][1] + (o[j][1] - o[i][1]) * f - tall * d)      # noqa: E731, B023
                f0 = (m + .28) / n
                put([e(f0, z), e(f0 + .46 / n, z), e(f0 + .46 / n, z + .20), e(f0, z + .20)], line, 0, None)
    put([(-.062, o[2][1] + .004), (.062, o[2][1] + .004), (.055, lo[2][1] - .006), (-.055, lo[2][1] - .006)], lt(pale, .6))      # the door block
    put(o, pale)
    for e in (.40, .305, .21):                                                      # its rings
        put(five(e), dk(pale, .84) if e in (.40, .21) else pale, DT, line)
    put(five(.115), (150, 172, 150), DT, line)                                        # the green middle
    for g in ang:                                                                     # the five corridors
        F.line([at(.10 * math.cos(g), cz + .10 * math.sin(g) * sq), at(R * math.cos(g), cz + R * math.sin(g) * sq)], lt(pale, .45), LW)
    _serif(F, img, 'THE PENTAGON', [at(-.53, -.212), at(.53, -.212), at(.53, -.118), at(-.53, -.118)], CREAM)
    _serif(F, img, 'WASHINGTON', [at(-.31, -.312), at(.31, -.312), at(.31, -.255), at(-.31, -.255)], CREAM)


# ------------------------------------------------------------------------------------------------ the eagle (ours)
def _eagle(put, k=1., plain=False):
    """A simple eagle with a striped shield, wings spread; put(points, fill, lw) in units where the bird is about 1 wide."""
    brown, dark, white = (150, 94, 62), (98, 58, 44), (240, 236, 226)
    for s in (-1, 1):
        root = ((.10, .06), (.14, .11), (.18, .16), (.215, .21), (.245, .26), (.265, .30), (.275, .335))
        tip = ((.185, -.15), (.285, -.115), (.375, -.035), (.445, .075), (.490, .205), (.500, .345), (.450, .500))
        for (x0, y0), (x1, y1) in zip(root, tip):                                     # long pointed flight feathers hanging from the raised arm of the wing
            n = math.hypot(x1 - x0, y1 - y0)
            ex, ey = (x1 - x0) / n, (y1 - y0) / n
            q = lambda d, e: (s * (x0 + d * n * ex - e * ey), y0 + d * n * ey + e * ex)      # noqa: E731, B023
            put([q(0, -.036), q(.60, -.040), q(.88, -.024), q(1, 0), q(.88, .026), q(.60, .040), q(0, .036)], dark, .9)
        put(_curve([(s * x, y) for x, y in ((.045, .02), (.075, .14), (.150, .275), (.235, .385), (.300, .395), (.325, .345), (.285, .250), (.215, .145), (.130, .010))], 5), brown, 1.)      # the arm of the wing, up to its bend
    for x in (-.075, 0, .075):                                                        # tail: three white feathers
        put([(x * .7 - .035, -.22), (x * 1.5 - .045, -.40), (x * 1.5 + .045, -.40), (x * .7 + .035, -.22)], white, 1.)
    put(_curve([(-.085, .10), (-.110, -.05), (-.080, -.23), (0, -.28), (.080, -.23), (.110, -.05), (.085, .10), (0, .13)], 5), brown, 1.)
    put([(-.075, .075), (-.040, .040), (-.012, .075), (.018, .040), (.046, .075), (.076, .068), (.070, .15), (.074, .215), (.030, .262), (-.022, .250), (-.052, .195)], white, 1.)      # white head, its ragged ruff
    put([(.066, .228), (.128, .212), (.150, .160), (.112, .176), (.072, .172)], GOLD, 1.)                 # hooked beak
    put([(.022, .212), (.050, .222), (.052, .200), (.028, .194)], (40, 34, 36), 0)                     # eye
    if not plain:
        for i, (x, y) in enumerate(((-.36, -.17), (-.33, -.25), (-.27, -.32))):                              # arrows on one side
            put([(-.06, -.21 + .01 * i), (x, y)], (None, GOLD), 2.2)
            put([(x - .05, y - .022), (x + .012, y + .032), (x + .026, y - .036)], GOLD, 1.)
        put([(.06, -.21), (.20, -.24), (.32, -.20)], (None, (98, 124, 78)), 2.2)                             # a leafy twig on the other
        for x, y in ((.15, -.20), (.19, -.285), (.25, -.18), (.30, -.255), (.34, -.17)):
            put(_curve([(x - .035, y - .004), (x, y + .024), (x + .038, y + .006), (x, y - .022)], 4), (104, 132, 84), .8)
    sh = [(-.085, .045), (.085, .045), (.085, -.10), (.045, -.175), (0, -.20), (-.045, -.175), (-.085, -.10)]
    put(sh, white, 1.)
    for x in (-.051, 0, .051):
        put(_cut([(x - .012, .05), (x + .012, .05), (x + .012, -.21), (x - .012, -.21)], sh), RED, 0)
    put([(-.085, .045), (.085, .045), (.085, -.02), (-.085, -.02)], NAVY, 1.)


# ------------------------------------------------------------------------------------------------ the flags
@piece('press flag', (.95, .30, 2.4), {'shows': 's', 'spread': 'nums'}, {'shows': 'us', 'spread': (.36, .42)})
def press_flag(p, img, cam, a, t):
    """A flag on its pole, indoors: tied near the top, it falls in a few long folds that spread as they go down."""
    F = Fr(a, p)
    shows = a['shows']
    L, R = a['spread']
    top, foot = F.h - .13, .42
    r = random.Random(int(a.get('seed', 0)) * 13 + dict(us=2, blue=7, white=9).get(shows, 1))
    F.drum(0, 0, 0, .05, .15, .13, (150, 116, 56))                                    # stand, pole, spike
    F.leg((0, 0, .04), (0, 0, F.h - .11), .014, (156, 122, 66))
    F.poly([(q[0], 0, q[1]) for q in _curve([(0, F.h + .02), (.028, F.h - .06), (.012, F.h - .115), (-.012, F.h - .115), (-.028, F.h - .06)], 5)], GOLD, INK, DT)
    # the folds: n long strips; edge[i](k) is where strip edge i is at k of the way down
    n = 5
    share = [0, .19, .41, .60, .82, 1]
    drop = [foot + e for e in (.17, .035, .10, .0, .075, .15)]
    sway = [0, .012, -.016, .014, -.010, 0]
    row = (0., .06, .16, .34, .56, .78, 1.)

    def edge(i, k):
        wide = .10 + .90 * k ** .80
        u = (-L + (L + R) * share[i]) * wide + sway[i] * math.sin(k * 5.2 + i)
        return u, top - (top - drop[i]) * k - .030 * (1 - k) * abs(share[i] - .45)
    quads = [(i, [edge(i, row[j]), edge(i + 1, row[j]), edge(i + 1, row[j + 1]), edge(i, row[j + 1])]) for i in range(n) for j in range(len(row) - 1)]
    jog = [0, .028, -.012, .030, .004]                                                  # each fold slips the pattern a little
    fold = lambda i, c: dk(c, .86) if i in (1, 3) else c                               # noqa: E731  one flat darker tone for a fold turned away
    v = -.02
    put = lambda P, c, ln=None, lw=DT: P and len(P) > 2 and F.poly([(q[0], v, q[1]) for q in P], c, ln, lw)      # noqa: E731
    if shows == 'us':
        # the cloth hangs by its corner, so everything on it slants: e runs along the stripes (down to the right), h across them (down to the left)
        g = math.radians(57)
        e, h = (math.cos(g), -math.sin(g)), (-math.sin(g), -math.cos(g))
        o, sw, blue, white, red = (.02, top + .05), .092, (46, 52, 104), (232, 226, 214), (184, 50, 54)
        spot = lambda s, q, i=0: (o[0] + e[0] * s + h[0] * q, o[1] + e[1] * s + h[1] * q - jog[i])                 # noqa: E731
        cs, cq = .66, .46                                                             # the blue corner's two sides
        for i, Q in quads:
            for j in range(-9, 13):
                put(_cut([spot(-3, cq + j * sw, i), spot(3, cq + j * sw, i), spot(3, cq + (j + 1) * sw, i), spot(-3, cq + (j + 1) * sw, i)], Q), fold(i, red if j % 2 else white))
            put(_cut([spot(-3, -3, i), spot(cs, -3, i), spot(cs, cq, i), spot(-3, cq, i)], Q), fold(i, blue))
        for i, Q in quads:                                                            # one thin line between two colours
            for j in range(-9, 13):
                q_ = cq + j * sw
                seg = _cut([spot(cs if j < 0 else -3, q_, i), spot(3, q_, i), spot(3, q_ + 1e-4, i), spot(cs if j < 0 else -3, q_ + 1e-4, i)], Q)
                if len(seg) > 2:
                    seg.sort(key=lambda c: c[0])
                    F.line([(seg[0][0], v, seg[0][1]), (seg[-1][0], v, seg[-1][1])], INK, DT * .8)
            seg = _cut([spot(cs, -3, i), spot(cs + 1e-4, -3, i), spot(cs + 1e-4, cq, i), spot(cs, cq, i)], Q)
            if len(seg) > 2:
                seg.sort(key=lambda c: c[1])
                F.line([(seg[0][0], v, seg[0][1]), (seg[-1][0], v, seg[-1][1])], INK, DT * .8)
        for a_ in range(9):                                                             # stars, whole ones only
            for b_ in range(9):
                s_, q_ = .125 + a_ * .080 + (.040 if b_ % 2 else 0), -.30 + b_ * .082
                if s_ > cs - .03 or q_ > cq - .03:
                    continue
                c = spot(s_, q_)
                k = (top - c[1]) / (top - foot)
                if k > .09 and edge(0, k)[0] + .026 < c[0] < edge(n, k)[0] - .026:
                    put(_star(c[0], c[1], .023, .2), (238, 234, 224))
    else:
        sky, white = (112, 170, 212), (234, 232, 226)
        for i, Q in quads:
            put(Q, fold(i, sky if shows == 'blue' or i > 2 else white))
        c = (.055 if shows == 'blue' else .02, 1.0)
        k = .50                                                                       # below his flying hands, so a toy is never read against feathers
        bare = img.copy()                                                             # the badge is on the cloth: cut to the flag's own edge

        def bird(P, col, lw):
            P = [(c[0] + x * k * .80, v - .002, c[1] + y * k * 1.10) for x, y in P]
            if isinstance(col, tuple) and col and col[0] is None:
                F.line(P, INK, DT * lw * 1.7)
                F.line(P, col[1], DT * lw)
            elif col is None:
                F.line(P, INK, DT * lw * .8)
            else:
                F.poly(P, col, INK if lw else None, DT * max(lw, .5))
        _eagle(bird)
        from PIL import Image, ImageDraw
        m = Image.new('L', img.size, 0)
        sil = [edge(0, q / 24) for q in range(25)] + [edge(i, 1.) for i in range(1, n)] + [edge(n, q / 24) for q in range(24, -1, -1)]
        ImageDraw.Draw(m).polygon([F.p.cam.P(*c_) for c_ in F.two_pts([(x, v, z) for x, z in sil])], fill=255)
        bare.paste(img, (0, 0), m)
        img.paste(bare, (0, 0))
        for u, z in (((.03, 1.72),) if shows == 'blue' else ((-.05, 1.68),)):
            put(_star(u, z, .052, .15), white if shows == 'blue' else sky, INK, DT * .8)
    # the gold fringe, the folds' own lines, and one outline round all of it
    hem = [edge(i, 1.) for i in range(n + 1)]
    for i in range(n):
        (x0, z0), (x1, z1) = hem[i], hem[i + 1]
        put([(x0, z0), (x1, z1), (x1, z1 - .045), (x0, z0 - .045)], GOLD, INK, DT)
        for q in range(1, 5):
            x, z = x0 + (x1 - x0) * q / 5, z0 + (z1 - z0) * q / 5
            F.line([(x, v, z - .006), (x, v, z - .040)], dk(GOLD, .66), DT * .8)
    ks = [q / 24 for q in range(25)]
    for i in range(1, n):
        lo = (.05, .10, .03, .14)[i - 1]
        F.line([(edge(i, k)[0], v, edge(i, k)[1]) for k in ks if k >= lo], INK, DT)
    ring = [edge(0, k) for k in ks] + [edge(n, k) for k in reversed(ks)]
    F.line([(x, v, z) for x, z in [hem[0]] + list(reversed(ring[:25])) + list(reversed(ring[25:])) + [hem[-1]]], INK, LW)
    F.drum(0, -.02, top - .055, top - .025, .034, .034, GOLD)                         # the cord that ties it


# ------------------------------------------------------------------------------------------------ the lectern
def _seal(F, img, u, v, z, R):
    """The round seal: gold rim, dark ring with its words, a pale blue middle with rays and our own eagle."""
    at = lambda s, q: (u + s, v, z + q)                                                # noqa: E731
    sky = (138, 184, 208)
    F.oval(at, 0, 0, R, None, GOLD, LW, n=56)
    F.oval(at, 0, 0, R * .955, None, (40, 48, 88), DT, n=56)
    F.oval(at, 0, 0, R * .70, None, GOLD, DT, n=48)
    F.oval(at, 0, 0, R * .665, None, sky, DT, n=48)
    r = R * .665
    for i in range(9):                                                                # rays over the bird: flat paler wedges
        g = math.radians(22 + 17 * i)
        F.poly([at(.18 * r * math.cos(g), .18 * r * math.sin(g)), at(.97 * r * math.cos(g - .065), .97 * r * math.sin(g - .065)), at(.97 * r * math.cos(g + .065), .97 * r * math.sin(g + .065))], lt(sky, .42), None)

    def bird(P, col, lw):
        P = [at(x * r * 1.70, y * r * 1.62 - .02 * r) for x, y in P]
        if isinstance(col, tuple) and col and col[0] is None:
            F.line(P, INK, DT * lw * 1.5)
            F.line(P, col[1], DT * lw * .9)
        elif col is None:
            F.line(P, INK, DT * .8)
        else:
            F.poly(P, col, INK if lw else None, DT * max(lw, .4))
    _eagle(bird)
    text, wide = 'DEPARTMENT OF WAR', dict(M=1.28, W=1.36, I=.5, N=1.08, O=1.1, A=1.08, F=.9, E=.9, P=.93, T=.95, R=1.) | {' ': .62}
    total = sum(wide.get(c, 1.) for c in text)
    span, s = math.radians(196), 0.
    for ch in text:
        k = wide.get(ch, 1.)
        g = math.pi / 2 + span / 2 - span * (s + k / 2) / total
        s += k
        if ch == ' ':
            continue
        c_, s_ = math.cos(g), math.sin(g)
        q = lambda x, y: at((R * .828 + y) * c_ + x * s_, (R * .828 + y) * s_ - x * c_)      # noqa: E731, B023
        hw, hh = R * .074 * k, R * .080
        _words(F, img, ch, [q(-hw, -hh), q(hw, -hh), q(hw, hh), q(-hw, hh)], CREAM)
    for i in range(7):                                                                # stars along the bottom: ours
        g = math.radians(-90 + (i - 3) * 19)
        F.poly([at(*c) for c in _star(R * .828 * math.cos(g), R * .828 * math.sin(g), R * .062, math.pi / 2 - g + math.pi)], GOLD, None)


@piece('press lectern', (.80, .32, 1.15), {'mic': 'n', 'seal': 'n'}, {'mic': -.05, 'seal': .112})
def press_lectern(p, img, cam, a, t):
    """The lectern: a wide shallow dark blue desk top with rounded ends on a solid wood body, the seal on its front, one thin microphone."""
    F = Fr(a, p)
    c = a['colour'] or (40, 50, 98)
    w, d, h = F.w / 2, F.d / 2, F.h
    lip, deep = h - .03, .185                                                         # the front edge sits a little lower; how deep the front band is
    body = .30
    wood, foot = (168, 104, 66), .05                                                    # a wood body that widens to the floor, dark blue posts at its corners and middle (wide enough to hide him)
    q = lambda k, z: (k * (body + foot * (1 - z / lip)), -d + .04, z)                  # noqa: E731
    F.poly([q(-1, 0), q(1, 0), q(1, lip - .1), q(-1, lip - .1)], wood, INK, LW)
    for k0, k1 in ((-1, -.90), (-.055, .055), (.90, 1)):
        F.poly([q(k0, 0), q(k1, 0), q(k1, lip - .1), q(k0, lip - .1)], dk(c, .85), INK, DT)
    for k in (-.70, -.44, -.24, .20, .50, .72):
        F.line([q(k, .1), q(k * .99, lip - .2)], dk(wood, .84), DT)
    bow = lambda u: .022 * (1 - (u / w) ** 2)                                         # noqa: E731  the front edge rises a touch in the middle
    us = [-w + 2 * w * i / 20 for i in range(21)]
    F.poly([(-w + .05, d, h), (w - .05, d, h)] + [(u, -d, lip + bow(u)) for u in reversed(us)], lt(c, .20), INK, LW)                 # the top
    band = [(u, -d, lip + bow(u)) for u in us] + [(w - .008, -d, lip - deep * .55), (w - .05, -d, lip - deep * .92)] + [(u, -d, lip - deep - .018 * (1 - (u / w) ** 2)) for u in reversed(us[2:-2])] + [(-w + .05, -d, lip - deep * .92), (-w + .008, -d, lip - deep * .55)]
    F.poly(band, c, INK, LW)
    F.poly([(u, -d, lip + bow(u)) for u in us] + [(u, -d, lip + bow(u) - .020) for u in reversed(us)], (164, 176, 206), INK, DT)      # its light edge
    m = float(a['mic'])                                                               # the microphone, bent over towards him
    P = _curve([(m, h - .01), (m + .003, h + .05), (m - .002, h + .10), (m + .010, h + .135)], 8, closed=False)
    F.line([(x, d - .1, z) for x, z in P], INK, 3.)                                   # thin and dark, as in sam-7: never a pale blob on his sleeve
    F.drum(m, d - .1, h - .01, h + .008, .016, .013, (60, 62, 70))
    tip = [(m + .002, h + .128), (m + .008, h + .160), (m + .024, h + .172), (m + .034, h + .160), (m + .024, h + .128)]
    F.poly([(x, d - .1, z) for x, z in _curve(tip, 4)], (70, 72, 82), INK, DT)
    if a['seal']:
        _seal(F, img, 0., -d - .012, lip - .055, float(a['seal']))                    # its top stands a little over the desk's edge, as in sam-6; its foot stays clear of the subtitles
