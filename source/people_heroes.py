#!/usr/bin/env python3
"""MAP  people_heroes: superhero costumes for the people kit (Dumbsday costumes chat 1, 18 Dec; Sam: "stop the board
and do the costumes now"). Each costume is a people-file extra (`extras: thor`, `extras: cyclops` ...), drawn in the
front torso's own units (neck foot y 0, torso hem `bottom`, feet about 928) and wrapped round the turned body by the
kit (views.WrapPen: one outfit in every view), people_work's way. The base cloth is the outfit line (`outfit: jumper
C, trousers C, sleeves C, shoes C`); a piece adds only what lies on it. Arm pieces (`extras: rings`, `bracers`,
`stripes`) are drawn over the sleeve and under the hand (views_b.sleeved_arm, people.ARM). What each is drawn from
(the film's own pictures, references/dumbsday: 01-sam-heroes-together, the team posters 3/4/5/8/11/12, the concept
art character-*-05-wdwnt, Thunderbolts* stills for Yelena):

  tee_belt ....... Steve: the black T-shirt tucked into brown trousers, a dark leather belt with a silver buckle (01)
  thor ........... Thor: a sleeveless dark armour shell: a raised centre ridge, three pairs of silver discs down the
                   chest (01, poster 4), dark shoulder guards over bare arms, a dark belt; the red cape is the cloth
                   tool's (thor_cape: hangs and swings by weight); `bracers` dark leather forearm guards
  cyclops ........ Cyclops: the navy suit with the yellow harness: two straps from the shoulders crossing at a round
                   silver buckle on the breastbone and running on to the hips (an X), a yellow belt with an X buckle
                   (01, poster 5); `stripes` a yellow band round each upper arm
  reed ........... Reed: the white jacket zipped up, its big pointed light-blue collar lying out over the shoulders, a
                   blue roll-neck under it, light-blue stripes down the sides (01, concept art, doo17); teal trousers,
                   white boots are the outfit line
  cap ............ Sam Wilson: the navy Captain America suit: a white star on the chest, red panels from the
                   shoulders, red and white stripes down the belly to a brown belt (01, poster 5)
  gambit ......... Gambit: the long brown coat worn open over a dark maroon top: a high collar standing round the
                   neck, wide lapels, the tails to the calves split at the front (01, poster 3, concept art)
  shangchi ....... Shang-Chi: the dark red jacket: a black centre panel with a grey diamond lattice, a black mandarin
                   collar, black side panels (01, poster 11, concept art); `rings` the gold rings stacked on each
                   forearm (01: five a wrist)
  mystique ....... Mystique: the long pale cream dress to the ankles, a blue V yoke from the shoulders to a point on
                   the chest, a dark belt with a pouch (01, poster 8)
  tactical ....... Yelena: the dark olive tactical suit: a darker chest rig with two pouches and shoulder straps, a
                   centre zip, a belt with pouches (Thunderbolts* stills 02-06)

    python3 source/people_heroes.py test       every piece drawn front and turned once (no faults raised)
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import people_parts as PP      # noqa: E402
import people_work as PW       # noqa: E402
from ink import INK, curve, open_curve  # noqa: E402

B, V = PP.B, PP.V
dk = lambda c, k=0.72: tuple(max(0, min(255, int(v * k))) for v in c)   # noqa: E731
lt = lambda c, d=40: tuple(min(255, int(v + d)) for v in c)              # noqa: E731

SILVER, SILVER_D = (196, 200, 206), (132, 138, 146)
GOLD, GOLD_D = (232, 180, 64), (168, 118, 34)
YELLOW = (238, 196, 40)
CAP_RED, CAP_WHITE = (176, 34, 40), (238, 238, 236)
LEATHER = (70, 48, 34)
CAPE_RED, CAPE_LINING = (150, 26, 30), (110, 18, 24)
REED_BLUE, ROLL_BLUE = (120, 182, 214), (46, 92, 150)
GAMBIT_TOP = (70, 30, 40)
LATTICE = (96, 96, 100)
YOKE_BLUE = (52, 82, 150)


def _outline(sp):
    return PW._outline(sp)


def _band(p, edge, y0, y1, col, ink=1.6):
    """A band right round the body between y0 and y1 (a belt), its ends on the body's own sides."""
    p.poly([(-edge(y0) + 0.5, y0), (edge(y0) - 0.5, y0), (edge(y1) - 0.5, y1), (-edge(y1) + 0.5, y1)], col, INK, ink)


