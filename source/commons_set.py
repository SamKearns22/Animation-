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
from sets import Cam, Face, obox, cylinder, draw_parts, dk, lt, _add, _sub, _hull            # noqa: E402,F401

# ------------------------------------------------------------------------------------------------ sizes (metres)
SPEC = dict(
    wall_x=6.95,          # side walls (68 ft x 45 ft 6 in floor: 13.9 m wide)
    south=-9.2, north=11.5,   # the Bar-end wall and the wall behind the Speaker (20.7 m long)
    # the middle at its true size (Sam, 25 Dec: "the central space may be too wide"): 3.96 m from bench to bench, as published. It was
    # 4.70: every camera had been solved with the red lines guessed 3.7 m apart. The floor's proportions, measured on the picture, are kept.
    red_x=1.56,           # the red lines, either side of the floor
    bench_x=1.98,         # the front bench's seat front, from the centre line
    row_d=0.994,          # depth of each row (the fifth meets the side wall)
    rise=0.30,            # each row steps up this much
    step0=0.10,           # the front row's low step off the floor
    seat_h=0.36, seat_d=0.52, back_h=0.92,   # the seat in our people's proportions (sitting.Seat, gown.speaker_chair:
    #                    a real 0.45 m seat is built lower for the kit's shorter legs): at 0.44 their thighs sloped
    #                    steeply to reach the floor and front on they read as standing (build chat 14)
    bench_s=-7.6, bench_n=8.6,     # the rows run from the Bar end to the Speaker's end
    gangway_z=-2.6, gangway_w=0.9, # the gangway: a cross aisle through every row
    table_w=2.24, table_l=3.84, table_h=0.80 * 2 / 3,   # table, boxes and clerks' desk: solve_room, cameras 1, 2, 8,
    #                    9 (measured 0.80); every height of the Table in our people's proportions (FURNITURE below)
    # (its length was solved at the old guessed scale too: on the picture its top is .90 to 1.02 as long as wide up to the clerks' desk; Sam's Y, 25 Dec)
    clerk_l=1.64, clerk_h=0.56 * 2 / 3,   # the clerks' raised end of the table (its north part) and how far it rises
    box_z=0.705, box_l=0.55, box_w=0.42, box_h=0.25 * 2 / 3,   # measured on Badenoch at her box (camera 8, 12:10, her
    #                    shoulders 0.4 m): 0.55 along the Table, 0.42 across, 0.25 tall, top at her belt (it was 0.96 long:
    #                    from across the Table it read as a desk by the PM; Sam, 20 Dec: reanalyse the room)
    chair_z=7.4,          # the Speaker's chair (front of its seat)
    bar_z=-7.4,           # the Bar of the House: a white line across the floor
    gal_y=4.6, gal_d=1.7, # the galleries: their front's underside height, how far they stand out from the wall
    ceil_h=5.0,           # the ceiling above the galleries' underside (Sam's photos: windows, lanterns and a skylight)
    sky_x=1.45, sky_s=-3.6, sky_n=7.4, sky_d=0.55,   # the skylight down the middle: half width, ends, its well's depth
)
# Everyone in this room is drawn at this share of the kit's size (build chat 14, Sam's row 17: "too near and too big" on
# cameras 3 and 4). The kit's people are cartoon-built (head 0.35 m, suit shoulders 0.58 m at full size); the real MPs
# on the stills measure shoulders 0.43 m and heads 0.24 m. At 0.85 the shoulders come to 0.49 m and the heads 0.30 m (a
# little big: the house look), the seated shoulders reach the bench's oak rail as on the stills, and the kit's short
# legs still reach the floor from the 0.44 m seat (at 0.8 a short MP's feet hung 3 cm off it: sitting kit checks).
PEOPLE = 0.85
# The Table and its boxes in our people's proportions (build chat 15, Sam's note 20, 20 Dec: "seemingly not leaning on a
# physical desk"; his photos: the box's top at the PM's belt). At their measured heights (table 0.80, box 0.25: top
# 1.05 m) the box's top stood at our PM's shoulders (belt 0.69 m at the room's size: the kit's legs are short), so his
# hands reached UP to it. Every height of the Table (top, the clerks' end, the boxes) is built at FURNITURE of the
# measured one: the box's top at 0.70 m, his belt; lengths and widths stay as measured. The benches' seat was lowered
# for the same reason (build chat 14). The cameras were solved on the measured heights and are not moved.
FURNITURE = 2 / 3

# ------------------------------------------------------------------------------------------------ colours (stills)
CARPET, CARPET_D = (128, 156, 138), (110, 138, 120)
RED_LINE = (168, 44, 44)
GREEN, GREEN_D, GREEN_L = (46, 104, 70), (34, 80, 54), (66, 128, 90)
OAK, OAK_D, OAK_L = (128, 84, 46), (98, 62, 32), (156, 108, 64)
PANEL, PANEL_D = (120, 82, 48), (92, 62, 34)
TABLE_TOP = (70, 92, 80)
BRASS, BRASS_D = (212, 170, 70), (160, 120, 40)
GOLD, GOLD_D = (222, 180, 92), (170, 128, 52)   # gilt as the stills show it (buff, not lemon)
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


def bench_rows(only=None, seats=False):
    """Five stepped rows each side (only: a set of (side, row) to build just those). Each row: a platform (its riser faces the floor), a green leather seat, a green
    buttoned back topped with an oak rail; oak end panels at the gangway and the ends. Returns parts. seats: only the leather
    seats (what a sitter's lap lies on)."""
    S = SPEC
    parts = []
    for s in (-1, 1):
        for k in range(5):
            if only is not None and (s, k) not in only:
                continue
            xf = S['bench_x'] + k * S['row_d']           # this row's front (distance from the centre line)
            xb = xf + S['row_d']
            yp = S['step0'] + k * S['rise']               # its platform's top
            ys = yp + S['seat_h']
            for z0, z1 in _segments():
                # the platform: one solid step from the floor up to yp, the full row deep
                parts.append(box(s * xf, s * min(xb, S['wall_x']), 0.0, yp, z0, z1,
                                 {'all': OAK_D, 'top': (104, 92, 70)}, lw=1.6))
                # the seat: a deep leather cushion with a rolled front edge (Sam's photos, rebuild step 2)
                xs0, xs1 = xf + 0.04, xf + 0.04 + S['seat_d']
                parts.append(box(s * xs0, s * xs1, yp, ys, z0, z1,
                                 {'all': GREEN, 'top': GREEN_L, 'front': GREEN_D, 'back': GREEN_D}, lw=1.8,
                                 extras={'top': _seat_seams(ys, xs0, xs1, z0, z1, s)}))
                parts.append(box(s * (xs0 - 0.03), s * (xs0 + 0.09), ys - 0.13, ys + 0.025, z0, z1,
                                 {'all': GREEN, 'top': GREEN_L, 'front': GREEN_D, 'back': GREEN_D,
                                  'right' if s < 0 else 'left': GREEN}, lw=1.8,
                                 extras={'right' if s < 0 else 'left': _pleats(s, xs0 - 0.03, ys - 0.12, ys + 0.015,
                                                                                z0, z1, buttons=False)}))
                if seats:
                    del parts[-3]                       # (the platform)
                    continue
                # the back: tall, deeply buttoned leather, a rolled top, the oak rail behind it
                xb0 = xs1
                yb1 = yp + S['back_h']
                parts.append(box(s * xb0, s * (xb0 + 0.12), ys, yb1, z0, z1,
                                 {'all': GREEN_D, 'front': GREEN, 'back': GREEN_D}, lw=1.8,
                                 extras={'right' if s < 0 else 'left': _pleats(s, xb0, ys + 0.03, yb1 - 0.03, z0, z1)}))
                # the rail's front top edge is where cameras 1, 2, 8, 9 measured it (_line 'front bench W rail')
                parts.append(box(s * (xb0 + 0.08), s * (xb0 + 0.20), yb1 - 0.03, yb1 + 0.09, z0, z1,
                                 {'all': OAK_D, 'top': OAK_L}, lw=1.4))
                parts.append(box(s * (xb0 - 0.03), s * (xb0 + 0.12), yb1 - 0.04, yb1 + 0.06, z0, z1,
                                 {'all': GREEN, 'top': GREEN_L, 'front': GREEN_D, 'back': GREEN_D,
                                  'right' if s < 0 else 'left': GREEN_L}, lw=1.8,
                                 extras={'top': _roll_line(s, xb0 + 0.045, yb1 + 0.06, z0, z1)}))
                # oak ends at both ends of the segment: a low arm at seat-arm height (the post behind it carries
                # the carved crown: bench_end_posts)
                for ze in (z0, z1):
                    t = 0.07 if ze == z1 else -0.07
                    ze2 = ze + (0.02 if ze == z1 else -0.02)
                    face = 'front' if ze == z1 else 'back'
                    parts.append(box(s * xf, s * (xb0 + 0.12), yp, ys + 0.22, ze - t, ze2,
                                     {'all': OAK, 'top': OAK_L}, lw=1.8,
                                     extras={face: _carved_end(s, xf, xb0 + 0.12, yp, ys + 0.22, ze2)}))
        if seats:
            continue
        # the gangway steps: the cut through the rows, stepping up to the wall
        g0, g1 = S['gangway_z'] - S['gangway_w'] / 2, S['gangway_z'] + S['gangway_w'] / 2
        for k in range(5):
            if only is not None and (s, k) not in only:
                continue
            xf = S['bench_x'] + k * S['row_d']
            yp = S['step0'] + k * S['rise']
            parts.append(box(s * xf, s * min(xf + S['row_d'], S['wall_x']), 0.0, yp, g0, g1,
                             {'all': OAK_D, 'top': CARPET_D}, lw=1.4))
    return parts


def _dot(cam, pen, pts, fill):
    """A small round thing, drawn true (the pen's own wobble turned a button into a jagged diamond)."""
    q = cam.clip(pts)
    if len(q) >= 3:
        pen.poly(q, fill, None, 0)


def _pleats(s, x, y0, y1, z0, z1, buttons=True):
    """Deeply buttoned leather (Sam's photos): upright pleats every 0.11 m, the buttons sunk in two staggered rows
    where the pleats pinch; far away (pleats under 3 px apart) every other pleat and no buttons."""
    def ex(img, cam, p):
        xx = s * (x - 0.004)
        a, b = cam.project((xx, (y0 + y1) / 2, z0))[0], cam.project((xx, (y0 + y1) / 2, z0 + 0.11))[0]
        px = math.hypot(a[0] - b[0], a[1] - b[1])
        if px < 1.2:
            return
        step = 0.11 if px >= 3 else 0.22
        for z in np.arange(z0 + step / 2, z1, step):
            cam.line(p, [(xx, y0, z), (xx, y1, z)], dk(GREEN, 0.42), 1.5)
        if buttons and px >= 3:
            r, t = 0.013, np.linspace(0, 2 * np.pi, 17)[:-1]     # round flat buttons, one green a cushion (the house finish, Dec 24)
            for j, yb in enumerate((y0 + (y1 - y0) * 0.36, y0 + (y1 - y0) * 0.72)):
                for z in np.arange(z0 + step / 2 + (step / 2) * j, z1 - 0.02, step):
                    _dot(cam, p, [(xx, yb + r * math.sin(a), z + r * math.cos(a)) for a in t], dk(GREEN, 0.45))
    return ex


