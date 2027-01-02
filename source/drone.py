#!/usr/bin/env python3
"""MAP  drone: the Cuban drone of First Strike (28 Dec 2026), drawn from references/first-strike/sam-4 and the three photos in references/first-strike/havana. One set of flat paper parts in metres
(wings, body, nose, tip fins with our own star badge), laid flat for whichever side is asked, so no two sides disagree. One flat colour a part, one uneven pen line; no shading.

  draw(img, x, y, scale, side='behind', bank=0, seed=0, t=0, ...)    one drone. x, y: the dot on img its middle is at; scale: dots to a metre there (it is 2.4 m across, so it comes out about 2.4 x scale wide)
      img ...... a PIL picture (RGB or RGBA, the film's or practice.py's) or a numpy one of the same kind, painted in place
      side ..... 'behind'  flying away from us, seen from a little below (shot 1)       'right', 'left'  side on, from a little above, flying that way (shot 2)
                 'front'   coming at us, from a little below                            'bench'  three-quarter from the front and above, hatch open, wires out, no propeller turning (shot 4)
                 or (turn, up): turn 0 flying away, 90 flying right, 180 at us, 270 left; up: degrees we look up at it (minus: down on it)
      bank ..... degrees, right wing down +;  climb: degrees nose up +;  turn: degrees added to the side's own turn (a path that bends)
      seed ..... which drone: its colour (three in four cream, the rest grey), its tape, its propeller's start; t: seconds, for the propeller
      near ..... metres from our eye, for one that fills the picture (true perspective); left out: none
  many(img, items) ..... hundreds at once, far to near: items are dicts of draw's words (x, y, scale, side, bank, seed, t). Quicker than one draw each
  nose(x, y, scale, side, bank, ...) ....... the dot its nose is at (a laser or a missile starts there); under(...): the two dots under its wings
  flyer(up=14) ......... the drone as swarm.py's `thing`: Swarm(..., thing=drone.flyer(14), size=drone.LONG, weave=1.5, trail=None). It turns, climbs and leans along its own path.
                         up: degrees we look up at them (14 from the water, shot 1; -24 from the air, shot 2)
  bench(img, x, y, scale, seed, way) ....... a trestle bench with a drone in bits on a foam block: x, y the floor under its middle; way 1 or -1: which way it points; turn: how far round (0 at us); dark: its colours in a dim place
  SPAN, LONG ........... its size, metres (source/sizes.py 'cuban drone')
  kind='shahed' ........ a word of draw, many and flyer: the Iranian Shahed-136 instead (This Again, 2 Jan 2027, links in references/this-again/sources.tsv): 2.5 m across, 3.5 m long, one thick
                         delta, a blunt nose well out in front, fins up and down at the tips, a propeller pushing behind; grey, or coat='dark'. No badge. Checked at 'front', 'right', 'left', 'behind'

    python3 source/drone.py OUT.jpg       its sheet: every side, beside sam-4
Map: parts 40 | laying them flat 95 | pen 130 | draw 175 | many, nose 250 | bench 285 | the sheet 350
"""
import math
import os
import random
import sys

import cv2
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import houseline               # noqa: E402
import rustic                  # noqa: E402
from ink import INK                                     # noqa: E402

SPAN, LONG = 2.4, .86            # m. No size is published. The grey one stands on a bench scale (about 32 cm wide): its middle is about 36 cm across, and the orange one is about 6.5 middles wide
CREAM, GREY = (228, 213, 176), (158, 160, 158)
NOSE, DARK, BADGE = (74, 68, 64), (52, 50, 52), (168, 58, 48)      # the badge: our own, a cream star on brick red (on blue it read as the American air force's)
SIDES = {'behind': (0, 19), 'right': (74, -26), 'left': (286, -26), 'front': (180, 15), 'bench': (232, -25)}
_S = 4                           # cv2's part-dots: 1/16