def _belt(p, edge, bottom, col=LEATHER, buckle=SILVER, back=False):
    y0, y1 = bottom - 34, bottom - 8
    _band(p, edge, y0, y1, col)
    if not back:
        p.poly([(-15, y0 - 3), (15, y0 - 3), (15, y1 + 3), (-15, y1 + 3)], buckle, INK, 1.6)
        p.poly([(-7, y0 + 4), (7, y0 + 4), (7, y1 - 4), (-7, y1 - 4)], col, None)


def _star(cx, cy, r, k=0.42, rot=-math.pi / 2):
    return [(cx + (r if i % 2 == 0 else r * k) * math.cos(rot + i * math.pi / 5),
             cy + (r if i % 2 == 0 else r * k) * math.sin(rot + i * math.pi / 5)) for i in range(10)]


def _strap(p, a, b, w, col, ink=1.4):
    dx, dy = b[0] - a[0], b[1] - a[1]
    n = math.hypot(dx, dy) or 1.0
    nx, ny = -dy / n * w / 2, dx / n * w / 2
    p.poly([(a[0] + nx, a[1] + ny), (b[0] + nx, b[1] + ny), (b[0] - nx, b[1] - ny), (a[0] - nx, a[1] - ny)], col,
           INK, ink)


# ---------------------------------------------------------------------------------------------- Steve
def tee_belt(img, p, sp, t):
    """The black T-shirt tucked in, a dark leather belt and silver buckle at the waist (still 01)."""
    sw, bottom, out, edge = _outline(sp)
    _belt(p, edge, bottom, (40, 30, 24))


def tee_belt_back(img, p, sp, t):
    sw, bottom, out, edge = _outline(sp)
    _belt(p, edge, bottom, (40, 30, 24), back=True)


# ---------------------------------------------------------------------------------------------- Thor
def thor(img, p, sp, t):
    """The sleeveless armour shell: dark, a raised ridge down the middle, three pairs of silver discs (each a ring
    round a domed centre), the shoulder guards over the bare arms' tops, a dark belt."""
    sw, bottom, out, edge = _outline(sp)
    arm_c = sp.get('jacket', (44, 46, 52))
    p.line([(0, 30), (0, bottom - 40)], dk(arm_c, 0.6), 2.4)                 # the centre ridge
    p.line([(4, 34), (4, bottom - 44)], lt(arm_c, 26), 1.6)
    for k, y in enumerate((120, 205, 290)):                                  # the discs, smaller down the body
        r = 26 - k * 3
        for sg in (-1, 1):
            x = sg * min(edge(y) * 0.48, 66)
            p.ell(x, y, r, r, SILVER_D, INK, 1.8)
            p.ell(x, y, r * 0.62, r * 0.62, SILVER, INK, 1.2)
            p.ell(x - r * 0.18, y - r * 0.2, r * 0.18, r * 0.14, (236, 238, 242), None)
    # the shoulder guards are arm pieces now (guards, below: Sam, 19 Dec, Thor turned: "his shoulder outfit clips
    # into his cape"; a torso piece reaching past the body's outline landed on the cape when the body turned)
    _belt(p, edge, bottom, (30, 28, 30), SILVER_D)


def thor_back(img, p, sp, t):
    sw, bottom, out, edge = _outline(sp)
    _belt(p, edge, bottom, (30, 28, 30), back=True)


