#!/usr/bin/env python3
"""Vetoed practice (Kind: practice; Sam's Y 17 Dec: "run these on the side so the rest of the project isn't delayed").
Grey practice clips of the film's three new moves, Trump standing behind the Resolute desk seen straight on, eyes on
the aide (to screen right) the whole time. No film checks, no critique: sent as made.

    python3 notes/learn/vetoed-props/vetoed_practice.py axe   OUT.mp4    walk in with the axe, three feeble chops, throw it
    python3 notes/learn/vetoed-props/vetoed_practice.py pour  OUT.mp4    tip the kerosene over the desk, stream, wet patch
    python3 notes/learn/vetoed-props/vetoed_practice.py match OUT.mp4    matchbox out, strike, drop, the desk catches
    python3 notes/learn/vetoed-props/vetoed_practice.py still WHICH T OUT.png   one frame at full size

Tools (the default ones): the Oval Office in metres (midterminal_set), Trump from midterminal_cast, the flat person
through the real camera (lying.stand), the hands put on the prop's grips where the camera sees them (held3d.hold),
the MidTerminal flame tongues (midterminal_moves.flames). Every prop, the stream and the match are in metres and move
by plain physics (gravity 9.8 m/s2); nothing is placed by eye on the screen.

How the desk hides him (the one new idea): he is drawn twice, once with the prop and his arms on it, once with his arms
hanging and no prop. Where the two differ is the arms and the prop: they are hidden only by the desk's front and ends;
the rest of him (behind the desk) is hidden by the whole desk. The blade stops at the desk top (the axe is clipped at
the top's surface in 3D), and where it bit a gash stays.

TRAP found (17 Dec): sets.py draws with body.py's picture scale (body.SS), not burnham's; a script that sets only
burnham.SS = 1 (midterminal_moves.sheet and reel do) draws the room's furniture and people at twice the size, off
the frame. Set both.
"""
import math
import os
import subprocess
import sys
import tempfile

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'source'))
import midterminal                  # noqa: E402,F401  (installs mouths and hands, as the film does)
import burnham as B                 # noqa: E402
import body as BD                   # noqa: E402
import midterminal_set as MS        # noqa: E402
import midterminal_cast as MC       # noqa: E402
from midterminal_moves import flames  # noqa: E402
import sets as S                    # noqa: E402
import views as V                   # noqa: E402
import moves                        # noqa: E402
import lying                        # noqa: E402
import held3d                       # noqa: E402
import moveplan as MP               # noqa: E402

from ed import INK                  # noqa: E402

B.SS = BD.SS = 1
FPS = 24
G = 9.8
MS.DESK_CHAIR = (0.0, 4.2)          # he stood up: the chair pushed back
CAM = S.Cam((0.1, 1.45, 0.45), (0.1, 1.32, 3.6), focal=1300)
HEIGHT = 1.90
TX, TZ = 0.0, 3.64                  # where he stands, behind the desk
TOP = 0.76                          # the desk top
DX0, DX1, DZ0, DZ1 = -0.95, 0.95, 2.515, 3.485
FACE = (0.07, -1.0)                 # square to the lens (a hair to his left: dead square, the kit mirrors his sides
                                    # in the drawing but not in held3d's aim, and a hand went the wrong way)
SP = dict(MC.TRUMP, full=True, pose='custom', look=0.85)
STEEL, STEEL_L, STEEL_D = (150, 156, 166), (206, 212, 220), (96, 100, 110)
HAFT, HAFT_D = (196, 140, 78), (150, 100, 52)
RED = (196, 38, 34)
PAPER = (246, 246, 240)
WOOD_CUT = (58, 30, 16)


def ease(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


def lerp(a, b, u):
    return tuple(x + (y - x) * u for x, y in zip(a, b))


def unit(v):
    v = np.asarray(v, float)
    return v / (np.linalg.norm(v) or 1.0)


def P(w):
    return CAM.project(tuple(float(c) for c in w))[0]


def ppm(w):
    return CAM.project(tuple(float(c) for c in w))[1]


def hull(pts):
    pts = sorted(set((round(x, 2), round(y, 2)) for x, y in pts))
    if len(pts) < 3:
        return pts
    cr = lambda o, a, b: (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lo, hi = [], []
    for p in pts:
        while len(lo) >= 2 and cr(lo[-2], lo[-1], p) <= 0:
            lo.pop()
        lo.append(p)
    for p in reversed(pts):
        while len(hi) >= 2 and cr(hi[-2], hi[-1], p) <= 0:
            hi.pop()
        hi.append(p)
    return lo[:-1] + hi[:-1]


def clip_above(poly, y0):
    """A 3D polygon cut at the plane y = y0, keeping what is above (the blade stops at the desk top)."""
    out = []
    n = len(poly)
    for i in range(n):
        a, b = np.asarray(poly[i], float), np.asarray(poly[(i + 1) % n], float)
        ia, ib = a[1] >= y0, b[1] >= y0
        if ia:
            out.append(a)
        if ia != ib:
            u = (y0 - a[1]) / (b[1] - a[1])
            out.append(a + (b - a) * u)
    return out


def over_top(w):
    return DX0 <= w[0] <= DX1 and DZ0 <= w[2] <= DZ1


def lw_at(w, base=2.0):
    return max(1, int(round(base * (ppm(w) / 420.0) ** 0.6)))


def poly3(d, pts, fill, line=INK, lw=2, cut=False):
    if cut:
        pts = clip_above(pts, TOP + 0.001)
    if len(pts) < 3:
        return
    q = [P(p) for p in pts]
    d.polygon(q, fill=fill)
    if line:
        d.line(q + [q[0]], fill=line, width=lw, joint='curve')


# ---------------------------------------------------------------------------------------------- the room, cached
_ROOM = {}


def room():
    if 'img' not in _ROOM:
        img = Image.new('RGBA', (1080, 1920), (0, 0, 0, 255))
        MS.render(img, CAM, [])
        _ROOM['img'] = img
        top = [P((x, TOP, z)) for x, z in ((DX0 - 0.035, DZ0 - 0.03), (DX1 + 0.035, DZ0 - 0.03),
                                            (DX1 + 0.035, DZ1 + 0.03), (DX0 - 0.035, DZ1 + 0.03))]
        desk = Image.new('L', img.size, 0)
        S.draw_parts(_alpha_probe(desk), CAM, MS.desk_parts(), None)
        m = np.asarray(_PROBE['img'].getchannel('A')) > 0
        tm = Image.new('L', img.size, 0)
        ImageDraw.Draw(tm).polygon(top, fill=255)
        tm = np.asarray(tm) > 0
        _ROOM['desk'] = m                                   # the whole desk (and the things on it)
        _ROOM['front'] = m & ~tm                            # its front, ends and the things standing on it
    return _ROOM['img'].copy()


_PROBE = {}


def _alpha_probe(_):
    _PROBE['img'] = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0))
    return _PROBE['img']


# ---------------------------------------------------------------------------------------------- him
def place():
    return lying.place(CAM, TX, TZ, 0.0, HEIGHT)


