#!/usr/bin/env python3
"""MAP  gown: the Speaker's black gown (Commons build chat 8, build order step 6), for ANY kit person, standing, turned,
from behind and seated, built on cloth.py (capes and cloaks that hang by weight; Sam's Y, 18 Dec).

What the gown is (Parliament TV, 17 Dec 2026, the Speaker at 12:00 and 12:26, references/commons/speaker-gown/): a
plain black gown of light matt wool, worn open over a dark waistcoat and tie. Gathered fullness on the shoulders, the
fronts falling straight down either side of the chest (the waistcoat showing between), long wide open sleeves: with
the arm out ("Order") the sleeve hangs in a deep drape under the upper arm and the forearm comes out of it.

  body(j) ..... the gown's body: cloth.cloak cut as a gown (light 'gown' cloth, to mid-calf, the fronts from the front
                of the shoulders, a modest flare), pinned round the shoulders and the back of the neck
  sleeve(j, side) a wide open sleeve: a TUBE of cloth (cloth.Cloth wrap=True) pinned in a ring round the top of the
                arm, hanging by its weight round the arm; the arm's own solids hold it on (it cannot fall off: the
                tube goes round the arm), so a raised arm carries it and the rest drapes below
  gown(j) ..... [body, left sleeve, right sleeve]
  settle(cloths, frame_at, secs) the cloth worked out before anything is drawn (still air), then checked
  splits(cloths, j, view_deg) each sleeve's front/behind cut at its own arm's depth (what is nearer than the arm
                is drawn over it; the rest under it), the body's at the cloak's own cut

    python3 source/gown.py sheet OUT.jpg     front, turned, side, back standing; arm out; seated (phone size beside)

What it cannot do yet (Statement Two): no waistcoat in the kit (the dark suit stands in for it under the gown); the
cloth does not collide with itself or with the other cloths (a sleeve can pass through the gown's body, drawn in
depth order); the five drawn views turn the gown in steps, as the body turns.
"""
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cloth as CL           # noqa: E402

GOWN = (46, 46, 52)          # matt black wool, lifted (as the kit lifts a dark sleeve) so its ink folds and edges read
LINING = (34, 34, 38)        # over the suit's 24 and against each other
LENGTH = 1.10                # m from the neck base: mid-calf on a 1.75 m man (neck 1.35 m up, hem 0.25 m)
SLEEVE_LEN = 0.44            # m from the top of the arm: the wide end at about the wrist
SLEEVE_TOP_R = 58.0          # kit units round the top of the arm (the arm tube is 44): an armhole about 0.6 m round
SLEEVE_END_R = 82.0         # the open end hangs about 0.3 m across (17 Dec: the drape under the arm a forearm deep)
BACK_FACE = -102.0           # a gowned sitter's chair back stands this far behind the hips (the torso's solid back is at
#                              about -90, the gown 8 thick): drawn and solid alike (sitting.Seat.solids reads it), so the
#                              gown lies between back and chair instead of being squeezed through both (note 9)
SLEEVE_FULL = 1.3            # the cloth is cut this much fuller round than it hangs, so it falls in folds by itself


def body(j, colour=GOWN, lining=LINING):
    """The gown's body: a cloak cut as a gown (open front, light cloth, gathered on the shoulders, mid-calf)."""
    return CL.cloak(j, length=LENGTH, rows=18, cols=21, colour=colour, lining=lining, name='gown', front_deg=38.0,
                    flare=0.8, split=-70.0, kind='gown', over_sh=34.0)   # hugs the shoulder: the sleeves make the
    #                                                                     outer shape (66 drew square corners above them)


def _basis(a):
    """Two unit vectors square to the arm's direction a (kit units, y down), the first pointing out to the side."""
    ref = np.array([0.0, 0.0, 1.0]) if abs(a[2]) < 0.9 else np.array([1.0, 0.0, 0.0])
    u = np.cross(a, ref)
    u /= np.linalg.norm(u)
    v = np.cross(a, u)
    return u, v


def arm_solids(side):
    """The solids a sleeve feels: its own arm (upper and fore) and the head, never the torso (the kit's arm hangs half
    inside the torso's solid; the torso's top end pushed the first sleeves up into puffs on the shoulders)."""
    def caps(j):
        whole = CL.body_solids(j)
        k = 'LR'.index(side)
        # body_solids order: torso L, torso R, neck, head, then per side (upper arm, forearm, thigh, shin)
        arms = whole[4 + 4 * k: 4 + 4 * k + 2] if not j.get('head_off') else whole[3 + 4 * k: 3 + 4 * k + 2]
        return arms
    return caps


