#!/usr/bin/env python3
"""MAP  The PM at the despatch box (Commons build order step 6, its second half; build chat 12, 20 Dec).

The Prime Minister (Andy Burnham, Sam's finished head) standing at the government despatch box, seen through the
room's camera 9 (along the government bench, side-on: Parliament TV 17 Dec 11:54, references/commons/stills/115400.jpg),
doing his own habits from the behaviour study (notes/commons/behaviour-study.md, "The Prime Minister"):
reads head down with both hands on the box, looks up across at the Opposition, leans on the box with both hands,
one finger raised for a point, a hand swept across at the Opposition, back down to the page.

  place() ...... where he stands in the room (metres) and how big the camera draws him (newsdesk/midterminal `put`'s way),
                 at the room's size (CS.PEOPLE, as the MPs on the benches)
  box_px() ..... where the camera draws the box's top (the papers' two sides): his hands are landed there in the
                 picture by the kit's contact-by-screen (views.hands_onto), so they rest ON the drawn box
  moves(t) ..... his pose at time t (the kit's arm solver keeps every bone its length)
  frame(t) ..... one drawing: the room, him, the table and boxes between his body and his arms (milburn's way: the
                 table hides his legs and lower body, his hands lie on the box), the paper look for Sam
  clip(OUT) .... the test, 12 drawings a second

    python3 source/commons_box.py still OUT.jpg [T]
    python3 source/commons_box.py clip OUT.mp4
"""
import math
import os
import sys

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import commons_set as CS                                                               # noqa: E402
from sets import draw_parts                                                           # noqa: E402

CAM = 9
STAND = (-1.38, 0.72)          # (x, z) m: up against the table's west edge (x -1.33), the government box (west edge
#                                x -1.20): Sam's photos (note 20) stand him at it; at -1.45 his near hand could not reach the
#                                lowered box (build chat 15)
#                                in front of him, its papers under his hands
FACING = 92.0                  # plan degrees: towards the Opposition (the kit draws him side-on, as the 17 Dec still)
#                                (the still shows his tie and shirt front: three-quarter, not a flat profile)
PAN = 2.0                      # degrees: camera 9 turned this much towards the box (its vertical crop of the still
#                                keeps him but cuts the box off; a test framing, no film shot is locked yet)
FPS = 12
SECS = 8.4
_C = {}


def _pm():
    if 'sp' not in _C:
        import commons_cast as CC
        import people
        casts = CC.cast('A', who=('burnham',))
        people.install(casts)
        _C['sp'] = casts['burnham']
    return _C['sp']


def cam():
    from sets import Cam
    x, y, z, yaw, pitch, f = CS.CAMS[CAM]
    pos, at, _ = CS.cam_from((x, y, z, yaw + PAN, pitch, f))
    return Cam(pos, at, f * 1920 / 1080)


def place(sp, cm):
    """(foot x, neck y, scale, yaw) for him standing at STAND through camera cm."""
    import views as V
    x, z = STAND
    f = sp.get('height', 1.75) / 1.75 * CS.PEOPLE   # at the room's size, as every MP on the benches (build chat 15,
    #                                                 Sam's Y 20 Dec; was the kit's full size, a head taller than them)
    neck = 928 * V.M_PER_UNIT * f
    (Xn, Yn), _ = cm.project((x, neck, z))
    (Xf, Yf), _ = cm.project((x, 0.0, z))
    s = max(1e-3, (Yf - Yn) / 928.0)
    fd = (math.sin(math.radians(FACING)), math.cos(math.radians(FACING)))
    yaw = cm.yaw_of((x, 0.0, z), fd)
    return Xf, Yf - 928 * s, s, yaw


def box_top():
    """The government box's top (m): (x west edge, x east edge, y, z south, z north)."""
    S = CS.SPEC
    cx = -(S['table_w'] / 2 - 0.34)
    return (cx - S['box_w'] / 2, cx + S['box_w'] / 2, S['table_h'] + S['box_h'],
            S['box_z'] - S['box_l'] / 2, S['box_z'] + S['box_l'] / 2)


def box_px(cm, along=0.0, out=0.0):   # along 0: his hands at the box's near edge, as Sam's photo 4
    """Where the camera draws each hand's resting place on the box's top: `along` m in from its west (his) edge,
    either side of the papers (the near (south) hand and the far one), `out` m further east (leaning in)."""
    x0, x1, y, zs, zn = box_top()
    zc = STAND[1]
    pts = {'R': (x0 + along + out, y + 0.02, zc - 0.17), 'L': (x0 + along + out, y + 0.02, zc + 0.17)}
    return {sd: cm.project(p)[0] for sd, p in pts.items()}


def table_layer(cm):
    if 'table' not in _C:
        lay = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0))
        draw_parts(lay, cm, CS.table_parts(), per_pixel=True)
        _C['table'] = lay
    return _C['table']


def room(cm):
    if 'room' not in _C:
        img = Image.new('RGBA', (1080, 1920), (255, 255, 255, 255))
        CS.draw(cm, img)
        _C['room'] = img
    return _C['room'].copy()


def _sm(t, a, b):
    import moves
    return moves.ease(min(1.0, max(0.0, (t - a) / (b - a))))


def _lerp(a, b, k):
    return tuple(np.array(a, float) + (np.array(b, float) - np.array(a, float)) * k)


