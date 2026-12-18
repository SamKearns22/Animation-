#!/usr/bin/env python3
"""The House of Commons chamber: built once in 3D in metres (the Prepper house pattern; guides/satire.md 'One set, one
plan') and seen through the twelve Parliament TV cameras of 17 Dec 2026 (notes/commons/construction-plan.md
section 4). Sizes from the room's published size (68 ft x 45 ft 6 in) and then fixed by lining our cameras up with
the stills (`lineup`): each camera is solved from points picked on its still, and the room's sizes are the ones that
make all the stills agree.

MAP
  SPEC ............. every size of the room (metres), one place
  bench_rows() ..... five stepped rows each side, split by the gangway; green leather seats and backs, oak rails
  table_parts() .... the Table of the House: oak body, green top, the clerks' raised end, despatch boxes, books, Mace
  speaker_parts() .. the Speaker's chair under its carved oak canopy; the clerks' chairs
  shell_parts() .... floor (carpet, red lines, the Bar's white line), panelled walls with gothic arches, galleries
  parts() .......... all of it (cached)
  CAMS ............. the twelve cameras, solved from the stills (pos, at, focal at 1920 x 1080; see `lineup`)
  film_cam() ....... a camera as the vertical film frame sees it (wide shots keep the still's width, the extra height
                     below; close shots keep the still's height)
  draw() ........... the empty chamber through a film camera
  LANDMARKS ........ points picked on each still (pixels at 1920 x 1080) and their place in the room
  lineup ........... `python3 source/commons_set.py lineup OUTDIR`: solve each camera, draw the room's outline over
                     its still, print how far off each point is
  sheet ............ `python3 source/commons_set.py sheet OUT.jpg`: the empty chamber through all twelve cameras at
                     phone size

Plan view: x east (the Opposition side), z north (the Speaker's end), y up; origin on the floor's centre line at
the table's south (door) end. The government sits on the Speaker's right, which is the west (x < 0).
"""
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import sets                                                                           # noqa: E402
B = sets.B           # the same burnham module the set's pen draws with (its SS is the one that counts)
from ed import INK                                                                    # noqa: E402
from sets import Cam, Face, obox, cylinder, draw_parts, dk, lt, _add, _sub            # noqa: E402,F401

# ------------------------------------------------------------------------------------------------ sizes (metres)
SPEC = dict(
    wall_x=6.95,          # side walls (68 ft x 45 ft 6 in floor: 13.9 m wide)
    south=-9.2, north=11.5,   # the Bar-end wall and the wall behind the Speaker (20.7 m long)
    red_x=1.85,           # the red lines, either side of the floor
    bench_x=2.35,         # the front bench's seat front, from the centre line
    row_d=0.92,           # depth of each row
    rise=0.30,            # each row steps up this much
    step0=0.10,           # the front row's low step off the floor
    seat_h=0.44, seat_d=0.52, back_h=0.92,
    bench_s=-7.6, bench_n=8.6,     # the rows run from the Bar end to the Speaker's end
    gangway_z=-2.6, gangway_w=0.9, # the gangway: a cross aisle through every row
    table_w=2.62, table_l=5.5, table_h=0.80,
    clerk_l=1.4, clerk_h=0.45,   # the clerks' raised end of the table (its north part) and how far it rises
    box_z=1.25, box_l=0.80, box_w=0.42, box_h=0.30,
    chair_z=7.4,          # the Speaker's chair (front of its seat)
    bar_z=-7.4,           # the Bar of the House: a white line across the floor
    gal_y=4.6, gal_d=1.7, # the galleries: their front's underside height, how far they stand out from the wall
)

# ------------------------------------------------------------------------------------------------ colours (stills)
CARPET, CARPET_D = (128, 156, 138), (110, 138, 120)
RED_LINE = (168, 44, 44)
GREEN, GREEN_D, GREEN_L = (46, 104, 70), (34, 80, 54), (66, 128, 90)
OAK, OAK_D, OAK_L = (128, 84, 46), (98, 62, 32), (156, 108, 64)
PANEL, PANEL_D = (120, 82, 48), (92, 62, 34)
TABLE_TOP = (70, 92, 80)
BRASS, BRASS_D = (212, 170, 70), (160, 120, 40)
GOLD, GOLD_D = (226, 186, 72), (176, 132, 40)
BOOK_R, BOOK_G = (150, 40, 36), (200, 164, 80)
WHITE = (240, 238, 230)
SHADOW = (56, 40, 26)


def _q(x0, x1, y0, y1, z0, z1):
    """An axis box's corners helper: returns obox args for a box between the given planes."""
    return (((x0 + x1) / 2, y0, (z0 + z1) / 2), (abs(x1 - x0), y1 - y0, abs(z1 - z0)))


def box(x0, x1, y0, y1, z0, z1, cols, lw=2.0, extras=None):
    c, s = _q(min(x0, x1), max(x0, x1), y0, y1, min(z0, z1), max(z0, z1))
    return obox(c, s, 0.0, cols, lw, extras)


def quad(pts, fill, n=None, lw=2.0, line=INK, extra=None):
    return [Face(pts, n, fill, line, lw, extra)]


