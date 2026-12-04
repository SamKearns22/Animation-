#!/usr/bin/env python3
"""huangderful_s2: Huang-derful section 2 (voice 13.8-23.6 s), staged in notes/huangderful.md "Section 2 staging".
Shot 2 (13.8-20.6 s): the camera beside the red carpet slides with Jensen (Sam Y, 5 Dec): he skips down it, slips
between two senators with an arm round each, a big jump forward, skips to his 12 cheering staff, a small leap and a
grand bow turned partly to us, then arms up and eyes to the sky on "revered". Shot 3 (20.6-23.6 s): the six dancers
in a gentle curve across the doorway, a slow soulful dance on the choir's "ah", all in time (Sam, 5 Dec).
First use: the rehearsal clips (rule 8) of the six new moves, on the real set.

MAP
  skip_pose() ...... a skip: a step-hop on each foot, the free knee driven up, arms swinging high; hop in the air
  jensen() ......... (x, z, joints, mouth, face, yaw, hug) for Jensen at t: his path keys PATH, the moves by beat
  senator() ........ (x, z, joints, face, yaw) for barlow, dunmore, whitcombe: cross, eyes on Jensen
  staff() .......... the 12 staff: places, each their own cheer and beat (rule 94, Sam's Y): phone, clap, fist, arms
  dancer3() ........ shot 3's slow dance, everyone in time (Sam: "Keep them in synchronicity")
  cam_keys() ....... the two shots' cameras as the set's (time, position) keys
  item() ........... a person as one drawing on the set, turned `yaw` (the kit's six views), hands kept for overlays
  hook() ........... everyone in the frame at t (the set calls it)
  people_at() ...... where everyone's feet are (the clip check)

    python3 source/huangderful_s2.py OUTDIR [FPS] [T0 T1]      frames f%05d.png (t = n / FPS)
"""
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import huangderful as HD          # noqa: E402  section 1: the set, the cast, the voice, Jensen's helpers
import people                     # noqa: E402
import moves                      # noqa: E402
import santa_hat                  # noqa: E402  the turned hat (side-on and from behind; scene 1 keeps its own)

NS, V, AS, A = HD.NS, HD.V, HD.AS, HD.A
T2, T3, END2 = 13.8, 20.6, 23.6
BEAT = HD.BEAT
CAST = HD.CAST

# --------------------------------------------------------------------------------------- places (metres, on the set)
SEN = {'barlow': (1.0, 7.2), 'dunmore': (1.0, 8.5), 'whitcombe': (1.7, 9.9)}
HUG = (1.35, 7.85)                       # Jensen between the first two, a little behind them (his arms go round)
_rows = [(1.9, (11.8, 13.8, 15.0, 16.6)), (2.9, (12.6, 14.2, 15.8, 17.4)), (3.9, (12.4, 13.5, 15.1, 16.7))]
STAFF = [(x, z) for x, zs in _rows for z in zs]                     # Sam, 5 Dec: 12 people
CHEER = ['phone', 'clap', 'arms', 'fist', 'clap', 'phone', 'arms', 'phone', 'fist', 'clap', 'phone', 'arms']
CHEER_PH = [0.0, .3, .55, .15, .7, .4, .1, .85, .6, .25, .5, .95]     # each their own beat (rule 94)
CHEER_A = [1.0, .8, 1.1, .9, 1.05, .85, .95, 1.0, 1.15, .9, .8, 1.0]
BOUNCE = {2, 6, 9}                                                  # some bounce on their toes

# Jensen's path: (t, x, z, what). Speeds measured from the plan: a skip about 2.6 m/s; the jump 2.6 m in 0.6 s
# (a 0.44 m rise: g t^2 / 8); the small leap 0.9 m in 0.3 s.
PATH = [(13.8, 0.0, 6.0), (14.3, 1.8, 6.6), (14.45, 1.8, 7.55), (14.55, HUG[0], HUG[1]), (15.95, HUG[0], HUG[1]),
        (16.3, 0.3, 7.85), (16.4, 0.25, 8.2), (17.0, 0.0, 11.0), (17.25, -0.1, 11.4), (17.95, -0.4, 12.6), (18.3, -0.5, 13.5),
        (20.6, -0.5, 13.5)]                # behind Barlow into the gap; out to the side before the jump (clip check)