# ------------------------------------------------------------------------------------------------ the parts, metres: u right, v forward, z up
def _ring(v, a, b, z=0., n=14):
    return [(a * math.cos(2 * math.pi * i / n), v, z + b * math.sin(2 * math.pi * i / n)) for i in range(n)]


def _wing(s):
    """One half of the wing: long, thin, swept back; tips a little up. Its top and its underside, so that it has an edge seen from behind."""
    plan = ((.150, .15), (.27, .09), (1.19, -.36), (1.2, -.53), (.30, -.21), (.145, -.17))      # it starts at the body's skin
    return [(s * u, v, .035 * u + q * (1.25 - .55 * u)) for u, v in plan for q in (.020, -.012)]


def _on_wing(s, u, v, top=1):
    return (s * u, v, .035 * u + (.021 if top > 0 else -.013) * (1.25 - .55 * u))


def _fin(s):
    return [(s * u, v, z) for u, v, z in ((1.205, -.33, .02), (1.205, -.55, .02), (1.225, -.63, .27), (1.225, -.52, .27))]


BODY = _ring(.35, .062, .058) + _ring(.28, .105, .085) + _ring(.12, .155, .105) + _ring(-.08, .165, .098) + _ring(-.22, .125, .07) + _ring(-.31, .05, .04)
CONE = _ring(.355, .064, .060) + _ring(.47, .026, .025) + [(0, .54, 0)]
HUB = _ring(-.30, .045, .045, n=10) + _ring(-.37, .036, .036, n=10)
HATCH = [(-.085, .16), (.085, .16), (.10, -.12), (-.10, -.12)]


def _body_top(u, v, up=1):
    """A point on the body's skin."""
    a = np.interp(v, [-.31, -.22, -.08, .12, .28, .35], [.05, .125, .165, .155, .105, .062])
    b = np.interp(v, [-.31, -.22, -.08, .12, .28, .35], [.04, .07, .098, .105, .085, .058])
    return (u, v, up * b * math.sqrt(max(0., 1 - (u / a) ** 2)))


# ------------------------------------------------------------------------------------------------ laid flat
class _Lay:
    """The parts' metres turned into dots for one side."""

    def __init__(self, x, y, scale, side, bank, climb=0., turn=0., near=None):
        a, e = SIDES[side] if isinstance(side, str) else side
        a, e, b, c = (math.radians(q) for q in (a + turn, e, bank, climb))
        cb, sb, cc, sc, ca, sa, ce, se = math.cos(b), math.sin(b), math.cos(c), math.sin(c), math.cos(a), math.sin(a), math.cos(e), math.sin(e)
        roll = np.array([[cb, 0, sb], [0, 1, 0], [-sb, 0, cb]])
        nod = np.array([[1, 0, 0], [0, cc, -sc], [0, sc, cc]])
        yaw = np.array([[ca, sa, 0], [-sa, ca, 0], [0, 0, 1]])
        look = np.array([[1, 0, 0], [0, ce, se], [0, -se, ce]])                    # across, away from us, up the page
        self.M = look @ yaw @ nod @ roll
        self.x, self.y, self.k, self.near = x, y, scale, near

    def __call__(self, pts):
        q = np.asarray(pts, float) @ self.M.T
        f = self.k * (1. if self.near is None else self.near / np.maximum(.25, self.near + q[:, 1]))
        return np.stack([self.x + q[:, 0] * f, self.y - q[:, 2] * f], 1)

    def deep(self, pts):
        return float((np.asarray(pts, float) @ self.M.T)[:, 1].mean())

    def faces(self, n):
        """Whether a flat thing whose outside looks along n is turned to us."""
        return float((self.M @ np.asarray(n, float))[1]) < -.02


def _hull(q):
    return cv2.convexHull(np.asarray(q, np.float32)).reshape(-1, 2)


# ------------------------------------------------------------------------------------------------ the pen
def _i(q):
    return np.round(np.asarray(q, float) * (1 << _S)).astype(np.int32)