READ_NOD = 12.0         # the head bowed over the papers, further than the Speaker's 8 (behaviour study 1: push it,
#                         his nose on the page)
LEAN_READ, LEAN_IN = 15.0, 20.0  # degrees forward: reading over the box, then leaning his weight onto it (Sam's
#                                  photo 4, note 20; at the box's belt height 5 left his near hand 30 px short)


def beats(t):
    """The shares of each move at time t (each 0..1, eased): read (head down), over (looking over his glasses),
    lean (weight onto the box), finger (right hand up, one finger raised), sweep (the open hand out across the
    floor at the Opposition)."""
    up = _sm(t, 1.8, 2.4) * (1 - _sm(t, 7.3, 7.9))
    return dict(read=1.0 - up, over=up, lean=_sm(t, 2.4, 3.2) * (1 - _sm(t, 6.6, 7.3)),
                finger=_sm(t, 3.3, 3.8) * (1 - _sm(t, 4.6, 5.0)),
                sweep=_sm(t, 4.6, 5.2) * (1 - _sm(t, 6.0, 6.7)))


def moves(t, cm=None):
    """(pose, sp drawn at t, (x, y, s, yaw)). Both palms are landed on the drawn box first (views.hands_onto, so they
    rest on it whatever the lean); the right hand then leaves it by the kit's arm solver for the finger and the sweep
    and comes back to the same place."""
    import views as V
    import gown
    cm = cm or cam()
    sp = _pm()
    x, y, s, yaw = place(sp, cm)
    b = beats(t)
    sw = sp.get('shoulders', 150)
    j = V.standing(sp)
    j['lean'] = LEAN_READ + (LEAN_IN - LEAN_READ) * b['lean']
    j['nod'] = READ_NOD * b['read']
    out = 0.0                                               # leaning in, the hands stay at the box's edge (at 0.03 the
    #                                                         near hand fell 16 px short of the lowered box, build chat 15)
    j, miss = V.hands_onto(FLAT_CAM(), x, y, s, dict(sp, full=True, pose='custom'), yaw, j, box_px(cm, out=out),
                           shape='palm', rounds=8)
    k = max(b['finger'], b['sweep'])
    G = 'L' if yaw > 0 else 'R'     # the arm nearest the camera: facing screen right the kit shows its 'L' side
    g = -1.0 if G == 'L' else 1.0   # (views.project: depth -x sin(yaw)); its targets mirror in x
    if k > 0:
        import figure as F
        el, wr = np.array(j['el' + G], float), np.array(j['wr' + G], float)
        rest = wr + (wr - el) / (np.linalg.norm(wr - el) or 1.0) * F.HAND['palm']
        finger = (g * (sw - 30.0), 10.0, 150.0)            # up in front of his shoulder, elbow down, one finger raised
        sweep = (g * (sw + 60.0), 90.0, 290.0)             # out across the floor at the Opposition, palm open
        goal = _lerp(finger, sweep, b['sweep'] / max(k, 1e-6)) if b['sweep'] > 0 else finger
        V.arm_to(j, G, _lerp(rest, goal, k), 'down', 'point' if b['finger'] >= b['sweep'] else 'palm')
    j['over'] = {G}
    return j, gown.glasses_down(sp, b['over']), (x, y, s, yaw), miss


def FLAT_CAM():
    from sets import FLAT
    return FLAT


def frame(t=0.0, j=None):
    import views as V
    import sets
    CS.B.SS = 1
    sets.B.SS = 1
    cm = cam()
    j, spt, (x, y, s, yaw), _ = moves(t, cm) if j is None else (j, _pm(), place(_pm(), cm), None)
    img = room(cm)
    j['mid'] = [lambda p, j2, view: p.img.alpha_composite(table_layer(cm))]
    V.person(img, sets.FLAT, x, y, s, dict(spt, full=True, pose='custom'), t, yaw, j)
    return img


def _render(args):
    tmp, i = args
    import house_look
    house_look.for_sam(frame(i / FPS).convert('RGB')).save('%s/f%04d.png' % (tmp, i))
    return i


def clip(out, only=None, workers=3):
    """The clip, drawn by `workers` processes side by side (each drawing stands alone)."""
    import subprocess
    import tempfile
    from multiprocessing import Pool
    tmp = tempfile.mkdtemp()
    idx = [i for i in range(int(SECS * FPS))
           if only is None or any(abs(i / FPS - o) < 0.5 / FPS for o in only)]
    with Pool(workers) as pool:
        pool.map(_render, [(tmp, i) for i in idx])
    if only is None:
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', tmp + '/f%04d.png',
                        '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-vf', 'scale=540:960', out], check=True)
    return tmp


def _clip_one_process(out, only=None):
    import subprocess
    import tempfile
    import house_look
    tmp = tempfile.mkdtemp()
    n = int(SECS * FPS)
    for i in range(n):
        t = i / FPS
        if only is not None and not any(abs(t - o) < 0.5 / FPS for o in only):
            continue
        house_look.for_sam(frame(t).convert('RGB')).save('%s/f%04d.png' % (tmp, i))
    if only is None:
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', tmp + '/f%04d.png',
                        '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-vf', 'scale=540:960', out], check=True)
    return tmp


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['still']:
        import house_look
        im = frame(float(a[2]) if len(a) > 2 else 0.0)
        house_look.for_sam(im.convert('RGB')).save(a[1], quality=90)
        print(a[1])
    elif a[:1] == ['clip']:
        print(clip(a[1]), a[1])
