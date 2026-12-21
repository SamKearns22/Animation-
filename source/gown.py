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
AH_OUT, AH_ALONG = 0.45, 0.9  # the armhole's facing: out to the side and down the arm, so the arm passes THROUGH it
#                              (square out to the side, 0.8 and 0: the hanging arm lay in the armhole's plane, cut
#                              through the sleeve's wall under it and split its second row round it, 150-230%
#                              stretched; chair test v2, build chat 11)
AH_X, AH_Y = 4.0, 34.0        # its centre from the shoulder joint, out and down (kit units)
SLEEVE_DAMP = 2.0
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
    n = AH_OUT * out + AH_ALONG * a + 0.35 * (a - np.array([0.0, 1.0, 0.0]))   # hanging: square out to the side (tilted down, its
    return n / np.linalg.norm(n)                              # inner top rose into horns by the collar)


def _sleeve_r(f):
    """The sleeve's radius (kit units) a share f of the way down: the armhole, widening to the open end, cut fuller."""
    return (SLEEVE_TOP_R + (SLEEVE_END_R - SLEEVE_TOP_R) * f ** 0.8) * (1 + (SLEEVE_FULL - 1) * min(1.0, 3 * f))


def _turn(p, q):
    """The rotation (3x3) taking unit vector p to unit vector q the shortest way."""
    ax = np.cross(p, q)
    s, c = float(np.linalg.norm(ax)), float(np.dot(p, q))
    if s < 1e-9:
        return np.eye(3)
    k = ax / s
    Kx = np.array([[0, -k[2], k[1]], [k[2], 0, -k[0]], [-k[1], k[0], 0]])
    return np.eye(3) + s * Kx + (1 - c) * Kx @ Kx