def fill(arr, q, col):
    if len(q) > 2:
        cv2.fillPoly(arr, [_i(q)], (*col, 255)[:arr.shape[2]] if arr.ndim == 3 else 255, cv2.LINE_AA, _S)


def stroke(arr, q, w, rnd, col=INK, shut=True):
    """The one pen line, pressed a little harder here and there."""
    q = np.asarray(q, float)
    n = len(q)
    if rustic.fine():                       # one even line (Sam, 28 Dec)
        cv2.polylines(arr, [_i(q)], shut, (*col, 255)[:arr.shape[2]], max(1, int(w + .49)), cv2.LINE_AA, _S)
        return
    if w < 1.15:
        cv2.polylines(arr, [_i(q)], shut, (*col, 255)[:arr.shape[2]], 1, cv2.LINE_AA, _S)
        return
    ws = [w * rnd.uniform(.36, .62) for _ in range(n)]
    c = (*col, 255)[:arr.shape[2]]
    for i in range(n if shut else n - 1):
        a, b, ra, rb = q[i], q[(i + 1) % n], ws[i], ws[(i + 1) % n]
        d = b - a
        l_ = math.hypot(*d)
        if l_ < 1e-3:
            continue
        m = np.array([-d[1], d[0]]) / l_
        cv2.fillPoly(arr, [_i([a + m * ra, b + m * rb, b - m * rb, a - m * ra])], c, cv2.LINE_AA, _S)
        cv2.circle(arr, tuple(int(v) for v in _i(a)), int(ra * (1 << _S)), c, -1, cv2.LINE_AA, _S)


def cut(q, rnd, by):
    """Corners and long edges cut by hand: every long edge has one or two shallow snips."""
    if rustic.fine():
        return np.asarray(q)                # settings and props are straight (Sam, 28 Dec)
    out = []
    n = len(q)
    for i in range(n):
        a, b = q[i], q[(i + 1) % n]
        d = b - a
        l_ = math.hypot(*d)
        out.append(a)
        if l_ > 26 * by:
            m = np.array([-d[1], d[0]]) / l_
            for f in ((.33, .7) if l_ > 70 * by else (.5,)):
                out.append(a + d * (f + rnd.uniform(-.09, .09)) + m * rnd.uniform(-by, by))
    return np.asarray(out)


def tone(c, k):
    return tuple(int(max(0, min(255, v * k))) for v in c)


# ------------------------------------------------------------------------------------------------ one drone
SH_SPAN, SH_LONG = 2.5, 3.5                                     # m: the Shahed-136 (Janes, CSIS)
SH_BODY = [_ring(v, a, b, .05, 14) for v, a, b in ((.95, .215, .215), (.3, .20, .21), (-.9, .17, .18), (-1.28, .15, .15))]
SH_NOSE = [_ring(v, a, a, .05, 14) for v, a in ((.94, .222), (1.25, .21), (1.52, .15), (1.68, .075))] + [[(0, 1.75, .05)]]
SH_HUB = [_ring(-1.27, .17, .17, .05, 10), _ring(-1.52, .09, .09, .05, 10)]


