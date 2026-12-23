#!/usr/bin/env python3
"""MAP  people_child: a child's head for the people kit (The Patriot Christmas Special, 23 Dec), `head: child AGE` in a people file.
A child is not a small adult: a round skull big for the body, features low on the face, a small nose, full cheeks, a small
chin, a short thin neck (the younger, the more of each: AGE 4 to 12). But it is the SAME drawing style (Sam's note 7, 23 Dec):
the head is the adults' own solid head (turnhead) in a child's measures, and the eyes, brows, nose, lips and ears are the
adults' own drawing (faces, turnhead), never redrawn here. Only the measures and the hair live in this file.

  Head(sp, view, hx, hy) ... the measures: layout() the face's rows and widths, profile() the skull side on, frame() the solid
  child_head(...) .......... the front head (people._head_parts 'child')
  turned(...) .............. views.TURNED_HEADS 'child': three-quarter, side and the two back views
  install() ................ hangs `turned` (people.install calls it)
  Reads the kit's face words: wide, brow_up, frown, corners, smile, mouth 'v:X', look, gaze_dy, squint, lid4, blink; tears (0..1)
  Hair: the file's own styles: short, crop, side, bob, long, bun, bunches (two, tied)
"""
import math

from contextlib import contextmanager

import faces as FA
import turnhead as TH
from ink import INK, curve, open_curve

dk = lambda c, k=0.72: tuple(max(0, min(255, int(v * k))) for v in c)   # noqa: E731


FRONT = [(0.0, 0.0), (.42, .035), (.78, .165), (.985, .36), (1.0, .52), (.965, .67), (.80, .83), (.46, .95), (.17, .998), (0.0, 1.0)]
#        the face from the front: (half widths across, share of the head down) of its own half width and height


class Head:
    """The child's measures. v runs down the head from 0 the crown to 1 the chin (the hair's shapes use it); the solid
    head's own rows are the adults' (faces.layout: 0 the forehead's top, about 1 the chin), joined by row()."""

    def __init__(self, sp, view, hx, hy):
        a = min(12.0, max(4.0, float(sp.get('child_age', 7))))
        y = self.young = (12.0 - a) / 8.0                      # 1 at four years old, 0 at twelve
        self.H = 236.0 + 44.0 * y                              # crown to chin, person units (an adult's is about 215)
        self.W = self.H * (0.385 + 0.045 * y)                  # half the width at its widest
        self.S = self.H / 1.46                                 # the solid head's unit (turnhead.H while it is drawn)
        self.top = hy + 106.0 - self.H                         # the chin where every head's chin sits
        self.hx, self.view, self.sp = hx, view, sp
        self.eye, self.brow = 0.575 + 0.03 * y, 0.482 + 0.035 * y
        self.nose, self.mouth = 0.732 + 0.01 * y, 0.832

    def y(self, v):
        return self.top + v * self.H

    @staticmethod
    def row(v):
        return -0.42 + 1.46 * v

    def layout(self):
        """The adults' face layout (faces.layout) with a child's rows and sizes: one drawing style, other measures."""
        fc = self.sp.get('kit_face') or {}
        m = dict(FA.AVG)
        for k, v in (fc.get('m') or {}).items():
            m[k] += v
        L, w, y = FA.layout(m), self.W / self.S, self.young
        eye = self.row(self.eye)
        L.update(fw=2 * w, fhw=1.9 * w, jw=1.55 * w, ecx=w * .43, ew=.232 + .018 * y, eh=.086 + .01 * y, eye_y=eye, lid_top=eye - .034,
                 brow_y=self.row(self.brow), nose_y=self.row(self.nose), nw=.185, mw=.265)
        lip = self.row(self.mouth)
        L.update(lip0=lip - .032, lip13=lip, lip17=lip + .048)
        return L

    def profile(self, L):
        """The skull side on (turnhead's profile): a high round forehead, no brow ridge, a short nose, a small chin, a
        deep skull."""
        e, n, m = L['eye_y'], L['nose_y'], L['lip13']
        k = self.W / self.S / .5 * 1.02
        z = lambda q: [(v, d * k) for v, d in q]                                       # noqa: E731
        front = [(-.42, -.02), (-.413, .08), (-.395, .18), (-.35, .30), (-.28, .405), (-.18, .495), (-.06, .555), (.08, .585), (.22, .59), (e - .10, .575), (e, .525),
                 (n - .06, .535), (n + .01, .55), (m - .035, .575), (m - .005, .56), (m + .04, .565), (m + .085, .515), (m + .15, .525), (1.0, .475), (1.04, .39)]
        back = [(-.42, -.02), (-.413, -.11), (-.395, -.20), (-.35, -.32), (-.28, -.425), (-.18, -.52), (-.06, -.58), (.08, -.605), (.24, -.595), (.38, -.55),
                (.50, -.48), (.60, -.40), (.68, -.33), (.75, -.27), (.80, -.10), (.835, .03), (.87, .11), (.93, .21), (.99, .31), (1.04, .39)]
        return dict(TH.TEMPLATE, front=z(front), back=z(back), crown=[(-.42, 0.0), (-.4199, 0.0)], chin=[(.93, .21 * k), (.98, .155 * k), (1.02, .085 * k), (1.04, 0.0)],
                    back_w=[(.55, .5 * k), (.66, .36 * k), (.76, .2 * k), (1.04, .18 * k)], bottom=1.04, sockets=.055,
                    nose_tip=.062 + .02 * (1 - self.young), nose_v=.035, nose_ball=.9, volume=.02)

    def widths(self):
        return [(self.row(min(1.0, max(0.0, v))), max(0.0, u) * self.W / self.S) for u, v in open_curve(FRONT, 8)]

    @contextmanager
    def frame(self):
        """The solid head (turnhead.TurnFace) in a child's measures, the kit's face size set to it while it is drawn."""
        old = FA.H, TH.H
        FA.H = TH.H = self.S
        try:
            L = self.layout()
            f = TH.TurnFace(self.hx, 0.0, TH.YAW.get(self.view, 0), L, self.profile(L), self.widths())
            f.top = self.top + .42 * self.S
            yield f, L
        finally:
            FA.H, TH.H = old