def _on_arm(U, j, side):
    caps = arm_solids(side)(j)
    A = np.array([c[0] for c in caps], float)
    B = np.array([c[1] for c in caps], float)
    Rr = np.array([c[2] for c in caps], float)
    U = np.ascontiguousarray(U, float).copy()
    for _ in range(3):
        CL._push_caps(U, A, B, Rr, CL.SKIN / CL.K * 1.5)
    return U


def _armhole_normal(sh, el, side):
    """The armhole's facing: mostly out to the side (it is sewn into the gown, so it barely turns as the arm lifts),
    a little along the arm (17 Dec: with the arm out the sleeve's top still runs from the shoulder's top under the arm)."""
    a = (el - sh) / (np.linalg.norm(el - sh) + 1e-9)
    out = np.array([1.0 if side == 'R' else -1.0, 0.0, 0.0])
    n = 0.8 * out + 0.35 * (a - np.array([0.0, 1.0, 0.0]))   # hanging: square out to the side (tilted down, its
    return n / np.linalg.norm(n)                              # inner top rose into horns by the collar)


def sleeve(j, side, colour=GOWN, lining=LINING, rows=11, cols=14):
    """A wide open sleeve on arm `side` ('L' or 'R'): a tube pinned round the top of the arm, hanging by weight."""
    def ring(jj):
        import views as V
        lean = jj.get('lean', 0.0)
        sh = np.array(V.leaned(tuple(jj['sh' + side]), lean), float)
        el = np.array(V.leaned(tuple(jj['el' + side]), lean), float)
        n = _armhole_normal(sh, el, side)
        u, v = _basis(n)
        c0 = sh + np.array([(1 if side == 'R' else -1) * 10.0, 46.0, -4.0])   # round the shoulder's ball, its top
        #                                                     level with the shoulder's (higher drew horns by the collar)
        out = [c0 + SLEEVE_TOP_R * (math.cos(2 * math.pi * c / cols) * u + math.sin(2 * math.pi * c / cols) * v)
               for c in range(cols)]
        return _on_arm(np.array(out, float), jj, side)

    top = ring(j)
    import views as V
    sh = np.array(V.leaned(tuple(j['sh' + side]), j.get('lean', 0.0)), float)
    el = np.array(V.leaned(tuple(j['el' + side]), j.get('lean', 0.0)), float)
    a = (el - sh) / (np.linalg.norm(el - sh) + 1e-9)
    u, v = _basis(a)
    mid = top.mean(axis=0)
    rest = np.zeros((rows, cols, 3))
    dl = SLEEVE_LEN / CL.K / (rows - 1)
    for r in range(rows):
        f = r / (rows - 1)
        rad = (SLEEVE_TOP_R + (SLEEVE_END_R - SLEEVE_TOP_R) * f ** 0.8) * (1 + (SLEEVE_FULL - 1) * min(1.0, 3 * f))
        for c in range(cols):
            ang = 2 * math.pi * c / cols
            wob = 1.0 + 0.25 * min(1.0, 3 * f) * math.cos(5 * ang)       # seeds a few folds; the cloth settles them
            rest[r, c] = mid + a * (r * dl) + rad * wob * (math.cos(ang) * u + math.sin(ang) * v)
    rest[0] = top
    cl = CL.Cloth(rest, [(0, c) for c in range(cols)], ring, 'gown', colour, lining, 'sleeve' + side, wrap=True)
    cl.side = side
    cl.solids = arm_solids(side)
    cl.ink_apart = True
    return cl


def gown(j, colour=GOWN, lining=LINING):
    b = body(j, colour, lining)
    b.ink_apart = True
    return [b, sleeve(j, 'L', colour, lining), sleeve(j, 'R', colour, lining)]


def settle(cloths, frame_at, secs, pre=3.0):
    """Each cloth worked out for the whole stretch (frame_at(t) -> (frame, j)), after `pre` s settling still in the
    first pose. Returns ({name: [(t, body-frame points)]}, faults)."""
    out, bad = {}, []
    for cl in cloths:
        fr0, j0 = frame_at(0.0)[:2]
        cl.start(fr0, j0)
        cl.run(lambda t: (fr0, j0, np.zeros(3)), -pre, 0.0, keep=False)
        cl.log.clear()
        out[cl.name] = cl.run(frame_at, 0.0, secs) if secs > 0 else [(0.0, cl.body_points(fr0))]
        bad += CL.faults(cl)
    return out, bad


