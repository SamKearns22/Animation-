#!/usr/bin/env python3
"""MAP  The Patriot 5, the cell shots' moves (chat 14).
  climb(t) ............ shot 2 (Sam's brief row 5: "Danny look up, react with surprise, and climb atop the bunk"):
                        Danny's face, pose and feet at t s: seated downcast, looks up on "Boys?", stands (the sitting
                        kit's quick rise, feet planted), turns to the wall in two small steps, steps up onto the cot
                        (right foot first, a hand to the wall), up on his toes, palms on the sill (danny_sill).
                        Returns (sp, j, R, heading, feet, planted) for stepup.place.
  seated(face, lean, head_dy) .. shot 1 (chat 15): Danny on the cot as climb(0) has him, the lean and head drop
                        given (the sigh); climb's tuple for stepup.place
  BEATS ............... the times (estimates: voices not recorded)
  frame(view, t) ...... one drawing of the cell view with Danny (the moon through the window, his shadow)
  python3 source/patriots5_cell.py clip OUT.mp4 [VIEW] [SECS] | still OUT.jpg T [VIEW] | check
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import numpy as np                          # noqa: E402
from PIL import Image                       # noqa: E402

FPS = 12
# shot 2's beats (s): "Boys?" said 0.55-1.0, "Is that you?" 1.9-2.7 (estimates until Sam records)
BEATS = dict(look=0.1, stand=(0.3, 0.8),   # note 45: up with energy, straight off the cut (was 0.95-1.65)
             turn=(1.25, 1.6), step=(2.45, 3.5), sill=(3.2, 3.75), end=4.13)
CAM_FACING_COT = 180.0                      # Danny on the cot faces shot 1's lens (-depth)
SEAT_R = (0.0, 3.80)
SILL_R = (-0.22, 4.0)                       # up at the window (note 17): his drawn head under its middle from shot 2's
                                            # side camera (contact by screen: the flat body draws at its neck's depth)                        # his hips on the cot (the cot: depth 3.45-4.18, top 0.45)
COT_TOP = 0.45
_C = {}


def _seg(t, a, b):
    u = max(0.0, min(1.0, (t - a) / (b - a)))
    return u * u * (3 - 2 * u)


def _cast():
    if 'sp' not in _C:
        import people as PK
        from satire_style import install_circle_hands
        import people_parts as PPt
        install_circle_hands(PPt.B)
        _C['sp'] = dict(PK.install(__import__('people_before').load('patriots5'))['tommo'])
    return _C['sp']


def _rot(R, p, a):
    """Plan point p turned a degrees about R."""
    c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
    dx, dd = p[0] - R[0], p[1] - R[1]
    return (R[0] + dx * c + dd * s, R[1] - dx * s + dd * c)


def _fwd(h):
    return math.sin(math.radians(h)), math.cos(math.radians(h))


def _face(sp, t):
    import patriots5_cast as PC
    sp = dict(sp)
    k = _seg(t, BEATS['look'], BEATS['look'] + 0.2)          # downcast -> surprise (sharp)
    hope = _seg(t, 2.0, 2.6)                                  # surprise -> hopeful as he climbs
    for key, v in PC.SAD.items():
        sp[key] = v * (1 - k)
    sp['brow_up'] = PC.SAD['brow_up'] * (1 - k) + k * (0.055 - 0.02 * hope)
    sp['lid4'] = PC.SAD['lid4'] * (1 - k)
    sp['smile'] = PC.SAD['smile'] * (1 - k) + 0.35 * hope
    # Sam, 2 Dec: wide surprised eyes as he gets up and turns to the window
    w = _seg(t, BEATS['stand'][0], BEATS['stand'][0] + 0.15) * (1 - _seg(t, BEATS['turn'][1] + 0.3, BEATS['turn'][1] + 0.8))
    sp['wide'] = max(sp.get('wide', 0.0), 0.9 * w)
    sp['brow_up'] = max(sp['brow_up'], 0.075 * w)
    sp['lid4'] = sp['lid4'] * (1 - w)
    if 0.55 <= t < 1.0 or 1.9 <= t < 2.7:
        sp['mouth'] = 'v:AI' if int(t * 8) % 2 == 0 else 'v:O'
    return sp


def _seated_spec(sp, seat):
    import sitting as ST
    spec = ST.spec_upright(sp, seat, hands='lap')
    spec['lean'] = 16.0
    return spec


def seated(face, lean=16.0, head_dy=14.0, head_lean=0.0):
    """Shot 1 (chat 15): Danny on the cot as climb(0) has him (the same seat, feet and hips), his lean (degrees
    forward) and head drop (his units) given: the sigh moves them. Hands stay in his lap (the kit solves them for
    the lean). Returns climb's tuple for stepup.place."""
    import sitting as ST
    import patriots5_cast as PC
    sp = _cast()
    face = dict(sp, **face)
    mpu = sp['height'] * 0.84 / 928.0
    seat = ST.Seat('stool', **PC.COT)
    start = _seated_spec(sp, seat)
    j0 = ST.realize(sp, seat, start)
    fz = {sd: j0['foot' + sd][2] + j0.get('dz', 0.0) for sd in 'LR'}
    f0 = {sd: (SEAT_R[0] + j0['foot' + sd][0] * mpu, SEAT_R[1] - fz[sd] * mpu, 0.0) for sd in 'LR'}
    spec = dict(start, lean=lean)
    j = ST.realize(sp, seat, spec)
    j['dz'] = j.get('dz', 0.0) * ((sum(fz.values()) / 2 - 6.0) / 144.0)
    j['head_dy'] = j.get('head_dy', 0) + head_dy
    j['head_lean'] = head_lean
    j['chair_draw'], j['mid'], j['pre'] = (lambda *a, **k: None), [], []
    return face, j, SEAT_R, CAM_FACING_COT, f0, ('L', 'R')


