#!/usr/bin/env python3
"""huangderful_s4: Huang-derful shot 4 (voice 23.6-27.5 s; note 37, Sam's Y Y, 5 Dec): the cut to Mid-Terminal's Oval
Office. Trump seated at the Resolute desk, stacks of cash all about the room, looking round at it with mean-spirited
greed (note 47); Jensen perched on the desk's corner, legs swinging, singing his held "year" (to 26.4 s) to the lens;
it ends on Trump's loving look at Jensen (to about 27.5 s).
The perch is the practice Sam passed (notes/learn/perch/perch_practice.py, Y with note 38, 5 Dec).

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
import perch_practice as PR             # noqa: E402  the perch Sam passed
import midterminal_set as MS      # noqa: E402  the Oval Office
MS.CHRISTMAS = True               # note 52: snow outside, a wreath on each window, a garland (Mid-Terminal keeps its own)
MS.PER_PIXEL = True               # note 55: every pixel of the furniture and cash shows the nearest part
MS.FRAMED_PICTURES = True         # note 43: a picture in each frame on the credenza (Mid-Terminal keeps its own)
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
BAND_D = (196, 160, 90)             # the band's printed stripe (note 42)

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


def cash_parts(x, z, across, deep, layers, turn, on=0.0, seed=0):
    """A stack of banded bundles (note 42, Sam, 5 Dec: "a bit more visual detail into the stacks of money ... They're
    a bit rudimentary"): one column per bundle footprint, each a few bundles taller or shorter than its neighbours and
    a few millimetres off true, so the stack reads as separate bricks with an uneven top. On each column: the notes'
    edges as fine pale lines, a darker line between bundles, the paper strap round every bundle's middle (with its
    printed stripe), and on top the note's face (a border, the portrait oval, the corner numbers' patches). Every
    column stays inside the stack's footprint (cash_foot: the resting and clipping checks read that)."""
    rng = random.Random(seed * 7919 + across * 31 + layers)
    W, D = NOTE[0] * across, NOTE[2] * deep * 2.2
    cw, cd = W / across, D / (deep * 2)
    at = MS._at(x, z, turn)
    parts = []
    for i in range(across):
        for k in range(deep * 2):
            n = max(2, layers + rng.choice((0, 0, -1, -1, -2, 1)) if layers > 4 else layers)
            n = min(n, layers + 1) if layers > 4 else layers
            jx, jz = rng.uniform(-0.003, 0.003), rng.uniform(-0.003, 0.003)
            ox, oz = -W / 2 + cw * (i + 0.5) + jx, -D / 2 + cd * (k + 0.5) + jz
            w, d, h = cw - 0.007, cd - 0.007, NOTE[1] * n
            parts.append(_bundle_col(at, ox, oz, w, d, h, n, on, turn))
    return parts


def _bundle_col(at, ox, oz, w, d, h, n, on, turn):
    """One column of n bundles lying flat (the long side along x), its base centre (ox, oz) in the stack's frame."""
    def P(u, y, v):
        return at(ox + u, on + y, oz + v)

    def side(axis, sgn):
        def draw(img, cm, p):
            e = (d / 2 + 0.0008) * sgn if axis == 'x' else (w / 2 + 0.0008) * sgn
            span = w if axis == 'x' else d
            def pt(s, y):
                return P(s, y, e) if axis == 'x' else P(e, y, s)
            for b in range(n):
                y0 = NOTE[1] * b
                for q in (0.33, 0.66):                              # the notes' edges
                    cm.line(p, [pt(-span / 2, y0 + NOTE[1] * q), pt(span / 2, y0 + NOTE[1] * q)], GREEN_L, 0.7)
                if b:
                    cm.line(p, [pt(-span / 2, y0), pt(span / 2, y0)], GREEN_D, 1.0)   # between bundles
                if axis == 'x':                                     # the strap round the bundle's middle
                    bw = 0.019
                    cm.poly(p, [pt(-bw, y0 + 0.0008), pt(bw, y0 + 0.0008), pt(bw, y0 + NOTE[1] - 0.0008),
                                pt(-bw, y0 + NOTE[1] - 0.0008)], BAND, None, 0)
                    cm.line(p, [pt(-bw * 0.25, y0 + 0.002), pt(-bw * 0.25, y0 + NOTE[1] - 0.002)], BAND_D, 0.8)
        return draw

    def top(img, cm, p):
        y = h + 0.0008
        m = 0.007
        cm.poly(p, [P(-w / 2 + m, y, -d / 2 + m), P(w / 2 - m, y, -d / 2 + m), P(w / 2 - m, y, d / 2 - m),
                    P(-w / 2 + m, y, d / 2 - m)], None, GREEN_D, 0.9)                     # the note's border
        rx, rz = w * 0.11, d * 0.3
        cm.poly(p, [P(-w * 0.22 + rx * math.cos(a), y, rz * math.sin(a)) for a in [j * math.pi / 6 for j in range(12)]],
                GREEN_D, None, 0)                                                         # the portrait oval
        for su in (-1, 1):                                                                # the corner numbers
            cm.poly(p, [P(su * (w / 2 - 0.024), y, -d / 2 + 0.012), P(su * (w / 2 - 0.012), y, -d / 2 + 0.012),
                        P(su * (w / 2 - 0.012), y, -d / 2 + 0.02), P(su * (w / 2 - 0.024), y, -d / 2 + 0.02)],
                    GREEN_D, None, 0)
        bw = 0.019                                                                        # the strap over the top
        cm.poly(p, [P(-bw, y, -d / 2), P(bw, y, -d / 2), P(bw, y, d / 2), P(-bw, y, d / 2)], BAND, None, 0)
        cm.line(p, [P(-bw * 0.25, y, -d / 2), P(-bw * 0.25, y, d / 2)], BAND_D, 0.8)
    from sets import obox as _ob
    q = at(ox, on, oz)
    return _ob(q, (w, h, d), turn, {'all': GREEN, 'top': GREEN_L, 'front': GREEN, 'right': GREEN_D, 'left': GREEN_D,
                                    'back': GREEN_D},
               extras={'front': side('x', 1), 'back': side('x', -1), 'right': side('z', 1), 'left': side('z', -1),
                       'top': top}, lw=1.4)


