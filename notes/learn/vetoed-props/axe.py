#!/usr/bin/env python3
"""Vetoed practice, chat 2 (17 Dec): the axe, rebuilt by moves by numbers (rule 102, source/moveplan.py's order).

Chat 1's axe was rejected (handover.md): the axe passed through his head and body on every swing, because nothing
ever asked what crosses what. Here every pose is judged in the solid room BEFORE it is drawn:

  1 the room ....... the film's desk camera and Trump's place (source/vetoed.py CAMS['desk'], his mark), the desk as
                     solids, his body as the shared solids (clipcheck.person_solids), the axe as solids (haft and head)
  2 the tries ...... moveplan.sweep: every bite point on the desk from every standing spot; every top of the swing
  3 the judge ...... judge(): the figure guard (his arms drawn by the kit), then THROUGH (axe vs every part of him and
                     the desk; his arms and hands vs his own head and body; him vs the desk), LAYER for the prop (where
                     the axe covers him on screen it must be nearer the lens there), the FACE test (no arm over
                     his face on screen), SEEN (the blade's face turned to us by at least half)
  4 the plan ....... the passing bite and top nearest the bill, the swing between them; timeline below
  5 the body ....... both hands on the haft (held3d.body_point: where the camera sees the grip), elbows by
                     moveplan.arm_to; lean back at the top, forward and down at the bite; out of breath between
  6 the check ...... moveplan.scan every 12th of a second (48th round a fault) with the same judge
  7 the record ..... moveplan.record('vetoed', ...)

    python3 notes/learn/vetoed-props/axe.py plan          the tries, the plan, the scan, the record
    python3 notes/learn/vetoed-props/axe.py still T OUT   one frame
    python3 notes/learn/vetoed-props/axe.py clip OUT      the clip (12 drawings a second, as the film)
"""
import functools
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'source'))
sys.path.insert(0, HERE)
import vetoed_practice as PR               # noqa: E402  chat 1's room, desk-top drawing and axe picture (not its poses)
import sets as S                    # noqa: E402
import views as V                   # noqa: E402
import moves                        # noqa: E402
import lying                        # noqa: E402
import held3d                       # noqa: E402
import moveplan as MP               # noqa: E402
import clipcheck as C               # noqa: E402

import midterminal_set as MS       # noqa: E402
MS.VISITOR_CHAIRS = ()              # as the film: the two wooden chairs before the desk left out (source/vetoed.py)

FILM = 'vetoed-axe-practice'
FPS = 12                            # the film's drawings a second
CAM = S.Cam((0.3, 1.38, -3.0), (0.3, 1.22, 3.0), focal=2500)     # source/vetoed.py CAMS['desk'] (locked)
PR.CAM = CAM                        # chat 1's room and desk-top drawing, through the film's camera
H = PR.HEIGHT                       # 1.90 m
UNIT = V.M_PER_UNIT * H / 1.75      # metres per person unit for him
SP = PR.SP
FACE = PR.FACE                      # a hair off square (chat 1's trap b)
HEAD_FACING = (0.25, -1.0)          # his head a little towards the aide (screen right); eyes on him always
TOP = PR.TOP                        # 0.76 m
DESK_TOP = ((-0.95, TOP - 0.04, 2.515), (0.95, TOP, 3.485))         # the top slab, with its overhang
DESK_BODY = ((-0.915, 0.0, 2.545), (0.915, TOP - 0.04, 3.455))       # pedestals and front panel
TOUCH = C.TOUCH                     # m: 2 cm, the shared clipping check's own limit for people drawn at rough sizes:
#                                     Trump has no measured sizes (truesize cannot measure him: no side view), so
#                                     world's 0.5 cm for measured people does not apply; the fists round the haft
#                                     are allowed (_outside_fist)
BITE = 0.015                        # m: the edge sinks this far into the top at the bite (and no further)
GRIP_BUTT, GRIP_HIGH = 0.06, 0.30   # m along the haft: the cross hand at the butt, the near hand up the haft
X_MARK = 0.0                        # his mark across (the film's trump_stand x)
CLEAR_PX = 6                        # px: an arm or the axe at least this far off his face on screen


# ---------------------------------------------------------------------------------------------- 1 the room
def place(z):
    return lying.place(CAM, X_MARK, z, 0.0, H)


def facing_at(x, z):
    """Front on at every step (rule 38): turned to the lens as he is on his mark, a hair off square there (chat 1's
    trap b: dead square, the kit mirrors his sides but held3d's aim does not)."""
    d = np.array((CAM.pos[0] - x, CAM.pos[2] - z), float)
    d /= np.linalg.norm(d)
    d0 = np.array((CAM.pos[0] - X_MARK, CAM.pos[2] - SPOTS[1]), float)
    d0 /= np.linalg.norm(d0)
    f0 = np.array(FACE, float) / np.linalg.norm(FACE)
    a = math.atan2(f0[1], f0[0]) - math.atan2(-d0[1], -d0[0])
    b = math.atan2(-d[1], -d[0]) + a
    return (math.cos(b), math.sin(b))


def yaw_at(x, z):
    return CAM.yaw_of((x, 0, z), facing_at(x, z))


def axe_geom(butt, u, b):
    """The axe from its butt along u (unit), the blade pointing b (made square to u): picture parts and solids."""
    parts = PR.axe_parts(butt, u, b)
    u = PR.unit(u)
    b = PR.unit(np.asarray(b, float) - u * float(np.dot(b, u)))
    eye = parts['top'] - u * 0.04
    sol = [C.capsule('axe', 'haft', np.asarray(butt, float), parts['top'], 0.017),
           C.card('axe', 'head', eye - b * 0.05 - u * 0.10, b * 0.245, u * 0.21, 0.011)]
    edge_low = min(parts['edge'], key=lambda p: p[1])
    return parts, sol, edge_low


def desk_solids():
    return [C.box('desk', 'top', *DESK_TOP), C.box('desk', 'body', *DESK_BODY)]


# ---------------------------------------------------------------------------------------------- 5 the body
def hold(j, z, butt, u, slide=GRIP_HIGH, x=X_MARK, poles=('lvl', 'lvl')):
    """Both hands on the haft where the camera sees the grips: the cross hand (kit R, screen right shoulder) at the
    butt, the near hand (kit L) `slide` m up. Elbows: 'lvl' moveplan.arm_to (out to the side), or a kit pole."""
    tgt = held3d.body_point(CAM, x, z, yaw_at(x, z), j, lying.place(CAM, x, z, 0.0, H), H)
    butt = np.asarray(butt, float)
    g = {'R': butt + PR.unit(u) * GRIP_BUTT, 'L': butt + PR.unit(u) * slide}
    for (side, w), pole in zip(g.items(), poles):
        q = tgt(tuple(w))
        V.arm_to(j, side, q, pole_vec(j, side, q, pole), 'fist')
        j.setdefault('_tgt', {})[side] = q
    j['grip'] = {'L', 'R'}
    return g


def pole_vec(j, side, q, pole):
    """An elbow pole as views.arm_to takes it: 'lvl' (moveplan.arm_to), a kit name, or ('mix', a, b, w): the two
    blended (so an elbow turns between two poses, never jumps)."""
    if isinstance(pole, tuple) and pole and pole[0] == 'mix':
        a, b = (np.asarray(pole_vec(j, side, q, p), float) for p in pole[1:3])
        return tuple(PR.unit(a + (b - a) * pole[3]))
    if pole == 'lvl':
        return MP.arm_to(j, side, q)
    return V.POLES[pole] if isinstance(pole, str) else pole


def pose(st):
    """A state -> (j, axe parts, axe solids, edge's lowest point, grips). st: dict(z, butt, u, b, slide, lean, bob,
    poles, t, walk)."""
    j = moves.gait(SP, st['t'], 'brisk') if st.get('walk') else V.standing(SP)
    j['props'] = []
    j['lean'] = st.get('lean', 0.0)
    j['bob'] = j.get('bob', 0.0) + st.get('bob', 0.0)
    if st.get('butt') is None:
        if st.get('after'):                                 # just let go: the arms swing on down to his sides
            q0, u = st['after']
            rest = V.standing(SP)
            for side in 'LR':
                el, wr = np.asarray(rest['el' + side], float), np.asarray(rest['wr' + side], float)
                q1 = el + PR.unit(wr - el) * (V.F.FORE * 0.98 + V.F.HAND['fist'])
                q = np.asarray(q0[side], float) + (q1 - np.asarray(q0[side], float)) * u
                V.arm_to(j, side, tuple(q), pole_vec(j, side, tuple(q), ('mix', 'out', 'down', u)), 'fist')
        return j, None, [], None, {}
    g = hold(j, st['z'], st['butt'], st['u'], st.get('slide', GRIP_HIGH), st.get('x', X_MARK),
             st.get('poles', ('lvl', 'lvl')))
    parts, sol, edge = axe_geom(st['butt'], st['u'], st['b'])
    return j, parts, sol, edge, g