JUMP = (16.4, 17.0); LEAP = (18.0, 18.3); BOW = (18.4, 19.1); REV = 19.1


def _path(t):
    for (t0, x0, z0), (t1, x1, z1) in zip(PATH, PATH[1:]):
        if t <= t1:
            u = max(0.0, min(1.0, (t - t0) / (t1 - t0)))
            return x0 + (x1 - x0) * u, z0 + (z1 - z0) * u
    return PATH[-1][1:]


def _ease(a, b, t):
    return AS.ease(max(0.0, min(1.0, (t - a) / (b - a))))


# ------------------------------------------------------------------------------------------------------ the skip
moves.GAITS.setdefault('skip', dict(sps=2.7, step=0.95, lift=175, duty=0.42, swing=0.95, bend=1.1, lean=3, float=34,
                                    kick=0.3, bias=0.08))


def skip_pose(sp, t):
    """A skip: the run's step with a hop (float) and a high knee, arms swung high and open (a showman's skip)."""
    j = moves.gait(sp, t, 'skip')
    cyc = (t * 2.7 / 2.0) % 1.0
    for sd, ph in (('L', 0.0), ('R', 0.5)):
        sw = math.sin(2 * math.pi * (cyc + ph))                    # the arm opposite the leg swings up and out
        HD.reach(j, sd, 70 + 55 * max(0.0, sw), 330, 'out')
    j['bob'] = j.get('bob', 0.0) - 26 * abs(math.sin(math.pi * 2 * cyc))   # up on each hop
    return j


# --------------------------------------------------------------------------------------------------------- Jensen
FACE = AS.feeling('proud', 'big')


def _arms(j, sp, degL, degR, r=330):
    for sd, deg in (('L', degL), ('R', degR)):
        A.arm_keys(j, sp, sd, 0.0, [(0.0, HD._wide(j, sd, deg, r))])


