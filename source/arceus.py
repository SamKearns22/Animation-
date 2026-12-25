#!/usr/bin/env python3
"""MAP  arceus: ARCEUS as a flat jointed drawing, side on (Christmas Preach practice, 25 Dec 2026). Every shape is traced from Sam's picture (references/christmas-preach/sam-4-arceus-design.jpg), its dots
kept as they were (left-facing, y down), then hung on joints and laid on the same page, with the same pen, as the flat people (blocks_flat.Sheet).

  draw(S, p, front=None) ........ one drawing. p: a pose (pose()). S: a blocks_flat.Sheet. Returns the places things are tied to or come out of: see spots
  pose(**k) ..................... a pose, metres and degrees; everything left out is him standing still:
      x, y ...................... his hips: across the picture, and how far above (+) or below their standing height
      face ...................... 'left' | 'right'
      pitch ..................... the whole body tipped, + front up (rearing about 50)
      neck, head ................ + back and up, - down; the neck bends along its length
      crest, tail ............... the long crest and the tail swept up (+) or down (-)
      jaw ....................... degrees the mouth is open (0 to 22)
      turn ...................... 1 looks where he faces, 0 straight at us, -1 back over his shoulder
      nf, ff, nh, fh ............ the hooves (near or far, front or hind): ('on', x, h) the tip AT that place of the picture, or ('air', upper, lower) the two bones' lean in degrees from hanging straight down, + forward
  stand_at(x, face) ............. where the four hooves stand under hips at x. A planted hoof is one that keeps the same ('on', x, 0): it cannot slide
  spots(p) ...................... {name: (x, y)}: neck (the front of the noose), wheel_low, wheel_back, wheel_top, girth, eye, mouth, chest, hips, middle, and each hoof
  noose(S, p), hitch(S, p, name). a rope's loop round the neck, and its wraps round the wheel at one of those places (after draw)
  LATE .......................... what a pose asked for and could not have (a hoof out of reach), in words, as it is drawn

3.2 m from the ground to the tip of his crest, standing (his size in the games). Side on only; a head straight at us exists for the turn, not for a close-up.
    python3 source/arceus.py sheet OUT.jpg          the poses beside Sam's picture
"""
import math
import os
import sys

import cv2
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import blocks_flat as FL                 # noqa: E402

GROUND, TALL = 620., 3.2                 # the picture's row the hooves stand on; metres to the crest's tip
K = TALL / (GROUND - 5.)                 # metres a dot of Sam's picture
WHITE, DARK, GOLD, GREEN, RED, EYE = (240, 240, 237), (78, 76, 82), (218, 176, 66), (62, 160, 84), (206, 52, 50), (30, 26, 28)
ROPE = (188, 164, 122)
HIP = np.array([300., 380.])
LATE = []
rad = math.radians


# ------------------------------------------------------------------------------------------------ outlines: dots of Sam's picture, 'c' a sharp corner, the rest rounded through
def curve(pts, closed=True, step=2.5):
    """A line through the dots, smooth except at the corners."""
    P = [np.array(p[:2], float) for p in pts]
    c = [len(p) > 2 for p in pts]
    if closed:
        i = c.index(True) if True in c else 0
        P, c = P[i:] + P[:i], c[i:] + c[:i]
        P, c = P + [P[0]], c + [c[0]]
    out, n = [], len(P)
    for i in range(n - 1):
        a, b = P[i], P[i + 1]
        p = (2 * a - b if c[i] or not closed and i == 0 else P[i - 1]) if i else (2 * a - b if c[0] or not closed else P[-2])
        q = 2 * b - a if c[i + 1] or not closed and i == n - 2 else P[i + 2] if i + 2 < n else P[1]
        t = np.cumsum([0] + [max(1e-3, np.linalg.norm(v - u)) ** .5 for u, v in ((p, a), (a, b), (b, q))])
        m = max(2, int(np.linalg.norm(b - a) / step))
        s = (t[1] + (t[2] - t[1]) * np.arange(m) / m)[:, None]
        A1, A2, A3 = (((t[j + 1] - s) * u + (s - t[j]) * v) / (t[j + 1] - t[j]) for j, (u, v) in enumerate(((p, a), (a, b), (b, q))))
        B1, B2 = ((t[2] - s) * A1 + (s - t[0]) * A2) / (t[2] - t[0]), ((t[3] - s) * A2 + (s - t[1]) * A3) / (t[3] - t[1])
        out.append(((t[2] - s) * B1 + (s - t[1]) * B2) / (t[2] - t[1]))
    return np.vstack(out + ([] if closed else [P[-1][None]]))