def _shahed(arr, x, y, scale, side='behind', bank=0., seed=0, t=0., climb=0., turn=0., near=None, dark=1., coat=None):
    """One Shahed-136. Small it is a plain dark mark: two wings and a middle."""
    r = random.Random(seed * 7919 + 13)
    main = tone((84, 82, 86) if coat == 'dark' else (186, 184, 176), r.uniform(.95, 1.04) * dark)
    L = _Lay(x, y, scale, side, bank, climb, turn, near)
    wide = SH_SPAN * scale
    if wide < 24:                                                # a speck: a flat V with a dot in it
        k = max(1., 6.5 / max(wide, .4))
        L.k *= k
        w = wide * k
        col = tone(main, .62)
        fill(arr, _hull(L([(-1.25, -1.2, .05), (0, .6, .05), (1.25, -1.2, .05), (0, -1.2, .0)])), col)
        q = L([(-1.25, -1.2, .05), (0, -1.0, .05), (1.25, -1.2, .05)])
        stroke(arr, q, max(1., w / 9), r, col, shut=False)
        if w > 9:
            c = L([(0, 1., .05)])[0]
            cv2.circle(arr, tuple(int(v) for v in _i(c)), int(max(1., .21 * L.k) * (1 << _S)), (*col, 255)[:arr.shape[2]], -1, cv2.LINE_AA, _S)
            for s in (-1, 1):
                stroke(arr, L([(s * 1.25, -1.3, .42), (s * 1.25, -1.3, -.30)]), max(1., w / 14), r, col, shut=False)
        return L
    below = L.faces((0, 0, -1))
    pen = min(houseline.line(2.6, 2.6, max(1., rustic.PAGE[0])) if rustic.fine() else 2.6, max(1., wide / 120))
    ink = INK if dark > .6 else tone(INK, .7)
    todo = []

    def part(pts, col, after=None, k=1.):
        q = _hull(L(pts))

        def go():
            fill(arr, q, col)
            stroke(arr, q, pen * k, r, ink)
            if after and wide > 60:
                after()
        todo.append((L.deep(pts), go))

    line_ = lambda pts, k=.6: stroke(arr, L(pts), max(1., pen * k), r, ink, shut=False)      # noqa: E731
    for s in (-1, 1):
        z = -.045 if below else .075
        wing = [(s * u, v, .015 + q * (1. if u < 1 else .5)) for u, v in ((.14, .62), (1.18, -1.0), (1.25, -1.24), (.14, -1.20)) for q in (.055, -.055)]
        part(wing, tone(main, .84 if below else 1.), lambda s=s, z=z: (line_([(s * .24, -1.02, z), (s * 1.16, -1.06, z)]), line_([(s * .72, -1.04, z), (s * .72, -1.22, z)])))
        fin = [(s * 1.25, v, h) for v, h in ((-.98, .03), (-1.22, .42), (-1.52, .42), (-1.40, .0), (-1.50, -.30), (-1.24, -.30))]
        part(fin, tone(main, .93))
    for rings, c, k in ((SH_BODY, tone(main, .95 if below else 1.06), 1.), (SH_HUB, tone(DARK, dark), .8)):
        part(sum(rings, []), c, k=k)
    part(sum(SH_NOSE, []), tone(main, 1.1 if coat == 'dark' else .9))
    if wide > 34:
        a = r.uniform(0, math.pi) + t * 29.
        ca, sa = math.cos(a), math.sin(a)
        blade = [(ca * d - sa * w, -1.56, .05 + sa * d + ca * w) for d, w in ((-.42, .01), (-.25, .05), (0, .02), (.25, -.01), (.42, -.01), (.25, -.05), (0, -.02), (-.25, .01))]
        q = L(blade)
        todo.append((L.deep(blade), lambda: (fill(arr, q, tone(DARK, dark)), stroke(arr, q, 1., r, ink))))
    for _, go in sorted(todo, key=lambda e: -e[0]):
        go()
    return L