def body_target(j, x=TX, z=TZ, facing=FACE):
    yaw = CAM.yaw_of((x, 0, z), facing)
    return held3d.body_point(CAM, x, z, yaw, j, lying.place(CAM, x, z, 0.0, HEIGHT), HEIGHT), yaw


def draw_person(j, x=TX, z=TZ, facing=FACE, t=0.0):
    lay = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0))
    lying.stand(lay, CAM, SP, x, z, facing, j, t, height=HEIGHT, head_facing=(0.25, -1.0), shadow_alpha=0)
    return lay


def compose(img, j_full, j_plain, x=TX, z=TZ, facing=FACE, t=0.0):
    """Him drawn over the room: his body hidden by the whole desk; his arms and what he holds only by its front."""
    A = draw_person(j_full, x, z, facing, t)
    Bp = draw_person(j_plain, x, z, facing, t)
    a, b = np.asarray(A), np.asarray(Bp)
    on = a[..., 3] > 0
    arms = on & ((np.abs(a.astype(int) - b.astype(int)).sum(-1) > 6) | (b[..., 3] == 0))
    arms = np.asarray(Image.fromarray((arms * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(3))) > 0
    show = on & ((~_ROOM['desk']) | (arms & ~_ROOM['front']))
    a = a.copy()
    a[..., 3] = np.where(show, a[..., 3], 0)
    img.alpha_composite(Image.fromarray(a))


def breathe(j, t, amount):
    """Out of breath: the chest heaves (the whole upper body rises and falls a little), quicker as he tires."""
    j['bob'] = j.get('bob', 0.0) + amount * 6.0 * math.sin(t * 2 * math.pi * 1.6)
    return j


def copy_j(j):
    return {k: (set(v) if isinstance(v, set) else dict(v) if isinstance(v, dict) else list(v) if isinstance(v, list)
                else v) for k, v in j.items()}


def hands_on(j, grips, draw, x=TX, z=TZ, facing=FACE, centre=None, one_hand=False):
    yaw = CAM.yaw_of((x, 0, z), facing)
    held3d.hold(j, CAM, x, z, yaw, lying.place(CAM, x, z, 0.0, HEIGHT), grips, draw, height=HEIGHT, centre=centre,
                one_hand=one_hand)
    return j


REACH = 0.95                        # of the arm's full length: no straighter than this
FOLD = 0.62                         # and no nearer the shoulder than this (the figure check refuses a shut elbow)


def arm_len():
    return V.F.UPPER * 0.98 + V.F.FORE * 0.98 + V.F.HAND.get('fist', 14)


def sides_for(j, tgt, grips):
    """Each grip to the hand whose shoulder is nearer (two grips: the pairing with the shorter total reach)."""
    pts = [tgt(tuple(g)) for g in grips]
    near = lambda sd, q: math.dist(j['sh' + sd], q)
    if len(pts) == 1:
        sd = min('LR', key=lambda s2: near(s2, pts[0]))
        return [(sd, pts[0])]
    if near('R', pts[0]) + near('L', pts[1]) <= near('L', pts[0]) + near('R', pts[1]):
        return [('R', pts[0]), ('L', pts[1])]
    return [('L', pts[0]), ('R', pts[1])]


DIRS = [np.array(d, float) / np.linalg.norm(d) for d in
        [(a, b, c) for a in (-1, 0, 1) for b in (-1, 0, 1) for c in (-1, 0, 1) if (a, b, c) != (0, 0, 0)]]


def in_reach(j, butt, up, x, facing, one=False):
    """The nearest hold to the planned one (the axe moved, never turned) with every hand on it between FOLD and REACH
    of the arm: an in-between of two good holds can pass out of reach or fold an elbow shut. Shells of 1 cm out to
    40 cm, 26 directions each; the first that passes."""
    tgt, _ = body_target(j, x, TZ, facing)
    up = unit(up)

    def miss(b):                                         # how far outside the band (0: inside)
        grips = [b + up * 0.36] if one else [b + up * 0.07, b + up * 0.36]
        ds = [math.dist(j['sh' + sd], q) / arm_len() for sd, q in sides_for(j, tgt, grips)]
        return max(0.0, FOLD - min(ds)) + max(0.0, max(ds) - REACH)
    best = (miss(butt), butt)
    if best[0] == 0:
        return butt
    for r in np.arange(0.01, 0.41, 0.01):
        for d in DIRS:
            m = miss(butt + d * r)
            if m == 0:
                return butt + d * r
            best = min(best, (m, butt + d * r), key=lambda x: x[0])
    return best[1]


def hold_sides(j, grips, draw, x=TX, z=TZ, facing=FACE, centre=None, sides=None):
    """held3d.hold, with every grip checked against the arm's reach (a grip out of reach raises: the hand would float
    short of the prop, as it did at the first try's strike, 70 cm in front of him)."""
    tgt, _ = body_target(j, x, z, facing)
    pairs = sides_for(j, tgt, grips) if sides is None else [(sd, tgt(tuple(g))) for sd, g in zip(sides, grips)]
    for side, q in pairs:                                   # (sides: the hands named, so a held thing never
        if math.dist(j['sh' + side], q) > arm_len() * 1.001:
            raise ValueError(f'grip out of reach for the {side} hand: {math.dist(j["sh" + side], q):.0f} > {arm_len():.0f}')
        V.arm_to(j, side, q, 'down', 'fist')                    # elbows down, as a man holds a haft
        try:
            V.check_arm3(j, side)
        except V.F.FigureError:                                 # refused (folded across him): out to the side
            V.arm_to(j, side, q, MP.arm_to(j, side, q), 'fist')
    grip = {sd for sd, _ in pairs}
    wrap = centre is not None and math.dist(CAM.pos, centre) < math.dist(CAM.pos, (x, 1.35 * HEIGHT / 1.75, z)) - 0.15

    def with_arms(p, j2):
        # the prop in front of his arm: the kit then draws only the hand over it and never the arm (the pouring arm
        # vanished, 17 Dec), so the arm goes down first, the prop over it, the kit's hand on top
        if wrap:
            for sd in sorted(grip):
                V.arm(p, j2, sd, SP)
        draw(p, j2)
    with_arms.held = True
    j['props'] = [with_arms]
    j['grip'] = grip
    if wrap:
        j['wrap'] = set(grip)
    return j


def hand_to(j, side, w, x=TX, z=TZ, facing=FACE, shape='fist'):
    tgt, _ = body_target(j, x, z, facing)
    V.arm_to(j, side, tgt(w), 'down', shape)
    j.setdefault('hand', {})[side] = shape
    return j


# ---------------------------------------------------------------------------------------------- the desk top
def paper_pieces(cut):
    """The bill on the desk: one sheet, then two halves pushed a little apart by each chop."""
    cx, cz, w, h = 0.05, 3.12, 0.216, 0.279
    if cut == 0:
        return [[(cx - w / 2, cz - h / 2), (cx + w / 2, cz - h / 2), (cx + w / 2, cz + h / 2), (cx - w / 2, cz + h / 2)]]
    g = 0.012 * cut
    return [[(cx - w / 2 - g, cz - h / 2), (cx - g, cz - h / 2 + 0.01), (cx - g, cz + h / 2), (cx - w / 2 - g, cz + h / 2)],
            [(cx + g, cz - h / 2), (cx + w / 2 + g, cz - h / 2 - 0.01), (cx + w / 2 + g, cz + h / 2), (cx + g, cz + h / 2 + 0.01)]]


def draw_paper(d, cut=0, wet=None):
    for pc in paper_pieces(cut):
        q = [P((x, TOP + 0.002, z)) for x, z in pc]
        d.polygon(q, fill=PAPER)
        d.line(q + [q[0]], fill=INK, width=1)
        x0, z0 = pc[0]
        for k in range(4):                                  # a few lines of print
            zz = z0 + 0.04 + k * 0.05
            d.line([P((x0 + 0.02, TOP + 0.002, zz)), P((x0 + 0.09, TOP + 0.002, zz))], fill=(150, 150, 150), width=1)


def draw_gash(d, a, b, age):
    """Where the blade bit: a dark split in the top along the edge's line, its lips lighter (fresh wood)."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    along = unit(b - a)
    side = np.array([-along[2], 0.0, along[0]])
    w = 0.006
    q = [a - side * w, b - side * w, b + side * w, a + side * w]
    d.polygon([P(p) for p in [a - side * w * 2.2, b - side * w * 2.2, b + side * w * 2.2, a + side * w * 2.2]],
              fill=(184, 128, 78))
    d.polygon([P(p) for p in q], fill=WOOD_CUT)


# ---------------------------------------------------------------------------------------------- the axe
AXE_L = 0.86                       # a felling axe: 86 cm haft, the head about 18 cm along the blade


def axe_parts(butt, up, blade):
    """The axe as 3D polygons: haft from the butt along `up`; the head at the top, its edge pointing `blade`."""
    up, blade = unit(up), unit(blade)
    blade = unit(blade - up * float(np.dot(blade, up)))
    side = np.cross(up, blade)
    butt = np.asarray(butt, float)
    top = butt + up * AXE_L
    r = 0.017
    haft = []
    for s in (-1, 1):
        pass
    haft = [butt - blade * r, top - blade * r, top + blade * r, butt + blade * r]
    haft_side = [butt - side * r, top - side * r, top + side * r, butt + side * r]
    eye = top - up * 0.04
    th = 0.022                                              # the head's thickness at the eye; the edge is thin
    head = lambda s, t2: [eye + blade * 0.0 + up * 0.05 + side * s * t2, eye + blade * 0.06 + up * 0.04 + side * s * t2,
                          eye + blade * 0.17 + up * 0.11 + side * s * 0.002, eye + blade * 0.195 + up * 0.0 + side * s * 0.002,
                          eye + blade * 0.17 + up * -0.10 + side * s * 0.002, eye + blade * 0.06 + up * -0.04 + side * s * t2,
                          eye + up * -0.05 + side * s * t2, eye - blade * 0.05 + up * -0.04 + side * s * t2,
                          eye - blade * 0.05 + up * 0.04 + side * s * t2]
    edge = [eye + blade * 0.17 + up * 0.11, eye + blade * 0.195, eye + blade * 0.17 - up * 0.10]
    return dict(haft=haft, haft_side=haft_side, head=(head(-1, th), head(1, th)), edge=edge, side=side, top=top)


def draw_axe(img, parts, cut):
    d = ImageDraw.Draw(img)
    lw = lw_at(parts['top'])
    to_cam = unit(np.asarray(CAM.pos) - parts['top'])
    hs = [parts['haft'], parts['haft_side']]
    q = hull([P(p) for poly in hs for p in (clip_above(poly, TOP + 0.001) if cut else poly)])
    if len(q) >= 3:
        d.polygon(q, fill=HAFT)
        d.line(q + [q[0]], fill=INK, width=lw, joint='curve')
    a, b = parts['head']
    allp = [p for poly in (a, b) for p in (clip_above(poly, TOP + 0.001) if cut else poly)]
    if len(allp) >= 3:
        q = hull([P(p) for p in allp])
        d.polygon(q, fill=STEEL)
        near = a if np.dot(parts['side'], to_cam) < 0 else b
        poly3(d, near, STEEL_L, None, cut=cut)
        e = parts['edge']
        if cut:
            e = [p for p in e if p[1] >= TOP + 0.001] or []
        if len(e) >= 2:
            d.line([P(p) for p in e], fill=(240, 244, 248), width=max(1, lw))
        d.line(q + [q[0]], fill=INK, width=lw, joint='curve')


# the swing: (time, lower hand world point, haft direction angle in its plane), the plane turned so the axe comes from
# over his right shoulder down to the middle of the desk (seen a little from the side, so the head reads)
SWING_YAW = math.radians(40)


def swing_dir(phi):
    """The haft's direction at angle phi (0: straight up; 90: pointing at us; 180: straight down), its plane turned
    SWING_YAW about the vertical (so its top leans to screen left, his right, when raised)."""
    f = np.array([math.sin(SWING_YAW), 0.0, -math.cos(SWING_YAW)])   # forward in the plane (towards us, a little left)
    return unit(np.array([0, 1.0, 0]) * math.cos(math.radians(phi)) + f * math.sin(math.radians(phi)))


def local(facing, v, at=None):
    """A point or direction in his own frame (right, up, forward) put into the room."""
    f = unit((facing[0], 0.0, facing[1]))
    r = np.cross((0.0, 1.0, 0.0), f)
    w = r * v[0] + np.array([0, 1.0, 0]) * v[1] + f * v[2]
    return w if at is None else w + np.asarray(at, float)


def carry(x, facing):
    """Carrying the axe across his body (port arms): the haft's end by his right hip, the head up by his left
    shoulder, a hand's width out in front."""
    return local(facing, (0.24, 0.92, 0.38 + PUSH[0]), (x, 0.0, TZ)), unit(local(facing, (-0.5, 0.85, 0.05)))


PUSH = [0.0]                        # carried further out when the figure check refuses an elbow (mid-turn)


IMPACT = np.array([0.05, TOP, 3.14])            # where the edge bites (on the bill, half a metre in front of him)
_STRIKE = {}


def PHI():
    return strike_phi()


def strike_phi():
    """The haft's angle at the bite, by numbers: of every angle 100-175 degrees, the one that keeps both hands
    furthest inside their reach (the hands at 7 and 36 cm up the haft)."""
    if 'phi' not in _STRIKE:
        j = V.standing(SP)
        tgt, _ = body_target(j)
        best = None
        for phi in range(100, 176):
            butt, up = strike_pose(phi)
            pairs = sides_for(j, tgt, [butt + up * 0.07, butt + up * 0.36])
            worst = max(math.dist(j['sh' + sd], q) for sd, q in pairs) / arm_len()
            if best is None or worst < best[0]:
                best = (worst, phi)
        _STRIKE['phi'], _STRIKE['reach'] = best[1], best[0]
        if best[0] > REACH:
            raise ValueError(f'no haft angle reaches the bite: best {best[0]:.2f} of the arm at {best[1]} degrees')
    return _STRIKE['phi']


SIDE_B = np.array([-0.3, 1.42, TZ - 0.22])     # half way up: the haft upright beside his right shoulder
SIDE_U = unit((-0.15, 1.0, 0.25))
RAISED = {}
HEAD_TOP = 1.93                     # the top of his hair (1.90 m and a quiff)


def raised(i):
    """The top of raise i, by numbers: the haft's end over the middle of his head; of every haft angle (-85 to 0
    degrees, leaning back) and height, the one with both hands highest while inside REACH, so his arms frame his
    face and never cross it; each raise 4 cm lower than the last (he tires)."""
    if i not in RAISED:
        j = V.standing(SP)
        tgt, _ = body_target(j)
        best = None
        for phi in range(-85, 1, 5):
            up = swing_dir(phi)
            for y in np.arange(1.80, 2.25, 0.01):
                butt = np.array([0.0, y, TZ - 0.06])
                pairs = sides_for(j, tgt, [butt + up * 0.07, butt + up * 0.36])
                if max(math.dist(j['sh' + sd], q) for sd, q in pairs) > arm_len() * REACH:
                    continue
                low = min((butt + up * 0.07)[1], (butt + up * 0.36)[1])
                key = (round(low, 2), phi)
                if best is None or key > best[0]:
                    best = (key, butt, up, phi)
        (_, butt, up, phi) = best
        RAISED[i] = (butt - np.array([0, 0.04 * i, 0]), up, phi)
    return RAISED[i][0], RAISED[i][1]


def strike_pose(phi=None, bite=0.012):
    """The lower hand where the head's edge, at angle phi, touches IMPACT (bite metres into the wood)."""
    up = swing_dir(strike_phi() if phi is None else phi)
    blade = unit(np.cross(np.cross(up, np.array([0, -1.0, 0])), up))
    tip = IMPACT - np.array([0, bite, 0])
    # the edge's middle is top + blade*0.19 - up*0.04; top = butt + up*AXE_L
    butt = tip - blade * 0.19 + up * 0.04 - up * AXE_L
    return butt, up


def axe_frame(t):
    """The axe clip's state at time t: (his x, facing, j_full, j_plain, axe parts or None, cut?, flying axe)."""
    walk_end = 1.7
    x0 = -1.85
    chops = [2.3, 4.5, 6.8]                                 # each chop's start (the raise)
    RAISE, HOLD, DOWN, STUCK, FREE = 1.05, 0.25, 0.2, 0.55, 0.35
    throw0 = chops[-1] + RAISE + HOLD + DOWN + STUCK + FREE + 0.15
    tired = 0.0
    if t < walk_end:                                        # walking in from the left, the axe across his chest
        d = 1.85 * ease(t / walk_end) if t > walk_end - 0.4 else 1.85 * t / walk_end * 0.95
        x = x0 + min(1.85, (t / walk_end) * 1.85)
        j = moves.gait(SP, t, 'brisk') if t < walk_end - 0.15 else V.standing(SP)
        k = ease((t - (walk_end - 0.6)) / 0.6)
        fx = 1.0 - k
        facing = (fx + FACE[0] * k, -k - 0.0001)
        butt, up = carry(x, facing)
        blade = local(facing, (0.0, 0.3, 1.0))
        mode = 'carry'
    else:
        x, facing = TX, FACE
        j = V.standing(SP)
        mode = 'ready'
        k_ready = ease((t - walk_end) / 0.5)
        # ready: the axe held low in front, head up to his right
        r_butt, r_up = carry(TX, FACE)                      # ready: still across his body, as he carried it
        c_butt, c_up = carry(x, (0.0, -1.0))
        butt = c_butt + (r_butt - c_butt) * k_ready
        up = unit(c_up + (r_up - c_up) * k_ready)
        blade = None
        for i, c0 in enumerate(chops):
            tired = 0.4 + 0.25 * i
            s_butt, s_up = strike_pose()
            top_butt, top_up = raised(i)                    # feeble: each raise a little lower
            if t < c0:
                break
            u = t - c0
            if u < RAISE:                                   # the slow, wobbling raise
                k = ease(u / RAISE)
                wob = 0.03 * math.sin(u * 17) * k
                prev_b, prev_u = (r_butt, r_up) if i == 0 else strike_pose(PHI() - 30)
                if i:
                    prev_b = prev_b + np.array([0, 0.12, 0.05])
                side_b, side_u = SIDE_B - np.array([0, 0.03 * i, 0]), SIDE_U   # up past his right shoulder, not
                if k < 0.5:                                                    # in front of his face
                    w = ease(k / 0.5)
                    butt, up = prev_b + (side_b - prev_b) * w, unit(prev_u + (side_u - prev_u) * w)
                else:
                    w = ease((k - 0.5) / 0.5)
                    butt, up = side_b + (top_butt - side_b) * w, unit(side_u + (top_up - side_u) * w)
                butt = butt + np.array([wob, 0, 0])
                up = unit(up + np.array([wob * 2, 0, 0]))
                mode = 'raise'
            elif u < RAISE + HOLD:                          # the totter at the top
                w = (u - RAISE) / HOLD
                butt = top_butt + np.array([0.025 * math.sin(w * 9), 0, 0])
                up = unit(top_up + np.array([0.06 * math.sin(w * 9), 0, 0]))
                mode = 'top'
            elif u < RAISE + HOLD + DOWN:                   # the swing: falling faster and faster (weight)
                w = (u - RAISE - HOLD) / DOWN
                k = w * w
                phi = RAISED[i][2] + (PHI() - RAISED[i][2]) * k
                up = unit(top_up + (s_up - top_up) * k)     # the haft turns; the hands' middle moves straight
                m0, m1 = top_butt + top_up * 0.215, s_butt + s_up * 0.215
                bow = np.array([-0.17, 0.0, 0.0]) * math.sin(math.pi * k)   # past his right cheek, not his face
                butt = m0 + (m1 - m0) * k + bow - up * 0.215
                mode = 'down'
            elif u < RAISE + HOLD + DOWN + STUCK:           # stuck in the desk, a little bounce on the haft
                w = (u - RAISE - HOLD - DOWN)
                q = 0.02 * math.exp(-w * 14) * math.sin(w * 40)
                butt, up = strike_pose(PHI() + q * 60)
                mode = 'stuck'
            elif u < RAISE + HOLD + DOWN + STUCK + FREE:    # wrenched free: a tug back and up
                w = (u - RAISE - HOLD - DOWN - STUCK) / FREE
                butt, up = strike_pose(PHI() - 30 * ease(w))
                butt = butt + np.array([0, 0.12, 0.05]) * ease(w)
                mode = 'free'
            else:
                butt, up = strike_pose(PHI() - 30)
                butt = butt + np.array([0, 0.12, 0.05])
                mode = 'after'
        if t >= throw0:                                     # the toss: one hand, down to the floor at his right
            u = t - throw0
            s_butt, s_up = strike_pose(PHI() - 30)
            s_butt = s_butt + np.array([0, 0.12, 0.05])
            if u < THROW_WIND:
                k = ease(u / THROW_WIND)
                butt, up = s_butt + (REL_B - s_butt) * k, unit(s_up + (REL_U - s_up) * k)
                mode = 'throw'
            else:
                mode = 'thrown'
    j = breathe(j, t, tired if t > walk_end else 0.0)
    plain = copy_j(j)
    cut = False
    fly = None
    if mode == 'thrown':
        fly = thrown_axe(t - throw0 - THROW_WIND)
        parts = None
    else:
        if blade is None:
            blade = np.cross(np.cross(up, np.array([0, -1.0, 0])), up) if mode in ('down', 'stuck', 'free', 'after') \
                else unit(np.array([0, 0, -1.0]) + np.array([0.0, 0.0, 0.0]))
            if mode in ('raise', 'top', 'ready', 'throw'):
                blade = unit(np.cross(up, np.array([math.cos(SWING_YAW), 0, math.sin(SWING_YAW)])))
                if blade[2] > 0:
                    blade = -blade
        parts = axe_parts(butt, up, blade)
        cut = mode in ('stuck', 'down', 'free') and over_top(parts['top'])
        if mode != 'stuck':
            butt = in_reach(j, butt, up, x, facing, mode == 'throw')
        grips = [tuple(butt + unit(up) * 0.07), tuple(butt + unit(up) * 0.36)]

        def draw(p, j2, parts=parts, cut=cut):
            draw_axe(_TARGET[0], parts, cut)
        hold_sides(j, grips[1:] if mode == 'throw' else grips, draw, x, TZ, facing, centre=tuple(butt + unit(up) * 0.4))
    gashes = []
    for i, c0 in enumerate(chops):
        hit = c0 + RAISE + HOLD + DOWN
        if t >= hit:
            butt_s, up_s = strike_pose()
            pp = axe_parts(butt_s, up_s, np.cross(np.cross(up_s, np.array([0, -1.0, 0])), up_s))
            e0, e1 = pp['edge'][0], pp['edge'][2]
            a = np.array([e0[0], TOP + 0.001, e0[2]])
            b = np.array([e1[0], TOP + 0.001, e1[2]])
            mid = (a + b) / 2
            dirn = unit(b - a)
            half = 0.095
            off = np.array([0.018 * (i - 1), 0, 0.03 * (i - 1)])
            gashes.append((mid - dirn * half + off, mid + dirn * half + off))
    shake = 0.0
    for c0 in chops:
        hit = c0 + RAISE + HOLD + DOWN
        if 0 <= t - hit < 0.25:
            shake = 6 * math.exp(-(t - hit) * 18) * math.sin((t - hit) * 70)
    return dict(x=x, facing=facing, j=j, plain=plain, fly=fly, gashes=gashes,
                cut=sum(1 for c0 in chops if t >= c0 + RAISE + HOLD + DOWN), shake=shake)


_TARGET = [None]

THROW_WIND = 0.32
REL_B, REL_U = np.array([-0.42, 1.22, TZ - 0.2]), unit((-0.85, 0.45, -0.15))   # let go here, the haft this way
LAND = np.array([-1.2, 0.0, 3.15])             # where the head comes down: the floor just past the desk's end
FLIGHT = 0.42


def thrown_axe(u):
    """The axe after he lets go: its middle on a falling arc (9.8 m/s2) from his hand to the floor, turning over once
    head first; it lands flat, skids a little and stops."""
    c0 = REL_B + REL_U * 0.45
    c1 = LAND + np.array([0.25, 0.03, 0.0])
    v = (c1 - c0) / FLIGHT
    v[1] = (c1[1] - c0[1] + 0.5 * G * FLIGHT ** 2) / FLIGHT
    a0 = math.atan2(REL_U[1], REL_U[0])
    a1 = math.pi + 0.15                                   # lying on the floor, head to the left
    if u < FLIGHT:
        c = c0 + v * u + np.array([0, -0.5 * G * u * u, 0])
        a = a0 + (a1 - a0) * (u / FLIGHT)
        upv = unit((math.cos(a), math.sin(a), -0.12))
        return axe_parts(c - upv * 0.45, upv, (0.0, -math.cos(a), math.sin(a) * 0.0 - 0.3))
    w = u - FLIGHT
    skid = 0.08 * (1 - math.exp(-w * 9))
    hop = 0.03 * abs(math.sin(w * 18)) * math.exp(-w * 12)
    c = c1 + np.array([-skid, hop, 0])
    upv = unit((math.cos(a1), math.sin(a1), -0.12))
    return axe_parts(c - upv * 0.45, upv, (0.0, 0.0, -1.0))         # lying flat: the edge towards us


def render_axe(t):
    for k in range(8):                                      # a pose the figure check refuses: carried further out
        PUSH[0] = 0.03 * k
        st = axe_frame(t)
        img = room()
        d = ImageDraw.Draw(img)
        draw_paper(d, st['cut'])
        for a, b in st['gashes']:
            draw_gash(d, a, b, t)
        try:
            _person_with_prop(img, st, t)
            break
        except V.F.FigureError:
            if k == 7:
                raise
        finally:
            PUSH[0] = 0.0
    if st['fly'] is not None:                               # the thrown axe: behind the desk's front if behind it
        fl = Image.new('RGBA', img.size, (0, 0, 0, 0))
        draw_axe(fl, st['fly'], False)
        a = np.asarray(fl).copy()
        if st['fly']['top'][2] > DZ0 - 0.05:
            a[..., 3] = np.where(_ROOM['desk'], 0, a[..., 3])
        img.alpha_composite(Image.fromarray(a))
    return _shake(img, st['shake'])


def _person_with_prop(img, st, t):
    A = Image.new('RGBA', img.size, (0, 0, 0, 0))
    _TARGET[0] = A
    lying.stand(A, CAM, SP, st['x'], TZ, st['facing'], st['j'], t, height=HEIGHT, head_facing=(0.25, -1.0),
                shadow_alpha=0)
    Bp = Image.new('RGBA', img.size, (0, 0, 0, 0))
    _TARGET[0] = Bp
    lying.stand(Bp, CAM, SP, st['x'], TZ, st['facing'], st['plain'], t, height=HEIGHT, head_facing=(0.25, -1.0),
                shadow_alpha=0)
    a, b = np.asarray(A), np.asarray(Bp)
    on = a[..., 3] > 0
    arms = on & ((np.abs(a.astype(int) - b.astype(int)).sum(-1) > 6) | (b[..., 3] == 0))
    show = on & ((~_ROOM['desk']) | (arms & ~_ROOM['front']))
    a = a.copy()
    a[..., 3] = np.where(show, a[..., 3], 0)
    img.alpha_composite(Image.fromarray(a))


def _shake(img, dy):
    if abs(dy) < 0.5:
        return img
    out = Image.new('RGBA', img.size, (0, 0, 0, 255))
    out.paste(img, (0, int(round(dy))))
    if dy > 0:
        out.paste(img.crop((0, 0, img.size[0], int(dy) + 1)), (0, 0))
    return out



# ---------------------------------------------------------------------------------------------- the kerosene
BLUE, BLUE_D, BLUE_L = (40, 96, 176), (28, 64, 128), (92, 144, 214)
KERO = (238, 224, 150)                    # kerosene: pale straw, nearly clear
WET_WOOD, WET_PAPER = (66, 36, 18), (206, 204, 186)
BOT = dict(r=0.052, body=0.19, shoulder=0.245, neck_r=0.017, mouth=0.30)   # a 1.5 litre jug, metres
GRIP_AT = 0.10                            # the hand round the body this far up from the base


def ring(c, a, r, n=16):
    a = unit(a)
    u = unit(np.cross(a, (0.0, 0.0, 1.0)) if abs(a[2]) < 0.9 else np.cross(a, (1.0, 0.0, 0.0)))
    v = np.cross(a, u)
    return [c + (u * math.cos(t) + v * math.sin(t)) * r for t in np.linspace(0, 2 * math.pi, n, endpoint=False)]


def draw_bottle(img, base, a):
    d = ImageDraw.Draw(img)
    a = unit(a)
    base = np.asarray(base, float)
    lw = lw_at(base)
    at = lambda h: base + a * h
    body = ring(at(0.0), a, BOT['r']) + ring(at(BOT['body']), a, BOT['r']) + ring(at(BOT['shoulder']), a, BOT['neck_r'])
    neck = ring(at(BOT['shoulder'] - 0.01), a, BOT['neck_r']) + ring(at(BOT['mouth']), a, BOT['neck_r'])
    for pts, col in ((body, BLUE), (neck, BLUE_D)):
        q = hull([P(p) for p in pts])
        d.polygon(q, fill=col)
        d.line(q + [q[0]], fill=INK, width=lw, joint='curve')
    q = hull([P(p) for p in ring(at(0.06), a, BOT['r'] * 1.01) + ring(at(0.14), a, BOT['r'] * 1.01)])
    d.polygon(q, fill=(244, 240, 228))                     # the label: white, a red band
    d.line(q + [q[0]], fill=INK, width=max(1, lw - 1), joint='curve')
    q = hull([P(p) for p in ring(at(0.09), a, BOT['r'] * 1.02) + ring(at(0.11), a, BOT['r'] * 1.02)])
    d.polygon(q, fill=RED)
    m = [P(p) for p in ring(at(BOT['mouth']), a, BOT['neck_r'], 12)]
    if np.dot(a, unit(np.asarray(CAM.pos) - at(BOT['mouth']))) > 0.1:   # the open mouth, if it faces us
        d.polygon(m, fill=(30, 26, 20))


# the pour: keys (time, hand world point, tilt degrees from upright towards screen right)
POUR_KEYS = [(0.0, (-0.32, 1.02, TZ - 0.32), 0), (0.5, (-0.32, 1.02, TZ - 0.32), 0),
             (1.3, (-0.22, 1.16, 3.22), 8), (1.9, (-0.22, 1.18, 3.2), 128), (2.7, (-0.1, 1.16, 3.24), 132),
             (3.5, (-0.3, 1.14, 3.18), 134), (4.3, (-0.12, 1.16, 3.22), 130), (4.8, (-0.16, 1.18, 3.24), 6),
             (5.6, (-0.32, 1.02, TZ - 0.32), 0), (7.0, (-0.32, 1.02, TZ - 0.32), 0)]
POUR_HAND = 'L'                            # the bottle stays in one hand (it swapped hands crossing his middle)
FLOW_AT = 100.0                            # degrees of tilt at which it starts to run
EXIT = 0.55                                # m/s out of the mouth


def pour_state(t):
    for (t0, h0, a0), (t1, h1, a1) in zip(POUR_KEYS, POUR_KEYS[1:]):
        if t <= t1:
            k = ease((t - t0) / max(1e-6, t1 - t0))
            return np.array(lerp(h0, h1, k)), a0 + (a1 - a0) * k
    return np.array(POUR_KEYS[-1][1]), POUR_KEYS[-1][2]


def bottle_at(t):
    """(base, axis) of the bottle: the grip in the hand, tipped about the hand towards screen right (a little to us)."""
    hand, tilt = pour_state(t)
    r = math.radians(tilt)
    a = unit((math.sin(r), math.cos(r), -0.18 * math.sin(r)))
    return hand - a * GRIP_AT, a


def mouth_at(t):
    b, a = bottle_at(t)
    return b + a * BOT['mouth'], a


def drops(t, dt=1.0 / 120):
    """Every drop let out so far: (time out, where it is now or None, where and when it landed or None). A drop
    leaves the mouth along the bottle at EXIT m/s plus the hand's own speed, then falls (9.8 m/s2) until it meets
    the desk top."""
    out = []
    te = 0.0
    while te <= t:
        m, a = mouth_at(te)
        tilt = pour_state(te)[1]
        if tilt >= FLOW_AT:
            m2, _ = mouth_at(te + 0.02)
            v = a * EXIT * min(1.0, (tilt - FLOW_AT) / 15 + 0.3) + (m2 - m) / 0.02
            # landing time on the top: y(s) = m.y + v.y s - g/2 s^2 = TOP
            A, Bq, C = -0.5 * G, v[1], m[1] - (TOP + 0.002)
            s_land = (-Bq - math.sqrt(Bq * Bq - 4 * A * C)) / (2 * A)
            age = t - te
            land = m + v * s_land + np.array([0, -0.5 * G * s_land ** 2, 0])
            if age >= s_land:
                out.append((te, None, (land, te + s_land)))
            else:
                out.append((te, m + v * age + np.array([0, -0.5 * G * age ** 2, 0]), None))
        te += dt
    return out


def on_paper(x, z):
    return any(_inside((x, z), pc) for pc in paper_pieces(0))


def _inside(pt, poly):
    x, y = pt
    c = False
    for (x1, y1), (x2, y2) in zip(poly, poly[1:] + poly[:1]):
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1:
            c = not c
    return c


def wet_disks(t, landed):
    """The wet patch: each landed drop a disk that spreads (fast, then slower) to about 6 cm across."""
    out = []
    for (w, tl) in landed:
        age = max(0.0, t - tl)
        out.append((w, 0.012 + 0.032 * math.sqrt(min(age, 1.6) / 1.6)))
    return out


def draw_wet(img, disks, col_wood=WET_WOOD, col_paper=WET_PAPER):
    if not disks:
        return
    m = Image.new('L', img.size, 0)
    dm = ImageDraw.Draw(m)
    for w, r in disks:
        dm.polygon([P((w[0] + r * math.cos(u), TOP + 0.003, w[2] + r * math.sin(u))) for u in np.linspace(0, 6.28, 14)],
                   fill=255)
    paper = Image.new('L', img.size, 0)
    dp = ImageDraw.Draw(paper)
    for pc in paper_pieces(0):
        dp.polygon([P((x, TOP + 0.002, z)) for x, z in pc], fill=255)
    mm = np.asarray(m) > 0
    pp = np.asarray(paper) > 0
    a = np.asarray(img).copy()
    a[mm & ~pp, :3] = col_wood
    a[mm & pp, :3] = col_paper
    edge = mm & ~(np.asarray(m.filter(ImageFilter.MinFilter(3))) > 0)
    a[edge, :3] = (40, 22, 12)
    img.paste(Image.fromarray(a))


def draw_stream(img, flying):
    """The falling kerosene: one line through the drops in the air, in order (a break where the flow stopped)."""
    d = ImageDraw.Draw(img)
    runs, cur, last = [], [], None
    for te, w in flying:
        if last is not None and te - last > 0.02:
            runs.append(cur)
            cur = []
        cur.append(w)
        last = te
    if cur:
        runs.append(cur)
    for run in runs:
        if len(run) < 2:
            continue
        q = [P(w) for w in reversed(run)]
        wd = max(2, int(0.011 * ppm(run[0])))
        d.line(q, fill=INK, width=wd + 2, joint='curve')
        d.line(q, fill=KERO, width=wd, joint='curve')


def pour_frame(t):
    j = V.standing(SP)
    j = breathe(j, t, 0.15)
    plain = copy_j(j)
    base, a = bottle_at(t)

    def draw(p, j2, base=base, a=a):
        draw_bottle(_TARGET[0], base, a)
    hold_sides(j, [base + a * GRIP_AT], draw, TX, TZ, FACE, centre=tuple(base + a * 0.15), sides=[POUR_HAND])
    return dict(x=TX, facing=FACE, j=j, plain=plain)


def render_pour(t):
    img = room()
    d = ImageDraw.Draw(img)
    draw_paper(d, 0)
    ds = drops(t)
    landed = [x[2] for x in ds if x[2] is not None]
    draw_wet(img, wet_disks(t, landed))
    _person_with_prop(img, pour_frame(t), t)
    draw_stream(img, [(te, w) for te, w, l in ds if w is not None])
    return img



# ---------------------------------------------------------------------------------------------- the match
BOX = (0.11, 0.065, 0.022)                  # a kitchen matchbox: 110 x 65 x 22 mm (a pocket one is 10 px on a phone)
BOX_COL, BOX_TOP, STRIKER = (226, 196, 60), (200, 40, 30), (92, 52, 30)
MATCH_L = 0.078                             # a kitchen match, held by its end so the head clears his fist
SPREAD = 0.7                                # m/s: how fast flame runs across kerosene
T_STRIKE, T_DROP = 1.62, 3.1


def mkeys(keys, t):
    for (t0, a), (t1, b) in zip(keys, keys[1:]):
        if t <= t1:
            return np.array(lerp(a, b, ease((t - t0) / max(1e-6, t1 - t0))))
    return np.array(keys[-1][1])


POCKET = (0.25, 1.0, TZ - 0.2)
BOX_KEYS = [(0.0, POCKET), (0.45, POCKET), (0.95, (0.09, 1.2, 3.3)), (2.75, (0.09, 1.2, 3.3)), (3.2, POCKET),
            (9.0, POCKET)]
MHAND_KEYS = [(0.0, (-0.12, 1.06, TZ - 0.3)), (0.9, (-0.12, 1.06, TZ - 0.3)), (1.15, (0.035, 1.2, 3.29)),
              (1.3, (0.035, 1.2, 3.29)), (1.5, (0.02, 1.2, 3.275)), (T_STRIKE, (0.17, 1.2, 3.275)),
              (2.0, (0.02, 1.33, 3.3)), (2.7, (0.0, 1.34, 3.3)), (T_DROP, (-0.04, 1.12, 3.16)),
              (3.5, (-0.12, 1.06, TZ - 0.3)), (9.0, (-0.12, 1.06, TZ - 0.3))]


def box_at(t):
    return mkeys(BOX_KEYS, t) if t >= 0.45 else None


def match_at(t):
    """(head point, direction from the head to the end held) or None; after the drop it falls (9.8 m/s2), turning."""
    if t < 1.15:
        return None
    if t < T_DROP:
        h = mkeys(MHAND_KEYS, t)
        d = unit((-0.35, -0.75, 0.1))
        return h - d * (MATCH_L - 0.008), d, False
    h0 = mkeys(MHAND_KEYS, T_DROP)
    head0 = h0 - unit((-0.35, -0.75, 0.1)) * (MATCH_L - 0.008)
    u = t - T_DROP
    fall = math.sqrt(2 * (head0[1] - TOP - 0.004) / G)
    if u < fall:
        a = -1.1 - 5.0 * u
        return head0 + np.array([0.02 * u, -0.5 * G * u * u, -0.03 * u]), unit((math.cos(a), math.sin(a), 0.1)), True
    a = -1.1 - 5.0 * fall
    land = head0 + np.array([0.02 * fall, -0.5 * G * fall ** 2, -0.03 * fall])
    land[1] = TOP + 0.004
    return land, unit((math.cos(a), 0.0, math.sin(a))), True


def landed_match():
    u = math.sqrt(2 * ((mkeys(MHAND_KEYS, T_DROP) - unit((-0.35, -0.75, 0.1)) * (MATCH_L - 0.008))[1] - TOP - 0.004) / G)
    return T_DROP + u, match_at(T_DROP + u + 0.01)[0]


def draw_box(img, c):
    d = ImageDraw.Draw(img)
    w, h, dd = BOX[0] / 2, BOX[1] / 2, BOX[2] / 2
    c = np.asarray(c, float)
    to_cam = unit(np.asarray(CAM.pos) - c)
    faces = [((0, 0, -1), [(-w, -h, -dd), (w, -h, -dd), (w, h, -dd), (-w, h, -dd)], BOX_TOP),
             ((0, 1, 0), [(-w, h, -dd), (w, h, -dd), (w, h, dd), (-w, h, dd)], BOX_COL),
             ((1, 0, 0), [(w, -h, -dd), (w, h, -dd), (w, h, dd), (w, -h, dd)], STRIKER),
             ((-1, 0, 0), [(-w, -h, -dd), (-w, h, -dd), (-w, h, dd), (-w, -h, dd)], STRIKER),
             ((0, -1, 0), [(-w, -h, -dd), (w, -h, -dd), (w, -h, dd), (-w, -h, dd)], BOX_COL)]
    lw = max(1, lw_at(c) - 1)
    for n, pts, col in faces:
        if np.dot(n, to_cam) > 0:
            q = [P(c + np.array(p)) for p in pts]
            d.polygon(q, fill=col)
            d.line(q + [q[0]], fill=INK, width=lw)
    q = [P(c + np.array(p)) for p in [(-w * 0.6, -h * 0.5, -dd - 0.001), (w * 0.6, -h * 0.5, -dd - 0.001),
                                       (w * 0.6, h * 0.5, -dd - 0.001), (-w * 0.6, h * 0.5, -dd - 0.001)]]
    d.polygon(q, fill=BOX_COL)                              # the label on its face


def draw_flame(img, at, size, t, seed=1, lean=(0.0, 1.0)):
    """A match flame: a teardrop standing up from `at`, orange with a yellow heart, flickering."""
    d = ImageDraw.Draw(img)
    x, y = P(at)
    k = ppm(at) * size
    rng = np.random.default_rng(seed * 31 + int(t * 24))
    fl = rng.uniform(0.85, 1.15)
    for col, sc in (((236, 110, 30), 1.0), ((252, 214, 80), 0.55)):
        r = k * 0.45 * sc
        top = (x + lean[0] * k * 0.3 + rng.uniform(-0.15, 0.15) * r, y - k * 1.6 * sc * fl)
        pts = [(x + r * math.cos(u), y + r * math.sin(u)) for u in np.linspace(0, math.pi, 9)] + [(x - r, y), top]
        d.polygon(pts, fill=col)
        if sc == 1.0:
            d.line(pts + [pts[0]], fill=INK, width=1, joint='curve')


def draw_match(img, head, dirn, lit, t):
    d = ImageDraw.Draw(img)
    end = head + dirn * MATCH_L
    lw = max(2, int(0.0035 * ppm(head)))
    d.line([P(head), P(end)], fill=INK, width=lw + 2)
    d.line([P(head), P(end)], fill=(230, 206, 160), width=lw)
    x, y = P(head)
    r = max(2.0, 0.0045 * ppm(head))
    d.ellipse((x - r, y - r, x + r, y + r), fill=(150, 30, 24) if not lit else (60, 30, 24), outline=INK)


def match_lit(t):
    return t >= T_STRIKE


def wet_now():
    """The desk as the pour left it: the drops' disks, fully spread."""
    if 'wet' not in _ROOM:
        landed = [x[2] for x in drops(7.0) if x[2] is not None]
        _ROOM['wet'] = wet_disks(99.0, landed)
    return _ROOM['wet']


def fire_cells(t):
    """The kerosene alight: the wet patch in 6 cm cells; each catches when the flame front (running out from where
    the match landed at SPREAD m/s) reaches it, then its flames grow to their height over about half a second."""
    t_land, at = landed_match()
    if t < t_land:
        return []
    cells = {}
    for w, r in wet_now():
        key = (round(w[0] / 0.06), round(w[2] / 0.06))
        cells.setdefault(key, []).append(w)
    out = []
    for key, ws in cells.items():
        c = np.mean(ws, 0)
        t_on = t_land + math.dist((c[0], c[2]), (at[0], at[2])) / SPREAD
        age = t - t_on
        if age <= 0:
            continue
        r2 = np.random.default_rng(abs(key[0] * 977 + key[1] * 31))
        hmax = 0.3 * r2.uniform(0.7, 1.25) * min(1.0, 0.5 + 0.2 * len(ws))
        h = hmax * (1 - math.exp(-age * 4.0)) + (0.12 * math.exp(-age * 6) if age < 0.4 else 0)
        out.append((c, h, int(r2.integers(1, 9999))))
    return out


def draw_fire(img, cells, t):
    d = ImageDraw.Draw(img)
    for c, h, seed in sorted(cells, key=lambda x: -x[0][2]):      # far first
        x, y = P((c[0], TOP, c[2]))
        k = ppm((c[0], TOP, c[2]))
        flames(d, x, y, 0.09 * k, h * k, t, seed, n=3, lw=max(1, lw_at(c) - 1))


def match_frame(t):
    j = V.standing(SP)
    j = breathe(j, t, 0.1)
    plain = copy_j(j)
    box = box_at(t)
    m = match_at(t)
    grips = []
    if box is not None:
        grips.append(box)
    if t >= 0.9 and t < T_DROP + 0.05:
        grips.append(mkeys(MHAND_KEYS, t))

    def draw(p, j2, box=box, m=m):
        if box is not None:
            draw_box(_TARGET[0], box)
        if m is not None and not m[2]:
            draw_match(_TARGET[0], m[0], m[1], match_lit(t), t)
            if match_lit(t):
                flare = max(0.0, 1 - (t - T_STRIKE) / 0.18)
                draw_flame(_TARGET[0], m[0], 0.026 + 0.03 * flare, t, lean=(0.0, 1.0))
    if grips:
        hold_sides(j, grips, draw, TX, TZ, FACE, centre=tuple(np.mean(grips, 0)))
    return dict(x=TX, facing=FACE, j=j, plain=plain)


def render_match(t):
    img = room()
    d = ImageDraw.Draw(img)
    draw_paper(d, 0)
    draw_wet(img, wet_now())
    _person_with_prop(img, match_frame(t), t)
    m = match_at(t)
    if m is not None and m[2]:                              # falling or lying on the desk, still alight
        draw_match(img, m[0], m[1], True, t)
        draw_flame(img, m[0], 0.026, t)
    if T_STRIKE <= t < T_STRIKE + 0.12:                     # the strike's sparks
        h = mkeys(MHAND_KEYS, T_STRIKE) - unit((-0.35, -0.75, 0.1)) * (MATCH_L - 0.008)
        dd = ImageDraw.Draw(img)
        rng = np.random.default_rng(int(t * 48))
        for _ in range(6):
            v = np.array([rng.uniform(-0.6, 0.6), rng.uniform(0.0, 0.8), 0.0])
            u = t - T_STRIKE + 0.02
            q = h + v * u + np.array([0, -0.5 * G * u * u, 0])
            x, y = P(q)
            dd.ellipse((x - 2, y - 2, x + 2, y + 2), fill=(252, 200, 60), outline=INK)
    cells = fire_cells(t)
    if cells:
        draw_fire(img, cells, t)
        glow = min(0.07, 0.006 * len(cells)) * (0.85 + 0.15 * math.sin(t * 23))   # warm light, flickering
        tint = Image.new('RGBA', img.size, (255, 176, 90, int(255 * glow)))
        img.alpha_composite(tint)
    return img


# ---------------------------------------------------------------------------------------------- output
def clip(render, dur, out, fps=FPS, size=(540, 960)):
    tmp = tempfile.mkdtemp(prefix='vetoed-practice-')
    n = int(round(dur * fps))
    for i in range(n):
        render(i / fps).convert('RGB').resize(size, Image.LANCZOS).save(f'{tmp}/{i:04d}.png')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(fps), '-i', f'{tmp}/%04d.png',
                    '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '22', out], check=True)
    return out


RENDERS = {'axe': (render_axe, 11.2), 'pour': (render_pour, 7.0), 'match': (render_match, 7.0)}


if __name__ == '__main__':
    room()
    which = sys.argv[1]
    if which == 'still':
        f, _ = RENDERS[sys.argv[2]]
        f(float(sys.argv[3])).convert('RGB').save(sys.argv[4])
    else:
        f, dur = RENDERS[which]
        print(clip(f, dur, sys.argv[2]))