def body_solids(j, x, z):
    keep = C.U
    C.U = UNIT
    try:
        fx, fz = facing_at(x, z)                            # his facing in the room (0 = towards -z, + to +x)
        return C.person_solids('trump', j, x, z, math.degrees(math.atan2(fx, -fz)), SP)
    finally:
        C.U = keep


# ---------------------------------------------------------------------------------------------- 3 the judge
def _scr(p):
    (X, Y), k = CAM.project(tuple(float(c) for c in p))
    return np.array((X, Y)), k


def _pt_seg2(p, a, b):
    ab = b - a
    t = 0.0 if not ab.dot(ab) else max(0.0, min(1.0, float((p - a).dot(ab) / ab.dot(ab))))
    return float(np.linalg.norm(p - (a + ab * t))), t


def _seg_seg2(a, b, c, d, n=9):
    return min(_pt_seg2(a + (b - a) * u, c, d)[0] for u in np.linspace(0, 1, n))


def axe_points(sol):
    """Points along the axe's solids (world), for the screen tests."""
    haft, head = sol
    pts = [haft.a + (haft.b - haft.a) * u for u in np.linspace(0, 1, 15)]
    for su in np.linspace(0, 1, 5):
        for sv in np.linspace(0, 1, 4):
            pts.append(head.a + head.u * su + head.v * sv)
    return pts


FIST = 0.055                        # m: half a fist's width along the haft (a fist is about 9-11 cm across)


def _outside_fist(haft, grip):
    """The haft's pieces beyond the fist that holds it at `grip` (where the hand wraps it, the forearm may meet it)."""
    a, b = haft.a, haft.b
    L = float(np.linalg.norm(b - a))
    u = (b - a) / (L or 1.0)
    t = float(np.dot(np.asarray(grip, float) - a, u))
    out = []
    if t - FIST > 0.005:
        out.append(C.capsule('axe', 'haft', a, a + u * (t - FIST), haft.r))
    if t + FIST < L - 0.005:
        out.append(C.capsule('axe', 'haft', a + u * (t + FIST), b, haft.r))
    return out


WRIST = 0.08                        # m: the forearm's end next to the fist, where a real wrist bends
WRIST_DEEP = 0.035                  # m: there the haft may press in up to a forearm's own thickness, no further
#   Sam, 17 Dec: "we are using simple circles as our hands ... those movements are implied in the simplicity of the
#   circle hand ... you're just artificially locking the moves because you're seeing the circle wrists as static."
#   Measured first (chat 3): every haft-into-forearm fault on the swing (61 of 61) was a 2-3 cm graze within 8 cm of
#   the wrist; none deeper along the arm. The wrist turn is never drawn (circle hands), so the stiff forearm
#   running into the circle was the lock. The rest of the forearm, the elbow, the body and the head keep TOUCH.


def _forearm_overlap(haft, fore, grip):
    """How far the haft (beyond the fist) passes into the forearm, the wrist end allowed WRIST_DEEP - TOUCH more."""
    g = np.asarray(grip, float)
    a, b = fore.a, fore.b
    if np.linalg.norm(a - g) < np.linalg.norm(b - g):
        a, b = b, a                                         # a: the elbow end, b: the wrist end
    L = float(np.linalg.norm(b - a)) or 1.0
    k = max(0.0, 1.0 - WRIST / L)
    mid = a + (b - a) * k
    arm = C.capsule(fore.owner, fore.part, a, mid, fore.r)
    wrist = C.capsule(fore.owner, fore.part, mid, b, fore.r)
    out = 0.0
    for piece in _outside_fist(haft, grip):
        out = max(out, C.overlap(piece, arm), C.overlap(piece, wrist) - (WRIST_DEEP - TOUCH))
    return out


def solid_faults(j, sol, x, z, bite_ok=False, grips=None, parts=None):
    """THROUGH in metres: the axe vs every part of him and the desk; his arms vs his own head and body; him vs the
    desk. bite_ok: the head may sit BITE m into the top (and no deeper)."""
    out = []
    body = body_solids(j, x, z)
    desk = desk_solids()
    for a in sol:
        for s in body:
            if a.part == 'haft' and s.part.startswith('hand'):
                continue                                         # the fists round the haft
            if a.part == 'haft' and s.part.startswith('forearm') and grips:
                o = _forearm_overlap(a, s, grips[s.part[-1]])
            else:
                o = C.overlap(a, s)
            if o > TOUCH:
                out.append(f'THROUGH axe {a.part} into his {s.part} by {o * 100:.0f} cm')
        for d in desk:
            o = C.overlap(a, d)
            lim = BITE + 0.004 if (bite_ok and a.part == 'head' and d.part == 'top') else TOUCH
            if o > lim:
                out.append(f'THROUGH axe {a.part} into the desk {d.part} by {o * 100:.0f} cm')
    # DEEP (axe chat 5, Sam's notes): C.overlap measures how far two solids must part, so a thin blade (about 2 cm)
    # lying wholly inside the desk or him reads at most its own thickness, never more than TOUCH: the carried blade
    # hung 22 cm inside the desk and passed. Every point of the axe is tested for being inside instead.
    (dx0, _, dz0), (dx1, _, dz1) = DESK_TOP
    lim = BITE + 0.004 if bite_ok else TOUCH
    deep_desk, deep_body = 0.0, {}
    drawn = axe_points(sol) if parts is None else \
        [np.asarray(p, float) for k in ('haft', 'haft_side') for p in parts[k]] + \
        [np.asarray(p, float) for poly in parts['head'] for p in poly]      # the axe as drawn, not its rounder solid
    if parts is not None:                                                  # (the solid reads 2 cm below the drawn
        h = [np.asarray(p, float) for p in parts['haft']]                  # edge at the bite)
        drawn += [h[0] + (h[-1] - h[0]) * u for u in np.linspace(0, 1, 15)] if len(h) >= 2 else []
    for q in drawn:
        q = np.asarray(q, float)
        if dx0 < q[0] < dx1 and dz0 < q[2] < dz1 and 0.0 < q[1] < TOP - lim:
            deep_desk = max(deep_desk, TOP - q[1])
        for b in body:
            if b.part.startswith(('hand', 'forearm')):
                continue                                    # the fists and forearms round the haft (THROUGH above)
            d, _ = _pt_seg2(q, np.asarray(b.a, float), np.asarray(b.b, float))
            if d < b.r - TOUCH:
                deep_body[b.part] = max(deep_body.get(b.part, 0.0), b.r - d)
    if deep_desk:
        out.append(f'DEEP the axe is inside the desk by {deep_desk * 100:.0f} cm')
    for part, d in sorted(deep_body.items()):
        out.append(f'DEEP the axe is inside his {part} by {d * 100:.0f} cm')
    by = {s.part: s for s in body}
    for side in 'LR':
        for limb in ('forearm' + side, 'hand' + side):
            for core in ('head', 'body'):
                for s in body:
                    if s.part == core and limb in by:
                        o = C.overlap([q for q in body if q.part == limb][0], s)
                        if o > TOUCH:
                            out.append(f'THROUGH his {limb} into his own {core} by {o * 100:.0f} cm')
                            break
        if 'arm' + side in by and 'head' in by:
            o = C.overlap(by['arm' + side], by['head'])
            if o > TOUCH:
                out.append(f'THROUGH his upper arm {side} into his head by {o * 100:.0f} cm')
    for s in body:
        if s.part == 'body' and z < 3.6:
            continue                    # KNOWN, not this job's: at the film's mark 3.45 his belly is ~12 cm inside the
            #                             desk (hidden by it); the moves chat owns his mark (notes/archive/vetoed.md). Arms,
            #                             hands and head are still tested against the desk.
        if s.part.startswith(('body', 'arm', 'forearm', 'hand', 'head')):
            for d in desk:
                o = C.overlap(s, d)
                if o > TOUCH:
                    out.append(f'THROUGH his {s.part} into the desk {d.part} by {o * 100:.0f} cm')
    return sorted(set(out)), body


_HEADBOX = {}