def _paint(arr, x, y, scale, side='behind', bank=0., seed=0, t=0., climb=0., turn=0., near=None, dark=1., opened=False, coat=None, kind='cuban'):
    if kind == 'shahed':
        return _shahed(arr, x, y, scale, side, bank, seed, t, climb, turn, near, dark, coat)
    r = random.Random(seed * 7919 + 11)
    grey = r.random() < .25 if coat is None else coat == 'grey'
    main = tone(GREY if grey else CREAM, r.uniform(.94, 1.03) * dark)
    L = _Lay(x, y, scale, side, bank, climb, turn, near)
    wide = SPAN * scale * (1. if near is None else 1.)
    if wide < 27:                                                                                         # a speck: its two wings, one thin dark mark (its colours broke up into orange dots)
        q = L([(-1.2, -.45, .05), (0, .1, 0), (1.2, -.45, .05)])
        if wide < 4:                                                                                      # never less than a mark three dots across
            q = q.mean(0) + (q - q.mean(0)) * (4 / max(wide, .5))
        stroke(arr, q, 1., r, tone((74, 72, 74), dark), shut=False)
        return L
    below = L.faces((0, 0, -1))
    wing = tone(main, .86 if below else 1.)
    pen = min(houseline.line(2.6, 2.6, max(1., rustic.PAGE[0])) if rustic.fine() else 2.6, max(1., wide / 220))      # fine, even on a near one (Sam, 28 Dec: "understated")
    lined, some, full = wide >= 27, wide > 62, wide > 150
    opened = opened or side == 'bench'
    ink = INK if dark > .6 else tone(INK, .7)
    todo = []

    def part(pts, col, k=1., after=None):
        q = _hull(L(pts))

        def go():
            z = cut(q, r, min(2.4, wide / 330)) if full else q
            fill(arr, z, col)
            if lined:
                stroke(arr, z, pen * k, r, ink)
            if after:
                after()
        todo.append((L.deep(pts), go))

    def line_(pts, k=.6, col=None):
        stroke(arr, L(pts), max(1., pen * k), r, col or ink, shut=False)

    def on_wing(s):
        def go():
            top = -1 if below else 1
            if some:
                line_([_on_wing(s, .36, -.165, top), _on_wing(s, 1.12, -.445, top)])                       # the hinge line of the flap along its back edge
            if full:
                line_([_on_wing(s, .36, -.165, top), _on_wing(s, .34, -.225, top)])
                line_([_on_wing(s, 1.12, -.445, top), _on_wing(s, 1.12, -.50, top)])
                u = .55 + .4 * random.Random(seed * 3 + s).random()                                       # one strip of tape
                a, b = .13 - .49 * (u - .27) / .92 * 1.0, -.21 - .32 * (u - .30) / .9
                q = L([_on_wing(s, u, a - .055, top), _on_wing(s, u + .06, a - .085, top), _on_wing(s, u + .06, b - .012, top), _on_wing(s, u, b + .008, top)])
                fill(arr, q, tone((196, 176, 134) if not grey else (128, 130, 130), dark))
                stroke(arr, q, max(1., pen * .5), r, ink)
        return go

    def on_fin(s):
        def go():
            if not some:
                return
            u, v0, z0, rad = s * 1.215, -.505, .145, .058
            ring = [(u, v0 + rad * math.cos(2 * math.pi * i / 18), z0 + rad * math.sin(2 * math.pi * i / 18)) for i in range(18)]
            q = L(ring)
            if cv2.contourArea(_hull(q)) < 9:
                return
            fill(arr, q, tone(BADGE, dark))
            if full:
                star = [(u, v0 + rad * f * math.sin(math.pi * i / 5), z0 + rad * f * math.cos(math.pi * i / 5)) for i in range(10) for f in [(.80, .34)[i % 2]]]
                fill(arr, L(star), tone((236, 230, 214), dark))
                stroke(arr, q, max(1., pen * .5), r, ink)
        return go

    for s in (-1, 1):
        part(_wing(s), wing, after=on_wing(s))
        part(_fin(s), tone(main, 1. if L.faces((s, 0, 0)) else .90), after=on_fin(s))

    def on_body():
        if not some:
            return
        up = -1 if below else 1
        for s in (-1, 1):                                                                                 # where the wing is bolted on
            line_([_body_top(s * .150, v, up) for v in (.13, .04, -.06, -.13)], .6)
        if L.faces((0, 0, 1)):
            q = L([_body_top(u, v) for u, v in HATCH])
            if opened:
                fill(arr, q, tone(DARK, dark))
                stroke(arr, q, max(1., pen * .7), r, ink)
            elif full:
                stroke(arr, q, max(1., pen * .55), r, ink)
        elif full:
            stroke(arr, L([_body_top(u * .8, v, -1) for u, v in HATCH]), max(1., pen * .55), r, ink)
    part(BODY, tone(main, .95 if below else 1.), after=on_body)
    part(CONE, tone(NOSE, dark))
    part(HUB, tone(DARK, dark), .8)
    if wide > 40 and not opened:
        ang = r.uniform(0, math.pi) + t * 29.
        ca, sa = math.cos(ang), math.sin(ang)
        blade = [(ca * d - sa * w, -.385, sa * d + ca * w) for d, w in ((-.20, .006), (-.13, .021), (0, .012), (.13, -.004), (.20, -.006), (.13, -.021), (0, -.012), (-.13, .004))]
        q = L(blade)
        todo.append((L.deep(blade), lambda: (fill(arr, q, tone(DARK, dark)), stroke(arr, q, 1., r, ink) if full else None)))
    for _, go in sorted(todo, key=lambda e: -e[0]):
        go()
    if opened:
        _wires(arr, L, wide, pen, r, dark, ink)
    return L


