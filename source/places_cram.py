#!/usr/bin/env python3
"""MAP  places_cram: the tracer gun of This Again, shot 4, as the real thing (Sam, 2 Jan 2027: "Currently just made of rudimentary shapes. Look for reference?"): the Centurion C-RAM, the land Phalanx, on its
trailer. Measured off a side-on photo (cram-1 in references/this-again/sources.tsv: 57 dots to a metre, wheels 1 m; the mount checked against cram-2 and cram-4); our own chart: references/this-again/cram-chart.png.
Flat parts, one colour a face, one line; the parts stand in metres and are laid flat for whichever way the mount is turned. No maker's mark, badge or number.

  gun(P, V, at, lean, firing, t, k) ... paints it. P: places_airbase.Pen; at (x, z): the trailer's near left corner on the ground, metres; lean: which way the barrels point on the page, degrees up from level, to the left;
                                       firing; t: seconds (the barrels' spin, the belt, the flash)
  pose(lean) ......................... (turn, tilt) degrees of the mount that put the barrels at that lean on the page: it turns away from us as well as tilting, as the real one would
  muzzle(at, lean) ................... where the rounds leave, metres
Parts: numbers 30 | solids 55 | the mount 115 | the trailer 215 | the flash 300
It does not throw out empty cases: the real one takes them back into its drum. What runs is the belt of rounds round the drum.
"""
import math
import os
import random
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import blast as B                                                                # noqa: E402

SAND, SAND2, SAND3 = (188, 166, 126), (168, 146, 108), (204, 184, 146)
GREEN, GREEN2, GREEN3 = (84, 88, 70), (64, 68, 56), (100, 104, 84)
WHITE, WHITE2, WHITE3 = (224, 221, 212), (202, 200, 193), (236, 233, 225)
GREY, GREY2, DARK, BLACK = (132, 138, 142), (104, 110, 116), (62, 64, 70), (44, 43, 47)
TYRE, RIM, HUB, BRASS = (54, 52, 54), (198, 190, 176), (120, 116, 110), (206, 164, 74)
RED, AMBER = (186, 52, 44), (226, 128, 46)
LONG, TALL, DEEP = 8.9, 6.1, 1.7                                                  # m; DEEP: how much of its width the picture shows
MID, AXIS = (5.28, .85), 3.68                                                     # the middle of its turntable along the trailer and across it; how high the barrels' hinge is
SLOPE = .5                                                                       # from 15 m up, a metre away from us is this much up the page


def pose(lean):
    turn = min(80., max(36., 56 + (lean - 50) * .8))
    a = math.radians(turn)
    return turn, math.degrees(math.atan(math.tan(math.radians(min(88., lean))) * math.cos(a) - SLOPE * math.sin(a)))


class Mount:
    """The turning part's own metres (f forward, l towards us, u up) on the base's plan."""

    def __init__(self, at, lean):
        turn, tilt = pose(lean)
        a, e = math.radians(turn), math.radians(tilt)
        self.o = np.array([at[0] + MID[0], 0., at[1] + MID[1]])
        self.F, self.N, self.U = np.array([-math.cos(a), 0, math.sin(a)]), np.array([-math.sin(a), 0, -math.cos(a)]), np.array([0, 1., 0])
        self.c, self.s = math.cos(e), math.sin(e)

    def fixed(self, q):
        q = np.asarray(q, float).reshape(-1, 3)
        return self.o + q[:, :1] * self.F + q[:, 1:2] * self.N + q[:, 2:] * self.U

    def tilted(self, q):
        """A point on the part that tilts: along the barrels, towards us, up from them."""
        q = np.asarray(q, float).reshape(-1, 3)
        return self.fixed(np.stack([q[:, 0] * self.c - q[:, 2] * self.s, q[:, 1], AXIS + q[:, 0] * self.s + q[:, 2] * self.c], 1))


def muzzle(at, lean):
    return Mount(at, lean).tilted([(2.2, 0, 0)])[0]