C = 'c'
SHAPES = dict(
    # the head: one white helmet, its dark face, the gold stripe
    helmet=[(98, 175, C), (95, 158), (99, 141), (107, 129), (121, 117), (143, 107), (158, 102), (163, 118), (162, 152), (158, 175), (149, 190, C), (136, 191), (122, 195), (107, 202, C), (112, 186)],
    face=[(97, 174, C), (119, 163), (142, 149, C), (142, 163), (136, 181), (124, 187), (113, 190, C), (111, 183)],
    stripe=[(99, 140, C), (92, 151), (87, 166), (88, 175), (92, 178), (97, 175, C), (96, 160), (99, 149)],
    ear=[(139, 128), (143, 104), (149, 73, C), (155, 90), (159, 108), (157, 124), (149, 132)],
    ear2=[(106, 130, C), (106, 108), (109, 81, C), (116, 98), (125, 113, C)],
    crest=[(140, 108), (165, 99), (190, 88), (203, 68), (215, 42), (235, 22), (270, 9), (308, 4), (332, 8, C), (300, 14), (270, 24), (250, 39), (239, 57), (232, 76), (218, 94), (196, 110), (162, 134), (145, 130)],
    crest2=[(332, 8, C), (302, 17), (276, 28), (256, 46), (244, 70), (236, 97), (225, 118), (203, 143), (180, 163), (158, 174, C), (150, 150), (155, 130), (190, 108), (214, 92), (228, 74), (236, 54), (250, 34), (276, 18)],
    # the neck, its throat, the points down it
    neck=[(138, 180), (141, 199), (127, 219), (117, 239), (112, 262), (112, 275), (100, 298), (88, 330), (86, 362), (190, 362), (183, 314, C), (174, 305), (170, 291), (174, 281, C), (182, 274), (196, 266, C),
          (184, 259), (173, 250), (175, 241), (190, 234), (214, 226, C), (195, 211), (182, 195), (182, 176), (192, 150), (165, 140)],
    throat=[(148, 249, C), (133, 266), (117, 282, C), (112, 276), (99, 299), (87, 332), (84, 366), (123, 366), (125, 322), (134, 285)],
    points=[(141, 203, C), (128, 211), (111, 219, C), (116, 228), (121, 240, C), (111, 256), (99, 264, C), (105, 272), (112, 285, C), (150, 260)],
    # the body
    barrel=[(92, 384), (86, 360), (92, 340), (112, 328), (142, 321), (172, 313), (200, 310), (226, 313), (249, 322), (263, 339), (266, 359), (262, 381), (256, 398), (240, 412), (216, 419), (195, 416), (178, 405),
            (158, 396), (128, 390), (106, 392)],
    chest2=[(94, 380), (100, 397), (122, 401), (150, 404), (178, 402), (170, 385), (120, 372)],
    haunch=[(236, 330), (262, 326), (290, 325), (318, 327), (336, 342), (344, 366), (336, 396), (314, 418), (288, 428), (262, 420), (240, 400)],
    belly=[(200, 408), (240, 398), (292, 408), (300, 426), (276, 440), (252, 462), (240, 465), (226, 446)],
    tail=[(290, 336), (322, 324), (355, 327), (382, 325), (407, 313), (432, 301), (456, 297), (475, 300, C), (448, 311), (428, 327), (412, 344), (394, 352), (360, 353), (326, 366), (295, 360)],
    tail2=[(475, 300, C), (451, 314), (433, 331), (418, 350), (402, 365), (374, 377), (346, 377), (318, 370), (318, 356), (358, 348), (392, 347), (409, 339), (425, 322), (446, 307)],
    # the wheel, the half beyond him and the half nearer us
    far_top=[(219, 278), (209, 292), (196, 314), (196, 330), (250, 330), (246, 312), (242, 283), (260, 267), (279, 249, C), (270, 245), (254, 251), (239, 261), (231, 236), (224, 216, C), (220, 240), (219, 260)],
    far_low=[(156, 396), (158, 422), (154, 444), (141, 470), (128, 492, C), (142, 484), (157, 476), (165, 492), (182, 502, C), (177, 480), (179, 456), (196, 437), (222, 418), (222, 396), (205, 412), (180, 431), (179, 396)],
    near=[(208, 349, C), (228, 349), (250, 358), (265, 361, C), (262, 342), (250, 327), (222, 312, C), (246, 316), (262, 330), (270, 338, C), (294, 311), (314, 291), (318, 270), (313, 242, C), (328, 251), (339, 269, C),
          (364, 251), (399, 231, C), (384, 254), (360, 277), (342, 298), (338, 330), (336, 358), (325, 386), (318, 412), (310, 432), (295, 446), (281, 464), (279, 492), (283, 528), (281, 557, C), (272, 540), (264, 514),
          (257, 494, C), (238, 505), (220, 511), (213, 508, C), (226, 494), (243, 480), (253, 464), (248, 444), (242, 418), (254, 398), (262, 380, C), (244, 372), (224, 361)],
    hole=[(276, 354, C), (300, 326), (317, 314, C), (315, 338), (311, 360), (305, 386), (299, 408), (288, 426), (270, 445, C), (263, 424), (261, 406), (269, 386), (275, 368)],   # what shows through the near half
    # the legs: upper and lower, front and hind
    front_low=[(127, 356, C), (108, 361), (88, 362), (68, 354), (54, 362), (46, 385), (49, 408), (39, 446), (25, 490), (16, 515), (19, 523), (29, 518), (39, 501), (56, 479), (75, 458), (89, 440), (92, 421), (91, 402), (99, 388), (115, 373)],
    front_gold=[(53, 407, C), (39, 446), (25, 490), (16, 515), (19, 523), (29, 518), (39, 500, C), (36, 492), (41, 468), (49, 436)],
    thigh=[(266, 352), (300, 332), (330, 350), (349, 383, C), (334, 405), (326, 426), (334, 452), (330, 474), (312, 486), (298, 478), (286, 456), (268, 430), (256, 395)],
    hind_low=[(368, 443, C), (350, 447), (334, 452), (318, 446), (298, 452), (292, 468), (307, 494), (309, 520), (310, 543), (299, 566), (285, 592), (271, 616), (259, 632), (263, 638), (280, 631), (291, 614), (310, 594),
              (331, 574), (347, 546), (348, 520), (347, 498), (356, 470)],
    hind_gold=[(310, 542, C), (299, 566), (285, 592), (271, 616), (259, 632), (263, 638), (280, 631), (291, 613, C), (293, 598), (300, 574)])