def splits(cloths, j, view_deg):
    """Each sleeve whole in front of the person or whole behind, and wholly over or under the gown's body (the cloths
    do not touch each other, so a sleeve passing through the body's cloth drew jagged steps where they crossed):
    behind and under when its shoulder is on the far side; from behind (the back view) under the body's wide back
    panel; else in front of the person and over the body's cloth (it covers its own arm; the hand shows below it)."""
    import views as V
    back = abs(((view_deg + 180) % 360) - 180) >= 135
    for cl in cloths:
        side = getattr(cl, 'side', None)
        if side:
            sh = V.leaned(tuple(j['sh' + side]), j.get('lean', 0.0))
            wr = V.leaned(tuple(j['wr' + side]), j.get('lean', 0.0))
            far = V.project(sh, view_deg)[1] < -60.0
            reach = V.project(wr, view_deg)[1] - V.project(sh, view_deg)[1] > 120.0   # the hand held out at us
            cl.split = 1e9 if (far or reach) else -1e9      # reaching: behind the arm, so the hand shows over it
            cl.over = -1 if (far or back) else 1


# ------------------------------------------------------------------------------------------------ the sheet
def _speaker():
    import commons_cast as CC
    import people
    casts = CC.cast('A', who=('speaker',))
    people.install(casts)
    return casts['speaker']


def arm_out(sp, j, side='R'):
    """The Speaker's "Order": the forearm raised and reaching out to the side at chest height, the hand open, palm
    down (17 Dec 12:26:29), placed by the kit's own arm solver (views.arm_to keeps every bone its length). Out to the
    SIDE, not at the camera (critique r2: held towards us it read as an arm hanging by the body, front on)."""
    import people_parts as PPt
    j = {k: (dict(v) if isinstance(v, dict) else set(v) if isinstance(v, set) else list(v) if isinstance(v, list)
             else v) for k, v in j.items()}
    sx = 1 if side == 'R' else -1
    sw = sp.get('shoulders', 150)
    PPt.V.arm_to(j, side, (sx * (sw + 140), 190.0, 170.0), 'down', 'palm')
    return j


def seated(sp, kind='armchair', seat=None):
    """(pose, cloth frame maker) for the person sitting upright in a chair with arms (the Speaker's green chair is a
    deep armchair): the sitting kit's own pose, and the chair as solids the gown must stay out of (seat, back, arms),
    in the body's frame (the cloth sits ON the seat and hangs over the arms, never through them)."""
    import sitting as ST
    seat = seat or ST.Seat(kind)
    j = ST.realize(sp, seat, ST.spec_upright(sp, seat))
    j['_back_face'] = BACK_FACE

    def frame(yaw):
        return CL.Frame.facing(0.0, (ST.FLOOR - j['bob']) * CL.K, 0.0, yaw, seat.solids(j))
    return j, frame


def speaker_chair():
    """The Speaker's chair from commons_set.speaker_parts, as the sitting kit's Seat (kit units, ~0.00152 m each,
    seat heights in our people's proportions as sitting.Seat does: a real 0.45 m chair is 0.40 m here): the seat 0.50 m
    over the dais (290), 0.62 m deep, the arms 0.30 m over the seat; green leather. Its WIDTH at true size (1.0 m
    between the padded arms: half 0.5 m = 329 units; widths are not scaled as heights are): drawn narrower (0.29 m)
    the gown's sides and the sleeves came to rest on the arms and were dragged and crumpled by them as he stood (chair
    test v1, chat 9)."""
    import sitting as ST
    import commons_set as CS
    return ST.Seat('armchair', h=290, front=205, rear=-205, width=325, arms=197, back_top=620, back_z=-96, cushion=18,
                   col=CS.GREEN, top=CS.GREEN_L)


def _arm_target(j, side, k, goal):
    """The hand's contact point moved a share k of the way from where the pose holds it to `goal` (torso frame)."""
    import figure as F
    el, wr = np.array(j['el' + side], float), np.array(j['wr' + side], float)
    d = wr - el
    here = wr + d / (np.linalg.norm(d) or 1.0) * F.HAND.get('palm', 14)
    return tuple(here + (np.array(goal, float) - here) * k)


