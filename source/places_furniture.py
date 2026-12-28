#!/usr/bin/env python3
"""MAP  The places kit's ordinary rooms and furniture (places and props job, 24 Dec; Sam's most repeated note on places is the blank room: the
yard, the street that "ends in blank void", the empty floor, the wall with nothing outside its window). Every piece is written ONCE in the plan's
metres, at its real size unless the film says another, and drawn true from any camera, so two views of a room cannot disagree.

A ROOM IN ONE LINE (under `## plan` in story/NAME-places.txt):   ready: office            (also: grand office, living room, meeting room, waiting room)
  brings the whole furnished room of story/ready-places.txt; `without: the plant; the bin` leaves things out; the film's own `colours:` win.
OR PIECE BY PIECE:
  dressed room: x -2.6 to 2.6, z 0 to 2.7, depth 0 to 5.2, style office      the room itself: walls, skirting, a patterned floor, a ceiling with its lights
      style office | home | grand | institution;  floor kind boards | carpet tiles | lino | carpet | parquet;  ceiling kind tiles | plain;  dado, coving: metres (0: none)
  desk: at 0.6 0, depth 3.3, faces us, things monitor keyboard papers mug    `at X Z`: the middle of its foot; depth: how far; faces us | away | left | right (and `turn 15`)
      style office | wood;  things: monitor keyboard papers mug phone pens tray lamp photo folders glass
  On the floor .... desk, table (round 1), office chair, side chair, armchair, sofa, bookshelf (holds books | files), filing cabinet, floor lamp, pot plant, waste bin, rug
  On a wall ....... wall window (outside garden | street | town | night; dressing blind | curtains | none), wall door (style panel | office),
                    wall picture (shows landscape | portrait | poster | certificate | photo), wall clock, wall board (shows notices | white), radiator.
                    `depth` (or `at X`, on a side wall) is the wall itself; a piece on the back wall faces us, on the left wall faces right, on the right wall faces left
  Sunlight ........ sunlight: the light a window throws on the floor (the window's own `at X`, depth, faces and wide; sill: its height; tall: the glass)
  Overhead ........ pendant lamp;   on a table: table lamp
  Any size: `wide`, `deep`, `high` in metres.  Colours: `colour`, `second`.

How: Fr = a piece's own frame (u along its front as you face it, v into it, z up) at any angle; box / cushion / drum are its shapes, each one flat colour a face and one even
line; `parts` lays a piece's shapes far to near. The real size (kind's `size`) gives places.Piece its box on the plan, which is what orders pieces and people.
Map: frame and shapes 45 | the room 190 | desk and its things 300 | tables and seats 420 | shelves, cabinet, bin 520 | lamps, plant, rug 590 | wall pieces 670
"""
import math
import random

import numpy as np

from body import INK
from places_parts import kind
from setparts import dk, mix

LW = 1.6                         # `an outline`, and DT `a line inside a shape`: which line is meant. How thick each is drawn: houseline.py, the one place (these are the widths only in the films of rustic.KEPT)
DT = 1.1
WHITE = (255, 255, 255)
CUT = .004                       # m: how far a hand-cut corner strays
COL = {'colour': 'c', 'second': 'c'}
PLACE = {'faces': 's', 'turn': 'n', 'wide': 'n', 'deep': 'n', 'high': 'n'}


def lt(c, u=.12):
    return mix(c, WHITE, u)


# ================================================================================================ frame and shapes
class Fr:
    """A piece's own frame on the plan: u along its front (left to right as you face it), v into it, z up; (0, 0, 0) the middle of its foot."""

    def __init__(self, a, p):
        pc = self.pc = a['piece']
        self.p, self.a = p, a
        self.w, self.d, self.h = pc.real
        self.x, self.y, self.z = pc.mid
        s, c = math.sin(pc.ang), math.cos(pc.ang)
        self.fw, self.rt = (s, c), (c, -s)
        self.rnd = random.Random(int(a.get('seed', 0)) * 7 + 3)
        cx, cd, cz = pc.cam_at
        dx, dd = cx - self.x, cd - self.y
        self.lens = (dx * c - dd * s, dx * s + dd * c, cz - self.z)                # the lens in this frame: u, v, z

    def W(self, u, v, z):
        return (self.x + u * self.rt[0] + v * self.fw[0], self.z + z, self.y + u * self.rt[1] + v * self.fw[1])

    def two(self, pts):
        return self.pc.poly3([self.W(*q) for q in pts])

    def near(self, u, v, z):
        x, _, d = self.W(u, v, z)
        return self.pc.cam_d(x, d)

    def poly(self, pts, fill, line=INK, lw=LW):
        q = self.two(pts)
        if q:
            self.p.poly(q, fill, line, lw)

    def line(self, pts, colour=INK, lw=DT):
        W3 = [self.W(*q) for q in pts]
        out = []
        for x, z, d in W3:
            if self.pc.cam_d(x, d) < .08:
                return
            out.append(self.pc.P(x, z, d))
        self.p.line(out, colour, lw)

    def hull(self, pts, fill, line=INK, lw=LW):
        """The outside line round a cloud of points: a soft or round thing from anywhere."""
        q = self.two_pts(pts)
        if len(q) < 3:
            return
        import sets
        self.p.poly(sets._hull(q), fill, line, lw)

    def two_pts(self, pts):
        out = []
        for u, v, z in pts:
            x, z_, d = self.W(u, v, z)
            if self.pc.cam_d(x, d) > .08:
                out.append(self.pc.P(x, z_, d))
        return out

    FACES = {'bottom': (2, -1), 'back': (1, 1), 'left': (0, -1), 'right': (0, 1), 'front': (1, -1), 'top': (2, 1)}

    def seen(self, b, f):
        """Whether the lens sees face f of box b (u0, u1, v0, v1, z0, z1)."""
        k, s = self.FACES[f]
        return (self.lens[k] - b[2 * k + (s > 0)]) * s > 1e-4

    def box(self, b, col, lw=LW, faces=None, cut=CUT, line=INK):
        """A box: the faces the lens sees, each one flat colour, its corners cut by hand (shared by the faces, so they still meet)."""
        r = random.Random(round(sum((i + 1) * q for i, q in enumerate(b)) * 1000))
        cut = min(cut, .2 * min(b[1] - b[0], b[3] - b[2], b[5] - b[4]))
        C = {(i, j, k): (b[i] + r.uniform(-cut, cut), b[2 + j] + r.uniform(-cut, cut), b[4 + k] + (r.uniform(-cut, cut) if k else 0)) for i in (0, 1) for j in (0, 1) for k in (0, 1)}
        ring = {'front': [(0, 0, 0), (1, 0, 0), (1, 0, 1), (0, 0, 1)], 'back': [(1, 1, 0), (0, 1, 0), (0, 1, 1), (1, 1, 1)], 'left': [(0, 1, 0), (0, 0, 0), (0, 0, 1), (0, 1, 1)],
                'right': [(1, 0, 0), (1, 1, 0), (1, 1, 1), (1, 0, 1)], 'top': [(0, 0, 1), (1, 0, 1), (1, 1, 1), (0, 1, 1)], 'bottom': [(0, 1, 0), (1, 1, 0), (1, 0, 0), (0, 0, 0)]}
        shade = {'front': col, 'back': dk(col, .94), 'left': dk(col, .84), 'right': dk(col, .84), 'top': lt(col), 'bottom': dk(col, .7)}
        for f in ('bottom', 'back', 'left', 'right', 'front', 'top'):
            if (faces is None or f in faces) and self.seen(b, f):
                self.poly([C[q] for q in ring[f]], shade[f], line, lw)

    def on(self, b, f):
        """A face of a box as a sheet to draw on: at(s, t) with s along it and t up it, in metres from its corner (left, bottom, as you face it)."""
        u0, u1, v0, v1, z0, z1 = b
        return {'front': lambda s, t: (u0 + s, v0, z0 + t), 'back': lambda s, t: (u1 - s, v1, z0 + t), 'left': lambda s, t: (u0, v1 - s, z0 + t),
                'right': lambda s, t: (u1, v0 + s, z0 + t), 'top': lambda s, t: (u0 + s, v0 + t, z1)}[f]

    def rect(self, at, s0, s1, t0, t1, fill, lw=DT, line=INK):
        self.poly([at(s0, t0), at(s1, t0), at(s1, t1), at(s0, t1)], fill, line, lw)

    def oval(self, at, s, t, rs, rt=None, fill=None, lw=DT, line=INK, n=24):
        rt = rs if rt is None else rt
        self.poly([at(s + rs * math.cos(2 * math.pi * i / n), t + rt * math.sin(2 * math.pi * i / n)) for i in range(n)], fill, line, lw)

    def cushion(self, b, col, r=.05, seam=True, top=True, lw=LW):
        """A soft box: one silhouette with rounded corners, its lighter top, and the seam round the face we see."""
        u0, u1, v0, v1, z0, z1 = b
        r = min(r, .49 * min(u1 - u0, v1 - v0, z1 - z0))
        pts = []
        for cu in (u0 + r, u1 - r):
            for cv in (v0 + r, v1 - r):
                for cz in (z0 + r, z1 - r):
                    for i in range(8):
                        for j in (-60, -25, 0, 25, 60):
                            e, g = math.pi * i / 4, math.radians(j)
                            pts.append((cu + r * math.cos(g) * math.cos(e), cv + r * math.cos(g) * math.sin(e), cz + r * math.sin(g)))
                    pts += [(cu, cv, cz + r), (cu, cv, cz - r)]
        self.hull(pts, col, INK, lw)

        def ring(at, W_, H_, q):
            out = []
            for cs, ct, a0 in ((W_ - q, H_ - q, 0), (q, H_ - q, 90), (q, q, 180), (W_ - q, q, 270)):
                out += [at(cs + q * math.cos(math.radians(a0 + k)), ct + q * math.sin(math.radians(a0 + k))) for k in (0, 30, 60, 90)]
            return out
        i = .55 * r
        if top and self.seen(b, 'top'):
            self.poly(ring(self.on((u0 + i, u1 - i, v0 + i, v1 - i, z0, z1), 'top'), u1 - u0 - 2 * i, v1 - v0 - 2 * i, r), lt(col, .1), None)
        if seam:
            for f in ('front', 'back'):
                if self.seen(b, f):
                    L = (u1 - u0 if f in ('front', 'back') else v1 - v0) - 2 * i
                    self.poly(ring(self.on((u0 + i * (f in ('front', 'back')), u1 - i * (f in ('front', 'back')), v0 + i * (f in ('left', 'right')), v1 - i * (f in ('left', 'right')), z0 + i, z1 - i), f),
                                   L, z1 - z0 - 2 * i, r), None, dk(col, .62), DT)

    def drum(self, u, v, z0, z1, r0, r1, col, top=None, lw=LW, open_=None):
        """A round upright thing (a stem, a shade, a pot): its side one flat colour, its top as seen (open_: the inside's colour)."""
        def ring(r, z, n=28):
            return [(u + r * math.cos(2 * math.pi * i / n), v + r * math.sin(2 * math.pi * i / n), z) for i in range(n)]
        self.hull(ring(r0, z0) + ring(r1, z1), col, INK, lw)
        if self.lens[2] > z1 and r1 > .012:
            self.poly(ring(r1, z1), open_ or top or lt(col), INK, lw)
        elif open_ and self.lens[2] < z0:
            self.poly(ring(r0, z0), open_, INK, lw)

    def leg(self, a, b, r, col, lw=LW):
        """A straight bar from a to b (a chair's leg, a lamp's arm)."""
        q = self.two_pts([a, b])
        if len(q) < 2:
            return
        (x0, y0), (x1, y1) = q
        n = math.hypot(x1 - x0, y1 - y0) or 1.
        px = [r * self.pc.L.ppm(max(.1, self.near(*e))) / self.pc.k for e in (a, b)]
        nx, ny = -(y1 - y0) / n, (x1 - x0) / n
        self.p.poly([(x0 + nx * px[0], y0 + ny * px[0]), (x1 + nx * px[1], y1 + ny * px[1]), (x1 - nx * px[1], y1 - ny * px[1]), (x0 - nx * px[0], y0 - ny * px[0])], col, INK, lw)

    def parts(self, items):
        """items: [(box, draw)]: a piece's shapes, far ones first (the planes that part their boxes; places._behind)."""
        from places import _behind
        o = (self.lens[0], self.lens[2], self.lens[1])
        B = [(b[0], b[1], b[4], b[5], b[2], b[3]) for b, _ in items]
        n = len(B)
        after, need = [[] for _ in range(n)], [0] * n
        for i in range(n):
            for j in range(i + 1, n):
                s = _behind(B[i], B[j], o)
                i_, j_ = (i, j) if s >= 0 else (j, i)
                after[i_].append(j_)
                need[j_] += 1
        left = set(range(n))
        while left:
            ok = [i for i in left if not need[i]] or [min(left)]
            i = min(ok)
            left.discard(i)
            for j in after[i]:
                need[j] -= 1
            items[i][1]()

    def shadow(self, img, cam, grow=.03, dark=.16, round_=False):
        """The flat patch of shade a thing on the floor stands in (round_: under a round foot)."""
        if self.z > .02 or self.lens[2] < 0:
            return
        u, v = self.w / 2 + grow, self.d / 2 + grow
        if round_:
            return tint(img, cam, self.two([(.03 + u * math.cos(k), v * math.sin(k), 0) for k in np.linspace(0, 6.283, 32)]), (30, 26, 34), dark)
        tint(img, cam, self.two([(-u, -v, 0), (u + .05, -v, 0), (u + .05, v, 0), (-u, v, 0)]), (30, 26, 34), dark)