def jensen(t):
    """(x, z, joints, mouth, face, yaw, hug) at t (shot 2)."""
    sp = CAST['huang']
    x, z = _path(t)
    face = dict(FACE, blink=1.0 if (t % 3.1) < .12 else 0.0)
    yaw, hug = 72.0, False                                          # skipping down the carpet: seen side-on
    lift = 0.0
    if t < 14.55 or 16.38 <= t < JUMP[0] or 17.0 + 0.25 <= t < LEAP[0]:
        j = skip_pose(sp, t - T2)
        if t < 14.55:
            yaw = 72.0 - 58.0 * _ease(14.3, 14.55, t)               # turning to us as he slots in
    elif t < 15.95:                                                 # arms round the two senators
        hug, yaw = True, 0.0
        j = V.standing(sp)
        out = 0.74 / V.M_PER_UNIT                                   # their far shoulders, 0.74 m either side
        sway = math.sin(math.pi * max(0.0, min(1.0, (t - 15.1) / 0.6))) if t > 15.1 else 0.0   # "hearings"
        for sd, sg in (('L', -1), ('R', 1)):                        # the arm lies ON TOP of their shoulders, so it
            sh = j['sh' + sd]                                       # shows above them; the hand grips the far one
            V.arm_to(j, sd, (sg * out, sh[1] - 12, sh[2] - 20), 'up', 'grip')
        j['shL'] = (j['shL'][0], j['shL'][1] - 14, j['shL'][2]); j['shR'] = (j['shR'][0], j['shR'][1] - 14, j['shR'][2])
        j['_sway'] = 5.0 * sway
        j['head_roll'] = -6.0 * sway
        face['head_turn'] = -18 * sway
    elif t < 16.38:                                                 # lets go, two quick steps
        j = skip_pose(sp, t - T2)
        yaw = 72.0 * _ease(15.95, 16.2, t)
    elif t < 17.0 + 0.25:                                           # the big jump (16.4-17.0) and the landing
        j = V.standing(sp)
        if t < JUMP[1]:
            u = (t - JUMP[0]) / (JUMP[1] - JUMP[0])
            lift = 0.44 * 4 * u * (1 - u) / V.M_PER_UNIT              # a true arc: up 0.44 m at the top
            split = math.sin(math.pi * u)
            for sd, sg in (('L', 1), ('R', -1)):                    # legs split fore and aft, arms flung out
                f = j['foot' + sd]
                j['foot' + sd] = (f[0], f[1] - 90 * split, f[2] + sg * 260 * split)
            _arms(j, sp, 150 - 20 * (1 - split), 125 + 15 * split, 345)
            face['brow_up'] = face.get('brow_up', 0.0) + 0.02
        else:                                                       # knees take the weight, then he rises
            k = math.sin(math.pi * min(1.0, (t - JUMP[1]) / 0.25))
            j['bob'] = 70 * k
            j['lean'] = 6 * k
            _arms(j, sp, 120 - 30 * k, 120 - 30 * k, 340)
    elif t < BOW[0]:                                                # the small leap in front of the staff
        j = V.standing(sp)
        if t < LEAP[1]:
            u = (t - LEAP[0]) / (LEAP[1] - LEAP[0])
            lift = 0.11 * 4 * u * (1 - u) / V.M_PER_UNIT
        else:
            j['bob'] = 40 * math.sin(math.pi * min(1.0, (t - LEAP[1]) / 0.1))
        yaw = 72.0 - 32.0 * _ease(LEAP[0], BOW[0], t)
        _arms(j, sp, 110, 110, 340)
    elif t < REV:                                                   # the grand bow, turned 40 degrees to us
        yaw = 40.0
        j = V.standing(sp)
        down = _ease(BOW[0], BOW[0] + 0.35, t) * (1 - _ease(BOW[1] - 0.1, BOW[1] + 0.2, t))
        j['lean'] = 38 * down                                       # from the hips
        j['nod'] = 10 * down
        V.arm_to(j, 'R', (40 - 200 * down, j['shR'][1] + 260, j['shR'][2] + 140 * down), 'down', 'palm')   # sweeps across
        A.arm_keys(j, sp, 'L', 0.0, [(0.0, HD._wide(j, 'L', 80 + 40 * down, 340))])      # the other flung back
        face['brow_up'] = face.get('brow_up', 0.0) + 0.01
    else:                                                           # "revered": arms up into the V, eyes to the sky
        yaw = 40.0 - 25.0 * _ease(REV, REV + 0.4, t)
        j = V.standing(sp)
        k = _ease(REV, REV + 0.35, t)
        shimmer = 2.5 * math.sin(t * 2 * math.pi * 6) * k
        _arms(j, sp, 60 + 98 * k + shimmer, 60 + 98 * k - shimmer, 340)
        j['lean'] = -6 * k
        j['nod'] = -2 * k                   # eyes up to the sky (Sam's note); the kit lifts the head off the neck past
        #                                     about -3 (a head thrown back is not drawn yet: noted for a kit job)
        face['gaze_dy'] = -0.8 * k
    j['bob'] = j.get('bob', 0.0) - lift
    o = float(HD.OPEN[min(len(HD.OPEN) - 1, int(t * 100))]) if t * 100 < len(HD.OPEN) else 0.0
    m = 'v:rest' if o < .08 else 'v:etc' if o < .2 else 'v:E' if o < .35 else 'v:O' if o < .6 else 'v:AI'
    return x, z, j, m, face, yaw, hug


# -------------------------------------------------------------------------------------------------------- senators
def _toward(x, z, tx, tz, C):
    """The yaw (the kit's: 0 faces the lens, + faces screen right) of someone at (x, z) facing (tx, tz)."""
    d = np.array([tx - x, 0.0, tz - z]); d /= max(1e-6, np.linalg.norm(d))
    r, _, f = C
    return math.degrees(math.atan2(d @ r, d @ -f))


def senator(name, t, B):
    sp = CAST[name]
    x, z = SEN[name]
    jx, jz = _path(t)
    hugged = name in ('barlow', 'dunmore') and 14.55 <= t < 15.95
    pull = _ease(14.5, 14.75, t) * (1 - _ease(15.9, 16.2, t)) if name in ('barlow', 'dunmore') else 0.0
    z += (0.15 if name == 'barlow' else -0.15) * pull               # pulled in by his arm
    face = dict(AS.feeling('irritated', 'clear' if name == 'whitcombe' else 'big'))
    face['blink'] = 1.0 if ((t + len(name)) % 3.6) < .12 else 0.0
    if name == 'dunmore':
        j = moves.pose(sp, 'arms_folded')
    elif name == 'whitcombe':
        j = moves.pose(sp, 'hips')
    else:
        j = V.standing(sp)
    yaw = 0.0 if hugged else max(-60.0, min(60.0, _toward(x, z, jx, jz, B)))
    look = max(-1.0, min(1.0, _toward(x, z, jx, jz, B) / 60.0 - yaw / 60.0))
    face['head_turn'] = 30 * look
    if hugged:
        lean_away = -4.0 if name == 'barlow' else 0.0              # Barlow leans away, no help given
        j['_sway'] = (5.0 if name == 'barlow' else -5.0) * pull + lean_away
        face['head_turn'] = 22 if name == 'barlow' else -22         # glaring at him
    if name == 'barlow' and t > REV:                                # brushes his shoulder off
        k = math.sin(math.pi * min(1.0, (t - REV) / 0.8))
        V.arm_to(j, 'R', (-60, j['shL'][1] + 20, j['shL'][2] + 60), 'down', 'palm') if k > 0.2 else None
    return x, z, j, face, yaw