# ------------------------------------------------------------------------------------------------ the benches
def _segments():
    S = SPEC
    g0, g1 = S['gangway_z'] - S['gangway_w'] / 2, S['gangway_z'] + S['gangway_w'] / 2
    return [(S['bench_s'], g0), (g1, S['bench_n'])]


def bench_rows():
    """Five stepped rows each side. Each row: a platform (its riser faces the floor), a green leather seat, a green
    buttoned back topped with an oak rail; oak end panels at the gangway and the ends. Returns parts."""
    S = SPEC
    parts = []
    for s in (-1, 1):
        for k in range(5):
            xf = S['bench_x'] + k * S['row_d']           # this row's front (distance from the centre line)
            xb = xf + S['row_d']
            yp = S['step0'] + k * S['rise']               # its platform's top
            ys = yp + S['seat_h']
            for z0, z1 in _segments():
                # the platform: one solid step from the floor up to yp, the full row deep
                parts.append(box(s * xf, s * min(xb, S['wall_x']), 0.0, yp, z0, z1,
                                 {'all': OAK_D, 'top': (104, 92, 70)}, lw=1.6))
                # the seat: a cushion on a low oak frame
                parts.append(box(s * (xf + 0.04), s * (xf + 0.04 + S['seat_d']), yp, ys, z0, z1,
                                 {'all': GREEN, 'top': GREEN_L, 'front': GREEN_D, 'back': GREEN_D}, lw=1.8,
                                 extras=_buttons_side(s, xf + 0.04, ys, z0, z1) if False else None))
                # the back: green leather rising behind the seat
                xb0 = xf + 0.04 + S['seat_d']
                parts.append(box(s * xb0, s * (xb0 + 0.10), ys, yp + S['back_h'], z0, z1,
                                 {'all': GREEN_D, 'front': GREEN, 'back': OAK_D}, lw=1.8,
                                 extras={'right' if s < 0 else 'left': _tufts(s, xb0, ys, yp + S['back_h'], z0, z1)}))
                # the oak rail along the back's top (the carved rail seen behind every front-bencher)
                parts.append(box(s * (xb0 - 0.02), s * (xb0 + 0.16), yp + S['back_h'], yp + S['back_h'] + 0.09,
                                 z0, z1, {'all': OAK, 'top': OAK_L}, lw=1.8))
                # oak end panels at both ends of the segment, with a small carved top
                for ze in (z0, z1):
                    t = 0.05 if ze == z1 else -0.05
                    parts.append(box(s * xf, s * (xb0 + 0.16), yp, yp + S['back_h'] + 0.16, ze - t, ze,
                                     {'all': OAK, 'top': OAK_L}, lw=1.8))
        # the gangway steps: the cut through the rows, stepping up to the wall
        g0, g1 = S['gangway_z'] - S['gangway_w'] / 2, S['gangway_z'] + S['gangway_w'] / 2
        for k in range(5):
            xf = S['bench_x'] + k * S['row_d']
            yp = S['step0'] + k * S['rise']
            parts.append(box(s * xf, s * min(xf + S['row_d'], S['wall_x']), 0.0, yp, g0, g1,
                             {'all': OAK_D, 'top': CARPET_D}, lw=1.4))
    return parts


def _buttons_side(*a):
    return None


def _tufts(s, x, y0, y1, z0, z1):
    """The buttoned leather: a row of vertical seams down the back's front, every 0.5 m."""
    def ex(img, cam, p):
        xx = s * x
        for z in np.arange(z0 + 0.25, z1, 0.5):
            cam.line(p, [(xx, y0 + 0.06, z), (xx, y1 - 0.06, z)], GREEN_D, 1.2)
    return ex


