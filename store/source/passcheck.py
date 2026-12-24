#!/usr/bin/env python3
"""passcheck: three general checks that lived inside single finished films and belong to every film (check audit,
Sam's Y, 30 Nov: "move the vehicle, typing-fingers and neck checks into the shared tools").

MAP
  boxes_pass() ........ moving boxes (cars, vans, bikes, carts: centre x, y, heading deg, length, width) never pass
                        into each other, frame by frame (from elder_swindon.traffic_faults: two cars through each other)
  fingers_on_keys() ... a typing hand's fingertips land inside the keyboard's top face; faults, never a crash (from
                        patriots2.check_on_keys: "stop the render if a typing fingertip is not on the keyboard")
  neck_in_body() ...... a neck's base corners lie inside the body's outline, so no gap opens and the head cannot float
                        (from russiadent.check_neck, best-practice 1.3)
Each returns a list of plain-words faults (empty = fine). Kit tests: pass_checks_catch_their_faults.
"""
import math


def _corners(x, y, hd, L, W):
    c, s = math.cos(math.radians(hd)), math.sin(math.radians(hd))
    return [(x + u * c - v * s, y + u * s + v * c) for u, v in ((L / 2, W / 2), (L / 2, -W / 2), (-L / 2, -W / 2), (-L / 2, W / 2))]


def _axes(poly):
    out = []
    for i in range(4):
        ex, ey = poly[(i + 1) % 4][0] - poly[i][0], poly[(i + 1) % 4][1] - poly[i][1]
        n = math.hypot(ex, ey) or 1.0
        out.append((-ey / n, ex / n))
    return out


def _touch(a, b):
    """Do two turned rectangles overlap (separating-axis test)?"""
    pa, pb = _corners(*a), _corners(*b)
    for ax, ay in _axes(pa) + _axes(pb):
        ra = [p[0] * ax + p[1] * ay for p in pa]
        rb = [p[0] * ax + p[1] * ay for p in pb]
        if max(ra) < min(rb) or max(rb) < min(ra):
            return False
    return True


def boxes_pass(frames, fps=24, names=None):
    """frames: {frame number: [(x, y, heading deg, length, width), ...]} in metres, one entry per moving box, the
    same order every frame. Two boxes that overlap on a frame: one fault per pair, at the first such frame."""
    out, seen = [], set()
    for fr in sorted(frames):
        bs = frames[fr]
        for i in range(len(bs)):
            for j in range(i + 1, len(bs)):
                if (i, j) not in seen and _touch(bs[i][:5], bs[j][:5]):
                    seen.add((i, j))
                    a, b = (names[i], names[j]) if names else (f'box {i}', f'box {j}')
                    out.append(f'PASS: {a} and {b} pass into each other at {fr / fps:.2f} s near ({bs[i][0]:.1f}, {bs[i][1]:.1f}) m')
    return out


def fingers_on_keys(tips, keyboard, margin=0.0):
    """tips: {name: (x, y)} fingertips; keyboard: (x0, y0, x1, y1) its top face, same units."""
    x0, y0, x1, y1 = keyboard
    return [f'KEYS: the {n} fingertip is off the keyboard at ({x:.0f}, {y:.0f})' for n, (x, y) in tips.items()
            if not (x0 + margin <= x <= x1 - margin and y0 + margin <= y <= y1 - margin)]


def neck_in_body(neck, body, band=30):
    """neck, body: lists of (x, y) outline points (y down). The neck's lowest points (within `band` of its lowest)
    must lie inside the body outline."""
    low = max(p[1] for p in neck)
    base = [p for p in neck if p[1] > low - band]
    bad = [p for p in base if not _inside(p, body)]
    return [f'NECK: the neck base {tuple(round(v) for v in bad[0])} is outside the body: the head would float'] if bad else []


def _inside(pt, poly):
    x, y = pt
    c = False
    for i in range(len(poly)):
        (x1, y1), (x2, y2) = poly[i], poly[(i + 1) % len(poly)]
        if (y1 > y) != (y2 > y) and x < x1 + (y - y1) * (x2 - x1) / (y2 - y1):
            c = not c
    return c
