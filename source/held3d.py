#!/usr/bin/env python3
"""held3d: a 3D prop held by a flat person, through the real camera (kit lesson, Patriots 3, 27 Oct: the MG42 was drawn
through the person's own flat frame, so in shot 9 it lay sideways and below the Patriot; drawn through the real camera,
with the hands put on the grip points where the camera sees them, it sat in true perspective in every shot).

- `through(cam)`: while drawing the prop, views.project is the real camera (world metres in, screen pixels out), so a
  prop built from 3D points (a gun, a shovel, a steering wheel) is drawn in true perspective from any camera.
- `body_point(cam, x, z, yaw, j, place, height)`: a function turning a world point into the hand target in that
  person's own frame (views' torso frame, before the lean) that lands on the very screen point the camera sees.
- `hold(j, cam, x, z, yaw, place, grips, draw, ...)`: both hands (or one) onto the grips, nearest shoulder to nearest
  grip; the prop drawn with them (`draw(p, j2)`, its hands over it); when the prop is nearer the lens than the
  shoulders, the arms go behind it and only the hands over (views' 'wrap', Patriots 3 note 12).
- `carried(j, cam, x, z, props)`: the same marks for hands a move puts by its own keys (a pour, a carry): j's props,
  'grip' and 'wrap' from the camera, by hold's one rule (Vetoed lessons fix 10: the pour practice set its own grip
  and lost 'wrap', so the arm was drawn over the bottle it held, as on Patriots 3 before note 12).

`place` is lying.place(cam, x, z, ground, height): (Xf, Yf, s, e, c), the same numbers views.person is drawn with.
Use it with lying.stand (same camera, same place) or a film's own call of views.person(..., tilt=(e, c)).
"""
import contextlib
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import views as V            # noqa: E402

M = V.M_PER_UNIT


@contextlib.contextmanager
def through(cam):
    """views.project swapped for the real camera while a 3D prop draws (its points are world metres)."""
    real = V.project
    V.project = lambda p3, yaw: (cam.project(p3)[0], -cam.depth(p3))
    try:
        yield lambda w: V.project(w, 0)
    finally:
        V.project = real


def body_point(cam, x, z, yaw, j, place, height=1.75):
    """world point -> the hand target in this person's frame that the camera sees on the same screen point."""
    Xf, Yf, s, e, c = place
    deg, mirror = V.drawn_snap(yaw)          # as the drawing is mirrored (complex-move fault 10: snap() flipped a
    flip = -1 if mirror else 1
    ang = math.radians(deg)
    Yn = Yf - 928 * s + j.get('bob', 0.0) * s
    unit = M * height / 1.75
    tc = np.array((cam.pos[0] - x, cam.pos[2] - z))
    tc /= np.linalg.norm(tc) or 1.0

    def target(W):
        (X, Y), _ = cam.project(W)
        d = float(np.dot((W[0] - x, W[2] - z), tc)) / unit          # how much nearer the lens than the body
        px = (X - Xf) / (s * flip)
        py = 928.0 + ((Y - Yn) / s - 928.0) / c
        bx, bz, by = px * math.cos(ang) - d * math.sin(ang), px * math.sin(ang) + d * math.cos(ang), py - e * d
        return V.leaned((bx, by, bz), -j.get('lean', 0.0))
    return target