CAPE_SPLIT = 30.0    # the cape is fixed behind the shoulder guards (Sam, 19 Dec, Thor turned: the cape's top over his
#                      near shoulder cut across the guard, a sliver of it showing through): only cloth this far in
#                      front of the body's middle counts as in front of him (cloth.paint's split, in kit units)


def thor_cape(sp, j=None, secs=2.5):
    """Thor's red cape from cloth.py (the passed practice: hangs and swings by weight), settled in still air for
    `secs`: returns [(Cloth, points)] for cloth.person. Red outside, a deeper red lining."""
    import numpy as np
    import cloth as CL
    j = j or V.standing(sp)
    fr = CL.Frame.facing(0.0, 1.45, 0.0, 0.0)
    c = CL.cape(j, length=1.12, top_w=0.72, hem_w=0.98, span=1.02, rise=55.0, colour=CAPE_RED, lining=CAPE_LINING, name='thor cape')
    c.split = CAPE_SPLIT
    c.start(fr, j)
    c.run(lambda tt: (fr, j, np.zeros(3)), -secs, 0.0, keep=False)
    return [(c, c.body_points(fr))]


def guards(p, sh, el, wr, w, side, sp):
    """Thor's shoulder guards, on the arm (Sam, 19 Dec: a torso piece's guard clipped into the cape when he turned):
    a dark plate over the shoulder's round top, down a third of the upper arm, drawn in the arm's own frame so it
    sits on the arm in every view and is hidden with it (the far arm behind the body)."""
    dx, dy = el[0] - sh[0], el[1] - sh[1]
    n = math.hypot(dx, dy) or 1.0
    ux, uy, nx, ny = dx / n, dy / n, -dy / n, dx / n
    r = w * 1.22
    end = (sh[0] + dx * 0.34, sh[1] + dy * 0.34)
    def sq(c):                                    # a fuller round (a squircle's): the plate covers the shoulder's
        return math.copysign(abs(c) ** 0.6, c)    # top corners, where the turned body's back shoulder showed past it
    cap = [(sh[0] + nx * r * sq(math.cos(a)) - ux * r * 1.3 * sq(math.sin(a)),
            sh[1] + ny * r * sq(math.cos(a)) - uy * r * 1.3 * sq(math.sin(a))) for a in [math.pi * k / 16 for k in range(17)]]
    col = sp.get('jacket', (44, 46, 52))
    p.poly(cap + [(end[0] - nx * r * 0.96, end[1] - ny * r * 0.96), (end[0] + nx * r * 0.96, end[1] + ny * r * 0.96)],
           dk(col, 0.86), INK, 2.0)
    p.line([(sh[0] - ux * r * 0.3 + nx * r * 0.5, sh[1] - uy * r * 0.3 + ny * r * 0.5),
            (sh[0] - ux * r * 0.3 - nx * r * 0.5, sh[1] - uy * r * 0.3 - ny * r * 0.5)], lt(col, 30), 1.4)


def bracers(p, sh, el, wr, w, side, sp):
    """Dark leather forearm guards from below the elbow to the wrist (Thor, 01: black, a lighter seam)."""
    dx, dy = wr[0] - el[0], wr[1] - el[1]
    n = math.hypot(dx, dy) or 1.0
    ux, uy, nx, ny = dx / n, dy / n, -dy / n, dx / n
    a, b = (el[0] + dx * 0.3, el[1] + dy * 0.3), (wr[0] - ux * 4, wr[1] - uy * 4)
    if n < 0.6 * 168:          # a forearm aimed at the lens (Dumbsday, Thor's jab): the fist is nearer than the guard and
        cut = n - 22           # hides its end (the hand circle reaches 14 back from the wrist): stop it at the fist's edge
        if cut <= n * 0.3 + 4:
            return
        b = (el[0] + ux * cut, el[1] + uy * cut)
    wa, wb = w * 0.98, w * 0.86
    p.poly([(a[0] + nx * wa, a[1] + ny * wa), (b[0] + nx * wb, b[1] + ny * wb), (b[0] - nx * wb, b[1] - ny * wb),
            (a[0] - nx * wa, a[1] - ny * wa)], (34, 30, 30), INK, 2.0)
    p.line([(a[0] + ux * 8, a[1] + uy * 8), (b[0] - ux * 6, b[1] - uy * 6)], (74, 68, 66), 1.6)