def tint(img, cam, q, colour, alpha):
    """A flat see-through patch (shade, sun) laid on what is there."""
    from PIL import Image, ImageDraw
    if not q:
        return
    pts = [cam.P(*c) for c in q]
    x0, y0 = max(0, int(min(c[0] for c in pts)) - 1), max(0, int(min(c[1] for c in pts)) - 1)
    x1, y1 = min(img.width, int(max(c[0] for c in pts)) + 2), min(img.height, int(max(c[1] for c in pts)) + 2)
    if x1 <= x0 or y1 <= y0:
        return
    m = Image.new('L', (x1 - x0, y1 - y0), 0)
    ImageDraw.Draw(m).polygon([(c[0] - x0, c[1] - y0) for c in pts], fill=int(255 * alpha))
    img.paste(Image.new(img.mode, m.size, tuple(colour) + ((255,) if img.mode == 'RGBA' else ())), (x0, y0), m)


def piece(name, size, params=None, defaults=None, wall=False, **k):
    """A plan kind with a real size (width, depth, height in metres) placed by `at X Z, depth D`."""
    return kind(name, params=dict(COL, **PLACE, **(params or {})), defaults=dict({'colour': None, 'second': None}, **(defaults or {})), plan=True, size=size, wall=wall, **k)


# ================================================================================================ the room
STYLES = {   # what a room of this sort is made of when the film does not say
    'office': dict(wall=(214, 219, 212), floor=(122, 126, 134), ceiling=(236, 235, 229), trim=(240, 239, 234), **{'floor kind': 'carpet tiles', 'ceiling kind': 'tiles', 'dado': 0., 'coving': 0., 'skirting': .1}),
    'home': dict(wall=(206, 196, 172), floor=(164, 122, 84), ceiling=(240, 236, 226), trim=(246, 243, 235), **{'floor kind': 'boards', 'ceiling kind': 'plain', 'dado': 0., 'coving': .09, 'skirting': .15}),
    'grand': dict(wall=(122, 140, 124), floor=(138, 98, 66), ceiling=(240, 235, 222), trim=(238, 230, 212), **{'floor kind': 'parquet', 'ceiling kind': 'plain', 'dado': .95, 'coving': .16, 'skirting': .18}),
    'institution': dict(wall=(222, 220, 206), floor=(150, 158, 152), ceiling=(232, 232, 224), trim=(108, 138, 134), **{'floor kind': 'lino', 'ceiling kind': 'tiles', 'dado': 1.1, 'coving': 0., 'skirting': .1}),
}


@kind('dressed room', params={'style': 's', 'wall': 'c', 'floor': 'c', 'ceiling': 'c', 'trim': 'c', 'floor kind': 's', 'ceiling kind': 's', 'dado': 'n', 'coving': 'n', 'skirting': 'n', 'lights': 'n', 'beyond': 'n'},
      defaults={'style': 'home', 'lights': 1, 'beyond': 6.}, plan=True, band=True)
