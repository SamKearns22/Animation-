#!/usr/bin/env python3
"""MAP  Ambulance and hospital (The Patriots 2 built again, chat 2, 24 Dec 2026). Every piece is flat, in the plan's metres at its real size, true from any camera (places_furniture's Fr does the shapes).

  trolley: at X Z, depth D, faces right, back 42, rails far | both | none, blanket 1, colour (the mattress), second (the blanket), leads X Z D, tube X Z D, strap 1
        a hospital trolley; its front is the FOOT end (faces right: feet to the right). `back`: how far the backrest is up (degrees). leads, tube: where the monitor's leads and the oxygen
        tube go, on the plan. Somebody on it: the plan's `NAME rides: the trolley` (he is laid on it by himself, side on or from the foot); it moves with `rolls: the trolley from X D to X D, from TIME by TIME`
  patient monitor: ..., rate 70               a bedside monitor with a moving trace, on a wheeled stand; `monitor on its bracket`: the case alone, clamped to a rail; its front is the screen
  drip stand: at X Z, depth D, line X Z D     a pole on five wheels with a bag, its pump, and the line to whoever has it
  ward curtain: at X Z, depth D, wide, high   a pleated curtain on its ceiling track, wide as drawn (gathered: a small `wide`); faces the way its broad side looks
  gas panel | ward sink | glove boxes | clinical bin (words) | wall rail     what is on a bay's walls
  swing doors: at X Z, depth D, wide 1.7, swing A1 A2 (degrees each leaf now), words      double doors with their glass, kick plates and frame, opening towards the front; `swing` may change with time (doors(t))
  wall sign: at X Z, depth D, words, wide, high, colour      white words on a coloured board
  ambulance: x X0 to X1, z 0 to 1.95, depth D0 to D1, words AMBULANCE     the inside of an ambulance seen through its cut-away side: far wall with a long low window, lockers along the top, a seat, grab rail;
        round the opening its own outside: a yellow top with the word, and green and yellow checks below
Photos: references/patriots-2-new/ (bay-1 to 3, trolley-1, -2, ambulance-in-1, -2, ambulance-side-1, swing-doors-1, -2, patient-monitor-1).
"""
import math
import random

import cv2
import numpy as np

from body import INK
from places_boxroom import rod
from places_furniture import DT, LW, Fr, _words, lt, piece
from places_parts import kind
from setparts import dk, mix

STEEL, GREY, TYRE = (206, 210, 214), (150, 156, 164), (96, 100, 108)
WHITE_ = (244, 245, 242)
YELLOW, GREEN = (250, 214, 40), (28, 122, 74)


def union(F, img, polys, col, lw=LW):
    """Many flat pieces drawn as one shape with one line round the outside."""
    cam, m = F.p.cam, np.zeros((img.size[1], img.size[0]), np.uint8)
    for q in polys:
        q = F.two(q)
        if q:
            cv2.fillPoly(m, [np.round(np.array([cam.P(*c) for c in q]) * 16).astype(np.int32)], 255, cv2.LINE_8, 4)
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8))
    (ox, oy), (ax, _), (_, by) = cam.P(0, 0), cam.P(1, 0), cam.P(0, 1)
    for c in cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0]:
        if cv2.contourArea(c) > 9:
            c = cv2.approxPolyDP(c, .7, True)[:, 0].astype(float)
            F.p.poly([((x - ox) / (ax - ox), (y - oy) / (by - oy)) for x, y in c], col, INK, lw)


def curve(pts, n=20):
    """A soft line through points (Catmull-Rom)."""
    P = np.array(pts, float)
    P = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]])
    out = []
    for a, b, c, d in zip(P, P[1:], P[2:], P[3:]):
        for u in np.linspace(0, 1, n, endpoint=False):
            out.append(tuple(.5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (3 * b - a - 3 * c + d) * u ** 3)))
    return out + [tuple(P[-2])]


def cord(F, pts, col, w=2.2):
    """A thin soft tube or wire with its dark edge."""
    q = curve(pts)
    F.line(q, INK, w + 1.6)
    F.line(q, col, w)


# ================================================================================================ the trolley
TOP = .80                         # m: the top of its mattress
HIP = .06                         # m: where whoever lies on it has the hips, towards the head from the middle


