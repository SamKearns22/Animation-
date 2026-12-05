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
  JENSEN ........... where he perches (hip mark on the desk top, facing); DESK_BOX for the sitting kit's shared
                     perch_box_faults (hips on the top, shins clear of the desk)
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

# (x, z, across, deep, layers, turn degrees, what it rests on: None the floor, else a named surface of the set whose
# measured top it stands on: note 41): random-looking, placed by hand clear of the people
# and the line from the lens to Jensen (Sam: "large stacks of cash all around him", "random stacks of cash all about
# the space")
CASH = [
    (0.45, 3.0, 3, 2, 16, 8, 'desk'), (0.7, 2.92, 2, 2, 10, -14, 'desk'), (0.2, 3.12, 2, 1, 6, 25, 'desk'),   # on the desk
    (-0.25, 3.1, 2, 1, 9, -10, 'desk'),
    (1.25, 3.25, 4, 3, 30, 5, None), (1.3, 2.7, 3, 2, 22, -20, None), (-1.3, 3.4, 3, 3, 26, 12, None),   # by the desk
    (0.9, 4.0, 3, 2, 34, 0, None), (-0.8, 4.05, 3, 2, 28, -8, None),                                    # behind Trump
    (1.9, 2.0, 4, 3, 18, 30, None), (-2.1, 2.2, 3, 3, 24, -25, None), (2.3, 3.1, 3, 2, 40, 15, None),
    (-2.4, 3.3, 4, 2, 36, 40, None), (0.0, -2.7, 3, 2, 8, 10, 'coffee table'),                                     # coffee table
    (1.6, 1.2, 2, 2, 12, -35, None), (-1.7, 1.0, 3, 2, 14, 20, None), (0.05, 4.7, 4, 2, 10, 0, 'credenza'),  # credenza
    (0.25, 2.15, 3, 2, 14, 18, None), (0.5, 1.35, 2, 2, 20, -12, None), (-0.15, 1.05, 3, 1, 6, 40, None),  # the floor
    (0.85, 1.95, 2, 2, 7, -6, 'visitor chair 2'), (-0.85, 1.95, 2, 1, 5, 15, 'visitor chair 1'),                                 # on the chairs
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


def cash_foot(x, z, across, deep, turn):
    """The stack's four corners on the plan (x, z)."""
    w, d = NOTE[0] * across, NOTE[2] * deep * 2.2
    at = MS._at(x, z, turn)
    return [(q[0], q[2]) for q in (at(-w / 2, 0, -d / 2), at(w / 2, 0, -d / 2), at(w / 2, 0, d / 2), at(-w / 2, 0, d / 2))]


def cash_faults():
    """Note 41: every stack resting on furniture stands at its measured top and lies wholly on it (sets.rest_faults)."""
    out = []
    for i, (x, z, a, d, n, turn, rest) in enumerate(CASH):
        if rest is not None:
            out += S.rest_faults(f'cash {i + 1} on the {rest}', cash_foot(x, z, a, d, turn), MS.surface(rest),
                                 MS.surface(rest)[0])
    return out


def cash_items():
    out = []
    for i, (x, z, a, d, n, turn, rest) in enumerate(CASH):
        on = MS.surface(rest)[0] if rest is not None else 0.0       # note 41: the furniture's measured top
        parts = cash_parts(x, z, a, d, n, turn, on)
        out.append(((x, on + 0.1, z), lambda img, cm, parts=parts, i=i: draw_parts(img, cm, parts, MS._pen(img),
                                                                                  cover_name=f'cash {i + 1}')))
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


DESK_BOX = (WEST_X, WEST_X + DESK_W, FRONT_Z, FRONT_Z + DESK_D, DESK_H)   # the desk for the shared perch check


def jensen_item(t, cm, faults=None):
    sp = HD.CAST['huang']
    j, m, face = PR.pose(t)
    j['no_desk'] = True                                     # the set draws the desk
    j['chair_draw'] = lambda *a, **k: None
    j['mid'], j['pre'] = [], []
    if faults is not None:
        faults += cash_faults()
        faults += PR.faults(j, t) + PR.S.perch_box_faults(j, t, to_world, DESK_BOX, 'Jensen')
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
def _ease(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


def _sweep(t, keys):
    """A value eased between (time, value) keys."""
    if t <= keys[0][0]:
        return keys[0][1]
    for (t0, a), (t1, b) in zip(keys, keys[1:]):
        if t <= t1:
            return a + (b - a) * _ease((t - t0) / (t1 - t0))
    return keys[-1][1]


LOOK = [(23.6, 0.8), (24.3, 0.8), (24.9, -0.6), (25.4, -0.6), (25.9, 0.7), (26.25, 0.7), (26.55, -0.9)]   # eyes round
#      the cash: our right, our left, right again; then to Jensen (our left) from 26.4 s (Sam: face-on only, note 44)


def trump_face(t):
    """Awe, wonder and Christmas joy, looking round at the cash with his eyes (face-on, note 44); then (26.4 s on)
    his loving look at Jensen (the smile and the wide eyes drawn by midterminal_cast.trump_head)."""
    f = dict(look=_sweep(t, LOOK), frown=0.0)
    if t < 24.6:                                   # awe: eyes wide, brows up, mouth open
        f.update(brow_up=0.09, wide=0.7, mouth='v:O')
    elif t < 26.35:                                # the joy breaks into a grin
        k = _ease((t - 24.6) / 0.35)
        f.update(brow_up=0.09 - 0.02 * k, wide=0.7 - 0.4 * k, grin=k, teeth=True, mouth='rest')
    else:                                          # to Jensen: the loving look, a warm closed smile
        f.update(brow_up=0.08, wide=0.15, lid4=0.08, grin=1.0, teeth=False, mouth='rest')
    if 25.15 <= t < 25.27:                         # one blink
        f['blink'] = True
    return f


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
        V.person(img, S.FLAT, Xf, Yf - 928 * s, s, dict(sp, full=True, pose='custom'), t, yaw, j, head_yaw=0.0)
        #   note 44 (Sam, 5 Dec): face-on only in this shot; he looks round with his eyes (trump_face: look)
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



def picture(t):
    """The frame as the clipping check (cover.py) and the send step read it."""
    return frame(t)


SHOTS = [('4', 23.6, 27.5)]
FPS = 12
DUR = 27.5
CLIP_SPAN = (23.6, 27.5)


def render_one(args):
    n, fps, out = args
    import house_look
    house_look.for_sam(frame(n / fps).convert('RGB')).save(os.path.join(out, f'f{n:05d}.png'))


if __name__ == '__main__':
    if sys.argv[1] == 'frames':                   # python3 source/huangderful_s4.py frames OUT_DIR FPS
        out, fps = sys.argv[2], int(sys.argv[3])
        os.makedirs(out, exist_ok=True)
        from multiprocessing import Pool
        with Pool(4) as p:
            p.map(render_one, [(n, fps, out) for n in range(int(round(T4 * fps)), int(round(END4 * fps)))], chunksize=2)
        print('frames:', out)
    if sys.argv[1] == 'still':
        t = float(sys.argv[3]) if len(sys.argv) > 3 else 24.5
        fs = []
        import house_look
        house_look.for_sam(frame(t, fs).convert('RGB')).save(sys.argv[2])     # rule S7: Sam sees the paper look
        import clipstamp                     # rule 99 (Sam, 5 Dec): clipping-checked and stamped as it is made
        rec = clipstamp.stamp(sys.argv[2], sys.modules[__name__], [t], fs)
        fs = rec['faults'] + rec['untested']
        print('still:', sys.argv[2], '| faults (clipping, resting, perch):', len(fs))
        for f in fs:
            print('  ', f)