def dressed_room(p, img, cam, a, t):
    """A finished room seen from inside (x: its side walls; z: floor to ceiling; depth: its front and back walls): each wall with its skirting, dado and coving, a floor with a
    pattern, a ceiling with its tiles and light panels. A wall the lens stands outside is taken away and the room runs on past it, so no edge of the picture is empty."""
    pc = a['piece']
    S = dict(STYLES[a['style']])
    S.update({k: a[k] for k in S if a.get(k) is not None})
    x0, x1, z0, z1, d0, d1 = pc.x0, pc.x1, pc.z0, pc.z1, pc.d0, pc.d1
    cx, cd, _ = pc.cam_at
    b = a['beyond']
    gone = {n for n, out in (('left', cx < x0), ('right', cx > x1), ('front', cd <= d0 + .02), ('back', cd >= d1 - .02)) if out}
    x0, x1 = x0 - b * ('left' in gone), x1 + b * ('right' in gone)
    d0, d1 = d0 - b * ('front' in gone), d1 + b * ('back' in gone)
    ppm = lambda x, d: pc.L.ppm(max(.1, pc.cam_d(x, d)))                                     # noqa: E731  dots to a metre there

    def lay(pts, fill, line=INK, lw=LW):
        q = pc.poly3(pts)
        if q:
            p.poly(q, fill, line, lw)

    def rule(A, B_, colour, lw=DT):
        """A straight line in the room, cut where it passes the lens."""
        (xa, za, da), (xb, zb, db) = A, B_
        ca, cb = pc.cam_d(xa, da), pc.cam_d(xb, db)
        if max(ca, cb) < .1:
            return
        if min(ca, cb) < .1:
            u = (.1 - ca) / (cb - ca)
            m = (xa + (xb - xa) * u, za + (zb - za) * u, da + (db - da) * u)
            A, B_ = (m, B_) if ca < .1 else (A, m)
        p.line([pc.P(*A), pc.P(*B_)], colour, lw)

    # the floor
    fl = S['floor']
    lay([(x0, z0, d0), (x1, z0, d0), (x1, z0, d1), (x0, z0, d1)], fl)
    rnd = random.Random(int(a.get('seed', 0)) + 11)
    how = S['floor kind']
    if how in ('carpet tiles', 'lino', 'parquet'):
        e = {'carpet tiles': .5, 'lino': .6, 'parquet': .45}[how]
        tones = {'carpet tiles': (1., .955, 1.035), 'lino': (1., .97), 'parquet': (1., .94, .97)}[how]
        nx, nd = int(math.ceil((x1 - x0) / e)), int(math.ceil((d1 - d0) / e))
        for j in range(nd - 1, -1, -1):
            for i in range(nx):
                u0, v0 = x0 + i * e, d1 - (j + 1) * e
                f = tones[(i + j) % 2] if how != 'carpet tiles' else rnd.choice(tones)
                if f != 1.:
                    lay([(u0, z0, max(v0, d0)), (min(u0 + e, x1), z0, max(v0, d0)), (min(u0 + e, x1), z0, v0 + e), (u0, z0, v0 + e)], tuple(min(255, int(q * f)) for q in fl), None)
                if how == 'parquet' and ppm(u0, v0 + e) > 170:                               # each square four strips, turned from its neighbour
                    for k in (1, 2, 3):
                        w = k * e / 4
                        if (i + j) % 2:
                            rule((u0 + w, z0, max(v0, d0)), (u0 + w, z0, v0 + e), dk(fl, .74), .9)
                        elif v0 + w > d0:
                            rule((u0, z0, v0 + w), (min(u0 + e, x1), z0, v0 + w), dk(fl, .74), .9)
        for i in range(1, nx):
            rule((x0 + i * e, z0, d0), (x0 + i * e, z0, d1), dk(fl, .88), .9)
        for j in range(1, nd):
            rule((x0, z0, d1 - j * e), (x1, z0, d1 - j * e), dk(fl, .88), .9)
    elif how == 'boards':
        e, n = .16, int((x1 - x0) / .16)
        for i in range(n + 1):
            u = x0 + i * e
            v = d1 - rnd.uniform(.3, 1.8)
            if rnd.random() < .34:
                lay([(u, z0, d0), (min(u + e, x1), z0, d0), (min(u + e, x1), z0, d1), (u, z0, d1)], dk(fl, rnd.choice((.95, .97, 1.04)) if fl[0] < 245 else .96), None)
            while v > d0:
                rule((u, z0, v), (min(u + e, x1), z0, v), dk(fl, .74), .9)
                v -= rnd.uniform(1.5, 2.4)
        for i in range(1, n + 1):
            rule((x0 + i * e, z0, d0), (x0 + i * e, z0, d1), dk(fl, .78), .9)

    # the ceiling
    ce = S['ceiling']
    if z1 > pc.cam_at[2]:
        lay([(x0, z1, d0), (x1, z1, d0), (x1, z1, d1), (x0, z1, d1)], ce)
        if S['ceiling kind'] == 'tiles':
            e = .6
            nx, nd = int((x1 - x0) / e), int((d1 - d0) / e)
            off = ((x1 - x0) - nx * e) / 2
            if a['lights']:                                                                  # light panels: every third tile across, every third back
                for j in range(1, nd, 3):
                    for i in range(nx % 3 // 2 + 1, nx, 3):
                        u, v = x0 + off + i * e, d1 - (j + 1) * e
                        lay([(u, z1, v), (u + e, z1, v), (u + e, z1, v + e), (u, z1, v + e)], (255, 253, 240), dk(ce, .72), 1.2)
                        rule((u + e / 2, z1, v), (u + e / 2, z1, v + e), dk(ce, .86), .9)
            for i in range(nx + 1):
                rule((x0 + off + i * e, z1, d0), (x0 + off + i * e, z1, d1), dk(ce, .88), .9)
            for j in range(nd + 1):
                rule((x0, z1, d1 - j * e), (x1, z1, d1 - j * e), dk(ce, .88), .9)

        elif a['style'] == 'grand':                                                          # moulded plaster: a border, a panel, a rose
            mx, md = (pc.x0 + pc.x1) / 2, (pc.d0 + pc.d1) / 2
            hx, hd = (pc.x1 - pc.x0) / 2, (pc.d1 - pc.d0) / 2
            for q, col in ((.42, dk(ce, .955)), (.5, ce), (.78, dk(ce, .97)), (.83, ce)):
                lay([(mx + i * (hx - q), z1, md + j * (hd - q)) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))], col, dk(ce, .74), DT)
            for q, col in ((.5, dk(ce, .955)), (.4, ce), (.2, dk(ce, .955))):
                lay([(mx + q * (1 + .06 * math.cos(12 * k)) * math.cos(k), z1, md + .55 + q * (1 + .06 * math.cos(12 * k)) * math.sin(k)) for k in np.linspace(0, 6.283, 72)], col, dk(ce, .74), DT)
        elif S['ceiling kind'] == 'plain':
            mx, md = (pc.x0 + pc.x1) / 2, (pc.d0 + pc.d1) / 2 + .5
            for q, col in ((.3, dk(ce, .965)), (.22, ce)):
                lay([(mx + q * math.cos(k), z1, md + q * math.sin(k)) for k in np.linspace(0, 6.283, 40)], col, dk(ce, .78), DT)

    # the walls: each with its trim, far ones first
    W = {'back': ((x0, d1), (x1, d1), (0, -1)), 'front': ((x1, d0), (x0, d0), (0, 1)), 'left': ((x0, d0), (x0, d1), (1, 0)), 'right': ((x1, d1), (x1, d0), (-1, 0))}
    for name in ('front', 'left', 'right', 'back'):
        (ax, ad), (bx, bd), (nx_, nd_) = W[name]
        if name in gone or not pc.sees(ax, z0, ad, nx_, 0, nd_):
            continue
        wall, tr = S['wall'], S['trim']
        band = lambda lo, hi, col, lw=LW, line=INK: lay([(ax, lo, ad), (bx, lo, bd), (bx, hi, bd), (ax, hi, ad)], col, line, lw)       # noqa: E731
        band(z0, z1, wall)
        L = math.hypot(bx - ax, bd - ad)
        along = lambda s: (ax + (bx - ax) * s / L, ad + (bd - ad) * s / L)                   # noqa: E731
        if S['dado'] > 0:
            h = S['dado']
            if a['style'] == 'institution':                                                 # two paints and a rail
                band(z0, z0 + h, mix(tr, wall, .45))
                band(z0 + h - .03, z0 + h + .03, tr, DT)
            else:                                                                            # panelling
                band(z0, z0 + h, tr)
                n = max(1, int(round(L / .75)))
                for i in range(n):
                    (px, pd), (qx, qd) = along((i + .12) * L / n), along((i + .88) * L / n)
                    lay([(px, z0 + S['skirting'] + .1, pd), (qx, z0 + S['skirting'] + .1, qd), (qx, z0 + h - .14, qd), (px, z0 + h - .14, pd)], None, dk(tr, .72), DT)
                band(z0 + h - .02, z0 + h + .04, lt(tr, .3), DT)
        if S['skirting']:
            band(z0, z0 + S['skirting'], dk(tr, .97) if a['style'] != 'office' else dk(wall, .62), DT)
        if S['coving']:
            band(z1 - S['coving'], z1, tr, DT)
            band(z1 - S['coving'] * .55, z1 - S['coving'] * .5, dk(tr, .86), .8, dk(tr, .8))
        if name in ('back', 'left', 'right') and L > 1.6:                                    # a socket or two, where nobody looks but everybody would miss
            for s in (rnd.uniform(.3, .6), L - rnd.uniform(.3, .7)):
                (px, pd), (qx, qd) = along(s - .07), along(s + .07)
                lay([(px, z0 + .3, pd), (qx, z0 + .3, qd), (qx, z0 + .386, qd), (px, z0 + .386, pd)], (244, 243, 238), INK, .9)


# ================================================================================================ a desk and its things
def _thing(F, what, u, v, z, r):
    """One thing on a top: (box, draw). u, v: its middle; the sitter is on the +v side."""
    if what == 'monitor':
        w, h = .54, .32

        def go():
            F.box((u - .12, u + .12, v - .08, v + .08, z, z + .015), (56, 58, 64), DT)
            b = (u - w / 2, u + w / 2, v - .025, v + .015, z + .12, z + .12 + h)
            neck = lambda: F.box((u - .03, u + .03, v - .045, v - .02, z + .015, z + .26), (74, 76, 82), DT)          # noqa: E731
            if F.lens[1] > v:
                neck()
            F.box(b, (44, 46, 52))
            if F.seen(b, 'back'):                                                            # the sitter's side: a lit page
                at = F.on(b, 'back')
                F.rect(at, .015, w - .015, .025, h - .015, (232, 238, 244))
                F.rect(at, .015, w - .015, h - .05, h - .015, (70, 112, 168))
                for i in range(6):
                    F.rect(at, .04, .04 + r.uniform(.18, .44), h - .09 - i * .032, h - .08 - i * .032, (168, 180, 192), line=None)
            if F.seen(b, 'front'):                                                           # the back we see: a vent and the maker's dot
                at = F.on(b, 'front')
                for i in range(5):
                    F.line([at(w / 2 - .07, .06 + i * .014), at(w / 2 + .07, .06 + i * .014)], (92, 96, 104), .9)
                F.oval(at, w / 2, h * .68, .016, fill=(150, 154, 162))
                neck()
        return (u - w / 2, u + w / 2, v - .08, v + .08, z, z + .44), go
    if what == 'keyboard':
        def go():
            b = (u - .22, u + .22, v - .065, v + .065, z, z + .02)
            F.box(b, (62, 64, 70), DT)
            at = F.on(b, 'top')
            for i in range(1, 4):
                F.line([at(.015, i * .032), at(.425, i * .032)], (108, 112, 120), .8)
            F.box((u - .34, u - .28, v - .05, v + .05, z, z + .025), (62, 64, 70), DT)
        return (u - .34, u + .22, v - .065, v + .065, z, z + .025), go
    if what == 'papers':
        def go():
            for i in range(4):
                g = math.radians(r.uniform(-9, 9))
                c, s = math.cos(g), math.sin(g)
                q = [(u + x * c - y * s, v + x * s + y * c, z + .002 + i * .004) for x, y in ((-.105, -.148), (.105, -.148), (.105, .148), (-.105, .148))]
                F.poly(q, (250, 249, 243), INK, DT)
            for i in range(5):
                F.line([(u - .075, v - .1 + i * .042, z + .016), (u + r.uniform(.02, .075), v - .1 + i * .042, z + .016)], (150, 152, 158), .9)
        return (u - .13, u + .13, v - .17, v + .17, z, z + .02), go
    if what == 'mug':
        c = r.choice(((196, 70, 58), (62, 104, 150), (238, 236, 228), (226, 172, 62)))

        def go():
            s = 1 if F.lens[0] < u else -1
            at = lambda i: (u + s * (.036 + .032 * math.sin(math.pi * i / 8)), v, z + .02 + .058 * i / 8)              # noqa: E731
            F.line([at(i) for i in range(9)], INK, 4.2)
            F.line([at(i) for i in range(9)], c, 2.)
            F.drum(u, v, z, z + .095, .04, .042, c, open_=(84, 54, 38))
        return (u - .07, u + .07, v - .045, v + .045, z, z + .095), go
    if what == 'pens':
        def go():
            for i in range(5):
                g = r.uniform(-.03, .03)
                F.line([(u + g * .5, v, z + .06), (u + g * 1.6, v, z + r.uniform(.15, .19))], INK, 3.4)
                F.line([(u + g * .5, v, z + .06), (u + g * 1.6, v, z + .15)], r.choice(((52, 92, 160), (190, 54, 48), (240, 186, 60), (70, 130, 88))), 1.8)
            F.drum(u, v, z, z + .1, .038, .04, (70, 74, 82))
        return (u - .06, u + .06, v - .045, v + .045, z, z + .19), go
    if what == 'phone':
        def go():
            b = (u - .09, u + .09, v - .1, v + .1, z, z + .05)
            F.box(b, (66, 68, 74), DT)
            F.cushion((u - .085, u - .035, v - .11, v + .11, z + .05, z + .085), (50, 52, 58), .02, seam=False)
            at = F.on(b, 'top')
            for i in range(3):
                for j in range(4):
                    F.rect(at, .075 + i * .03, .095 + i * .03, .025 + j * .035, .047 + j * .035, (206, 208, 206), .7)
        return (u - .09, u + .09, v - .11, v + .11, z, z + .085), go
    if what == 'tray':
        def go():
            for i in range(2):
                q = z + i * .085
                F.box((u - .13, u + .13, v - .16, v + .16, q, q + .012), (84, 88, 96), DT)
                F.box((u - .11, u + .11, v - .15, v + .14, q + .012, q + .012 + r.uniform(.02, .045)), (250, 248, 240), DT)
                for su in (-.125, .125):
                    F.leg((u + su, v - .15, q), (u + su, v - .15, q + .085), .005, (84, 88, 96), DT)
        return (u - .13, u + .13, v - .16, v + .16, z, z + .17), go
    if what == 'lamp':
        def go():
            F.drum(u, v, z, z + .02, .08, .075, (58, 92, 78))
            F.leg((u, v, z + .02), (u - .05, v, z + .26), .008, (190, 156, 84), DT)
            F.leg((u - .05, v, z + .26), (u + .1, v, z + .4), .008, (190, 156, 84), DT)
            F.drum(u + .13, v, z + .32, z + .43, .085, .035, (58, 92, 78), open_=(255, 246, 206))
        return (u - .09, u + .22, v - .09, v + .09, z, z + .43), go
    if what == 'photo':
        def go():
            b = (u - .075, u + .075, v - .012, v + .012, z, z + .2)
            F.box(b, (120, 82, 50), DT)
            if F.seen(b, 'back'):
                F.rect(F.on(b, 'back'), .015, .135, .018, .182, (186, 208, 214))
        return (u - .075, u + .075, v - .012, v + .012, z, z + .2), go
    if what == 'folders':
        def go():
            for i in range(4):
                g = r.uniform(-.02, .02)
                F.box((u - .12 + g, u + .12 + g, v - .16, v + .16, z + i * .022, z + i * .022 + .02), ((196, 82, 66), (232, 188, 92), (92, 136, 168), (148, 164, 104))[(i + r.randint(0, 3)) % 4], DT)
        return (u - .14, u + .14, v - .16, v + .16, z, z + .09), go
    if what == 'glass':
        def go():
            F.drum(u, v, z, z + .11, .03, .035, (206, 228, 236), open_=(228, 242, 246))
        return (u - .035, u + .035, v - .035, v + .035, z, z + .11), go
    raise ValueError(f'nothing called "{what}" goes on a desk (monitor keyboard papers mug phone pens tray lamp photo folders glass)')