# ================================================================================================ hair
def _bunch(p, h, sp, x0, c, sg=0):
    X, y = lambda v: h.hx + v * h.W, h.y                                                # noqa: E731
    p.poly(curve([(X(x0 - .10), y(.36)), (X(x0 + .16), y(.38)), (X(x0 + .30), y(.60)), (X(x0 + .12), y(.86)), (X(x0 - .16), y(.84)), (X(x0 - .30), y(.56))], 4), c, INK, 2.4)
    p.ell(X(x0 - sg * .10), y(.40), h.W * .11, h.W * .10, tuple(sp.get('tie_c', (232, 96, 130))), INK, 1.8)


def _hair_behind(p, h, sp, style, c):
    """What falls behind the head: long hair, a bob, two bunches, a bun."""
    W, y = h.W, h.y
    X = lambda v: h.hx + v * W                                                          # noqa: E731
    m = {'front': 0.0, 'three': -.30, 'side': -.46, 'three_back': .22, 'back': 0.0}[h.view]
    if style == 'long':
        return
    if style == 'bob':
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
            x0 = {'front': sg * 1.18, 'three': None if sg < 0 else 1.05, 'side': None, 'three_back': -1.08 if sg < 0 else .8, 'back': sg * 1.18}[h.view]
            if x0 is not None:
                _bunch(p, h, sp, x0, c, sg)
    elif style == 'bun':
        x0 = {'front': 0.0, 'three': -.26, 'side': -.52, 'three_back': .2, 'back': 0.0}[h.view]
        p.ell(X(x0), y(-.04), W * .36, W * .33, c, INK, 2.4)


def _cap(h, style):
    """The hair over the front of the head, one closed shape in the solid head's own units (u across, v its row): its outer edge
    just past the skull, its lower edge over the forehead. The same shape is carried round for every turned view."""
    k = h.W / h.S
    g = .045 if style == 'crop' else .075
    side = {'long': .62, 'bob': .62, 'crop': .46}.get(style, .53)
    out = [(-1.0 - g * .4, side), (-1.02 - g * .6, .34), (-.80 - g, .12), (-.42, -g * .55), (0, -g * .8), (.42, -g * .55), (.80 + g, .12), (1.02 + g * .6, .34), (1.0 + g * .4, side)]
    inn = {'side': [(.92, .44), (.86, .33), (.40, .30), (-.10, .235), (-.46, .20), (-.80, .34), (-.92, .44)],
           'crop': [(.93, .37), (.82, .27), (.40, .215), (0, .205), (-.40, .215), (-.82, .27), (-.93, .37)],
           'short': [(.92, .44), (.84, .345), (.55, .375), (.28, .315), (0, .36), (-.30, .31), (-.55, .365), (-.84, .33), (-.92, .44)]}.get(
               style, [(.93, .50), (.80, .34), (.42, .245), (.06, .165), (-.42, .245), (-.80, .34), (-.93, .50)])
    return [(a * k, h.row(b)) for a, b in open_curve(out, 4) + open_curve(inn, 4)]