# straight upper front leg: along the bone 0 to 1, and dots to its front (-) or back (+)
FRONT_UP = [(-.10, -26), (.12, -33), (.42, -31), (.75, -25), (1.03, -25, 'c'), (1.12, -4), (1.08, 12), (.92, 22), (.65, 25), (.35, 32), (.05, 33), (-.12, 20)]
GEMS = [('far_top', (229, 279), (4.6, 11), -4), ('far_low', (165, 451), (5.5, 11), 42), ('near', (328, 287), (6.5, 13), 58), ('near', (262, 474), (6, 14), -8)]
OUT = {n: curve(p) for n, p in SHAPES.items()}
LINES = dict(throat=[[(133, 270), (118, 304), (108, 362)], [(140, 266), (126, 306), (117, 362)]], crest2=[[(158, 150), (196, 124), (226, 100), (240, 66)]], tail2=[[(330, 364), (374, 362), (404, 354), (428, 332)]],
             face=[[(110, 180), (124, 178), (136, 174)]], neck=[[(154, 208), (154, 222)]], ear=[[(142, 124), (137, 138), (130, 149)]])
S0, SHLEN = np.array([118., 362.]), 108.                                         # the shoulder; the upper front leg's length
KN, TOE = np.array([68., 368.]), np.array([18., 522.])                            # the front knee and hoof tip, as traced
HK, HTOE = np.array([328., 455.]), np.array([261., 637.])                         # the hock and hind hoof tip
L1, L2, H1, H2 = SHLEN, float(np.linalg.norm(TOE - KN)), float(np.linalg.norm(HK - HIP)), float(np.linalg.norm(HTOE - HK))
FAR_FRONT, FAR_HIND = np.array([10., -3.]), np.array([-26., -4.])                 # the far legs' roots, beside the near ones