SPOT = {'monitor': (-.3, .0), 'keyboard': (-.28, .22), 'papers': (.12, .12), 'mug': (.33, .2), 'pens': (.36, -.08), 'phone': (.5, .16), 'tray': (.5, -.08), 'lamp': (-.58, -.1), 'photo': (.2, -.14),
        'folders': (-.56, .1), 'glass': (.28, -.02)}      # where each stands on a 1.4 x .75 m desk (its middle; the sitter's side is +)


def _things(F, words, top, w, d):
    r = random.Random(int(F.a.get('seed', 0)) * 13 + 5)
    out = []
    for k in (words or '').split():
        u, v = SPOT[k] if k in SPOT else (0, 0)
        out.append(_thing(F, k, u * w / 1.4, v * d / .75, top, r))
    return out


@piece('desk', (1.4, .75, .74), {'style': 's', 'things': 's', 'colour': 'c'}, {'style': 'office', 'things': ''})
def desk(p, img, cam, a, t):
    """A desk (its front: the side a visitor stands at). office: a light top on metal legs, a panel, a drawer unit; wood: two drawer stacks and a leather top."""
    F = Fr(a, p)
    F.shadow(img, cam)
    w, d, h = F.w / 2, F.d / 2, F.h
    wood = a['style'] == 'wood'
    c = a['colour'] or ((132, 82, 50) if wood else (206, 184, 150))
    s = a['second'] or ((52, 88, 70) if wood else (120, 124, 132))
    items = []
    if wood:
        for q in (-1, 1):
            b = (min(q * (w - .03), q * (w - .43)), max(q * (w - .03), q * (w - .43)), -d + .04, d - .04, 0, h - .05)

            def stack(b=b):
                F.box(b, c)
                for f in ('back', 'front', 'left', 'right'):
                    if F.seen(b, f):
                        at, L = F.on(b, f), (b[1] - b[0] if f in ('front', 'back') else b[3] - b[2])
                        if f == 'back':
                            for i in range(3):
                                z = .07 + i * .2
                                F.rect(at, .03, L - .03, z, z + .18, lt(c, .06))
                                F.oval(at, L / 2, z + .09, .018, fill=(214, 178, 92))
                        else:
                            F.rect(at, .05, L - .05, .1, h - .13, lt(c, .06))
                            F.rect(at, .08, L - .08, .13, h - .16, None, line=dk(c, .7))
            items.append((b, stack))
        m = (-w + .43, w - .43, -d + .1, -d + .13, .12, h - .05)

        def middle():
            F.box(m, dk(c, .86))
            if F.seen(m, 'front'):
                F.rect(F.on(m, 'front'), .05, m[1] - m[0] - .05, .06, h - .24, dk(c, .92))
        items.append((m, middle))
        top = (-w, w, -d, d, h - .05, h)

        def lid():
            F.box(top, c)
            if F.seen(top, 'top'):
                F.rect(F.on(top, 'top'), .09, 2 * w - .09, .08, 2 * d - .08, s)
                F.rect(F.on(top, 'top'), .105, 2 * w - .105, .095, 2 * d - .095, None, line=(206, 172, 92))
        items.append((top, lid))
    else:
        for q in (-1, 1):
            b = (q * (w - .06) - .025, q * (w - .06) + .025, -d + .05, d - .05, 0, h - .03)

            def legs(b=b, q=q):
                F.box((b[0], b[1], b[2], b[3], 0, .04), s, DT)
                F.box((b[0], b[1], -.06, .06, .04, h - .03), s, DT)
            items.append((b, legs))
        m = (-w + .12, w - .12, -d + .1, -d + .12, .26, h - .03)

        def panel():
            F.box(m, dk(c, .9), LW)
        items.append((m, panel))
        k = (w - .5, w - .1, -.18, d - .06, .02, h - .1)

        def drawers():
            F.box(k, lt(s, .55))
            if F.seen(k, 'back'):
                at = F.on(k, 'back')
                for i, z in enumerate((.02, .3, .44)):
                    F.rect(at, .015, .385, z, z + (.27 if i == 0 else .13), None)
                    F.rect(at, .14, .26, z + (.21 if i == 0 else .08), z + (.23 if i == 0 else .1), dk(s, .8))
        items.append((k, drawers))
        top = (-w, w, -d, d, h - .03, h)
        items.append((top, lambda: F.box(top, c)))
    F.parts(items)
    F.parts(_things(F, a['things'], h, F.w, F.d))


# ================================================================================================ tables and seats
@piece('table', (1.2, .7, .74), {'round': 'n', 'things': 's', 'style': 's'}, {'round': 0, 'things': '', 'style': 'wood'})
def table(p, img, cam, a, t):
    """A plain table (dining, side or coffee: say `wide`, `deep`, `high`), square on four legs or round on one."""
    F = Fr(a, p)
    F.shadow(img, cam)
    w, d, h = F.w / 2, F.d / 2, F.h
    c = a['colour'] or (150, 104, 66)
    if a['round']:
        F.drum(0, 0, 0, .03, w * .5, w * .46, dk(c, .85))
        F.drum(0, 0, .03, h - .035, .045, .045, dk(c, .9))
        F.drum(0, 0, h - .035, h, w, w, c)
    else:
        items = []
        for q in (-1, 1):
            for v in (-1, 1):
                b = (q * (w - .05) - .028, q * (w - .05) + .028, v * (d - .05) - .028, v * (d - .05) + .028, 0, h - .035)
                items.append((b, lambda b=b: F.box(b, dk(c, .92))))
        for b in ((-w + .08, w - .08, -d + .045, -d + .06, h - .12, h - .035), (-w + .08, w - .08, d - .06, d - .045, h - .12, h - .035)):
            items.append((b, lambda b=b: F.box(b, dk(c, .86), DT)))
        top = (-w, w, -d, d, h - .035, h)
        items.append((top, lambda: F.box(top, c)))
        F.parts(items)
    F.parts(_things(F, a['things'], h, F.w, F.d))


@piece('side chair', (.45, .5, .88))
def side_chair(p, img, cam, a, t):
    """A wooden chair: four legs, a padded seat, a back of two rails and three slats."""
    F = Fr(a, p)
    F.shadow(img, cam, .01)
    w, d, h = F.w / 2, F.d / 2, F.h
    c, s = a['colour'] or (134, 90, 56), a['second'] or (150, 62, 56)
    items = []
    for q in (-1, 1):
        f = (q * (w - .02) - .02, q * (w - .02) + .02, -d, -d + .04, 0, .42)
        b = (q * (w - .02) - .02, q * (w - .02) + .02, d - .04, d, 0, h)
        items += [(f, lambda f=f: F.box(f, c)), (b, lambda b=b: F.box(b, c))]
    for z0, z1 in ((.56, .61), (h - .1, h - .01)):
        b = (-w + .04, w - .04, d - .035, d - .01, z0, z1)
        items.append((b, lambda b=b: F.box(b, c)))
    for i in (-1, 0, 1):
        b = (i * .1 - .02, i * .1 + .02, d - .03, d - .015, .61, h - .1)
        items.append((b, lambda b=b: F.box(b, lt(c, .05), DT)))
    r = (-w, w, -d, d, .39, .43)
    items.append((r, lambda: F.box(r, c)))
    k = (-w + .015, w - .015, -d + .01, d - .045, .43, .47)
    items.append((k, lambda: F.cushion(k, s, .02, seam=False)))
    F.parts(items)


@piece('office chair', (.62, .62, 1.02), {'arms': 'n'}, {'arms': 1})
def office_chair(p, img, cam, a, t):
    """A swivel chair: five feet on castors, a gas post, a padded seat and back, two arms."""
    F = Fr(a, p)
    F.shadow(img, cam, .02, round_=True)
    c, s = a['colour'] or (60, 84, 124), a['second'] or (54, 56, 62)
    feet = sorted((((.28 * math.sin(math.radians(72 * i + 20)), .28 * math.cos(math.radians(72 * i + 20)))) for i in range(5)), key=lambda q: -F.near(q[0], q[1], .05))
    items = []

    def base():
        for u, v in feet:
            F.leg((0, 0, .12), (u, v, .075), .017, s, DT)
            F.oval(lambda x, y: (u + x * F.pc._r[0] * F.rt[0] + x * F.pc._r[1] * F.rt[1], v + x * F.pc._r[0] * F.fw[0] + x * F.pc._r[1] * F.fw[1], y), 0, .033, .033, fill=dk(s, .7))
        F.drum(0, 0, .1, .42, .028, .028, lt(s, .2))
    items.append(((-.3, .3, -.3, .3, 0, .41), base))
    seat = (-.24, .24, -.24, .22, .41, .5)
    items.append((seat, lambda: F.cushion(seat, c, .045)))
    spine = (-.03, .03, .22, .25, .41, .66)
    items.append((spine, lambda: F.box(spine, s, DT)))
    back = (-.22, .22, .2, .27, .58, 1.02)
    items.append((back, lambda: F.cushion(back, c, .035)))
    if a['arms']:
        for q in (-1, 1):
            b = (q * .27 - .03, q * .27 + .03, -.14, .14, .43, .7)

            def arm(b=b, q=q):
                F.leg((q * .24, .02, .44), (q * .27, .02, .67), .014, s, DT)
                F.cushion((b[0], b[1], b[2], b[3], .665, .7), s, .017, seam=False)
            items.append((b, arm))
    F.parts(items)