def climb(t):
    import sitting as ST
    import views as V
    import patriots5_cast as PC
    sp = _cast()
    mpu = sp['height'] * 0.84 / 928.0
    seat = ST.Seat('stool', **PC.COT)
    start = _seated_spec(sp, seat)
    j0 = ST.realize(sp, seat, start)
    fz = {sd: j0['foot' + sd][2] + j0.get('dz', 0.0) for sd in 'LR'}
    fx = {sd: j0['foot' + sd][0] for sd in 'LR'}
    f0 = {sd: (SEAT_R[0] + fx[sd] * mpu, SEAT_R[1] - fz[sd] * mpu, 0.0) for sd in "LR"}   # facing -d: his x is plan x
    a0, a1 = BEATS['stand']
    face = _face(sp, t)
    look = _seg(t, BEATS['look'], BEATS['look'] + 0.18)
    if t < a1:                                                 # seated, then the sitting kit's quick rise
        u = _seg(t, a0, a1) if t > a0 else 0.0
        u = max(0.0, min(1.0, (t - a0) / (a1 - a0)))
        spec = ST.stand_up(sp, seat, u, kind='quick', start=start) if u > 0 else start
        j = ST.realize(sp, seat, spec)
        j['dz'] = j.get('dz', 0.0) * ((sum(fz.values()) / 2 - 6.0) / 144.0)   # rise over his planted feet
        j['head_dy'] = j.get('head_dy', 0) + 14 * (1 - look) - 8 * look
        j['head_lean'] = -14.0 * look
        j['chair_draw'], j['mid'], j['pre'] = (lambda *a, **k: None), [], []   # the set draws the cot, not the kit's stool
        return face, j, SEAT_R, CAM_FACING_COT, f0, ('L', 'R')
    # standing: the root over his feet, then the turn to the wall
    mid = ((f0['L'][0] + f0['R'][0]) / 2, (f0['L'][1] + f0['R'][1]) / 2)
    R_st = (mid[0], mid[1] - 0.0)
    b0, b1 = BEATS['turn']
    ut = _seg(t, b0, b1)
    head = CAM_FACING_COT + 180.0 * ut
    R = (R_st[0], R_st[1] - 0.09 * ut)                       # a little back off the cot edge as he turns (toes clear)
    feet, planted = {}, []
    bm = (b0 + b1) / 2
    for sd, win in (('L', (b0, bm)), ('R', (bm, b1))):   # one foot at a time: never a hop
        u = max(0.0, min(1.0, (t - win[0]) / (win[1] - win[0])))
        rel = (f0[sd][0] - mid[0], f0[sd][1] - mid[1])
        e = _seg(u, 0, 1)                                     # each foot swings round the root (never through
        c = (R_st[0], R_st[1] - 0.09 * e)                     # the other foot), the root easing back off the cot
        p = _rot(c, (c[0] + rel[0], c[1] + rel[1]), 180.0 * e)   # the way the body turns
        lift = 0.05 * math.sin(math.pi * u)
        feet[sd] = (p[0], p[1], lift)
        if u <= 0 or u >= 1:
            planted.append(sd)
    j = V.standing(face)
    j['head_dy'] = -8
    j['head_lean'] = -14.0 * (1 - _seg(t, b0, b0 + 0.3))
    if t < BEATS['step'][0]:
        return face, j, R, head, feet, tuple(planted) or ('L',)
    # the step up: right foot onto the cot, weight forward over it, the left follows; a hand to the wall
    s0, s1 = BEATS['step']
    fl, fr = feet['L'], feet['R']
    up_r = (fr[0] + SILL_R[0], SILL_R[1] - 0.14, COT_TOP)                # note 17: he ends where shot 5 has him (depth 4.0),
    up_l = (fl[0] + SILL_R[0], SILL_R[1], COT_TOP)                       # close under the window, not 0.4 m back from it
    ur = (t - s0) / 0.32
    ul = (t - (s0 + 0.5)) / 0.32
    feet = {'R': __import__('stepup').arc((fr[0], fr[1], 0.0), up_r, ur, 0.07),
            'L': __import__('stepup').arc((fl[0], fl[1], 0.0), up_l, ul, 0.07)}
    planted = tuple(sd for sd, u in (('R', ur), ('L', ul)) if u <= 0 or u >= 1)
    rise = _seg(t, s0 + 0.2, s0 + 0.85)
    e = _seg(t, s0 + 0.1, s1)
    R = (R[0] + (SILL_R[0] - R[0]) * e, R[1] + (SILL_R[1] - R[1]) * e)
    j = V.standing(face)
    j['bob'] = -COT_TOP / mpu * rise + 70.0 * math.sin(math.pi * _seg(t, s0 + 0.15, s0 + 0.95))  # knees bent mid-step
    j['lean'] = 22.0 * math.sin(math.pi * _seg(t, s0 + 0.05, s1 - 0.1))
    k = _seg(t, s0 + 0.3, BEATS['sill'][1])
    js = PC.danny_sill(face)
    for key in ('elL', 'elR', 'wrL', 'wrR'):
        j[key] = tuple(a + (b - a) * k for a, b in zip(j[key], js[key]))
    if k > 0.5:
        j['hand'] = dict(js['hand'])
    toes = _seg(t, BEATS['sill'][0], BEATS['sill'][1])        # up on his toes at the end (danny_sill)
    j['bob'] -= 30.0 * toes
    for sd in 'LR':
        if feet[sd][2] >= COT_TOP - 1e-6 and sd in planted:
            feet[sd] = (feet[sd][0], feet[sd][1], COT_TOP + 30.0 * mpu * toes)
    j['head_dy'] = -8 + 2 * k
    return face, j, R, head, feet, planted or ('R',)