WIRES = ((186, 60, 48), (62, 60, 62), (214, 196, 120), (62, 96, 140), (62, 60, 62))


def _wires(arr, L, wide, pen, r, dark, ink):
    """The insides pulled out: loops of wire from the hatch over the side, and a small box on the end of one."""
    n = 5 if wide > 150 else 3 if wide > 62 else 2 if wide > 30 else 0
    for i in range(n):
        s = (-1, 1)[i % 2]
        a, o, h = r.uniform(-.06, .10), r.uniform(.16, .27), r.uniform(.17, .30)
        p = [(s * .03, a, .09), (s * .07, a + .02, h), (s * (o - .03), a + .05, h * .8), (s * o, a + .07, .03)]
        k = np.linspace(0, 1, 12)[:, None]
        q = L(p)
        q = (1 - k) ** 3 * q[0] + 3 * k * (1 - k) ** 2 * q[1] + 3 * k * k * (1 - k) * q[2] + k ** 3 * q[3]
        if wide > 150:
            stroke(arr, q, pen * 1.5, r, ink, shut=False)
        stroke(arr, q, max(1., pen * .75), r, tone(WIRES[i], dark), shut=False)
    if wide > 62:
        q = _hull(L([(u, v, z) for u in (-.05, .05) for v in (-.02, .08) for z in (.08, .135)]))      # the circuit board, half out
        fill(arr, q, tone((84, 122, 92), dark))
        stroke(arr, q, max(1., pen * .6), r, ink)


def _reach(it):
    n = it.get('near')
    return (SH_LONG * .62 if it.get('kind') == 'shahed' else SPAN * .56) * it['scale'] * (1. if n is None else n / max(.25, n - 1.2)) + 8


def _apply(img, items):
    """Paint items (far to near) on a PIL picture or an array: only the piece of it they touch is taken out and put back."""
    if not items:
        return img
    H, W = (img.size[1], img.size[0]) if hasattr(img, 'size') and not isinstance(img, np.ndarray) else img.shape[:2]
    x0 = int(max(0, min(i['x'] - _reach(i) for i in items)))
    x1 = int(min(W, max(i['x'] + _reach(i) for i in items)))
    y0 = int(max(0, min(i['y'] - _reach(i) for i in items)))
    y1 = int(min(H, max(i['y'] + _reach(i) for i in items)))
    if x1 <= x0 or y1 <= y0:
        return img
    if isinstance(img, np.ndarray):
        a = np.ascontiguousarray(img[y0:y1, x0:x1])
    else:
        a = np.array(img.crop((x0, y0, x1, y1)))
    was = a.copy()
    for i in items:
        i = dict(i)
        _paint(a, i.pop('x') - x0, i.pop('y') - y0, i.pop('scale'), **i)
    if isinstance(img, np.ndarray):
        img[y0:y1, x0:x1] = a
        return img
    from PIL import Image

    img.paste(Image.fromarray(a, img.mode), (x0, y0))
    rustic.mine(img, (x0, y0, x1, y1), (a[..., :3] != was[..., :3]).any(2))      # it has its own rough line: the set's, which stands still on the page, would crawl over it
    return img