def _soft(F, img, cam, c, seats, aw, leg):
    """An armchair or a sofa: feet, a base, a back, two arms, a cushion for each sitter."""
    F.shadow(img, cam)
    w, d, h = F.w / 2, F.d / 2, F.h
    items = []
    for q in (-1, 1):
        for v in (-1, 1):
            b = (q * (w - .07) - .025, q * (w - .07) + .025, v * (d - .07) - .025, v * (d - .07) + .025, 0, .1)
            items.append((b, lambda b=b: F.box(b, leg, DT)))
    base = (-w + .02, w - .02, -d + .03, d - .02, .1, .3)
    items.append((base, lambda: F.cushion(base, dk(c, .9), .03, seam=False)))
    back = (-w + aw * .6, w - aw * .6, d - .24, d, .28, h)
    items.append((back, lambda: F.cushion(back, c, .07, seam=False)))
    for q in (-1, 1):
        b = (min(q * w, q * (w - aw)), max(q * w, q * (w - aw)), -d, d - .03, .12, .62)
        items.append((b, lambda b=b: F.cushion(b, c, .07)))
    k = (2 * (w - aw)) / seats
    for i in range(seats):
        u = -w + aw + i * k
        b = (u + .005, u + k - .005, -d + .02, d - .24, .3, .45)
        items.append((b, lambda b=b: F.cushion(b, lt(c, .07), .045)))
        g = (u + .015, u + k - .015, d - .34, d - .22, .45, h - .05)
        items.append((g, lambda g=g: F.cushion(g, lt(c, .07), .06)))
    F.parts(items)


@piece('armchair', (.86, .86, .92))
def armchair(p, img, cam, a, t):
    """A padded armchair."""
    _soft(Fr(a, p), img, cam, a['colour'] or (156, 74, 62), 1, .17, a['second'] or (84, 58, 40))


@piece('sofa', (1.95, .88, .86), {'seats': 'n'}, {'seats': 0})
def sofa(p, img, cam, a, t):
    """A sofa (a seat cushion for each sitter: `seats`, or as many as its width takes)."""
    F = Fr(a, p)
    _soft(F, img, cam, a['colour'] or (92, 120, 118), int(a['seats']) or max(2, int(round((F.w - .34) / .66))), .17, a['second'] or (84, 58, 40))


# ================================================================================================ shelves, a cabinet, a bin
SPINES = ((158, 58, 50), (46, 74, 112), (62, 104, 78), (206, 166, 84), (112, 66, 92), (222, 212, 190), (84, 88, 98), (188, 112, 62))


@piece('bookshelf', (.9, .3, 2.), {'shelves': 'n', 'holds': 's'}, {'shelves': 5, 'holds': 'books'})
def bookshelf(p, img, cam, a, t):
    """An open bookcase: every shelf filled its own way (books upright, a few leaning, a gap, a box or a pot; `holds files`: lever-arch files and boxes)."""
    F = Fr(a, p)
    F.shadow(img, cam)
    w, d, h = F.w / 2, F.d / 2, F.h
    c = a['colour'] or (146, 100, 62)
    r = random.Random(int(a.get('seed', 0)) * 31 + 7)
    e = .025
    whole = (-w, w, -d, d, 0, h)
    F.box(whole, c)
    if not F.seen(whole, 'front'):
        return
    F.poly([(-w + e, d - .02, .08), (w - e, d - .02, .08), (w - e, d - .02, h - e), (-w + e, d - .02, h - e)], dk(c, .55), None)
    clip = [(-w + e, -d, .08), (w - e, -d, .08), (w - e, -d, h - e), (-w + e, -d, h - e)]
    from PIL import Image, ImageDraw
    keep = img.copy()
    F.poly(clip, dk(c, .55), None)
    for q in (-1, 1):                                                                        # the inside of the two sides
        if F.lens[0] * q < (w - e):
            F.poly([(q * (w - e), -d, .08), (q * (w - e), d - .02, .08), (q * (w - e), d - .02, h - e), (q * (w - e), -d, h - e)], dk(c, .72), INK, DT)
    n = int(a['shelves'])
    gap = (h - e - .08) / n
    files = a['holds'] == 'files'
    order = sorted(range(n), key=lambda i: -abs(.08 + (i + .5) * gap - F.lens[2]))
    for i in order:
        z = .08 + i * gap
        F.box((-w + e, w - e, -d + .01, d - .02, z - .02, z), c, DT)
        rr = random.Random(r.random() + i)
        u, row = -w + e + .01, []
        while u < w - e - .05:
            if rr.random() < .1:
                u += rr.uniform(.06, .16)
                continue
            if files:
                bw, bh, col = .075, min(gap - .04, .32), rr.choice(((58, 62, 72), (58, 62, 72), (48, 84, 138), (168, 56, 50), (222, 218, 206)))
            else:
                bw, bh, col = rr.uniform(.018, .045), min(gap - .035, rr.uniform(.19, .29)), rr.choice(SPINES)
            if u + bw > w - e - .005:
                break
            row.append((u, bw, bh, col, 0 if files or rr.random() > .06 else rr.uniform(.03, .06)))
            u += bw + (row[-1][4] and .05)
        for u, bw, bh, col, lean in sorted(row, key=lambda q: -abs(q[0] - F.lens[0])):
            v = -d + .035
            if lean:
                F.poly([(u + lean, v, z), (u + lean + bw, v, z), (u + bw, v, z + bh * .97), (u, v, z + bh * .97)], col, INK, DT)
                continue
            b = (u, u + bw, v, d - .06, z, z + bh)
            F.box(b, col, DT, cut=.002)
            at = F.on(b, 'front')
            if files:
                F.rect(at, .014, bw - .014, bh * .52, bh * .85, (246, 244, 236), .8)
                F.oval(at, bw / 2, bh * .2, .012, fill=dk(col, .6), lw=.8)
            elif bw > .028:
                F.rect(at, .002, bw - .002, bh * .78, bh * .83, mix(col, (240, 214, 140), .6), line=None)
    # what stood proud of the front opening goes back behind the frame
    q = F.two(clip)
    m = Image.new('L', img.size, 0)
    ImageDraw.Draw(m).polygon([cam.P(*c_) for c_ in q], fill=255)
    keep.paste(img, (0, 0), m)
    img.paste(keep)
    F.poly(clip, None)
    at = F.on(whole, 'front')
    F.line([at(e, .08), at(2 * w - e, .08)], INK, LW)


@piece('filing cabinet', (.47, .6, 1.32), {'drawers': 'n'}, {'drawers': 4})
def filing_cabinet(p, img, cam, a, t):
    """A steel filing cabinet: its drawers, each a handle and a card."""
    F = Fr(a, p)
    F.shadow(img, cam)
    c = a['colour'] or (150, 158, 156)
    b = (-F.w / 2, F.w / 2, -F.d / 2, F.d / 2, 0, F.h)
    F.box(b, c)
    if F.seen(b, 'front'):
        at, n = F.on(b, 'front'), int(a['drawers'])
        g = (F.h - .06) / n
        for i in range(n):
            z = .04 + i * g
            F.rect(at, .02, F.w - .02, z, z + g - .015, lt(c, .07))
            F.rect(at, F.w / 2 - .07, F.w / 2 + .07, z + g * .52, z + g * .6, dk(c, .55))
            F.rect(at, F.w / 2 - .045, F.w / 2 + .045, z + g * .7, z + g * .84, (248, 246, 238), .9)


@piece('waste bin', (.28, .28, .32))
def waste_bin(p, img, cam, a, t):
    """A waste-paper bin with paper in it."""
    F = Fr(a, p)
    F.shadow(img, cam, .0, round_=True)
    c = a['colour'] or (72, 76, 84)
    F.drum(0, 0, 0, F.h, F.w * .39, F.w / 2, c, open_=dk(c, .6))
    if F.lens[2] > F.h:
        for i in range(3):
            u, v = (i - 1) * .055, F.rnd.uniform(-.03, .03)
            F.hull([(u + .05 * math.cos(k) * F.rnd.uniform(.7, 1.1), v + .05 * math.sin(k), F.h - .02 + .035 * abs(math.sin(k * 1.7))) for k in np.linspace(0, 6, 9)], (248, 247, 240), INK, DT)


# ================================================================================================ lamps, a plant, a rug
@piece('floor lamp', (.42, .42, 1.6))
def floor_lamp(p, img, cam, a, t):
    """A standing lamp: a weighted foot, a thin stem, a drum shade."""
    F = Fr(a, p)
    F.drum(0, 0, 0, .025, .14, .135, a['second'] or (176, 142, 78))
    F.drum(0, 0, .025, F.h - .28, .011, .011, a['second'] or (176, 142, 78))
    F.drum(0, 0, F.h - .28, F.h, F.w / 2, F.w * .36, a['colour'] or (242, 228, 190), open_=(255, 250, 226))


@piece('table lamp', (.3, .3, .5))
def table_lamp(p, img, cam, a, t):
    """A lamp for a table (`at X Z`: Z the table's top): a round china foot and a shade."""
    F = Fr(a, p)
    s = a['second'] or (88, 122, 128)
    F.drum(0, 0, 0, .02, .06, .06, dk(s, .8))
    F.hull([(.075 * math.sin(k) * math.cos(j), .075 * math.sin(k) * math.sin(j), .11 + .09 * math.cos(k)) for k in np.linspace(0, math.pi, 10) for j in np.linspace(0, 6.28, 13)], s)
    F.drum(0, 0, .19, .27, .012, .012, (176, 142, 78))
    F.drum(0, 0, F.h - .24, F.h, F.w / 2, F.w * .34, a['colour'] or (242, 228, 190), open_=(255, 250, 226))


@piece('pendant lamp', (.42, .42, .3), {'drop': 'n'}, {'drop': .8})
def pendant_lamp(p, img, cam, a, t):
    """A lamp hanging from the ceiling (`at X Z`: Z the shade's lower edge; `drop`: the flex above it)."""
    F = Fr(a, p)
    F.leg((0, 0, F.h), (0, 0, F.h + a['drop']), .004, (60, 58, 56), DT)
    F.drum(0, 0, F.h + a['drop'] - .03, F.h + a['drop'], .05, .06, (240, 238, 230), open_=(240, 238, 230), lw=DT)
    F.drum(0, 0, 0, F.h, F.w / 2, F.w * .16, a['colour'] or (72, 96, 92), open_=(255, 248, 214))