def _hair(img, p, h, f, L, sp, style, c):
    if style == 'long':                                        # the adults' solid long cut: one shape for every view
        import hair3d
        hair3d.draw(img, p, f, hair3d.for_person('long_b', sp), c, [(x, y) for x, y, _, _ in TH.silhouette(f)])
        return
    cap = _cap(h, style)
    if h.view == 'front':
        p.poly([(f.cx + u * TH.H, f.top + v * TH.H) for u, v in cap], c, INK, 2.4)
        tone = dk(c, .74) if sum(c) > 180 else tuple(min(255, v + 34) for v in c)
        for a in (-.55, -.2, .2, .55):
            p.line(open_curve([(h.hx + a * .55 * h.W, h.y(.02 + .05 * abs(a))), (h.hx + a * .86 * h.W, h.y(.09)), (h.hx + a * h.W, h.y(.17 + .03 * abs(a)))], 3), tone, 1.6)
        return
    ear = (L['eye_y'] + L['nose_y']) / 2
    prof = dict(f.prof, hair_low=ear - .02, nape=.72 if style != 'crop' else .64, volume=.05 if style != 'crop' else .03)
    if h.view in ('back', 'three_back'):
        cap = []
    TH.hair(img, p, f, [f.pts([(u, max(v, -.40)) for u, v in cap])] if cap else [], c, prof)


# ================================================================================================ the head
def _tears(p, f, L, sp):
    t = sp.get('tears', 0.0)
    if not t:
        return
    for sg in (-1, 1):
        if f.k(sg * L['ecx'], L['eye_y']) < .3:
            continue
        x, y = f(sg * L['ecx'], L['eye_y'] + L['eh'] * .55)
        p.poly(curve([(x - 5, y), (x + 5, y), (x + 7, y + 15 * t), (x, y + 22 * t), (x - 7, y + 15 * t)], 3), (206, 228, 240), (120, 150, 172), 1.4)


class _Lower:
    """The frame with every row moved down (the adults' front ears sit at their own row)."""
    tq = 0.0

    def __init__(self, f, dv):
        self.f, self.dv = f, dv

    def __call__(self, u, v):
        return self.f(u, v + self.dv)


def _nose(p, f, L, skin, view):
    """A child's short nose, turned: no bridge line, the tip turned up a little, a soft wing (the adults' line and colours)."""
    ny, t = L['nose_y'], f.prof['nose_tip']
    top = .13 if view == 'side' else .085
    ridge = [f.at(0.0, ny - top, .0 if view == 'side' else t * .45), f.at(0.0, ny - .066, t * .5), f.at(0.0, ny - .044, t * .88), f.at(0.0, ny - .026, t), f.at(0.0, ny - .008, t * .84), f.at(0.0, ny + .004, t * .42), f.at(0.0, ny + .008, 0.0)]
    line = open_curve(ridge, 5)
    p.poly(line + [f.at(-.05, ny + .008, 0.0), f.at(-.05, ny - top, 0.0)], skin, None)
    p.line(line, INK, 2.0)
    w = L['nw']
    p.line(open_curve([f.at(-w * .28, ny - .045, .02), f.at(-w * .42, ny - .024, .02), f.at(-w * .27, ny - .002, .02)], 4), dk(skin, .62), 1.7)


