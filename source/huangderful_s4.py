#!/usr/bin/env python3
"""huangderful_s4: Huang-derful shot 4 (voice 23.6-27.5 s; note 37, Sam's Y Y, 5 Dec): the cut to Mid-Terminal's Oval
Office. Trump seated at the Resolute desk, stacks of cash all about the room, looking round at it in awe, wonder and
Christmas joy; Jensen perched on the desk's corner, legs swinging, singing his held "year" (to 26.4 s) to the lens;
it ends on Trump's loving look at Jensen (to about 27.5 s).
The perch is the practice Sam passed (notes/learn/perch/practice.py, Y with note 38, 5 Dec).

MAP
  CASH ............. the stacks (x, z, columns across, rows deep, layers, turn, on): on the floor, the desk, the tables
  cash_parts() ..... one stack of banded bundles (the new prop): a block of green notes, a paper band round each
  cash_items() ..... every stack as a set item (reference point, draw) for the set's far-to-near order
  JENSEN ........... where he perches (hip mark on the desk top, facing) and perch_faults(): hips on the top, knees
                     and feet clear of the desk (the contact check, rule 98's kind)
  jensen_item() .... Jensen drawn through the set's camera (the practice's joints; the set draws the desk)
  trump_item() ..... Trump seated behind the desk (put_seated's way): his look round and his face at t
  cam4() ........... the shot's camera
  frame() .......... the whole picture at t

    python3 source/huangderful_s4.py still OUT.png [T]       one frame (default 24.5 s)
"""
import math
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', 'notes', 'learn', 'perch'))
import huangderful as HD          # noqa: E402  the cast, the voice (mouths), the house pen
import practice as PR             # noqa: E402  the perch Sam passed
import midterminal_set as MS      # noqa: E402  the Oval Office
import midterminal_cast as MC     # noqa: E402  Trump
import sets as S                  # noqa: E402
from sets import obox, draw_parts, dk, lt    # noqa: E402
from ed import INK                # noqa: E402
from PIL import Image             # noqa: E402

V = HD.V
T4, HELD, END4 = 23.6, 26.4, 27.5
M = V.M_PER_UNIT

# ------------------------------------------------------------------------------------------------ cash (new prop)
NOTE = (0.156, 0.012, 0.066)        # a bundle of 100 notes: 156 x 66 mm, about 12 mm thick (metres)
GREEN, GREEN_D, GREEN_L = (150, 178, 130), (112, 140, 96), (184, 206, 160)
BAND = (236, 214, 150)              # the paper band round each bundle

# (x, z, across, deep, layers, turn degrees, height it stands on): random-looking, placed by hand clear of the people
# and the line from the lens to Jensen (Sam: "large stacks of cash all around him", "random stacks of cash all about
# the space")
CASH = [
    (0.45, 3.0, 3, 2, 16, 8, 0.76), (0.78, 2.92, 2, 2, 10, -14, 0.76), (0.2, 3.12, 2, 1, 6, 25, 0.76),   # on the desk
    (-0.25, 3.1, 2, 1, 9, -10, 0.76),
    (1.25, 3.25, 4, 3, 30, 5, 0.0), (1.3, 2.7, 3, 2, 22, -20, 0.0), (-1.3, 3.4, 3, 3, 26, 12, 0.0),   # by the desk
    (0.9, 4.0, 3, 2, 34, 0, 0.0), (-0.8, 4.05, 3, 2, 28, -8, 0.0),                                    # behind Trump
    (1.9, 2.0, 4, 3, 18, 30, 0.0), (-2.1, 2.2, 3, 3, 24, -25, 0.0), (2.3, 3.1, 3, 2, 40, 15, 0.0),
    (-2.4, 3.3, 4, 2, 36, 40, 0.0), (0.0, -2.7, 3, 2, 8, 10, 0.4),                                     # coffee table
    (1.6, 1.2, 2, 2, 12, -35, 0.0), (-1.7, 1.0, 3, 2, 14, 20, 0.0), (0.05, 4.7, 4, 2, 10, 0, 0.75),  # credenza
    (0.25, 2.15, 3, 2, 14, 18, 0.0), (0.5, 1.35, 2, 2, 20, -12, 0.0), (-0.15, 1.05, 3, 1, 6, 40, 0.0),  # the floor
    (0.85, 1.95, 2, 2, 7, -6, 0.46), (-0.85, 1.95, 2, 1, 5, 15, 0.46),                                 # on the chairs
]