@piece('pot plant', (.6, .6, 1.2), {'leaves': 'n'}, {'leaves': 15})
def pot_plant(p, img, cam, a, t):
    """A leafy plant in a pot: every leaf its own size, bend and green."""
    F = Fr(a, p)
    F.shadow(img, cam, -.1, round_=True)
    pot = a['second'] or (196, 112, 76)
    ph, r = min(.34, F.h * .3), random.Random(int(a.get('seed', 0)) * 5 + 2)
    g = a['colour'] or (72, 124, 78)
    F.drum(0, 0, 0, ph, F.w * .19, F.w * .26, pot, open_=(74, 54, 42))
    F.drum(0, 0, ph - .05, ph, F.w * .275, F.w * .28, lt(pot, .06), open_=(74, 54, 42))
    cr = F.pc._r
    side = (cr[0] * F.rt[0] + cr[1] * F.rt[1], cr[0] * F.fw[0] + cr[1] * F.fw[1])                 # the picture's own left-to-right, in this frame
    n = int(a['leaves'])
    leaves = []
    for i in range(n):
        lean = -1 + 2 * (i + .5) / n + r.uniform(-.1, .1)
        up = (F.h - ph) * (1 - .55 * abs(lean) ** 1.6) * r.uniform(.62, 1.)
        leaves.append((r.random(), lean, up))
    k = F.pc.L.ppm(max(.1, F.near(0, 0, ph))) / F.pc.k                                            # units to a metre there
    base = F.two_pts([(0, 0, ph)])
    if not base:
        return
    bx, by = base[0]
    for z, lean, up in sorted(leaves):
        tip = np.array([lean * F.w * .52 * k, -up * k])
        mid = np.array([lean * F.w * .16 * k, -up * .62 * k])
        ts = np.linspace(0, 1, 14)
        c = np.outer(2 * ts * (1 - ts), mid) + np.outer(ts ** 2, tip) + np.array([bx, by])
        if abs(lean) > .55:
            c[:, 1] += (ts ** 3) * abs(lean) * .16 * F.h * k                                      # the outer ones droop
        dc = np.gradient(c, axis=0)
        nn = np.stack([-dc[:, 1], dc[:, 0]], 1) / (np.linalg.norm(dc, axis=1)[:, None] + 1e-6)
        wd = (np.sin(np.pi * np.clip((ts - .3) / .7, 0, 1) ** .8) * .06 * F.w / .6 + .005) * k
        col = dk(g, .8 + .32 * z)
        F.p.poly([tuple(q) for q in np.concatenate([c + nn * wd[:, None], (c - nn * wd[:, None])[::-1]])], tuple(min(255, v) for v in col), INK, LW)
        F.p.line([tuple(q) for q in c[4:-1]], dk(col, .72), DT)


@piece('rug', (2., 1.4, .01), {'round': 'n', 'pattern': 's'}, {'round': 0, 'pattern': 'border'}, flat=True)
def rug(p, img, cam, a, t):
    """A rug lying on the floor, in perspective: a border and a line, `pattern stripes` or `diamonds`, a fringe at its two ends."""
    F = Fr(a, p)
    w, d = F.w / 2, F.d / 2
    c, s = a['colour'] or (152, 62, 56), a['second'] or (228, 196, 136)
    if a['round']:
        at = lambda x, y: (x, y, .008)                                                            # noqa: E731
        for q, col in ((1., c), (.86, s), (.82, lt(c, .06))):
            F.oval(at, 0, 0, w * q, d * q, col, LW if q == 1 else DT, n=48)
        return
    e = .16 * min(1., F.d / 1.4)
    flat = lambda x0, x1, y0, y1, col, lw=DT, line=INK: F.poly([(x0, y0, .008), (x1, y0, .008), (x1, y1, .008), (x0, y1, .008)], col, line, lw)        # noqa: E731
    n = int(F.d / .05)
    for q in (-1, 1):
        for i in range(n):
            y = -d + (i + .5) * F.d / n
            F.line([(q * w, y, .004), (q * (w + .06), y + F.rnd.uniform(-.01, .01), .002)], lt(s, .2), 1.4)
    flat(-w, w, -d, d, c, LW)
    flat(-w + e * .45, w - e * .45, -d + e * .45, d - e * .45, s)
    flat(-w + e * .62, w - e * .62, -d + e * .62, d - e * .62, dk(c, .8))
    flat(-w + e * 1.3, w - e * 1.3, -d + e * 1.3, d - e * 1.3, lt(c, .06))
    if a['pattern'] == 'stripes':
        for i in range(1, 6):
            u = -w + e * 1.3 + i * (F.w - 2.6 * e) / 6
            flat(u - .03, u + .03, -d + e * 1.3, d - e * 1.3, s, .9)
    else:
        for i in range(3 if a['pattern'] == 'border' else 5):
            m = 3 if a['pattern'] == 'border' else 5
            u, q = (-1 + (2 * i + 1) / m) * (w - 1.3 * e), (w - 1.3 * e) / m * .72
            for f, col in ((1., s), (.72, dk(c, .8)), (.36, s)):
                F.poly([(u - q * f, 0, .008), (u, -(d - 1.3 * e) * .72 * f, .008), (u + q * f, 0, .008), (u, (d - 1.3 * e) * .72 * f, .008)], col, INK, DT)


# ================================================================================================ on a wall
def _outside(F, img, hole, what, seed):
    """What is really there beyond a window: sky, clouds, houses, trees and a fence at their own distances, seen through the opening only."""
    from PIL import Image, ImageDraw
    r = random.Random(seed * 17 + 1)
    p, cam = F.p, F.p.cam
    before = img.copy()
    night = what == 'night'
    sky = (34, 42, 76) if night else (178, 208, 226)
    F.poly(hole, sky, None)
    lu, lv, lz = F.lens
    far = lambda u, D, z: (lu + (u - lu), D, z)                                               # noqa: E731
    cz = F.z                                                                                  # the wall piece's own height above the floor
    g = -cz - (.3 if what != 'town' else 9.)                                                  # the ground outside, from the piece's foot

    def blob(u, D, z, ru, rz, col, k=9):
        pts = [(u + ru * math.cos(6.283 * i / 48) * (1 + .1 * abs(math.sin(k * 3.1416 * i / 48))), D, z + rz * math.sin(6.283 * i / 48) * (1 + .1 * abs(math.sin(k * 3.1416 * i / 48)))) for i in range(48)]
        F.poly(pts, col, INK, DT)
    slab = lambda u0, u1, D, z0, z1, col, lw=DT, line=INK: F.poly([far(u0, D, z0), far(u1, D, z0), far(u1, D, z1), far(u0, D, z1)], col, line, lw)        # noqa: E731
    if night:
        for i in range(26):
            u, z = r.uniform(-26, 26), g + r.uniform(8, 26)
            blob(u, 40, z, .07, .07, (236, 236, 214))
        blob(r.uniform(-7, 7), 42, g + 15, 1.4, 1.4, (240, 236, 208), 0)
    else:
        for i in range(5):
            u, z = -24 + i * 12 + r.uniform(-3, 3), g + r.uniform(12, 20)
            blob(u, 46, z, r.uniform(3, 5), r.uniform(.8, 1.3), (246, 248, 248), 5)
    dim = (lambda c: mix(c, (26, 32, 62), .62)) if night else (lambda c: c)
    if what in ('street', 'town', 'night'):                                                   # a row of houses, each its own brick, door and curtains
        D, u, k = (30. if what != 'town' else 60.), -44., 0
        while u < 44:
            w = r.uniform(4.6, 6.2) if what != 'town' else r.uniform(8, 14)
            tall = r.uniform(5.2, 6.2) if what != 'town' else r.uniform(10, 24)
            c = r.choice(((168, 96, 74), (184, 120, 88), (204, 188, 160), (150, 92, 78), (196, 176, 150)))
            if what != 'town':
                roof = [far(u - .2, D, g + tall), far(u + w + .2, D, g + tall), far(u + w - .1, D, g + tall + 1.9), far(u + .1, D, g + tall + 1.9)]
                F.poly(roof, dim((104, 84, 82)), INK, DT)
                slab(u + w * .7, u + w * .7 + .7, D, g + tall + 1.5, g + tall + 2.7, dim(dk(c, .9)))
            slab(u, u + w, D, g, g + tall, dim(c))
            rows = 2 if what != 'town' else int(tall / 3)
            for j in range(rows):
                for q in (.16, .6):
                    lit = night and r.random() < .5
                    z = g + .9 + j * (2.6 if what != 'town' else 3.)
                    if j == 0 and q == .6 and what != 'town':
                        slab(u + w * q, u + w * q + .95, D, g, g + 2.1, dim(r.choice(((60, 92, 78), (150, 56, 50), (54, 74, 116), (40, 42, 46)))))
                    else:
                        slab(u + w * q, u + w * q + 1.3, D, z, z + 1.3, (252, 222, 140) if lit else dim((214, 228, 234)))
                        slab(u + w * q + .61, u + w * q + .69, D, z, z + 1.3, dim((244, 242, 234)), .8)
            u += w
            k += 1
        if what != 'town':
            F.poly([(-60, 29., g), (60, 29., g), (60, 9., g), (-60, 9., g)], dim((132, 134, 138)), INK, DT)       # the road, a car or two, our own low front wall
            for q in range(3):
                u = -24 + q * 17 + r.uniform(-5, 5)
                c = dim(r.choice(((178, 58, 50), (66, 96, 142), (224, 222, 214), (70, 74, 80))))
                F.poly([far(u + x, 24., g + z) for x, z in ((-2.1, .3), (-2.1, .85), (-1.3, .95), (-.8, 1.45), (.7, 1.45), (1.3, .95), (2.1, .85), (2.1, .3))], c, INK, DT)
                F.poly([far(u + x, 24., g + z) for x, z in ((-1.05, .97), (-.7, 1.35), (.6, 1.35), (1.05, .97))], dim((206, 222, 230)), INK, DT)
                for x in (-1.25, 1.25):
                    blob(u + x, 24., g + .32, .32, .32, dim((52, 52, 56)), 0)
            slab(-30, 30, 8., g - .6, g + .55, dim((172, 96, 76)))
            slab(-30, 30, 8., g + .55, g + .63, dim((206, 200, 186)))
    else:                                                                                     # a garden: trees over a fence, a lawn, bushes
        for i in range(9):
            blob(-20 + i * 5 + r.uniform(-1.2, 1.2), 24, g + r.uniform(3.6, 5.4), r.uniform(2.2, 3.4), r.uniform(1.9, 2.8), dk((116, 158, 108), r.uniform(.86, 1.08)), 7)
        slab(-30, 30, 12., g - 1, g + 1.8, (190, 146, 100))
        for i in range(-40, 41):
            F.line([(i * .5, 12., g), (i * .5, 12., g + 1.8)], (146, 106, 70), .9)
        F.poly([(-30, 12., g), (30, 12., g), (30, 1.2, g), (-30, 1.2, g)], (140, 180, 104), INK, DT)
        for i in range(6):
            blob(-9 + i * 3.6 + r.uniform(-.8, .8), 11., g + .5, r.uniform(.7, 1.2), r.uniform(.5, .9), dk((96, 144, 88), r.uniform(.9, 1.1)), 6)
    m = Image.new('L', img.size, 0)
    q = F.two(hole)
    if q:
        ImageDraw.Draw(m).polygon([cam.P(*c) for c in q], fill=255)
    before.paste(img, (0, 0), m)
    img.paste(before)