def draw(img, x, y, scale, side='behind', bank=0., seed=0, t=0., **more):
    return _apply(img, [dict(x=x, y=y, scale=scale, side=side, bank=bank, seed=seed, t=t, **more)])


def many(img, items):
    return _apply(img, items)


def flyer(up=14, **more):
    def thing(a, f):
        turn = math.radians(f.turn)
        dx, dy, dz = f.ahead * math.cos(turn), f.ahead * math.sin(turn), math.sqrt(max(0., 1 - f.ahead ** 2)) * (1 if f.away else -1)
        x, y = f.at
        scale = (f.px[0] + f.px[1]) / 2
        m = SPAN * .6 * scale + 8
        if x < -m or y < -m or x > a.shape[1] + m or y > a.shape[0] + m:
            return
        rock = 5 * math.sin(f.t * 2.3 + f.i * 1.7)                                                          # never quite level, no two alike
        _paint(a, x, y, scale, (math.degrees(math.atan2(dx, dz)), up), max(-40., min(40., -f.lean * 38)) + rock, f.i, f.t, climb=max(-30., min(30., math.degrees(math.asin(max(-1., min(1., dy)))))), **more)
    return thing


def _point(p, x, y, scale, side='behind', bank=0., climb=0., turn=0., near=None, **_):
    return tuple(_Lay(x, y, scale, side, bank, climb, turn, near)([p])[0])


def _box(arr, L, b, col, pen, r, ink):
    """A plain box: its front, its top and the end we see, one flat colour each."""
    u0, u1, v0, v1, z0, z1 = b
    for n, q, k in (((0, 0, 1), [(u0, v0, z1), (u1, v0, z1), (u1, v1, z1), (u0, v1, z1)], 1.08), ((-1, 0, 0), [(u0, v0, z0), (u0, v1, z0), (u0, v1, z1), (u0, v0, z1)], .84),
                    ((1, 0, 0), [(u1, v0, z0), (u1, v1, z0), (u1, v1, z1), (u1, v0, z1)], .84), ((0, -1, 0), [(u0, v0, z0), (u1, v0, z0), (u1, v0, z1), (u0, v0, z1)], 1.)):
        if L.faces(n):
            q = L(q)
            fill(arr, q, tone(col, k))
            stroke(arr, q, pen, r, ink)