# ---------------------------------------------------------------------------------------------- Cyclops
def cyclops(img, p, sp, t):
    """The yellow harness (an X: shoulder to the opposite hip, crossing at a round silver buckle on the breastbone),
    the yellow belt with its X buckle."""
    sw, bottom, out, edge = _outline(sp)
    cy = 170
    for sg in (-1, 1):
        _strap(p, (sg * sw * 0.62, -2), (0, cy), 24, YELLOW)
        _strap(p, (0, cy), (-sg * edge(bottom - 40) * 0.8, bottom - 36), 22, YELLOW)
    p.ell(0, cy, 24, 24, SILVER, INK, 1.8)
    p.ell(0, cy, 13, 13, SILVER_D, INK, 1.2)
    _band(p, edge, bottom - 36, bottom - 8, YELLOW)
    p.ell(0, bottom - 22, 20, 18, (40, 44, 72), INK, 1.4)
    _strap(p, (-10, bottom - 32), (10, bottom - 12), 4, YELLOW, 0.8)
    _strap(p, (10, bottom - 32), (-10, bottom - 12), 4, YELLOW, 0.8)


def cyclops_back(img, p, sp, t):
    sw, bottom, out, edge = _outline(sp)
    for sg in (-1, 1):
        _strap(p, (sg * sw * 0.62, -2), (-sg * edge(bottom - 40) * 0.8, bottom - 36), 22, YELLOW)
    _band(p, edge, bottom - 36, bottom - 8, YELLOW)


def stripes(p, sh, el, wr, w, side, sp):
    """A yellow band round the upper arm (Cyclops, poster 5)."""
    dx, dy = el[0] - sh[0], el[1] - sh[1]
    n = math.hypot(dx, dy) or 1.0
    ux, uy, nx, ny = dx / n, dy / n, -dy / n, dx / n
    for s0, s1 in ((0.42, 0.56),):
        a = (sh[0] + dx * s0, sh[1] + dy * s0)
        b = (sh[0] + dx * s1, sh[1] + dy * s1)
        h = w * 1.12
        p.poly([(a[0] + nx * h, a[1] + ny * h), (b[0] + nx * h, b[1] + ny * h), (b[0] - nx * h, b[1] - ny * h),
                (a[0] - nx * h, a[1] - ny * h)], YELLOW, INK, 1.4)


# ---------------------------------------------------------------------------------------------- Reed
def reed(img, p, sp, t):
    """The white jacket zipped up: the blue roll-neck at the throat, the big pointed light-blue collar lying out over
    the shoulders, the zip, a light-blue stripe down each side."""
    sw, bottom, out, edge = _outline(sp)
    for sg in (-1, 1):                                                       # the side stripes
        x = edge(200) * 0.84
        p.poly([(sg * (edge(90) * 0.84 - 9), 90), (sg * (edge(90) * 0.84 + 9), 90),
                (sg * (edge(bottom - 4) * 0.84 + 9), bottom - 4), (sg * (edge(bottom - 4) * 0.84 - 9), bottom - 4)],
               REED_BLUE, INK, 1.4)
        del x
    p.line([(0, 30), (0, bottom - 4)], (150, 152, 158), 2.2)                 # the zip
    p.poly([(-8, 34), (8, 34), (8, 52), (-8, 52)], SILVER, INK, 1.0)
    p.poly(curve([(-42, -26), (42, -26), (50, 26), (0, 50), (-50, 26)], 3), ROLL_BLUE, INK, 2.2)   # the roll-neck
    for yy in (-10, 8):
        p.line(open_curve([(-44, yy), (0, yy + 14), (44, yy)], 3), dk(ROLL_BLUE, 0.7), 1.6)
    for sg in (-1, 1):                                                       # the collar's two pointed halves
        p.poly(curve([(sg * 42, -12), (sg * 64, -10), (sg * (sw * 0.86), 10), (sg * (sw * 0.74), 46),
                      (sg * 74, 58), (sg * 30, 98), (sg * 14, 44), (sg * 40, 20)], 2), REED_BLUE, INK, 2.0)
        p.line(open_curve([(sg * 50, 4), (sg * 66, 30), (sg * 38, 74)], 3), dk(REED_BLUE, 0.8), 1.2)