@piece('wall window', (1.3, .1, 1.25), {'outside': 's', 'dressing': 's', 'bars': 'nums', 'down': 'n'},
       {'outside': 'garden', 'dressing': 'none', 'bars': (2, 2), 'down': .3}, wall=True)
def wall_window(p, img, cam, a, t):
    """A window in a wall (`at X Z`: Z its lower edge) with a real view through it. dressing blind (`down`: how far, 0 to 1), curtains."""
    F = Fr(a, p)
    if F.lens[1] > 0:
        return
    w, h = F.w / 2, F.h
    c = a['colour'] or (244, 242, 235)
    e, deep = .06, .12
    hole = [(-w, 0, 0), (w, 0, 0), (w, 0, h), (-w, 0, h)]
    _outside(F, img, hole, a['outside'], int(a.get('seed', 0)))
    for q in (-1, 1):                                                                         # the wall's own thickness round the opening
        if F.lens[0] * q < w:
            F.poly([(q * w, 0, 0), (q * w, deep, 0), (q * w, deep, h), (q * w, 0, h)], dk(c, .88), INK, DT)
    if F.lens[2] > 0:
        F.poly([(-w, 0, 0), (w, 0, 0), (w, deep, 0), (-w, deep, 0)], dk(c, .94), INK, DT)
    if F.lens[2] < h:
        F.poly([(-w, 0, h), (w, 0, h), (w, deep, h), (-w, deep, h)], dk(c, .8), INK, DT)
    nx, ny = int(a['bars'][0]), int(a['bars'][1])
    v = deep
    bar = lambda u0, u1, z0, z1: F.poly([(u0, v, z0), (u1, v, z0), (u1, v, z1), (u0, v, z1)], c, INK, DT)      # noqa: E731
    for i in range(1, nx):
        u = -w + i * F.w / nx
        bar(u - .025, u + .025, 0, h)
    for j in range(1, ny):
        z = h * (j / ny if ny != 2 else .68)
        bar(-w, w, z - .02, z + .02)
    for u0, u1, z0, z1 in ((-w, w, 0, .05), (-w, w, h - .05, h), (-w, -w + .05, 0, h), (w - .05, w, 0, h)):
        bar(u0, u1, z0, z1)
    for b in ((-w - e, -w, -.02, 0, -.01, h + e), (w, w + e, -.02, 0, -.01, h + e), (-w, w, -.02, 0, h, h + e)):       # the frame on the wall, and the sill
        F.box(b, c, DT)
    F.box((-w - e - .05, w + e + .05, -.12, 0, -.045, 0), c)
    if a['dressing'] == 'blind':
        z = h - .02
        lo = h - max(.08, a['down'] * h)
        while z > lo:
            F.box((-w + .01, w - .01, -.03, -.005, z - .042, z - .004), a['second'] or (232, 228, 212), .9, cut=.001)
            z -= .046
        F.line([(w - .1, -.035, h), (w - .1, -.035, max(.1, lo - .25))], INK, DT)
    elif a['dressing'] == 'curtains':
        s = a['second'] or (150, 70, 62)
        top, bot = h + .16, -F.z + .06 if F.z < 1.2 else -.25
        F.leg((-w - .34, -.09, top), (w + .34, -.09, top), .016, (190, 156, 84))
        for q in (-1, 1):
            u0, u1 = q * (w + .28), q * (w - .1)
            n = 5
            for i in range(n):                                                                # each fold its own strip, dark and light by turns
                x0, x1 = u0 + (u1 - u0) * i / n, u0 + (u1 - u0) * (i + 1) / n
                r = F.rnd.uniform(-.015, .015)
                F.poly([(x0, -.09, top - .01), (x1, -.09, top - .01), (x1 + r, -.09, bot + .02 * (i % 2)), ((x0 + x1) / 2 + r, -.09, bot - .02), (x0 + r, -.09, bot + .02 * ((i + 1) % 2))],
                       s if i % 2 else dk(s, .86), INK, DT)


@piece('sunlight', (1.3, 1.9, .01), {'sill': 'n', 'tall': 'n', 'bars': 'nums'}, {'sill': .95, 'tall': 1.2, 'bars': (2, 2)}, wall=True)
def sunlight(p, img, cam, a, t):
    """The sun through a window, flat on the floor: one pale patch a pane. Laid before the furniture, so it never lies over it."""
    F = Fr(a, p)
    nx, ny = int(a['bars'][0]), int(a['bars'][1])
    go = lambda u, z: (u + .35 * z, -.85 * z, .004)                                           # noqa: E731
    for i in range(nx):
        for j in range(ny):
            u0, u1 = -F.w / 2 + (i + .06) * F.w / nx, -F.w / 2 + (i + .94) * F.w / nx
            z0, z1 = a['sill'] + (j + .06) * a['tall'] / ny, a['sill'] + (j + .94) * a['tall'] / ny
            tint(img, cam, F.two([go(u0, z0), go(u1, z0), go(u1, z1), go(u0, z1)]), (255, 246, 206), .3)


@piece('wall door', (.84, .06, 2.04), {'style': 's', 'sign': 's'}, {'style': 'panel', 'sign': ''}, wall=True)
def wall_door(p, img, cam, a, t):
    """A shut door in its frame. panel: four panels and a brass knob; office: flat, with a wired glass strip, a lever and a push plate (`sign`: words on a small plate)."""
    F = Fr(a, p)
    if F.lens[1] > 0:
        return
    w, h = F.w / 2, F.h
    off = a['style'] == 'office'
    c, s = a['colour'] or ((156, 120, 84) if off else (242, 238, 228)), a['second'] or ((112, 116, 122) if off else (240, 236, 226))
    e = .07
    for b in ((-w - e, -w, -.025, 0, 0, h + e), (w, w + e, -.025, 0, 0, h + e), (-w, w, -.025, 0, h, h + e)):
        F.box(b, s, DT)
    at = lambda x, z: (-w + x, 0, z)                                                          # noqa: E731
    F.rect(at, 0, F.w, 0, h, c, LW)
    if off:
        F.rect(at, F.w * .62, F.w * .8, h * .5, h * .88, (198, 216, 220), LW)
        for i in range(1, 9):
            z = h * (.5 + .38 * i / 9)
            F.line([at(F.w * .62, z), at(F.w * .8, z)], (146, 164, 170), .8)
        F.rect(at, F.w * .84, F.w * .95, 1., 1.24, (206, 208, 208))
        F.box((w - .13, w - .03, -.06, -.02, 1.03, 1.055), (150, 152, 156), DT)
        F.rect(at, .04, F.w - .04, .04, .24, (196, 198, 198))
    else:
        for x0, x1 in ((.1, .47), (.53, .9)):
            for z0, z1 in ((.12, .46), (.54, .93)):
                F.rect(at, x0 * F.w, x1 * F.w, z0 * h, z1 * h, dk(c, .95))
                F.rect(at, x0 * F.w + .03, x1 * F.w - .03, z0 * h + .03, z1 * h - .03, None, line=dk(c, .74))
        q = F.two_pts([(w - .07, -.05, 1.)])
        if q:
            k = .03 * F.pc.L.ppm(max(.1, F.near(w - .07, 0, 1.))) / F.pc.k
            F.p.poly([(q[0][0] + k * math.cos(6.283 * i / 20), q[0][1] + k * math.sin(6.283 * i / 20)) for i in range(20)], (204, 166, 84), INK, DT)
    if a['sign']:
        F.rect(at, F.w * .14, F.w * .56, h * .74, h * .8, (52, 86, 140))
        _words(F, img, a['sign'], [at(F.w * .16, h * .745), at(F.w * .54, h * .745), at(F.w * .54, h * .795), at(F.w * .16, h * .795)], WHITE)


