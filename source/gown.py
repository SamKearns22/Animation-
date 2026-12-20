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
    """The Speaker's "Order": the arm out in front and a little to the side, the hand open, palm down (17 Dec
    12:26:29), placed by the kit's own arm solver (views.arm_to keeps every bone its length)."""
    import people_parts as PPt
    j = {k: (dict(v) if isinstance(v, dict) else set(v) if isinstance(v, set) else list(v) if isinstance(v, list)
             else v) for k, v in j.items()}
    sx = 1 if side == 'R' else -1
    sw = sp.get('shoulders', 150)
    PPt.V.arm_to(j, side, (sx * (sw + 60), 300.0, 250.0), 'down', 'palm')
    return j


def seated(sp, kind='armchair'):
    """(pose, cloth frame maker) for the person sitting upright in a chair with arms (the Speaker's green chair is a
    deep armchair): the sitting kit's own pose, and the chair as solids the gown must stay out of (seat, back, arms),
    in the body's frame (the cloth sits ON the seat and hangs over the arms, never through them)."""
    import sitting as ST
    seat = ST.Seat(kind)
    j = ST.realize(sp, seat, ST.spec_upright(sp, seat))
    ys = seat.surface()
    depth = (seat.front - seat.rear) / 2
    zc = (seat.front + seat.rear) / 2
    boxes = [((0.0, ys + 60.0, zc), (seat.width + 40.0, 60.0, depth)),                       # the seat
             ((0.0, ys - seat.back_top / 2, -140.0), (seat.width + 40.0, seat.back_top / 2, 38.0))]   # the back,
    #                                     its face 102 behind the hips: behind the torso's solid (its back at about -90)
    if seat.arms:
        for sx in (-1, 1):
            boxes.append(((sx * (seat.width + 40.0), ys - seat.arms / 2, zc), (18.0, seat.arms / 2, depth)))

    def frame(yaw):
        return CL.Frame.facing(0.0, (ST.FLOOR - j['bob']) * CL.K, 0.0, yaw, boxes)
    return j, frame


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