def rot(P, a, c=(0, 0), to=None):
    """Turned a degrees (+ his front goes up) about c, which comes to `to`."""
    c = np.asarray(c, float)
    q, ca, sa = np.asarray(P, float) - c, math.cos(rad(a)), math.sin(rad(a))
    return np.stack([q[..., 0] * ca - q[..., 1] * sa, q[..., 0] * sa + q[..., 1] * ca], -1) + (c if to is None else np.asarray(to, float))


class Bone:
    """A long soft part (neck, crest, tail): dots keep their place beside a middle line, and go with it as it bends, so nothing ever parts at a joint."""

    def __init__(self, pts, n=48):
        q = curve(pts, closed=False, step=1.)
        L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))]
        self.u = np.linspace(0, 1, n)
        self.p = np.stack([np.interp(self.u * L[-1], L, q[:, i]) for i in (0, 1)], 1)
        d = np.gradient(self.p, axis=0)
        self.a = np.unwrap(np.arctan2(d[:, 1], d[:, 0]))

    def bind(self, P):
        P = np.asarray(P, float)
        i = np.argmin(((P[:, None] - self.p[None]) ** 2).sum(-1), 1)
        q, c, s = P - self.p[i], np.cos(self.a[i]), np.sin(self.a[i])
        return i, q[:, 0] * c + q[:, 1] * s, -q[:, 0] * s + q[:, 1] * c

    def bend(self, base, a0, extra):
        """Its line with the root at `base`, turned a0 degrees and `extra` more (degrees, at each part of it)."""
        a = self.a + np.radians(a0 + extra)
        m = (a[1:] + a[:-1]) / 2
        st = np.linalg.norm(np.diff(self.p, axis=0), axis=1)
        self.q = np.vstack([np.asarray(base, float)[None], np.asarray(base, float) + np.cumsum(np.stack([np.cos(m), np.sin(m)], 1) * st[:, None], 0)])
        self.b = a
        return self

    def put(self, P):
        i, f, n = self.bind(P)
        c, s = np.cos(self.b[i]), np.sin(self.b[i])
        return self.q[i] + np.stack([f * c - n * s, f * s + n * c], 1)


SPINES = dict(neck=[(138, 352), (142, 290), (152, 230), (162, 165)], crest=[(150, 128), (190, 112), (216, 88), (232, 58), (256, 34), (290, 17), (331, 8)], tail=[(292, 348), (330, 350), (380, 347), (412, 334), (440, 312), (474, 300)])
NECK, CREST, TAIL = (Bone(SPINES[n]) for n in ('neck', 'crest', 'tail'))
HEAD_AT = np.array([160., 172.])                                                  # where the skull sits on the neck
smooth = lambda u: u * u * (3 - 2 * u)


# ------------------------------------------------------------------------------------------------ poses
def stand_at(x=0., face='left'):
    f = -1 if face == 'left' else 1
    g = lambda px: x - f * (px - HIP[0]) * K
    return dict(nf=('on', g(92), 0.), ff=('on', g(128), 0.), nh=('on', g(292), 0.), fh=('on', g(238), 0.))


def pose(**k):
    p = dict(x=0., y=0., face='left', pitch=0., neck=0., head=0., crest=0., tail=0., jaw=0., turn=1.)
    p.update({n: v for n, v in k.items() if v is not None})
    for n, v in stand_at(p['x'], p['face']).items():
        p.setdefault(n, v)
    return p


def _two(a, e, l1, l2, side):
    """The middle joint between a and e, on one side of the line, and the end it really reaches."""
    d = e - a
    n = float(np.linalg.norm(d)) + 1e-9
    m = float(np.clip(n, abs(l1 - l2) + 1., l1 + l2 - .5))
    u = d / n
    c = (l1 * l1 + m * m - l2 * l2) / (2 * l1 * m)
    h = l1 * math.sqrt(max(0., 1 - c * c))
    return a + u * l1 * c + np.array([-u[1], u[0]]) * side * h, a + u * m, n - m


