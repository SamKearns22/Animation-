#!/usr/bin/env python3
"""MAP  people_child: a child's head for the people kit (The Patriot Christmas Special, 23 Dec), `head: child AGE` in a people file.
A child is not a small adult: a round skull big for the body, eyes at or below the middle, wide apart and large, a tiny
nose, full cheeks, a small chin, a short thin neck (the younger, the more of each: AGE 4 to 12).

  child_head(...) ... the front head (people._head_parts 'child')
  turned(...) ....... views.TURNED_HEADS 'child': three-quarter, side and the two back views
  install() ......... hangs `turned` (people.install calls it)
  Reads the kit's face words: wide, brow_up, frown, corners, mouth 'v:X', look, gaze_dy, squint, lid4, blink; tears (0..1)
  Hair: the file's own styles: short, crop, side, bob, long, bun, bunches (two, tied)
"""
import math

import faces as FA
from ink import INK, curve, open_curve

ANG = {'front': 0.0, 'three': 45.0, 'side': 90.0, 'three_back': 135.0, 'back': 180.0}
dk = lambda c, k=0.72: tuple(max(0, min(255, int(v * k))) for v in c)   # noqa: E731


class Head:
    """Where everything sits: u across the face (-1..1 of its half width at the eyes), v down it (0 crown, 1 chin)."""

    def __init__(self, sp, view, hx, hy):
        a = min(12.0, max(4.0, float(sp.get('child_age', 7))))
        y = self.young = (12.0 - a) / 8.0                      # 1 at four years old, 0 at twelve
        self.H = 236.0 + 44.0 * y                              # crown to chin, person units (an adult's is about 215)
        self.W = self.H * (0.385 + 0.045 * y)                  # half the width at its widest
        self.D = self.W * 1.10                                 # half its depth
        self.top = hy + 106.0 - self.H                         # the chin where every head's chin sits
        self.hx, self.view, self.th = hx, view, math.radians(ANG[view])
        self.ft = math.radians(33.0) if view == 'three' else self.th     # the face reads best a little less turned than the skull
        self.eye, self.brow = 0.575 + 0.035 * y, 0.475 + 0.045 * y
        self.nose, self.mouth = 0.725 + 0.012 * y, 0.835

    def y(self, v):
        return self.top + v * self.H

    def on(self, u, v):
        """A point of the face on the page; u in face half widths, carried round the head."""
        s, c = math.sin(self.ft), math.cos(self.ft)
        f = math.asin(max(-1.0, min(1.0, u)))
        return self.hx + self.W * math.sin(f) * c + self.D * 0.90 * math.cos(f) * s, self.y(v)

    def seen(self, u):
        return math.cos(math.asin(max(-1.0, min(1.0, u))) + self.ft) > 0.12

    def thin(self, u):
        """How much a small thing on the face narrows there."""
        return max(0.42, math.cos(math.asin(max(-1.0, min(1.0, u))) + self.ft))


def outline(h):
    """The face and skull as one closed shape."""
    W, D, y, k = h.W, h.D, h.y, h.young
    X = lambda v: h.hx + v                                                              # noqa: E731
    if h.view in ('front', 'back'):
        r = [(0.0, 0.0), (.42, .035), (.78, .165), (.985, .36), (1.0, .52), (.965, .66 + .02 * k), (.80, .82 + .02 * k), (.46, .95), (.17, .998), (0.0, 1.0)]
        return curve([(X(W * a), y(b)) for a, b in r] + [(X(-W * a), y(b)) for a, b in r[-2:0:-1]], 4)
    if h.view == 'three':
        r = [(-.10, 0.0), (.42, .03), (.80, .16), (.965, .34), (.945, .50), (.90, .565), (.985, .68), (.93, .80), (.80, .91), (.60, .985), (.42, 1.0),
             (.16, .975), (-.20, .885), (-.62, .80), (-.92, .64), (-1.03, .44), (-.90, .20), (-.56, .055)]
        return curve([(X(W * a), y(b)) for a, b in r], 4)
    if h.view == 'side':                                       # a round forehead, a dip, a snub nose, full lips, a small chin
        r = [(-.08, 0.0), (.40, .03), (.76, .14), (.93, .30), (.945, .44), (.885, .545), (.90, .60), (1.005, .69), (1.02, .722), (.925, .752), (.935, .80),
             (.95, .818), (.895, .838), (.915, .868), (.85, .895), (.87, .94), (.76, .992), (.56, .985), (.22, .90), (-.18, .82), (-.62, .80),
             (-.93, .62), (-1.02, .42), (-.90, .20), (-.52, .045)]
        return curve([(X(D * a), y(b)) for a, b in r], 3)
    r = [(.05, 0.0), (-.45, .04), (-.86, .19), (-1.02, .42), (-.95, .63), (-.70, .80), (-.30, .89), (.18, .95), (.50, .97), (.70, .90), (.86, .76), (.93, .60), (.985, .42), (.88, .18), (.50, .04)]
    return curve([(X(W * a), y(b)) for a, b in r], 4)