def chair_moves(sp, seat=None):
    """The Speaker's chair moves (section 5, "The Speaker"): reading his papers (head down), looks up, stands, the
    open hand out ("Order"), the flat hand pushed down ("sit down"), sits again, head back down. pose(t) -> j, SECS."""
    import sitting as ST
    import people_parts as PPt
    V = PPt.V
    seat = seat or speaker_chair()
    sw = sp.get('shoulders', 150)
    order = (sw + 140, 190.0, 170.0)                     # as arm_out: out to the side at chest height
    push_hi, push_lo = (sw + 90, 300.0, 230.0), (sw + 90, 390.0, 210.0)   # palm flat, pressed down in front
    up = ST.spec_upright(sp, seat)
    T_UP = 2.4
    T_STEP, T_BACK, T_DN = 3.5, 7.6, 8.4        # a step forward off the chair, and back to it before he sits
    STEP, STEP_T = 320.0, 0.8                   # 0.5 m: the gown clear of the seat and the chair arms (standing where he rose,
    #                                             it lay on the seat behind him and he looked cut off at the hips)
    secs = 11.0

    def sm(t, a, b):
        return ST.ease(min(1.0, max(0.0, (t - a) / (b - a))))

    def stepped(spec, k_body, k_feet):
        """The standing spec moved forward a share of STEP: the body eased, each foot lifted and set down in turn."""
        spec = dict(spec)
        spec['dz'] = spec['dz'] + STEP * k_body
        feet = dict(spec['feet'])
        up_ = {}
        for s_, kf in k_feet.items():
            feet[s_] = (feet[s_][0], feet[s_][1] + STEP * ST.ease(kf))
            up_[s_] = 22.0 * math.sin(math.pi * kf)
        spec['feet'], spec['foot_up'] = feet, up_
        return spec

    def step_k(u):            # u 0-1 over the step: the right foot first, then the left; the body throughout
        return ST.ease(u), {'R': min(1.0, max(0.0, u / 0.55)), 'L': min(1.0, max(0.0, (u - 0.45) / 0.55))}

    def pose(t):
        stand = ST.stand_up(sp, seat, 1.0)
        if t < T_UP:
            spec = dict(up)
        elif t < T_UP + ST.DUR['stand_up']:
            spec = ST.stand_up(sp, seat, (t - T_UP) / ST.DUR['stand_up'])
        elif t < T_BACK:
            kb, kf = step_k(min(1.0, max(0.0, (t - T_STEP) / STEP_T)))
            spec = stepped(stand, kb, kf)
        elif t < T_DN:
            kb, kf = step_k(1.0 - min(1.0, (t - T_BACK) / STEP_T))
            spec = stepped(stand, kb, {'R': kf['L'], 'L': kf['R']})
        elif t < T_DN + ST.DUR['sit_down']:
            spec = ST.sit_down(sp, seat, (t - T_DN) / ST.DUR['sit_down'])
        else:
            spec = dict(up)
        j = ST.realize(sp, seat, spec)
        j['_back_face'] = BACK_FACE
        read = 1.0 - sm(t, 1.6, 2.3) + sm(t, 10.0, 10.6)   # head bowed over the papers, then up, then down again
        j['head_dy'] = j.get('head_dy', 0.0) + 30.0 * read
        k_out = sm(t, 4.4, 5.0) * (1 - sm(t, 6.1, 6.5))
        k_push = sm(t, 6.1, 6.5) * (1 - sm(t, 7.2, 7.6))
        if k_out > 0 or k_push > 0:
            pr = sm(t, 6.5, 6.85) * (1 - sm(t, 6.85, 7.2) * 0.5)
            push = tuple(np.array(push_hi) + (np.array(push_lo) - np.array(push_hi)) * pr)
            goal = push if k_push >= k_out else order
            V.arm_to(j, 'R', _arm_target(j, 'R', max(k_out, k_push), goal), 'down', 'palm')
        return j
    return pose, secs, seat


