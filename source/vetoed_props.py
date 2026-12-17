#!/usr/bin/env python3
"""vetoed_props: Vetoed's hand props, drawn in the holder's own screen space like prepper_cast.glock (a draw(p, j2)
put in the pose's j['props']): the axe, the kerosene bottle, the matchbox and a lit match, the bill held in two hands.
Flat house style: flat fills, one ink outline. Sizes are real, in metres (a person unit is views.M_PER_UNIT times
the holder's height / 1.75: pass `f`).

MAP
  axe(aim3, f) ........... a felling axe (0.8 m hickory handle, steel head) through both fists, its head along aim3
  bottle(tilt, f, rec) ... a 1 L kerosene bottle in the right fist, tipped `tilt` degrees; rec['mouth'] = frame px
  matchbox(f) ............ the box in the left fist; match(lit, f): the match in the right fist, a flame when lit
  held_paper(f) .......... the bill held flat in front in both hands, its face to us
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import burnham as B              # noqa: E402
import views as V                # noqa: E402
import prepper_cast as C         # noqa: E402  _screen_dir, _one_hand (the Glock's way of holding)
from ed import INK               # noqa: E402

HICKORY, HICKORY_D = (196, 150, 92), (160, 116, 66)
STEEL, STEEL_L, STEEL_D = (120, 126, 134), (206, 212, 218), (70, 74, 80)
PLASTIC, CAP, LABEL, LABEL_D = (236, 240, 242), (196, 40, 36), (246, 206, 60), (40, 36, 30)
FUEL = (226, 168, 60)              # amber kerosene: reads against a navy suit
BOX, BOX_SIDE, MATCH, MATCH_HEAD = (66, 104, 170), (120, 74, 50), (232, 208, 160), (196, 40, 36)
FLAME, FLAME_IN = (238, 120, 30), (252, 214, 80)
PAPER, TYPE = (250, 250, 246), (150, 150, 150)


def _u(f):
    return 1.0 / (V.M_PER_UNIT * f)              # person units per metre (pass f / k to draw a prop k times life size)


def _between_fists(j2):
    (cR, dR, _), (cL, dL, _) = C._one_hand(j2, 'R'), C._one_hand(j2, 'L')
    return ((cR[0] + cL[0]) / 2, (cR[1] + cL[1]) / 2)


def axe(aim3, f=1.0):
    """The axe through both fists: the handle runs from 0.15 m behind the fists to its head 0.6 m along aim3 (body
    frame: x across, y down, z forward), the head square to the handle, the blade on the side away from the floor
    when raised and towards the desk when it bites (the side the handle turns from)."""
    def draw(p, j2):
        u = _u(f)
        c = _between_fists(j2)
        d, keep = C._screen_dir(j2, aim3)
        k = max(keep, 0.45)
        nx, ny = -d[1], d[0]
        if ny > 0:
            nx, ny = -nx, -ny
        P = lambda a, b: (c[0] + d[0] * a * u * k + nx * b * u, c[1] + d[1] * a * u * k + ny * b * u)   # noqa: E731
        hw = 0.018
        p.poly([P(-0.15, -hw), P(0.66, -hw * 0.8), P(0.66, hw * 0.8), P(-0.15, hw)], HICKORY, INK, 2.0)
        p.line([P(-0.12, 0.0), P(0.6, 0.0)], HICKORY_D, 1.2)
        head = [P(0.55, -0.05), P(0.68, -0.05), P(0.69, 0.0), P(0.73, 0.16), P(0.5, 0.16), P(0.54, 0.0)]
        p.poly(head, STEEL, INK, 2.2)                                   # cheek and bit, blade out to one side
        p.poly([P(0.5, 0.16), P(0.73, 0.16), P(0.715, 0.12), P(0.515, 0.12)], STEEL_L, None, 0)      # the edge
        p.poly([P(0.56, -0.05), P(0.67, -0.05), P(0.665, -0.09), P(0.565, -0.09)], STEEL_D, INK, 1.8)  # the poll
    draw.held = True
    return draw


def bottle(tilt=0.0, f=1.0, rec=None):
    """A 1 L plastic kerosene bottle (pale, a red cap, a yellow label with a black flame) in the right fist, tipped
    `tilt` degrees towards our left (0 upright); rec['mouth'] is its mouth in frame pixels (for the stream)."""
    def draw(p, j2):
        u = _u(f)
        c, _, _ = C._one_hand(j2, 'R')
        a = math.radians(tilt)
        up = (-math.sin(a), -math.cos(a))                   # the bottle's 'up' on screen
        rt = (-up[1], up[0])
        P = lambda x, y: (c[0] + (rt[0] * x + up[0] * y) * u, c[1] + (rt[1] * x + up[1] * y) * u)   # noqa: E731
        w, h = 0.045, 0.26
        body = [P(-w, -0.1), P(w, -0.1), P(w, h - 0.17), P(0.018, h - 0.09), P(0.018, h - 0.06),
                P(-0.018, h - 0.06), P(-0.018, h - 0.09), P(-w, h - 0.17)]
        p.poly(body, PLASTIC, INK, 2.0)
        level = min(h - 0.12, 0.1 + 0.04 * math.cos(a))
        p.poly([P(-w + 0.004, -0.096), P(w - 0.004, -0.096), P(w - 0.004, level), P(-w + 0.004, level)], FUEL, None, 0)
        p.poly([P(-w, -0.04), P(w, -0.04), P(w, 0.06), P(-w, 0.06)], LABEL, INK, 1.6)               # label
        p.poly([P(-0.012, -0.03), P(0.014, -0.03), P(0.016, 0.0), P(0.0, 0.045), P(-0.006, 0.012), P(-0.016, 0.0)],
               LABEL_D, None, 0)                                                                    # flame mark
        p.poly([P(-0.02, h - 0.06), P(0.02, h - 0.06), P(0.02, h - 0.03), P(-0.02, h - 0.03)], CAP, INK, 1.6)
        if rec is not None:
            mx, my = P(0.0, h - 0.03)
            rec['mouth'] = tuple(v / B.SS for v in p.cam.P(mx, my))
    draw.held = True
    return draw


def matchbox(f=1.0):
    def draw(p, j2):
        u = _u(f)
        c, _, _ = C._one_hand(j2, 'L')
        w, h = 0.055 * u, 0.036 * u
        p.poly([(c[0] - w / 2, c[1] - h), (c[0] + w / 2, c[1] - h), (c[0] + w / 2, c[1]), (c[0] - w / 2, c[1])],
               BOX, INK, 1.8)
        p.poly([(c[0] + w / 2 - 0.008 * u, c[1] - h), (c[0] + w / 2, c[1] - h), (c[0] + w / 2, c[1]),
                (c[0] + w / 2 - 0.008 * u, c[1])], BOX_SIDE, INK, 1.4)                # the striking strip
    draw.held = True
    return draw


def match(lit=True, f=1.0, t=0.0):
    def draw(p, j2):
        u = _u(f)
        c, _, _ = C._one_hand(j2, 'R')
        L = 0.05 * u
        p.line([(c[0], c[1]), (c[0], c[1] - L)], INK, 4.0)
        p.line([(c[0], c[1]), (c[0], c[1] - L)], MATCH, 2.2)
        p.ell(c[0], c[1] - L, 0.005 * u, 0.007 * u, MATCH_HEAD, INK, 1.2)
        if lit:
            fl = 1.0 + 0.12 * math.sin(t * 31)
            tip = (c[0] + 0.004 * u, c[1] - L - 0.05 * u * fl)
            for col, k in ((FLAME, 1.0), (FLAME_IN, 0.55)):
                r = 0.012 * u * k
                p.poly([(c[0] - r, c[1] - L + r * 0.4), (c[0] - r * 0.7, c[1] - L - r * 1.2),
                        (c[0] + (tip[0] - c[0]) * k, c[1] - L + (tip[1] - c[1] + L) * k),
                        (c[0] + r * 0.8, c[1] - L - r * 1.1), (c[0] + r, c[1] - L + r * 0.4)],
                       col, INK if k == 1.0 else None, 1.6 if k == 1.0 else 0)
    draw.held = True
    return draw


def held_paper(f=1.0, tilt=-4.0):
    """The bill held flat in front in both hands (US letter, 0.216 x 0.279 m), its face to us: a heading and lines."""
    def draw(p, j2):
        u = _u(f)
        c = _between_fists(j2)
        a = math.radians(tilt)
        yaw = j2.get('yaw', 0.0)       # the sheet turns with his body (Sam, 17 Dec: square to us while he turned, it floated)
        yaw = max(-66.0, min(66.0, ((yaw + 180) % 360) - 180))   # but never edge-on: side-on he angles it to us a little,
        #                                                          so the bill still reads (40% of its face at least)

        def P(x, y):
            (sx, sy), _ = V.project(((x * math.cos(a) - y * math.sin(a)) * u,
                                     (x * math.sin(a) + y * math.cos(a)) * u, 0.0), yaw)
            return c[0] + sx, c[1] - 0.12 * u + sy
        w, h = 0.108, 0.14
        p.poly([P(-w, -h), P(w, -h), P(w, h), P(-w, h)], PAPER, INK, 1.8)
        p.line([P(-0.07, -h + 0.03), P(0.07, -h + 0.03)], INK, 2.4)                # the Act's title
        for k in range(7):
            y = -h + 0.065 + k * 0.026
            p.line([P(-0.085, y), P(0.085 - (0.05 if k == 6 else 0.0), y)], TYPE, 1.2)
    draw.held = True
    return draw