def _ear(p, h, skin):
    s, c = math.sin(h.th), math.cos(h.th)
    for sg in (-1, 1):
        if h.view == 'front' or h.view == 'back':
            x = h.hx + sg * h.W * 1.0
        elif sg < 0 and h.view in ('three', 'side'):           # our near ear, on the side of the head
            x = h.hx + {'three': -h.W * .52, 'side': -h.D * .06}[h.view]
        elif sg < 0 and h.view == 'three_back':
            x = h.hx + h.W * .50
        else:
            continue
        rx, ry = h.H * (.040 if h.view in ('front', 'back') else .05), h.H * .072
        p.poly(curve([(x + rx * math.cos(q), h.y(.625) + ry * math.sin(q) * (1.0 if math.sin(q) < 0 else .86)) for q in [i * math.pi / 5 for i in range(10)]], 3), skin, INK, 2.3)
        if h.view not in ('back', 'front'):
            p.line(open_curve([(x + rx * .5, h.y(.60)), (x - rx * .1, h.y(.592)), (x - rx * .3, h.y(.63)), (x + rx * .1, h.y(.655))], 3), dk(skin, .74), 1.6)


def _eyes(p, h, sp):
    fc = sp.get('kit_face') or {}
    iris, skin = fc.get('iris', (90, 80, 60)), sp['skin']
    wide = max(0.0, min(1.0, sp.get('wide', 0.0) or 0.0))
    w, ht = h.W * .215, h.H * (.052 + .006 * h.young) * (1 + .42 * wide)
    st = dict(lid=sp.get('lid4', .04) * (1 - wide), look=sp.get('look', 0.0), squint=sp.get('squint', 0.0), closed=sp.get('blink', False), gaze_dy=sp.get('gaze_dy', 0.0))
    for sg in (-1, 1):
        u = sg * .47
        if not h.seen(u):
            continue
        x, y = h.on(u, h.eye)
        k = h.thin(u)
        if h.view == 'side':
            x, k = h.hx + h.D * .70, .60
        FA.eye(p, x, y, sg, w * k, ht, iris, st, dk(skin, .82), liner=2.6, iris_r=1.0 / (1 + .42 * wide), pupil_r=.50 / (1 + .42 * wide), lashes='lid' if fc.get('lashes') else False)
        t = sp.get('tears', 0.0)
        if t:
            p.poly(curve([(x - 5, y + ht * .9), (x + 5, y + ht * .9), (x + 7, y + ht + 15 * t), (x, y + ht + 22 * t), (x - 7, y + ht + 15 * t)], 3), (206, 228, 240), (120, 150, 172), 1.4)


def _brows(p, h, sp):
    c = (sp.get('kit_face') or {}).get('brows') or dk(sp.get('hair_c', (60, 44, 34)), .85)
    up, fr = sp.get('brow_up', 0.0), sp.get('frown', 0.0)
    up = up if isinstance(up, (tuple, list)) else (up, up)
    sad = max(0.0, -sp.get('corners', 0.0)) * .022 * (1 if fr < .03 else 0)       # upset: the inner ends rise
    for i, sg in enumerate((-1, 1)):
        if not h.seen(sg * .47):
            continue
        pts = []
        for s, dv in ((.24, fr * .9 - sad), (.47, -.022 + fr * .2), (.72, sad * .7 - fr * .1)):
            x, y = h.on(sg * s, h.brow - up[i] * 1.1 + dv)
            if h.view == 'side':
                x = h.hx + h.D * (.90 - (s - .24) * .68)
            pts.append((x, y))
        p.line(open_curve(pts, 4), c, 5.4)