class Rig:
    """Every joint of one pose, in dots of Sam's picture (left-facing); world() takes them to the page's metres."""

    def __init__(self, p):
        self.p, self.f = p, 1. if p['face'] == 'left' else -1.
        self.hip = np.array([HIP[0], HIP[1] - p['y'] / K])
        self.body = lambda P: rot(P, p['pitch'], HIP, self.hip)
        a = p['pitch']
        NECK.bend(self.body(NECK.p[0]), a, p['neck'] * smooth(NECK.u ** .8))
        self.neck = NECK.put
        self.ha = a + p['neck'] + p['head']
        self.hat = self.neck(HEAD_AT[None])[0]
        self.head = lambda P: rot(P, self.ha, HEAD_AT, self.hat)
        self.leg = {}
        for n, root, l1, l2, side, off in (('nf', S0, L1, L2, 1, (0, 0)), ('ff', S0, L1, L2, 1, FAR_FRONT), ('nh', HIP, H1, H2, -1, (0, 0)), ('fh', HIP, H1, H2, -1, FAR_HIND)):
            r = self.body(root + off)
            w = p[n]
            if w[0] == 'on':
                e = self.local(w[1:3])
                j, got, miss = _two(r, e, l1, l2, side)
                if miss > 2.:
                    LATE.append(f'{n}: a hoof {miss * K:.2f} m out of reach')
            else:
                j = r + l1 * np.array([-math.sin(rad(w[1])), math.cos(rad(w[1]))])
                got = j + l2 * np.array([-math.sin(rad(w[2])), math.cos(rad(w[2]))])
            self.leg[n] = (r, j, got)

    def world(self, P):
        P = np.asarray(P, float)
        return np.stack([self.p['x'] + self.f * (P[..., 0] - HIP[0]) * K, (GROUND - P[..., 1]) * K], -1)

    def local(self, w):
        return np.array([HIP[0] + self.f * (w[0] - self.p['x']) / K, GROUND - w[1] / K])

    def turned(self, P):
        """The head's dots as he looks round: narrowed about the neck, then drawn the other way (`turn`)."""
        t = self.p['turn']
        if t >= .75:
            return self.head(P)
        w = (.70 if abs(t) < .75 else 1.) * (1 if t > 0 else -1)
        q = np.asarray(P, float) - (128., 0)                              # the head turns about its own middle, which stays over the neck
        q = q * [w, 1] + (128. + 22 * (1 - abs(t)) + (34 if t < 0 else 0), 0)
        return rot(q, self.p['pitch'] * .3 + (self.p['neck'] + self.p['head']) * (1 if t > 0 else -1) * .8, HEAD_AT, self.hat)


def _along(P, a, b, ra, rb):
    """A traced piece whose own joints are ra and rb, laid with ra at a and turned to point at b."""
    t = math.atan2(*(b - a)[::-1]) - math.atan2(*(rb - ra)[::-1])
    return rot(P, math.degrees(t), ra, a)