# ------------------------------------------------------------------------------------------------ solids
class Draw:
    def __init__(self, P, V, fine):
        self.P, self.V, self.fine, self.todo = P, V, fine, []

    def poly(self, pts, c, w=.8):
        B.poly(self.P.a, self.V.xy(np.asarray(pts)), c, B.LINE * w if w else 0)

    def line(self, pts, w=.6, c=B.INK):
        if self.fine:
            B.poly(self.P.a, self.V.xy(np.asarray(pts)), None, B.LINE * w, c, False)

    def seen(self, q):
        """Whether a flat face (its corners anticlockwise from outside) is turned to us."""
        p = self.V.xy(np.asarray(q))
        x, y = p[:, 0], p[:, 1]
        return float((x * np.roll(y, -1) - np.roll(x, -1) * y).sum()) < 0

    def add(self, pts, go):
        self.todo.append((float(np.asarray(pts)[:, 2].mean()), go))

    def slab(self, prof, l0, l1, put, cols, w=.8, after=None, near=0.):
        """A profile (along, up) from l0 to l1 (towards us), put: metres -> the world. cols: its side, its top, its ends. after(): what is drawn on its near side."""
        prof = [tuple(q) for q in prof]
        if sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(prof, prof[1:] + prof[:1])) < 0:
            prof = prof[::-1]
        near_, far_ = put([(f, l1, u) for f, u in prof]), put([(f, l0, u) for f, u in prof])
        n = len(prof)

        def go():
            for i in range(n):
                j = (i + 1) % n
                q = np.array([near_[i], far_[i], far_[j], near_[j]])
                if self.seen(q) != self.seen(near_):                                          # wound the other way round from the side it joins
                    pass
                d = (prof[j][0] - prof[i][0], prof[j][1] - prof[i][1])
                if self.seen(q[::-1] if self.flip else q):
                    self.poly(q, cols[1] if abs(d[0]) > abs(d[1]) else cols[2], w)
            self.poly(near_, cols[0], w)
            if after and self.fine:
                after()
        self.add(np.r_[near_, far_] - [0, 0, near], go)

    flip = False

    def tube(self, a, b, ra, rb, put, axes, col, cap=None, w=.8, after=None, near=0., n=22):
        """A round thing from a to b (own metres), radii ra, rb; axes: the two own directions round it. cap: the colour of whichever end faces us."""
        g = np.linspace(0, 2 * math.pi, n + 1)[:-1]
        u, v = (np.asarray(q, float) for q in axes)
        A, C = (put(np.asarray(p, float) + r * (np.cos(g)[:, None] * u + np.sin(g)[:, None] * v)) for p, r in ((a, ra), (b, rb)))

        def go():
            import cv2
            q = self.V.xy(np.r_[A, C]).astype(np.float32)
            B.poly(self.P.a, cv2.convexHull(q).reshape(-1, 2), col, B.LINE * w)
            if cap is not None:
                self.poly(A if A[:, 2].mean() < C[:, 2].mean() else C, cap, w * .9)
            if after and self.fine:
                after()
        self.add(np.r_[A, C] - [0, 0, near], go)

    def paint(self):
        for _, go in sorted(self.todo, key=lambda q: -q[0]):
            go()
        self.todo = []


BOX = lambda f0, f1, u0, u1: [(f0, u0), (f1, u0), (f1, u1), (f0, u1)]                                         # noqa: E731