# ----------------------------------------------------------------------------------------------------------- staff
_STAFF_SP = None


def staff_sp(i):
    global _STAFF_SP
    if _STAFF_SP is None:
        d = people.crowds('huangderful')['staff']
        _STAFF_SP = [people.crowd_person(d, k) for k in range(len(STAFF))]
    return _STAFF_SP[i]


def staff(i, t, B):
    sp = staff_sp(i)
    x, z = STAFF[i]
    jx, jz = _path(t)
    tb = (t - HD.MOST) / BEAT + CHEER_PH[i]
    a = CHEER_A[i]
    j = V.standing(sp)
    kind = CHEER[i]
    peak = 1.0 + 0.15 * _ease(REV, REV + 0.3, t)                    # the cheer peaks as he rises
    if kind == 'arms':
        w = math.sin(math.pi * tb)
        HD.reach(j, 'L', min(172, (150 + 14 * w) * peak), 330, 'out'); HD.reach(j, 'R', min(172, (150 - 14 * w) * peak), 330, 'out')
    elif kind == 'fist':
        up = abs(math.sin(math.pi * tb * 0.5))
        HD.reach(j, 'R', min(175, (120 + 50 * up * a) * peak), 300, 'out')
    elif kind == 'clap':
        gap = 70 * abs(math.sin(math.pi * tb * 2)) * a              # two claps a beat
        for sd, sg in (('L', -1), ('R', 1)):
            sh = j['sh' + sd]
            V.arm_to(j, sd, (sg * (8 + gap), sh[1] + 150, sh[2] + 180), 'down', 'palm')
    else:                                                           # phone held up, filming him
        sh = j['shR']
        V.arm_to(j, 'R', (sh[0] - 40, sh[1] - 120 * peak, sh[2] + 220), 'down', 'grip')
    if i in BOUNCE:
        j['bob'] = -18 * abs(math.sin(math.pi * tb))
    yaw = max(-70.0, min(70.0, _toward(x, z, jx, jz, B)))
    face = dict(AS.feeling('proud', 'big' if i % 3 else 'clear'), blink=1.0 if ((t + i * .9) % 3.3) < .12 else 0.0)
    face['head_turn'] = 30 * max(-1.0, min(1.0, (_toward(x, z, jx, jz, B) - yaw) / 60.0))
    mouth = 'v:O' if kind in ('arms', 'fist') and (int(tb) % 2 == 0) else 'v:E'    # cheering
    return x, z, j, face, yaw, mouth, kind == 'phone'


# ---------------------------------------------------------------------------------------------- shot 3: the dancers
ARC = [(-1.75, 3.0), (-1.15, 2.4), (-0.55, 2.05), (0.55, 2.05), (1.15, 2.4), (1.75, 3.0)]   # Sam's 3: a gentle curve
LENS = {2: 2.2, 3: 1.4}      # each shot's lens against the set's own (a longer lens: people bigger, the set closer behind)
F0 = NS.F


def dancer3(name, idx, t):
    """Slow and soulful on the choir's "ah", half time, every dancer in time with the others (Sam, 5 Dec)."""
    sp = CAST[name]
    j = V.standing(sp)
    tb = (t - HD.MOST) / BEAT
    w = math.sin(math.pi * tb / 2)                                  # one side every two beats
    up = 0.5 + 0.5 * math.sin(math.pi * tb / 4)                     # arms float up and down over four beats
    HD.reach(j, 'L', 70 + 95 * up, 320, 'out')
    HD.reach(j, 'R', 70 + 95 * (1 - up), 320, 'out')
    j['_sway'] = 4.0 * w
    j['head_roll'] = -2.5 * w
    j['bob'] = 0.0
    face = dict(AS.feeling('sincere', 'clear'), blink=1.0 if ((t + idx * .7) % 3.4) < .12 else 0.0,
                head_turn=6 * w)
    return j, face