def head_box():
    """The drawn head WITH its hair, off the kit's own drawing of him on his mark: (left, top, right, bottom) in px
    from the head solid's centre on screen. The head solid is a ball the size of the face; his quiff stands out past
    it (chat 2: the haft crossed the hair, 20-80 cm in front of him, drawn under it, with the ball test passing)."""
    if 'b' not in _HEADBOX:
        z = SPOTS[1]
        j = V.standing(SP)
        lay = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0))
        lying.stand(lay, CAM, SP, X_MARK, z, facing_at(X_MARK, z), j, 0.0, height=H, head_facing=HEAD_FACING,
                    shadow_alpha=0)
        a = np.asarray(lay)[..., 3] > 0
        head = [q for q in body_solids(j, X_MARK, z) if q.part == 'head'][0]
        (hx, hy), k = _scr(head.a)
        (_, ny), _ = _scr(np.array((X_MARK, 1.43, z)))          # the shoulders' line: below it is not head
        rows = np.where(a[:int(ny)].any(1))[0]
        top = rows.min()
        band = a[top:int(hy + head.r * k)]
        cols = np.where(band.any(0))[0]
        _HEADBOX['b'] = (cols.min() - hx, top - hy, cols.max() - hx, head.r * k)
    return _HEADBOX['b']


def _in_head(q, hc, pad):
    l, t, r, b = head_box()
    return hc[0] + l - pad < q[0] < hc[0] + r + pad and hc[1] + t - pad < q[1] < hc[1] + b + pad


def _seg_in_head(a, b, hc, pad):
    return any(_in_head(a + (b - a) * u, hc, pad) for u in np.linspace(0, 1, 9))


def screen_faults(j, sol, body):
    """On screen: FACE (no arm or hand over his face; the axe may cross it, Sam 17 Dec) and LAYER for the prop (where the axe covers him, it is
    nearer the lens there, so drawing it over him is true)."""
    out = []
    head = [s for s in body if s.part == 'head'][0]
    hc, k = _scr(head.a)
    hr = head.r * k
    for s in body:
        if s.part.startswith(('arm', 'forearm', 'hand')):
            a, ka = _scr(s.a)
            b, _ = _scr(s.b)
            if _seg_in_head(a, b, hc, s.r * ka + CLEAR_PX):
                out.append(f'FACE his {s.part} over his head (face or hair) on screen')
    # The axe over his head or hair on screen is NOT a fault (Sam, 17 Dec: "It's not a problem if an item goes across
    # the face or the hair while he's swinging an axe ... it makes sense when somebody is making that movement").
    # What matters is the drawing order: the held axe is drawn over him, so where it covers his head or hair on
    # screen it must really be nearer the lens than the front of his head (the hair has no solid: head_box).
    cam = np.asarray(CAM.pos, float)
    head_front = float(np.linalg.norm(np.asarray(head.a, float) - cam)) - head.r
    for p in axe_points(sol):
        q, _ = _scr(p)
        if _in_head(q, hc, 0.0):
            d = float(np.linalg.norm(p - cam)) - head_front
            if d > 0.01:
                out.append(f'LAYER the axe is drawn over his head or hair but is {d * 100:.0f} cm behind its front')
                break
    worst = {}
    wrists = [np.asarray(s.b if s.part.startswith('forearm') else s.a, float) for s in body
              if s.part.startswith('forearm')]
    for p in axe_points(sol):
        if any(np.linalg.norm(p - w) < 0.09 for w in wrists):
            continue                                          # in the fist: the kit draws the hand over it
        q, kp = _scr(p)
        dp = float(np.linalg.norm(p - cam))
        for s in body:
            if s.part.startswith('hand'):
                continue
            a, ka = _scr(s.a)
            b, _ = _scr(s.b)
            dist, t = _pt_seg2(q, a, b)
            if dist < s.r * ka:                               # the axe point lies over this part on screen
                c = s.a + (s.b - s.a) * t
                front = float(np.linalg.norm(c - cam)) - s.r
                if dp > front + 0.01:
                    worst[s.part] = max(worst.get(s.part, 0.0), dp - front)
    for part, d in sorted(worst.items()):
        out.append(f'LAYER the axe is drawn over his {part} but is {d * 100:.0f} cm behind it')
    return out


GRIP_TOL = 0.02                     # m: a fist's contact point this far from its grip on the haft is not holding it


def grip_faults(j, grips):
    """REACH: each fist's contact point (as the kit drew it, views.arm_to) on the point the camera sees as its grip,
    measured in the drawing's own frame (held3d.body_point), so no solid's rounding enters it."""
    out = []
    for side in grips:
        q = j.get('_tgt', {}).get(side)
        if q is None:
            continue
        el, wr = np.asarray(j['el' + side], float), np.asarray(j['wr' + side], float)
        end = el + PR.unit(wr - el) * (V.F.FORE * 0.98 + V.F.HAND['fist'])
        d = float(np.linalg.norm(end - np.asarray(q, float))) * UNIT
        if d > GRIP_TOL:
            out.append(f'REACH his {side} fist {d * 100:.0f} cm off its grip on the haft')
    return out


def seen_share(sol):
    """How much of the blade's face turns to the lens (0 edge on, 1 flat to us)."""
    head = sol[1]
    n = PR.unit(np.cross(head.u, head.v))
    to = PR.unit(np.asarray(CAM.pos, float) - (head.a + (head.u + head.v) / 2))
    return abs(float(n.dot(to)))


def figure_check(j, x, z, t=0.0):
    """The kit's own figure guard on his arms: draw him (small layer) with the guard on; raises when refused."""
    import figure as F
    import burnham as B
    VB = V                             # views (views_b is part of it)
    F.guard(B)
    for sd in 'LR':                    # chat 5: the film draws him through views_d, whose 3D arm test refused a carry
        VB.check_arm3(j, sd, f"trump's {sd} arm")   # this tool's own drawing passed (17.29 s: L elbow under 25 degrees)
    lay = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0))
    lying.stand(lay, CAM, SP, x, z, facing_at(x, z), dict(j, props=[]), t, height=H, head_facing=HEAD_FACING,
                shadow_alpha=0)


CARRY_HEAD_MAX = 1.15    # m: the axe head's top while he walks it in: below his chest (Sam, 17 Dec, axe chat 5: "the first
#                          thing that the axe does is go through his own neck": carried at 0.65 of the down swing the
#                          blade sat at his throat; only the head and hair were tested, never the neck)


def carry_high(st):
    """The carried axe's head above his chest (at his neck or face while he walks): a carry fault."""
    parts, _, _ = axe_geom(np.asarray(st['butt'], float), st['u'], st['b'])
    return max(float(p[1]) for poly in parts['head'] for p in poly) > CARRY_HEAD_MAX


def drawing_refused(st):
    """The kit's figure guard on this state, on or off screen: its refusal, or ''."""
    import figure as F
    try:
        figure_check(pose(st)[0], st.get('x', X_MARK), st['z'], st.get('t', 0.0))
    except F.FigureError as e:
        return f'DRAWN {e}'
    return ''


def judge_state(st, bite_ok=False, draw=True, seen_min=MP.SEEN_SHARE):
    """moveplan.judge_with over one state: ('ok', seen) or (why, seen)."""
    x, z = st.get('x', X_MARK), st['z']
    box = {}

    def drawn():
        j, parts, sol, edge, g = pose(st)
        box.update(j=j, sol=sol, edge=edge, g=g, parts=parts)
        if draw:
            figure_check(j, x, z, st.get('t', 0.0))

    def solid():
        f, body = (solid_faults(box['j'], box['sol'], x, z, bite_ok, box.get('g'), box.get('parts')) if box['sol']
                   else ([], body_solids(box['j'], x, z)))
        f += screen_faults(box['j'], box['sol'], body) if box['sol'] else []
        f += grip_faults(box['j'], box.get('g') or {})
        sh = seen_share(box['sol']) if box['sol'] else 1.0
        if sh < seen_min:
            f.append(f'SEEN the blade is edge on to us ({sh:.2f} of its face shows)')
        return '; '.join(f)

    return MP.judge_with(drawn, solid=solid,
                         seen=lambda: seen_share(box['sol']) if box.get('sol') and seen_min > 0 else 1.0)


def faults_of(st, bite_ok=False):
    v, _ = judge_state(st, bite_ok)
    return [] if v == 'ok' else [v]


# ---------------------------------------------------------------------------------------------- 2 the tries
UP = np.array((0.0, 1.0, 0.0))
POLES = (('lvl', 'lvl'), ('down', 'lvl'), ('lvl', 'down'), ('down', 'down'))