def frame(view, t, out_size=(1080, 1920)):
    import places as PL
    import places_rooms as PR
    import people_parts as PPt
    import stepup as SU
    B, V = PPt.B, PPt.V
    D = PL.load('patriots5')
    sp, j, R, heading, feet, planted = climb(t)
    room = SU.Room(D, view, sp['height'])
    X, neck_y, s, yaw, j = SU.place(room, j, R, heading, feet, planted)
    j['chair_draw'] = lambda *a, **k: None
    B.SS = 1
    cam = B.Cam(1.0, 540, 960)
    img = Image.new('RGBA', out_size, (255, 255, 255, 255))
    lay = Image.new('RGBA', out_size, (0, 0, 0, 0))
    pts = V.person(lay, cam, X, neck_y, s, sp, t, yaw, j)
    pcs = {p.it['kind']: p for p in PL.pieces(D, view)}
    mb = pcs['moonbeam']
    mb.args['blockers'] = [(np.asarray(lay)[..., 3], room.cam_xd(*R)[1] - 0.1)]
    for layer in ('back', 'mid', 'front'):
        pt = PL.painter(D, view, layer)
        if pt:
            pt(img, cam, t)
    pcs['night'].draw(img, cam, t)
    mb.draw(img, cam, t)
    mb.args['blockers'] = []
    pcs['night'].draw(lay, cam, t)
    PR.moon_on(lay, mb, cam, t)
    img.alpha_composite(lay)
    _C['last'] = dict(X=X, neck_y=neck_y, s=s, yaw=yaw, j=j, feet=feet, planted=planted, room=room, pts=pts)
    return img.convert('RGB')