def cash_foot(x, z, across, deep, turn):
    """The stack's four corners on the plan (x, z)."""
    w, d = NOTE[0] * across, NOTE[2] * deep * 2.2
    at = MS._at(x, z, turn)
    return [(q[0], q[2]) for q in (at(-w / 2, 0, -d / 2), at(w / 2, 0, -d / 2), at(w / 2, 0, d / 2), at(-w / 2, 0, d / 2))]


def cash_items():
    out = []
    for i, (x, z, a, d, n, turn, rest) in enumerate(CASH):
        on = MS.surface(rest)[0] if rest is not None else 0.0       # note 41: the furniture's measured top
        parts = cash_parts(x, z, a, d, n, turn, on, seed=i)
        out.append(((x, on + 0.1, z), lambda img, cm, parts=parts, i=i: draw_parts(img, cm, parts, MS._pen(img),
                                                                                  cover_name=f'cash {i + 1}',
                                                                                  per_pixel=MS.PER_PIXEL)))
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
    j['head_props'] = list(j.get('head_props', [])) + [HD.santa_prop(4 * math.sin(t * 6))]   # note 51 (Sam, 5 Dec:
    #   "Add Christmas hat to Jensen in the end scene"): the film's own Santa hat, as in shots 1-3
    if faults is not None:
        faults += S.resting_faults([(f'cash {i + 1} on the {c[6]}', cash_foot(*c[:4], c[5]), c[6], None)   # note 41
                                    for i, c in enumerate(CASH)], MS.surface)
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


# Trump's face over the shot (note 47 greed; note 49, Sam, 5 Dec: "make his expressions more fluid as they move ... he's
# really pleased with himself"): every value eased between these keys, nothing switched in a step (the teeth too)
FACE_KEYS = [  # time, frown, brow_up (our left, our right), lid4, squint, smirk, teeth
    (23.6, 0.05, (-0.01, 0.01), 0.30, 0.20, 0.35, 0.0),     # the cut: taking it in, a first curl of the lip
    (24.3, 0.08, (-0.03, 0.02), 0.42, 0.35, 0.85, 0.6),     # greed spreading as his eyes go over the cash
    (25.2, 0.08, (-0.03, 0.03), 0.45, 0.40, 1.05, 1.0),     # the full greedy smirk, teeth bared
    (26.2, 0.08, (-0.03, 0.03), 0.45, 0.42, 1.10, 1.0),
    (26.9, 0.06, (-0.02, 0.045), 0.50, 0.48, 1.15, 0.35),   # to Jensen: smug, very pleased with himself
    (27.5, 0.06, (-0.02, 0.05), 0.52, 0.50, 1.15, 0.3)]