def plane_dir(alpha):
    """The swing's direction across the floor: alpha degrees from straight at the lens towards screen right."""
    a = math.radians(alpha)
    return np.array((math.sin(a), 0.0, -math.cos(a)))


def swing_ub(alpha, phi):
    """Haft u and blade b at swing angle phi (0: haft straight up; 90: level, pointing along the swing)."""
    d, p = plane_dir(alpha), math.radians(phi)
    return UP * math.cos(p) + d * math.sin(p), -UP * math.sin(p) + d * math.cos(p)


def bite_state(target, z, alpha, phi, slide, poles):
    """The state with the edge's lowest point BITE m into the top at target (x, z on the desk)."""
    u, b = swing_ub(alpha, phi)
    _, _, edge = axe_geom(np.zeros(3), u, b)
    goal = np.array((target[0], TOP - BITE, target[1]))
    return dict(z=z, butt=goal - np.asarray(edge, float), u=u, b=b, slide=slide, poles=poles, lean=6.0, bob=10.0)


BITE_GRID = dict(alpha=(25, 35, 45, 55, 65), phi=(95, 105, 115, 125), slide=(0.14, 0.22))


def best_bite(target, z, draw=False):
    """The bite pose for this target from this spot: every swing angle, plane, grip and elbow tried; the passing one
    showing most of the blade, or the fault of the nearest miss."""
    ok, miss = [], None
    for alpha in BITE_GRID['alpha']:
        for phi in BITE_GRID['phi']:
            for slide in BITE_GRID['slide']:
                for poles in POLES:
                    st = bite_state(target, z, alpha, phi, slide, poles)
                    v, sh = judge_state(st, bite_ok=True, draw=draw)
                    if v == 'ok':
                        ok.append((sh, alpha, phi, slide, poles))
                    elif miss is None or v.count(';') < miss.count(';'):
                        miss = v
    if ok:
        return max(ok)
    return miss


def judge_bite(target, z):
    """moveplan's judge for sweep: (verdict, seen share)."""
    r = best_bite(target, z)
    if isinstance(r, tuple):
        sh, alpha, phi, slide, poles = r
        v, sh = judge_state(bite_state(target, z, alpha, phi, slide, poles), bite_ok=True, draw=True)
        return (v, sh) if v != 'ok' else ('ok', sh)
    return (r or 'no pose', 0.0)


BITE_TARGETS = [(x, zz) for x in (-0.15, 0.0, 0.15, 0.3) for zz in (2.75, 2.9, 3.05, 3.2, 3.3)]
SPOTS = (3.41, 3.45, 3.49)          # chat 3: the film's own mark (vetoed MARKS['trump_stand'] z 3.45; the moves chat
#                                     keeps it there), so the blade lands on the film's bill, not 17 cm behind it


# ---------------------------------------------------------------------------------------------- drawing
_TARGET = [None]
BILL = (0.1, 2.68)                  # the bill's middle on the desk: the film's PAPER (cuts drawn there on each chop)
BILL_WH = (0.216, 0.279)


def draw_bill(d, cut=0):
    cx, cz = BILL
    w, h = BILL_WH
    g = 0.012 * cut
    pcs = ([[(cx - w / 2, cz - h / 2), (cx + w / 2, cz - h / 2), (cx + w / 2, cz + h / 2), (cx - w / 2, cz + h / 2)]]
           if cut == 0 else
           [[(cx - w / 2 - g, cz - h / 2), (cx - g, cz - h / 2 + 0.01), (cx - g, cz + h / 2), (cx - w / 2 - g, cz + h / 2)],
            [(cx + g, cz - h / 2), (cx + w / 2 + g, cz - h / 2 - 0.01), (cx + w / 2 + g, cz + h / 2),
             (cx + g, cz + h / 2 + 0.01)]])
    for pc in pcs:
        q = [PR.P((x, TOP + 0.002, z)) for x, z in pc]
        d.polygon(q, fill=PR.PAPER)
        d.line(q + [q[0]], fill=PR.INK, width=1)


def draw_him(img, st, t):
    """Him with the axe over the room: the desk hides his body; his arms and the axe show over its top."""
    x, z = st.get('x', X_MARK), st['z']
    j, parts, sol, edge, g = pose(dict(st, t=t))
    if parts is not None:
        cut = bool(st.get('cut'))
        centre = np.asarray(st['butt'], float) + PR.unit(st['u']) * 0.45
        wrap = math.dist(CAM.pos, centre) < math.dist(CAM.pos, (x, 1.35 * H / 1.75, z)) - 0.15

        def draw(p, j2, parts=parts, cut=cut):
            if wrap:
                for sd in ('L', 'R'):
                    V.arm(p, j2, sd, SP)
            PR.draw_axe(_TARGET[0], parts, cut)
        draw.held = True
        j['props'] = [draw]
        if wrap:
            j['wrap'] = {'L', 'R'}
    A = Image.new('RGBA', img.size, (0, 0, 0, 0))
    _TARGET[0] = A
    lying.stand(A, CAM, SP, x, z, facing_at(x, z), j, t, height=H, head_facing=HEAD_FACING, shadow_alpha=0)
    plain = V.standing(SP)
    plain.update(lean=j.get('lean', 0.0), bob=j.get('bob', 0.0), props=[])
    Bp = Image.new('RGBA', img.size, (0, 0, 0, 0))
    lying.stand(Bp, CAM, SP, x, z, facing_at(x, z), plain, t, height=H, head_facing=HEAD_FACING, shadow_alpha=0)
    a, b = np.asarray(A), np.asarray(Bp)
    on = a[..., 3] > 0
    arms = on & ((np.abs(a.astype(int) - b.astype(int)).sum(-1) > 6) | (b[..., 3] == 0))
    show = on & ((~PR._ROOM['desk']) | (arms & ~PR._ROOM['front']))
    a = a.copy()
    a[..., 3] = np.where(show, a[..., 3], 0)
    img.alpha_composite(Image.fromarray(a))


def still_of(st, t=0.0, cut=0):
    img = PR.room()
    d = ImageDraw.Draw(img)
    draw_bill(d, cut)
    draw_him(img, st, t)
    return img


# the tries, turned round: where the HANDS can be (in front of his belly, within reach), the blade lands where it lands
POLES = (('lvl', 'lvl'), ('down', 'lvl'), ('lvl', 'down'), ('down', 'down'), ('out', 'out'), ('front', 'front'),
         ('down', 'out'), ('out', 'down'))


def bite_from_hands(M, z, alpha, slide, poles, lean=6.0, bob=10.0):
    """The state whose fists' middle is at M (world) with the swing turned alpha, the haft dipped until the edge
    sits BITE m into the desk top; None when it never reaches the top within a level-to-steep haft."""
    M = np.asarray(M, float)
    mid = (GRIP_BUTT + slide) / 2

    def edge_y(phi):
        u, b = swing_ub(alpha, phi)
        _, _, e = axe_geom(M - u * mid, u, b)
        return e[1] - (TOP - BITE), u, b

    lo, hi = 60.0, 150.0
    if edge_y(lo)[0] < 0 or edge_y(hi)[0] > 0:
        return None
    for _ in range(30):
        m = (lo + hi) / 2
        if edge_y(m)[0] > 0:
            lo = m
        else:
            hi = m
    _, u, b = edge_y(hi)
    return dict(z=z, butt=M - u * mid, u=u, b=b, slide=slide, poles=poles, lean=lean, bob=bob, phi=hi,
                alpha=alpha)


def landed(st):
    _, _, e = axe_geom(st['butt'], st['u'], st['b'])
    return float(e[0]), float(e[2])


HAND_GRID = dict(x=(-0.3, -0.25, -0.2), y=(1.1, 1.15, 1.2), fwd=(0.2, 0.25, 0.3))   # chat 5: from x -0.2 .. 0.1 every
#   passing bite landed 26+ cm right of the bill; further left the R forearm goes into his body; this patch (measured)
#   holds the passing bites ON the bill (best 4 cm from its middle)
ALPHAS = (30, 35, 40)
SLIDES = (0.14, 0.22)