# ------------------------------------------------------------------------------------------------ the table
def table_parts():
    S = SPEC
    W, L, H = S['table_w'], S['table_l'], S['table_h']
    parts = []

    def carved(face_x, z0, z1, y0, y1, xs):
        def ex(img, cam, p):
            n = max(2, int((z1 - z0) / 0.7))
            for i in range(n):
                a = z0 + (z1 - z0) * (i + 0.15) / n
                b = z0 + (z1 - z0) * (i + 0.85) / n
                cam.poly(p, [(face_x, y0 + 0.12, a), (face_x, y0 + 0.12, b), (face_x, y1 - 0.12, b),
                             (face_x, y1 - 0.12, a)], OAK_D, INK, 1.0)
        return ex
    # the body: oak, carved panels on its long sides
    parts.append(box(-W / 2 + 0.12, W / 2 - 0.12, 0.0, H - 0.06, 0.12, L - S['clerk_l'],
                     {'all': OAK, 'top': OAK_L},
                     extras={'left': carved(-W / 2 + 0.12, 0.12, L - S['clerk_l'], 0.0, H - 0.06, -1),
                             'right': carved(W / 2 - 0.12, 0.12, L - S['clerk_l'], 0.0, H - 0.06, 1)}))
    # the top: an oak frame with the green top, overhanging the body
    parts.append(box(-W / 2, W / 2, H - 0.06, H, 0.0, L - S['clerk_l'], {'all': OAK_D, 'top': TABLE_TOP}, lw=2.2))
    # the central spine on the top, where the books and papers stand
    parts.append(box(-0.28, 0.28, H, H + 0.10, 0.5, L - S['clerk_l'] - 0.3, {'all': OAK, 'top': TABLE_TOP}))
    # the clerks' raised end: a taller carved desk at the north end
    ch = H + S['clerk_h']
    parts.append(box(-W / 2, W / 2, 0.0, ch, L - S['clerk_l'], L,
                     {'all': OAK, 'top': TABLE_TOP, 'back': OAK},
                     extras={'back': _arches_z(L - S['clerk_l'], -W / 2 + 0.1, W / 2 - 0.1, 0.1, ch - 0.1, 5, -1)}))
    # despatch boxes: carved oak boxes with brass bands, a leaning stand on top, a slim microphone
    for s in (-1, 1):
        cx = s * (W / 2 - 0.34)
        z0, z1 = S['box_z'] - S['box_l'] / 2, S['box_z'] + S['box_l'] / 2
        parts.append(box(cx - S['box_w'] / 2, cx + S['box_w'] / 2, H, H + S['box_h'], z0, z1,
                         {'all': OAK, 'top': OAK_L},
                         extras={'left' if s > 0 else 'right': _bands(cx - s * S['box_w'] / 2, H, H + S['box_h'], z0, z1)}))
        for zz in (z0 + 0.04, z1 - 0.10):        # brass corner bands
            parts.append(box(cx - S['box_w'] / 2 - 0.01, cx + S['box_w'] / 2 + 0.01, H, H + S['box_h'] + 0.01,
                             zz, zz + 0.06, {'all': BRASS, 'top': BRASS}, lw=1.2))
        # the leaning stand: a sloped board on the box
        xa, xb = cx + s * 0.16, cx - s * 0.12
        parts.append(quad([(xa, H + S['box_h'] + 0.02, z0 + 0.1), (xa, H + S['box_h'] + 0.02, z1 - 0.1),
                           (xb, H + S['box_h'] + 0.22, z1 - 0.1), (xb, H + S['box_h'] + 0.22, z0 + 0.1)],
                          OAK_L, lw=1.6))
        # the microphone: a thin stalk on the speaker's side of the box
        mx = s * (W / 2 + 0.02)
        parts.append(quad([(mx, H, S['box_z'] - 0.01), (mx, H + 0.55, S['box_z'] - 0.01),
                           (mx, H + 0.55, S['box_z'] + 0.01), (mx, H, S['box_z'] + 0.01)], (30, 30, 32), lw=1.6))
    # the books: red and gold bound volumes in two stacks on the spine, near the boxes
    for zc in (0.65, 1.9):
        parts.append(box(-0.24, 0.24, H + 0.10, H + 0.30, zc - 0.25, zc + 0.25,
                         {'all': BOOK_R, 'top': BOOK_G, 'front': BOOK_G, 'back': BOOK_G}, lw=1.6))
    # the Mace: a gold staff on brackets across the table's south end, its crown to the east
    parts += mace_parts()
    # glasses and a jug of water by each box
    for s in (-1, 1):
        parts.append(cylinder((s * 0.55, H, 0.35), 0.04, 0.12, {'side': (210, 226, 232), 'top': (230, 240, 244)}, n=10, lw=1.2))
    return parts


def mace_parts():
    S = SPEC
    y = S['table_h'] + 0.16
    z = 0.16
    parts = []
    for bx in (-0.5, 0.5):                        # the two brass brackets
        parts.append(box(bx - 0.03, bx + 0.03, S['table_h'], y, z - 0.05, z + 0.05, {'all': BRASS_D}, lw=1.2))
    # the staff: a slim box, gold, west to east
    parts.append(box(-0.75, 0.55, y - 0.025, y + 0.025, z - 0.025, z + 0.025, {'all': GOLD, 'top': lt(GOLD, 1.1)}, lw=1.4))
    # the head: a crowned bulb at the east end
    parts.append(cylinder((0.55, y - 0.07, z), 0.09, 0.14, {'side': GOLD, 'top': GOLD_D}, n=12, lw=1.6))
    parts.append(box(0.50, 0.60, y + 0.07, y + 0.15, z - 0.04, z + 0.04, {'all': GOLD_D, 'top': GOLD}, lw=1.2))
    return parts


def _bands(x, y0, y1, z0, z1):
    def ex(img, cam, p):
        for zz in np.linspace(z0 + 0.15, z1 - 0.15, 3):
            cam.line(p, [(x, y0 + 0.04, zz), (x, y1 - 0.04, zz)], BRASS_D, 1.4)
    return ex


def _arches_z(z, x0, x1, y0, y1, n, s):
    """Gothic arched panels carved on a face standing across the room (constant z)."""
    def ex(img, cam, p):
        w = (x1 - x0) / n
        for i in range(n):
            a, b = x0 + i * w + 0.03, x0 + (i + 1) * w - 0.03
            pts = [(a, y0, z), (b, y0, z), (b, y1 - w * 0.5, z)]
            m = (a + b) / 2
            for t in np.linspace(0, 1, 7)[1:-1]:
                ang = math.pi * t
                pts.append((m + (b - a) / 2 * math.cos(ang), y1 - w * 0.5 + w * 0.5 * math.sin(ang), z))
            pts.append((a, y1 - w * 0.5, z))
            cam.poly(p, pts, dk(OAK, 0.85), INK, 1.0)
    return ex


