#!/usr/bin/env python3
"""MAP  blocks_corgi: a running corgi, flat, in the house line, seen from any side (Auld Lang Syne, 31 Dec 2026; Sam: "Add two corgis running around and chasing each other").

  corgi(S, way, t, coat, tilt=.5) .... one on a blocks_flat.Sheet, (0, 0) the floor under its middle, metres. way: where it is going, degrees (0: right of the picture, 90: away from us, 180: left, 270: at us);
                                       t: seconds, its gallop goes by it; coat: 'red' or 'dark'; tilt: how much the floor rises up the picture for each metre away (camera height / distance)
Real size: .30 m at the shoulder, .62 m long, no tail to speak of (a Pembroke).

    python3 source/blocks_corgi.py OUT.png      eight ways round
"""
import math
import os
import sys

import cv2
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import blocks_flat as FL                 # noqa: E402

COATS = dict(red=(214, 138, 66), dark=(150, 84, 44))
WHITE, INK, TONGUE, INNER, COLLAR = (246, 240, 226), (34, 26, 26), (214, 104, 108), (226, 166, 146), (52, 78, 150)
STRIDE = .36                             # seconds for one bound


def corgi(S, way, t, coat='red', tilt=.5):
    c, s = math.cos(math.radians(way)), math.sin(math.radians(way))
    col = COATS[coat]
    ph = 2 * math.pi * t / STRIDE
    up, rock = .035 * max(0., math.sin(ph)), .022 * math.sin(ph + 1.2)      # the bound, and the body rocking fore and aft
    g = np.linspace(0, 2 * np.pi, 41)[:-1]

    def at(a, b, h):
        """Ahead, to its left, up (metres) -> the sheet."""
        return np.array([a * c - b * s, h + tilt * (a * s + b * c)])

    def ball(a, b, h, r, sq=1.):
        return at(a, b, h) + r * np.c_[np.cos(g), sq * np.sin(g)]

    def hull(*q):
        return S.poly(cv2.convexHull(np.vstack(q).astype(np.float32))[:, 0].astype(float))
    # four short legs, the fore pair and the hind pair reaching and gathering, white socks
    legs = []
    for a0, b, k in ((.17, .055, 0.), (.17, -.055, .5), (-.17, .055, math.pi - .3), (-.17, -.055, math.pi + .3)):
        w = math.sin(ph + k)
        legs.append((a0 * s + b * c, at(a0, b, .15 + up), at(a0 + .115 * w, b, .026 + up * .8 + .05 * max(0., math.cos(ph + k)))))
    for _, top, foot in sorted(legs, key=lambda q: -q[0]):
        S.shape(S.tube([top, (top + foot) / 2, foot], np.array([.040, .034, .031])), col, .85)
        S.shape(S.tube([top + (foot - top) * .62, foot], np.array([.033, .033])) | S.disc(foot, .036), WHITE, .8)

    def neck(a, r):
        return S.tube([at(.13, 0, .235 + up + rock), at(.27, 0, .335 + up + rock * 1.5)], np.array([.092, .074]) * r) if a else None

    def body():
        chest, rump = ball(.15, 0, .215 + up + rock, .108), ball(-.17, 0, .205 + up - rock, .112)
        m = hull(chest, rump)
        if s <= .15:                                                        # its neck and body are one shape; seen from behind, the neck is beyond the back
            m = m | neck(1, 1.)
        S.shape(m, col, 1.)
        slim = cv2.erode(m, np.ones((3, 3), np.uint8), iterations=max(1, int(S.lw)))
        if s < .5:                                                          # the white bib, unless it runs away from us
            S.fill(slim & S.poly(ball(.235, 0, .155 + up + rock, .080)), WHITE)
        if s > -.5:                                                         # the white seat of its trousers, and a stub of a tail
            S.fill(slim & S.poly(ball(-.262, 0, .165 + up - rock, .066)), WHITE)
            if s > .2:
                S.shape(S.poly(ball(-.27, 0, .262 + up - rock, .026)), col, .7)

    def head():
        h = up + rock * 1.5
        n_ = neck(1, 1.)
        if s > .15:
            S.shape(n_, col, .9)
        q0, q1 = at(.13, 0, .235 + up + rock), at(.27, 0, .335 + h)
        S.shape(S.tube([q0 + (q1 - q0) * .62, q0 + (q1 - q0) * .80], np.array([.12, .12])) & n_, COLLAR, .7)

        def ears():
            flop = .012 * math.sin(ph + 2.)
            for b in sorted((.052, -.052), key=lambda b: -b * c):
                p = np.array([at(.285, b * 1.75, .375 + h), at(.275, b * 1.85, .500 + h + flop), at(.268, b * 1.60, .528 + h + flop), at(.268, b * 1.25, .515 + h + flop), at(.285, b * .15, .425 + h)])
                if abs(c) > .75:                                            # side on an ear is a leaf, not a line
                    p = np.array([at(.335, b, .405 + h), at(.300, b * 1.1, .500 + h + flop), at(.265, b * 1.2, .530 + h + flop), at(.240, b * 1.1, .505 + h + flop), at(.222, b, .385 + h)])
                mid = p.mean(0)
                S.shape(S.poly(p), col, .9)
                if s < .45:
                    S.fill(S.poly(mid + (p - mid) * .50), INNER)
        ears()
        m = hull(ball(.295, 0, .365 + h, .092))
        nose_ = hull(ball(.33, 0, .345 + h, .056), ball(.405, 0, .328 + h, .036))
        if s < .55:
            jaw = at(.385, 0, .300 + h)
            lap = np.array([jaw + q for q in ([-.018, 0], [.018, 0], [.020 - .03 * c, -.045], [-.004 - .03 * c, -.060], [-.022 - .02 * c, -.040])])
            S.shape(S.poly(lap), TONGUE, .7)
        S.shape(m | nose_, col, 1.)
        slim = cv2.erode(m | nose_, np.ones((3, 3), np.uint8), iterations=max(1, int(S.lw)))
        if s < .6:
            S.fill(slim & (hull(ball(.35, 0, .325 + h, .046), ball(.41, 0, .322 + h, .040)) | hull(ball(.345, 0, .35 + h, .020), ball(.335, 0, .43 + h, .010))), WHITE)
            for b in (.040, -.040):
                if .62 * s + .78 * (b / .040) * c < .22:                    # the eye on a side we can see
                    S.fill(S.poly(ball(.362, b * 1.25, .382 + h, .0145)), INK)
            S.fill(S.poly(ball(.437, 0, .342 + h, .019, .85)), INK)
    if s > .15:                                                             # going away: its head is beyond its back
        head(), body()
    else:
        body(), head()


if __name__ == '__main__':
    from PIL import Image
    import houseline
    W = []
    for i in range(8):
        S_ = FL.Sheet((420, 380), (0., .25), 420., bg=(148, 50, 52), ss=2)
        S_.lw = houseline.nib(S_.px, 2, 1.)
        corgi(S_, i * 45, i * .09, 'red' if i % 2 else 'dark')
        W.append(np.asarray(S_.done()))
    Image.fromarray(np.vstack([np.hstack(W[:4]), np.hstack(W[4:])])).save(sys.argv[1])