def cash_parts(x, z, across, deep, layers, turn, on=0.0):
    """A stack of banded bundles: one block (green notes, the long sides showing the bundles' edges) with each
    bundle's paper band; the top bundles' faces lighter with a darker oval (the note's portrait), no lettering."""
    w, h, d = NOTE[0] * across, NOTE[1] * layers, NOTE[2] * deep * 2.2     # bundles side by side, lying flat
    at = MS._at(x, z, turn)

    def side(axis):
        def draw(img, cm, p):
            n = across if axis == 'x' else deep
            for k in range(n):                                  # each column's paper band, top to bottom
                u = (-0.5 + (k + 0.5) / n)
                bw = 0.022
                if axis == 'x':
                    pts = [at(u * w - bw, on, d / 2 + 0.001), at(u * w + bw, on, d / 2 + 0.001),
                           at(u * w + bw, on + h, d / 2 + 0.001), at(u * w - bw, on + h, d / 2 + 0.001)]
                else:
                    pts = [at(w / 2 + 0.001, on, u * d - bw), at(w / 2 + 0.001, on, u * d + bw),
                           at(w / 2 + 0.001, on + h, u * d + bw), at(w / 2 + 0.001, on + h, u * d - bw)]
                cm.poly(p, pts, BAND, INK, 1.0)
            for k in range(1, layers, max(1, layers // 6)):    # the layers of bundles
                y = on + NOTE[1] * k
                ends = ((-w / 2, d / 2 + 0.001), (w / 2, d / 2 + 0.001)) if axis == 'x' else \
                    ((w / 2 + 0.001, -d / 2), (w / 2 + 0.001, d / 2))
                cm.line(p, [at(ends[0][0], y, ends[0][1]), at(ends[1][0], y, ends[1][1])], GREEN_D, 1.0)
        return draw

    def top(img, cm, p):
        for i in range(across):
            for k in range(deep * 2):
                cx = -w / 2 + NOTE[0] * (i + 0.5)
                cz = -d / 2 + d / (deep * 2) * (k + 0.5)
                rx, rz = NOTE[0] * 0.16, NOTE[2] * 0.3
                cm.poly(p, [at(cx + rx * math.cos(a), on + h + 0.001, cz + rz * math.sin(a))
                            for a in [j * math.pi / 6 for j in range(12)]], GREEN_D, None, 0)
                cm.poly(p, [at(cx - 0.012, on + h + 0.001, cz - d / (deep * 4)), at(cx + 0.012, on + h + 0.001,
                            cz - d / (deep * 4)), at(cx + 0.012, on + h + 0.001, cz + d / (deep * 4)),
                            at(cx - 0.012, on + h + 0.001, cz + d / (deep * 4))], BAND, None, 0)
    return [obox(at(0, on, 0), (w, h, d), turn, {'all': GREEN, 'top': GREEN_L, 'front': GREEN, 'right': GREEN_D,
                                                 'left': GREEN_D, 'back': GREEN_D},
                 extras={'front': side('x'), 'back': side('x'), 'right': side('z'), 'left': side('z'), 'top': top},
                 lw=1.8)]


def cash_items():
    out = []
    for x, z, a, d, n, turn, on in CASH:
        parts = cash_parts(x, z, a, d, n, turn, on)
        out.append(((x, on + 0.1, z), lambda img, cm, parts=parts: draw_parts(img, cm, parts, MS._pen(img))))
    return out


# --------------------------------------------------------------------------------------------------------- Jensen
DESK_W, DESK_D, DESK_H = 1.83, 0.91, 0.76
FRONT_Z = MS.DESK[1] - DESK_D / 2           # the desk's front face (towards the room)
WEST_X = MS.DESK[0] - DESK_W / 2            # its end on our left
JENSEN = dict(x=WEST_X + 0.36, z=FRONT_Z + 0.18, facing=205.0) # his hip mark and the way his body faces (plan
#                                                                  degrees: 180 south, to the room; turned 15 to the
#                                                                  window side, out of the corner)


def to_world(q, bob, at=JENSEN):
    """A point of Jensen's body frame (x his right, y down, z forward; person units) to the room (metres)."""
    f = math.radians(at['facing'])
    fwd, right = (math.sin(f), math.cos(f)), (math.cos(f), -math.sin(f))
    x, y, z = q
    return (at['x'] + (x * right[0] + z * fwd[0]) * M, (PR.S.FLOOR - bob - y) * M,
            at['z'] + (x * right[1] + z * fwd[1]) * M)


def _in_desk(p, pad=0.0):
    return (WEST_X - pad <= p[0] <= WEST_X + DESK_W + pad and FRONT_Z - pad <= p[2] <= FRONT_Z + DESK_D + pad
            and p[1] <= DESK_H + 0.02)


def perch_faults(j, t):
    """The perch on the set's desk: both hips over its top, the thighs resting on it (the hip joint the thigh's
    half-thickness above), each knee past an edge and each shin and foot clear of it (nothing through the desk)."""
    out = []
    bob = j['bob']
    for s in 'LR':
        hip = to_world(j['hip' + s], bob)
        if not _in_desk((hip[0], 0.0, hip[2]), -0.03):
            out.append(f'Jensen at {t:.2f} s: {s} hip off the desk top')
        if abs(hip[1] - PR.S.SIT * M - DESK_H) > 0.01:
            out.append(f'Jensen at {t:.2f} s: {s} hip {hip[1] - PR.S.SIT * M - DESK_H:+.2f} m off the desk top')
        knee = tuple(V.knee_of(j, s))
        for k in range(1, 11):                               # down the shin to the foot
            q = to_world(tuple(a + (b - a) * k / 10 for a, b in zip(knee, j['foot' + s])), bob)
            if _in_desk(q, 0.02):
                out.append(f'Jensen at {t:.2f} s: {s} shin through the desk ({k * 10}% down)')
                break
    return out


def jensen_item(t, cm, faults=None):
    sp = HD.CAST['huang']
    j, m, face = PR.pose(t)
    j['no_desk'] = True                                     # the set draws the desk
    j['chair_draw'] = lambda *a, **k: None
    j['mid'], j['pre'] = [], []
    if faults is not None:
        faults += PR.faults(j, t) + perch_faults(j, t)
    x, z = JENSEN['x'], JENSEN['z']

    def draw(img, cm_):
        neck = 928 * M
        (Xn, Yn), _ = cm_.project((x, neck, z))
        (Xf, Yf), _ = cm_.project((x, 0.0, z))
        s = (Yf - Yn) / 928.0
        f = math.radians(JENSEN['facing'])
        yaw = cm_.yaw_of((x, 0, z), (math.sin(f), math.cos(f)))
        head = cm_.yaw_of((x, 0, z), (cm_.pos[0] - x, cm_.pos[2] - z))      # his face to the lens
        V.person(img, HD.CAM2, Xf, Yf - 928 * s, s, dict(sp, mouth=m, **face), t, yaw, j, head_yaw=head)
    return ((x, 1.0, z - 0.3), draw)


# ---------------------------------------------------------------------------------------------------------- Trump
def trump_face(t):
    """Awe, wonder and Christmas joy, looking round at the cash; then (26.4 s on) his loving look at Jensen."""
    return dict(brow_up=0.05, mouth='v:O')


def trump_item(t, cm):
    tx, tz = MS.DESK_CHAIR
    sp = dict(MC.TRUMP, **trump_face(t))

    def draw(img, cm_):
        import moves
        f = sp.get('height', 1.75) / 1.75
        neck = 928 * M * f
        (Xn, Yn), _ = cm_.project((tx, neck, tz - 0.05))
        (Xf, Yf), _ = cm_.project((tx, 0.0, tz - 0.05))
        s = (Yf - Yn) / 928.0
        yaw = cm_.yaw_of((tx, 0, tz), (0.0, -1.0))
        j = moves.seated(sp)
        j['seated'] = False
        V.person(img, S.FLAT, Xf, Yf - 928 * s, s, dict(sp, full=True, pose='custom'), t, yaw, j, head_yaw=yaw + 25)
    return ((tx, 1.0, tz - 0.3), draw)


# --------------------------------------------------------------------------------------------------------- camera
CAM4 = dict(pos=(0.4, 1.55, 0.0), look=(-0.2, 0.95, 2.9), focal=1500)   # front right: the perch reads (his
#                                                                         body turned to the lens shows only knees)


def cam4(t):
    return S.Cam(CAM4['pos'], CAM4['look'], focal=CAM4['focal'])


def frame(t, faults=None):
    import burnham as B
    B.SS = 1
    cm = cam4(t)
    img = Image.new('RGBA', (1080, 1920), (0, 0, 0, 255))
    people = [(r[0], r[2], fn) for r, fn in (jensen_item(t, cm, faults), trump_item(t, cm))]
    MS_items = MS.items
    extra = cash_items()

    def items(people=None):
        return MS_items(people) + extra
    MS.items = items
    try:
        MS.render(img, cm, people)
    finally:
        MS.items = MS_items
    return img


if __name__ == '__main__':
    if sys.argv[1] == 'still':
        t = float(sys.argv[3]) if len(sys.argv) > 3 else 24.5
        fs = []
        import house_look
        house_look.for_sam(frame(t, fs).convert('RGB')).save(sys.argv[2])     # rule S7: Sam sees the paper look
        print('still:', sys.argv[2], '| faults:', len(fs))
        for f in fs:
            print('  ', f)