def _arches_x(x, z0, z1, y0, y1, w, col):
    """Tall gothic arched panels carved along a side wall (constant x), each `w` wide."""
    def ex(img, cam, p):
        n = max(1, int((z1 - z0) / w))
        ww = (z1 - z0) / n
        for i in range(n):
            a, b = z0 + i * ww + 0.05, z0 + (i + 1) * ww - 0.05
            m = (a + b) / 2
            top = y1 - ww * 0.55
            pts = [(x, y0, a), (x, y0, b), (x, top, b)]
            for t in np.linspace(0, 1, 7)[1:-1]:
                ang = math.pi * t
                pts.append((x, top + (b - a) * 0.6 * math.sin(ang), m + (b - a) / 2 * math.cos(ang)))
            pts.append((x, top, a))
            cam.poly(p, pts, col, INK, 1.0)
    return ex


# ------------------------------------------------------------------------------------------------ the Speaker's end
def speaker_parts():
    S = SPEC
    z = S['chair_z']
    parts = []
    # the dais
    parts.append(box(-1.3, 1.3, 0.0, 0.30, z - 0.6, z + 1.2, {'all': OAK_D, 'top': CARPET_D}))
    # the chair: a green leather seat and tall back with oak arms
    parts.append(box(-0.45, 0.45, 0.30, 0.78, z, z + 0.62, {'all': GREEN, 'top': GREEN_L}))
    parts.append(box(-0.52, 0.52, 0.30, 2.35, z + 0.62, z + 0.80, {'all': OAK, 'back': GREEN}, lw=2.2))
    for s in (-1, 1):
        parts.append(box(s * 0.45, s * 0.58, 0.30, 1.05, z, z + 0.62, {'all': OAK, 'top': OAK_L}))
    # the canopy: a dark oak hood on two posts, carved, with the royal arms on its crest
    for s in (-1, 1):
        parts.append(box(s * 0.62, s * 0.74, 0.30, 2.9, z + 0.62, z + 0.74, {'all': OAK_D}))
    parts.append(box(-0.85, 0.85, 2.9, 3.4, z - 0.25, z + 0.80, {'all': OAK_D, 'front': OAK},
                     extras={'front': _arches_z(z - 0.25, -0.8, 0.8, 2.92, 3.38, 4, -1)}))
    parts.append(box(-0.55, 0.55, 3.4, 4.2, z - 0.10, z + 0.05, {'all': OAK, 'front': OAK_L},
                     extras={'front': _royal_arms(z - 0.10)}))
    # the Speaker's small desk in front of the chair
    parts.append(box(-0.6, 0.6, 0.30, 0.95, z - 0.55, z - 0.15, {'all': OAK, 'top': TABLE_TOP}))
    # the clerks' chairs at the table's north end (green backs, facing the room)
    for cx in (-0.7, 0.0, 0.7):
        zc = S['table_l'] + 0.55
        parts.append(box(cx - 0.25, cx + 0.25, 0.0, 0.46, zc - 0.25, zc + 0.20, {'all': GREEN, 'top': GREEN_L}))
        parts.append(box(cx - 0.26, cx + 0.26, 0.0, 1.10, zc + 0.20, zc + 0.30, {'all': OAK, 'back': GREEN}))
    return parts


def _royal_arms(z):
    def ex(img, cam, p):
        # a shield with two supporters, in gold, small: read as the arms at a distance
        cx, cy = 0.0, 3.78
        cam.poly(p, [(cx - 0.16, cy + 0.22, z - 0.01), (cx + 0.16, cy + 0.22, z - 0.01), (cx + 0.16, cy, z - 0.01),
                     (cx, cy - 0.18, z - 0.01), (cx - 0.16, cy, z - 0.01)], GOLD, INK, 1.2)
        for s in (-1, 1):
            cam.poly(p, [(cx + s * 0.20, cy - 0.15, z - 0.01), (cx + s * 0.36, cy - 0.15, z - 0.01),
                         (cx + s * 0.34, cy + 0.25, z - 0.01), (cx + s * 0.22, cy + 0.28, z - 0.01)], GOLD_D, INK, 1.0)
    return ex