def sleeve(j, side, colour=GOWN, lining=LINING, rows=11, cols=14):
    """A wide open sleeve on arm `side` ('L' or 'R'): a tube pinned round the top of the arm, hanging by weight."""
    def ring(jj):
        import views as V
        lean = jj.get('lean', 0.0)
        sh = np.array(jj['sh' + side], float)             # the armhole is sewn into the gown on his shoulders: laid
        el = np.array(jj['el' + side], float)             # out upright, then tipped with his upper body (laid out in
        n = _armhole_normal(sh, el, side)                 # the room's directions, its pins slid 15-20 degrees round
        u, v = _basis(n)                                  # the shoulder as he leaned to stand or sit, twisting the
        #                                                   sleeve's top: threads under the arm 150-230% stretched)
        c0 = sh + np.array([(1 if side == 'R' else -1) * AH_X, AH_Y, -4.0])   # round the shoulder's ball, its top
        #                                                     level with the shoulder's (higher drew horns by the collar)
        out = [V.leaned(tuple(c0 + SLEEVE_TOP_R * (math.cos(2 * math.pi * c / cols) * u
                                                   + math.sin(2 * math.pi * c / cols) * v)), lean)
               for c in range(cols)]
        return _on_arm(np.array(out, float), jj, side)

    top = ring(j)
    import views as V
    sh = np.array(V.leaned(tuple(j['sh' + side]), j.get('lean', 0.0)), float)
    el = np.array(V.leaned(tuple(j['el' + side]), j.get('lean', 0.0)), float)
    a = (el - sh) / (np.linalg.norm(el - sh) + 1e-9)
    u, v = (_turn(_armhole_normal(sh, el, side), a) @ w for w in _basis(_armhole_normal(sh, el, side)))
    #   the tube's columns are the armhole's, turned with the bend from the armhole down the arm (each with its own
    #   basis, the tube sat a quarter turn round against its armhole: threads twisted short or long)
    mid = top.mean(axis=0)
    rest = np.zeros((rows, cols, 3))
    flat = np.zeros((rows, cols, 3))                           # the cut: the same tube laid straight, no folds
    dl = SLEEVE_LEN / CL.K / (rows - 1)
    for r in range(rows):
        f = r / (rows - 1)
        rad = _sleeve_r(f)
        for c in range(cols):
            ang = 2 * math.pi * c / cols
            wob = 1.0 + 0.25 * min(1.0, 3 * f) * math.cos(5 * ang)       # seeds a few folds; the cloth settles them
            rest[r, c] = mid + a * (r * dl) + rad * wob * (math.cos(ang) * u + math.sin(ang) * v)
            flat[r, c] = (rad * math.cos(ang), r * dl, rad * math.sin(ang))
    rest[0] = top

    def seam(jj):
        # the armhole seam and its facing, a band one row deep sewn into the gown: both rows held (only the seam
        # held, the arm's solid pushed the row under it away from it, threads a few cm long stretched 80-220% as he
        # stood, sat and reached: chair test v1 fault b)
        r0 = ring(jj)
        sh_ = np.array(V.leaned(tuple(jj['sh' + side]), jj.get('lean', 0.0)), float)
        el_ = np.array(V.leaned(tuple(jj['el' + side]), jj.get('lean', 0.0)), float)
        a_ = (el_ - sh_) / (np.linalg.norm(el_ - sh_) + 1e-9)
        r1 = _on_arm(r0 + a_ * dl, jj, side)
        return np.concatenate([r0, r1])
    rest[1] = seam(j)[cols:]
    cl = CL.Cloth(rest, [(0, c) for c in range(cols)] + [(1, c) for c in range(cols)], seam, 'gown', colour, lining,
                  'sleeve' + side, wrap=True)
    fl = flat.reshape(-1, 3)
    tube = (np.minimum(cl.I, cl.J) // cols) >= 2
    cl.L[tube] = np.linalg.norm(fl[cl.J[tube]] - fl[cl.I[tube]], axis=1) * CL.K   # the tube's threads as CUT: a
    cl.tether()       # flat pattern, even round and down (they had been measured off the hung 3D guess, its seeded
    #                   folds in them). The cap (the threads from the armhole's facing to the tube, longer over the
    #                   shoulder than under the arm) is the bent tube's own, now its columns line up with the armhole's
    cl.damp = SLEEVE_DAMP
    cl.side = side
    cl.solids = arm_solids(side)
    cl.body_last = True
    cl.ink_apart = True
    return cl


GRIP = 0.15                         # wool on leather and on his suit: the share of its sliding lost each step where
#                                     it rests (none: the gown crept over the seat and fanned out: chair test v1)


def gown(j, colour=GOWN, lining=LINING):
    b = body(j, colour, lining)
    b.ink_apart = True
    out = [b, sleeve(j, 'L', colour, lining), sleeve(j, 'R', colour, lining)]
    for cl in out:
        cl.grip = GRIP
    return out


def settle(cloths, frame_at, secs, pre=3.0):
    """Each cloth worked out for the whole stretch (frame_at(t) -> (frame, j)), after `pre` s settling still in the
    first pose. Returns ({name: [(t, body-frame points)]}, faults)."""
    out, bad = {}, []
    for cl in cloths:
        fr0, j0 = frame_at(0.0)[:2]
        cl.start(fr0, j0)
        cl.run(lambda t: (fr0, j0, np.zeros(3)), -pre, 0.0, keep=False)
        cl.log.clear()
        cl.still_log.clear()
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
        cl.lean = 0.0 if side else j.get('lean', 0.0)       # the gown's body: behind him judged from his leaning middle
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
    return people.seat_body(casts['speaker'])     # the seated body tool (build chat 14: the kit refuses the old legs)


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
    boxes, hide = chair_boxes(seat, j)

    def frame(yaw):
        f = CL.Frame.facing(0.0, (ST.FLOOR - j['bob']) * CL.K, 0.0, yaw, boxes)
        f.hide = hide
        return f
    return j, frame


def chair_boxes(seat, j):
    """The chair as solid boxes in the seated body's frame (kit units, (centre, half sizes)), each the size the
    sitting kit DRAWS it (sitting.Seat.draw): the seat and its base, the two arms, the back. `boxes` the gown must
    stay out of; `hide` the same boxes for drawing: gown behind one of them is cut away where the chair shows (chair
    test v1, Sam 20 Dec: "Gown clips through chair, it is drawn over chair": the gown's arm solids lay 22 units
    inside the drawn arms, and the gown in front of the body was drawn over the chair's near arm)."""
    ys = seat.surface()                          # the seat's top (sitting.Seat.draw: top)
    w = seat.width
    floor = ys + seat.h
    depth = (seat.front - seat.rear) / 2
    zc = (seat.front + seat.rear) / 2
    base = ((0.0, (ys + floor - 30.0) / 2, zc), (w + 50.0, (floor - 30.0 - ys) / 2, depth))
    arms = [((sx * (w + 25.0), ys - (seat.arms - 10.0) / 2, zc), (25.0, (seat.arms + 10.0) / 2, depth))
            for sx in (-1, 1)] if seat.arms else []
    bz = min(-86.0, j.get('_back_face', -86.0))
    back_drawn = ((0.0, ys - (seat.back_top + 8.0) / 2, bz - 30.0), (w + 50.0, (seat.back_top - 8.0) / 2, 30.0))
    back_solid = ((0.0, ys - seat.back_top / 2, -140.0), (w + 50.0, seat.back_top / 2, 38.0))   # its face 102
    #                    behind the hips: behind the torso's solid (its back at about -90; the drawn face at -86 is
    #                    inside it, where no cloth can lie)
    return [base, back_solid] + arms, [base, back_drawn] + arms


def speaker_chair():
    """The Speaker's chair from commons_set.speaker_parts, as the sitting kit's Seat (kit units, ~0.00152 m each,
    seat heights in our people's proportions as sitting.Seat does: a real 0.45 m chair is 0.40 m here): the seat 0.50 m
    over the dais (290), 0.62 m deep; green leather. The arms are the room's tall wings (commons_set.chair_wing, build
    chat 14, Sam's Y: camera 5's still): their top WING_TOP, 0.50 m over the seat (329; arm heights at true size, as
    before). Its WIDTH at true size (widths are not scaled as heights are): the gap between the wings 0.84 m, half
    W_IN 0.42 m = 276 units (it was 1.0 m; drawn narrower still, 0.29 m, the gown's sides and the sleeves came to rest
    on the arms and were dragged and crumpled by them as he stood: chair test v1, chat 9)."""
    import sitting as ST
    import views as V
    import commons_set as CS
    seat_top = 0.80                                    # commons_set.speaker_parts: the seat's top over the floor
    return ST.Seat('armchair', h=290, front=205, rear=-205, width=round(CS.W_IN / V.M_PER_UNIT),
                   arms=round((CS.WING_TOP - seat_top) / V.M_PER_UNIT), back_top=620, back_z=-96, cushion=18,
                   col=CS.GREEN, top=CS.GREEN_L)


def _arm_target(j, side, k, goal):
    """The hand's contact point moved a share k of the way from where the pose holds it to `goal` (torso frame)."""
    import figure as F
    el, wr = np.array(j['el' + side], float), np.array(j['wr' + side], float)
    d = wr - el
    here = wr + d / (np.linalg.norm(d) or 1.0) * F.HAND.get('palm', 14)
    return tuple(here + (np.array(goal, float) - here) * k)


PAPER_W, PAPER_H = 138.0, 195.0     # an A4 sheaf (0.21 x 0.297 m) in kit units
READ_NOD = 8.0                      # nod units reading his papers: the neck's most (5) and the eyes the rest down
#                                     (head_dy 30 barely read as a bow: chair test v1 fault c)


def _unit(v):
    v = np.asarray(v, float)
    return v / (np.linalg.norm(v) or 1.0)


def paper_frame(j, m):
    """The papers as a rigid sheet held by the LEFT hand: (centre, across, up the page), torso frame. m 1: read in
    both hands on the lap, the page tipped up to his face; m 0: hanging from the left hand by his side (standing).
    The sheet always moves with the left hand (never floats free of it)."""
    import grips
    hL = np.array(grips.hand_centre(j, 'L'), float)
    u_r, v_r = np.array([1.0, 0.0, 0.0]), _unit((0.0, -0.6, 0.8))
    off_r = u_r * PAPER_W * 0.45 + v_r * PAPER_H * 0.15            # from the left grip to the sheet's middle
    u_h, v_h = np.array([0.0, 0.0, 1.0]), np.array([0.0, -1.0, 0.0])
    off_h = np.array([0.0, PAPER_H * 0.38, 12.0])
    u = _unit(u_h + (u_r - u_h) * m)
    v = _unit(v_h + (v_r - v_h) * m)
    v = _unit(v - u * float(u @ v))
    return hL + off_h + (off_r - off_h) * m, u, v


READ_AT = (0.0, 372.0, 178.0)       # the sheet's middle reading on his lap (hands at the lap's front, 0.27 m apart)


def _grips(c, u, v):
    """The two hands' contact points on the sheet's sides, a little below its middle."""
    return (tuple(c - u * PAPER_W * 0.45 - v * PAPER_H * 0.15), tuple(c + u * PAPER_W * 0.45 - v * PAPER_H * 0.15))


def hold_papers(j, sp, kL, kR):
    """The papers in his hands: the left hand moved a share kL of the way to its grip on the sheet read on the lap,
    the right hand a share kR to the other side (both by views.arm_to: every bone keeps its length); the sheet drawn
    from the left hand (grips.held: hidden by his body where behind it, the hand over it)."""
    import grips
    import people_parts as PPt
    V = PPt.V
    u_r, v_r = np.array([1.0, 0.0, 0.0]), _unit((0.0, -0.6, 0.8))
    gl, gr = _grips(np.array(READ_AT), u_r, v_r)
    if kL > 0:
        V.arm_to(j, 'L', _arm_target(j, 'L', kL, gl), 'down', 'fist')
    c, u, v = paper_frame(j, kR)
    if kR > 0:
        V.arm_to(j, 'R', _arm_target(j, 'R', kR, _grips(c, u, v)[1]), 'down', 'fist')
    lean = j.get('lean', 0.0)
    corners = [c + u * (sx * PAPER_W / 2) + v * (sy * PAPER_H / 2) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]

    def draw(p, j2):
        yaw = j2['yaw']
        P = [V.project(V.leaned(tuple(q), lean), yaw)[0] for q in corners]
        p.poly(P, (250, 250, 246), INK_C, 2.2)
        n = np.cross(u, v)
        if V.project(V.leaned(tuple(c + n * 10), lean), yaw)[1] > V.project(V.leaned(tuple(c), lean), yaw)[1]:
            for k in range(6):                                     # the printed names, on the face we see
                y = PAPER_H * (0.36 - 0.13 * k)
                e = 0.36 if k % 2 else 0.30
                a = V.project(V.leaned(tuple(c - u * PAPER_W * 0.36 + v * y), lean), yaw)[0]
                b = V.project(V.leaned(tuple(c + u * PAPER_W * e + v * y), lean), yaw)[0]
                p.line([a, b], (150, 150, 160), 2.6)
    grips.held(j, 'L', sp, draw, at=tuple(c))
    if kR > 0.5:
        grips.held(j, 'R', sp, lambda p, j2: None)                 # the right hand drawn over the sheet too
    j['_paper'] = (c, u, v)
    return j


INK_C = (30, 26, 28)


def glasses_down(sp, k):
    """The Speaker's reading glasses, low on his nose: k 1 his eyes over the top rim (looking up at the House over
    them), 0 through the lenses (reading, head bowed). A copy of his face settings with the glasses' 'down' share
    (facehouse_c.lens_rows); the people kit draws the copy."""
    kh = dict(sp['kit_house'])
    if not kh.get('glasses'):
        return sp
    kh['glasses'] = dict(kh['glasses'], down=float(k))
    return dict(sp, kit_house=kh)


def _step(sp, spec, u, dist, back=False):
    """One small step straight forward (or back: `back`) by `dist`, the right foot then the left, each lifted as it
    moves, the body carried over them (the Speaker steps off his chair's front so his gown hangs clear of the seat:
    chair test v1 fault a)."""
    import sitting as ST
    s = dict(spec)
    k = 1.0 - u if back else u
    win = {'R': (0.0, 0.55), 'L': (0.4, 0.95)} if not back else {'L': (0.0, 0.55), 'R': (0.4, 0.95)}
    feet = dict(s.get('feet') or {})
    up = {}
    for sd in 'LR':
        a, b = win[sd]
        f = ST.seg(u, a, b)
        kk = 1.0 - f if back else f
        x, z = feet[sd]
        feet[sd] = (x, z + dist * kk)
        up[sd] = 20.0 * math.sin(math.pi * f)
    s['feet'] = feet
    s['foot_up'] = up
    s['dz'] = s.get('dz', 0.0) + dist * ST.ease(k if not back else k)
    return s


STEP = 120.0                        # 0.18 m: the step off the chair


def chair_moves(sp, seat=None):
    """The Speaker's chair moves (section 5, "The Speaker"): reading his papers (head bowed, through his glasses),
    looks up over them, stands and steps forward off the chair, the open hand out ("Order"), the flat hand pushed
    down ("sit down"), steps back and sits again, head back down to the papers. pose(t) -> (j, sp at t), SECS."""
    import sitting as ST
    import people_parts as PPt
    V = PPt.V
    seat = seat or speaker_chair()
    sw = sp.get('shoulders', 150)
    order = (sw + 140, 190.0, 170.0)                     # as arm_out: out to the side at chest height
    push_hi, push_lo = (sw + 90, 300.0, 230.0), (sw + 90, 390.0, 210.0)   # palm flat, pressed down in front
    up = ST.spec_upright(sp, seat)
    T_UP, T_DN = 2.4, 7.3
    S_FWD, S_BACK = (3.5, 4.1), (6.6, 7.2)
    secs = 9.8

    def sm(t, a, b):
        return ST.ease(min(1.0, max(0.0, (t - a) / (b - a))))

    def pose(t):
        if t < T_UP:
            spec = dict(up)
        elif t < T_UP + ST.DUR['stand_up']:
            spec = ST.stand_up(sp, seat, (t - T_UP) / ST.DUR['stand_up'])
        elif t < T_DN:
            spec = ST.stand_up(sp, seat, 1.0)
            if t >= S_BACK[0]:
                spec = _step(sp, spec, min(1.0, (t - S_BACK[0]) / (S_BACK[1] - S_BACK[0])), STEP, back=True)
            elif t >= S_FWD[0]:
                spec = _step(sp, spec, min(1.0, (t - S_FWD[0]) / (S_FWD[1] - S_FWD[0])), STEP)
        elif t < T_DN + ST.DUR['sit_down']:
            spec = ST.sit_down(sp, seat, (t - T_DN) / ST.DUR['sit_down'])
        else:
            spec = dict(up)
        j = ST.realize(sp, seat, spec)
        read = 1.0 - sm(t, 1.6, 2.3) + sm(t, 9.0, 9.6)   # head bowed over the papers, then up, then down again
        j['nod'] = j.get('nod', 0.0) + READ_NOD * read
        k_out = sm(t, 4.1, 4.7) * (1 - sm(t, 5.7, 6.1))
        k_push = sm(t, 5.7, 6.1) * (1 - sm(t, 6.8, 7.2))
        if k_out > 0 or k_push > 0:
            pr = sm(t, 6.1, 6.45) * (1 - sm(t, 6.45, 6.8) * 0.5)
            push = tuple(np.array(push_hi) + (np.array(push_lo) - np.array(push_hi)) * pr)
            goal = push if k_push >= k_out else order
            V.arm_to(j, 'R', _arm_target(j, 'R', max(k_out, k_push), goal), 'down', 'palm')
        kL = 1.0 - sm(t, T_UP + 0.1, T_UP + 0.6) + sm(t, T_DN + 0.9, T_DN + 1.5)   # the left hand keeps the papers;
        kR = 1.0 - sm(t, T_UP, T_UP + 0.3) + sm(t, T_DN + 1.3, T_DN + 1.9)          # the right lets go to stand
        hold_papers(j, sp, kL, kR)
        return j, glasses_down(sp, 1.0 - read)
    return pose, secs, seat


def chair_test(out, yaw=30.0, fps=12, size=(1080, 1920), only=None):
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
    _, box_frame = seated(sp, seat=seat)
    boxes0 = box_frame(yaw).boxes
    hide0 = box_frame(yaw).hide
    bob0 = j0['bob']

    def moved(bxs, j, back=0.0):
        return [((c[0], c[1] + (bob0 - j['bob']), c[2] - j.get('dz', 0.0) - back), h) for c, h in bxs]

    def frame_of(j, back=0.0):
        f = CL.Frame.facing(0.0, (ST_FLOOR() - j['bob']) * CL.K, -j.get('dz', 0.0) * CL.K, yaw, moved(boxes0, j, back))
        f.hide = moved(hide0, j, back)
        return f

    cache = {}

    import sitting as ST
    stand_j = ST.realize(sp, seat, ST.stand_up(sp, seat, 1.0))
    DOWN = ST.DUR['sit_down']
    PRE = 2.0 + DOWN + 2.5          # 2.5 s still in the chair before the clip (0.7 s left the gown still settling
    #                                 as the clip began: Sam 20 Dec, "It is moving without reason when he's sat down")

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
                else:
                    j, back = j0, 0.0
                cache[key] = (frame_of(j, back), j)
            else:
                j = pose(t)[0]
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
        cl.still_log.clear()
        sims[cl.name] = cl.run(at, 0.0, secs)
        bad += CL.faults(cl)
    tmp = tempfile.mkdtemp()
    view_deg, _ = V.drawn_snap(yaw)
    n = int(secs * fps)
    for i in range(n):
        t = i / fps
        if only is not None and not any(abs(t - o) < 0.5 / fps for o in only):
            continue
        j, spt = pose(t)
        k = min(len(sims[cloths[0].name]) - 1, int(round(t * 24)))
        img = Image.new('RGBA', size, (236, 233, 226, 255))
        splits(cloths, j, view_deg)
        pts = [(cl, sims[cl.name][k][1]) for cl in cloths]
        CL.person(img, B.Cam(1.0, size[0] // 2, size[1] // 2), size[0] // 2 - 120, 760, 0.95, spt, t, yaw, j, pts,
                  hide=moved(hide0, j))
        img.convert('RGB').save('%s/f%04d.png' % (tmp, i))
    if only is None:
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(fps), '-i', tmp + '/f%04d.png',
                        '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-vf', 'scale=540:960', out], check=True)
        print(out)
    print('\n'.join(bad) or 'cloth: no faults')
    return tmp, bad


def _font(size):
    from PIL import ImageFont
    try:
        return ImageFont.load_default(size=size)
    except TypeError:
        return ImageFont.load_default()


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
    CL.person(img, B.Cam(1.0, size[0] // 2, size[1] // 2), size[0] // 2, 560, 1.15, sp, 0.0, yaw, j, pts,
              hide=getattr(fr, 'hide', ()))
    return img.convert('RGB'), bad


def sheet(out):
    from PIL import Image, ImageDraw
    import people_parts as PPt
    V = PPt.V
    sp = _speaker()
    j0 = V.standing(sp)
    js, sframe = seated(sp, seat=speaker_chair())     # his own green chair (the kit's red armchair read as wrong)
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
        g.text((i * W + 10, 6), label, fill=(20, 20, 20), font=_font(26))   # readable at phone size
    s.save(out, quality=88)
    print(out)
    print('\n'.join(bad) or 'cloth: no faults')
    return out, bad


if __name__ == '__main__':
    if sys.argv[1:2] == ['sheet']:
        sheet(sys.argv[2])
    elif sys.argv[1:2] == ['chair']:
        chair_test(sys.argv[2], *(float(a) for a in sys.argv[3:4]))
