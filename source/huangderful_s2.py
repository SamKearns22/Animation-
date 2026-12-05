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
  people_at() ...... where everyone's feet are (the shared feet check: clipcheck.render_gate)
  look_at() ........ a body turn at least three-quarter towards whoever they watch, the head the rest (note 31)
  hug_sway() ....... one sway for Jensen and the two senators in his arms (touching: the arms stay on)
  SIDE ............. -1: the shot turned round (Sam's note 28); the tables are written for +1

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
import santa_hat                  # noqa: E402
import touching as TC             # noqa: E402  one person's hand on another (Sam's Y, 5 Dec, note 27)  the turned hat (side-on and from behind; scene 1 keeps its own)

NS, V, AS, A = HD.NS, HD.V, HD.AS, HD.A
T2, T3, END2 = 12.3, 20.6, 23.6     # (Sam, 5 Dec, note 35: section 2 starts where section 1 ends, the song unbroken; was 13.8)
STRUT = 13.5                        # until then Jensen dances down the carpet towards the senators (note 35), then skips
BEAT = HD.BEAT
CAST = HD.CAST

# --------------------------------------------------------------------------------------- places (metres, on the set)
# Note 53 (Sam, 5 Dec, on animatic 3: "His run in part 2 has become stilted, you may need to move the senators and
# staff down a little bit so he can prance and dance along properly"): why it was stilted: from 13.5 s he stood beside
# Barlow already, so his skip went straight away from the lens (x 0.75 -> 1.8, z 6.75 -> 6.6) with the legs skipping
# at full pace on the spot, then darted 1 m in 0.15 s. The senators and the staff now stand DOWN metres further down
# the carpet, the skip runs along it, and the feet are matched to the ground he really covers (skip_pose).
DOWN = 1.6
SEN = {'barlow': (0.8, 7.5 + DOWN), 'dunmore': (1.17, 8.52 + DOWN), 'whitcombe': (1.0, 9.1 + DOWN)}   # note 54 (Sam, 5 Dec:
#   "Make sure that third senator is standing with the other two and part of proceedings somehow!"): Whitcombe stands
#   at Dunmore's shoulder (0.6 m, was 1 m and a body width apart on screen), and wags her finger at him (senator())
SEN_BACK = {'barlow': (0.7, 7.15 + DOWN), 'dunmore': (1.45, 8.6 + DOWN)}   # where they step back to as he lets go
#   (Dunmore back and out, away from Whitcombe at his shoulder)
# Where the arm round them draws them in (the touching tool measured the reach: Barlow's far shoulder was 0.68 m from
# Jensen's shoulder with the arm reaching 0.61 m; now beside him across the picture, each half a step nearer the lens).
SEN_HUG = {'barlow': (0.85, 7.62 + DOWN), 'dunmore': (1.15, 8.4 + DOWN)}
HUG = (1.45, 7.85 + DOWN)                # Jensen between the first two, a little behind them (his arms go round)
_rows = [(1.9, (11.8, 13.8, 15.0, 16.6)), (2.9, (12.6, 14.2, 15.8, 17.4)), (3.9, (12.4, 13.5, 15.1, 16.7))]
STAFF = [(x, z) for x, zs in _rows for z in zs]                     # Sam, 5 Dec: 12 people
STAFF[1], STAFF[3], STAFF[6] = (1.9, 14.0), (1.9, 16.0), (2.9, 15.6)  # clear of the snow clumps on the turned side (note 28)
N_STAFF = len(STAFF)                                                 # the first crowd (people file: staff)
STAFF += [(4.9, 13.0), (2.4, 17.0), (3.4, 11.6), (4.9, 15.2), (4.4, 14.3), (4.4, 16.0)]   # note 50 (Sam, 5 Dec: "Add
#   more employees (white male tech bros)"): six more, the people file's techbros, in the gaps between the rows
STAFF = [(x, z + DOWN) for x, z in STAFF]                            # note 53: the crowd moved down with the senators
STAFF[0], STAFF[2], STAFF[5] = (2.4, 13.6), (1.4, 17.1), (2.9, 15.6)   # moved down, three were in snow clumps: the nearest
#   clear places (clip check)
STAFF += [(2.4, 14.9), (1.4, 14.2), (4.8, 13.7), (4.0, 19.2), (1.4, 19.2), (5.0, 19.2), (5.0, 12.8), (1.2, 12.6)]   # note 56
#   (Sam, 5 Dec: "Please add more white tech bros to the employee crowd"): eight more of the people file's techbros, in
#   the gaps (2.4, 14.9) and round the back and the edges of the crowd, 0.8 m or more from anyone and clear of the bow spot
CHEER = ['phone', 'clap', 'arms', 'fist', 'clap', 'phone', 'arms', 'phone', 'fist', 'clap', 'phone', 'arms', 'fist', 'phone', 'arms', 'fist', 'clap', 'phone',
         'clap', 'fist', 'arms', 'phone', 'fist', 'clap', 'phone', 'arms']                         # (note 56: eight more)
CHEER_PH = [0.0, .3, .55, .15, .7, .4, .1, .85, .6, .25, .5, .95, .35, .8, .05, .65, .2, .45,
            .75, .12, .48, .92, .22, .62, .38, .88]     # each their own beat (rule 94)
CHEER_A = [1.0, .8, 1.1, .9, 1.05, .85, .95, 1.0, 1.15, .9, .8, 1.0, 1.2, 1.0, 1.1, 1.15, .95, 1.0,
           .9, 1.1, 1.0, .85, 1.15, 1.05, .95, 1.1]
BOUNCE = {2, 6, 9, 12, 15, 19, 23}                                                 # some bounce on their toes

# Jensen's path: (t, x, z, what). Speeds measured from the plan: a skip about 2.6 m/s; the jump 2.6 m in 0.6 s
# (a 0.44 m rise: g t^2 / 8); the small leap 0.9 m in 0.3 s.
# (12.3-13.5, note 35: he struts from in front of the dancers, where section 1 leaves him, towards the senators)
PATH = [(12.3, 0.0, 6.3), (13.5, 0.4, 7.05),               # the strut, along the carpet at its own pace (0.74 m/s)
        (14.3, 1.6, 8.9), (14.55, HUG[0], HUG[1]),           # note 53: the skip runs 2.2 m along the carpet (2.7 m/s),
        (16.08, HUG[0], HUG[1]),                             # behind Barlow, and slots in between the two
        (16.32, 0.75, 9.9), (16.42, 0.4, 10.25), (17.0, 0.0, 12.6), (17.25, 0.4, 13.0), (17.95, 0.3, 14.2),
        (18.3, 0.3, 15.1), (20.6, 0.3, 15.1)]                 # out in front of the three before the jump; clear of
#                                                               the snow clump at z 13.4 (clip check)
JUMP = (16.42, 17.0); LEAP = (18.0, 18.3); BOW = (18.4, 19.1); REV = 19.1


SIDE = -1      # Sam, 5 Dec (note 28): "I'd like this scene to 180": the whole shot mirrored across the carpet's middle
#                (camera on the other side, x +5.5; everyone's x turned over); +1 is the first test clips' side


def _path(t):
    for (t0, x0, z0), (t1, x1, z1) in zip(PATH, PATH[1:]):
        if t <= t1:
            u = max(0.0, min(1.0, (t - t0) / (t1 - t0)))
            return SIDE * (x0 + (x1 - x0) * u), z0 + (z1 - z0) * u
    return SIDE * PATH[-1][1], PATH[-1][2]


def _ease(a, b, t):
    return AS.ease(max(0.0, min(1.0, (t - a) / (b - a))))


# ------------------------------------------------------------------------------------------------------ the skip
moves.GAITS.setdefault('skip', dict(sps=2.7, step=0.95, lift=175, duty=0.42, swing=0.95, bend=1.1, lean=3, float=34,
                                    kick=0.3, bias=0.08))


def strut_pose(sp, t):
    """Note 35 (Sam, 5 Dec: "He can be dancing down the aisle towards the senators"): a showman's strut on the beat,
    down the carpet at the path's pace (0.73 m/s: 2.2 steps a second, 0.33 m each, so the feet never slide), a bounce
    on every step, the arms flourishing up and out in turn, the shoulders rolling."""
    sps, step = 2.2, 0.33
    j = moves.gait(sp, t, 'walk', stride=step / V.M_PER_UNIT, steps_per_s=sps)
    cyc = (t * sps / 2.0) % 1.0
    for sd, ph in (('L', 0.0), ('R', 0.5)):
        sw = math.sin(2 * math.pi * (cyc + ph))
        HD.reach(j, sd, 115 + 55 * max(0.0, sw), 330, 'out')    # one arm sweeps up over his head as its side steps
    j['bob'] = j.get('bob', 0.0) - 14 * abs(math.sin(math.pi * 2 * cyc))
    j['head_roll'] = 4.0 * math.sin(2 * math.pi * cyc)
    return j


def _travel(t, dt=0.03):
    """(speed m/s, yaw) of Jensen's path at t, the yaw facing the way he goes (written for the first side, as jensen's;
    side-on to a little away from us at most, 95, so his face still reads; 72 straight along the carpet, as before)."""
    (xa, za), (xb, zb) = _path(t - dt), _path(t + dt)
    dx, dz = SIDE * (xb - xa), zb - za
    sp = math.hypot(dx, dz) / (2 * dt)
    if sp < 1e-3:
        return 0.0, 72.0
    return sp, max(30.0, min(95.0, _toward(0.0, 0.0, dx, dz, _CHECK_B) + 7.0))


def skip_pose(sp, t, speed=None):
    """A skip: the run's step with a hop (float) and a high knee, arms swung high and open (a showman's skip).
    `speed` (m/s, note 53): the step is sized to the ground he really covers at the skip's cadence, so the planted
    foot stays put (before: 0.95 m steps whatever the pace, so at 1.3 m/s he skipped on the spot and his feet slid)."""
    g = moves.GAITS['skip']
    stride = None if speed is None else max(0.35, min(1.15, speed / g['sps'])) / V.M_PER_UNIT
    j = moves.gait(sp, t, 'skip', stride=stride)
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


def hug_sway(t):
    """The squeeze-and-sway on "hearings" (15.1-15.7 s): one sway for all three, so the arms stay on."""
    return 5.0 * math.sin(math.pi * max(0.0, min(1.0, (t - 15.1) / 0.6))) if 15.1 < t < 15.7 else 0.0


def jensen(t):
    """(x, z, joints, mouth, face, yaw, hug) at t (shot 2)."""
    sp = CAST['huang']
    x, z = _path(t)
    face = dict(FACE, blink=1.0 if (t % 3.1) < .12 else 0.0)
    yaw, hug = 72.0, False                                          # skipping down the carpet: seen side-on
    lift = 0.0
    if t < STRUT:                                                   # note 35: dancing down the carpet to them
        j = strut_pose(sp, t - T2)
    elif t < 14.55 or 16.42 <= t < JUMP[0] or 17.0 + 0.25 <= t < LEAP[0]:
        speed, yaw = _travel(t)                                     # note 53: facing the way he goes, feet matched
        j = skip_pose(sp, t - T2, speed)
        if t < 14.55:
            yaw = yaw + (14.0 - yaw) * _ease(14.3, 14.55, t)        # turning to us as he slots in
    elif t < 15.95:                                                 # arms round the two senators
        hug, yaw = True, 0.0
        j = V.standing(sp)
        sway = math.sin(math.pi * max(0.0, min(1.0, (t - 15.1) / 0.6))) if t > 15.1 else 0.0   # "hearings"
        j['shL'] = (j['shL'][0], j['shL'][1] - 14, j['shL'][2]); j['shR'] = (j['shR'][0], j['shR'][1] - 14, j['shR'][2])
        j['_sway'] = hug_sway(t)
        j['head_roll'] = -6.0 * sway
        face['head_turn'] = -18 * sway
    elif t < 16.42:                                                 # lets go, two quick steps
        speed, ty = _travel(max(t, 16.1))
        j = skip_pose(sp, t - T2, speed)
        yaw = ty * _ease(15.95, 16.2, t)
    elif t < 17.0 + 0.25:                                           # the big jump (16.4-17.0) and the landing
        j = V.standing(sp)
        if t < JUMP[1]:
            u = (t - JUMP[0]) / (JUMP[1] - JUMP[0])
            lift = 0.44 * 4 * u * (1 - u) / V.M_PER_UNIT              # a true arc: up 0.44 m at the top
            split = math.sin(math.pi * u)
            for sd, sg in (('L', 1), ('R', -1)):                    # legs split fore and aft, arms flung out
                f = j['foot' + sd]
                j['foot' + sd] = (f[0], f[1] - 90 * split, f[2] + sg * 260 * split)
            # arms fore and aft with the legs, as a leap reads from the side (note 49's round, 5 Dec: flung out to
            # the sides, the near arm crossed his face once the closer lens of note 45 showed him big, 16.7-16.9 s)
            for sd, fwd in (('R', 1), ('L', -1)):
                sh = j['sh' + sd]
                up = 120 if fwd > 0 else 60
                A.arm_keys(j, sp, sd, 0.0, [(0.0, ((sh[0] + (40 if sd == 'R' else -40) * split, sh[1] - up * split
                                                    + 150 * (1 - split), sh[2] + fwd * 300 * split), 'down', 'palm'))])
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
        down = _ease(BOW[0], BOW[0] + 0.35, t) * (1 - _ease(BOW[1] - 0.1, BOW[1] + 0.2, t))
        j = moves.bow(sp, 42 * down)                                # the shared bow (note 32): from the hips, hips back,
        #                                                             jacket on the legs; the head tips with the trunk
        #                                                             in 3D and drops a little more (the head-tip kit)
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
        j['nod'] = -9 * k                   # head back, eyes up to the sky (Sam's note): about 32 degrees back with the
        #                                     lean, the head tipped in 3D on its neck (the head-tip kit, note 32)
        face['gaze_dy'] = -0.8 * k
    j['bob'] = j.get('bob', 0.0) - lift
    j['tip3d'] = True                       # his head is the solid head that tips, every frame (no change of look mid-shot)
    o = float(HD.OPEN[min(len(HD.OPEN) - 1, int(t * 100))]) if t * 100 < len(HD.OPEN) else 0.0
    m = 'v:rest' if o < .08 else 'v:etc' if o < .2 else 'v:E' if o < .35 else 'v:O' if o < .6 else 'v:AI'
    return x, z, j, m, face, SIDE * yaw, hug        # yaw written for the first side (+ = facing screen right there)


# -------------------------------------------------------------------------------------------------------- senators
def look_at(x, z, tx, tz, B, most=70.0):
    """(yaw, head turn) for someone at (x, z) watching (tx, tz) (Sam's note 31: the staff faced us). Facing someone who
    stands to one side of us but near our line of sight is a turn the drawing snaps to the front view, which reads as
    looking at the camera; so the body turns at least three-quarter towards them (their side of the picture), and the
    head and eyes take the rest."""
    raw = _toward(x, z, tx, tz, B)
    side = float(np.dot(np.array([tx - x, 0.0, tz - z]), B[0]))      # where they are across the picture (metres)
    if abs(side) < 0.25:
        return max(-most, min(most, raw)), 0.0
    sg = 1.0 if side > 0 else -1.0
    yaw = sg * max(45.0, min(most, abs(raw)))
    return yaw, sg * 25.0


def _toward(x, z, tx, tz, C):
    """The yaw (the kit's: 0 faces the lens, + faces screen right) of someone at (x, z) facing (tx, tz)."""
    d = np.array([tx - x, 0.0, tz - z]); d /= max(1e-6, np.linalg.norm(d))
    r, _, f = C
    return math.degrees(math.atan2(d @ r, d @ -f))


def senator(name, t, B):
    sp = CAST[name]
    x, z = SEN[name]
    x *= SIDE
    jx, jz = _path(t)
    hugged = name in ('barlow', 'dunmore') and 14.55 <= t < 15.95
    if name in SEN_HUG:              # tugged in by his arm; as he lets go they step back from him, crossly
        pull, back = _ease(14.55, 14.8, t) * (1 - _ease(15.95, 16.12, t)), _ease(15.95, 16.12, t)
        hx, hz = SEN_HUG[name]; hx *= SIDE
        bx, bz = SEN_BACK[name]; bx *= SIDE
        x, z = x + (hx - x) * pull + (bx - x) * back, z + (hz - z) * pull + (bz - z) * back
    face = dict(AS.feeling('irritated', 'clear' if name == 'whitcombe' else 'big'))
    face['blink'] = 1.0 if ((t + len(name)) % 3.6) < .12 else 0.0
    if name == 'dunmore':
        j = moves.pose(sp, 'arms_folded')
    elif name == 'whitcombe':
        j = moves.pose(sp, 'hips')
    else:
        j = V.standing(sp)
    yaw, turn = (0.0, 0.0) if hugged else look_at(x, z, jx, jz, B, 60.0)
    face['head_turn'] = turn
    if hugged:                       # held in the hug they sway WITH him (his arm holds them), Barlow stiffly
        j['_sway'] = hug_sway(t) - (1.5 if name == 'barlow' else 0.0)
        face['head_turn'] = 22 if name == 'barlow' else -22         # glaring at him
    if name == 'whitcombe':                                         # note 54: she glares through the hug, hands on
        k = math.sin(math.pi * max(0.0, min(1.0, (t - 16.12) / 0.8)))   # her hips; as he bursts out of it and leaps
        if k > 0.0:                                                 # right past her she rears back from him, startled
            j['lean'] = j.get('lean', 0.0) - 13.0 * k              # then cross (cause and effect: his leap, her recoil)
            j['nod'] = j.get('nod', 0.0) - 5.0 * k
            face = dict(AS.feeling('startled' if t < 16.5 else 'irritated', 'big'), blink=face['blink'],
                        head_turn=face.get('head_turn', 0.0))
    if name == 'barlow' and t > REV:                                # brushes his shoulder off
        k = math.sin(math.pi * min(1.0, (t - REV) / 0.8))
        V.arm_to(j, 'R', (-60, j['shL'][1] + 20, j['shL'][2] + 60), 'down', 'palm') if k > 0.2 else None
    return x, z, j, face, yaw


# ----------------------------------------------------------------------------------------------------------- staff
_STAFF_SP = None


def staff_sp(i):
    global _STAFF_SP
    if _STAFF_SP is None:
        cr = people.crowds('huangderful')
        _STAFF_SP = [people.crowd_person(cr['staff'], k) for k in range(N_STAFF)] + \
            [people.crowd_person(cr['techbros'], k) for k in range(len(STAFF) - N_STAFF)]
    return _STAFF_SP[i]


def staff(i, t, B):
    sp = staff_sp(i)
    x, z = STAFF[i]
    x *= SIDE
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
    yaw, turn = look_at(x, z, jx, jz, B)
    face = dict(AS.feeling('proud', 'big' if i % 3 else 'clear'), blink=1.0 if ((t + i * .9) % 3.3) < .12 else 0.0)
    face['head_turn'] = turn
    mouth = 'v:O' if kind in ('arms', 'fist') and (int(tb) % 2 == 0) else 'v:E'    # cheering
    return x, z, j, face, yaw, mouth, kind == 'phone'


# ---------------------------------------------------------------------------------------------- shot 3: the dancers
ARC = [(-1.75, 2.0), (-1.15, 2.6), (-0.55, 3.2), (0.55, 3.2), (1.15, 2.6), (1.75, 2.0)]   # Sam's note 29: a chevron pointing at us
LENS = {2: 3.2, 3: 1.4}   # shot 2: 2.2 -> 3.2 (note 45, Sam's pick 2, 5 Dec: "closer still")
FOLLOW, AIM_Y, LEAD = 1.0, 0.85, -0.5   # note 45: how far shot 2's aim follows Jensen (0: the fixed keys as approved)      # each shot's lens against the set's own (a longer lens: people bigger, the set closer behind)
F0 = NS.F


AH = (19.0, 24.8)       # the backing choir's long "ah" (music/parody-chorus/choir-times.md, +-0.3 s)


def ah_mouth(t):
    """The dancers' mouths (Sam, 5 Dec, note 36: "have their mouths open for the angelic singing"): open on the choir's
    "ah", easing open over its first 0.3 s; before it, the dancers' usual open smile."""
    if t < AH[0]:
        return 'v:etc'
    return 'v:O' if t < AH[0] + 0.3 else 'v:AI'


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
    zs = [(12.3, 8.5), (13.5, 9.05),                               # (12.3-13.5: note 35, sliding with his strut)
          (13.8, 9.85)] + [(t, z + DOWN) for t, z in ((14.6, 10.3), (15.9, 10.6), (16.4, 11.0), (17.0, 13.0),
                                                       (18.0, 15.2), (18.6, 16.1), (19.4, 16.4), (20.6, 16.5))]
    #   (note 53: the same distance ahead of him as before, the whole move DOWN metres further along with him)
    cx, tx = -5.5 * SIDE, 0.4 * SIDE
    shot2 = ([(0.0, (cx, 1.45, zs[0][1]))] + [(t, (cx, 1.45, z)) for t, z in zs] + [(40.0, (cx, 1.45, zs[-1][1]))],
             [(0.0, (tx, 1.05, zs[0][1] - 2.0))] + [(t, (tx, 1.05, z - 2.0)) for t, z in zs] +
             [(40.0, (tx, 1.05, zs[-1][1] - 2.0))])
    if FOLLOW:                  # note 45 (Sam, 5 Dec: "zoom in a bit on Jensen during scene 2"): the longer lens keeps
        aim = []                # him in the middle: the aim follows his path, smoothed over 0.8 s so it never jerks,
        for k in range(int(T2 * 10), int(T3 * 10) + 1):                  # set a touch low so he stands above the words
            t = k / 10.0
            xs = [_path(t + d / 10.0) for d in range(-4, 5)]
            x, z = sum(q[0] for q in xs) / len(xs), sum(q[1] for q in xs) / len(xs)
            aim.append((t, (tx + (x - tx) * FOLLOW, AIM_Y, z - LEAD)))
        shot2 = (shot2[0], [(0.0, aim[0][1])] + aim + [(40.0, aim[-1][1])])
    shot3 = ([(0.0, (0.0, 1.5, 7.4)), (T3, (0.0, 1.5, 7.4)), (END2, (0.0, 1.5, 6.6)), (40.0, (0.0, 1.5, 6.6))],
             [(0.0, (0.0, 1.05, 2.4)), (40.0, (0.0, 1.05, 2.4))])
    return shot2, shot3


# ------------------------------------------------------------------------------------------------------------ draw
def item(sp, name, wx, wz, j, mouth, C, B, t, yaw, extra=None, hat=False, phone=False, out=None):
    """A person on the set, turned `yaw`, drawn NOW on their own tile (so a touch can find their real body points);
    the returned item pastes it in depth order. `out` gets 'placed' (touching.Placed, with the drawn points) and
    'tile' (as pasted)."""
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
    sr = max(s, 0.3)
    W2, H2 = int(1500 * sr) + 40, int(1800 * sr) + 40
    fx, fy = W2 // 2, int(1650 * sr)
    k = s / sr if sr > s else 1.0
    ox, oy = int(round(sx - fx * k)), int(round(sy - fy * k))
    placed = TC.Placed(fx, fy, sr, yaw, sway, k, ox, oy, j.get('lean', 0.0), bob, name=name)
    if out is not None and 'before' in out:                    # a touch: the hands set on the other person now
        out['before'](j, placed)
    tile = Image.new("RGBA", (W2, H2), (0, 0, 0, 0))
    pts = HD.V_.person(tile, HD.CAM2, fx, fy - 928 * sr, sr, sp, t, yaw, j, head_yaw=turn)
    placed.pts = pts
    if phone and 'wrR' in pts:
        d = ImageDraw.Draw(tile)
        hx, hy = fx + pts['wrR'][0] * sr, placed.ny + pts['wrR'][1] * sr
        d.rounded_rectangle((hx - 16 * sr * 2, hy - 60 * sr * 2, hx + 16 * sr * 2, hy - 4 * sr * 2), 6 * sr * 2,
                            fill=(24, 26, 30, 255), outline=(10, 10, 12, 255), width=max(1, int(3 * sr)))
    if sway:
        tile = tile.rotate(sway, resample=Image.BICUBIC, center=(fx, fy))
    if k != 1.0:
        tile = tile.resize((max(1, int(tile.width * k)), max(1, int(tile.height * k))), Image.LANCZOS)
    if out is not None:
        out['placed'], out['tile'] = placed, tile

    def draw(img):
        HD.shadow(img, sx, sy, 0.7 * ppm * .5 * (1.0 if bob > -60 else 0.7))
        img.alpha_composite(tile, (ox, oy))
    return (pz, "custom", draw)


_CHECK_B = (np.array([0.42, 0, 0.91]), np.array([0, 1.0, 0]), np.array([0.91, 0, -0.42]))   # shot 2's lens axes, for turns in the check
HANDS = (('L', 'barlow'), ('R', 'dunmore')) if SIDE > 0 else (('L', 'dunmore'), ('R', 'barlow'))   # his left hand: the one on our left
FRAMES = None                    # the frames folder being drawn (rule 98's touch log)


def hook(t, C, B):
    items = []
    if t < T3:
        drawn = {}
        for name in SEN:
            sx, sz, sj, sf, syaw = senator(name, t, B)
            drawn[name] = {}
            it = item(CAST[name], name, sx, sz, sj, 'v:rest', C, B, t, syaw, sf, out=drawn[name])
            if it:
                items.append(it)
        x, z, j, m, face, yaw, hug = jensen(t)
        out, spots = {}, {}
        if hug:                  # Jensen's hands on the senators' far shoulders, found on their own drawings (touching)
            def before(jj, me):
                for side, who in HANDS:
                    spots[side] = TC.spot(drawn[who]['placed'], 'shoulder', 'far', me)
                    TC.reach(jj, side, me, spots[side], shape='palm', pole='down', amount=_ease(14.55, 14.75, t))
            out['before'] = before
        it = item(CAST['huang'], 'huang', x, z, j, m, C, B, t, yaw, face, hat=True, out=out)
        if it:
            items.append(it)
            if hug:
                me = out['placed']
                for side, who in HANDS:
                    if t < 14.75:                                   # the arms still on their way round
                        continue
                    TC.check(me, side, spots[side], f"{who}'s far shoulder")
                    if FRAMES:
                        TC.log(FRAMES, t, spots[side], f'huang {side} on {who}')
                nearest = min(it2[0] for it2 in items if it2 is not it)
                if TC.on_top(it[0], nearest):
                    items.append((nearest - 0.05, "custom", TC.hand_over(out['tile'], me, 'LR')))
        for idx, (name, dx, dz, mir) in enumerate(HD.DANCERS):     # the six still dancing at the doors behind him
            fy = _toward(dx, dz, dx, dz + 1.0, B)                    # (they had vanished from shot 2)
            dface = dict(AS.feeling('proud', HD.SMILE[name]), blink=1.0 if ((t + idx * .7) % 3.4) < .12 else 0.0)
            it = item(CAST[name], name, dx, dz, HD.dancer_pose(CAST[name], name, t, mir, idx % 3), ah_mouth(t), C, B, t,
                      fy, dface)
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
            it = item(CAST[name], name, x, z, j, ah_mouth(t), C, B, t, 0.0, face)
            if it:
                items.append(it)
    return items


def people_at(t):
    if t >= T3:
        return [(n, x, z) for n, (x, z) in zip(('xia', 'lin', 'mei', 'yan', 'jing', 'hua'), ARC)]
    x, z = _path(t)
    out = [('huang', x, z)] + [(n, dx, dz) for n, dx, dz, _ in HD.DANCERS]
    for name in SEN:
        out.append((name,) + tuple(senator(name, t, _CHECK_B)[:2]))     # where they really stand (pulled in)
    out += [(f'staff{i}', SIDE * x_, z_) for i, (x_, z_) in enumerate(STAFF)]
    return out


def setup(t):
    """Point the set at this section at time t: the shot's camera (a cut at T3), its people, no words yet."""
    shot2, shot3 = cam_keys()
    NS.CAM, NS.TGT = shot2 if t < T3 else shot3
    NS.F = F0 * LENS[2 if t < T3 else 3]
    NS.HOOK, NS.POST = hook, (HD.post if SING[0] else _paper)   # Sam, 5 Dec, note 33: section 1's sing-along words
#                                                                   and bouncing ball on section 2 too (HD.LINES 2-3)


SING = [True]                                       # the sing-along words on (off: the clean picture, for checks)


def _paper(img, t):
    import house_look                               # the paper look on every frame (rule S7)
    return house_look.apply(img.convert('RGB')).convert('RGB')



def render_one(args):
    global FRAMES
    FRAMES = args[2]
    setup(args[0] / args[1])
    return NS.render(args)


if __name__ == "__main__":
    out = sys.argv[1]; fps = int(sys.argv[2]) if len(sys.argv) > 2 else 12
    t0, t1 = (float(sys.argv[3]), float(sys.argv[4])) if len(sys.argv) > 4 else (T2, END2)
    os.makedirs(out, exist_ok=True)
    import clipcheck                    # the shared feet check: nobody in scenery or in anyone (note 11)
    clipcheck.render_gate(sys.modules[__name__], T2, END2)
    frames = [(n, fps, out) for n in range(int(round(t0 * fps)), int(round(t1 * fps)))]
    from multiprocessing import Pool
    with Pool(4) as p:
        p.map(render_one, frames, chunksize=2)
