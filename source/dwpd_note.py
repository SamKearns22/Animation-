"""DWP'd: the note (brief row 13; Sam's pick 1, 3 Dec: the screen HALF STANDS and leans over the desk holding the
note out in both hands; she stretches one arm out without looking and takes it by a corner, then drops it in the bin).

A sheet of A4, handwritten (Sam's answer 4, 30 Nov: lines too small to read). Where it is, by time:
  desk ..... on the desk's public side in his far hand's reach, from the first shot (his arms cannot reach the
             middle of his own lap, so it cannot lie there); drawn with the desk, under him
  pick-up .. his far hand comes to its near corner (PICK: solved so the drawn hand covers it) and lifts it as he
             rises; it turns about that corner from lying flat to held (drawn after his lid, before his arms)
  held ..... in both hands at its near corners, out across the desk towards her, its far end drooping a little, the
             far hand higher so its face shows to the lens
  from TAKE: her pinch, the carry and the drop: chat 9 (notes/dwpd.md "Where things stand"); not drawn yet

lap_quad is kept for a shot that needs it; nothing draws it now.
"""
import math

import numpy as np

import dwpd_plan as PL

W_M, L_M = 0.21, 0.297          # A4, metres (across his hands, then out towards her)
DROOP = 14.0                    # degrees the held sheet's far end hangs below level (paper held by one edge)
PAPER = (250, 250, 244)
WRITING = (70, 84, 120)         # blue biro
LAP_AT = (0.0, -2.0, 150.0)     # on the lap: centre across, height above the thigh top, forward of the hips (units)


def unit(v):
    v = np.asarray(v, float)
    return v / (np.linalg.norm(v) or 1.0)


# ---------------------------------------------------------------------------------------------- the screen's frame
def her_dir(rig_scale_m):
    """Her direction in the screen's character frame (x across, z forward), level."""
    a = math.radians(PL.SCREEN_FACING)
    f = np.array([math.sin(a), math.cos(a)])
    left = np.array([-f[1], f[0]])
    v = np.array(PL.COACH_AT) - np.array(PL.SCREEN_AT)
    return unit((v @ left, 0.0, v @ f))


def lap_quad(rig, m_per_unit):
    """The note lying on his lap (character frame): its long side forward along the thighs."""
    import dwp_screen as W
    import views as V
    j = W.seated_joints(rig.rise if rig.seated else 0.0)
    hy = np.mean([j['hip' + s][1] for s in 'LR'])
    ky = np.mean([V.knee_of(j, s)[1] for s in 'LR'])
    w, ln = W_M / m_per_unit / 2, L_M / m_per_unit
    y = 0.5 * (hy + ky) - THIGH_HALF + LAP_AT[1]
    z0 = LAP_AT[2] - ln / 2 + j['_off'][1]
    return [(-w, y, z0), (w, y, z0), (w, y, z0 + ln), (-w, y, z0 + ln)]


THIGH_HALF = 52.0               # the bare kit thigh's half-height at mid-thigh (units; Huw's legs, measured on the sheet)


def held_quad(rig, m_per_unit, near=None):
    """The note in his two hands (character frame): its near corners at the hands, out towards her and drooping.
    `near`: the two wrists (L, R) if already known."""
    if near is None:
        near = [np.array(rig._arm3(s)[2], float) for s in (-1, 1)]
    mid = (near[0] + near[1]) / 2
    d = her_dir(m_per_unit)
    d = unit(d * math.cos(math.radians(DROOP)) + np.array([0.0, 1.0, 0.0]) * math.sin(math.radians(DROOP)))
    across = unit(near[1] - near[0])                     # the near edge runs hand to hand (tipped as they are)
    d = unit(d - across * (d @ across))
    w, ln = W_M / m_per_unit / 2, L_M / m_per_unit
    grip = mid + d * (18.0 * 0.00152 / m_per_unit)       # the near edge in the fingers, a little past the wrists
    nl, nr = grip - across * w, grip + across * w
    return [tuple(nl), tuple(nr), tuple(nr + d * ln), tuple(nl + d * ln)]


def blend_quads(a, b, u):
    return [tuple(np.asarray(p) + (np.asarray(q) - np.asarray(p)) * u) for p, q in zip(a, b)]


# ---------------------------------------------------------------------------------------------- drawing
def draw_px(img, quad, lw=2.0, seed=3):
    """The sheet as a picture quad (near-left, near-right, far-right, far-left): paper, ink edge, and a few lines of
    small handwriting across it (never readable)."""
    from PIL import ImageDraw
    q = [tuple(map(float, p)) for p in quad]
    d = ImageDraw.Draw(img)
    d.polygon(q, fill=PAPER)
    size = math.dist(q[0], q[2])
    rng = np.random.default_rng(seed)
    if size > 18:
        P = lambda u, v: tuple(np.asarray(q[0]) * (1 - u) * (1 - v) + np.asarray(q[1]) * u * (1 - v)   # noqa: E731
                               + np.asarray(q[2]) * u * v + np.asarray(q[3]) * (1 - u) * v)
        rows = 7
        for i in range(rows):
            v = 0.2 + 0.68 * i / (rows - 1)
            end = 0.82 if i < rows - 1 else 0.45
            us = np.linspace(0.16, end, 14)
            pts = [P(u, v + 0.012 * math.sin(9 * u + i) + rng.normal(0, 0.004)) for u in us]
            d.line(pts, fill=WRITING, width=max(1, int(round(lw * 0.5))))
    d.line(q + [q[0]], fill=(20, 16, 16), width=max(1, int(round(lw))), joint='curve')