# --------------------------------------------------------------------------------------------------------- cameras
def cam_keys():
    """Shot 2: beside the carpet on the sign's side, x -5.0, 1.6 m up, a little ahead of Jensen and aimed back across
    the carpet at him (about 25 degrees back towards the doors), sliding with him and easing to a stop on "revered".
    Shot 3: in front of the dancers at 1.6 m, a slow push in."""
    zs = [(13.8, 8.8), (14.6, 10.3), (15.9, 10.6), (16.4, 11.0), (17.0, 13.0), (18.0, 15.2), (18.6, 16.1),
          (19.4, 16.4), (20.6, 16.5)]
    shot2 = ([(0.0, (-5.5, 1.45, zs[0][1]))] + [(t, (-5.5, 1.45, z)) for t, z in zs] + [(40.0, (-5.5, 1.45, zs[-1][1]))],
             [(0.0, (0.4, 1.05, zs[0][1] - 2.0))] + [(t, (0.4, 1.05, z - 2.0)) for t, z in zs] +
             [(40.0, (0.4, 1.05, zs[-1][1] - 2.0))])
    shot3 = ([(0.0, (0.0, 1.5, 7.4)), (T3, (0.0, 1.5, 7.4)), (END2, (0.0, 1.5, 6.6)), (40.0, (0.0, 1.5, 6.6))],
             [(0.0, (0.0, 1.05, 2.4)), (40.0, (0.0, 1.05, 2.4))])
    return shot2, shot3


# ------------------------------------------------------------------------------------------------------------ draw
def item(sp, name, wx, wz, j, mouth, C, B, t, yaw, extra=None, hat=False, keep=None, phone=False):
    """A person on the set, turned `yaw`; `keep` gets (tile, origin, scale, hand points) for a hand overlay."""
    sp = dict(sp); extra = dict(extra or {}); turn = extra.pop('head_turn', 0.0); sp.update(extra)
    if mouth:
        sp['mouth'] = mouth
    if 'kit_face' in sp and sp['kit_face'].get('lip'):
        sp.setdefault('lips', True); sp.setdefault('lip_c', sp['kit_face']['lip'])
    px, py, pz = NS.proj(np.array([wx, 0.0, wz]), C, B)
    if pz < 1:
        return None
    sx, sy = NS.to_screen(px, py, pz)
    ppm = NS.F / pz
    s = V.M_PER_UNIT * sp['height'] / 1.75 * ppm
    j = dict(j); sway = j.pop('_sway', 0.0); bob = j.get('bob', 0.0)
    if hat:
        j['head_props'] = list(j.get('head_props', [])) + [santa_hat.santa_prop(6 * math.sin(t * 9))]

    def draw(img):
        HD.shadow(img, sx, sy, 0.7 * ppm * .5 * (1.0 if bob > -60 else 0.7))
        sr = max(s, 0.3)
        W2, H2 = int(1500 * sr) + 40, int(1800 * sr) + 40
        fx, fy = W2 // 2, int(1650 * sr)
        tile = Image.new("RGBA", (W2, H2), (0, 0, 0, 0))
        pts = HD.V_.person(tile, HD.CAM2, fx, fy - 928 * sr, sr, sp, t, yaw, j, head_yaw=turn)
        ny = fy - 928 * sr
        hands = [(fx + pts[k][0] * sr, ny + pts[k][1] * sr) for k in ('wrL', 'wrR') if k in pts]
        if phone and 'wrR' in pts:
            d = ImageDraw.Draw(tile)
            hx, hy = hands[-1]
            d.rounded_rectangle((hx - 16 * sr * 2, hy - 60 * sr * 2, hx + 16 * sr * 2, hy - 4 * sr * 2), 6 * sr * 2,
                                fill=(24, 26, 30, 255), outline=(10, 10, 12, 255), width=max(1, int(3 * sr)))
        if sway:
            tile = tile.rotate(sway, resample=Image.BICUBIC, center=(fx, fy))
        k = 1.0
        if sr > s:
            k = s / sr
            tile = tile.resize((max(1, int(tile.width * k)), max(1, int(tile.height * k))), Image.LANCZOS)
        ox, oy = int(round(sx - fx * k)), int(round(sy - fy * k))
        img.alpha_composite(tile, (ox, oy))
        if keep is not None:
            keep[:] = [tile, (ox, oy), [(hx * k, hy * k) for hx, hy in hands], 46 * s]
    return (pz, "custom", draw)