# ------------------------------------------------------------------------------------------------ floor, walls, galleries
def shell_parts():
    S = SPEC
    X, zs, zn = S['wall_x'], S['south'], S['north']
    parts = []
    # floor: the green carpet
    parts.append(quad([(-X, 0, zs), (X, 0, zs), (X, 0, zn), (-X, 0, zn)], CARPET, (0, 1, 0), lw=1.0))
    # the red lines, and the Bar's white line across the floor
    for s in (-1, 1):
        x = s * S['red_x']
        parts.append(quad([(x - 0.035, 0.002, S['bench_s']), (x + 0.035, 0.002, S['bench_s']),
                           (x + 0.035, 0.002, S['table_l'] + 0.6), (x - 0.035, 0.002, S['table_l'] + 0.6)],
                          RED_LINE, (0, 1, 0), lw=0.0, line=RED_LINE))
    parts.append(quad([(-S['bench_x'], 0.002, S['bar_z'] - 0.04), (S['bench_x'], 0.002, S['bar_z'] - 0.04),
                       (S['bench_x'], 0.002, S['bar_z'] + 0.04), (-S['bench_x'], 0.002, S['bar_z'] + 0.04)],
                      WHITE, (0, 1, 0), lw=0.0, line=WHITE))
    top = S['gal_y'] + 3.2
    # side walls: tall arched oak panelling up to the galleries, and above them
    for s in (-1, 1):
        x = s * X
        parts.append(quad([(x, 0, zs), (x, 0, zn), (x, top, zn), (x, top, zs)], PANEL, (-s, 0, 0), lw=2.0,
                          extra=_arches_x(x - s * 0.01, zs, zn, S['step0'] + 4 * S['rise'] + 1.1, S['gal_y'] - 0.1,
                                          1.05, PANEL_D)))
        # the gallery: a deep overhang above the back rows, its carved front facing the floor
        gx = s * (X - S['gal_d'])
        parts.append(box(gx, x, S['gal_y'], S['gal_y'] + 0.25, zs, zn, {'all': OAK_D, 'bottom': SHADOW}, lw=1.8))
        parts.append(quad([(gx, S['gal_y'], zs), (gx, S['gal_y'], zn), (gx, S['gal_y'] + 1.05, zn),
                           (gx, S['gal_y'] + 1.05, zs)], OAK, (-s, 0, 0), lw=2.0,
                          extra=_arches_x(gx - s * 0.01, zs, zn, S['gal_y'] + 0.12, S['gal_y'] + 0.98, 0.6, OAK_D)))
        # the hanging microphones: thin cables over the benches
        for z in np.arange(S['bench_s'] + 1.5, S['bench_n'], 3.0):
            mx = s * (S['bench_x'] + 2.0)
            parts.append(quad([(mx - 0.006, S['gal_y'] + 1.5, z), (mx + 0.006, S['gal_y'] + 1.5, z),
                               (mx + 0.006, 2.4, z), (mx - 0.006, 2.4, z)], (24, 24, 26), lw=0.8))
    # north wall (behind the Speaker) with the press gallery above; south wall (the Bar end) with the doors
    for zw, n, label in ((zn, (0, 0, -1), 'north'), (zs, (0, 0, 1), 'south')):
        parts.append(quad([(-X, 0, zw), (X, 0, zw), (X, top, zw), (-X, top, zw)], PANEL, n, lw=2.0,
                          extra=_arches_z(zw + n[2] * 0.01, -X + 0.2, X - 0.2, 0.2, S['gal_y'] - 0.1, 12, n[2])))
        gz = zw + n[2] * S['gal_d']
        parts.append(box(-X, X, S['gal_y'], S['gal_y'] + 0.25, min(gz, zw), max(gz, zw), {'all': OAK_D, 'bottom': SHADOW}))
        parts.append(quad([(-X, S['gal_y'], gz), (X, S['gal_y'], gz), (X, S['gal_y'] + 1.05, gz),
                           (-X, S['gal_y'] + 1.05, gz)], OAK, n, lw=2.0,
                          extra=_arches_z(gz + n[2] * 0.01, -X + 0.2, X - 0.2, S['gal_y'] + 0.12, S['gal_y'] + 0.98, 20, n[2])))
    # the main doors at the Bar end
    parts.append(quad([(-0.9, 0, zs + 0.02), (0.9, 0, zs + 0.02), (0.9, 2.9, zs + 0.02), (-0.9, 2.9, zs + 0.02)],
                      OAK_D, (0, 0, 1), lw=2.2))
    # the ceiling over all of it (out of every camera's view; closes the room)
    parts.append(quad([(-X, top, zs), (X, top, zs), (X, top, zn), (-X, top, zn)], PANEL_D, (0, -1, 0), lw=1.0))
    return parts


_PARTS = [None]


def parts():
    if _PARTS[0] is None:
        _PARTS[0] = shell_parts() + bench_rows() + table_parts() + speaker_parts()
    return _PARTS[0]


# ------------------------------------------------------------------------------------------------ cameras
class TVCam(Cam):
    """The same lens maths as the film's camera, on a 1920 x 1080 picture (for lining up with the TV stills)."""
    W, H = 1920, 1080

    def project(self, p):
        d = _sub(p, self.pos)
        from sets import _dot
        z = max(self.NEAR, _dot(d, self.f))
        k = self.focal / z
        return (self.W / 2 + _dot(d, self.r) * k, self.H / 2 - _dot(d, self.u) * k), k


def cam_from(v):
    """v = (x, y, z, yaw deg, pitch deg, focal): yaw 0 looks north, 90 east; pitch negative looks down."""
    x, y, z, yaw, pitch, f = v
    a, b = math.radians(yaw), math.radians(pitch)
    d = (math.sin(a) * math.cos(b), math.sin(b), math.cos(a) * math.cos(b))
    return (x, y, z), (x + d[0] * 10, y + d[1] * 10, z + d[2] * 10), f