def judge_hands(M3, z):
    """moveplan judge: hands' middle (x, y, metres in front of his body) from spot z -> the best passing bite."""
    x, y, fwd = M3
    M = (x, y, z - fwd)
    best, miss = None, None
    for alpha in ALPHAS:
        for slide in SLIDES:
            for poles in POLES:
                st = bite_from_hands(M, z, alpha, slide, poles)
                if st is None:
                    miss = miss or 'the blade never reaches the desk top'
                    continue
                lx, lz = landed(st)
                if not (DESK_TOP[0][0] + 0.05 < lx < DESK_TOP[1][0] - 0.05 and DESK_TOP[0][2] + 0.03 < lz):
                    miss = miss or 'lands off the desk top'
                    continue
                v, sh = judge_state(st, bite_ok=True, draw=False)
                if v == 'ok':
                    if best is None or sh > best[0]:
                        best = (sh, alpha, slide, poles)
                elif miss is None or miss.startswith(('the blade', 'lands')) or v.count(';') < miss.count(';'):
                    miss = v
    if best is None:
        return (miss or 'no pose', 0.0)
    sh, alpha, slide, poles = best
    v, sh = judge_state(bite_from_hands(M, z, alpha, slide, poles), bite_ok=True, draw=True)
    return (v, sh)


def best_for(M3, z):
    x, y, fwd = M3
    M = (x, y, z - fwd)
    out = []
    for alpha in ALPHAS:
        for slide in SLIDES:
            for poles in POLES:
                st = bite_from_hands(M, z, alpha, slide, poles)
                if st is None:
                    continue
                v, sh = judge_state(st, bite_ok=True, draw=False)
                if v == 'ok':
                    out.append((sh, alpha, slide, poles, landed(st)))
    return sorted(out, reverse=True)


HAND_TARGETS = [(x, y, f) for x in HAND_GRID['x'] for y in HAND_GRID['y'] for f in HAND_GRID['fwd']]


# ---------------------------------------------------------------------------------------------- the top of the swing
def top_state(M, z, alpha, phi, slide, poles, lean=-4.0):
    """Fists' middle at M, the haft at swing angle phi (negative: cocked back past upright)."""
    M = np.asarray(M, float)
    u, b = swing_ub(alpha, phi)
    mid = (GRIP_BUTT + slide) / 2
    return dict(z=z, butt=M - u * mid, u=u, b=b, slide=slide, poles=poles, lean=lean, bob=0.0, phi=phi, alpha=alpha)


TOP_GRID = dict(x=(-0.4, -0.3, -0.2, -0.1, 0.0), y=(1.3, 1.4, 1.5, 1.6, 1.9, 2.0), fwd=(0.25, 0.3, 0.35))   # chat 3: 15 cm
#                                     forward put his crossing forearm 2-3 cm into his chest at the swing's start
TOP_PHI = (-40, -25, -10, 5)
TOP_ALPHA = (35, 55, 75)
TOP_SLIDE = (0.14, 0.3)


def best_tops(M3, z, draw=False, first=False):
    x, y, fwd = M3
    M = (x, y, z - fwd)
    out = []
    for alpha in TOP_ALPHA:
        for phi in TOP_PHI:
            for slide in TOP_SLIDE:
                for poles in POLES:
                    st = top_state(M, z, alpha, phi, slide, poles)
                    v, sh = judge_state(st, draw=draw)
                    if v == 'ok':
                        out.append((st['butt'][1] + 0.86 * st['u'][1], sh, alpha, phi, slide, poles))
                        if first:
                            return out
    return sorted(out, key=lambda r: (-r[0], -r[1]))


def judge_top(M3, z):
    r = best_tops(M3, z)
    if r:
        hi, sh, alpha, phi, slide, poles = r[0]
        x, y, fwd = M3
        return judge_state(top_state((x, y, z - fwd), z, alpha, phi, slide, poles), draw=True)
    x, y, fwd = M3
    st = top_state((x, y, z - fwd), z, 55, -25, 0.14, POLES[0])
    return (judge_state(st, draw=False)[0], 0.0)


TOP_TARGETS = [(x, y, f) for x in TOP_GRID['x'] for y in TOP_GRID['y'] for f in TOP_GRID['fwd']]


# ---------------------------------------------------------------------------------------------- 4 the swing between
def fists(st):
    return np.asarray(st['butt'], float) + PR.unit(st['u']) * (GRIP_BUTT + st.get('slide', GRIP_HIGH)) / 2


def between(a, b, s, bow=(0.0, 0.0, 0.0), poles=None):
    """The state s (0-1) of the way from a to b: the fists' middle eased along a bowed line, the swing's plane and
    angle turning with it, lean and bob too. bow: metres added at the middle (x, y, z)."""
    Ma, Mb = fists(a), fists(b)
    M = Ma + (Mb - Ma) * s + np.asarray(bow, float) * math.sin(math.pi * s)
    alpha = a['alpha'] + (b['alpha'] - a['alpha']) * s
    phi = a['phi'] + (b['phi'] - a['phi']) * s
    slide = a['slide'] + (b['slide'] - a['slide']) * s
    u, bl = swing_ub(alpha, phi)
    mid = (GRIP_BUTT + slide) / 2
    if poles is None:
        poles = tuple(pa if pa == pb else ('mix', pa, pb, s) for pa, pb in zip(a['poles'], b['poles']))
    return dict(z=a['z'], butt=M - u * mid, u=u, b=bl, slide=slide, poles=poles, alpha=alpha, phi=phi,
                lean=a['lean'] + (b['lean'] - a['lean']) * s, bob=a['bob'] + (b['bob'] - a['bob']) * s)


PATH_S = [i / 16 for i in range(17)]
BOWS = [(0, 0, 0), (-0.1, 0, 0), (-0.2, 0, 0), (0, 0, -0.1), (-0.1, 0, -0.1), (-0.15, 0.05, -0.15), (0.1, 0, -0.1)]


def path_faults(a, b, bow, poles, draw=False, last_bite=True):
    out = []
    for s in PATH_S:
        st = between(a, b, s, bow, poles)
        v, _ = judge_state(st, bite_ok=last_bite and s > 0.9, draw=draw, seen_min=0.0 if 0 < s < 1 else MP.SEEN_SHARE)
        if v != 'ok':
            out.append(f's {s:.2f}: {v}')
    return out


def judge_path(key, _spot, a=None, b=None):
    bow, poles = key
    f = path_faults(a, b, bow, poles)
    return ('ok', 1.0) if not f else (f'{len(f)} of {len(PATH_S)} in-betweens fail; first {f[0][:150]}', 0.0)


def keyed(keys, s, bows=None):
    """s (0-1) along a chain of key states, each leg as long as its swing angle's turn; elbows blended."""
    turns = [abs(b['phi'] - a['phi']) + 1.0 for a, b in zip(keys, keys[1:])]
    tot, acc = sum(turns), 0.0
    for i, (a, b) in enumerate(zip(keys, keys[1:])):
        if s * tot <= acc + turns[i] + 1e-9 or i == len(turns) - 1:
            u = min(1.0, max(0.0, (s * tot - acc) / turns[i]))
            return between(a, b, u, (bows or [(0, 0, 0)] * len(turns))[i])
        acc += turns[i]


def chain_faults(keys, n=24, draw=False, bite_end=True):
    out = []
    for i in range(n + 1):
        s = i / n
        st = keyed(keys, s)
        v, _ = judge_state(st, bite_ok=bite_end and s > 0.95, draw=draw,
                           seen_min=0.0 if 0 < s < 1 else MP.SEEN_SHARE)
        if v != 'ok':
            out.append(f's {s:.2f}: {v}')
    return out


def via_state(M3, z, alpha, phi, poles, slide=0.14, lean=1.0, bob=5.0):
    x, y, fwd = M3
    return top_state((x, y, z - fwd), z, alpha, phi, slide, poles, lean=lean) | dict(bob=bob)


VIA_GRID = dict(x=(-0.4, -0.3, -0.2, -0.1), y=(1.1, 1.25, 1.4), fwd=(0.2, 0.3, 0.4), phi=(30, 45, 60))
# chat 4 (tally of every chain fault): (1) via x -0.5/-0.4 put his R (crossing) fist off the haft at nearly every try,
# so the grid moves towards his middle; (2) the via's swing direction is NOT a free choice: tops lean the swing to
# his left (alpha ~75), bites ~55, and chat 3's vias (alpha 0-30) twisted the swing plane 75 -> 0 -> 55 half way
# down, sweeping the axe across his head. A swing stays in one plane: the via's alpha lies between the top's and
# the bite's (via_alphas).


def via_alphas(top, bite):
    """The via's swing directions: the top's, the bite's and half way (one swing plane, turning only as it falls)."""
    a0, a1 = float(top['alpha']), float(bite['alpha'])
    return sorted({round(a0), round((a0 + a1) / 2), round(a1)})


def judge_via_alone(key, _spot, z=None):
    M3, alpha, phi, poles = key
    return judge_state(via_state(M3, z, alpha, phi, poles), draw=False, seen_min=0.0)