def reed_back(img, p, sp, t):
    """From behind: the collar's band across the shoulders."""
    sw, bottom, out, edge = _outline(sp)
    p.poly(curve([(-sw * 0.8, 6), (-40, -12), (40, -12), (sw * 0.8, 6), (sw * 0.7, 40), (0, 46), (-sw * 0.7, 40)], 3),
           REED_BLUE, INK, 2.0)


# ---------------------------------------------------------------------------------------------- Sam Wilson
def cap(img, p, sp, t):
    """The Captain America suit: red panels from the shoulders down to the chest's sides, the white star on the
    chest, red and white stripes down the belly to the belt."""
    sw, bottom, out, edge = _outline(sp)
    for sg in (-1, 1):                                                       # the red shoulder panels
        p.poly(PW._inside(out, edge, curve([(sg * 46, 2), (sg * sw * 0.98, 10), (sg * edge(140), 140),
                                            (sg * edge(150) * 0.7, 150), (sg * 64, 48)], 2)), CAP_RED, INK, 1.8)
    top, hem = 205, bottom - 34                                              # the stripes, side to side of the
    n = 9                                                                    # body (critique 2: narrower, they read
    xt, xh = edge(top) - 0.5, edge(hem) - 0.5                                # as an apron held in front)
    for i in range(n):
        u0, u1 = -1 + 2 * i / n, -1 + 2 * (i + 1) / n
        p.poly([(u0 * xt, top), (u1 * xt, top), (u1 * xh, hem), (u0 * xh, hem)], CAP_RED if i % 2 == 0 else CAP_WHITE,
               None)
    p.line([(-xt, top), (xt, top)], INK, 1.6)
    p.poly(_star(0, 118, 48), CAP_WHITE, INK, 2.0)
    p.poly(_star(0, 118, 30), (214, 216, 220), None)
    _belt(p, edge, bottom, (88, 56, 38), SILVER)


def cap_back(img, p, sp, t):
    sw, bottom, out, edge = _outline(sp)
    for sg in (-1, 1):
        p.poly(curve([(sg * 50, -4), (sg * sw * 0.92, 4), (sg * edge(120) * 0.98, 120), (sg * 60, 60)], 2), CAP_RED,
               INK, 1.8)
    _belt(p, edge, bottom, (88, 56, 38), back=True)