def _nose(p, h, sp):
    if h.view == 'side':
        p.line(open_curve([(h.hx + h.D * .885, h.y(h.nose + .006)), (h.hx + h.D * .86, h.y(h.nose - .012)), (h.hx + h.D * .88, h.y(h.nose - .03))], 3), dk(sp['skin'], .62), 1.8)
        return
    x, y = h.on(0.0, h.nose)
    a = h.W * .085
    if h.view == 'front':
        p.line(open_curve([(x - a, y - 6), (x - a * .7, y + 3), (x, y + 6), (x + a * .7, y + 3), (x + a, y - 6)], 3), dk(sp['skin'], .58), 2.4)
    else:
        x += h.W * .10
        p.line(open_curve([(x - a * .3, y - 20), (x + a * 1.05, y - 5), (x + a * .5, y + 5), (x - a * .7, y + 3)], 3), dk(sp['skin'], .52), 2.4)


OPEN = {'O': (.17, .078), 'U': (.12, .05), 'AI': (.22, .075), 'E': (.25, .050), 'L': (.20, .05), 'WQ': (.12, .045), 'FV': (.2, .025), 'MBP': (0, 0), 'rest': (0, 0)}


def _mouth(p, h, sp):
    m = sp.get('mouth', 'rest')
    kind = m[2:] if isinstance(m, str) and m.startswith('v:') else 'rest'
    lip = (sp.get('kit_face') or {}).get('lip', (200, 130, 120))
    lip = lip if isinstance(lip, tuple) else (200, 130, 120)
    c = sp.get('corners', 0.0)
    x, y = h.on(0.0, h.mouth)
    k = h.thin(0.0) if h.view != 'side' else .5
    if h.view == 'three':
        x -= h.W * .02
    if h.view == 'side':
        x = h.hx + h.D * .80
    rw, rh = OPEN.get(kind, (.2, .05))
    if rh:
        w, d = h.W * rw * 1.15 * max(.62, k), h.H * rh
        ring = [(x + w * math.cos(q), y + d * .30 + d * math.sin(q) * (1.0 if math.sin(q) > 0 else .82) - c * 6 * abs(math.cos(q)) ** 2) for q in [i * math.pi / 9 for i in range(18)]]
        p.poly(curve(ring, 3), (84, 30, 36), INK, 2.3)
        p.poly(curve([(x + w * .62 * math.cos(q), y + d * .92 + d * .30 * math.sin(q)) for q in [i * math.pi / 6 for i in range(12)]], 3), (204, 104, 104), None)
        if kind in ('AI', 'E'):
            p.poly([(x - w * .66, y - d * .30), (x + w * .66, y - d * .30), (x + w * .56, y - d * .02), (x - w * .56, y - d * .02)], (250, 248, 240), None)
        return
    w = h.W * .27 * max(.62, k)
    pts = [(x - w, y - c * 8), (x - w * .5, y + c * 1.5), (x, y + c * 4), (x + w * .5, y + c * 1.5), (x + w, y - c * 8)]
    if h.view == 'side':
        pts = [(x - w * .6, y - c * 9), (x + w * .1, y - c * 1), (h.hx + h.D * .895, h.y(.838))]
    p.line(open_curve(pts, 4), INK, 2.6)
    if h.view != 'side':
        p.line(open_curve([(x - w * .4, y + 11 + c * 2), (x, y + 13.5 + c * 2), (x + w * .4, y + 11 + c * 2)], 3), dk(lip, .86), 2.6)