def chair_test(out, yaw=30.0, fps=12, size=(1080, 1920)):
    """The chair moves drawn as a clip (12 drawings a second), the gown worked out over the whole move."""
    import subprocess
    import tempfile
    from PIL import Image
    import people_parts as PPt
    B, V = PPt.B, PPt.V
    B.SS = 1
    sp = _speaker()
    pose, secs, seat = chair_moves(sp)
    j0, _ = seated(sp, seat=seat)

    def frame_of(j, back=0.0):
        bx = [((c[0], c[1], c[2] - back), h) for c, h in seat.solids(j)]     # the chair's own drawn shape
        return CL.Frame.facing(0.0, (ST_FLOOR() - j['bob']) * CL.K, -j.get('dz', 0.0) * CL.K, yaw, bx)

    cache = {}

    import sitting as ST
    stand_j = ST.realize(sp, seat, ST.stand_up(sp, seat, 1.0))
    stand_j['_back_face'] = BACK_FACE
    PRE, DOWN = 7.0, ST.DUR['sit_down']          # 2 s standing (the chair slides in), sits, 3.7 s still to settle

    def at(t):
        # Before the clip (t < 0) he puts the gown on standing, the chair is slid in behind him and he sits down in it,
        # so the gown is caught between him and the chair as it would be (a gown started round a seated body began
        # partly behind the chair's back and was dragged by it when he stood: chair test v1, chat 9)
        key = round(t, 4)
        if key not in cache:
            if t < 0:
                u = t + PRE
                if u < 2.0:
                    j, back = stand_j, 500.0 * (1 - ST.ease(min(1.0, max(0.0, (u - 0.8) / 1.0))))
                elif u < 2.0 + DOWN:
                    j, back = ST.realize(sp, seat, ST.sit_down(sp, seat, (u - 2.0) / DOWN)), 0.0
                    j['_back_face'] = BACK_FACE
                else:
                    j, back = j0, 0.0
                cache[key] = (frame_of(j, back), j)
            else:
                j = pose(t)
                cache[key] = (frame_of(j), j)
        return cache[key]
    cloths = gown(stand_j)
    sims, bad = {}, []
    for cl in cloths:
        fr, jj = at(-PRE)
        cl.start(fr, jj)
        cl.run(lambda t: (fr, jj, np.zeros(3)), -PRE - 2.0, -PRE, keep=False)
        cl.log.clear()
        cl.run(at, -PRE, 0.0, keep=False)
        cl.log.clear()
        sims[cl.name] = cl.run(at, 0.0, secs)
        bad += CL.faults(cl)
    bad += still_faults(pose, sims, secs, fps)
    if os.environ.get('GOWN_SIMS'):                 # keep the worked-out cloth for looking into a fault
        import pickle
        pickle.dump({k: [(t, np.asarray(p)) for t, p, *_ in v] for k, v in sims.items()},
                    open(os.environ['GOWN_SIMS'], 'wb'))
    tmp = tempfile.mkdtemp()
    view_deg, _ = V.drawn_snap(yaw)
    n = int(secs * fps)
    for i in range(n):
        t = i / fps
        j = pose(t)
        k = min(len(sims[cloths[0].name]) - 1, int(round(t * 24)))
        img = Image.new('RGBA', size, (236, 233, 226, 255))
        splits(cloths, j, view_deg)
        pts = [(cl, sims[cl.name][k][1]) for cl in cloths]
        CL.person(img, B.Cam(1.0, size[0] // 2, size[1] // 2), size[0] // 2 - 200, 760, 0.98, sp, t, yaw, j, pts,
                  under=inside_chair(seat, j))
        img.convert('RGB').save('%s/f%04d.png' % (tmp, i))
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(fps), '-i', tmp + '/f%04d.png',
                    '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-vf', 'scale=540:960', out], check=True)
    print(out)
    print('\n'.join(bad) or 'cloth: no faults')
    return tmp, bad


def inside_chair(seat, j):
    """body-frame points -> bools: cloth lying INSIDE the chair (between its arms, below their tops, over the seat),
    which its near arm covers (cloth.person draws that arm again over it: Sam, note 8 "it is drawn over chair")."""
    if not seat.arms:
        return None
    top = ST_FLOOR() - j.get('bob', 0.0) - seat.h
    sh = -(j.get('dz', 0.0) - j.get('roll', 0.0))

    def under(P):
        P = np.asarray(P, float)
        return ((np.abs(P[:, 0]) < seat.width) & (P[:, 1] > top - seat.arms) &
                (P[:, 2] < seat.front + sh) & (P[:, 2] > seat.rear + sh - 80.0))
    return under


STILL_MAX = 1.5     # kit units (about 2 mm) a cloth point may move between drawings while the body holds still