# ---------------------------------------------------------------------------------------------- Gambit
def gambit(img, p, sp, t):
    """The long brown coat worn open: the dark maroon top between the fronts, a high collar standing round the neck,
    wide lapels, the tails down over the legs to the calves, split at the front."""
    sw, bottom, out, edge = _outline(sp)
    coat = sp.get('jacket', (112, 72, 44))
    cd = dk(coat, 0.74)
    hem = bottom + 300
    gap = 34                                                                  # the open front's half width at the hem
    p.poly(curve([(-42, 0), (42, 0), (48, 120), (gap, bottom), (-gap, bottom), (-48, 120)], 2), GAMBIT_TOP, INK, 1.8)
    p.line([(0, 40), (0, bottom - 10)], dk(GAMBIT_TOP, 0.6), 1.4)
    for sg in (-1, 1):
        xe = edge(bottom - 2) + 6                                             # the tails over the legs
        p.poly(curve([(sg * gap, bottom - 40), (sg * (xe + 2), bottom - 40), (sg * (xe + 26), hem - 30),
                      (sg * (xe + 22), hem), (sg * (gap + 6), hem + 6), (sg * (gap - 4), bottom + 60)], 2), coat,
               INK, 2.4)
        p.line(open_curve([(sg * (xe * 0.6), bottom + 20), (sg * (xe * 0.66), hem - 20)], 2), cd, 1.6)
        p.poly([(sg * 40, 2), (sg * 60, 4), (sg * 72, 150), (sg * 50, 210), (sg * gap, bottom - 40),
                (sg * (gap + 22), 210), (sg * 46, 140)], coat, INK, 2.0)     # the front's edge, open
        p.poly(curve([(sg * 36, -30), (sg * 80, -20), (sg * (sw * 0.92), 34), (sg * 74, 120), (sg * 52, 110),
                      (sg * 50, 20)], 2), lt(coat, 10), INK, 2.2)               # the high collar and lapel
        p.line(open_curve([(sg * 62, -12), (sg * 92, 40), (sg * 70, 96)], 3), cd, 1.4)


def gambit_back(img, p, sp, t):
    sw, bottom, out, edge = _outline(sp)
    coat = sp.get('jacket', (112, 72, 44))
    p.poly(curve([(-edge(bottom - 2) - 6, bottom - 40), (edge(bottom - 2) + 6, bottom - 40),
                  (edge(bottom - 2) + 30, bottom + 270), (0, bottom + 300), (-edge(bottom - 2) - 30, bottom + 270)], 2),
           coat, INK, 2.4)
    p.line([(0, bottom), (0, bottom + 296)], dk(coat, 0.7), 1.8)
    p.poly(curve([(-sw * 0.9, 34), (-36, -30), (36, -30), (sw * 0.9, 34), (0, 60)], 2), lt(coat, 10), INK, 2.2)


# ---------------------------------------------------------------------------------------------- Shang-Chi
def shangchi(img, p, sp, t):
    """The dark red jacket: a black centre panel with a grey diamond lattice from the collar to the hem, black side
    panels, a black mandarin collar."""
    sw, bottom, out, edge = _outline(sp)
    blk = (30, 26, 28)
    for sg in (-1, 1):                                                       # the side panels
        p.poly([(sg * (edge(120) - 1), 120), (sg * edge(120) * 0.78, 120), (sg * edge(bottom - 2) * 0.8, bottom - 2),
                (sg * (edge(bottom - 2) - 1), bottom - 2)], blk, INK, 1.4)
    w0, w1 = 52, 46
    centre = [(-w0, 10), (w0, 10), (w1, bottom - 2), (-w1, bottom - 2)]
    p.poly(centre, blk, INK, 1.8)
    step = 30                                                                # the lattice: diamonds, each kept
    for r in range(1, int((bottom - 40) / step)):                            # inside the panel
        y = 10 + r * step
        hw = w0 + (w1 - w0) * (y - 10) / (bottom - 12) - 6
        for c in range(-3, 4):
            x = c * 24 + (12 if r % 2 else 0)
            if abs(x) + 12 > hw:
                continue
            p.line([(x, y - 14), (x + 12, y), (x, y + 14), (x - 12, y), (x, y - 14)], LATTICE, 1.3)
    p.line([(-w0, 10), (-w1, bottom - 2)], INK, 1.8)
    p.line([(w0, 10), (w1, bottom - 2)], INK, 1.8)
    p.poly(curve([(-40, -24), (40, -24), (44, 10), (0, 18), (-44, 10)], 3), blk, INK, 2.0)   # the mandarin collar
    p.line([(0, -18), (0, 16)], (70, 66, 68), 1.2)