def ankles(view, t):
    """The drawn ankles on screen (None for a lifted foot): for stepup.slides."""
    import views as V
    import places as PL
    import stepup as SU
    D = PL.load('patriots5')
    sp, j, R, heading, feet, planted = climb(t)
    room = SU.Room(D, view, sp['height'])
    X, neck_y, s, yaw, j = SU.place(room, j, R, heading, feet, planted)
    vd, mir = V.snap(yaw)
    m = -1 if (mir and vd not in (0, 180)) else 1
    (ox, oy), _ = V.project((0.0, 0.0, j.get('dz', 0.0)), vd)
    out = {}
    leg = {'L': 'R', 'R': 'L'} if m < 0 else {'L': 'L', 'R': 'R'}
    for sd in 'LR':
        (px, py), _ = V.project(j['foot' + leg[sd]], vd)
        out[sd] = ((X + m * (px + ox) * s, neck_y + (j.get('bob', 0.0) + py + oy) * s)
                   if sd in planted and feet[sd][2] <= COT_TOP + 1e-6 else None)   # not while rising onto his toes
    return out


def clip(out, view='cell_side', secs=None):
    import subprocess
    import tempfile
    secs = secs or BEATS['end']
    with tempfile.TemporaryDirectory() as tmp:
        for f in range(int(secs * FPS)):
            frame(view, f / FPS).save(os.path.join(tmp, f'{f:04d}.png'))
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', os.path.join(tmp, '%04d.png'),
                        '-vf', 'fps=24,scale=720:1280', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '23', out],
                       check=True)
    print(out, f'{os.path.getsize(out) / 1e6:.1f} MB')


def check(view='cell_side'):
    import stepup as SU
    track = [(f / FPS, ankles(view, f / FPS)) for f in range(int(BEATS['end'] * FPS))]
    fs = SU.slides(track)
    print('\n'.join(fs) or 'feet planted: no slides')
    return fs


if __name__ == '__main__':
    a = sys.argv[1:]
    if a and a[0] == 'clip':
        clip(a[1], a[2] if len(a) > 2 else 'cell_side', float(a[3]) if len(a) > 3 else None)
    elif a and a[0] == 'still':
        frame(a[3] if len(a) > 3 else 'cell_side', float(a[2])).save(a[1], quality=90)
        print(a[1])
    elif a and a[0] == 'check':
        check(a[1] if len(a) > 1 else 'cell_side')