# Solved by `lineup` (see LANDMARKS); (x, y, z, yaw, pitch, focal at 1920 wide). Seeds until solved.
CAMS = {   # solved 18 Dec by solve_all() (2, 6... see below: 2 and 8 from picked points; 1 by hand; the rest from where the camera stands and the
            # subject's place and size on the still); notes/commons/lineup/
    1: (2.5, 5.0, 9.0, 191.6, -13.8, 2400.0),
    2: (-0.06, 4.273, -9.0, 0.991, -35.607, 670.601),
    3: (5.2, 4.4, 1.0, -88.57, -23.636, 10291.3),
    4: (-5.2, 4.4, 1.0, 87.711, -23.999, 9336.0),
    5: (0.0, 4.4, -7.3, -0.088, -10.439, 19899.4),
    6: (3.0, 1.6, -0.5, -66.212, -0.205, 1746.9),
    7: (-5.2, 4.4, -1.5, 68.484, -21.775, 5148.7),
    8: (3.644, 2.877, -4.62, -24.962, -11.93, 1579.558),
    9: (-3.0, 3.5, -4.5, 11.682, -21.113, 4311.9),
    10: (-1.2, 1.3, -2.5, -5.643, 0.954, 4779.2),
    11: (-5.2, 4.4, -4.0, 93.492, -20.304, 11922.9),
    12: (5.2, 4.4, 2.0, -84.967, -8.514, 15221.9),
}


def tv_cam(n):
    pos, at, f = cam_from(CAMS[n])
    return TVCam(pos, at, f)


def film_cam(n):
    """The camera as the vertical film (1080 x 1920) sees it: the same place, aim and picture height as the still (the
    lens x 1920/1080), the sides cropped to the frame's width. Nothing appears above or below what the still shows
    (the room above the galleries is in no still), so nothing there is drawn from memory (rule 3). A still's whole width
    in a vertical frame would need a lens wider than any of these cameras (camera 2's is already 95 degrees across)."""
    x, y, z, yaw, pitch, f = CAMS[n]
    pos, at, _ = cam_from((x, y, z, yaw, pitch, f))
    return Cam(pos, at, f * 1920 / 1080)


def draw(cam, img=None):
    img = img or B.canvas((255, 255, 255))
    draw_parts(img, cam, parts(), per_pixel=True)
    return img


# ------------------------------------------------------------------------------------------------ lining up
# Points picked on each still (1920 x 1080 pixels), each with its place in the room as a function of SPEC (so the
# room's sizes can be solved with the cameras). Picked by eye on a 100-pixel grid (notes/commons/lineup/).
def _P():
    S = SPEC
    W, L, H = S['table_w'], S['table_l'], S['table_h']
    return {
        'table SW floor': (-W / 2 + 0.12, 0.0, 0.12), 'table SE floor': (W / 2 - 0.12, 0.0, 0.12),
        'table SW top': (-W / 2, H, 0.0), 'table SE top': (W / 2, H, 0.0),
        'table NW top': (-W / 2, H + S['clerk_h'], L), 'table NE top': (W / 2, H + S['clerk_h'], L),
        'clerk SW top': (-W / 2, H + S['clerk_h'], L - S['clerk_l']),
        'clerk SE top': (W / 2, H + S['clerk_h'], L - S['clerk_l']),
        'chair back top': (0.0, 2.35, S['chair_z'] + 0.71),
        'canopy crest top': (0.0, 4.2, S['chair_z'] - 0.02),
        'box W top S': (-(W / 2 - 0.34) + 0.0, H + S['box_h'], S['box_z'] - S['box_l'] / 2),
        'box E top S': ((W / 2 - 0.34), H + S['box_h'], S['box_z'] - S['box_l'] / 2),
        'mace head': (0.55, H + 0.16, 0.16),
        'box E top': ((W / 2 - 0.34), H + S['box_h'], S['box_z']),
        'box W top': (-(W / 2 - 0.34), H + S['box_h'], S['box_z']),
        'bar crowd feet': (-0.3, 0.0, S['bar_z'] + 0.3), 'bar crowd head': (-0.3, 1.75, S['bar_z'] + 0.3),
    }


def _line(name):
    """A line in the room (two points) for points picked anywhere along it."""
    S = SPEC
    r, b = S['red_x'], S['bench_x']
    return {
        'red W': ((-r, 0, -8), (-r, 0, 8)), 'red E': ((r, 0, -8), (r, 0, 8)),
        'front bench W rail': ((-(b + 0.04 + S['seat_d'] + 0.08), S['step0'] + S['back_h'] + 0.09, -8),
                               (-(b + 0.04 + S['seat_d'] + 0.08), S['step0'] + S['back_h'] + 0.09, 8)),
        'front bench E rail': (((b + 0.04 + S['seat_d'] + 0.08), S['step0'] + S['back_h'] + 0.09, -8),
                               ((b + 0.04 + S['seat_d'] + 0.08), S['step0'] + S['back_h'] + 0.09, 8)),
        'table W top edge': ((-W_(), SPEC['table_h'], 0), (-W_(), SPEC['table_h'], 5)),
        'table E top edge': ((W_(), SPEC['table_h'], 0), (W_(), SPEC['table_h'], 5)),
        'table S top edge': ((-W_(), SPEC['table_h'], 0), (W_(), SPEC['table_h'], 0)),
    }[name]


def W_():
    return SPEC['table_w'] / 2


LANDMARKS = {}       # filled from notes/commons/lineup/landmarks.json


def _load_landmarks():
    import json
    p = os.path.join(HERE, '..', 'notes', 'commons', 'lineup', 'landmarks.json')
    if os.path.exists(p):
        LANDMARKS.update({(int(k) if k.isdigit() else k): v for k, v in json.load(open(p)).items()})