# ------------------------------------------------------------------------------------------------ the part that turns
def mount(D, M, firing, t, spin):
    fx, tl = M.fixed, M.tilted
    F, L, U = (1, 0, 0), (0, 1, 0), (0, 0, 1)
    D.flip = True
    cheek = [(.84, 2.3), (.70, 2.78), (.50, 4.05), (-.24, 4.05), (-.55, 2.78), (-.80, 2.3)]
    on = lambda pts, l=.80: fx([(f, l, u) for f, u in pts])                                                     # noqa: E731

    def doors():
        for q in ([(.42, 3.55), (.30, 3.94), (-.13, 3.94), (-.22, 3.55)], [(.45, 2.92), (.40, 3.46), (-.22, 3.46), (-.33, 2.92)], [(.50, 2.38), (.44, 2.80), (-.25, 2.80), (-.34, 2.38)]):
            D.poly(on(q), SAND3, .6)
            f = sum(p[0] for p in q) / 4 - .16
            u = sum(p[1] for p in q) / 4
            D.line(on([(f - .07, u - .05), (f + .09, u + .05)]), .9)                                            # its handle
        for u in (2.5, 2.72, 3.1, 3.32, 3.66, 3.84):                                                              # bolts
            D.line(on([(.50 - (u - 2.4) * .08, u), (.47 - (u - 2.4) * .08, u)]), .9)
    for l0, l1, after in ((-.80, -.46, None), (.46, .80, doors)):
        D.slab(cheek, l0, l1, fx, (SAND, SAND3, SAND2), after=after)
    D.slab(BOX(-.72, .72, 2.28, 2.72), -.46, .46, fx, (SAND2, SAND2, SAND2))

    def rungs(l0, l1):                                                                                          # the steps up the back of each cheek
        for i in range(4):
            u = 2.55 + i * .36
            f = -.68 + (u - 2.3) * .30
            q = fx([(f, l0, u), (f - .17, l0, u - .03), (f - .17, l1, u - .03), (f, l1, u)])
            B.poly(D.P.a, D.V.xy(q), None, B.LINE * 1.3, BLACK, False)
    if D.fine:
        D.add(fx([(-.95, .63, 3.2)]), lambda: rungs(.52, .75)), D.add(fx([(-.9, -.63, 3.2)]), lambda: rungs(-.75, -.52))

    # the ammunition drum under the gun, its belt of rounds running
    def belt():
        pts = []
        for i in range(15):
            q = (i + (t * 20 % 1 if firing else 0.)) / 15
            g = -.5 + q * 3.3
            pts.append(fx([(.98 - .3 * q, .44 * math.sin(g) * 1.02, 2.98 + .46 * math.cos(g))])[0])
        B.poly(D.P.a, D.V.xy(pts), None, B.LINE * 4., BLACK, False)
        for a, b in zip(pts[::2], pts[1::2]):
            B.poly(D.P.a, D.V.xy([a, b]), None, B.LINE * 1.9, BRASS, False)
    D.tube((.15, 0, 2.98), (1.12, 0, 2.98), .41, .41, fx, (L, U), GREY2, GREY, after=belt)
    # behind: the cooling and drive, dark
    D.tube((-1.06, 0, 2.95), (-.3, 0, 2.95), .32, .36, fx, (L, U), DARK, GREY2)
    D.slab(BOX(-.86, -.34, 3.34, 3.78), -.38, .38, fx, (DARK, GREY2, BLACK))
    if D.fine:
        D.add(fx([(-1.3, 0, 3.)]), lambda: ([B.poly(D.P.a, D.V.xy(fx([(-1.08, .17 * math.cos(g), 2.95 + .17 * math.sin(g)) for g in np.linspace(0, 6.28, 15)])), DARK, B.LINE * .6)],
                                            [D.line(fx([(-.87, l, 3.40), (-.87, l, 3.72)]), .8, GREY) for l in (-.22, -.07, .08, .23)],
                                            B.poly(D.P.a, D.V.xy(fx([(-.95, .30, 3.35), (-1.12, .34, 3.1), (-1.02, .36, 2.8), (-.8, .38, 2.6)])), None, B.LINE * 2., BLACK, False)))

    # the part that tilts: gun in its cradle
    def truss():
        side = lambda pts, l=.37: tl([(a, l, b) for a, b in pts])                                                   # noqa: E731
        for q in ([(.60, -.21), (.60, .22), (.80, .005)], [(.66, -.25), (1.10, -.25), (.88, -.045)], [(.66, .26), (1.10, .26), (.88, .055)], [(1.16, -.21), (1.16, .22), (.96, .005)]):
            D.poly(side(q), DARK, .6)
        for q in ([(.60, -.24), (1.14, -.24), (.87, .0)], [(.60, .24), (1.14, .24), (.87, .0)]):
            D.poly(tl([(a, l, .325) for a, l in q]), DARK, .5)
    D.slab(BOX(.50, 1.24, -.32, .32), -.37, .37, tl, (GREY, GREY, GREY2), after=truss)
    D.slab(BOX(.05, .50, -.36, .30), -.40, .40, tl, (SAND2, SAND3, SAND2))

    def barrels():
        for i in range(6):                                                                                       # six barrels going round: only those on our side show
            g = spin * 2 * math.pi + i * math.pi / 3
            l, b = math.cos(g), math.sin(g)
            if l * .8 - b * .2 > -.1:
                D.line(tl([(1.26, .062 * l, .062 * b), (1.74, .062 * l, .062 * b)]), .8, GREY)
    D.tube((1.22, 0, 0), (1.34, 0, 0), .17, .15, tl, (L, U), GREY2, GREY2)
    D.tube((1.30, 0, 0), (1.80, 0, 0), .095, .095, tl, (L, U), BLACK, after=barrels)

    def sleeve():
        for i in range(4):
            for l, b in ((.108, .03), (.07, -.085)):
                p = tl([(1.79 + i * .095, l, b)])[0]
                x, y, s = D.V.at(p)
                B.poly(D.P.a, [(x + .024 * s * math.cos(g), y + .024 * s * math.sin(g)) for g in np.linspace(0, 6.28, 9)[:-1]], BLACK, 0)
    D.tube((1.72, 0, 0), (2.18, 0, 0), .118, .118, tl, (L, U), DARK, BLACK, after=sleeve)

    # the white radar drum, its domed top, its bands, seam and grab handles
    g = np.linspace(0, math.pi / 2, 7)
    rings = [(.18, .59), (1.76, .59)] + [(1.76 + .60 * math.sin(q), .59 * math.cos(q) + .004) for q in g[1:]]
    th = np.linspace(0, 2 * math.pi, 29)[:-1]
    near_side = [q for q in np.linspace(0, 2 * math.pi, 61)]

    def half(b, r=.592):
        """The edge of a band round it, the half that we see."""
        pts = tl([(-.05 + r * math.cos(q), r * math.sin(q), b) for q in near_side])
        c = tl([(-.05, 0, b)])[0]
        d = pts[:, 2] - c[2]
        k = int(np.argmin(d))
        q = np.roll(pts, len(pts) // 2 - k, 0)
        return q[len(q) // 4: -(len(q) // 4)]

    def radome():
        import cv2
        q = D.V.xy(tl([(-.05 + r * math.cos(a), r * math.sin(a), b) for b, r in rings for a in th])).astype(np.float32)
        B.poly(D.P.a, cv2.convexHull(q).reshape(-1, 2), WHITE, B.LINE * .9)
        if not D.fine:
            return
        for b in (1.70, 1.60):
            D.line(half(b), .7)
        D.line(half(.62), .6)
        for a in (.25 * math.pi, .78 * math.pi):                                                                   # two seams, with their bolts beside them
            p = lambda b, da=0.: tl([(-.05 + .592 * math.cos(a + da), .592 * math.sin(a + da), b)])[0]                 # noqa: E731
            D.line([p(.25), p(1.6)], .6)
            for b in np.arange(.34, 1.58, .15):
                D.line([p(b, .09), p(b, .15)], .9)
        for a, b in ((.9 * math.pi, 1.64), (.55 * math.pi, 1.64), (1.06 * math.pi, 1.1), (1.06 * math.pi, .5)):           # handles and latches
            o = lambda r, db: tl([(-.05 + r * math.cos(a), r * math.sin(a), b + db)])[0]                              # noqa: E731
            B.poly(D.P.a, D.V.xy([o(.59, -.07), o(.70, -.07), o(.70, .07), o(.59, .07)]), None, B.LINE * 1.1, BLACK, False)
    D.add(tl([(-.05, 0, .9)]), radome)

    # the camera box and the long radar horn on its near side, on a bracket
    D.slab(BOX(-.18, .12, .5, 1.5), .56, .68, tl, (GREY, GREY, GREY2), near=.1)
    D.tube((-.02, .62, 1.06), (-.02, .90, 1.06), .17, .17, tl, (F, U), GREY2, GREY, near=.1)
    D.slab(BOX(-.34, .30, 1.20, 1.48), .66, .98, tl, (WHITE, WHITE3, WHITE2), near=.2, after=lambda: D.line(tl([(-.28, .981, 1.27), (.22, .981, 1.27)]), .6))
    D.slab([(-.42, .64), (.42, .60), (.50, .56), (.50, .96), (.42, .92), (-.42, .88)], .66, .94, tl, (WHITE2, WHITE3, WHITE2), near=.2,
           after=lambda: D.line(tl([(.42, .941, .60), (.42, .941, .92)]), .7))
    if D.fine:
        D.add(tl([(0, 1., 1.)]) - [0, 0, .2], lambda: (B.poly(D.P.a, D.V.xy(tl([(-.1, .9, 1.2), (-.2, .96, 1.05), (-.12, .92, .9)])), None, B.LINE * 1.6, BLACK, False)))
    D.paint()
    D.flip = False


# ------------------------------------------------------------------------------------------------ the trailer
def trailer(D, x, z):
    X = lambda px, py, d=0.: (x + (px - 165) / 57., max(0., (458 - py) / 57.), z + d)                               # noqa: E731  the photo's own dots to metres
    S = lambda pts, c, w=.8, d=0.: D.poly([X(px, py, d) for px, py in pts], c, w)                                  # noqa: E731

    def ring(px, py, r, c, w=.8, n=22):
        S([(px + r * math.cos(2 * math.pi * i / n), py + r * math.sin(2 * math.pi * i / n)) for i in range(n)], c, w)

    def block(x0, y0, x1, y1, d0, d1, side, top):
        D.poly([X(x0, y0, d0), X(x1, y0, d0), X(x1, y0, d1), X(x0, y0, d1)], top, .8)
        S([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], side, .8, d0)
    for px in (250, 330, 560, 655):                                                                              # the far wheels and legs, dark under it
        S([(px - 24, 424), (px + 24, 424), (px + 20, 452), (px - 20, 452)], BLACK, 0, DEEP * .8)
    D.poly([X(166, 387), X(352, 387), X(352, 387, DEEP), X(166, 387, DEEP)], SAND3, .8)                              # its deck: the high part over the wheels, the low part
    D.poly([X(352, 417), X(674, 417), X(674, 417, DEEP), X(352, 417, DEEP)], SAND3, .8)
    arch = lambda cx: [(cx + 35 * math.cos(g), 430 + 35 * math.sin(g)) for g in np.linspace(math.pi, 2 * math.pi, 13)]     # noqa: E731
    for cx in (208, 288):
        S([(cx - 34, 400), (cx + 34, 400), (cx + 34, 440), (cx - 34, 440)], BLACK, 0)
        ring(cx, 430, 28.5, TYRE)
        if D.fine:
            ring(cx, 430, 24, TYRE, .4)
        ring(cx, 430, 18, RIM, .7)
        ring(cx, 430, 13.5, mix(RIM, HUB, .35), .5)
        for i in range(8):
            g = 2 * math.pi * i / 8 + .2
            ring(cx + 9.6 * math.cos(g), 430 + 9.6 * math.sin(g), 1.5, BLACK, 0, 6)
        ring(cx, 430, 5, HUB, .6)
    S([(166, 387), (352, 387), (352, 434), (326, 434)] + [(323, 430)] + arch(288)[::-1][0:] + arch(208)[::-1] + [(170, 430), (166, 430)], SAND, .8)      # the frame, cut away over each wheel
    for cx in (208, 288):                                                                                      # mudguards
        o = [(cx + 38 * math.cos(g), 430 + 38 * math.sin(g)) for g in np.linspace(math.pi * 1.08, 1.92 * math.pi, 11)]
        i_ = [(cx + 34 * math.cos(g), 430 + 34 * math.sin(g)) for g in np.linspace(1.92 * math.pi, math.pi * 1.08, 11)]
        S(o + i_, SAND2, .6)
    S([(352, 417), (674, 417), (682, 424), (682, 437), (352, 437)], SAND, .8)
    for a, b in ((193, 209), (272, 288), (368, 386)):                                                             # red and white reflecting strips
        y = 391 if a < 350 else 425
        S([(a, y), (b, y), (b, y + 5), (a, y + 5)], RED, .4), S([(b, y), (b + 11, y), (b + 11, y + 5), (b, y + 5)], WHITE, .4)
    for a in (174, 181):
        ring(a, 394, 2.6, RED, .5, 10)
    for cx, w in ((345, 13), (566, 12), (664, 10)):                                                                # its legs, let down, each on its foot
        S([(cx - w / 2, 396 if cx < 400 else 420), (cx + w / 2, 396 if cx < 400 else 420), (cx + w / 2, 440), (cx - w / 2, 440)], GREY2, .7)
        S([(cx - 3, 440), (cx + 3, 440), (cx + 3, 454), (cx - 3, 454)], GREY, .6)
        S([(cx - 18, 454), (cx + 18, 454), (cx + 18, 458), (cx - 18, 458)], DARK, .7)
    S([(420, 426), (506, 426), (506, 441), (492, 444), (492, 458), (432, 458), (432, 444), (420, 441)], GREY, .7)          # the folded steps and tool tray under it
    for px in range(430, 500, 9):
        D.line([X(px, 429), X(px, 441)], .5), D.line([X(px + 4, 446), X(px + 4, 457)], .5)
    S([(390, 440), (416, 440), (416, 454), (390, 454)], GREEN2, .6), S([(509, 440), (530, 440), (530, 454), (509, 454)], GREEN2, .6)   # ammunition boxes stood by it

    # the generator, dark green, in two boxes, with its doors, louvres, plate and lamps
    block(322, 297, 350, 387, .25, DEEP, GREEN2, GREEN3)
    block(172, 290, 322, 387, .12, DEEP, GREEN, GREEN3)
    d = .12
    for q in ([(176, 300), (206, 296), (222, 312), (212, 334), (190, 340), (176, 330)], [(236, 330), (262, 318), (290, 332), (284, 356), (252, 364), (234, 350)], [(292, 364), (318, 352), (318, 384), (286, 384)], [(178, 362), (206, 356), (214, 384), (178, 384)]):
        S(q, GREEN2, 0, d)                                                                                     # its painted blotches
    D.line([X(247, 290, d), X(247, 387, d)], .7), D.line([X(172, 296, d), X(322, 296, d)], .5)
    for i in range(6):
        D.line([X(184, 344 + i * 5, d), X(236, 344 + i * 5, d)], .8)
    S([(290, 311), (308, 311), (308, 329), (290, 329)], GREEN3, .6, d), D.line([X(293, 316, d), X(305, 316, d)], .5), D.line([X(293, 321, d), X(305, 321, d)], .5)
    D.line([X(256, 334, d), X(256, 346, d), X(261, 346, d)], 1.)
    for a in (173, 303):
        S([(a, 285), (a + 8, 285), (a + 8, 291), (a, 291)], AMBER, .5, d)
    for px in (190, 210, 262, 300):                                                                            # eyes to lift it by
        D.line([X(px, 290, .5), X(px + 2, 286, .5), X(px + 5, 286, .5), X(px + 7, 290, .5)], .8)
    for k in range(3):                                                                                       # cables across to the gun's box
        q = [X(350, 372 + k * 4, .4), X(362, 384 + k * 5, .3), X(376, 388 + k * 4, .3), X(389, 380 + k * 5, .35)]
        B.poly(D.P.a, D.V.xy(q), None, B.LINE * 1.5, BLACK, False)

    # the two cabinets behind the gun
    block(548, 327, 598, 412, .3, DEEP, SAND, SAND3)
    block(600, 332, 628, 412, .55, DEEP, SAND2, SAND3)
    D.line([X(573, 327, .3), X(573, 412, .3)], .7)
    for y in (340, 368, 396):
        D.line([X(546, y, .3), X(551, y, .3)], 1.3), D.line([X(596, y, .3), X(601, y, .3)], 1.3)
    D.line([X(569, 366, .3), X(569, 376, .3)], 1.2)
    for i in range(5):
        D.line([X(579, 340 + i * 4, .3), X(593, 340 + i * 4, .3)], .6), D.line([X(606, 346 + i * 4, .55), X(622, 346 + i * 4, .55)], .6)
    # the big box under the gun: bolted panels, lifting lugs, handles
    block(388, 358, 538, 417, .08, DEEP, SAND, SAND3)
    D.line([X(466, 358, .08), X(466, 417, .08)], .7)
    S([(396, 365), (460, 365), (460, 411), (396, 411)], SAND3, .6, .08), S([(472, 365), (530, 365), (530, 411), (472, 411)], SAND3, .6, .08)
    for px in list(range(400, 460, 11)) + list(range(477, 530, 11)):
        for y in (369, 407):
            D.line([X(px, y, .08), X(px + 1.6, y, .08)], 1.1)
    for px in (412, 440, 486, 514):
        D.line([X(px, 386, .08), X(px, 382, .08), X(px + 8, 382, .08), X(px + 8, 386, .08)], .9)
    for px in (400, 462, 526):
        S([(px - 3, 353), (px + 3, 353), (px + 3, 360), (px - 3, 360)], GREY2, .6, .08)
    for px, y in ((612, 0), (632, 0)):                                                                            # a ladder leaning on the deck
        q = [X(px - 5, 458), X(px, 412)]
        B.poly(D.P.a, D.V.xy(q), None, B.LINE * 1.9, GREY2, False)
    for y in (420, 429, 438, 447):
        B.poly(D.P.a, D.V.xy([X(612 - (y - 412) * .11, y), X(632 - (y - 412) * .11, y)]), None, B.LINE * 1.5, GREY2, False)


def mix(a, b, f):
    return tuple(int(round(p + (q - p) * f)) for p, q in zip(a, b))


def turntable(D, at):
    x, z = at[0] + MID[0], at[1] + MID[1]
    put = lambda q: np.array([x, 0., z]) + np.asarray(q, float).reshape(-1, 3)                                     # noqa: E731
    ax = ((1, 0, 0), (0, 0, .66))                                                                              # (the picture shows about two thirds of its width, like the trailer's)
    for y0, y1, r, c, top in ((1.78, 1.93, 1.18, BLACK, None), (1.92, 2.12, 1.30, SAND2, SAND3), (2.12, 2.30, 1.06, SAND, SAND3)):
        g = np.linspace(0, 2 * math.pi, 33)[:-1]
        R = lambda y: put([(r * math.cos(q), y, r * .66 * math.sin(q)) for q in g])                                   # noqa: E731,B023
        import cv2
        B.poly(D.P.a, cv2.convexHull(D.V.xy(np.r_[R(y0), R(y1)]).astype(np.float32)).reshape(-1, 2), c, B.LINE * .8)
        if top:
            D.poly(R(y1), top, .7)
    for i in range(15):                                                                                       # its ring of bolts
        q = math.pi * (1.06 + .88 * i / 14)
        p = put([(1.30 * math.cos(q), 2.02, .858 * math.sin(q))])[0]
        D.line([p, p + [.03, 0, 0]], 1.2)
    D.poly(put([(-.62, 1.96, -.77), (-.46, 1.96, -.81), (-.46, 2.07, -.81), (-.62, 2.07, -.77)]), (228, 184, 60), .5)          # a yellow warning label, blank


def gun(P, V, at, lean, firing, t, spin=None):
    fine = float(V.at((at[0], 1., at[1]))[2]) > 24 * V.k
    D = Draw(P, V, fine)
    M = Mount(at, lean)
    trailer(D, *at)
    turntable(D, at)
    mount(D, M, firing, t, t * 7.3 if spin is None else spin)
    if firing:                                                                                               # the flash: a fresh torn tongue each drawing, now long, now short
        r = random.Random(int(t * 12 + .5) * 7 + 1)
        a, b = V.xy(M.tilted([(2.18, 0, 0), (3.18, 0, 0)]))
        d, n = b - a, np.array([-(b - a)[1], (b - a)[0]])
        L = r.choice((.55, .8, 1.05, 1.3))
        q = lambda u, v: a + d * u + n * v                                                                       # noqa: E731
        B.poly(P.a, [q(0, -.11), q(.16 * L, -.25 * r.uniform(.7, 1.3)), q(.42 * L, -.12), q(.62 * L, -.17 * r.uniform(.5, 1.2)), q(L, r.uniform(-.06, .06)), q(.55 * L, .10), q(.36 * L, .22 * r.uniform(.6, 1.3)), q(.14 * L, .2), q(0, .11)],
               (238, 140, 52), B.LINE * .7)
        B.poly(P.a, [q(.02, -.07), q(.3 * L, -.06), q(.62 * L, 0), q(.3 * L, .07), q(.02, .07)], (255, 226, 150), 0)
