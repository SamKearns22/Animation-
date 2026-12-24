"""FROZEN COPY for the film 'huang' (frozen.py; rule 97, Sam 3 Dec): people_famous.py:leather_top,leather_back,B_lt as it was on 2026-12-03 (shared fingerprint 8a144b443e79). The film's own: never edited for another film; the shared original may move on."""
import json
import math
import os
import numpy as np
import people_parts as PP
from people_parts import FA, TH, dk, INK, curve, oval, open_curve
from faces import blend


FAR_TOP = -4.0          # (note 38, 5 Dec: the same fix as the shared leather_top, copied in by hand)


def leather_top(img, p, sp, t):
    """Jensen Huang's black leather jacket, worn OPEN (Sam on cast v1, 3 Dec: "I want an open jacket look, black
    t-shirt beneath"): a cafe-racer cut. The two fronts hang apart from the collar to the hem, the matt black T-shirt
    showing all the way down between them (its round neck at the throat); the stand collar open, its two wings
    turned out a little, the snap tab with two silver snaps on his left wing (our right); the silver zip's teeth down
    the edge of that front, its pull hanging at the hem; a stitched seam across each side of the chest, two slanted
    pocket zips low down, the waistband; each front's edge inked with the leather's light along it, and long soft
    highlights for the shine (the house's flat colour with a sheen, no texture)."""
    jk, tee = sp['jacket'], sp.get('shirt', (22, 22, 24))
    b, sw = sp.get('bottom', 505), sp.get('shoulders', 150)
    sheen, silver = B_lt(jk, 2.1), (176, 178, 184)
    for x0, y0, x1, y1 in ((-0.8, 40, -0.66, 230), (0.7, 46, 0.8, 240), (-0.62, 260, -0.56, 420)):
        p.line(open_curve([(x0 * sw, y0), ((x0 + x1) * sw / 2 - 4, (y0 + y1) / 2), (x1 * sw, y1)], 3), sheen, 5.0)
    # the opening: each front's edge from the collar's foot down to the hem, a little wider apart as they hang
    left = [(-24, 28), (-27, 140), (-31, 300), (-34, b - 2)]
    right = [(28, 28), (31, 140), (36, 300), (40, b - 2)]
    p.poly([(-26, -26), (28, -26)] + right + left[::-1], tee, None)                      # the T-shirt
    p.line(open_curve([(-22, -12), (2, 2), (24, -12)], 3), dk(tee, 0.6), 1.6)            # its round neck
    p.line(open_curve([(-20, -6), (2, 8), (22, -6)], 3), B_lt(tee, 1.5), 1.2)            # its ribbing
    for sgn, edge in ((-1, left), (1, right)):
        e = open_curve(edge, 3)
        p.line([(x - sgn * 3.5, y) for x, y in e], sheen, 2.2)                           # the light on the edge
        p.line(e, INK, 2.2)
    p.line(open_curve([(x - 4, y) for x, y in right[:-1]] + [(right[-1][0] - 4, b - 10)], 3), silver, 2.0)   # zip
    p.poly([(right[-1][0] - 8, b - 22), (right[-1][0] - 1, b - 22), (right[-1][0] - 1, b - 6),
            (right[-1][0] - 8, b - 6)], silver, INK, 1.0)                                   # its pull at the hem
    # Huang-derful note 38 (Sam, 5 Dec: "a stray line above his collar"): turned three-quarter, the far wing (x > 0 on
    # the wrap) rose above the body's top beside the neck, where the wrap has no body: its points piled on the body's
    # edge 10-25 units past the neck's far side, a thin spike standing apart from the neck (measured, 5 Dec). Turned,
    # the far wing's part above the body's top (FAR_TOP) is behind the neck and not drawn; its snap tab, turned away,
    # neither.
    turned = getattr(p, 'view', '') == 'three'
    for sgn in (-1, 1):                                          # the stand collar's two wings, open and turned out
        inner = -26 if sgn < 0 else 28
        if turned and sgn > 0:
            p.poly(curve([(inner - 4, FAR_TOP), (54, FAR_TOP), (62, 16), (inner + 2, 30)], 2), dk(jk, 0.92), INK, 2.4)
            continue
        wing = [(inner - sgn * 4, -30), (sgn * 54, -38), (sgn * 62, 16), (inner + sgn * 2, 30)]
        p.poly(curve(wing, 2), dk(jk, 0.92), INK, 2.4)
        p.line([(inner - sgn * 1, -28), (sgn * 52, -34)], sheen, 2.4)                    # the light on its top edge
    if not turned:
        p.poly([(34, -16), (60, -22), (62, -4), (36, 0)], dk(jk, 0.92), INK, 1.6)        # the snap tab
        for x in (43, 54):
            p.poly(oval(x, -10, 4.0, 4.0, 8), silver, INK, 0.9)
    for sgn in (-1, 1):                                          # the chest seams, double stitched, to the fronts' edges
        a, c = (sgn * 0.9 * sw, 126), (sgn * 34, 112)
        p.line(open_curve([a, (sgn * 0.55 * sw, 104), c], 3), INK, 1.8)
        p.line(open_curve([(a[0], a[1] + 7), (sgn * 0.55 * sw, 111), (c[0], c[1] + 7)], 3), dk(jk, 0.6), 1.0)
        p.line([(sgn * 0.46 * sw, 300), (sgn * 0.74 * sw, 282)], silver, 2.0)            # the slanted pocket zips
        p.line([(sgn * (hem_half(sp, b - 32) - 2), b - 32), (sgn * 38, b - 32)], INK, 1.6)   # the waistband, each front


def leather_back(img, p, sp, t):
    """The leather jacket from behind: the stand collar round the neck (as wide as the neck's flare there, as the zip
    top's), a yoke seam across the shoulders and the shine down the back."""
    jk = sp['jacket']
    nw = sp.get('neck_w', 1.0)
    w0, w1 = max(44, PP.V.back_neck(-34, nw) + 8), max(48, PP.V.back_neck(18, nw) + 12)   # as tall as the front's
    q = getattr(p, 'pen', p)                     # the collar stands above the body's top edge: the wrapping pen
    o = getattr(p, 'mid', 0.0) if getattr(p, 'view', '') == 'three_back' else 0.0   # squeezed it to a thin strip
    q.poly([(o - w0, -34), (o + w0, -34), (o + w1, 22), (o - w1, 22)], dk(jk, 0.92), INK, 2.4)   # stand collar
    q.line([(o - w0 + 3, -31), (o + w0 - 3, -31)], B_lt(jk, 2.1), 2.4)
    sw = sp.get('shoulders', 150)
    p.line(open_curve([(-0.9 * sw, 110), (0, 92), (0.9 * sw, 110)], 3), INK, 1.8)
    p.line(open_curve([(-0.5 * sw, 60), (-0.42 * sw, 260)], 2), B_lt(jk, 2.1), 5.0)
    p.line([(-sw, sp.get('bottom', 505) - 32), (sw, sp.get('bottom', 505) - 32)], INK, 1.6)


def B_lt(c, k):
    return PP.B.lt(c, k)