def _residuals(n, v):
    pos, at, f = cam_from(v)
    c = TVCam(pos, at, f)
    pts = _P()
    out = []
    for name, px in LANDMARKS.get(n, {}).get('points', {}).items():
        q = c.P(pts[name])
        out += [q[0] - px[0], q[1] - px[1]]
    for name, pxs in LANDMARKS.get(n, {}).get('lines', {}).items():
        a, b = _line(name)
        qa, qb = c.P(a), c.P(b)
        dx, dy = qb[0] - qa[0], qb[1] - qa[1]
        m = math.hypot(dx, dy) or 1.0
        for px in pxs:            # distance of each picked pixel from the projected line
            out.append(((px[0] - qa[0]) * dy - (px[1] - qa[1]) * dx) / m)
    return out


def solve(n):
    from scipy.optimize import least_squares
    v0 = np.array(CAMS[n], float)
    fixed = LANDMARKS.get(n, {}).get('cam')
    if fixed:                 # the camera's place is known (where Parliament's camera stands): solve aim and lens
        def res3(w):
            return _residuals(n, (fixed[0], fixed[1], fixed[2], w[0], w[1], w[2]))
        r = least_squares(res3, [v0[3], v0[4], v0[5]], x_scale=[10, 10, 300], loss='soft_l1', f_scale=8,
                          bounds=([-400, -70, 400], [400, 30, 30000]))
        return ((fixed[0], fixed[1], fixed[2]) + tuple(float(round(x, 3)) for x in r.x),
                float(np.sqrt(np.mean(np.square(r.fun)))))
    v0 = np.clip(v0, np.array(CAM_LO) + 1e-6, np.array(CAM_HI) - 1e-6)
    r = least_squares(lambda v: _residuals(n, v), v0, x_scale=[1, 1, 1, 10, 10, 300], bounds=(CAM_LO, CAM_HI),
                      loss='soft_l1', f_scale=8)
    return tuple(float(round(x, 3)) for x in r.x), float(np.sqrt(np.mean(np.square(r.fun))))


def outline(img, cam, col=(255, 255, 0)):
    """The room's edges drawn as thin lines over a picture (for lining up)."""
    d = ImageDraw.Draw(img)
    for part in parts():
        for f in part:
            if f.n is not None and not f.seen(cam):
                continue
            pts = [p for p in f.pts]
            if any(cam.depth(p) < 0.3 for p in pts):
                continue
            q = [cam.P(p) for p in pts]
            d.line(q + [q[0]], fill=col, width=1)
    return img


def lineup(outdir, solve_them=True):
    _load_landmarks()
    os.makedirs(outdir, exist_ok=True)
    stills = os.path.join(HERE, '..', 'references', 'commons', 'stills-hd')
    import json
    names = {i + 1: c[0] for i, c in enumerate(json.load(open(os.path.join(HERE, '..', 'references', 'commons', 'cams.json'))))}
    for n in sorted(names):
        rms = None
        if solve_them and n in LANDMARKS:
            v, rms = solve(n)
            CAMS[n] = v
        p = os.path.join(stills, names[n])
        im = Image.open(p).convert('RGB') if os.path.exists(p) else Image.new('RGB', (1920, 1080), 'grey')
        outline(im, tv_cam(n))
        d = ImageDraw.Draw(im)
        for name, px in LANDMARKS.get(n, {}).get('points', {}).items():
            d.ellipse([px[0] - 6, px[1] - 6, px[0] + 6, px[1] + 6], outline=(255, 0, 0), width=3)
            q = tv_cam(n).P(_P()[name])
            d.line([tuple(px), q], fill=(255, 0, 0), width=2)
        for name, pxs in LANDMARKS.get(n, {}).get('lines', {}).items():
            for px in pxs:
                d.ellipse([px[0] - 5, px[1] - 5, px[0] + 5, px[1] + 5], outline=(0, 255, 255), width=3)
        im.save(os.path.join(outdir, f'cam{n:02d}.jpg'), quality=82)
        print(f'camera {n:2d}: ' + (f'off by {rms:5.1f} px (rms)' if rms is not None else 'no points picked'),
              tuple(round(x, 2) for x in CAMS[n]))