def bench(img, x, y, scale, seed=0, way=1, dark=1., wide=2.3, turn=52):
    """A drone in bits on a trestle bench. x, y: the floor under the bench's middle; it stands 0.8 m high, `wide` m long."""
    X, Y = 1.7 * scale + 8, 2.1 * scale + 8
    pil = not isinstance(img, np.ndarray)
    W, H = img.size if pil else img.shape[1::-1]
    x0, x1, y0, y1 = int(max(0, x - X)), int(min(W, x + X)), int(max(0, y - Y)), int(min(H, y + .4 * scale + 8))
    if x1 <= x0 or y1 <= y0:
        return img
    a = np.array(img.crop((x0, y0, x1, y1))) if pil else np.ascontiguousarray(img[y0:y1, x0:x1])
    was = a.copy()
    r = random.Random(seed * 131 + 5)
    ink = INK if dark > .6 else tone(INK, .7)
    pen = min(houseline.line(4.2, 4.2, max(1., rustic.PAGE[0])) if rustic.fine() else 4.2, max(1., 2.4 * scale / 140))
    L = _Lay(x - x0, y - y0, scale, (0, -12), 0)
    w = wide / 2
    steel, wood = tone((112, 118, 122), dark), tone((176, 126, 82), dark)
    for v in (.32, -.32):
        for s in (-1, 1):
            for lean in (-.16, .16):                                                                      # trestles: two splayed legs and a tie
                fill(a, q := L([(s * w * .72 + lean - .022, v, 0), (s * w * .72 + lean + .022, v, 0), (s * w * .72 + lean * .2 + .022, v, .76), (s * w * .72 + lean * .2 - .022, v, .76)]), steel)
                stroke(a, q, max(1., pen * .7), r, ink)
    if scale > 40:
        _box(a, L, (-.45, .25, -.1, .25, 0, .30), tone((64, 66, 68), dark), pen, r, ink)                  # the black case underneath
    _box(a, L, (-w, w, -.40, .40, .75, .80), wood, pen, r, ink)
    _box(a, L, (-.30, .30, -.14, .20, .80, 1.0), tone((232, 230, 222), dark), pen, r, ink)                # the white foam block
    if scale > 40:
        for k in range(3):                                                                                # tools left lying
            u, v = r.uniform(.45, w - .15) * (-1, 1)[k % 2], r.uniform(-.33, -.2)
            stroke(a, L([(u, v, .805), (u + .16, v + r.uniform(-.05, .05), .805)]), max(1.5, .035 * scale), r, tone(((60, 92, 150), (176, 62, 50), (62, 60, 62))[k], dark), shut=False)
    px, py = L([(0, .02, 1.13)])[0]
    _paint(a, px, py, scale, (180 - way * turn, -25), way * 4., seed, 0., dark=dark, opened=True)
    if pil:
        from PIL import Image

        img.paste(Image.fromarray(a, img.mode), (x0, y0))
        rustic.mine(img, (x0, y0, x1, y1), (a[..., :3] != was[..., :3]).any(2))
    else:
        img[y0:y1, x0:x1] = a
    return img


def nose(x, y, scale, side='behind', bank=0., **more):
    return _point((0, .54, 0), x, y, scale, side, bank, **more)


def under(x, y, scale, side='behind', bank=0., **more):
    return [_point((s * .55, -.1, -.03), x, y, scale, side, bank, **more) for s in (-1, 1)]


# ------------------------------------------------------------------------------------------------ the sheet
def sheet(out):
    import practice as P
    from PIL import Image, ImageOps

    def bg(t):
        im = Image.new('RGB', (1080, 1920), (150, 178, 196))
        im.paste((170, 166, 156), (0, 1130, 1080, 1920))
        return im

    def page(im, t):
        draw(im, 500, 215, 350, 'behind', 9, 1, t, near=4)
        for x, k, b, i in ((190, 95, -20, 2), (430, 45, 12, 3), (570, 22, 8, 5), (650, 11, -9, 6), (700, 5, 9, 7)):
            draw(im, x, 480, k, 'behind', b, i, t)
        draw(im, 890, 480, 125, 'front', 0, 4, t)
        draw(im, 260, 720, 190, 'right', 0, 1, t)
        draw(im, 810, 720, 190, 'left', 10, 6, t)
        for x, k, w, i in ((130, 62, 'right', 8), (330, 32, 'left', 9), (450, 15, 'left', 10)):
            draw(im, x, 980, k, w, 8, i, t)
        draw(im, 800, 990, 135, (40, -30), 15, 11, t)
        bench(im, 420, 1620, 300, 1, 1)
        bench(im, 860, 1330, 60, 2, -1)
        bench(im, 860, 1500, 22, 3, 1)
    im = P.picture(page, .3, bg)
    ref = [ImageOps.pad(Image.open(os.path.join(HERE, '..', 'references', 'first-strike', f)).convert('RGB'), (900, 640)) for f in
           ('sam-4-cuban-drone.jpg', 'havana/drone-orange-on-stand.jpg', 'havana/drone-grey-on-scale.jpg')]
    s = Image.new('RGB', (1980, 1920), (255, 255, 255))
    s.paste(im, (0, 0))
    for i, r in enumerate(ref):
        s.paste(r, (1080, 640 * i))
    s.save(out)


if __name__ == '__main__':
    sheet(sys.argv[1] if len(sys.argv) > 1 else '/tmp/drone.jpg')