def _carved_end(s, x0, x1, y0, y1, z):
    """A bench end's outer face (Sam's photos): a sunk panel with a carved round boss on the arm's front."""
    def ex(img, cam, p):
        a, b = x0 + 0.05, x1 - 0.05
        cam.poly(p, [(s * a, y0 + 0.06, z), (s * b, y0 + 0.06, z), (s * b, y1 - 0.12, z), (s * a, y1 - 0.12, z)],
                 dk(OAK, 0.8), INK, 0.8)
        cx, cy, r = x0 + 0.10, y1 - 0.10, 0.07
        ring = [(s * (cx + r * math.cos(t)), cy + r * math.sin(t), z) for t in np.linspace(0, 2 * math.pi, 13)[:-1]]
        cam.poly(p, ring, OAK_L, INK, 1.0)
        ring2 = [(s * (cx + r * 0.5 * math.cos(t)), cy + r * 0.5 * math.sin(t), z) for t in np.linspace(0, 2 * math.pi, 9)[:-1]]
        cam.poly(p, ring2, dk(OAK, 0.85), INK, 0.8)
    return ex


def _seat_seams(y, x0, x1, z0, z1, s):
    """The seat's long cushions: a seam every 0.62 m."""
    def ex(img, cam, p):
        for z in np.arange(z0 + 0.62, z1 - 0.1, 0.62):
            cam.line(p, [(s * x0, y + 0.003, z), (s * x1, y + 0.003, z)], GREEN_D, 1.0)
    return ex


def _roll_line(s, x, y, z0, z1):
    """The light along the rolled top of the back."""
    def ex(img, cam, p):
        cam.line(p, [(s * x, y + 0.003, z0 + 0.03), (s * x, y + 0.003, z1 - 0.03)], lt(GREEN_L, 1.25), 1.4)
    return ex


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
    # the body: oak, square panels of carved upright bars on its long sides and its door end (cameras 2, 6, 8)
    zb0, zb1 = 0.12, L - S['clerk_l']
    xb = W / 2 - 0.12
    nb = max(2, int(round((zb1 - zb0) / 0.75)))
    parts.append(box(-xb, xb, 0.0, H - 0.06, zb0, zb1, {'all': OAK, 'top': OAK_L},
                     extras={'left': _grilles('x', -xb - 0.005, zb0 + 0.08, zb1 - 0.08, 0.10, H - 0.14, nb),
                             'right': _grilles('x', xb + 0.005, zb0 + 0.08, zb1 - 0.08, 0.10, H - 0.14, nb),
                             'back': _grilles('z', zb0 - 0.005, -xb + 0.08, xb - 0.08, 0.10, H - 0.14, 3)}))
    # a plinth round its foot
    parts.append(box(-xb - 0.03, xb + 0.03, 0.0, 0.07, zb0 - 0.03, zb1, {'all': OAK_D}, lw=1.4))
    # the top: an oak frame with the green top, overhanging the body
    parts.append(box(-W / 2, W / 2, H - 0.06, H, 0.0, L - S['clerk_l'], {'all': OAK_D, 'top': TABLE_TOP}, lw=2.2))
    # the central spine on the top, where the books and papers stand
    parts.append(box(-0.28, 0.28, H, H + 0.10, 0.5, L - S['clerk_l'] - 0.3, {'all': OAK, 'top': TABLE_TOP}))
    # the clerks' raised end: a taller carved desk at the north end
    ch = H + S['clerk_h']
    parts.append(box(-W / 2, W / 2, 0.0, ch, L - S['clerk_l'], L,
                     {'all': OAK, 'top': TABLE_TOP, 'back': OAK},
                     extras={'back': _grilles('z', L - S['clerk_l'] - 0.005, -W / 2 + 0.1, W / 2 - 0.1, 0.1, ch - 0.1, 4)}))
    # despatch boxes: carved oak boxes with brass bands, a leaning stand on top, a slim microphone
    for s in (-1, 1):
        cx = s * (W / 2 - 0.34)
        z0, z1 = S['box_z'] - S['box_l'] / 2, S['box_z'] + S['box_l'] / 2
        parts.append(box(cx - S['box_w'] / 2, cx + S['box_w'] / 2, H, H + S['box_h'], z0, z1,
                         {'all': OAK_D, 'top': OAK},     # dark carved oak (Sam's photos, note 20: OAK read as card)
                         extras={'left' if s > 0 else 'right': _bands(cx - s * S['box_w'] / 2, H, H + S['box_h'], z0, z1)}))
        for zz in (z0 + 0.04, z1 - 0.10):        # brass corner bands
            band = box(cx - S['box_w'] / 2 - 0.01, cx + S['box_w'] / 2 + 0.01, H, H + S['box_h'] - 0.035,
                       zz, zz + 0.06, {'all': BRASS, 'top': BRASS}, lw=1.2)
            parts.append(band[:2] + band[4:])            # (its two sides lie inside the oak: seen edge on, one came through as a yellow spike)   # up to the rim: they ran over
            #                                                    the top and read as parcel tape (camera 3, build chat 15)
        # the leaning stand: a small sloped reading board on the box's top, towards the speaker's side
        xa, xb = cx + s * 0.14, cx - s * 0.06
        zc = S['box_z']
        top = H + S['box_h']
        parts.append(quad([(xa, top + 0.01, zc - 0.17), (xa, top + 0.01, zc + 0.17),
                           (xb, top + 0.09, zc + 0.17), (xb, top + 0.09, zc - 0.17)], OAK_L, lw=1.4))
        # the speaker's open red folder on the stand, white pages either side of its spine (Sam's photos, note 20)
        on = lambda u, zz, up: (xa + u * (xb - xa), top + 0.01 + u * 0.08 + up, zz)
        parts.append(quad([on(-0.05, zc - 0.20, 0.004), on(-0.05, zc + 0.20, 0.004),
                           on(1.05, zc + 0.20, 0.004), on(1.05, zc - 0.20, 0.004)], BOOK_R, lw=1.2))
        for za, zb in ((zc - 0.185, zc - 0.006), (zc + 0.006, zc + 0.185)):
            parts.append(quad([on(0.04, za, 0.02), on(0.04, zb, 0.02), on(0.96, zb, 0.02), on(0.96, za, 0.02)],
                              WHITE, lw=0.8))
        # the folder's own red cover, seen from across the Table, the pages showing over it (its thin sloping top alone came out as scratches)
        xk = xb - s * 0.012
        parts.append(quad([(xk, top, zc - 0.205), (xk, top, zc + 0.205), (xk, top + 0.082, zc + 0.205), (xk, top + 0.082, zc - 0.205)], BOOK_R, lw=1.2))
        # a brass rim round the box's top
        parts.append(box(cx - S['box_w'] / 2 - 0.012, cx + S['box_w'] / 2 + 0.012, H + S['box_h'] - 0.035,
                         H + S['box_h'] + 0.005, z0 - 0.012, z1 + 0.012, {'all': BRASS, 'top': OAK_L}, lw=1.2))
        # the microphone: a small black base on the table, a slim stalk, a head leaning towards the speaker
        mx, mz = s * (W / 2 - 0.06), z0 - 0.10
        parts.append(box(mx - 0.04, mx + 0.04, H, H + 0.02, mz - 0.04, mz + 0.04, {'all': (30, 30, 32)}, lw=1.0))
        parts.append(quad([(mx - 0.006, H, mz), (mx + 0.006, H, mz), (mx + 0.006, H + 0.36, mz),
                           (mx - 0.006, H + 0.36, mz)], (30, 30, 32), lw=1.0))
        parts.append(box(mx + s * 0.01 - 0.012, mx + s * 0.06 + 0.012, H + 0.345, H + 0.375, mz - 0.012, mz + 0.012,
                         {'all': (24, 24, 26), 'top': (60, 60, 64)}, lw=1.0))
    # the books: long rows of red and gold bound volumes standing on the spine (the stills show two rows running
    # most of the table's length), and order papers by each box
    parts += table_dressing()
    # the Mace: a gold staff on brackets across the table's south end, its crown to the east
    parts += mace_parts()
    # glasses and a jug of water by each box
    for s in (-1, 1):
        parts.append(cylinder((s * 0.55, H, 0.35), 0.04, 0.12, {'side': (210, 226, 232), 'top': (230, 240, 244)}, n=10, lw=1.2))
    return parts


def _grilles(axis, c, u0, u1, y0, y1, n):
    """The Table's carving (Sam's photos, empty-2; rebuild step 4): n square panels in oak frames, each a dark
    recess filled with upright turned bars under a carved rail, a moulded band along the top (not church arches)."""
    def ex(img, cam, p):
        w = (u1 - u0) / n
        q = min(1.0, (y1 - y0) / 0.52)                     # the carving keeps its share of the panel (the Table was lowered in build chat 15 and its bars were left 2 cm tall: scratches)
        top = y1 - 0.10 * q
        cam.poly(p, _rect(axis, c, u0, u1, top + 0.015 * q, y1), lt(OAK, 1.1), INK, 0.9)      # the moulded band
        for i in range(n):
            a, b = u0 + i * w + 0.07, u0 + (i + 1) * w - 0.07
            cam.poly(p, _rect(axis, c, a, b, y0 + 0.05 * q, top - 0.03 * q), dk(OAK, 0.42), INK, 1.0)
            k = max(4, int((b - a) / 0.085))
            for j in range(1, k):                          # few bars, one flat colour each, true edges (the house finish)
                u = a + (b - a) * j / k
                r = cam.clip(_rect(axis, c, u - 0.013, u + 0.013, y0 + 0.06 * q, top - 0.04 * q))
                if len(r) >= 3 and max(v[0] for v in r) - min(v[0] for v in r) > 1.6:
                    p.poly(r, OAK_L, None, 0)
    return ex