# ------------------------------------------------------------------------------------------------ drawing
def draw(S, p, over=None):
    """over: {'neck': fn(S, rig), 'wheel': fn, 'legs': fn}: drawn straight after that part, under what comes later."""
    R = Rig(p)
    W = R.world
    over = over or {}

    def shape(P, col, hide=None, w=1.):
        S.shape(S.poly(W(P)), col, w, hide=None if hide is None else S.poly(W(hide)), soft=.9 * S.ss)

    def pen(P, w=.8, clip=None):
        S.stroke(S.pt(W(P)), w, clip=clip)

    def lines(name, put):
        for q in LINES.get(name, ()):
            pen(put(curve(q, closed=False)))

    def gem(at, r, a, put):
        t = np.linspace(0, 2 * math.pi, 40, endpoint=False)
        shape(put(rot(np.stack([r[0] * np.cos(t), r[1] * np.sin(t)], 1), a) + at), GREEN)

    def low(part, gold, up, j, e, k0, e0, crease):
        """A lower leg grows out of the upper one: no line where they join but the crease under the point at its back."""
        shape(_along(OUT[part], j, e, k0, e0), WHITE, hide=up)
        shape(_along(OUT[gold], j, e, k0, e0), GOLD)
        pen(_along(curve(crease, closed=False), j, e, k0, e0), 1., clip=S.poly(W(np.vstack([up]))))

    def front(n):
        r, j, e = R.leg[n]
        u = (j - r) / np.linalg.norm(j - r)
        side = np.array([-u[1], u[0]]) * -1                               # towards his back
        up = curve([(*(r + u * q[0] * L1 + side * q[1]), *q[2:]) for q in FRONT_UP])
        m = S.poly(W(up))
        S.shape(m, WHITE, hide=S.poly(W(R.body(OUT['barrel']))) & S.disc(W(r + u * 8), 50 * K), soft=.9 * S.ss)
        low('front_low', 'front_gold', up, j, e, KN, TOE, [(127, 356), (106, 361), (88, 366), (76, 376)])

    def hind(n):
        r, j, e = R.leg[n]
        th = _along(OUT['thigh'], r, j, HIP, HK)
        S.shape(S.poly(W(th)), WHITE, hide=S.poly(W(R.body(OUT['haunch']))) & S.disc(W(r + (0, 4)), 62 * K) if n == 'nh' else None, soft=.9 * S.ss)
        low('hind_low', 'hind_gold', th, j, e, HK, HTOE, [(362, 446), (348, 450), (338, 460)])

    TAIL.bend(R.body(TAIL.p[0]), p['pitch'], p['tail'] * TAIL.u ** 1.2)
    shape(R.body(OUT['far_top']), GOLD)
    gem(*GEMS[0][1:], R.body)
    shape(R.body(OUT['far_low']), GOLD)
    gem(*GEMS[1][1:], R.body)
    hind('fh')
    front('ff')
    for n, c in (('tail2', DARK), ('tail', WHITE)):
        shape(TAIL.put(OUT[n]), c)
        lines(n, TAIL.put)
    shape(R.body(OUT['belly']), DARK)
    shape(R.body(OUT['haunch']), WHITE)
    hind('nh')
    shape(R.body(OUT['chest2']), DARK)
    _head(S, R, shape, lines, back=True)
    shape(R.neck(OUT['points']), WHITE)
    shape(R.neck(OUT['neck']), WHITE)
    lines('neck', R.neck)
    shape(R.neck(OUT['throat']), DARK)
    lines('throat', R.neck)
    if over.get('neck'):
        over['neck'](S, R)
    shape(R.body(OUT['barrel']), WHITE)
    m = S.poly(W(R.body(OUT['near']))) & ~S.poly(W(R.body(OUT['hole'])))
    ring(S, m, GOLD)
    for g in GEMS[2:]:
        gem(*g[1:], R.body)
    if over.get('wheel'):
        over['wheel'](S, R)
    front('nf')
    if over.get('legs'):
        over['legs'](S, R)
    _head(S, R, shape, lines)
    return spots(p, R)