def hands_over(keep, pz):
    """Jensen's hands drawn again over the senators' far shoulders (his arms pass behind them: an arm round)."""
    def draw(img):
        if not keep:
            return
        tile, (ox, oy), hands, r = keep
        m = Image.new("L", tile.size, 0)
        dm = ImageDraw.Draw(m)
        for hx, hy in hands:
            dm.ellipse((hx - r, hy - r, hx + r, hy + r), fill=255)
        part = Image.new("RGBA", tile.size, (0, 0, 0, 0))
        part.paste(tile, (0, 0), m)
        img.alpha_composite(part, (ox, oy))
    return (pz, "custom", draw)


def hook(t, C, B):
    items = []
    if t < T3:
        x, z, j, m, face, yaw, hug = jensen(t)
        keep = []
        it = item(CAST['huang'], 'huang', x, z, j, m, C, B, t, yaw, face, hat=True, keep=keep)
        if it:
            items.append(it)
            if hug:
                items.append(hands_over(keep, it[0] - 0.6))
        for name in SEN:
            sx, sz, sj, sf, syaw = senator(name, t, B)
            it = item(CAST[name], name, sx, sz, sj, 'v:rest', C, B, t, syaw, sf)
            if it:
                items.append(it)
        for i in range(len(STAFF)):
            x, z, j, face, yaw, mouth, ph = staff(i, t, B)
            it = item(staff_sp(i), f'staff{i}', x, z, j, mouth, C, B, t, yaw, face, phone=ph)
            if it:
                items.append(it)
    else:
        for idx, (name, (x, z)) in enumerate(zip(('xia', 'lin', 'mei', 'yan', 'jing', 'hua'), ARC)):
            j, face = dancer3(name, idx, t)
            it = item(CAST[name], name, x, z, j, 'v:etc', C, B, t, 0.0, face)
            if it:
                items.append(it)
    return items


def people_at(t):
    if t >= T3:
        return [(n, x, z) for n, (x, z) in zip(('xia', 'lin', 'mei', 'yan', 'jing', 'hua'), ARC)]
    x, z = _path(t)
    out = [('huang', x, z)]
    for name in SEN:
        out.append((name,) + SEN[name])
    out += [(f'staff{i}', x_, z_) for i, (x_, z_) in enumerate(STAFF)]
    return out


def setup(t):
    """Point the set at this section at time t: the shot's camera (a cut at T3), its people, no words yet."""
    shot2, shot3 = cam_keys()
    NS.CAM, NS.TGT = shot2 if t < T3 else shot3
    NS.F = F0 * LENS[2 if t < T3 else 3]
    NS.HOOK, NS.POST = hook, _paper


def _paper(img, t):
    import house_look                               # the paper look on every frame (rule S7)
    return house_look.apply(img.convert('RGB')).convert('RGB')


def clip_check(fps=12):
    """Nobody stands in scenery or in anyone else (the set's own check, note 11), over both shots."""
    return NS.set_clashes() + NS.clip_faults(people_at, [T2 + n / fps for n in range(int((END2 - T2) * fps))])


def render_one(args):
    setup(args[0] / args[1])
    return NS.render(args)


if __name__ == "__main__":
    out = sys.argv[1]; fps = int(sys.argv[2]) if len(sys.argv) > 2 else 12
    t0, t1 = (float(sys.argv[3]), float(sys.argv[4])) if len(sys.argv) > 4 else (T2, END2)
    os.makedirs(out, exist_ok=True)
    if 'Override' not in sys.argv:
        faults = clip_check()
        if faults:
            print('\n'.join(faults)); sys.exit('clip check: fix these first')
    frames = [(n, fps, out) for n in range(int(round(t0 * fps)), int(round(t1 * fps)))]
    from multiprocessing import Pool
    with Pool(4) as p:
        p.map(render_one, frames, chunksize=2)