def rod(x0, x1, y, z, r, col, lw=1.2):
    """A round rod lying west-east (the Mace's staff and knops): the outline of its two end rings, filled, with a
    light line along its top."""
    n = 10
    ring = lambda x: [(x, y + r * math.sin(t), z + r * math.cos(t)) for t in np.linspace(0, 2 * math.pi, n, endpoint=False)]
    r0, r1 = ring(x0), ring(x1)

    def side(img, cam, p):
        hull = _hull([cam.project(v)[0] for v in r0 + r1])
        if len(hull) >= 3:
            p.poly(hull, col, INK, lw)
            cam.line(p, [(x0, y + r * 0.6, z - r * 0.3), (x1, y + r * 0.6, z - r * 0.3)], lt(col, 1.18), max(1.0, lw))
    f = Face([r0[0], r0[n // 2], r1[n // 3]], None, None, None, 0, None)
    f.draw = side
    f.radius = r
    return [[f]]           # one part of one face


def mace_parts():
    """The Mace on its brackets at the table's door end, its crown to the WEST (towards the government benches, the
    Speaker's right; cameras 1, 6, 8 and 9 all show it so): a gilt staff with knops, a bowl-shaped head, and the crown
    at the very end with an orb."""
    S = SPEC
    y = S['table_h'] + 0.16
    z = 0.16
    parts = []
    for bx in (-0.3, 0.45):                       # the two brass brackets: forked cradles the staff rests in
        for dz in (-0.045, 0.045):
            parts.append(box(bx - 0.02, bx + 0.02, S['table_h'], y + 0.02, z + dz - 0.012, z + dz + 0.012,
                             {'all': BRASS_D, 'top': BRASS}, lw=1.0))
        parts.append(box(bx - 0.03, bx + 0.03, S['table_h'], S['table_h'] + 0.03, z - 0.07, z + 0.07, {'all': BRASS_D}, lw=1.0))
    parts += rod(-0.40, 0.74, y, z, 0.032, GOLD)                       # the staff
    for kx in (-0.25, -0.08, 0.08, 0.24, 0.40, 0.56):                  # knops all along it
        parts += rod(kx - 0.025, kx + 0.025, y, z, 0.048, GOLD_D)
    parts += rod(0.72, 0.78, y, z, 0.036, GOLD_D)                       # the foot
    parts += rod(-0.44, -0.40, y, z, 0.05, GOLD_D)                      # the collar under the head
    parts += rod(-0.50, -0.44, y, z, 0.07, GOLD_D)                      # the bowl's foot
    parts += rod(-0.64, -0.50, y, z, 0.10, GOLD)                        # the head's bowl
    parts += rod(-0.66, -0.64, y, z, 0.105, GOLD_D)                     # its rim
    for k in range(6):                                                  # the crown: arches rising from the rim
        a = k * math.pi / 3
        for xa, xb, rr in ((-0.69, -0.66, 0.088), (-0.72, -0.69, 0.078), (-0.75, -0.72, 0.058), (-0.77, -0.75, 0.034)):
            parts += rod(xa, xb, y + rr * math.sin(a), z + rr * math.cos(a), 0.013, GOLD)   # curving in to the orb
    parts += rod(-0.80, -0.76, y, z, 0.04, GOLD)                        # the orb where the arches meet
    parts += rod(-0.86, -0.80, y, z, 0.012, GOLD_D)                     # and its cross
    parts.append(box(-0.85, -0.83, y - 0.035, y + 0.035, z - 0.008, z + 0.008, {'all': GOLD_D}, lw=1.0))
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



# ------------------------------------------------------------------------------------------------ carving and dressing
def _P3(axis, c, u, y):
    """A point on a flat face: axis 'x' is a face standing at x = c (u runs along z); 'z' at z = c (u along x)."""
    return (c, y, u) if axis == 'x' else (u, y, c)


def _tracery(axis, c, u0, u1, y0, y1, n, fill=None, lw=1.0):
    """Gothic tracery carved on a flat face: n bays, each a dark recess under an equilateral pointed arch, split by
    a mullion and topped by a round eye (the grilles on the Table, the canopy and the panelling)."""
    fill = fill or dk(OAK, 0.58)
    cut = dk(OAK, 0.42)

    def ex(img, cam, p):
        w = (u1 - u0) / n
        for i in range(n):
            a, b = u0 + i * w + w * 0.10, u0 + (i + 1) * w - w * 0.10
            m, d = (a + b) / 2, b - a
            spring = max(y0 + 0.2 * (y1 - y0), y1 - 0.866 * d)
            rise = y1 - spring
            pts = [_P3(axis, c, a, y0), _P3(axis, c, b, y0), _P3(axis, c, b, spring)]
            for t in np.linspace(0, 1, 6)[1:]:                    # right half, centred on the left springer
                ang = t * math.pi / 3
                pts.append(_P3(axis, c, a + d * math.cos(ang), spring + rise / 0.866 * math.sin(ang)))
            for t in np.linspace(0, 1, 6)[1:]:                    # left half, centred on the right springer
                ang = math.pi * 2 / 3 + t * math.pi / 3
                pts.append(_P3(axis, c, b + d * math.cos(ang), spring + rise / 0.866 * math.sin(ang)))
            cam.poly(p, pts, fill, INK, lw)
            for la, lb in ((a + d * 0.08, m - d * 0.04), (m + d * 0.04, b - d * 0.08)):   # two lancets under it
                ld, ls = lb - la, spring + rise * 0.05
                lp = [_P3(axis, c, la, y0 + (y1 - y0) * 0.06), _P3(axis, c, lb, y0 + (y1 - y0) * 0.06), _P3(axis, c, lb, ls)]
                lp.append(_P3(axis, c, (la + lb) / 2, ls + 0.8 * ld))
                lp.append(_P3(axis, c, la, ls))
                cam.poly(p, lp, cut, INK, lw * 0.8)
            r, cy = d * 0.18, spring + rise * 0.48
            ring = [_P3(axis, c, m + r * math.cos(k * math.pi / 5), cy + r * math.sin(k * math.pi / 5)) for k in range(10)]
            cam.poly(p, ring, cut, INK, lw * 0.8)
    return ex


def _slats(axis, c, u0, u1, y0, y1, gap, col):
    """An open balustrade: thin upright slats every `gap` (the gallery fronts' top band)."""
    def ex(img, cam, p):
        for u in np.arange(u0 + gap / 2, u1, gap):
            cam.line(p, [_P3(axis, c, u, y0), _P3(axis, c, u, y1)], col, 1.2)
        cam.line(p, [_P3(axis, c, u0, y0), _P3(axis, c, u1, y0)], col, 1.4)
    return ex


def _both(*fs):
    def ex(img, cam, p):
        for f in fs:
            f(img, cam, p)
    return ex


def finial(x, y, z, k=1.0):
    """A carved oak crown on a post top (the bench ends in camera 1): a collar, a bulb and four points."""
    parts = [box(x - 0.07 * k, x + 0.07 * k, y, y + 0.04 * k, z - 0.07 * k, z + 0.07 * k, {'all': OAK_D, 'top': OAK}, lw=1.2),
             cylinder((x, y + 0.04 * k, z), 0.055 * k, 0.07 * k, {'side': OAK, 'top': OAK_L}, n=8, lw=1.2)]
    yt = y + 0.11 * k
    for dx, dz in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        bx, bz = x + dx * 0.045 * k, z + dz * 0.045 * k
        parts.append(quad([(bx - 0.02 * k * (dz != 0) - 0.0, yt, bz - 0.02 * k * (dx != 0)),
                           (bx + 0.02 * k * (dz != 0), yt, bz + 0.02 * k * (dx != 0)),
                           (bx, yt + 0.06 * k, bz)], OAK_L, None, lw=1.0))
    return parts


def bench_end_posts(only=None):
    """At each end of every bench segment, the oak end post rises above the back rail and carries a carved crown."""
    S = SPEC
    parts = []
    for s in (-1, 1):
        for k in range(5):
            if only is not None and (s, k) not in only:
                continue
            xf = S['bench_x'] + k * S['row_d']
            yp = S['step0'] + k * S['rise']
            xp = xf + 0.04 + S['seat_d'] + 0.07
            ytop = yp + S['back_h'] + 0.30
            for z0, z1 in _segments():
                for ze, t in ((z0, 1), (z1, -1)):
                    zc = ze + t * 0.05
                    parts.append(box(s * xp - 0.05, s * xp + 0.05, yp, ytop, zc - 0.05, zc + 0.05,
                                     {'all': OAK, 'top': OAK_L}, lw=1.4))
                    parts += finial(s * xp, ytop, zc)
    return parts


def table_dressing():
    S = SPEC
    W, L, H = S['table_w'], S['table_l'], S['table_h']
    zb1 = L - S['clerk_l']
    parts = []
    y0 = H + 0.10
    for x0, x1 in ((-0.27, -0.02), (0.02, 0.27)):               # two long rows of bound volumes, spines out
        z = 1.25
        while z < zb1 - 0.35:
            w = 0.055
            col = BOOK_R if int(z * 100) % 3 else BOOK_G
            parts.append(box(x0, x1, y0, y0 + 0.26, z, z + w, {'all': BOOK_G, 'left': col, 'right': col, 'top': lt(BOOK_G, 1.05)},
                             lw=0.8))
            z += w
    for s in (-1, 1):                                            # papers by each box: a white sheaf, a red folder
        cx = s * (W / 2 - 0.34)
        z1 = S['box_z'] + S['box_l'] / 2
        parts.append(quad([(cx - 0.18, H + 0.002, z1 + 0.10), (cx + 0.18, H + 0.002, z1 + 0.10),
                           (cx + 0.18, H + 0.002, z1 + 0.40), (cx - 0.18, H + 0.002, z1 + 0.40)], WHITE, (0, 1, 0), lw=1.0))
        parts.append(quad([(cx - 0.12, H + 0.004, z1 + 0.5), (cx + 0.14, H + 0.004, z1 + 0.5),
                           (cx + 0.14, H + 0.004, z1 + 0.82), (cx - 0.12, H + 0.004, z1 + 0.82)], BOOK_R, (0, 1, 0), lw=1.0))
    return parts


def bench_papers():
    """Order papers left on the benches: a few white sheets on the seats and on the back rails (fixed, not random)."""
    S = SPEC
    parts = []
    spots = [(-1, 0, -5.5), (-1, 0, 3.2), (-1, 1, 1.0), (-1, 2, -4.0), (-1, 3, 5.1), (1, 0, -1.2), (1, 0, 4.4),
             (1, 1, -6.0), (1, 2, 2.3), (1, 3, -3.4), (1, 4, 6.2), (-1, 4, -0.8), (-1, 0, -1.4), (-1, 1, 6.0),
             (-1, 2, 4.4), (-1, 3, -6.2), (1, 0, 1.6), (1, 1, 3.0), (1, 2, -5.0), (1, 3, 0.4), (1, 4, -1.9),
             (-1, 0, 6.8), (1, 0, -6.6), (-1, 2, -2.0)]
    for s, k, z in spots:
        xf = S['bench_x'] + k * S['row_d'] + 0.12
        y = S['step0'] + k * S['rise'] + S['seat_h'] + 0.004
        parts.append(quad([(s * xf, y, z), (s * (xf + 0.21), y, z + 0.03), (s * (xf + 0.20), y, z + 0.33),
                           (s * xf, y, z + 0.30)], WHITE, (0, 1, 0), lw=1.0))
    return parts


def canopy_parts(z):
    """The Speaker's canopy: two carved posts with pinnacles, a deep hood with tracery on the face the room sees, a
    pierced cresting, and the royal arms in gold above it all (camera 2 looks straight at it)."""
    parts = []
    zf = z - 0.25                                           # the hood's face, towards the room (south)
    for s in (-1, 1):
        # the canopy's sides: solid carved oak screens from the dais up to the hood, either side of the chair
        x0, x1 = sorted((s * 0.62, s * 0.78))
        parts.append(box(x0, x1, 0.30, 2.9, zf + 0.05, z + 0.80, {'all': OAK_D, 'back': OAK, 'top': OAK},
                         extras={('left' if s > 0 else 'right'): _raised_panels('x', s * 0.615, zf + 0.10, z + 0.75, 0.5, 2.8, 0.5, 4),
                                 ('right' if s > 0 else 'left'): _raised_panels('x', s * 0.785, zf + 0.10, z + 0.75, 0.5, 2.8, 0.5, 4)}))
        # and the front post of each screen, carved, rising into a pinnacle
        # pinnacles at the hood's front corners
        px = s * 0.85
        parts.append(box(px - 0.06, px + 0.06, 2.9, 3.75, zf - 0.06, zf + 0.06, {'all': OAK, 'top': OAK_L}, lw=1.4))
        parts.append(quad([(px - 0.06, 3.75, zf - 0.06), (px + 0.06, 3.75, zf - 0.06), (px, 4.05, zf)], OAK_L,
                          None, lw=1.2))
        parts.append(quad([(px - 0.06, 3.75, zf - 0.06), (px - 0.06, 3.75, zf + 0.06), (px, 4.05, zf)], OAK,
                          None, lw=1.2))
    # the hood: south face carved with four tracery bays
    parts.append(box(-0.85, 0.85, 2.9, 3.45, zf, z + 0.80, {'all': OAK_D, 'back': OAK, 'bottom': SHADOW},
                     extras={'back': _tracery('z', zf - 0.005, -0.80, 0.80, 2.95, 3.42, 4)}))
    # the cresting: a pierced band of slats on top of the hood
    parts.append(box(-0.80, 0.80, 3.45, 3.62, zf + 0.04, zf + 0.10, {'all': OAK, 'top': OAK_L},
                     extras={'back': _slats('z', zf + 0.035, -0.80, 0.80, 3.47, 3.60, 0.08, dk(OAK, 0.5))}))
    # the royal arms on a carved board above the crest: shield, supporters, crown
    parts.append(quad([(-0.85, 3.62, zf + 0.10), (0.85, 3.62, zf + 0.10), (0.85, 4.75, zf + 0.10),
                       (-0.85, 4.75, zf + 0.10)], None, (0, 0, -1), lw=0.0, line=None, extra=_royal_arms(zf + 0.10)))
    return parts


def gallery_dressing():
    """The gallery fronts' clock and the small screens Parliament TV shows hanging from them (camera 2's top)."""
    S = SPEC
    X, zn = S['wall_x'], S['north']
    parts = []
    gz = zn - S['gal_d']
    # the clock on the press gallery's front, above the Speaker: a white face in an oak ring
    cy = S['gal_y'] + 0.62
    ring = [(0.28 * math.cos(a), cy + 0.28 * math.sin(a), gz - 0.03) for a in np.linspace(0, 2 * math.pi, 17)[:-1]]
    face = [(0.21 * math.cos(a), cy + 0.21 * math.sin(a), gz - 0.04) for a in np.linspace(0, 2 * math.pi, 17)[:-1]]
    parts.append(quad(ring, OAK_D, (0, 0, -1), lw=1.4))
    parts.append(quad(face, WHITE, (0, 0, -1), lw=1.2, extra=_hands(gz - 0.05, cy)))
    # small screens hanging under the side galleries near the Speaker's end: one green clock, one black
    # annunciator, each side
    for s in (-1, 1):
        gx = s * (X - S['gal_d']) - s * 0.05
        for zc, col, txt in ((6.4, (30, 120, 70), (190, 240, 200)), (4.6, (22, 22, 26), (80, 130, 220))):
            y1, y0 = S['gal_y'] - 0.05, S['gal_y'] - 0.45
            pts = [(gx, y0, zc - 0.30), (gx, y0, zc + 0.30), (gx, y1, zc + 0.30), (gx, y1, zc - 0.30)]
            parts.append(quad(pts, col, (-s, 0, 0), lw=1.4, extra=_screen_text(gx - s * 0.005, y0, y1, zc, txt)))
    return parts


def _hands(z, cy):
    def ex(img, cam, p):
        cam.line(p, [(0, cy, z), (0.0, cy + 0.15, z)], INK, 1.6)
        cam.line(p, [(0, cy, z), (0.10, cy - 0.04, z)], INK, 1.6)
    return ex


def _screen_text(x, y0, y1, zc, col):
    def ex(img, cam, p):
        for i in range(2):
            y = y0 + (y1 - y0) * (0.35 + 0.3 * i)
            cam.line(p, [(x, y, zc - 0.20), (x, y, zc + 0.16 - 0.1 * i)], col, 2.0)
    return ex


def _frieze(axis, c, u0, u1, y, col):
    """A carved band under the gallery: a row of small blocks."""
    def ex(img, cam, p):
        for u in np.arange(u0 + 0.15, u1, 0.30):
            cam.poly(p, [_P3(axis, c, u - 0.07, y - 0.10), _P3(axis, c, u + 0.07, y - 0.10),
                         _P3(axis, c, u + 0.07, y), _P3(axis, c, u - 0.07, y)], col, INK, 0.8)
    return ex


# ------------------------------------------------------------------------------------------------ walls, galleries, ceiling
# Rebuild step 1 (Sam's Y, 20 Dec; his photos references/commons/sam-photos/empty-1..3): square raised oak panels in
# rows, gallery fronts of upright rails, tall leaded windows, a dark timber ceiling with a skylight and hanging lanterns.
GLASS, GLASS_D = (204, 212, 204), (150, 160, 154)     # leaded windows as the photos show them (grey-green, not blue)
LEAD = (92, 96, 92)
STONE = (184, 160, 120)
STONE_W = (126, 110, 84)                           # the walls above the side galleries (stone)
CEIL, BEAM = (58, 40, 26), (100, 70, 42)
SKY, SKY_BAR = (238, 236, 220), (150, 146, 128)
LAMP, LAMP_D = (250, 246, 228), (214, 200, 160)


def _rect(axis, c, u0, u1, y0, y1):
    return [_P3(axis, c, u0, y0), _P3(axis, c, u1, y0), _P3(axis, c, u1, y1), _P3(axis, c, u0, y1)]


def _raised_panels(axis, c, u0, u1, y0, y1, pw, rows):
    """Square raised oak panels in rows: each a dark sunk frame round a lighter raised field, lit along its top edge
    (the panelling under the galleries and on the end walls)."""
    sunk, field, lit = dk(PANEL, 0.72), lt(PANEL, 1.06), lt(PANEL, 1.3)

    def ex(img, cam, p):
        n = max(1, int(round((u1 - u0) / pw)))
        w, h = (u1 - u0) / n, (y1 - y0) / rows
        for i in range(n):
            a, b = u0 + i * w + 0.05, u0 + (i + 1) * w - 0.05
            for j in range(rows):
                ya, yb = y0 + j * h + 0.05, y0 + (j + 1) * h - 0.05
                cam.poly(p, _rect(axis, c, a, b, ya, yb), sunk, INK, 0.7)
                k = min(0.10, 0.16 * (b - a))
                cam.poly(p, _rect(axis, c, a + k, b - k, ya + k, yb - k), field, dk(PANEL, 0.6), 0.5)
                cam.line(p, [_P3(axis, c, a + k, yb - k), _P3(axis, c, b - k, yb - k)], lit, 1.0)
    return ex


def _pilasters(axis, c, u0, u1, y0, y1, step):
    """Upright oak pilasters between the windows above the galleries."""
    def ex(img, cam, p):
        for u in np.arange(u0 + step, u1 - 0.1, step):
            cam.poly(p, _rect(axis, c, u - 0.16, u + 0.16, y0, y1), dk(STONE_W, 0.86), INK, 0.9)
    return ex


def _windows(axis, c, u0, u1, y0, y1, step, w):
    """Tall leaded windows: a stone surround, two lights split by a mullion and a transom, small square leading."""
    def ex(img, cam, p):
        for u in np.arange(u0 + step / 2, u1 - step / 2 + 0.01, step):
            a, b = u - w / 2, u + w / 2
            cam.poly(p, _rect(axis, c, a - 0.08, b + 0.08, y0 - 0.1, y1 + 0.1), STONE, INK, 1.2)
            cam.poly(p, _rect(axis, c, a, b, y0, y1), GLASS, INK, 1.0)
            tr = y0 + (y1 - y0) * 0.72
            for uu in np.arange(a + 0.15, b - 0.05, 0.15):
                cam.line(p, [_P3(axis, c, uu, y0), _P3(axis, c, uu, y1)], LEAD, 0.6)
            for yy in np.arange(y0 + 0.18, y1 - 0.05, 0.18):
                cam.line(p, [_P3(axis, c, a, yy), _P3(axis, c, b, yy)], LEAD, 0.6)
            cam.poly(p, _rect(axis, c, u - 0.05, u + 0.05, y0, y1), STONE, INK, 0.8)       # the mullion
            cam.poly(p, _rect(axis, c, a, b, tr - 0.04, tr + 0.04), STONE, INK, 0.8)       # the transom
            cam.poly(p, _rect(axis, c, a, b, y0, y0 + 0.5), GLASS_D, None, 0)               # its lower lights darker
            for uu in np.arange(a + 0.15, b - 0.05, 0.15):
                cam.line(p, [_P3(axis, c, uu, y0), _P3(axis, c, uu, y0 + 0.5)], LEAD, 0.6)
    return ex


def _stone_band(axis, c, u0, u1, y0, y1):
    """The pale stone wall high on the end walls, with a row of small square windows."""
    def ex(img, cam, p):
        cam.poly(p, _rect(axis, c, u0, u1, y0, y1), STONE, INK, 1.0)
        for u in np.linspace(u0 + 1.2, u1 - 1.2, 7):
            m = (y0 + y1) / 2
            cam.poly(p, _rect(axis, c, u - 0.3, u + 0.3, m - 0.35, m + 0.35), dk(GLASS_D, 0.7), INK, 1.0)
    return ex


def _balusters(axis, c, u0, u1, y0, y1, gap, post):
    """The open rail: upright turned balusters every `gap`, a square post every `post`, against the dark gallery."""
    def ex(img, cam, p):
        for u in np.arange(u0 + gap / 2, u1, gap):
            if abs(((u - u0) % post) - post / 2) > post / 2 - 0.12:
                continue                                   # where a post stands
            cam.poly(p, _rect(axis, c, u - 0.022, u + 0.022, y0, y1), OAK_L, INK, 0.7)
            ym = y0 + (y1 - y0) * 0.45                     # the turned swell
            cam.poly(p, _rect(axis, c, u - 0.036, u + 0.036, ym - 0.06, ym + 0.06), OAK_L, INK, 0.7)
        for u in np.arange(u0 + post / 2, u1, post):
            cam.poly(p, _rect(axis, c, u - 0.07, u + 0.07, y0 - 0.02, y1), OAK, INK, 1.0)
    return ex


def gallery_front(axis, g, u0, u1, n, y=None):
    """A gallery's front facing the floor (Sam's photos): a panelled base, an open rail of upright balusters with
    square posts against the dark gallery behind, an oak handrail with the posts' caps standing above it. `y`: its
    foot (the galleries' underside; a back tier stands higher)."""
    S = SPEC
    gy = S['gal_y'] if y is None else y
    o = n[0] if axis == 'x' else n[2]
    c = g + o * 0.01
    parts = [quad(_rect(axis, g, u0, u1, gy, gy + 0.40), OAK_D, n, lw=2.0,
                  extra=_raised_panels(axis, c, u0 + 0.05, u1 - 0.05, gy + 0.04, gy + 0.36, 0.55, 1)),
             quad(_rect(axis, g - o * 0.15, u0, u1, gy + 0.40, gy + 1.0), (52, 36, 24), n, lw=1.4),
             quad(_rect(axis, g, u0, u1, gy + 0.40, gy + 1.0), None, n, lw=0.0, line=None,
                  extra=_balusters(axis, c, u0, u1, gy + 0.40, gy + 1.0, 0.11, 1.75))]
    rail = (g - o * 0.08, g + o * 0.04)
    if axis == 'x':
        parts.append(box(rail[0], rail[1], gy + 1.0, gy + 1.08, u0, u1, {'all': OAK, 'top': OAK_L}, lw=1.4))
    else:
        parts.append(box(u0, u1, gy + 1.0, gy + 1.08, rail[0], rail[1], {'all': OAK, 'top': OAK_L}, lw=1.4))
    for u in np.arange(u0 + 1.75 / 2, u1, 1.75):
        if axis == 'x':
            parts.append(box(g - o * 0.08, g + o * 0.06, gy + 1.08, gy + 1.2, u - 0.08, u + 0.08,
                             {'all': OAK, 'top': OAK_L}, lw=1.2))
        else:
            parts.append(box(u - 0.08, u + 0.08, gy + 1.08, gy + 1.2, g - o * 0.08, g + o * 0.06,
                             {'all': OAK, 'top': OAK_L}, lw=1.2))
    return parts


def lantern(x, z, y0, top):
    """A hanging glass lantern on its chain (Sam's photos): a six-sided glass body framed in brass, a brass cap and
    a drop below."""
    r, h = 0.40, 0.74
    parts = [cylinder((x, y0 - 0.20, z), 0.06, 0.08, {'side': BRASS_D, 'top': BRASS}, n=6, lw=1.0, top=False),
             cylinder((x, y0 - 0.12, z), 0.22, 0.12, {'side': LAMP_D, 'top': LAMP}, n=6, lw=1.2, top=False)]
    body = cylinder((x, y0, z), r, h, {'side': LAMP, 'top': LAMP}, n=6, lw=1.6, top=False)
    ring0 = [(x + r * math.cos(a), y0, z + r * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 6, endpoint=False)]
    draw0 = body[0].draw

    def framed(img, cam, p):
        draw0(img, cam, p)
        mid = cam.project((x, y0, z))[0][0]
        for v in ring0:                                    # the brass frame's uprights on the near side
            q = cam.project(v)[0][0]
            cam.line(p, [v, (v[0], y0 + h, v[2])], BRASS_D, 1.4 if abs(q - mid) > 2 else 1.2)
        cam.line(p, [(x - r, y0 + h * 0.5, z), (x + r, y0 + h * 0.5, z)], LAMP_D, 1.0)
    body[0].draw = framed
    parts.append(body)
    parts.append(cylinder((x, y0 + h, z), r + 0.05, 0.07, {'side': BRASS_D, 'top': BRASS}, n=6, lw=1.4))
    parts.append(cylinder((x, y0 + h + 0.07, z), 0.16, 0.14, {'side': BRASS_D, 'top': BRASS}, n=6, lw=1.2))
    parts.append(quad([(x - 0.008, top, z), (x + 0.008, top, z), (x + 0.008, y0 + h + 0.21, z),
                       (x - 0.008, y0 + h + 0.21, z)], (40, 34, 26), lw=0.8))
    return parts


def ceiling_parts(top):
    """The dark timber ceiling in a grid of beams, a long pale skylight down the middle in a sunk well, and the
    hanging lanterns either side of it (Sam's photos, empty-3)."""
    S = SPEC
    X, zs, zn = S['wall_x'], S['south'], S['north']
    sx, s0, s1, d = S['sky_x'], S['sky_s'], S['sky_n'], S['sky_d']
    down = (0, -1, 0)

    def beams(x0, x1, z0, z1):
        def ex(img, cam, p):
            for xx in np.arange(-X + 1.15, X, 1.15):
                if x0 < xx < x1:
                    cam.line(p, [(xx, top - 0.01, z0), (xx, top - 0.01, z1)], BEAM, 3.0)
            for zz in np.arange(zs + 1.15, zn, 1.15):
                if z0 < zz < z1:
                    cam.line(p, [(x0, top - 0.01, zz), (x1, top - 0.01, zz)], BEAM, 3.0)
        return ex
    parts = [quad([(-X, top, zs), (-sx, top, zs), (-sx, top, zn), (-X, top, zn)], CEIL, down, lw=1.0,
                  extra=beams(-X, -sx, zs, zn)),
             quad([(sx, top, zs), (X, top, zs), (X, top, zn), (sx, top, zn)], CEIL, down, lw=1.0,
                  extra=beams(sx, X, zs, zn)),
             quad([(-sx, top, zs), (sx, top, zs), (sx, top, s0), (-sx, top, s0)], CEIL, down, lw=1.0),
             quad([(-sx, top, s1), (sx, top, s1), (sx, top, zn), (-sx, top, zn)], CEIL, down, lw=1.0)]

    def glazing(img, cam, p):
        for xx in np.arange(-sx + 0.24, sx, 0.24):
            cam.line(p, [(xx, top + d - 0.01, s0), (xx, top + d - 0.01, s1)], SKY_BAR, 1.0)
        for zz in np.arange(s0 + 0.3, s1, 0.3):
            cam.line(p, [(-sx, top + d - 0.01, zz), (sx, top + d - 0.01, zz)], SKY_BAR, 1.0)
        for zz in np.arange(s0 + 1.2, s1, 1.2):
            cam.line(p, [(-sx, top + d - 0.01, zz), (sx, top + d - 0.01, zz)], dk(SKY_BAR, 0.7), 2.4)
    parts.append(quad([(-sx, top + d, s0), (sx, top + d, s0), (sx, top + d, s1), (-sx, top + d, s1)], SKY, down,
                      lw=1.4, extra=glazing))
    for sgn in (-1, 1):                                     # the well's sides, dark timber
        parts.append(quad([(sgn * sx, top, s0), (sgn * sx, top, s1), (sgn * sx, top + d, s1), (sgn * sx, top + d, s0)],
                          dk(CEIL, 0.85), (-sgn, 0, 0), lw=1.2))
    for zz, nz in ((s0, 1), (s1, -1)):
        parts.append(quad([(-sx, top, zz), (sx, top, zz), (sx, top + d, zz), (-sx, top + d, zz)], dk(CEIL, 0.85),
                          (0, 0, nz), lw=1.2))
    # a dark cornice where the walls meet the ceiling
    for sgn in (-1, 1):
        parts.append(box(sgn * X - sgn * 0.25, sgn * X, top - 0.3, top, zs, zn, {'all': dk(CEIL, 1.2)}, lw=1.2))
    for zw, o in ((zn, -1), (zs, 1)):
        parts.append(box(-X, X, top - 0.3, top, min(zw, zw + o * 0.25), max(zw, zw + o * 0.25), {'all': dk(CEIL, 1.2)}, lw=1.2))
    for z in (-1.8, 3.6):                                   # two pairs of lanterns either side of the skylight (empty-3)
        for sgn in (-1, 1):
            parts += lantern(sgn * (sx + 0.40), z, S['gal_y'] + 1.7 + 0.25 * (z > 0), top)
    return parts


# ------------------------------------------------------------------------------------------------ the Speaker's end
W_IN, W_OUT, WING_TOP = 0.42, 0.61, 1.30   # the Speaker's chair: the wings' inner and outer faces (m from the middle)
#                                           and their top over the floor (build chat 14, Sam's Y: camera 5's still,
#                                           the wings' outer edges 1410 px apart, the gap between them 920 px; the top
#                                           level with the Speaker's upper chest)


def chair_wing(s, z, n=9):
    """One of the Speaker's chair's arms as camera 5's still shows them: a tall padded green wing from the dais up to
    WING_TOP, topped by a half-round roll the wing's thickness across, running from the front of the chair to its
    back (from the front its top reads round). Returns parts."""
    x0, x1 = s * W_IN, s * W_OUT
    r = (W_OUT - W_IN) / 2
    xc, yc = s * (W_IN + r), WING_TOP - r
    z0, z1 = z - 0.05, z + 0.62
    parts = [box(x0, x1, 0.30, yc, z0, z1, {'all': GREEN, 'front': GREEN, 'back': GREEN_D})]
    arc = [(xc + r * math.cos(a), yc + r * math.sin(a)) for a in np.linspace(0, math.pi, n)]
    roll = []
    for (xa, ya), (xb, yb) in zip(arc, arc[1:]):
        nx, ny = (xa + xb) / 2 - xc, (ya + yb) / 2 - yc
        shade = GREEN_L if ny > 0.7 * r else GREEN
        roll.append(Face([(xa, ya, z0), (xb, yb, z0), (xb, yb, z1), (xa, ya, z1)], (nx, ny, 0.0), shade, line=shade,
                         lw=1.0))                    # no ink between the facets: one smooth roll
    cap = [(x, y, z0) for x, y in arc]
    roll.append(Face(cap, (0.0, 0.0, -1.0), GREEN, lw=2.0))
    roll.append(Face([(x, y, z1) for x, y in arc], (0.0, 0.0, 1.0), GREEN_D, lw=2.0))
    parts.append(roll)
    return parts


def speaker_parts():
    S = SPEC
    z = S['chair_z']
    parts = []
    # the dais
    parts.append(box(-1.3, 1.3, 0.0, 0.30, z - 0.6, z + 1.2, {'all': OAK_D, 'top': CARPET_D}))
    # the chair: a green leather seat and tall back with oak arms
    parts.append(box(-W_IN, W_IN, 0.30, 0.80, z, z + 0.62, {'all': GREEN, 'top': GREEN_L}))
    # rebuild step 3 (Sam's photos, empty-2): the canopy's carved oak back rises behind a buttoned green chair back
    # with a rounded top (it was one green slab 2.3 m tall: camera 5 showed only that)
    parts.append(box(-0.61, 0.61, 0.30, 2.9, z + 0.62, z + 0.80, {'all': OAK, 'back': OAK_L}, lw=2.2,
                     extras={'back': _both(_raised_panels('z', z + 0.615, -0.56, 0.56, 1.95, 2.85, 0.28, 3),
                                           _arch_top(z + 0.612, 0.50, 1.72, 0.16))}))
    parts.append(box(-W_IN, W_IN, 0.80, 1.72, z + 0.50, z + 0.62, {'all': GREEN_D, 'back': GREEN, 'top': GREEN_L},
                     lw=2.0, extras={'back': _pleats_z(z + 0.495, -W_IN + 0.04, W_IN - 0.04, 0.84, 1.68)}))
    for s in (-1, 1):
        parts += chair_wing(s, z)
    parts += canopy_parts(z)
    # the Speaker's small desk in front of the chair
    parts.append(box(-0.6, 0.6, 0.30, 0.95, z - 0.55, z - 0.15, {'all': OAK, 'top': TABLE_TOP}))
    # the clerks' chairs at the table's north end (green backs, facing the room)
    for cx in (-0.7, 0.0, 0.7):
        zc = S['table_l'] + 0.55
        parts.append(box(cx - 0.25, cx + 0.25, 0.0, 0.46, zc - 0.25, zc + 0.20, {'all': GREEN, 'top': GREEN_L}))
        parts.append(box(cx - 0.26, cx + 0.26, 0.0, 1.10, zc + 0.20, zc + 0.30, {'all': OAK, 'back': GREEN}))
    return parts


def _royal_arms(z):
    """The royal coat of arms over the Speaker's chair (Sam's photos): a crowned shield in four quarters (England's
    red twice, Scotland's gold, Ireland's blue), the gold lion and the white unicorn either side, the motto beneath."""
    RED, BLUE, UNI = (178, 40, 36), (40, 66, 140), (236, 232, 220)

    def P(x, y):
        return (x, y, z - 0.01)

    def ex(img, cam, p):
        cx, cy = 0.0, 4.02                                   # the shield's centre
        w, h = 0.24, 0.30
        shield = [P(cx - w, cy + h), P(cx + w, cy + h), P(cx + w, cy - h * 0.3), P(cx + w * 0.6, cy - h * 0.8),
                  P(cx, cy - h), P(cx - w * 0.6, cy - h * 0.8), P(cx - w, cy - h * 0.3)]
        cam.poly(p, shield, GOLD, INK, 1.6)
        q = [(cx - w, cy + h, cx, cy, RED), (cx, cy + h, cx + w, cy, GOLD), (cx - w, cy, cx, cy - h * 0.9, BLUE),
             (cx, cy, cx + w, cy - h * 0.9, RED)]
        for x0, y0, x1, y1, col in q:
            pts = [P(x0 + 0.02, y0 - 0.02), P(x1 - 0.02, y0 - 0.02), P(x1 - 0.02, y1 + 0.02), P(x0 + 0.02, y1 + 0.02)]
            cam.poly(p, pts, col, INK, 0.8)
        for (x0, y0, x1, y1, col) in (q[0], q[3]):            # England's gold lions, as three small bars
            for i in range(3):
                yy = y0 - 0.06 - i * (y0 - y1 - 0.04) / 3.2
                cam.line(p, [P(x0 + 0.05, yy), P(x1 - 0.05, yy)], GOLD, 1.6)
        cam.line(p, [P(cx + 0.06, cy + h - 0.08), P(cx + 0.17, cy + 0.06)], RED, 2.0)      # Scotland's red lion
        cam.line(p, [P(cx - 0.12, cy - 0.06), P(cx - 0.08, cy - 0.2)], GOLD, 1.6)          # Ireland's harp
        # the crown over the shield
        cy2 = cy + h + 0.04
        crown = [P(cx - 0.17, cy2), P(cx + 0.17, cy2), P(cx + 0.20, cy2 + 0.14), P(cx + 0.09, cy2 + 0.09),
                 P(cx, cy2 + 0.20), P(cx - 0.09, cy2 + 0.09), P(cx - 0.20, cy2 + 0.14)]
        cam.poly(p, crown, GOLD, INK, 1.2)
        cam.poly(p, [P(cx - 0.12, cy2 + 0.03), P(cx + 0.12, cy2 + 0.03), P(cx + 0.12, cy2 + 0.08),
                     P(cx - 0.12, cy2 + 0.08)], RED, INK, 0.6)
        cam.poly(p, [P(cx - 0.03, cy2 + 0.2), P(cx + 0.03, cy2 + 0.2), P(cx, cy2 + 0.26)], GOLD, INK, 0.8)
        # the supporters, standing on their hind legs against the shield: the lion (gold) and the unicorn (white)
        for sgn, col in ((-1, GOLD), (1, UNI)):
            x = cx + sgn * 0.42
            body = [P(x - 0.10, cy - 0.28), P(x + 0.10, cy - 0.28), P(x + 0.12, cy + 0.10), P(x + sgn * 0.02, cy + 0.32),
                    P(x - sgn * 0.12, cy + 0.36), P(x - 0.10, cy + 0.06)]
            cam.poly(p, body, col, INK, 1.2)
            head = [(x + sgn * 0.01 + 0.09 * math.cos(t), cy + 0.40 + 0.08 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 9)[:-1]]
            cam.poly(p, [P(a, b) for a, b in head], col, INK, 1.0)
            cam.line(p, [P(x - sgn * 0.02, cy + 0.20), P(x - sgn * 0.17, cy + 0.12)], col, 3.0)     # the raised paw
            if sgn > 0:
                cam.line(p, [P(x + 0.03, cy + 0.46), P(x - 0.06, cy + 0.62)], GOLD, 1.6)            # the horn
            else:
                cam.poly(p, [P(a + 0.02 * math.cos(math.atan2(b - cy - 0.40, a - x)), b + 0.02 *
                               math.sin(math.atan2(b - cy - 0.40, a - x))) for a, b in head], GOLD_D, INK, 0.8)
                cam.poly(p, [P(a, b) for a, b in head], col, INK, 1.0)                               # the mane round it
        # the motto on its ribbon
        cam.poly(p, [P(-0.48, cy - 0.34), P(0.48, cy - 0.34), P(0.44, cy - 0.44), P(-0.44, cy - 0.44)], UNI, INK, 1.0)
        cam.line(p, [P(-0.34, cy - 0.39), P(0.34, cy - 0.39)], dk(GOLD_D, 0.7), 1.2)
    return ex


def _arch_top(z, r, y, rise):
    """The chair back's rounded green top, laid on the canopy's face just behind it."""
    def ex(img, cam, p):
        cam.poly(p, [(r * math.cos(t), y + rise * math.sin(t), z) for t in np.linspace(0, math.pi, 11)], GREEN, INK, 2.0)
    return ex


def _boss(x, y, z, r):
    """A carved round boss on a face standing across the room."""
    def ex(img, cam, p):
        ring = [(x + r * math.cos(t), y + r * math.sin(t), z) for t in np.linspace(0, 2 * math.pi, 13)[:-1]]
        cam.poly(p, ring, OAK_L, INK, 1.0)
    return ex


def _pleats_z(z, x0, x1, y0, y1):
    """Buttoned leather on a face standing across the room (the Speaker's chair back): upright pleats, two rows of
    buttons."""
    def ex(img, cam, p):
        for x in np.arange(x0 + 0.06, x1, 0.12):
            cam.line(p, [(x, y0, z), (x, y1, z)], dk(GREEN, 0.42), 1.5)
        r, t = 0.014, np.linspace(0, 2 * np.pi, 17)[:-1]
        for j, yb in enumerate((y0 + (y1 - y0) * 0.35, y0 + (y1 - y0) * 0.7)):
            for x in np.arange(x0 + 0.06 + 0.06 * j, x1 - 0.02, 0.12):
                _dot(cam, p, [(x + r * math.cos(a), yb + r * math.sin(a), z) for a in t], dk(GREEN, 0.45))
    return ex


# ------------------------------------------------------------------------------------------------ floor, walls, galleries
DOOR_X = 1.42         # half the width of the great doorway and its carved surround (Sam's photos full-1, full-3; still 130430)
CROSS_X = 1.62        # the cross benches either side start here
CROSS = [(0.10, -8.02), (0.40, -8.60)]     # their two rows: (platform height, z of the seat's front); they face the Table


def _shields(axis, c, u0, u1, y0, y1):
    """The carved band along the top of the end wall's panelling (still 123708): square bays, each a painted-looking
    shield among cut leaves."""
    def ex(img, cam, p):
        n = max(1, int(round((u1 - u0) / 0.62)))
        w = (u1 - u0) / n
        cam.poly(p, _rect(axis, c, u0, u1, y0, y1), dk(PANEL, 0.72), INK, 0.8)
        for i in range(n):
            a, b = u0 + i * w + 0.03, u0 + (i + 1) * w - 0.03
            cam.poly(p, _rect(axis, c, a, b, y0 + 0.04, y1 - 0.04), dk(PANEL, 0.86), dk(PANEL, 0.5), 0.6)
            m, h, r = (a + b) / 2, y1 - y0, 0.13
            top, foot = y1 - 0.12, y0 + 0.10
            cam.poly(p, [_P3(axis, c, u, y) for u, y in ((m - r, top), (m + r, top), (m + r, (top + foot) / 2),
                                                         (m, foot), (m - r, (top + foot) / 2))], lt(PANEL, 1.18), INK, 0.7)
            for sg in (-1, 1):
                cam.line(p, [_P3(axis, c, m + sg * (r + 0.03), foot + 0.02), _P3(axis, c, m + sg * (r + 0.09), (top + foot) / 2),
                             _P3(axis, c, m + sg * (r + 0.03), top)], dk(PANEL, 0.5), 1.0)
    return ex


def _door_leaf(c, x0, x1, hinge):
    """One leaf of the great doors (stills 130430, 132830): a tall field of upright folds, a rail, two square panels
    carved with a lozenge at the foot, a brass handle by the join; carved arches along the top."""
    wood, sunk = lt(OAK_D, 1.12), dk(OAK_D, 0.8)

    def ex(img, cam, p):
        cam.poly(p, _rect('z', c, x0 + 0.05, x1 - 0.05, 0.86, 2.14), sunk, INK, 0.9)
        n = 9
        w = (x1 - x0 - 0.10) / n
        for i in range(n):
            a = x0 + 0.05 + i * w
            cam.poly(p, _rect('z', c, a + w * 0.18, a + w * 0.82, 0.90, 2.10), wood, dk(OAK_D, 0.6), 0.6)
        _tracery('z', c, x0 + 0.05, x1 - 0.05, 2.22, 2.68, 3, fill=sunk)(img, cam, p)
        h = (x1 - x0 - 0.10) / 2
        for i in range(2):
            a = x0 + 0.05 + i * h
            cam.poly(p, _rect('z', c, a + 0.02, a + h - 0.02, 0.22, 0.74), sunk, INK, 0.8)
            m, my = a + h / 2, 0.48
            cam.poly(p, [_P3('z', c, m, my + 0.21), _P3('z', c, m + 0.17, my), _P3('z', c, m, my - 0.21),
                         _P3('z', c, m - 0.17, my)], wood, INK, 0.8)
            cam.poly(p, [_P3('z', c, m, my + 0.09), _P3('z', c, m + 0.07, my), _P3('z', c, m, my - 0.09),
                         _P3('z', c, m - 0.07, my)], sunk, INK, 0.6)
        u = x1 - 0.09 if hinge < 0 else x0 + 0.05
        cam.poly(p, _rect('z', c, u, u + 0.04, 1.16, 1.46), BRASS, INK, 0.9)
    return ex


def door_end_parts():
    """The Bar end as it is (Sam, 21 Dec: "blank and not quite correct background on other side of chamber"; his photos
    full-1, full-3, full-5, the broadcast's 115100, 130430): double doors in a deep carved surround, and either side two
    rows of green cross benches behind an oak front, facing the Table, a crowned post at each inner end. The benches are
    the room's own sizes, so its MPs sit on them."""
    S = SPEC
    zs, X, gy = S['south'], S['wall_x'], S['gal_y']
    parts = []
    c = zs + 0.05
    for x0, x1, h in ((-1.0, -0.01, -1), (0.01, 1.0, 1)):
        parts.append(quad([(x0, 0, c), (x1, 0, c), (x1, 2.76, c), (x0, 2.76, c)], OAK_D, (0, 0, 1), lw=1.8,
                          extra=_door_leaf(c + 0.01, x0, x1, h)))
    zf = zs + 0.34                                             # the surround stands out from the wall
    for s in (-1, 1):
        parts.append(box(s * 1.0, s * 1.30, 0.0, 2.76, zs, zf, {'all': OAK, 'left': OAK_D, 'right': OAK_D}, lw=1.8,
                         extras={'back': _slats('z', zf + 0.005, min(s * 1.03, s * 1.27), max(s * 1.03, s * 1.27),
                                                 0.3, 2.6, 0.08, dk(OAK, 0.55)),
                                 'front': _slats('z', zf + 0.005, min(s * 1.03, s * 1.27), max(s * 1.03, s * 1.27),
                                                 0.3, 2.6, 0.08, dk(OAK, 0.55))}))
        parts.append(box(s * 0.97, s * 1.36, 0.0, 0.24, zs, zf + 0.05, {'all': OAK_D, 'top': OAK}, lw=1.6))
    parts.append(box(-1.30, 1.30, 2.76, 3.26, zs, zf, {'all': OAK, 'bottom': SHADOW}, lw=1.8,
                     extras={'back': _tracery('z', zf + 0.005, -1.24, 1.24, 2.82, 3.20, 8),
                             'front': _tracery('z', zf + 0.005, -1.24, 1.24, 2.82, 3.20, 8)}))
    parts.append(box(-1.40, 1.40, 3.26, 3.40, zs, zf + 0.09, {'all': OAK_L, 'bottom': SHADOW}, lw=1.8))
    for s in (-1, 1):
        x0, x1 = sorted((s * CROSS_X, s * (X - 0.02)))
        for yp, z1 in CROSS:                                   # platform, seat, back, oak rail (bench_rows' sizes)
            z0 = z1 - S['seat_d']
            ys, yb = yp + S['seat_h'], yp + S['back_h']
            zb = max(zs + 0.01, z0 - 0.09)
            parts.append(box(x0, x1, 0.0, yp, zb, z1 + 0.05, {'all': OAK_D, 'top': (104, 92, 70)}, lw=1.4))
            parts.append(box(x0, x1, yp, ys, z0, z1, {'all': GREEN, 'top': GREEN_L}, lw=1.6))
            parts.append(box(x0, x1, ys, yb, zb, z0 + 0.02, {'all': GREEN}, lw=1.6,
                             extras={k: _slats('z', z0 + 0.025, x0, x1, ys + 0.03, yb - 0.02, 0.16, GREEN_D)
                                     for k in ('front', 'back')}))
            parts.append(box(x0, x1, yb, yb + 0.09, zb, z0 + 0.05, {'all': OAK_D, 'top': OAK_L}, lw=1.4))
            xe = s * CROSS_X
            parts.append(box(xe - s * 0.07, xe, 0.0, yb + 0.02, zb, z1 + 0.05, {'all': OAK, 'top': OAK_L}, lw=1.6))
            parts += finial(xe - s * 0.035, yb + 0.02, z0 + 0.02)
        zq = CROSS[0][1] + 0.22                                # the oak front before the first row, up to the side benches
        xw = s * (S['bench_x'] + 0.55)
        a, b = sorted((s * (CROSS_X - 0.07), xw))
        parts.append(box(a, b, 0.0, 0.78, zq - 0.06, zq, {'all': OAK, 'top': OAK_L}, lw=1.8,
                         extras={k: _raised_panels('z', zq + 0.005, a + 0.03, b - 0.03, 0.08, 0.70, 0.5, 1)
                                 for k in ('front', 'back')}))
        parts.append(box(s * (CROSS_X - 0.11), s * (CROSS_X - 0.01), 0.0, 1.12, zq - 0.09, zq + 0.02,
                         {'all': OAK, 'top': OAK_L}, lw=1.6))
        parts += finial(s * (CROSS_X - 0.06), 1.12, zq - 0.035)
    return parts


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
                           (x + 0.035, 0.002, 5.16), (x - 0.035, 0.002, 5.16)],
                          RED_LINE, (0, 1, 0), lw=0.0, line=RED_LINE))
    parts.append(quad([(-S['bench_x'], 0.002, S['bar_z'] - 0.04), (S['bench_x'], 0.002, S['bar_z'] - 0.04),
                       (S['bench_x'], 0.002, S['bar_z'] + 0.04), (-S['bench_x'], 0.002, S['bar_z'] + 0.04)],
                      WHITE, (0, 1, 0), lw=0.0, line=WHITE))
    top = S['gal_y'] + S['ceil_h']
    gy = S['gal_y']
    # side walls: square raised oak panels in rows under the galleries (Sam's photos: not pointed arches), a carved
    # band under each gallery; above the galleries, oak with tall leaded windows (rebuild step 1, Sam's Y, 20 Dec)
    for s in (-1, 1):
        x = s * X
        xi = x - s * 0.01
        parts.append(quad([(x, 0, zs), (x, 0, zn), (x, gy, zn), (x, gy, zs)], PANEL, (-s, 0, 0), lw=2.0,
                          extra=_raised_panels('x', xi, zs, zn, 0.25, gy - 0.42, 0.82, 3)))
        parts.append(quad([(x, gy, zs), (x, gy, zn), (x, top, zn), (x, top, zs)], STONE_W, (-s, 0, 0), lw=2.0,
                          extra=_both(_pilasters('x', xi, zs, zn, gy + 2.3, top - 0.35, 3.0),
                                      _windows('x', xi, zs, zn, gy + 2.55, top - 0.6, 3.0, 1.25))))
        # the gallery: a deep overhang above the back rows; its front a panelled base, upright rails and a handrail
        gx = s * (X - S['gal_d'])
        parts.append(box(gx, x, gy, gy + 0.25, zs, zn, {'all': OAK_D, 'bottom': SHADOW}, lw=1.8))
        parts += gallery_front('x', gx, zs, zn, (-s, 0, 0))
        # its seats rise in tiers to a second rail against the wall (Sam's photos: two rails up each side)
        bx = s * (X - 0.55)
        parts.append(quad([(gx, gy + 0.25, zs), (gx, gy + 0.25, zn), (bx, gy + 1.05, zn), (bx, gy + 1.05, zs)],
                          (60, 42, 28), (-s * 0.7, 0.7, 0), lw=1.2))
        parts += gallery_front('x', bx, zs, zn, (-s, 0, 0), y=gy + 1.05)
        parts.append(quad([(x - s * 0.02, gy - 0.32, zs), (x - s * 0.02, gy - 0.32, zn),
                           (x - s * 0.02, gy, zn), (x - s * 0.02, gy, zs)], PANEL_D, (-s, 0, 0), lw=1.2,
                          extra=_frieze('x', x - s * 0.03, zs, zn, gy - 0.06, OAK)))
        # the hanging microphones: thin cables from the ceiling over the benches
        for z in np.arange(S['bench_s'] + 1.5, S['bench_n'], 3.0):
            mx = s * (S['bench_x'] + 2.0)
            parts.append(quad([(mx - 0.006, top, z), (mx + 0.006, top, z),
                               (mx + 0.006, 2.4, z), (mx - 0.006, 2.4, z)], (24, 24, 26), lw=0.8))
    # north wall (behind the Speaker) with the press gallery above; south wall (the Bar end) with the doors
    for zw, n, label in ((zn, (0, 0, -1), 'north'), (zs, (0, 0, 1), 'south')):
        zi = zw + n[2] * 0.01
        lower = (_raised_panels('z', zi, -X + 0.1, X - 0.1, 0.25, gy - 0.42, 0.82, 3) if label == 'north' else
                 _both(_raised_panels('z', zi, -X + 0.1, -DOOR_X, 0.25, gy - 0.75, 0.82, 2),
                       _raised_panels('z', zi, DOOR_X, X - 0.1, 0.25, gy - 0.75, 0.82, 2),
                       _shields('z', zi, -X + 0.1, X - 0.1, gy - 0.68, gy - 0.12)))
        parts.append(quad([(-X, 0, zw), (X, 0, zw), (X, gy, zw), (-X, gy, zw)], PANEL, n, lw=2.0, extra=lower))
        parts.append(quad([(-X, gy, zw), (X, gy, zw), (X, top, zw), (-X, top, zw)], PANEL_D, n, lw=2.0,
                          extra=_both(_raised_panels('z', zi, -X + 0.1, X - 0.1, gy + 1.15, gy + 2.75, 0.8, 2),
                                      _stone_band('z', zi, -X, X, gy + 2.9, top - 0.25))))
        gz = zw + n[2] * S['gal_d']
        parts.append(box(-X, X, gy, gy + 0.25, min(gz, zw), max(gz, zw), {'all': OAK_D, 'bottom': SHADOW}))
        parts += gallery_front('z', gz, -X, X, n)
    parts += door_end_parts()
    parts += ceiling_parts(top)
    return parts