def judge_via(key, _spot, a=None, b=None):
    M3, alpha, phi, poles = key
    v = via_state(M3, a['z'], alpha, phi, poles)
    f = chain_faults([a, v, b])
    return ('ok', 1.0) if not f else (f'{len(f)} fail; first {f[0][:160]}', 0.0)


# ---------------------------------------------------------------------------------------------- 4 the timeline
# Clip seconds (the film's: in1 15.5 = 0.0; chop1 17.3, chop2 18.7, chop3 20.1 = the bites; drop_axe 21.1 = let go)
WALK = (0.0, 1.2)                   # in from the left, x -1.75 to his mark
X_OFF = -1.75
BITES = (1.8, 3.2, 4.6)
FALL = 0.18                         # s: top to bite (a feeble heave; gravity alone from 1.3 m takes 0.5 s, his arms add)
HOLD_TOP = 0.08                     # s: the moment at the top
STUCK = 0.42                        # s: the blade held in the wood after each bite (he pants, eyes up)
PULL = 0.2                          # s: wrenching it out
RELEASE = 5.6                       # let go (the film's drop_axe)
END = 6.4
TIRE = (0.0, 0.12, 0.24)            # each raise this share of the way back down the swing (he tires)


def ease(u):
    return PR.ease(u)


def ease_in(u):                     # the fall: faster and faster
    u = min(1.0, max(0.0, u))
    return u * u


class Plan:
    """The planned states (from plan()): carry, top, via, bite; the chain top -> via -> bite."""
    def __init__(self, carry, top, via, bite):
        self.carry, self.top, self.via, self.bite = carry, top, via, bite
        self.down = [top, via, bite]

    def top_k(self, k):
        return keyed(self.down, TIRE[k]) if TIRE[k] else self.top


S_PULL = 0.8                        # how far back up the swing he wrenches the blade out (0 the top, 1 the bite)
S_THROW = 0.5                       # chat 4: after the last bite he lifts it half way back up the swing, then flings
#                                     it (from 0.8 the R fist slid 4-5 cm off the haft as it turned: 0 throws passed)
LEG_BOWS = [(0, 0, 0), (-0.05, 0.08, 0), (-0.1, 0.1, 0), (-0.1, 0, -0.1), (0, 0.1, -0.1), (-0.15, 0.1, -0.1),
            (0.05, 0.05, -0.15), (-0.2, 0.15, 0), (0.1, 0.1, 0), (0, -0.1, -0.1)]