def _words(F, img, text, ring, colour, face='DejaVuSans-Bold.ttf'):
    """Words lying on a flat board, fitted inside it and bent to its perspective (ring: bottom left, bottom right, top right, top left)."""
    import os
    import cv2
    from PIL import Image, ImageDraw, ImageFont
    q = F.two_pts(ring)
    if len(q) < 4:
        return
    font = ImageFont.truetype(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts', face), 90)
    x0, y0, x1, y1 = font.getbbox(text)
    tw, th = x1 - x0, y1 - y0
    dst = np.float32([F.p.cam.P(*c) for c in q])
    bw, bh = np.linalg.norm(dst[1] - dst[0]), np.linalg.norm(dst[3] - dst[0])
    W, H = (tw, int(tw * bh / max(1, bw))) if tw / th > bw / max(1, bh) else (int(th * bw / max(1, bh)), th)
    import setparts
    if setparts.LETTERS[0] is not None:
        setparts.LETTERS[0].append((text, float(bh * th / max(1, H)), tuple(float(v) for v in dst.mean(0))))
    m = Image.new('L', (max(2, W), max(2, H)), 0)
    ImageDraw.Draw(m).text(((W - tw) / 2 - x0, (H - th) / 2 - y0), text, font=font, fill=255)
    M = cv2.getPerspectiveTransform(np.float32([[0, H], [W, H], [W, 0], [0, 0]]), dst)
    out = cv2.warpPerspective(np.asarray(m), M, img.size, flags=cv2.INTER_AREA)
    img.paste(Image.new(img.mode, img.size, tuple(colour) + ((255,) if img.mode == 'RGBA' else ())), (0, 0), Image.fromarray(out))


_ART = {}


def _hang(img, name, F, ring):
    """A picture the kit already draws flat on (a `places_parts` kind), hung on any wall: drawn once, square on, then laid in the wall's perspective."""
    import cv2
    from PIL import Image
    import body as B
    import places as PL
    q = F.two_pts(ring)
    if len(q) < 4:
        return
    key = (name, round(F.w, 2), round(F.h, 2), int(F.a.get('seed', 0)))
    if key not in _ART:
        L = min(1000 / F.w, 1800 / F.h)
        view = {'camera': {'up': F.h, 'horizon': 0., 'lens': L, 'centre': 0.}, 'people': {}, 'place': {'colours': {}}}
        it = {'kind': name, 'name': name, 'line': 0, 'raw': {'x': f'0 to {F.w}', 'z': f'0 to {F.h}', 'depth': '1'}}
        page, cam = B.canvas((0, 0, 0)), B.Cam(1.)
        PL.Piece(view, it, {}).draw(page, cam, 0.)
        (x0, y0), (x1, y1) = cam.P(0, 0), cam.P(F.w * L, F.h * L)
        _ART[key] = np.asarray(page.convert('RGB').crop((int(x0) + 1, int(y0) + 1, int(x1) - 1, int(y1) - 1)))
    art = _ART[key]
    H, W = art.shape[:2]
    dst = np.float32([F.p.cam.P(*c) for c in q])
    k = min(1., max(np.linalg.norm(dst[1] - dst[0]) / W, np.linalg.norm(dst[3] - dst[0]) / H) * 1.02)
    if k < 1:                                                                                 # made its size on the page first, so its lines stay clean
        art = cv2.resize(art, (max(2, int(W * k)), max(2, int(H * k))), interpolation=cv2.INTER_AREA)
        H, W = art.shape[:2]
    M = cv2.getPerspectiveTransform(np.float32([[0, H], [W, H], [W, 0], [0, 0]]), dst)
    out = cv2.warpPerspective(art, M, img.size, flags=cv2.INTER_LINEAR)
    m = cv2.warpPerspective(np.full((H, W), 255, np.uint8), M, img.size, flags=cv2.INTER_LINEAR)
    img.paste(Image.fromarray(out).convert(img.mode), (0, 0), Image.fromarray(m))


@piece('wall picture', (.5, .03, .4), {'shows': 's', 'words': 's'}, {'shows': 'landscape', 'words': ''}, wall=True)
def wall_picture(p, img, cam, a, t):
    """A framed picture (`at X Z`: Z its lower edge). shows landscape | portrait | poster (`words`) | certificate | photo; each `seed` its own."""
    F = Fr(a, p)
    if F.lens[1] > 0:
        return
    w, h = F.w, F.h
    r, what = F.rnd, a['shows']
    if what == 'portrait':                                                                    # the kit's own oil portrait (Milburn, from Sam's reference), hung in perspective
        _hang(img, 'portrait', F, [(-w / 2, -.03, 0), (w / 2, -.03, 0), (w / 2, -.03, h), (-w / 2, -.03, h)])
        F.poly([(-w / 2, -.03, 0), (w / 2, -.03, 0), (w / 2, -.03, h), (-w / 2, -.03, h)], None)
        return
    c = a['colour'] or {'poster': (250, 249, 244), 'certificate': (40, 40, 44), 'photo': (44, 42, 42)}.get(what, (176, 134, 66))
    b = (-w / 2, w / 2, -.03, 0, 0, h)
    F.box(b, c)
    e = .012 if what == 'poster' else .035
    front = F.on(b, 'front')
    at = lambda x, y: front(e + x * (w - 2 * e), e + y * (h - 2 * e))                         # noqa: E731  0-1 across and up the picture
    if what == 'landscape':
        F.rect(at, 0, 1, 0, 1, (186, 210, 220))
        F.oval(at, r.uniform(.2, .8), .78, .06, .06 * w / h, (250, 226, 150), .8, None)
        for k, (col, y) in enumerate((((132, 156, 142), .56), ((112, 146, 112), .42), ((146, 172, 98), .26))):
            f, g = r.uniform(2, 5), r.uniform(0, 6)
            F.poly([at(0, 0)] + [at(x, y + .09 * math.sin(f * x + g)) for x in np.linspace(0, 1, 18)] + [at(1, 0)], col, dk(col, .7), .9)
        u = r.uniform(.15, .85)
        F.line([at(u, .2), at(u, .42)], (86, 62, 44), 2.4)
        F.oval(at, u, .5, .07, .13, (78, 118, 76), .9)
    elif what == 'photo':
        F.rect(at, 0, 1, 0, 1, (190, 206, 212))
        for u in (.34, .66):
            col = r.choice(((58, 62, 88), (120, 50, 48), (64, 88, 70)))
            F.poly([at(u + .24 * math.cos(k), .02 + .36 * math.sin(k)) for k in np.linspace(0, math.pi, 14)], col, INK, .9)
            F.oval(at, u, .52, .1, .15, r.choice(((236, 200, 176), (168, 118, 86))), .9)
            F.poly([at(u + .115 * math.cos(k), .56 + .15 * math.sin(k)) for k in np.linspace(0, math.pi, 12)], r.choice(((70, 52, 40), (150, 146, 140), (34, 30, 30))), INK, .9)
    elif what == 'certificate':
        F.rect(at, 0, 1, 0, 1, (250, 246, 230))
        F.rect(at, .06, .94, .08, .92, None, line=(168, 136, 70))
        for y, k in ((.72, .5), (.54, .62), (.42, .56), (.3, .3)):
            F.line([at(.5 - k / 2, y), at(.5 + k / 2, y)], (110, 106, 98), 1.8 if y > .7 else .9)
        F.oval(at, .78, .24, .06, .06 * w / h, (184, 52, 46), .9)
    else:
        bg = r.choice(((58, 108, 140), (212, 120, 62), (84, 132, 96), (232, 198, 92)))
        F.rect(at, 0, 1, 0, 1, bg)
        F.poly([at(0, .18), at(1, .34), at(1, .62), at(0, .5)], lt(bg, .3), None)
        F.oval(at, .5, .46, .2, .2 * w / h, lt(bg, .72))
        if a['words']:
            _words(F, img, a['words'], [at(.06, .76), at(.94, .76), at(.94, .94), at(.06, .94)], WHITE)
        for y in (.13, .08):
            F.line([at(.14, y), at(.86, y)], lt(bg, .7), 1.4)


@piece('wall clock', (.3, .04, .3), {'time': 'nums'}, {'time': (10, 9)}, wall=True)
def wall_clock(p, img, cam, a, t):
    """A round wall clock (`time H M`)."""
    F = Fr(a, p)
    if F.lens[1] > 0:
        return
    r = F.w / 2
    at = lambda x, y: (x, -.03, r + y)                                                        # noqa: E731
    F.hull([(r * math.cos(k), v, r + r * math.sin(k)) for k in np.linspace(0, 6.283, 30) for v in (0, -.03)], a['colour'] or (52, 54, 60))
    F.oval(at, 0, 0, r * .84, fill=(250, 249, 242))
    for i in range(12):
        s, c = math.sin(i * math.pi / 6), math.cos(i * math.pi / 6)
        F.line([at(r * .72 * s, r * .72 * c), at(r * .62 * s, r * .62 * c)], INK, 1.2)
    H, M = a['time'][:2]
    for g, k, lw in (((H % 12 + M / 60) * 30, .42, 3.), (M * 6, .62, 2.)):
        F.line([at(0, 0), at(r * k * math.sin(math.radians(g)), r * k * math.cos(math.radians(g)))], INK, lw)


@piece('wall board', (1.2, .03, .9), {'shows': 's'}, {'shows': 'notices'}, wall=True)
def wall_board(p, img, cam, a, t):
    """A noticeboard full of pinned papers, or a whiteboard with a graph and notes on it."""
    F = Fr(a, p)
    if F.lens[1] > 0:
        return
    w, h, r = F.w, F.h, F.rnd
    white = a['shows'] == 'white'
    b = (-w / 2, w / 2, -.03, 0, 0, h)
    F.box(b, (190, 194, 196) if white else (150, 106, 66))
    at = F.on(b, 'front')
    F.rect(at, .03, w - .03, .03, h - .03, (250, 250, 247) if white else a['colour'] or (202, 166, 118))
    if white:
        x0, y0 = .1 * w, .22 * h
        F.line([at(x0, .78 * h), at(x0, y0), at(.5 * w, y0)], (52, 84, 150), 2.2)
        F.line([at(x0 + .38 * w * k / 5, y0 + h * v) for k, v in enumerate((.08, .2, .16, .3, .27, .46))], (190, 54, 50), 2.6)
        for i in range(4):
            F.line([at(.58 * w, (.74 - .13 * i) * h), at((.58 + r.uniform(.18, .34)) * w, (.75 - .13 * i) * h)], (52, 84, 150) if i % 2 else (56, 62, 66), 2.2)
        F.box((-w * .3, w * .3, -.09, -.03, -.02, 0), (190, 194, 196), DT)
        return
    x = .07
    while x < w - .23:
        y = h - .07
        pw = min(r.uniform(.16, .24), w - .06 - x)
        while y > .24:
            ph = r.uniform(.17, .28)
            if y - ph < .05:
                break
            if r.random() > .12:
                col = r.choice(((250, 249, 243), (250, 249, 243), (246, 226, 140), (178, 210, 226), (238, 180, 166), (190, 218, 172)))
                g = r.uniform(-.012, .012)
                F.poly([at(x, y - ph + g), at(x + pw, y - ph - g), at(x + pw + g, y), at(x + g, y + g)], col, INK, DT)
                F.line([at(x + .03, y - .045), at(x + pw * r.uniform(.5, .85), y - .045)], (84, 88, 98), 2.)
                for i in range(int((ph - .09) / .03)):
                    F.line([at(x + .03, y - .08 - i * .03), at(x + pw - .03, y - .08 - i * .03)], (158, 160, 164), .9)
                F.oval(at, x + pw / 2, y - .015, .009, fill=r.choice(((196, 54, 48), (54, 92, 160), (236, 184, 62))), lw=.8)
            y -= ph + .035
        x += pw + .035


@piece('radiator', (1., .1, .6), wall=True)
def radiator(p, img, cam, a, t):
    """A panel radiator under a window: its flutes, its grille, a valve and the pipe into the floor (`at X Z`: Z .12 off the floor)."""
    F = Fr(a, p)
    if F.lens[1] > 0:
        return
    c = a['colour'] or (244, 243, 237)
    w = F.w / 2
    b = (-w, w, -.1, -.03, 0, F.h)
    F.leg((w + .05, -.06, -F.z), (w + .05, -.06, .08), .01, (214, 212, 204), DT)
    F.box((w, w + .07, -.08, -.04, .05, .1), (238, 238, 232), DT)
    F.box(b, c)
    at = F.on(b, 'front')
    n = max(4, int(F.w / .065))
    for i in range(n):
        x, g = (i + .5) * F.w / n, .24 * F.w / n                                              # a pressed groove, round at both ends (the photo)
        ring = [(x + g * math.cos(k), (F.h - .07 if math.sin(k) > 0 else .07) + g * math.sin(k)) for k in np.linspace(0, 6.283, 13)]
        F.poly([at(*q) for q in ring], dk(c, .93), dk(c, .74), .8)
    if F.seen(b, 'top'):
        at = F.on(b, 'top')
        for i in range(n * 2):
            F.line([at((i + .5) * F.w / n / 2, .015), at((i + .5) * F.w / n / 2, .055)], dk(c, .66), .8)