def trump_face(t):
    """Mean-spirited greed (note 47), very pleased with himself (note 49), looking round at the cash with his eyes
    (face-on, note 44), then at Jensen: FACE_KEYS eased (midterminal_cast.trump_head smirk and crease)."""
    f = dict(look=_sweep(t, LOOK), crease=True, mouth='rest')
    f['frown'] = _sweep(t, [(k[0], k[1]) for k in FACE_KEYS])
    f['brow_up'] = tuple(_sweep(t, [(k[0], k[2][i]) for k in FACE_KEYS]) for i in (0, 1))
    for n, col in (('lid4', 3), ('squint', 4), ('smirk', 5), ('teeth', 6)):
        f[n] = _sweep(t, [(k[0], k[col]) for k in FACE_KEYS])
    if 25.15 <= t < 25.27:                         # one blink
        f['blink'] = True
    return f


def trump_joints(sp, arms=True):
    """Seated; arms (note 49, Sam: "make sure his arms [are] on the table"): forearms level on the desk top, elbows
    out at its back edge, the forearms across it and the hands together in the middle, smug (the desk top is 0.76 m
    up: y 236 in his seated frame). Face-on, forearms pointed at the lens showed only two lumps at the edge."""
    import moves
    import sitting as SIT
    j = moves.seated(sp)
    j['seated'] = False
    if arms:
        for s_, sg in (('L', -1), ('R', 1)):
            a = SIT.arm_rest((45.0, 236.0, 260.0), 236.0, 'fist')       # the kit's resting forearm (rule 78)
            V.arm_to(j, s_, (sg * a['hand'][0], a['hand'][1], a['hand'][2]), a['pole'], 'fist')
    return j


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
        V.person(img, S.FLAT, Xf, Yf - 928 * s, s, dict(sp, full=True, pose='custom'), t, yaw, trump_joints(sp),
                 head_yaw=0.0)
        #   note 44 (Sam, 5 Dec): face-on only in this shot; he looks round with his eyes (trump_face: look)
    return ((tx, 1.0, tz - 0.3), draw)


def trump_arms_item(t, cm):
    """Note 49: his forearms and hands lie ON the desk top, but he is drawn behind the desk (the set paints far to
    near). So after the desk, his arms alone are painted again: the pixels that change when only the sleeves' and
    skin's colours change (the torso and the desk untouched), from the same drawing. Sorted just nearer than the desk
    (ref (0, 0.5, 3.0)); the cash on the desk nearer still paints over them as it should."""
    import numpy as np
    _, base = trump_item(t, cm)

    def draw(img, cm_):
        a = Image.new('RGBA', img.size, (0, 0, 0, 0))
        b = Image.new('RGBA', img.size, (0, 0, 0, 0))
        base(a, cm_)
        _keyed(b, cm_)
        A, Bk = np.asarray(a).astype(int), np.asarray(b).astype(int)
        m = (np.abs(A[..., :3] - Bk[..., :3]).sum(-1) > 24) & (A[..., 3] > 0)
        m[:int(top_line), :] = False                          # above the desk's back edge he is already right
        lay = a.copy()
        from PIL import ImageFilter                           # grown 2 px each way to take in the arms' ink outlines
        mk = Image.fromarray((m * 255).astype('uint8')).filter(ImageFilter.MaxFilter(5))
        mk = Image.fromarray((np.asarray(mk) > 0) & (A[..., 3] > 0)).convert('L').point(lambda v: 255 if v else 0)
        mk = Image.fromarray(np.where(np.arange(img.size[1])[:, None] < int(top_line), 0, np.asarray(mk)).astype('uint8'))
        lay.putalpha(mk)
        img.alpha_composite(lay) if img.mode == 'RGBA' else img.paste(lay, (0, 0), lay)

    def _keyed(b, cm_):
        old = MC.TRUMP
        k = dict(old, sleeve=(255, 0, 255), skin=(0, 255, 255))
        MC.TRUMP = k
        try:
            trump_item(t, cm_)[1](b, cm_)
        finally:
            MC.TRUMP = old
    back = (0.0, DESK_H, MS.DESK[1] + DESK_D / 2)
    top_line = cm.project(back)[0][1]
    return ((0.0, 0.5, MS.DESK[1] - 0.03), draw)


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
    people = [(r[0], r[2], fn) for r, fn in (jensen_item(t, cm, faults), trump_item(t, cm), trump_arms_item(t, cm))]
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
    # the paper look and, on top, the sing-along words and bouncing ball carried on from shot 3 (Sam, 5 Dec, note 46:
    # "make sure scene 3 has the lyrics continuing below"): HD.post is the paper look then the words, as on shots 1-3
    HD.post(frame(n / fps).convert('RGB'), n / fps).save(os.path.join(out, f'f{n:05d}.png'))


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