# ================================================================================================ hair
def _hair_behind(p, h, sp, style, c):
    """What falls behind the head: long hair, a bob, two bunches, a bun."""
    W, y = h.W, h.y
    X = lambda v: h.hx + v * W                                                          # noqa: E731
    m = {'front': 0.0, 'three': -.30, 'side': -.46, 'three_back': .22, 'back': 0.0}[h.view]
    if style in ('long', 'bob'):
        low = 1.30 if style == 'long' else .92
        half = 1.13 if h.view in ('front', 'back') else .86
        if h.view == 'front':                                  # two falls, one each side: the neck and collar show between
            for sg in (-1, 1):
                p.poly(curve([(X(sg * .30), y(.02)), (X(sg * .86), y(.10)), (X(sg * 1.12), y(.40)), (X(sg * 1.17), y(low * .75)), (X(sg * 1.06), y(low)), (X(sg * .74), y(low + .02)),
                              (X(sg * .70), y(.90)), (X(sg * .60), y(.50))], 4), dk(c, .84), INK, 2.5)
            return
        p.poly(curve([(X(m - half), y(.40)), (X(m - half * .72), y(.08)), (X(m), y(-.03)), (X(m + half * .72), y(.08)), (X(m + half), y(.40)), (X(m + half * 1.03), y(low * .75)),
                      (X(m + half * .84), y(low)), (X(m), y(low + .03)), (X(m - half * .84), y(low)), (X(m - half * 1.03), y(low * .75))], 4), dk(c, .84), INK, 2.5)
    elif style == 'bunches':
        for sg in (-1, 1):
            x0 = {'front': sg * 1.18, 'three': -.94 if sg < 0 else 1.05, 'side': -.62, 'three_back': -1.08 if sg < 0 else .8, 'back': sg * 1.18}[h.view]
            if h.view in ('side',) and sg > 0:
                continue
            p.poly(curve([(X(x0 - .10), y(.36)), (X(x0 + .16), y(.38)), (X(x0 + .30), y(.60)), (X(x0 + .12), y(.86)), (X(x0 - .16), y(.84)), (X(x0 - .30), y(.56))], 4), c, INK, 2.4)
            p.ell(X(x0 - sg * .10 if h.view != 'side' else x0), y(.40), W * .11, W * .10, tuple(sp.get('tie_c', (232, 96, 130))), INK, 1.8)
    elif style == 'bun':
        x0 = {'front': 0.0, 'three': -.26, 'side': -.52, 'three_back': .2, 'back': 0.0}[h.view]
        p.ell(X(x0), y(-.04), W * .36, W * .33, c, INK, 2.4)


def _cap(h, style):
    """The hair on the head: its lower edge over the forehead (or the nape) and its outer edge just past the skull."""
    W, y = h.W, h.y
    X = lambda v: h.hx + v * W                                                          # noqa: E731
    g = .045 if style in ('crop',) else .075
    if h.view == 'front':
        side = {'long': .62, 'bob': .62, 'crop': .46}.get(style, .53)
        out = [(-1.0 - g, side), (-1.02 - g, .34), (-.80 - g, .12), (-.42, -g * .55), (0, -g * .8), (.42, -g * .55), (.80 + g, .12), (1.02 + g, .34), (1.0 + g, side)]
        inn = {'side': [(.92, .44), (.86, .33), (.40, .30), (-.10, .235), (-.46, .20), (-.80, .34), (-.92, .44)],
               'crop': [(.93, .37), (.82, .27), (.40, .215), (0, .205), (-.40, .215), (-.82, .27), (-.93, .37)],
               'short': [(.92, .44), (.84, .345), (.55, .375), (.28, .315), (0, .36), (-.30, .31), (-.55, .365), (-.84, .33), (-.92, .44)]}.get(
                   style, [(.93, .50), (.80, .34), (.42, .245), (.06, .165), (-.42, .245), (-.80, .34), (-.93, .50)])
    elif h.view == 'three':
        out = [(-.40, .70), (-.80, .74), (-1.03 - g, .56), (-1.06 - g, .40), (-.94 - g, .17), (-.55, -g * .3), (-.05, -g * .85), (.46, -g * .1), (.86, .13), (.975, .30)]
        inn = [(.84, .30), (.50, .285), (.14, .25), (-.10, .33), (-.26, .47), (-.36, .52)] if style != 'crop' else [(.80, .235), (.42, .21), (.08, .24), (-.14, .33), (-.24, .47), (-.36, .52)]
    elif h.view == 'side':
        k = h.D / W
        out = [(-.10 * k, .73), (-.52 * k, .83), (-.95 * k - g, .64), (-1.05 * k - g, .42), (-.93 * k - g, .18), (-.52 * k, -.01 - g * .3), (-.06 * k, -g * .8), (.42 * k, -g * .1), (.79 * k, .115), (.93 * k, .26)]
        inn = [(.74 * k, .29), (.45 * k, .30), (.26 * k, .37), (.20 * k, .50), (.05 * k, .53)]
    elif h.view == 'three_back':
        out = [(.40, .74), (.10, .88), (-.42, .87), (-.82, .75), (-1.0 - g, .58), (-1.05 - g, .41), (-.89 - g, .17), (-.46, .01), (.05, -g * .8), (.54, 0), (.90, .16), (.99, .36)]
        inn = [(.88, .38), (.74, .48), (.62, .53)]
    else:
        out = [(-.62, .86), (-1.0 - g, .60), (-1.02 - g, .36), (-.80 - g, .12), (-.42, -g * .55), (0, -g * .8), (.42, -g * .55), (.80 + g, .12), (1.02 + g, .36), (1.0 + g, .60), (.62, .86), (0, .93)]
        inn = []
    return [(X(a), y(b)) for a, b in out], [(X(a), y(b)) for a, b in inn]