def rings(p, sh, el, wr, w, side, sp):
    """Five gold rings stacked round each forearm, near the wrist (Shang-Chi's ten rings, still 01)."""
    dx, dy = wr[0] - el[0], wr[1] - el[1]
    n = math.hypot(dx, dy) or 1.0
    ux, uy, nx, ny = dx / n, dy / n, -dy / n, dx / n
    for k in range(5):
        s = 0.5 + k * 0.1
        cx, cy = el[0] + dx * s, el[1] + dy * s
        half = w * (1.15 - 0.42 * s) * 1.12
        sag, th = half * 0.2, 7.0
        top = [(cx + nx * half * (q / 6) + ux * sag * (1 - (q / 6) ** 2) - ux * th / 2,
                cy + ny * half * (q / 6) + uy * sag * (1 - (q / 6) ** 2) - uy * th / 2) for q in range(-6, 7)]
        bot = [(x + ux * th, y + uy * th) for x, y in top]
        p.poly(top + bot[::-1], GOLD, INK, 1.2)
        p.line(top[3:10], (252, 222, 130), 1.0)


# ---------------------------------------------------------------------------------------------- Mystique
def mystique(img, p, sp, t):
    """The long cream dress: the skirt falling straight from the hips to the ankles (a slight flare, soft folds), the
    blue V yoke from the shoulders to a point on the chest, a dark belt with a pouch on her right hip."""
    sw, bottom, out, edge = _outline(sp)
    cream = sp.get('jacket', (224, 214, 194))
    hem = bottom + 390
    xe = edge(bottom - 2)
    p.poly(curve([(-xe, bottom - 40), (xe, bottom - 40), (xe + 30, hem - 20), (xe + 26, hem), (0, hem - 6),
                  (-xe - 26, hem), (-xe - 30, hem - 20)], 2), cream, INK, 2.4)
    for u in (-0.5, 0.1, 0.6):
        p.line(open_curve([(u * xe, bottom + 10), (u * (xe + 16), hem - 20)], 2), dk(cream, 0.82), 1.4)
    # its top edge drawn above the shoulders and trimmed to her outline (Dumbsday coaster, 19 Dec: with her arms up the
    # shoulder line rose above the yoke's own top edge, which then ran as a dark line across each shoulder: the hand
    # check's seam and cap faults, rules 41 and 81)
    p.poly(PW._inside(out, edge, curve([(-sw * 0.95, -40), (-44, -14), (44, -14), (sw * 0.95, -40), (sw * 0.74, 44),
                                        (0, 196), (-sw * 0.74, 44)], 2)), YOKE_BLUE, INK, 2.0)
    p.poly(curve([(-38, 0), (38, 0), (34, 18), (0, 28), (-34, 18)], 3), cream, INK, 1.6)        # the high neck
    _belt(p, edge, bottom, (44, 40, 44), SILVER_D)
    px = -edge(bottom) * 0.62
    p.poly(curve([(px - 26, bottom - 30), (px + 26, bottom - 30), (px + 24, bottom + 34), (px - 24, bottom + 34)], 2),
           (52, 46, 46), INK, 1.6)


def mystique_back(img, p, sp, t):
    sw, bottom, out, edge = _outline(sp)
    cream = sp.get('jacket', (224, 214, 194))
    xe = edge(bottom - 2)
    hem = bottom + 390
    p.poly(curve([(-xe, bottom - 40), (xe, bottom - 40), (xe + 30, hem - 20), (xe + 26, hem), (0, hem - 6),
                  (-xe - 26, hem), (-xe - 30, hem - 20)], 2), cream, INK, 2.4)
    p.poly(curve([(-sw * 0.9, 2), (-46, -8), (46, -8), (sw * 0.9, 2), (sw * 0.7, 36), (0, 90), (-sw * 0.7, 36)], 2),
           YOKE_BLUE, INK, 2.0)
    _belt(p, edge, bottom, (44, 40, 44), back=True)