def still_faults(pose, sims, secs, fps=12):
    """Cloth that moves while the body does not (Sam, House of Commons note 9, 20 Dec: "It is moving without reason
    when he's sat down"): every stretch of drawings where the pose is unchanged, after 1.2 s for the cloth to come to
    rest from the last move, each cloth's largest move between drawings must stay under STILL_MAX."""
    bad, prev_j, since = [], None, 0.0
    keys = ('shL', 'shR', 'elL', 'elR', 'wrL', 'wrR', 'hipL', 'hipR')
    for i in range(int(secs * fps)):
        t = i / fps
        j = pose(t)
        sig = np.concatenate([np.asarray(j[k], float) for k in keys] + [[j.get('bob', 0.0), j.get('dz', 0.0),
                                                                          j.get('lean', 0.0), j.get('head_dy', 0.0)]])
        if prev_j is not None and np.max(np.abs(sig - prev_j)) < 0.5:
            since += 1.0 / fps
        else:
            since = 0.0
        prev_j = sig
        if since < 1.2 or i == 0:
            continue
        for name, frames in sims.items():
            k1 = min(len(frames) - 1, int(round(t * 24)))
            k0 = min(len(frames) - 1, int(round((t - 1.0 / fps) * 24)))
            mv = float(np.max(np.linalg.norm(np.asarray(frames[k1][1]) - np.asarray(frames[k0][1]), axis=1)))
            if mv > STILL_MAX:
                bad.append('%s %.2f s: moves %.1f units while he holds still (moving without reason)' % (name, t, mv))
    return bad


def ST_FLOOR():
    import sitting as ST
    return ST.FLOOR


def still(sp, j, yaw, frame=None, size=(1080, 1920), secs=0.0, cloths=None, sims=None):
    """One drawing of the person in the gown at `yaw`, the cloth settled for pose j."""
    from PIL import Image
    import people_parts as PPt
    B, V = PPt.B, PPt.V
    B.SS = 1                                    # drawn at the picture's own size (the kit's default draws at twice)
    fr = frame or CL.Frame.facing(0.0, 1.35, 0.0, yaw)
    if cloths is None:
        cloths = gown(j)
        sims, bad = settle(cloths, lambda t: (fr, j), secs)
    else:
        bad = []
    img = Image.new('RGBA', size, (236, 233, 226, 255))
    view_deg, _ = V.drawn_snap(yaw)
    splits(cloths, j, view_deg)
    pts = [(cl, sims[cl.name][-1][1]) for cl in cloths]
    CL.person(img, B.Cam(1.0, size[0] // 2, size[1] // 2), size[0] // 2, 560, 1.15, sp, 0.0, yaw, j, pts)
    return img.convert('RGB'), bad


def sheet(out):
    from PIL import Image, ImageDraw
    import people_parts as PPt
    V = PPt.V
    sp = _speaker()
    j0 = V.standing(sp)
    js, sframe = seated(sp)
    tiles, bad = [], []
    for label, j, yaw, fr in (('front', j0, 0.0, None), ('turned', j0, 45.0, None), ('side', j0, 90.0, None),
                              ('back', j0, 180.0, None), ('"Order": arm out', arm_out(sp, j0), 0.0, None),
                              ('arm out, turned', arm_out(sp, j0), 45.0, None),
                              ('seated', js, 0.0, sframe(0.0)), ('seated, turned', js, 45.0, sframe(45.0)),
                              ('seated, side', js, 90.0, sframe(90.0))):
        im, b = still(sp, j, yaw, frame=fr)
        bad += ['%s: %s' % (label, x) for x in b]
        tiles.append((label, im.crop((140, 150, 940, 1750))))
    W, H = 400, 800
    s = Image.new('RGB', (W * len(tiles), H + 40), (255, 255, 255))
    g = ImageDraw.Draw(s)
    for i, (label, im) in enumerate(tiles):
        s.paste(im.resize((W, H)), (i * W, 40))
        g.text((i * W + 10, 12), label, fill=(20, 20, 20))
    s.save(out, quality=88)
    print(out)
    print('\n'.join(bad) or 'cloth: no faults')
    return out, bad


if __name__ == '__main__':
    if sys.argv[1:2] == ['sheet']:
        sheet(sys.argv[2])
    elif sys.argv[1:2] == ['chair']:
        chair_test(sys.argv[2], *(float(a) for a in sys.argv[3:4]))