@piece('trolley', (.70, 2.05, 1.12), {'back': 'n', 'rails': 's', 'blanket': 'n', 'leads': 'nums', 'tube': 'nums', 'strap': 'n'}, {'back': 42, 'rails': 'far', 'blanket': 1, 'leads': None, 'tube': None, 'strap': 0})
def trolley(p, img, cam, a, t):
    """A hospital trolley: blue mattress in two parts, the back raised, white frame on two columns, folding rails, four castors with grey tyres."""
    F = Fr(a, p)
    F.shadow(img, cam, .02)
    c, bl = a['colour'] or (48, 92, 176), a['second'] or (236, 238, 236)
    w, L, r = .31, .98, random.Random(int(a.get('seed', 0)) + 5)
    k = math.radians(a['back'])
    piv = HIP + .07
    side_on = abs(F.lens[0]) > w
    near = 1 if F.lens[0] > 0 else -1
    items = []
    wheels = [(q * .26, v) for q in (-1, 1) for v in (-.72, .72)]
    spin = a.get('_spin', 0.)
    for u, v in wheels:
        b = (u - .035, u + .035, v - .1, v + .1, 0, .24)

        def castor(u=u, v=v):
            F.leg((u, v, .30), (u, v + .02, .17), .022, GREY, DT)
            rod(F, (u - .022, v, .1), (u + .022, v, .1), .1, .1, TYRE, None)
            e = u + math.copysign(.0225, F.lens[0] - u)
            if side_on:
                F.poly([(e, v + .066 * math.cos(q), .1 + .066 * math.sin(q)) for q in np.linspace(0, 6.283, 22)], (226, 228, 230), INK, DT)
                for q in range(3):
                    g = spin + q * 2.094
                    F.line([(e, v, .1), (e, v + .05 * math.cos(g), .1 + .05 * math.sin(g))], GREY, 1.2)
        items.append((b, castor))
    base = (-.24, .24, -.80, .80, .24, .34)
    items.append((base, lambda: F.cushion(base, WHITE_, .04, seam=False)))
    for v in (-.42, .42):
        b = (-.09, .09, v - .075, v + .075, .34, .60)
        items.append((b, lambda b=b: F.box(b, lt(GREY, .35), DT)))
        b2 = (-.075, .075, v - .06, v + .06, .60, .655)
        items.append((b2, lambda b2=b2: F.box(b2, (92, 60, 84), DT)))
    deck = (-w - .02, w + .02, -L - .02, L + .02, .655, .705)
    items.append((deck, lambda: F.box(deck, WHITE_)))
    F.parts(items)
    F.box((-w - .005, w + .005, -L - .045, -L - .01, .66, .78), (44, 60, 104), DT)              # the foot end's bumper and handle

    # the mattress: flat under the legs, up behind the back
    th = .095
    flat = (-w, w, -L, piv + .02, TOP - th, TOP)
    e = (math.cos(k), math.sin(k))
    B = lambda s, h: (piv + s * e[0] - h * e[1], TOP + s * e[1] + h * e[0] - (0 if h else 0))                # noqa: E731  s up the backrest, h off its face
    Lb = L - piv + .02

    def prop():
        for q in (-1, 1):
            F.leg((q * .2, piv + .52 * e[0] * Lb, .70), (q * .2, *B(.62 * Lb, -th)), .016, GREY, DT)

    def raised():
        ring = []
        for u in (-w, w):
            ring += [(u, *B(s, h)) for s, h in ((0, 0), (Lb - .03, 0), (Lb, -.03), (Lb, -th + .02), (Lb - .02, -th), (0, -th))]
        F.hull(ring, c)
        if (np.array(F.lens[1:]) - B(0, 0)) @ (-e[1], e[0]) > 0:                              # its face, and the pillow on it
            F.poly([(u, *B(s, 0)) for u, s in ((-w + .015, .01), (w - .015, .01), (w - .015, Lb - .03), (-w + .015, Lb - .03))], lt(c, .1), INK, DT)
        pil = []
        for u, dp in ((-.24, .02), (-.2, .075), (.2, .075), (.24, .02)):
            pil += [(u, *B(s, h)) for s, h in ((Lb - .40, dp * .4), (Lb - .35, dp), (Lb - .08, dp), (Lb - .03, dp * .4), (Lb - .03, 0), (Lb - .40, 0))]
        F.hull(pil, WHITE_)
    far_first = [lambda: F.cushion(flat, c, .03, seam=False)]
    if F.lens[1] > piv:
        far_first = far_first + [raised, prop]
    else:
        far_first = [prop, raised] + far_first
    for go in far_first:
        go()

    def rail(q):
        x = q * (w + .035)
        v0, v1, z1 = -.42, .40, TOP + .27
        for v in np.linspace(v0 + .04, v1 - .04, 4):
            F.leg((x, v - .03, .69), (x, v, z1), .010, STEEL, DT)
        rod(F, (x, v0, z1), (x, v1, z1), .021, .021, (44, 60, 104), None)

    def low_rail(q):                                                                           # folded down: it hangs along the deck
        x = q * (w + .04)
        for v in np.linspace(-.38, .36, 4):
            F.leg((x, v, .68), (x, v - .12, .50), .010, STEEL, DT)
        rod(F, (x, -.54, .49), (x, .28, .49), .021, .021, (44, 60, 104), None)
    if a['rails'] != 'none':
        rail(-near)
    if a.get('carry'):
        a['carry'](img)
    if a['blanket']:
        _blanket(F, img, bl, w, L, r)
    if a['strap']:
        F.poly([(-w * .7, -.30, TOP + .21), (w * .7, -.30, TOP + .21), (w * .7, -.36, TOP + .21), (-w * .7, -.36, TOP + .21)], (40, 42, 50), INK, DT)
    if a['rails'] == 'both' or (a['rails'] == 'far' and not side_on):
        rail(near)
    elif a['rails'] == 'far':
        low_rail(near)
    chest = lambda u, s, h=.20: (u, *B(s, h))                                                 # noqa: E731
    if a['leads']:
        X, Z, D = a['leads']
        g = _to(F, X, Z, D)
        for (u, s), col in zip(((near * .10, .40), (near * .14, .30), (near * .08, .20)), ((206, 60, 52), (240, 196, 60), (70, 150, 92))):
            o = chest(u, s, .215)
            cord(F, [o, (near * (w + .02), o[1] - .05, TOP + .12), (near * (w + .05), o[1] + .1 if g[1] > o[1] else o[1] - .1, TOP - .02 - .1 * s), tuple((np.array(g) + (near * (w + .05), o[1], TOP)) / 2 - (0, 0, .16)), g], col, 1.8)
            F.oval(lambda i, j, o=o: (o[0] + near * .01, o[1] + i, o[2] + j), 0, 0, .019, fill=(244, 244, 240))
    if a['tube']:
        X, Z, D = a['tube']
        g = _to(F, X, Z, D)
        o = chest(near * .10, .462, .102)                                                       # where the mask's own tube comes down to (blocks_uniforms, oxygen): one tube from the mask to the wall
        cord(F, [o, (near * (w - .04), o[1] + .05, o[2] - .045), tuple((np.array(g) + o) / 2 - (0, 0, .14)), g], (196, 226, 214), 2.6)
        F.oval(lambda i, j: (o[0] + near * .01, o[1] + i, o[2] + j), 0, 0, .014, fill=(120, 170, 200))      # the joint