def _hair(p, h, sp, style, c):
    out, inn = _cap(h, style)
    if inn:
        p.poly(open_curve(out, 4) + open_curve(inn, 4), c, INK, 2.4)
    else:
        p.poly(curve(out, 4), c, INK, 2.4)
    X = lambda v: h.hx + v * h.W                                                        # noqa: E731
    tone = dk(c, .74) if sum(c) > 180 else tuple(min(255, v + 34) for v in c)
    m = {'front': 0.0, 'three': .18, 'side': .1, 'three_back': -.1, 'back': 0.0}[h.view]
    for a in (-.55, -.2, .2, .55):
        p.line(open_curve([(X(m + a * .55), h.y(.02 + .05 * abs(a))), (X(m + a * .86), h.y(.09)), (X(m + a), h.y(.17 + .03 * abs(a)))], 3), tone, 1.6)


# ================================================================================================ the head
def _draw(p, sp, view, hx, hy):
    h = Head(sp, view, hx, hy)
    style = sp.get('child_hair', 'short')
    c, skin = tuple(sp.get('hair_c', (90, 60, 40))), tuple(sp['skin'])
    back = view in ('back', 'three_back')
    if not (back and style in ('long', 'bob')):
        _hair_behind(p, h, sp, style, c)
    covered = style in ('long', 'bob')
    if view in ('front', 'back') and not covered:
        _ear(p, h, skin)
    p.poly(outline(h), skin, INK, 2.6)
    if not back:
        for sg in (-1, 1):                                     # a child's flushed cheeks, flat
            if h.seen(sg * .62) and view != 'side':
                x, y = h.on(sg * .62, .735)
                p.ell(x, y, h.W * .15 * h.thin(sg * .62), h.H * .036, tuple(int(a * .82 + b * .18) for a, b in zip(skin, (226, 96, 92))), None)
        if (sp.get('kit_face') or {}).get('freckles'):
            for i in range(14):
                u, v = (((i * 37) % 13) / 13 - .5) * 1.25, .655 + ((i * 17) % 7) / 7 * .085
                if h.seen(u) and view != 'side' and abs(u) > .1:
                    x, y = h.on(u, v)
                    p.ell(x, y, 2.0, 2.0, dk(skin, .78), None)
        _nose(p, h, sp)
        _mouth(p, h, sp)
        _eyes(p, h, sp)
        _brows(p, h, sp)
    _hair(p, h, sp, style, c)
    if back and covered:
        _hair_behind(p, h, sp, style, c)
        m = {'three_back': .22, 'back': 0.0}[view]
        for a in (-.5, 0.0, .5):
            p.line(open_curve([(hx + (m + a * .7) * h.W, h.y(.14)), (hx + (m + a) * h.W, h.y(.5)), (hx + (m + a) * h.W, h.y(.8 if style == 'bob' else 1.12))], 4), dk(c, .66), 1.7)
    if view in ('three', 'side', 'three_back') and not covered:
        _ear(p, h, skin)


def child_head(img, p, sp, t, hx, hy):
    _draw(p, sp, 'front', hx, hy)


def turned(img, p, sp, t, view, hx, hy):
    import views as VD
    if sp.get('kit_head') != 'child' or view not in ANG:
        return VD.NOT_MINE
    _draw(p, sp, view, hx, hy)


def install():
    import views as VD
    VD.TURNED_HEADS['child'] = turned