def ring(S, m, col):
    """A shape with a hole through it, its line round both edges (Sheet.shape would fill the hole)."""
    cs, _ = cv2.findContours(m, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
    S._ink(cv2.GaussianBlur(m, (0, 0), .5 * S.ss), 0, 0, col)
    n = int(2.7 * S.ss)
    g = np.exp(-np.arange(-n, n + 1) ** 2 / (2 * (.9 * S.ss) ** 2))
    for c in cs:
        c = c[:, 0].astype(np.float32) + .5
        if len(c) < 24:
            continue
        e = np.vstack([c[-n:], c, c[:n]])
        S.stroke(np.stack([np.convolve(e[:, i], g / g.sum(), 'valid') for i in (0, 1)], 1), 1., closed=True)


def _head(S, R, shape, lines, back=False):
    p, t = R.p, R.p['turn']
    side = 1 if t > 0 else -1
    base = R.turned(CREST.p[0][None])[0]
    ha = R.ha if t >= .75 else p['pitch'] * .3 + (p['neck'] + p['head']) * side * .8
    if back:                                                              # the crest goes behind the neck when he looks over his shoulder or at us
        if t >= .75:
            return
    if (t < .75) == back:
        CREST.bend((0, 0), 0., p['crest'] * CREST.u ** 1.1)
        w = 1. if abs(t) >= .75 else max(.34, abs(t))
        for n, c in (('crest2', DARK), ('crest', WHITE)):
            q = CREST.put(OUT[n]) * [side * w, 1.]
            shape(rot(q, ha * 1., (0, 0), base), c)
            if w == 1. and side == 1:
                for ln in LINES.get(n, ()):
                    S.stroke(S.pt(R.world(rot(CREST.put(curve(ln, closed=False)), ha, (0, 0), base))), .8)
        if back:
            return
    if abs(t) < .30:
        return _front_head(S, R, shape)
    put = R.turned
    j = p['jaw']

    def jawed(P):
        """The chin goes down about the hinge at the back of the jaw; the plate above stays."""
        P = np.array(P, float)
        hinge = np.array([146., 178.])
        w = np.clip((P[:, 1] - np.interp(P[:, 0], [97, 119, 142, 165], [178, 176, 172, 168])) / 9., 0, 1) * np.clip((150 - P[:, 0]) / 14., 0, 1)
        q = rot(P, -j, hinge)
        return P + (q - P) * w[:, None]
    shape(put(OUT['ear2']), WHITE)
    shape(put(jawed(OUT['helmet'])), WHITE)
    shape(put(jawed(OUT['face'])), DARK)
    ell = lambda c, a, b, r=0: rot(np.stack([a * np.cos(np.linspace(0, 6.283, 36)[:-1]), b * np.sin(np.linspace(0, 6.283, 36)[:-1])], 1), r) + c
    m = S.poly(R.world(put(jawed(OUT['face']))))
    for P, c in ((ell((126.5, 165), 9.5, 6.4, -24), GREEN), (ell((132, 177), 5, 5.4), GREEN), (ell((124.5, 165.5), 5.4, 3.9, -24), RED), (ell((123.5, 166), 1.9, 2.4), EYE)):
        S.shape(S.poly(R.world(put(P))), c, .7, clip=m, soft=.7 * S.ss)
    S.stroke(S.pt(R.world(put(curve([(97, 174), (119, 163), (142, 149)], closed=False)))), 1.5)      # the brow over the eye
    shape(put(OUT['stripe']), GOLD)
    e = put(OUT['ear'])
    shape(e, WHITE, hide=put([(120, 118), (170, 118), (170, 150), (120, 150)]))
    lines('ear', put)


def _front_head(S, R, shape):
    """The head straight at us, for the middle of a turn."""
    p = R.p
    put = lambda P: rot(np.asarray(P, float) + (160 - 0, 150), p['pitch'] * .3, HEAD_AT, R.hat)
    for s in (-1, 1):
        shape(put(curve([(s * 12, -34), (s * 30, -80, C), (s * 34, -44), (s * 34, -14), (s * 20, -14)])), WHITE)
    shape(put(curve([(0, -46), (22, -36), (34, -10), (32, 18), (18, 40), (0, 52, C), (-18, 40), (-32, 18), (-34, -10), (-22, -36)])), WHITE)
    for s in (-1, 1):
        shape(put(curve([(s * 7, 16, C), (s * 29, -4, C), (s * 29, 12), (s * 18, 32), (s * 8, 36)])), DARK)
        shape(put(curve([(s * 14, 14), (s * 22, 8), (s * 23, 15), (s * 16, 20)])), GREEN)
        shape(put(curve([(s * 15.5, 14), (s * 20, 11), (s * 20.5, 15), (s * 16.5, 17.5)])), RED)
    shape(put(curve([(0, -34, C), (6, -8), (7, 14), (0, 22, C), (-7, 14), (-6, -8)])), GOLD)


# ------------------------------------------------------------------------------------------------ ropes on him
def spots(p, R=None):
    R = R or Rig(p)
    B = lambda x, y: tuple(R.world(R.body(np.array([[x, y]], float)))[0])
    N = lambda x, y: tuple(R.world(R.neck(np.array([[x, y]], float)))[0])
    out = dict(neck=N(103, 300), nape=N(171, 288), wheel_low=B(262, 470), wheel_back=B(331, 372), wheel_top=B(328, 290), girth=B(150, 396), chest=B(92, 360), hips=B(*HIP), middle=B(200, 365),
               eye=tuple(R.world(R.turned(np.array([[125., 165.]])))[0]), mouth=tuple(R.world(R.turned(np.array([[100., 184.]])))[0]))
    for n in ('nf', 'ff', 'nh', 'fh'):
        out[n] = tuple(R.world(R.leg[n][2]))
    return out


def _band(S, P, r, col=ROPE):
    S.shape(S.tube(P, np.full(len(P), r), end=True), col, soft=.8 * S.ss)


def _knot(S, c, r, col=ROPE):
    t = np.linspace(0, 2 * math.pi, 22, endpoint=False)
    q = np.array(c) + np.stack([np.cos(t) * r * (1 + .10 * np.sin(3 * t + 1)), np.sin(t) * r * (1 + .12 * np.cos(2 * t))], 1)
    S.shape(S.poly(q), col, soft=.8 * S.ss)
    S.line([q[3], np.array(c) + (0, -r * .1), q[13]], .8)


def noose(S, R, r=.024, col=ROPE):
    """Round the neck, low down: two turns that lie on it and bend with it, and the knot at the front."""
    for d in (0, 11):
        q = R.neck(curve([(103, 296 + d), (118, 304 + d), (142, 306 + d), (160, 300 + d), (171, 289 + d)], closed=False))
        _band(S, R.world(q), r, col)
    _knot(S, spots(R.p, R)['neck'], r * 2.1, col)


HITCH = dict(wheel_low=((248, 452), (290, 446)), wheel_back=((303, 372), (333, 380)), wheel_top=((300, 310), (318, 326)))


def hitch(S, R, name, r=.024, col=ROPE):
    """Three turns round the wheel's rim, and the knot."""
    a, b = (np.array(q, float) for q in HITCH[name])
    n = np.array([-(b - a)[1], (b - a)[0]])
    n /= np.linalg.norm(n)
    for i in (-1, 0, 1):
        q = np.array([a + n * i * 8.4, (a + b) / 2 + n * (i * 8.4 + 3), b + n * i * 8.4])
        _band(S, R.world(R.body(q)), r, col)
    _knot(S, spots(R.p, R)[name], r * 2.1, col)


# ------------------------------------------------------------------------------------------------ the sheet
def tile(p, w=620, h=760, at=(-.05, 1.72), tall=4.4, ropes=False, ss=3):
    S = FL.Sheet((w, h), at, h / tall, bg=(196, 196, 194), ss=ss)
    S.poly([(-9, 0), (9, 0), (9, -9), (-9, -9)])
    S.shape(S.poly([(-9, 0), (9, 0), (9, -9), (-9, -9)]), (176, 176, 173))
    del LATE[:]
    draw(S, p, dict(neck=noose, wheel=lambda S, R: hitch(S, R, 'wheel_back')) if ropes else None)
    for q in LATE:
        print('  ', q)
    return S.done()


POSES = dict(stand=pose(), drawn=pose(nf=('air', 88, 17), ff=('air', 84, -28), y=0.),
             strain=pose(x=.10, y=-.14, pitch=-4, neck=-22, head=-14, crest=-10, **{n: v for n, v in stand_at(0).items()}),
             rear=pose(x=.12, y=-.10, pitch=46, neck=-34, head=6, crest=-8, tail=-34, jaw=20, nf=('air', 96, 20), ff=('air', 66, -24), nh=('on', .02, 0), fh=('on', -.26, 0)),
             floating=pose(y=1.3, pitch=10, neck=6, crest=10, tail=8, nf=('air', 74, -6), ff=('air', 52, -34), nh=('air', -12, 24), fh=('air', 6, 34)),
             look=pose(turn=-1., neck=14, crest=0), half=pose(turn=.5), front=pose(turn=0.))


def sheet(out):
    from PIL import Image
    ref = Image.open(os.path.join(HERE, '..', 'references', 'christmas-preach', 'sam-4-arceus-design.jpg')).convert('RGB').resize((569, 760))
    ims = [np.array(ref)] + [tile(p, ropes=n in ('strain', 'rear'), at=(-.05, 1.72 + (1.2 if n == 'floating' else .12 if n == 'rear' else 0))) for n, p in POSES.items()]
    print(list(POSES))
    ims += [np.full((760, 620, 3), 255, np.uint8)] * (-len(ims) % 3)
    ims = [np.pad(i, ((0, 0), (0, 620 - i.shape[1]), (0, 0)), constant_values=255) for i in ims]
    Image.fromarray(np.vstack([np.hstack(ims[i:i + 3]) for i in range(0, len(ims), 3)])).save(out, quality=92)


if __name__ == '__main__':
    if len(sys.argv) > 2 and sys.argv[1] == 'sheet':
        sheet(sys.argv[2])
    else:
        print(__doc__)