def leg_faults(a, b, bow, n=16):
    out = []
    for i in range(n + 1):
        v, _ = judge_state(between(a, b, i / n, bow), seen_min=0.0, draw=i in (n // 2,))
        if v != 'ok':
            out.append(f'{i / n:.2f}: {v}')
    return out


def plan_leg(a, b):
    """The first bow (moveplan's tries, cheapest first) whose whole leg from a to b passes; (bow, faults)."""
    best = None
    for bow in LEG_BOWS:
        f = leg_faults(a, b, bow)
        if not f:
            return bow, []
        if best is None or len(f) < len(best[1]):
            best = (bow, f)
    return best


def on_swing(pl, s):
    return keyed(pl.down, s)


def segments(pl):
    """[(t0, t1, fn(u) -> state)]: the whole move, in order. Every raise, fall and pull runs along the planned swing
    (top -> via -> bite, judged as a whole); only the first lift and the throw are their own legs (plan_leg)."""
    out = []
    t = WALK[1]
    for k, bt in enumerate(BITES):
        s_top = TIRE[k]
        t_top = bt - FALL - HOLD_TOP
        if k == 0:                                            # the carry is a point of the swing: up it to the top
            if getattr(pl, 'carry_own', False):           # its own carry: onto the swing low, then up it
                tm = t + (t_top - t) * 0.4
                out.append((t, tm, lambda u: between(pl.carry, on_swing(pl, pl.carry_s), ease(u), pl.carry_bow)))
                out.append((tm, t_top, lambda u, s0=s_top: on_swing(pl, pl.carry_s + (s0 - pl.carry_s) * ease(u))))
            else:
                out.append((t, t_top, lambda u: on_swing(pl, pl.carry_s * (1 - ease(u)))))
        else:
            out.append((t, t_top, lambda u, s0=s_top: on_swing(pl, S_PULL + (s0 - S_PULL) * ease(u))))
        out.append((t_top, bt - FALL, lambda u, s0=s_top: on_swing(pl, s0)))
        out.append((bt - FALL, bt, lambda u, s0=s_top: on_swing(pl, s0 + (1 - s0) * ease_in(u))))
        out.append((bt, bt + STUCK, lambda u: dict(pl.bite, bob=pl.bite['bob'] + 8.0 * (0.5 - 0.5 * math.cos(2 * math.pi * u)))))
        t = bt + STUCK
        if k < len(BITES) - 1:
            out.append((t, t + PULL, lambda u: on_swing(pl, 1 - (1 - S_PULL) * ease(u))))
            t += PULL
    mid = t + (RELEASE - t) * 0.45
    out.append((t, mid, lambda u: on_swing(pl, 1 - (1 - S_THROW) * ease(u))))
    out.append((mid, RELEASE, lambda u: between(on_swing(pl, S_THROW), pl.throw, ease(u), pl.throw_bow)))
    return out


def state_at(pl, t):
    """(state, extras) at clip time t. extras: cut (bites done), shake (px), fly (the axe in flight)."""
    ex = dict(cut=sum(t >= b for b in BITES), shake=0.0, fly=None)
    for b in BITES:
        if 0 <= t - b < 0.15:
            ex['shake'] = 3.0 * math.exp(-(t - b) / 0.05) * math.cos((t - b) * 60)
    if t < WALK[1] and not pl.walk:                         # on his mark, the axe held ready, a breath
        return dict(pl.carry, bob=pl.carry['bob'] + 6.0 * (0.5 - 0.5 * math.cos(2 * math.pi * t / 1.2))), ex
    if t < WALK[1]:
        u = (t - WALK[0]) / (WALK[1] - WALK[0])
        x = X_OFF + (X_MARK - X_OFF) * ease(u)
        st = dict(pl.carry, x=x, walk=u < 0.97)
        st['butt'] = np.asarray(pl.carry['butt'], float) + (x - X_MARK, 0.0, 0.0)
        return st, ex
    for t0, t1, fn in segments(pl):
        if t0 <= t < t1:
            return fn((t - t0) / (t1 - t0)), ex
    ex['fly'] = flight(pl, t - RELEASE)
    return dict(V_REST), ex


V_REST = dict(z=SPOTS[1], butt=None)
G = 9.8
SPIN = -9.0                         # rad/s about the swing's axis as it leaves his hands
THROW_V = np.array((-2.6, 1.2, 0.2))  # m/s: out to his left (screen left) and up


def flight(pl, dt):
    """The axe after he lets go: its middle on a falling arc (gravity), turning steadily; (butt, u, b)."""
    st = pl.throw
    u0, b0 = np.asarray(st['u'], float), np.asarray(st['b'], float)
    c0 = np.asarray(st['butt'], float) + u0 * 0.5
    c = c0 + THROW_V * dt + np.array((0.0, -0.5 * G * dt * dt, 0.0))
    n = PR.unit(np.cross(u0, b0))
    a = SPIN * dt

    def rot(v):
        return v * math.cos(a) + np.cross(n, v) * math.sin(a) + n * float(n.dot(v)) * (1 - math.cos(a))
    u, b = rot(u0), rot(b0)
    return c - u * 0.5, u, b


# ---------------------------------------------------------------------------------------------- the carry (walking in)
CARRY_GRID = dict(x=(-0.2, -0.1, 0.0), y=(1.0, 1.1, 1.2, 1.3), fwd=(0.25, 0.35, 0.45), phi=(100, 115, 130, 150), alpha=(60, 75, 90))
#   chat 5: the head DOWN (phi past 90: pointing at the floor in front), hands low: an axe carried, not raised (Sam's
#   neck note); chat 3's grid (phi -60..-30) held it cocked over his shoulder and was never hooked in
CARRY_SLIDE = 0.14                  # m: hands together on the haft, as in the swing (apart, the haft rubbed his forearm in the lift)
STRIDE_T = (0.1, 0.3, 0.5, 0.7, 0.9)   # s: walking phases tried (moves.gait's stride)


def judge_carry(key, _spot):
    (x, y, fwd), phi, alpha, poles = key
    z = SPOTS[1]
    st = top_state((x, y, z - fwd), z, alpha, phi, CARRY_SLIDE, poles, lean=0.0)
    worst = None
    for t in STRIDE_T:
        v, sh = judge_state(dict(st, walk=True, t=t), draw=t == STRIDE_T[0])
        if v != 'ok':
            return (f'stride {t}: {v}', 0.0)
        worst = sh if worst is None else min(worst, sh)
    return ('ok', worst)


CARRY_KEYS = [((x, y, f), p, a, po) for x in CARRY_GRID['x'] for y in CARRY_GRID['y'] for f in CARRY_GRID['fwd']
              for p in CARRY_GRID['phi'] for a in CARRY_GRID['alpha'] for po in (('out', 'out'), ('down', 'down'),
                                                                                  ('lvl', 'lvl'), ('front', 'front'))]


# ---------------------------------------------------------------------------------------------- the throw (let go)
THROW_GRID = dict(x=(-0.45, -0.35, -0.25), y=(1.0, 1.1, 1.2), fwd=(0.25, 0.35, 0.45), phi=(80, 95, 110), alpha=(-90, -70, -50))
THROW_KEYS = [((x, y, f), p, a, po) for x in THROW_GRID['x'] for y in THROW_GRID['y'] for f in THROW_GRID['fwd']
              for p in THROW_GRID['phi'] for a in THROW_GRID['alpha'] for po in (('out', 'out'), ('front', 'front'),
                                                                                  ('lvl', 'lvl'))]


def judge_throw(key, _spot):
    (x, y, fwd), phi, alpha, poles = key
    z = SPOTS[1]
    return judge_state(top_state((x, y, z - fwd), z, alpha, phi, 0.14, poles, lean=-2.0))


# ---------------------------------------------------------------------------------------------- the plan, saved
PLAN_FILE = os.path.join(HERE, 'axe-plan.json')
AFTER = 0.45                        # s: his arms swinging down after he lets go
LET_GO = 0.04                       # s: the flying axe is still leaving his fists this long (half a drawing); after
#                                     that it is judged against every part of him and the desk


def _js(st):
    return {k: (v.tolist() if isinstance(v, np.ndarray) else v) for k, v in st.items()}


def _st(d):
    out = dict(d)
    for k in ('butt', 'u', 'b'):
        if out.get(k) is not None:
            out[k] = np.asarray(out[k], float)
    out['poles'] = tuple(tuple(p) if isinstance(p, list) else p for p in out['poles'])
    return out


@functools.lru_cache(1)
def load_plan():
    import json
    d = json.load(open(PLAN_FILE))
    pl = Plan(*(_st(d[k]) for k in ('carry', 'top', 'via', 'bite')))
    pl.throw = _st(d['throw'])
    pl.throw_bow, pl.carry_s = tuple(d['throw_bow']), d['carry_s']
    pl.carry = keyed(pl.down, pl.carry_s)               # carried in from the left held as at this point of the swing
    pl.carry_own = d.get('carry_own', False)
    if pl.carry_own:                                    # chat 5: its own carry (head down), lifted to the top by a leg
        pl.carry, pl.carry_bow = _st(d['carry']), tuple(d['carry_bow'])
    pl.walk = d.get('walk', True)
    j, _, _, _, _ = pose(pl.throw)
    pl.release_tgt = {sd: tuple(j['_tgt'][sd]) for sd in 'LR'}
    return pl


def state_full(t, pl=None):
    pl = pl or load_plan()
    st, ex = state_at(pl, t)
    if ex['fly'] is not None:
        st = dict(z=pl.bite['z'], butt=None, lean=0.0, bob=0.0,
                  after=(pl.release_tgt, ease(min(1.0, (t - RELEASE) / AFTER))))
    return st, ex


def bite_now(t):
    return any(-0.02 <= t - b <= STUCK + 0.02 for b in BITES)


def gash_line(pl):
    parts, _, _ = axe_geom(pl.bite['butt'], pl.bite['u'], pl.bite['b'])
    e0, e1 = parts['edge'][0], parts['edge'][2]
    lo = lambda p: np.array((p[0], TOP + 0.001, p[2]))
    return lo(e0), lo(e1)


def frame(t):
    """One finished frame at clip time t (RGB 1080 x 1920)."""
    pl = load_plan()
    st, ex = state_full(t, pl)
    img = PR.room()
    d = ImageDraw.Draw(img)
    draw_bill(d, min(ex['cut'], 3))
    if ex['cut']:
        a, b = gash_line(pl)
        for k in range(ex['cut']):
            off = np.array((0.004 * k, 0.0, -0.006 * k))
            PR.draw_gash(d, a + off, b + off, 1.0)
    if st.get('butt') is not None:
        st = dict(st, cut=bite_now(t))
    draw_him(img, st, t)
    if ex['fly'] is not None:
        butt, u, b = ex['fly']
        parts, _, _ = axe_geom(butt, u, b)
        lay = Image.new('RGBA', img.size, (0, 0, 0, 0))
        PR.draw_axe(lay, parts, False)
        a = np.asarray(lay).copy()
        a[..., 3] = np.where(PR._ROOM['desk'], 0, a[..., 3])        # it falls behind the desk's end
        img.alpha_composite(Image.fromarray(a))
    img = PR._shake(img, ex['shake'])
    return img.convert('RGB')


def picture(t):
    """For the shared checks (clipstamp, seeing): the frame at t."""
    return frame(t)


# ---------------------------------------------------------------------------------------------- 6 the check
def faults_at(t):
    """Every test of the judge at clip time t, plus the flying axe against him and the desk."""
    pl = load_plan()
    st, ex = state_full(t, pl)
    out = []
    why = drawing_refused(dict(st, t=t))            # chat 5: checked on and off screen: the film's drawing stops on it
    if why:
        out.append(why)
    if st.get('butt') is not None and not in_frame(dict(st, t=t)):
        return out                                  # chat 4: off screen (walking in from the left): R18, as the plan
    if st.get('butt') is not None:
        v, _ = judge_state(dict(st, t=t), bite_ok=bite_now(t), seen_min=0.0)
        if v != 'ok':
            out.append(v)
    else:
        v, _ = judge_state(dict(st, t=t), seen_min=0.0)
        if v != 'ok':
            out.append(v)
        if ex['fly'] is not None and t - RELEASE >= LET_GO:
            j, _, _, _, _ = pose(dict(st, t=t))
            _, sol, _ = axe_geom(*ex['fly'])
            for a in sol:
                for s in body_solids(j, X_MARK, st['z']) + desk_solids():
                    o = C.overlap(a, s)
                    if o > TOUCH:
                        out.append(f'THROUGH the flying axe {a.part} into {s.owner} {s.part} by {o * 100:.0f} cm')
    return out


def scan():
    return MP.scan(faults_at, 0.0, END)


# ---------------------------------------------------------------------------------------------- the whole order of work
def in_frame(st, margin=10):
    """Is any of him or the axe inside the picture (R18: a fault the viewer cannot see is not listed)?"""
    j, parts, sol, _, _ = pose(st)
    pts = [p for s in body_solids(j, st.get('x', X_MARK), st['z']) for p in (s.a, s.b)] + \
        ([p for s in sol for p in (s.a, s.b)] if sol else [])
    return any(-margin < _scr(p)[0][0] < 1080 + margin for p in pts)


def plan(log=print):
    """Moves by numbers, start to end: bites, tops, the swing between, the carry, the throw; the scan; the record."""
    import json
    z = SPOTS[1]
    if REUSE and os.path.exists(SWING_FILE):                 # chat 4: the passing swing kept; only what follows
        d = json.load(open(SWING_FILE))                       # it is planned again (python3 axe.py plan reuse)
        top, via, bite = (_st(d[k]) for k in ('top', 'via', 'bite'))
        log('the passing swing reused (axe-swing.json)')
        vb = vt = {}
    else:
        top = None
    if top is None:
        top, via, bite, vb, vt = _plan_swing(z, log)
        if top is None:
            return None
        json.dump({k: _js(v) for k, v in dict(top=top, via=via, bite=bite).items()}, open(SWING_FILE, 'w'), indent=1)
    return _plan_rest(z, top, via, bite, vb, vt, log)


SWING_FILE = os.path.join(HERE, 'axe-swing.json')
REUSE = 'reuse' in sys.argv


def _plan_swing(z, log):
    vb = MP.sweep(HAND_TARGETS, (z,), judge_hands, procs=4)
    bites = []
    for (g, _), (v, _) in vb.items():
        if v == 'ok':
            for sh, alpha, slide, poles, land in best_for(g, z):
                if abs(land[0] - BILL[0]) < 0.08 and abs(land[1] - BILL[1]) < 0.1:   # chat 5: ON the bill only
                    st = bite_from_hands((g[0], g[1], z - g[2]), z, alpha, slide, poles)
                    bites.append((math.dist(land, BILL) - 0.3 * sh, st))
    bites.sort(key=lambda r: r[0])
    vt = MP.sweep(TOP_TARGETS, (z,), judge_top, procs=4)
    tops = []
    for (g, _), (v, _) in vt.items():
        if v == 'ok':
            hi, sh, alpha, phi, slide, poles = best_tops(g, z)[0]
            tops.append((hi, top_state((g[0], g[1], z - g[2]), z, alpha, phi, slide, poles)))
    tops.sort(key=lambda r: float((np.asarray(r[1]['butt']) + 0.86 * np.asarray(r[1]['u']))[0]))   # clear of his
    #                                                    hair first: the axe head furthest to his left side
    log(f'bites passing {len(bites)}; tops passing {len(tops)}')
    G = VIA_GRID
    chosen, tries = None, {}
    for _, top in tops[:6]:
        for _, bite in bites[:3]:
            keys = [((x, y, f), a, p, pp) for x in G['x'] for y in G['y'] for f in G['fwd'] for a in via_alphas(top, bite)
                    for p in G['phi'] for pp in {top['poles'], bite['poles']}]
            alone = MP.sweep(keys, (z,), functools.partial(judge_via_alone, z=z), procs=4)   # chat 4: the via
            keys = [k for (k, _), (r, _) in alone.items() if r == 'ok']        # itself first (one judge, not 25)
            v = MP.sweep(keys, (z,), functools.partial(judge_via, a=top, b=bite), procs=4) if keys else {}
            tries.update({(str(k), id(top), id(bite)): r for (k, _), r in v.items()})
            ok = [k for (k, _), (r, _) in v.items() if r == 'ok']
            if ok:
                M3, a, p, pp = sorted(ok, key=lambda k: (abs(k[2] - 60), k[1]))[0]
                chosen = (top, via_state(M3, z, a, p, pp), bite)
                break
        if chosen:
            break
    if not chosen:
        log('no swing passes: nothing planned')
        return None, None, None, vb, vt
    return chosen + (vb, vt)


def _plan_rest(z, top, via, bite, vb, vt, log):
    import json
    pl = Plan(top, top, via, bite)
    carry_s = None

    def walk_bad(st):
        bad = 0
        for t in np.arange(WALK[0], WALK[1], 1.0 / 24):
            u = (t - WALK[0]) / (WALK[1] - WALK[0])
            x = X_OFF + (X_MARK - X_OFF) * ease(u)
            w = dict(st, x=x, walk=u < 0.97, t=t, butt=np.asarray(st['butt'], float) + (x - X_MARK, 0.0, 0.0))
            if (carry_high(w) or judge_state(w, seen_min=0.0, draw=False)[0] != 'ok') and in_frame(w):
                bad += 1
            elif drawing_refused(w):
                bad += 1
        return bad
    for s in (0.85, 0.75, 0.95, 0.65, 0.45, 0.35, 0.32, 0.3, 0.4, 0.25, 0.2):   # chat 5: held low first   # 0.32: chat 4, the only clean walk                     # held so while he walks in, at every step
        st = keyed(pl.down, s)
        bad = 0
        for t in np.arange(WALK[0], WALK[1], 1.0 / 24):
            u = (t - WALK[0]) / (WALK[1] - WALK[0])
            x = X_OFF + (X_MARK - X_OFF) * ease(u)
            w = dict(st, x=x, walk=u < 0.97, t=t, butt=np.asarray(st['butt'], float) + (x - X_MARK, 0.0, 0.0))
            if carry_high(w) and in_frame(w):
                bad += 1
            elif judge_state(w, seen_min=0.0, draw=False)[0] != 'ok' and in_frame(w):
                bad += 1
            elif drawing_refused(w):       # chat 5: the kit refuses a bad arm even off screen (the film stops)
                bad += 1
        log(f'carry at {s}: {bad} walking moments fail where the viewer can see him')
        if not bad:
            carry_s = s
            break
    start = keyed(pl.down, S_THROW)
    vth = MP.sweep(THROW_KEYS, (z,), judge_throw, procs=4)
    throw = None
    for sh, key in sorted([(sh, k) for (k, _), (v, sh) in vth.items() if v == 'ok'], reverse=True):
        (x, y, ff), p, a, po = key
        th = top_state((x, y, z - ff), z, a, p, 0.14, po, lean=-2.0)
        bw, f = plan_leg(start, th)
        if not f:
            throw = (th, bw)
            break
    own = None
    if carry_s is None:                 # chat 5: a carry of its own (head down, hands low), then a judged lift to the top
        vc = MP.sweep(CARRY_KEYS, (z,), judge_carry, procs=4)
        for sh, key in sorted([(sh, k) for (k, _), (v, sh) in vc.items() if v == 'ok'], reverse=True):
            (x, y, ff), p, a, po = key
            cst = top_state((x, y, z - ff), z, a, p, CARRY_SLIDE, po, lean=0.0)
            if walk_bad(cst):
                continue
            for js in (0.9, 0.8, 0.7, 0.6, 0.5):   # chat 5: down to the low point of the judged swing (straight to
                bw = next((b for b in LEG_BOWS if not leg_faults(cst, on_swing(pl, js), b, n=60)), None)   # the top
                if bw is not None:          # his R fist slid 2-4 cm off the haft), then up the swing itself
                    break                   # (n=60: at 16 samples a 2 cm forearm fault slipped between them)
            if bw is not None:
                own, carry_s = (cst, bw), js
                log(f'own carry {key}, to the swing at {js}, bow {bw}')
                break
    walk = carry_s is not None
    if not walk:                                                  # said plainly: no walking carry passes yet
        log('NO walking carry passes where he can be seen: the clip starts on his mark, the axe held ready')
        carry_s = 0.45
    log(f'carry {carry_s}; throw {"found" if throw else "none"}')
    if throw is None:
        return None
    json.dump({k: _js(v) for k, v in dict(carry=own[0] if own else top, top=top, via=via, bite=bite,
                                          throw=throw[0]).items()}
              | dict(carry_s=carry_s, throw_bow=list(throw[1]), walk=walk, carry_own=bool(own),
                     carry_bow=list(own[1]) if own else None), open(PLAN_FILE, 'w'), indent=1)
    load_plan.cache_clear()
    pl = load_plan()
    faults = scan()
    log(f'scan: {len(faults)} fault times')
    for t, f in faults.items():
        log(f'  {t:.3f} s  ' + '; '.join(f)[:200])
    allv = {('bite', str(k)): r for (k, _), r in vb.items()} | {('top', str(k)): r for (k, _), r in vt.items()}
    allv |= {('throw', str(k)): r for (k, _), r in vth.items()}
    lx, lz = landed(bite)
    MP.record('vetoed', 'axe chops (practice, chat 2)', allv,
              [('carry', WALK[0])] + [(f'chop {i + 1} bite at ({lx:.2f}, {lz:.2f})', b) for i, b in enumerate(BITES)]
              + [('throw', RELEASE)],
              note=f'notes/learn/vetoed-props/axe.py; swing over his left shoulder, via low on the left; he stands at '
                   f'z {z} (the film mark 3.45 is inside the desk); scan faults: {len(faults)}')
    return pl, faults


# ---------------------------------------------------------------------------------------------- the clip
def _render_one(args):
    i, t, d = args
    frame(t).save(os.path.join(d, f'{i:04d}.png'))
    return i


def clip(out, procs=4):
    """Every drawing (12 a second) to PNGs beside `out`, then the mp4 (each drawing held two 24ths, as the film)."""
    import subprocess
    import multiprocessing as mp
    d = out + '.frames'
    os.makedirs(d, exist_ok=True)
    jobs = [(i, round(i / FPS, 4), d) for i in range(int(END * FPS) + 1)]
    with mp.get_context('fork').Pool(procs) as pool:
        list(pool.imap_unordered(_render_one, jobs))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(FPS), '-i', os.path.join(d, '%04d.png'),
                    '-vf', 'fps=24', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', out], check=True)
    return out


if __name__ == '__main__':
    if sys.argv[1:2] == ['plan']:
        plan()
    elif sys.argv[1:2] == ['still']:
        frame(float(sys.argv[2])).save(sys.argv[3])
    elif sys.argv[1:2] == ['clip']:
        clip(sys.argv[2])
    else:
        print(__doc__)