def lay_on(img, cam, pc, who, draw):
    """Whoever rides it, between the mattress and the blanket. Only what is above the mattress shows (from the foot his legs are under the blanket)."""
    X, Y = cam.P(who['X'], who['Y'])
    keep = img.copy()
    draw(img)
    y = int(Y - (.05 if who['view'] == 'front' else -.02) * cam.S(1.) / who['m'])            # he lies on it, never down through it
    if y < img.height:
        img.paste(keep.crop((0, max(0, y), img.width, img.height)), (0, max(0, y)))


def _to(F, X, Z, D):
    """A place on the plan in the piece's own frame."""
    dx, dd = X - F.x, D - F.y
    return dx * F.rt[0] + dd * F.rt[1], dx * F.fw[0] + dd * F.fw[1], Z - F.z


def _blanket(F, img, c, w, L, r):
    """A cellular blanket from the waist to past the feet: thighs, knees and feet lift it, its sides hang uneven, a sheet is turned back at the top."""
    top = curve([(HIP + .05, .25), (-.25, .275), (-.55, .26), (-.72, .27), (-.86, .37), (-.97, .34), (-1.04, .03)], 5)
    n = len(top)
    drop = {q: [.17 + .025 * math.sin(i * .9 + q) + r.uniform(-.008, .008) if i < n - 6 else .155 for i in range(n)] for q in (-1, 1)}

    def ring(i):
        v, h = top[i]
        return [(-w - .035, v, TOP - drop[-1][i]), (-w - .03, v, TOP - .01), (-w * .72, v, TOP + h * .86), (-w * .3, v, TOP + h), (w * .3, v, TOP + h), (w * .72, v, TOP + h * .86), (w + .03, v, TOP - .01), (w + .035, v, TOP - drop[1][i])]
    R = [ring(i) for i in range(n)]
    quads = [[R[i][j], R[i][j + 1], R[i + 1][j + 1], R[i + 1][j]] for i in range(n - 1) for j in range(7)]
    quads.append([(-w - .03, -1.0, TOP - .15), (w + .03, -1.0, TOP - .15), (w + .02, -1.0, TOP + .02), (-w - .02, -1.0, TOP + .02)])
    union(F, img, quads, c)
    m = 5
    union(F, img, [[R[i][j], R[i][j + 1], R[i + 1][j + 1], R[i + 1][j]] for i in range(m) for j in range(7)], (252, 252, 250), DT)      # the sheet turned back over it
    q = 1 if F.lens[0] > 0 else -1
    for i0, i1, j0, j1 in ((n // 3, n // 3 + 4, .75, .15), (n // 2 + 1, n // 2 + 5, .9, .3), (n - 9, n - 6, .8, .1)):       # its creases, on the side we see
        F.line([(q * (w + .036), top[i0][0], TOP - .01 - drop[q][i0] * (1 - j0)), (q * (w + .036), top[min(n - 1, i1)][0], TOP - drop[q][i1 % n] * (1 - j1))], dk(c, .7), DT)


# ================================================================================================ round the bed
def _trace(s):
    """A heart's trace at s (beats): the height of the line, -1 to 1."""
    s = s % 1.
    bump = lambda m, w, h: h * math.exp(-((s - m) / w) ** 2)                                   # noqa: E731
    return bump(.18, .03, .14) + bump(.285, .010, -.16) + bump(.31, .012, 1.) + bump(.34, .012, -.30) + bump(.52, .05, .24)


@piece('patient monitor', (.34, .2, 1.45), {'rate': 'n'}, {'rate': 72})
def patient_monitor(p, img, cam, a, t):
    """A bedside monitor: a dark screen with three moving lines and their numbers, a grey case with a handle, on a stand with five wheels."""
    _monitor(Fr(a, p), img, cam, dict(a, stand=1), t)


@piece('monitor on its bracket', (.34, .2, .30), {'rate': 'n'}, {'rate': 72})
def monitor_box(p, img, cam, a, t):
    """The same monitor without its stand, on a short arm down to whatever it is clamped to."""
    F = Fr(a, p)
    F.leg((0, .03, -.16), (0, .03, .06), .016, STEEL, DT)
    _monitor(F, img, cam, dict(a, stand=0), t)


def _monitor(F, img, cam, a, t):
    c = a['colour'] or (224, 226, 226)
    w, h, z0 = .17, .25, F.h - .28
    if a['stand']:
        F.shadow(img, cam, -.02, round_=True)
        for i in range(5):
            g = math.radians(72 * i + 15)
            F.leg((0, 0, .10), (.24 * math.sin(g), .24 * math.cos(g), .07), .015, GREY, DT)
            F.oval(lambda x, y, g=g: (.24 * math.sin(g) + x, .24 * math.cos(g), .035 + y), 0, 0, .035, fill=TYRE)
        F.leg((0, .02, .10), (0, .02, z0), .017, STEEL, DT)
        F.box((-.13, .13, -.10, .10, .62, .635), STEEL, DT)                                     # a small basket of leads
        F.box((-.12, .12, -.09, .09, .635, .73), lt(GREY, .3), DT)
    b = (-w, w, -.06, .08, z0, z0 + h)
    F.cushion(b, c, .02, seam=False)
    if F.seen(b, 'front'):
        at = lambda s, q: (-w + s, -.0605, z0 + q)                                               # noqa: E731
        F.rect(at, .02, .32, .055, h - .02, (22, 28, 34))
        beat = t * a['rate'] / 60.
        for y, col, amp, kind_ in ((.185, (96, 224, 120), .040, 0), (.125, (90, 196, 232), .016, 1), (.082, (240, 214, 92), .012, 2)):
            head = (t * .32) % 1.                                                               # the pen runs across and starts again, a gap ahead of it
            pts = []
            for u in np.linspace(0, 1, 90):
                age = (head - u) % 1.
                if age > .93:
                    if len(pts) > 1:
                        F.line(pts, col, 1.9)
                    pts = []
                    continue
                s = beat - age / .32 * a['rate'] / 60.
                v = _trace(s) if kind_ == 0 else math.sin(2 * math.pi * s) * .8 + .25 * math.sin(4 * math.pi * s + 1) if kind_ == 1 else math.sin(2 * math.pi * s * .25)
                pts.append(at(.03 + u * .19, y + amp * v * (1. if kind_ else .9)))
            if len(pts) > 1:
                F.line(pts, col, 1.9)
        for y, word, col in ((.168, f'{int(a["rate"])}', (96, 224, 120)), (.112, '96', (90, 196, 232)), (.068, '18', (240, 214, 92))):
            _words(F, img, word, [at(.24, y), at(.305, y), at(.305, y + .042), at(.24, y + .042)], col)
        for i in range(6):
            F.rect(at, .03 + i * .032, .052 + i * .032, .018, .036, (170, 176, 182), .8)
        F.oval(at, .29, .027, .015, fill=(196, 200, 204))
    F.line([(-.07, 0, z0 + h), (-.06, 0, z0 + h + .03), (.06, 0, z0 + h + .03), (.07, 0, z0 + h)], INK, 4.6)
    F.line([(-.07, 0, z0 + h), (-.06, 0, z0 + h + .03), (.06, 0, z0 + h + .03), (.07, 0, z0 + h)], GREY, 2.8)


@piece('drip stand', (.5, .5, 1.95), {'line': 'nums'}, {'line': None})
def drip_stand(p, img, cam, a, t):
    """A drip stand: five wheels, a pole, two hooks, a clear bag hung on one, its line down into the pump and out of it to `line X Z D` (behind whoever has it), or looped back to the pole. No end is ever loose."""
    F = Fr(a, p)
    F.shadow(img, cam, -.05, round_=True)
    for i in range(5):
        g = math.radians(72 * i + 30)
        F.leg((0, 0, .09), (.23 * math.sin(g), .23 * math.cos(g), .06), .012, STEEL, DT)
        F.oval(lambda x, y, g=g: (.23 * math.sin(g) + x, .23 * math.cos(g), .03 + y), 0, 0, .03, fill=TYRE)
    F.leg((0, 0, .08), (0, 0, F.h - .03), .012, STEEL, DT)
    F.line(curve([(-.13, 0, F.h - .05), (-.13, 0, F.h - .01), (0, 0, F.h - .03), (.13, 0, F.h - .01), (.13, 0, F.h - .05)], 6), INK, 4.)
    F.line(curve([(-.13, 0, F.h - .05), (-.13, 0, F.h - .01), (0, 0, F.h - .03), (.13, 0, F.h - .01), (.13, 0, F.h - .05)], 6), STEEL, 2.4)
    z = F.h - .07
    F.hull([(u, v, q) for u, q in ((.075, z), (.185, z), (.195, z - .24), (.15, z - .28), (.11, z - .28), (.065, z - .24)) for v in (-.012, .012)], (222, 236, 240))
    F.poly([(u, -.013, q) for u, q in ((.068, z - .10), (.192, z - .10), (.193, z - .235), (.15, z - .272), (.11, z - .272), (.067, z - .235))], (190, 216, 228), INK, .8)
    F.line([(.112, -.013, z), (.13, -.013, z + .034), (.148, -.013, z)], INK, 3.4)                       # the bag's own loop, over the hook
    F.line([(.112, -.013, z), (.13, -.013, z + .034), (.148, -.013, z)], (222, 236, 240), 1.8)
    out = (.035, -.02, 1.03)                                                                # where the line leaves the pump
    if a['line']:
        g = _to(F, *a['line'])
        cord(F, [out, (.06, -.02, .92), tuple((np.array(g) + out) / 2 - (0, 0, .16)), g], (222, 236, 240), 1.8)
    else:
        cord(F, [out, (.07, -.02, .90), (.05, -.02, .78), (0, -.014, .86)], (222, 236, 240), 1.8)
    cord(F, [(.13, 0, z - .28), (.13, 0, z - .40), (.07, -.02, 1.33), (.035, -.02, 1.19)], (222, 236, 240), 1.8)
    F.box((-.03, .06, -.05, .03, 1.02, 1.2), (222, 224, 224), DT)
    F.rect(lambda s, q: (-.03 + s, -.0505, 1.02 + q), .015, .075, .10, .155, (62, 92, 88))


@piece('ward curtain', (1.6, .16, 2.05), {'folds': 'n'}, {'folds': 0})
def ward_curtain(p, img, cam, a, t):
    """A bay's curtain on its track: soft pleats, its foot clear of the floor, a mesh band along the top."""
    F = Fr(a, p)
    c = a['colour'] or (62, 104, 184)
    w, h = F.w / 2, F.h
    n = int(a['folds']) or max(4, int(round(F.w / .13)))
    r = random.Random(int(a.get('seed', 0)) + 21)
    m, d = n * 6, F.d / 2
    wave = [d * math.sin(2 * math.pi * i / 6) for i in range(m + 1)]
    u = [-w + 2 * w * i / m + (r.uniform(-.006, .006) if i % 6 else 0) for i in range(m + 1)]
    lo = [.012 * math.sin(i * .55) for i in range(m + 1)]
    top = h - .30
    order = range(m)
    for z0, z1, col in ((0, top, c), (top, h, mix(c, WHITE_, .55))):
        for i in sorted(order, key=lambda i: -F.near((u[i] + u[i + 1]) / 2, (wave[i] + wave[i + 1]) / 2, z0)):
            F.poly([(u[i], wave[i], z0 + (lo[i] if not z0 else 0)), (u[i + 1], wave[i + 1], z0 + (lo[i + 1] if not z0 else 0)), (u[i + 1], wave[i + 1], z1), (u[i], wave[i], z1)], dk(col, .88) if (wave[i + 1] - wave[i]) > 0 else col, None)
    for i in range(1, m):
        if i % 6 in (1, 4):
            F.line([(u[i], wave[i], lo[i]), (u[i], wave[i], h)], dk(c, .62), DT)
    for i0, i1 in zip(range(m), range(1, m + 1)):
        for z in ((lo[i0], lo[i1]), (top, top), (h, h)):
            F.line([(u[i0], wave[i0], z[0]), (u[i1], wave[i1], z[1])], INK, LW)
    for i in (0, m):
        F.line([(u[i], wave[i], lo[i]), (u[i], wave[i], h)], INK, LW)
    F.box((-w - .04, w + .04, -.018, .018, h + .03, h + .06), STEEL, DT)
    for i in range(0, m + 1, 6):
        F.line([(u[i], 0, h), (u[i], 0, h + .035)], GREY, 1.4)


@piece('gas panel', (.62, .05, .52), wall=True)
def gas_panel(p, img, cam, a, t):
    """The panel behind a bed: three gas outlets, six sockets, a call button, a mask on its hook."""
    F = Fr(a, p)
    b = (-F.w / 2, F.w / 2, -.05, 0, 0, F.h)
    F.box(b, (196, 202, 206))
    if not F.seen(b, 'front'):
        return
    at = F.on(b, 'front')
    for i, col in enumerate(((244, 244, 240), (250, 214, 60), (86, 160, 200))):
        F.rect(at, .05 + i * .13, .15 + i * .13, .32, .46, (232, 235, 236))
        F.oval(at, .10 + i * .13, .385, .030, fill=col)
        F.oval(at, .10 + i * .13, .385, .011, fill=(60, 64, 72), lw=.8)
    for i in range(3):
        for j in range(2):
            F.rect(at, .05 + i * .13, .15 + i * .13, .05 + j * .125, .15 + j * .125, (246, 246, 242))
            for x, y, dx, dy in ((.045, .066, .010, .018), (.028, .030, .014, .010), (.058, .030, .014, .010)):
                F.rect(at, .05 + i * .13 + x, .05 + i * .13 + x + dx, .05 + j * .125 + y, .05 + j * .125 + y + dy, (70, 72, 80), line=None)
    F.rect(at, .47, .57, .05, .46, (232, 235, 236))
    F.oval(at, .52, .36, .028, fill=(214, 84, 60))
    F.oval(at, .52, .20, .024, fill=(70, 150, 96))


@piece('ward sink', (.5, .42, 1.62), wall=True)
def ward_sink(p, img, cam, a, t):
    """A hand basin on a grey back panel, its long-levered tap, a soap and a gel dispenser above."""
    F = Fr(a, p)
    w = F.w / 2
    F.box((-w - .06, w + .06, -.02, 0, .55, F.h), (176, 182, 190))
    F.hull([(q * w, v, z) for q in (-1, 1) for v, z in ((-.42, .88), (-.42, .82), (-.02, .88), (-.02, .74))] + [(q * w * .6, v, .70) for q in (-1, 1) for v in (-.3, -.02)], WHITE_)
    if F.lens[2] > .88:
        F.poly([(w * .84 * math.cos(g), -.23 + .15 * math.sin(g), .88) for g in np.linspace(0, 6.283, 28)], (216, 222, 226), INK, DT)
    F.leg((0, -.03, .98), (0, -.18, 1.0), .014, STEEL, DT)
    F.leg((0, -.18, 1.0), (0, -.18, .95), .012, STEEL, DT)
    for q in (-1, 1):
        F.leg((q * .09, -.03, .98), (q * .12, -.14, 1.03), .010, STEEL, DT)
    for u, col in ((-.13, (236, 238, 238)), (.13, (222, 236, 240))):
        b = (u - .06, u + .06, -.12, -.02, 1.22, 1.46)
        F.cushion(b, col, .03, seam=False)
        F.rect(F.on(b, 'front'), .03, .09, .05, .10, (120, 150, 190))


@piece('glove boxes', (.28, .12, .42), wall=True)
def glove_boxes(p, img, cam, a, t):
    """Three boxes of gloves in a wall rack, a glove half out of each."""
    F = Fr(a, p)
    for i, col in enumerate(((94, 150, 206), (120, 176, 122), (180, 140, 196))):
        z = .01 + i * .137
        b = (-F.w / 2, F.w / 2, -.12, 0, z, z + .125)
        F.box(b, mix(col, WHITE_, .55), DT)
        if F.seen(b, 'front'):
            at = F.on(b, 'front')
            F.rect(at, 0, .28, 0, .03, col, .8)
            F.oval(at, .14, .072, .07, .026, (74, 80, 92), .9)
            F.poly([(-.03, -.121, z + .07), (-.035, -.125, z + .045), (.0, -.125, z + .036), (.035, -.125, z + .05), (.03, -.121, z + .076)], mix(col, WHITE_, .25), INK, .8)


@piece('clinical bin', (.38, .38, .72), {'words': 's'}, {'words': ''})
def clinical_bin(p, img, cam, a, t):
    """A pedal bin: a white body, a coloured lid."""
    F = Fr(a, p)
    F.shadow(img, cam)
    w, d = F.w / 2, F.d / 2
    F.box((-w + .02, w - .02, -d + .02, d - .02, .03, F.h - .07), (236, 238, 236))
    F.cushion((-w, w, -d, d, F.h - .09, F.h), a['colour'] or (244, 200, 48), .03, seam=False)
    F.box((-.07, .07, -d - .05, -d + .02, .03, .05), TYRE, DT)
    b = (-w + .02, w - .02, -d + .02, d - .02, .03, F.h - .07)
    if F.seen(b, 'front'):
        F.rect(F.on(b, 'front'), .08, 2 * w - .12, .30, .46, a['colour'] or (244, 200, 48))


@piece('wall rail', (3., .05, .16), wall=True)
def wall_rail(p, img, cam, a, t):
    """A rail along a corridor or behind the beds (a thin one: a painted line)."""
    F = Fr(a, p)
    F.box((-F.w / 2, F.w / 2, -F.d, 0, 0, F.h), a['colour'] or (206, 150, 92))


# ================================================================================================ doors and signs
@piece('swing doors', (1.8, .12, 2.12), {'swing': 'nums', 'words': 's', 'beyond': 'c'}, {'swing': (0, 0), 'words': '', 'beyond': (214, 224, 226)}, wall=True)
def swing_doors(p, img, cam, a, t):
    """Hospital double doors: a frame, two leaves with a tall glass, a push plate and a steel kick plate, swung `swing` degrees each towards us; behind them the bright bay outside."""
    F = Fr(a, p)
    w, h = F.w / 2, F.h
    c, fr = a['colour'] or (206, 164, 112), a['second'] or (164, 122, 78)
    import places_shop
    wide = max([0] + [abs(q) for q in a['swing']]) > 45                                          # open: what is seen in the doorway is a gap, not a wall, to the clipping check (world.py)
    places_shop.HOLE[0] += wide
    try:
        F.poly([(-w, 0, 0), (w, 0, 0), (w, 0, h), (-w, 0, h)], a['beyond'], INK, LW)
        F.poly([(-w, 0, 0), (w, 0, 0), (w, 0, .5), (-w, 0, .42)], dk(a['beyond'], .8), None)
        for u0, u1, z0, z1, col in ((-.62, -.2, .42, 1.55, (244, 212, 60)), (.12, .9, .46, 1.2, (176, 196, 206)), (-w, -.62, .44, 1.9, (190, 206, 196))):       # what stands outside: a yellow ambulance's side, a wall
            F.poly([(max(-w, u0), 0, z0), (min(w, u1), 0, z0), (min(w, u1), 0, z1), (max(-w, u0), 0, z1)], col, dk(col, .7), DT)
    finally:
        places_shop.HOLE[0] -= wide
    if a.get('through'):                                                                      # whoever is on the far side, and only where the doorway is
        from PIL import Image, ImageDraw
        old, m = img.copy(), Image.new('L', img.size, 255)
        for go in a['through']:
            go(img)
        ImageDraw.Draw(m).polygon([F.p.cam.P(*q) for q in F.two([(-w, 0, 0), (w, 0, 0), (w, 0, h), (-w, 0, h)])], fill=0)
        img.paste(old, (0, 0), m)
    s1, s2 = (list(a['swing']) + [0, 0])[:2]
    for q, g in ((-1, s1), (1, s2)):
        k = math.radians(min(100, max(-20, g)))
        e = (-q * math.cos(k), -math.sin(k))                                                 # along the leaf, from its hinge
        o = np.array((q * w, -.02))
        n = (e[1], -e[0])
        W = w - .008
        P = lambda s, z, off=0.: (o[0] + e[0] * s + n[0] * off, o[1] + e[1] * s + n[1] * off, z)       # noqa: E731
        T = .045
        faces = [(P(0, 0)[:2], [P(0, .01), P(W, .01), P(W, h - .01), P(0, h - .01)], 0.), (None, [P(0, .01, T), P(W, .01, T), P(W, h - .01, T), P(0, h - .01, T)], T)]
        toward = (np.array(F.lens[:2]) - o) @ n
        off = T if toward > 0 else 0.
        F.hull([P(s, z, f) for s in (0, W) for z in (.01, h - .01) for f in (0, T)], dk(c, .82))
        lay = lambda s0, s1_, z0, z1, col, lw=DT: F.poly([P(s0, z0, off), P(s1_, z0, off), P(s1_, z1, off), P(s0, z1, off)], col, INK, lw)       # noqa: E731
        lay(0, W, .01, h - .01, c, LW)
        lay(.03, W - .03, .03, .30, (190, 196, 202))
        lay(W - .30, W - .12, 1.0, 1.78, a['beyond'] if abs(g) < 60 else (222, 230, 230))
        lay(W - .09, W - .045, .92, 1.32, (190, 196, 202))
    for u0, u1, z0, z1 in ((-w - .09, -w, 0, h + .09), (w, w + .09, 0, h + .09), (-w - .09, w + .09, h, h + .09)):
        F.box((u0, u1, -.05, 0, z0, z1), fr)


@piece('wall sign', (1.2, .03, .34), {'words': 's', 'ink': 'c'}, {'words': 'A&E', 'ink': (255, 255, 255)}, wall=True)
def wall_sign(p, img, cam, a, t):
    """A plain hospital sign: words on a coloured board."""
    F = Fr(a, p)
    b = (-F.w / 2, F.w / 2, -F.d, 0, 0, F.h)
    F.box(b, a['colour'] or (188, 40, 44))
    if F.seen(b, 'front') and a['words']:
        m, q = F.h * .16, F.w * .06
        _words(F, img, a['words'], [(-F.w / 2 + q, -F.d, m), (F.w / 2 - q, -F.d, m), (F.w / 2 - q, -F.d, F.h - m), (-F.w / 2 + q, -F.d, F.h - m)], a['ink'])


# ================================================================================================ the ambulance
@kind('ambulance', params={'words': 's', 'wall': 'c', 'floor': 'c', 'rock': 'n'}, defaults={'words': 'AMBULANCE', 'wall': (232, 236, 232), 'floor': (128, 138, 142), 'rock': 1.}, plan=True, band=True)
def ambulance(p, img, cam, a, t):
    """The saloon of an ambulance with its near side cut away (x: back doors to the bulkhead; depth: near side to far wall)."""
    pc = a['piece']
    F = Fr.__new__(Fr)                                                                         # a frame at the plan's own axes for Fr's shapes: u = x, v = depth, z up
    F.p, F.a, F.pc = p, a, pc
    F.x = F.y = F.z = 0.
    F.fw, F.rt = (0., 1.), (1., 0.)
    F.rnd = random.Random(3)
    F.lens = tuple(pc.cam_at)
    x0, x1, z0, z1, d0, d1 = pc.x0, pc.x1, pc.z0, pc.z1, pc.d0, pc.d1
    W, fl = a['wall'], a['floor']
    lay = lambda q, col, lw=LW: F.poly(q, col, INK, lw)                                         # noqa: E731
    lay([(x0, d0, z0), (x1, d0, z0), (x1, d1, z0), (x0, d1, z0)], fl)
    for i in range(1, 9):
        u = x0 + (x1 - x0) * i / 9
        F.line([(u, d0, z0), (u, d1, z0)], dk(fl, .86), .9)
    lay([(x0, d0, z1), (x1, d0, z1), (x1, d1, z1), (x0, d1, z1)], (244, 245, 240))
    lay([(x0, d1, z0), (x1, d1, z0), (x1, d1, z1), (x0, d1, z1)], W)                           # the far wall
    lay([(x0, d0, z0), (x0, d1, z0), (x0, d1, z1), (x0, d0, z1)], dk(W, .93))                  # the back doors' end, the bulkhead
    lay([(x1, d0, z0), (x1, d1, z0), (x1, d1, z1), (x1, d0, z1)], dk(W, .93))
    for u in (x0 + (x1 - x0) * .36, x0 + (x1 - x0) * .64):
        lay([(u - .16, (d0 + d1) / 2 - .12, z1 - .001), (u + .16, (d0 + d1) / 2 - .12, z1 - .001), (u + .16, (d0 + d1) / 2 + .12, z1 - .001), (u - .16, (d0 + d1) / 2 + .12, z1 - .001)], (255, 254, 236), DT)
    # the back doors (x0): two leaves with their windows, seen edge-on down the end wall
    m = (d0 + d1) / 2
    for e0, e1 in ((d0 + .05, m), (m, d1 - .05)):
        F.poly([(x0 + .002, e0, z0 + .05), (x0 + .002, e1, z0 + .05), (x0 + .002, e1, z1 - .1), (x0 + .002, e0, z1 - .1)], dk(W, .97), INK, DT)
        F.poly([(x0 + .003, e0 + .12, 1.0), (x0 + .003, e1 - .12, 1.0), (x0 + .003, e1 - .12, 1.5), (x0 + .003, e0 + .12, 1.5)], (150, 176, 186), INK, DT)
    wall = lambda s, z: (s, d1 - .001, z)                                                       # noqa: E731
    F.rect(wall, x0, x1, z0, .34, dk(W, .84))                                                  # kick band
    F.rect(wall, x0, x1, .34, .375, (104, 176, 142), .9)
    # lockers along the top, their catches; a dark net shelf; the long low window under them
    lk = (x0 + .42, x1 - .05, d1 - .34, d1, 1.52, z1 - .04)
    F.box(lk, (246, 247, 244))
    n = max(3, int(round((lk[1] - lk[0]) / .52)))
    for i in range(n):
        s0, s1 = lk[0] + (lk[1] - lk[0]) * i / n, lk[0] + (lk[1] - lk[0]) * (i + 1) / n
        F.rect(lambda s, z: (s, lk[2] - .001, z), s0 + .02, s1 - .02, lk[4] + .03, lk[5] - .03, (206, 220, 222) if i % 2 else (246, 247, 244))
        F.rect(lambda s, z: (s, lk[2] - .002, z), s1 - .09, s1 - .05, lk[4] + .12, lk[4] + .17, (88, 94, 104), .8)
        if i % 2:                                                                              # rolled dressings behind the clear door
            for j in range(4):
                F.oval(lambda s, z: (s, lk[2] - .002, z), s0 + .08 + j * (s1 - s0 - .22) / 3, lk[4] + .075, .034, fill=((222, 120, 84), (240, 240, 232), (110, 160, 196), (240, 240, 232))[j], lw=.9)
    wx = (x0 + (x1 - x0) * .30, x0 + (x1 - x0) * .62)
    F.rect(wall, wx[0] - .03, wx[1] + .03, 1.05, 1.43, (58, 62, 70))
    F.rect(wall, wx[0], wx[1], 1.08, 1.40, (164, 190, 200))
    go = (t * 2.6) % 1.7 * a['rock']                                                           # the street going by outside, frosted: a few pale bars
    for i in range(-1, 4):
        s0 = wx[0] + i * .85 + go * .5
        for s, e, col in ((s0, s0 + .34, (188, 208, 214)), (s0 + .48, s0 + .56, (138, 166, 178))):
            s, e = max(s, wx[0]), min(e, wx[1])
            if e - s > .01:
                F.rect(wall, s, e, 1.08, 1.40, col, line=None)
    F.rect(wall, wx[0], wx[1], 1.08, 1.40, None)
    F.line([wall(wx[0], 1.18), wall(wx[1], 1.18)], (120, 146, 158), DT)
    # what hangs on the far wall: a green bag, an oxygen gauge and outlet, a red extinguisher, a sharps box
    ox = x0 + (x1 - x0) * .20
    F.rect(wall, ox - .15, ox + .12, .98, 1.36, (236, 238, 236))
    F.oval(wall, ox - .06, 1.24, .055, fill=(250, 250, 246))
    F.line([wall(ox - .06, 1.24), wall(ox - .03, 1.275)], (190, 50, 44), 1.8)
    F.oval(wall, ox + .055, 1.24, .032, fill=(66, 70, 78))
    F.oval(wall, ox - .06, 1.08, .03, fill=(244, 244, 240))
    F.oval(wall, ox + .055, 1.08, .03, fill=(250, 214, 60))
    gx = x0 + (x1 - x0) * .74
    F.hull([(gx + s, v, z) for s, z in ((-.17, .98), (.17, .98), (.17, 1.22), (.13, 1.30), (-.13, 1.30), (-.17, 1.22)) for v in (d1 - .16, d1 - .02)], (34, 112, 78))
    F.poly([(gx - .17, d1 - .161, 1.09), (gx + .17, d1 - .161, 1.09), (gx + .17, d1 - .161, 1.12), (gx - .17, d1 - .161, 1.12)], (226, 232, 226), INK, .8)
    F.line(curve([(gx - .06, d1 - .1, 1.30), (gx - .05, d1 - .1, 1.38), (gx + .05, d1 - .1, 1.38), (gx + .06, d1 - .1, 1.30)], 6), INK, 3.6)
    sx = x0 + (x1 - x0) * .88
    F.box((sx - .09, sx + .09, d1 - .14, d1, .98, 1.18), (250, 214, 60), DT)
    F.box((sx - .095, sx + .095, d1 - .145, d1, 1.18, 1.22), (196, 60, 48), DT)
    F.leg((x0 + .3, d1 - .5, z1 - .06), (x1 - .3, d1 - .5, z1 - .06), .015, (250, 206, 50), DT)       # the yellow grab rail along the roof


@kind('ambulance side', params={'words': 's'}, defaults={'words': 'AMBULANCE'}, plan=True, band=True)
def ambulance_side(p, img, cam, a, t):
    """The ambulance's own outside round the cut-away (x: the opening's two ends, z: its foot and head, depth: the near side): yellow above with the word, green and yellow checks below."""
    pc = a['piece']
    F = Fr.__new__(Fr)
    F.p, F.a, F.pc = p, a, pc
    F.x = F.y = F.z = 0.
    F.fw, F.rt = (0., 1.), (1., 0.)
    F.lens = tuple(pc.cam_at)
    x0, x1, z0, z1, d = pc.x0, pc.x1, pc.z0, pc.z1, pc.d0
    at = lambda s, z: (s, d, z)                                                                # noqa: E731
    top, low, end = 1.5, .62, 2.6
    F.rect(at, x0 - end, x0, z0 - low, z1 + top, YELLOW)
    F.rect(at, x1, x1 + end, z0 - low, z1 + top, YELLOW)
    F.rect(at, x0 - .001, x1 + .001, z1, z1 + top, YELLOW, line=None)
    F.rect(at, x0 - .001, x1 + .001, z0 - low, z0, YELLOW, line=None)
    e = .31
    n = int((x1 - x0 + 2 * end) / e)
    for j in range(2):                                                                         # two rows of checks
        z = z0 - .055 - (j + 1) * (low - .08) / 2
        for i in range(n):
            s = x0 - end + i * e
            F.rect(at, s, s + e, z, z + (low - .08) / 2, GREEN if (i + j) % 2 else YELLOW, 1.)
    F.rect(at, x0 - end, x1 + end, z1 + top, z1 + top + .05, (232, 234, 230))
    for q in ([at(x0, z0), at(x1, z0), at(x1, z1), at(x0, z1), at(x0, z0)],):                  # the cut edge: a double line, a rubber seal
        F.line(q, INK, 7.)
        F.line(q, (222, 226, 224), 4.4)
    m, h = (x0 + x1) / 2 - .08, .22
    _words(F, img, a['words'], [at(m - .66, z1 + .11), at(m + .66, z1 + .11), at(m + .66, z1 + .11 + h), at(m - .66, z1 + .11 + h)], (22, 96, 58))