def hold(j, cam, x, z, yaw, place, grips, draw, height=1.75, one_hand=False, reach=1.0, centre=None,
         shoulders=1.35, pole='down', shape='fist', points=None):
    """Hands on a 3D prop's grips (world points) where the camera sees them; the prop drawn with the hands over it.
    one_hand: only the hand nearest the last grip (resting on it); reach (0-1): part way there from where the hand was;
    centre: a world point in the prop's middle (default the grips' mean), tested against the shoulders' distance from
    the lens (`shoulders` metres up) for 'wrap'. points: the prop's own world points as drawn (complex-move faults 1
    and 2): the prop is recorded for the picture check at their depth, and drawn again over the head where it is
    nearer the lens than the face (prop_marks). Returns [(side, target)]."""
    target = body_point(cam, x, z, yaw, j, place, height)
    pts = [target(g) for g in grips]
    near = lambda side, q: math.dist(j['sh' + side], q)
    if len(pts) >= 2:
        sides = ('R', 'L') if near('R', pts[0]) + near('L', pts[1]) <= near('L', pts[0]) + near('R', pts[1]) \
            else ('L', 'R')
        pairs = list(zip(sides, pts))
    else:
        pairs = [(min('LR', key=lambda sd: near(sd, pts[0])), pts[0])]
    if one_hand:
        side = min('LR', key=lambda sd: near(sd, pts[-1]))
        pairs = [(side, pts[-1])]
    for side, q in pairs:
        if reach < 1.0:
            q = tuple(a + (b - a) * reach for a, b in zip(j['wr' + side], q))
        V.arm_to(j, side, q, pole, shape)
    draw.held = True
    j['props'] = [draw]
    j['grip'] = {sd for sd, _ in pairs}
    W = centre if centre is not None else tuple(np.mean(np.asarray(grips, float), 0))
    if wraps(cam, W, x, z, shoulders):
        j['wrap'] = set(j['grip'])
    if points is not None:
        prop_marks(draw, cam, x, z, points, height)
    return pairs


def wraps(cam, centre, x, z, shoulders=1.35):
    """hold's one rule for 'wrap': the prop's middle (a world point) is nearer the lens than the shoulders (`shoulders`
    metres up at x, z) by more than 15 cm, so the arm goes behind it and only the hand over."""
    return math.dist(cam.pos, centre) < math.dist(cam.pos, (x, shoulders, z)) - 0.15


def carried(j, cam, x, z, props, shoulders=1.35):
    """Marks props held in hands a move has already put by its own keys (a pour, a carry, a throw): props is
    {side: (draw, centre)}: draw None for an empty hand; centre the prop's middle in the world (metres), required,
    since the camera decides 'wrap' (a held prop without it raises). Sets
    j['props'] (each draw marked held), j['grip'] (the sides holding something) and j['wrap'] (those whose prop is
    nearer the lens than the shoulders: hold's rule, `wraps`). The shared part for any hold not on hold()'s grips;
    a practice that sets j['grip'] itself skips 'wrap' (Vetoed lessons fix 10). Returns j."""
    held = [(sd, d, c) for sd, (d, c) in sorted(props.items()) if d is not None]
    if any(c is None for _sd, _d, c in held):
        raise ValueError("held3d.carried: a held prop needs its middle in the world (the camera decides 'wrap')")
    for _, d, _c in held:
        d.held = True
    j['props'] = [d for _, d, _c in held]
    j['grip'] = {sd for sd, _d, _c in held}
    j['wrap'] = {sd for sd, _d, c in held if wraps(cam, tuple(c), x, z, shoulders)}
    return j


HEAD_UP, HEAD_R = 1.62, 0.11      # m for a 1.75 m person: the head's middle above the floor, and its half width


def prop_marks(draw, cam, x, z, points, height=1.75):
    """Marks a held prop's draw from its world points: draw.depth (nearest and farthest from the lens, for the picture
    check: cover.py records it as drawn) and draw.over_head (some point lies over the head on screen and every such
    point is nearer the lens than the head's front: views_d draws it again after the head). Returns draw."""
    pts = [np.asarray(q, float) for q in points]
    if not pts:
        return draw
    ds = [math.dist(cam.pos, q) for q in pts]
    draw.depth = (min(ds), max(ds))
    k = height / 1.75
    hc = (x, HEAD_UP * k, z)
    (hx, hy), kk = cam.project(hc)
    front = math.dist(cam.pos, hc) - HEAD_R * k
    on = [d for q, d in zip(pts, ds) if math.hypot(cam.project(tuple(q))[0][0] - hx, cam.project(tuple(q))[0][1] - hy)
          < HEAD_R * k * kk]
    draw.over_head = bool(on) and all(d < front for d in on)
    return draw