_PARTS = [None]


def parts():
    if _PARTS[0] is None:
        _PARTS[0] = (shell_parts() + bench_rows() + bench_end_posts() + bench_papers() + table_parts() +
                     speaker_parts() + gallery_dressing())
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
CAMS = {   # solved 18 Dec (chat 3) by solve_room() + solve_all(): 1, 2, 8, 9 from picked points; the rest from where the camera stands and the
            # subject's place and size on the still); notes/commons/lineup/
    1: (-1.932, 2.646, 11.2, 182.024, -6.268, 4785.039),
    2: (-0.029, 3.819, -7.4, 0.992, -40.951, 532.608),
    3: (5.2, 3.17, 1.0, -93.11, -14.207, 9993.523),
    4: (-5.2, 3.776, 1.0, 92.304, -19.061, 9492.827),
    5: (0.0, 1.916, -7.3, -0.099, -2.382, 17368.568),
    6: (3.0, 1.6, -0.5, -73.116, -0.218, 1671.5),
    7: (-5.2, 3.192, 3.778, 113.839, -13.069, 4512.19),
    8: (3.685, 2.898, -4.66, -24.982, -11.914, 1574.357),
    9: (0.907, 3.76, -9.0, -14.629, -13.361, 7211.097),
    10: (-1.2, 1.3, -2.5, -6.593, 1.117, 4100.6),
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
        'mace head': (-0.55, H + 0.16, 0.16),
        'box W top SW': (-(W / 2 - 0.34) - S['box_w'] / 2, H + S['box_h'], S['box_z'] - S['box_l'] / 2),
        'box W top SE': (-(W / 2 - 0.34) + S['box_w'] / 2, H + S['box_h'], S['box_z'] - S['box_l'] / 2),
        'box W top NW': (-(W / 2 - 0.34) - S['box_w'] / 2, H + S['box_h'], S['box_z'] + S['box_l'] / 2),
        'box W top NE': (-(W / 2 - 0.34) + S['box_w'] / 2, H + S['box_h'], S['box_z'] + S['box_l'] / 2),
        'box E top': ((W / 2 - 0.34), H + S['box_h'], S['box_z']),
        'box W top': (-(W / 2 - 0.34), H + S['box_h'], S['box_z']),
        'bar crowd feet': (-0.3, 0.0, S['bar_z'] + 0.3), 'bar crowd head': (-0.3, 1.75, S['bar_z'] + 0.3),
        # the close cameras (build chat 13): the speaker standing at each box, the Speaker in his chair, the chair arms
        'pm head': (-W / 2 - 0.32, 1.62, 0.705), 'lo head': (W / 2 + 0.32, 1.60, 0.705),
        'speaker head': (0.0, 1.55, S['chair_z'] + 0.35),
        'chair arm W outer': (-0.61, 0.90, S['chair_z'] + 0.30), 'chair arm E outer': (0.61, 0.90, S['chair_z'] + 0.30),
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
        # the Speaker's chair arms' outer upright edges (camera 5, build chat 13)
        'chair arm W edge': ((-0.61, 0.3, S['chair_z'] + 0.3), (-0.61, 1.1, S['chair_z'] + 0.3)),
        'chair arm E edge': ((0.61, 0.3, S['chair_z'] + 0.3), (0.61, 1.1, S['chair_z'] + 0.3)),
        # the standing crowd behind the Bar (camera 1): feet on the floor, heads about 1.72 m up
        'bar crowd feet': ((-3, 0.0, S['bar_z'] - 0.4), (3, 0.0, S['bar_z'] - 0.4)),
        'bar crowd heads': ((-3, 1.72, S['bar_z'] - 0.4), (3, 1.72, S['bar_z'] - 0.4)),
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
    size = LANDMARKS.get(n, {}).get('size')
    if fixed and size:        # build chat 13: a close camera's height is not known (camera 3 stands near 3 m, not on the
        #                       gallery): solve its height, aim and lens from the room's lines behind the speaker, the
        #                       speaker's head and its size on the still
        head = LANDMARKS[n]['size_of']

        free_z = LANDMARKS[n].get('free_z')     # camera 7: where along the room it stands is not known either

        def v_of(w):
            return (fixed[0], w[0], w[4] if free_z else fixed[2], w[1], w[2], w[3])

        def res4(w):
            v = v_of(w)
            pos, at, f = cam_from(v)
            c = TVCam(pos, at, f)
            hp = _P()[head]
            top, bot = c.P((hp[0], hp[1] + HEAD / 2, hp[2])), c.P((hp[0], hp[1] - HEAD / 2, hp[2]))
            return _residuals(n, v) + [(math.dist(top, bot) - size) * 0.5]
        w0, lo, hi, xs = [fixed[1], v0[3], v0[4], v0[5]], [1.0, -400, -70, 400], [5.5, 400, 30, 30000], [0.5, 10, 10, 300]
        if free_z:
            w0, lo, hi, xs = w0 + [fixed[2]], lo + [-7.0], hi + [9.0], xs + [1.0]
        r = least_squares(res4, w0, x_scale=xs, loss='soft_l1', f_scale=8, bounds=(lo, hi))
        return (tuple(float(round(x, 3)) for x in v_of(r.x)), float(np.sqrt(np.mean(np.square(r.fun)))))
    if fixed:                 # the camera's place is known (where Parliament's camera stands): solve aim and lens
        def res3(w):
            return _residuals(n, (fixed[0], fixed[1], fixed[2], w[0], w[1], w[2]))
        r = least_squares(res3, [v0[3], v0[4], v0[5]], x_scale=[10, 10, 300], loss='soft_l1', f_scale=8,
                          bounds=([-400, -70, 400], [400, 30, 30000]))
        return ((fixed[0], fixed[1], fixed[2]) + tuple(float(round(x, 3)) for x in r.x),
                float(np.sqrt(np.mean(np.square(r.fun)))))
    lo, hi = list(CAM_LO), list(CAM_HI)
    lo[2], hi[2] = CAM_Z.get(n, (lo[2], hi[2]))
    v0 = np.clip(v0, np.array(lo) + 1e-6, np.array(hi) - 1e-6)
    r = least_squares(lambda v: _residuals(n, v), v0, x_scale=[1, 1, 1, 10, 10, 300], bounds=(lo, hi),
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
        if solve_them and n in LANDMARKS and str(n) not in LANDMARKS.get('close', {}):   # as solve_all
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


ROOM_KEYS = ('table_w', 'table_l', 'clerk_l', 'box_w', 'box_l', 'box_z', 'clerk_h')   # the chair stays at 7.4 (alone it
# runs to its bound: the chair's and canopy's heights are not known)
RANGE = dict(table_w=(1.8, 3.2), table_l=(4.0, 8.0), clerk_l=(0.8, 2.5), chair_z=(6.0, 11.0), box_w=(0.3, 0.9),
             box_l=(0.3, 1.2), box_z=(0.5, 2.5), clerk_h=(0.2, 1.4))
CAM_Z = {2: (-9.0, -7.4)}   # camera 2 stands over the doors (the Bar-end gallery), not in front of it
CAM_LO = [-7.5, 0.4, -12.0, -400.0, -70.0, 400.0]
CAM_HI = [7.5, 10.0, 12.5, 400.0, 30.0, 8000.0]
CAM_LO[2] = -9.0     # no camera stands behind the Bar-end wall
CAM_HI[2] = 11.2     # nor behind the wall at the Speaker's end


def solve_room(cams=(1, 2, 8, 9)):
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
    lo = [RANGE[k][0] for k in ROOM_KEYS] + [x for n in cams for x in CAM_LO[:2] + [CAM_Z.get(n, CAM_LO[2:3])[0]] + CAM_LO[3:]]
    hi = [RANGE[k][1] for k in ROOM_KEYS] + [x for n in cams for x in CAM_HI[:2] + [CAM_Z.get(n, (0, CAM_HI[2]))[1]] + CAM_HI[3:]]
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


HAND_CAMS = {}   # camera 1 lined up 18 Dec (chat 3): its old points named the wrong box and missed the rail


def solve_all():
    _load_landmarks()
    for n in range(1, 13):
        if n in HAND_CAMS:
            CAMS[n] = HAND_CAMS[n]
        elif str(n) in LANDMARKS.get('close', {}) and n not in LANDMARKS:   # picked room points win (build chat 13)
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


PIECES = {   # each new piece drawn alone (rule 89): its parts, camera place, aim point, lens (film frame)
    'table': (lambda: table_parts(), (3.2, 2.2, -2.2), (0.0, 0.6, 1.6), 1500),
    'bench end posts': (lambda: bench_rows() + bench_end_posts() + bench_papers(),
                        (-0.8, 1.9, -3.9), (-3.4, 1.3, -2.6), 1400),
    'mace': (lambda: mace_parts(), (0.0, 1.5, -1.5), (-0.05, 0.96, 0.16), 1000),
    'canopy': (lambda: speaker_parts(), (0.0, 2.4, 2.6), (0.0, 2.6, 7.4), 1500),
    'gallery front': (lambda: shell_parts() + gallery_dressing(), (2.0, 3.0, 1.0), (-5.2, 4.6, 5.0), 1300),
}


def piece_sheet(out, names=None):
    """Each new piece alone through a near camera, at phone size (the film frame scaled to 270 wide) and full size."""
    import house_look
    B.SS = 1
    names = names or list(PIECES)
    tiles = []
    for nm in names:
        fn, pos, at, f = PIECES[nm]
        img = B.canvas((255, 255, 255))
        draw_parts(img, Cam(pos, at, f), fn(), per_pixel=True)
        fr = house_look.for_sam(img.convert('RGB'))
        fr.save(os.path.join(os.path.dirname(out), 'piece-' + nm.replace(' ', '-') + '.png'))
        tiles.append(fr.resize((540, 960)))
    sh = Image.new('RGB', (550 * len(tiles), 960), 'white')
    for i, t in enumerate(tiles):
        sh.paste(t, (i * 550, 0))
    sh.save(out, quality=88)
    print('saved', out)


if __name__ == '__main__':
    if sys.argv[1:2] == ['lineup']:
        lineup(sys.argv[2])
    elif sys.argv[1:2] == ['pieces']:
        piece_sheet(sys.argv[2])
    elif sys.argv[1:2] == ['samsheet']:
        sam_sheet(sys.argv[2])
    elif sys.argv[1:2] == ['sheet']:
        _load_landmarks()
        sheet(sys.argv[2])