def rig_px(rig, cam, quad):
    """A character-frame quad to picture points by the screen's own projection."""
    import dwp_screen as W
    return [cam.P(*W._view(p, rig.yaw)[0]) for p in quad]


# ---------------------------------------------------------------------------------------------- where it is
DESK_AT = (-0.45, 0.85)          # on the desk's public side, in his far hand's reach (shoulder 0.61 m off, arm 0.78)
FINGER = 12.0                    # the house hand's centre this far past the wrist (units)


def desk_quad_world():
    """The note lying on the desk, its long side across the desk (towards her side), near edge towards him."""
    a = math.radians(PL.DESK_FACING)
    along = np.array([math.cos(a), -math.sin(a)])
    across = np.array([math.sin(a), math.cos(a)])
    c = np.array(DESK_AT)
    y = PL.DESK['size'][2] + 0.003
    pts = []
    for sa, sc in ((-1, -1), (1, -1), (1, 1), (-1, 1)):      # near-left, near-right, far-right, far-left (from him)
        p = c + along * sa * W_M / 2 + across * sc * L_M / 2
        pts.append((p[0], y, p[1]))
    return pts


def _world_to_char(rig, rc, cam, pw, m_per_unit):
    """A world point to the screen's character frame, placed so the screen's own (flat) projection draws it where the
    set's camera does: the depth from the true 3D, the picture position from the set."""
    import dwp_screen as W
    a = math.radians(PL.SCREEN_FACING)
    f = np.array([math.sin(a), math.cos(a)])
    left = np.array([-f[1], f[0]])
    d = np.array([pw[0], pw[2]]) - np.array(PL.SCREEN_AT)
    x, z = d @ left / m_per_unit, d @ f / m_per_unit
    y = W.LAP + W.SEAT_H - pw[1] / m_per_unit
    ya = math.radians(rig.yaw)
    dep = z * math.cos(ya) - x * math.sin(ya)
    px, py = cam.project(tuple(pw))[0]
    X, Y = (px - rc.ox) / rc.k, (py - rc.oy) / rc.k + W.PIVOT[0]
    x = X * math.cos(ya) - dep * math.sin(ya)
    z = X * math.sin(ya) + dep * math.cos(ya)
    return (x, Y - W._elev() * dep, z)


def _uses(p, name):
    return p == name or (isinstance(p, tuple) and name in p[:2])


def set_pick(rig, rc, cam, t):
    """The far hand's reach to the note on the desk (dwp_screen.PICK), solved so the drawn hand covers the note's
    near corner on the picture."""
    import dwp_screen as W
    W.PICK.clear()
    if not _uses(rig.pose_r, 'pick'):
        return
    mpu = _m_per_unit(rc, cam)
    corner = desk_quad_world()[1]
    Q = _world_to_char(rig, rc, cam, corner, mpu)
    q = np.array(rig._rl_inv(Q))
    sh = np.array((W.SH_X, 250.0, 0.0))
    target = q - (q - sh) / (np.linalg.norm(q - sh) or 1) * FINGER
    W.PICK[1] = W.ik(sh, target, sh + np.array([100.0, 100.0, -30.0]))   # the elbow out and down


def _m_per_unit(rc, cam):
    import dwpd as F
    return F.U * (F.SCREEN_SCALE if getattr(cam, 'name', 'two') in F.SCALE_IN else 1.0)


def state(t, rig, rc, cam):
    """('desk' | 'hook' | None, the note's picture quad) at t."""
    import dwpd as F
    mpu = _m_per_unit(rc, cam)
    desk_px = [cam.project(p)[0] for p in desk_quad_world()]
    if t < F.PICK_T:
        return 'desk', desk_px
    if t >= F.TAKE:
        return None, None                              # her take and carry: chat 9 (notes "Where things stand")
    held_at = F.word_at('10', 'note') - 0.05
    held = rig_px(rig, rc, held_quad(rig, mpu))
    if t >= held_at:
        return 'hook', held
    # lifted by the far hand at its near-right corner: the shape turns from lying on the desk to held, about it
    u = F._ease((t - F.PICK_T) / (held_at - F.PICK_T))
    import dwp_screen as W
    sh, el, wr = rig.arm_2d(1)
    d = np.array(wr) - np.array(el)
    hand = rc.P(*(np.array(wr) + d / (np.linalg.norm(d) or 1) * FINGER))
    final = W.Rig(rig.yaw, rig.lean, 'note', pose_r='note', seated=True, rise=rig.rise, twist=rig.twist)
    end = rig_px(final, rc, held_quad(final, mpu))
    a0, a1 = np.array(desk_px[1]), np.array(end[1])
    quad = []
    for p0, p1 in zip(desk_px, end):
        o = (np.array(p0) - a0) * (1 - u) + (np.array(p1) - a1) * u
        quad.append(tuple(np.array(hand) + o))
    return 'hook', quad