def sheet(out, w=270):
    B.SS = 1
    tiles = []
    for n in range(1, 13):
        img = draw(film_cam(n))
        im = img.convert('RGB').resize((w, int(w * 1920 / 1080)))
        ImageDraw.Draw(im).text((6, 6), str(n), fill=(255, 0, 0))
        tiles.append(im)
    h = tiles[0].size[1]
    s = Image.new('RGB', (w * 6 + 5 * 6, h * 2 + 6), 'white')
    for i, im in enumerate(tiles):
        s.paste(im, ((i % 6) * (w + 6), (i // 6) * (h + 6)))
    s.save(out, quality=88)
    print('saved', out)


ROOM_KEYS = ('table_w', 'table_l', 'clerk_l', 'chair_z')
RANGE = dict(table_w=(1.8, 3.2), table_l=(4.0, 8.0), clerk_l=(0.8, 2.5), chair_z=(6.0, 11.0))
CAM_LO = [-7.5, 0.4, -12.0, -400.0, -70.0, 400.0]
CAM_HI = [7.5, 10.0, 12.5, 400.0, 30.0, 8000.0]
CAM_LO[2] = -9.0     # no camera stands behind the Bar-end wall


def solve_room(cams=(2, 8)):
    """Solve the room's free sizes (ROOM_KEYS) and the given cameras together, so the stills agree."""
    from scipy.optimize import least_squares
    _load_landmarks()
    v0 = [SPEC[k] for k in ROOM_KEYS] + [x for n in cams for x in CAMS[n]]

    def res(v):
        for i, k in enumerate(ROOM_KEYS):
            SPEC[k] = v[i]
        out = []
        for j, n in enumerate(cams):
            out += _residuals(n, v[len(ROOM_KEYS) + 6 * j: len(ROOM_KEYS) + 6 * j + 6])
        return out
    sc = [0.2] * len(ROOM_KEYS) + [1, 1, 1, 10, 10, 300] * len(cams)
    lo = [RANGE[k][0] for k in ROOM_KEYS] + CAM_LO * len(cams)
    hi = [RANGE[k][1] for k in ROOM_KEYS] + CAM_HI * len(cams)
    v0 = np.clip(np.array(v0, float), np.array(lo) + 1e-6, np.array(hi) - 1e-6)
    r = least_squares(res, v0, x_scale=sc, bounds=(lo, hi), loss='soft_l1', f_scale=8)
    res(r.x)
    for j, n in enumerate(cams):
        CAMS[n] = tuple(float(round(x, 3)) for x in r.x[len(ROOM_KEYS) + 6 * j: len(ROOM_KEYS) + 6 * j + 6])
    print('room:', {k: round(SPEC[k], 2) for k in ROOM_KEYS}, 'rms px', round(float(np.sqrt(np.mean(np.square(r.fun)))), 1))
    for n in cams:
        print(' camera', n, tuple(round(x, 2) for x in CAMS[n]))


HEAD = 0.23          # m: crown to chin, for a close shot's lens from the head's size on the still


def solve_close(n):
    """A close shot: the camera stands where Parliament's camera for it stands (on the gallery front or the floor);
    the lens is set from the subject's head size on the still, and the aim puts the head where the still has it."""
    from scipy.optimize import least_squares
    c = LANDMARKS['close'][str(n)]
    pos, head = c['cam'], c['head']
    d = math.dist(pos, head)
    f = c['size'] * d / HEAD
    dx, dy, dz = (head[i] - pos[i] for i in range(3))
    yaw0 = math.degrees(math.atan2(dx, dz))
    pitch0 = math.degrees(math.atan2(dy, math.hypot(dx, dz)))

    def res(v):
        p, at, ff = cam_from((pos[0], pos[1], pos[2], v[0], v[1], f))
        q = TVCam(p, at, ff).P(tuple(head))
        return [q[0] - c['px'][0], q[1] - c['px'][1]]
    r = least_squares(res, [yaw0, pitch0])
    return (pos[0], pos[1], pos[2], float(round(r.x[0], 3)), float(round(r.x[1], 3)), float(round(f, 1)))


HAND_CAMS = {1: (2.5, 5.0, 9.0, 191.6, -13.8, 2400.0)}   # camera 1: not lined up yet (its points disagree)


def solve_all():
    _load_landmarks()
    for n in range(1, 13):
        if n in HAND_CAMS:
            CAMS[n] = HAND_CAMS[n]
        elif str(n) in LANDMARKS.get('close', {}):
            CAMS[n] = solve_close(n)
        elif n in LANDMARKS:
            CAMS[n], rms = solve(n)
            print(f'camera {n}: off by {rms:.1f} px')
    return CAMS


def sam_sheet(out, w=270):
    """For Sam: each camera's TV still (top) over the empty chamber through the same camera in the film's vertical
    frame (house look on every whole frame first, then scaled: rule S7)."""
    import json
    import house_look
    from PIL import ImageFont
    B.SS = 1
    names = [c for c in json.load(open(os.path.join(HERE, '..', 'references', 'commons', 'cams.json')))]
    fnt = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 15)
    th = int(w * 1080 / 1920)
    h = int(w * 1920 / 1080)
    s = Image.new('RGB', (w * 6 + 5 * 8, 2 * (th + h + 30) + 8), 'white')
    d = ImageDraw.Draw(s)
    for i, n in enumerate(range(1, 13)):
        x, y = (i % 6) * (w + 8), (i // 6) * (th + h + 38)
        st = Image.open(os.path.join(HERE, '..', 'references', 'commons', 'stills-hd', names[i][0])).convert('RGB')
        s.paste(st.resize((w, th)), (x, y + 22))
        fr = house_look.for_sam(draw(film_cam(n)).convert('RGB'))
        s.paste(fr.resize((w, h)), (x, y + 22 + th))
        d.text((x + 2, y + 2), names[i][1][:30], fill='black', font=fnt)
    s.save(out, quality=88)
    print('saved', out)


if __name__ == '__main__':
    if sys.argv[1:2] == ['lineup']:
        lineup(sys.argv[2])
    elif sys.argv[1:2] == ['samsheet']:
        sam_sheet(sys.argv[2])
    elif sys.argv[1:2] == ['sheet']:
        _load_landmarks()
        sheet(sys.argv[2])