def _face(img, p, f, L, sp, view, head):
    """The adults' own face drawing, on the child's head."""
    import people_parts as PP
    import people_turned as PT
    fc, skin = sp.get('kit_face') or {}, sp['skin']
    iris, lip = fc.get('iris', (90, 80, 60)), fc.get('lip')
    lip = lip if isinstance(lip, tuple) else (200, 130, 120)
    brow, thick = fc.get('brow') or dk(sp.get('hair_c', (60, 44, 34)), .85), fc.get('brow_thick', .035)
    if fc.get('freckles') and view != 'side':
        for i in range(14):
            u, v = (((i * 37) % 13) / 13 - .5) * 1.1 * L['fw'] * .5, L['eye_y'] + .085 + ((i * 17) % 7) / 7 * .12
            if f.k(u, v) > .25 and abs(u) > .05:
                x, y = f(u, v)
                p.ell(x, y, 2.0, 2.0, dk(skin, .78), None)
    up, fr = sp.get('brow_up', 0.0), sp.get('frown', 0.0)
    if view == 'front':
        FA.eyes(p, f, L, dict(sp, lid4=sp.get('lid4', .1), gaze_dy=PP.gaze(L, PP.eyes_dy(sp)), tears=0), iris, dk(skin, .8), liner=2.6,
                lashes='lid' if fc.get('lashes') else False, wide=max(0.0, min(1.0, sp.get('wide', 0.0) or 0.0)))
        FA.brows(p, f, L, brow, thick, up, fr)
        FA.nose(p, f, L, skin, 'snub')
        FA.lips(p, f, L, dict(sp, smile=sp.get('smile', -.2)), lip, (f(0.0, L['lip13'])[0], f(0.0, L['lip13'])[1] - 6))
    else:
        st, up, fr = PT._mood(dict(sp, _faithful=True), f)
        TH.eyes(p, f, L, st, iris, skin)
        if view == 'three':
            TH.inside(img, p, head, lambda q: TH.brows(q, f, L, brow, up, fr, thick, True))
        else:
            TH.brows(p, f, L, brow, up, fr, thick, True)
        _nose(p, f, L, skin, view)
        fm, Lm = TH.mouth_frame(f, L, sp.get('corners', 0.0))
        x, y = f(0.0, L['lip13'])
        if view == 'side':                                     # side on, the lips stop at the face's own edge
            TH.inside(img, p, head, lambda q: TH.mouth(q, f, L, sp, lip, lambda: PT._rest(q, fm, Lm, sp, x, y, lip)))
        else:
            TH.mouth(p, f, L, sp, lip, lambda: PT._rest(p, fm, Lm, sp, x, y, lip))
    _tears(p, f, L, sp)


def _draw(img, p, sp, view, hx, hy):
    h = Head(sp, view, hx, hy)
    style = sp.get('child_hair', 'short')
    c, skin = tuple(sp.get('hair_c', (90, 60, 40))), tuple(sp['skin'])
    back = view in ('back', 'three_back')
    covered = style in ('long', 'bob')
    if not (back and covered):
        _hair_behind(p, h, sp, style, c)
    with h.frame() as (f, L):
        if view == 'front' and not covered:
            FA.ears(p, _Lower(f, (L['eye_y'] + L['nose_y']) / 2 - .42), L, skin, 0.0)
        poly = TH.outline(p, f, view, skin, ink=False)
        if not back:
            _face(img, p, f, L, sp, view, poly)
        TH.outline(p, f, view, skin, fill=False)
        if back:
            TH.neck_over(p, f, view, sp.get('neck_c', skin), nw=sp.get('neck_w', 1.0), v_end=.99)
        _hair(img, p, h, f, L, sp, style, c)
        if back and covered:
            _hair_behind(p, h, sp, style, c)
            m = {'three_back': .22, 'back': 0.0}[view]
            for a in (-.5, 0.0, .5):
                p.line(open_curve([(hx + (m + a * .7) * h.W, h.y(.14)), (hx + (m + a) * h.W, h.y(.5)), (hx + (m + a) * h.W, h.y(.8 if style == 'bob' else 1.12))], 4), dk(c, .66), 1.7)
        if view != 'front' and not covered:
            TH.ear(p, f, skin, v=(L['eye_y'] + L['nose_y']) / 2)
            if view == 'back':
                TH.ear(p, f, skin, v=(L['eye_y'] + L['nose_y']) / 2, deg=91)
        if style == 'bunches' and view in ('three', 'side'):    # the near one hangs in front, over the ear's back
            _bunch(p, h, sp, {'three': -.86, 'side': -.50}[view], c)


def child_head(img, p, sp, t, hx, hy):
    _draw(img, p, sp, 'front', hx, hy)


def turned(img, p, sp, t, view, hx, hy):
    import views as VD
    if sp.get('kit_head') != 'child' or view not in TH.YAW:
        return VD.NOT_MINE
    _draw(img, p, sp, view, hx, hy)


def install():
    import views as VD
    VD.TURNED_HEADS['child'] = turned