# ---------------------------------------------------------------------------------------------- Yelena
def tactical(img, p, sp, t):
    """The dark olive tactical suit: a darker chest rig (two straps over the shoulders into a panel across the chest,
    two pouches), the zip down the middle, a belt with pouches at the hips."""
    sw, bottom, out, edge = _outline(sp)
    suit = sp.get('jacket', (68, 72, 52))
    rig = dk(suit, 0.66)
    p.line([(0, 6), (0, bottom - 34)], dk(suit, 0.5), 2.0)                   # the zip
    for sg in (-1, 1):
        _strap(p, (sg * 66, -4), (sg * 70, 120), 22, rig)
    p.poly([(-edge(120) * 0.86, 116), (edge(120) * 0.86, 116), (edge(220) * 0.84, 220), (-edge(220) * 0.84, 220)], rig,
           INK, 1.8)
    for sg in (-1, 1):                                                       # the two chest pouches
        x = sg * edge(160) * 0.44
        p.poly([(x - 26, 128), (x + 26, 128), (x + 26, 206), (x - 26, 206)], dk(suit, 0.82), INK, 1.4)
        p.poly([(x - 28, 128), (x + 28, 128), (x + 28, 146), (x - 28, 146)], dk(suit, 0.56), INK, 1.2)
    _belt(p, edge, bottom, (34, 34, 30), SILVER_D)
    for sg in (-1, 1):
        x = sg * edge(bottom) * 0.7
        p.poly([(x - 26, bottom - 40), (x + 26, bottom - 40), (x + 26, bottom + 30), (x - 26, bottom + 30)],
               lt(suit, 22), INK, 1.8)
        p.poly([(x - 28, bottom - 40), (x + 28, bottom - 40), (x + 28, bottom - 20), (x - 28, bottom - 20)],
               dk(suit, 0.7), INK, 1.4)


def tactical_back(img, p, sp, t):
    sw, bottom, out, edge = _outline(sp)
    suit = sp.get('jacket', (68, 72, 52))
    for sg in (-1, 1):
        _strap(p, (sg * 66, -4), (sg * 70, 200), 22, dk(suit, 0.66))
    _belt(p, edge, bottom, (34, 34, 30), back=True)


# ---------------------------------------------------------------------------------------------- the kit's tables
TORSO = {'tee_belt': (tee_belt, tee_belt_back), 'thor': (thor, thor_back), 'cyclops': (cyclops, cyclops_back),
         'reed': (reed, reed_back), 'cap': (cap, cap_back), 'gambit': (gambit, gambit_back),
         'shangchi': (shangchi, None), 'mystique': (mystique, mystique_back), 'tactical': (tactical, tactical_back)}
ARM = {'guards': guards, 'bracers': bracers, 'stripes': stripes, 'rings': rings}


def _test():
    import people as P
    from PIL import Image
    from satire_style import install_circle_hands
    install_circle_hands(B)
    B.SS = 1
    base = dict(who='t', name='T', skin=(220, 170, 140), height=1.8, outfit='jumper', jacket=(60, 60, 70))
    for e in list(TORSO) + list(ARM):
        d = dict(base, extras=[e])
        sp = P.person(dict(d, who='t' + e.replace(' ', '')))
        cast = P.install({sp['who']: sp})
        for yaw in (0, 45, 180):
            im = Image.new('RGBA', (1080, 1920), (226, 222, 214, 255))
            V.person(im, B.Cam(1.0, 540, 960), 540, 400, 0.5, dict(cast[sp['who']]), 0.0, yaw)
    print('people_heroes: every piece drawn at 0, 45, 180')


if __name__ == '__main__':
    if sys.argv[1:2] == ['test']:
        _test()
    else:
        print(__doc__)
