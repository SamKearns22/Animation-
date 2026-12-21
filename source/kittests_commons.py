#!/usr/bin/env python3
"""Kit tests from the House of Commons build (build chat 12, 20 Dec).

  tipped_house_hair_kept() ..... Burnham's swept hair on the tipped (solid) head lands where the upright head puts it
                                  (the quiff above the skull and past the face's edge folded over his brow once every
                                  house head was drawn tipped: one kit route, 20 Dec)
  hands_onto_side_on() .......... contact by screen from the side: the PM's palms land on the despatch box drawn in
                                  front of him (hands_onto moved only the body's x, so side on they stayed at his chest)

  turned_glasses_flat_frame ..... turned, the glasses are a flat frame that foreshortens, not laid round the cheek
                                  (Sam's note 20, build chat 15)
  side_jaw_has_a_corner ......... side on, the jaw has a corner below the ear and the neck reaches the nape (note 20)
  nodding_hair_stays_on_head .... a nodding head's hair tips with it, no strip of scalp (note 20)
  crowd_mix_sits_on_the_bench ... the crowd's poses (Sam's Y, build chat 15) pass the sitting kit's checks on the
                                  bench; about a third read; the PM at the room's size

Run from kittests.py like every topic: python3 source/kittests.py --names tipped_house_hair_kept,hands_onto_side_on
"""
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from kittests import test  # noqa: F401,E402


@test
def tipped_house_hair_kept():
    """Burnham's swept cap through the tipped head (pitch 0) against the upright head, at 0, 45 and 90 degrees: every
    point within 2 px (it was up to 171 px off before the fix in turnhead.TurnFace._at3)."""
    import commons_box as K
    import turnhead as TH
    import facehouse as FC
    sp = K._pm()
    kh = sp['kit_house']
    L, prof, w = TH.PEOPLE[FC._turn_person(sp)].build(sp)
    cap = TH.dense(FC.curve(FC._swept_shapes(L, kh, sp['hair_c'])['cap'], 2))
    worst = {}
    for yaw in (0, 45, 90):
        a = np.array(TH.TurnFace(0, -150, yaw, L, prof, w).pts(cap))
        b = np.array(TH.TurnFace(0, -150, yaw, L, prof, w, pitch=0.0).pts(cap))
        worst[yaw] = float(np.hypot(*(a - b).T).max())
    ok = all(v <= 2.0 for v in worst.values())
    return ok, 'worst px by view: ' + ', '.join(f'{k}: {v:.1f}' for k, v in worst.items())


@test
def hands_onto_side_on():
    """The PM side on at the despatch box (commons_box, reading at 0.5 s): both palms land within 2 px of the drawn
    box top."""
    import commons_box as K
    _, _, (x, y, s, yaw), miss = K.moves(0.5)
    ok = all(m is not None and m <= 2.0 for m in miss.values())
    return ok, f'view {yaw:.0f} deg, misses {miss}'


@test
def front_house_head_kept():
    """Sam, 20 Dec (the PM is filmed front on): a house head with flat hair pieces (Burnham's swept cut) is drawn front
    on with its passed flat drawing, nodding by the flat bend, never the solid tipped head (whose narrow top gathered
    the hair to a spike); a three-quarter view still tips."""
    import commons_box as K
    import views as V
    sp = K._pm()
    front, three = V._tips({}, sp, sp, 'front'), V._tips({}, sp, sp, 'three')
    return (not front and three), f'front tipped {front}, three-quarter tipped {three}'


@test
def glasses_not_goggles():
    """Sam, 20 Dec (PM box test v2: "His glasses are stretching around his face like goggles"): the lenses' outer rims
    stop inside the face (GLASS_EDGE of its half width), clear of the eyes' outer corners, for every filed head with
    glasses."""
    import facehouse as FC
    import commons_cast as CC
    bad, n = [], 0
    for who, sp in CC.cast('A', who=CC.ORDER).items():
        kh = sp.get('kit_house') or {}
        g = kh.get('glasses')
        if not g:
            continue
        L = FC.face_layout(kh)
        ew = L['ew']
        edge = max(L['ecx'] + ew * 0.5 + 0.05, L['fw'] * 0.5 * FC.GLASS_EDGE)
        outer = min(L['ecx'] + g['cx'] * ew + g['w'] * ew / 2, edge)
        n += 1
        if outer > L['fw'] * 0.5 * 0.95 or outer < L['ecx'] + ew * 0.5:
            bad.append(f"{who}: rim {outer:.3f}, face {L['fw'] * 0.5:.3f}, eye corner {L['ecx'] + ew * 0.5:.3f}")
    return not bad and n > 0, f'{n} heads with glasses; ' + ('; '.join(bad) or 'every rim inside the face, outside the eye')


@test
def turned_glasses_flat_frame():
    """Sam's note 20 (20 Dec, "bad glasses", photos references/commons/pm-at-box-sam/1, 3, 4): turned, the frame is a
    flat plane in front of the eyes (facehouse_c._Plane, turnhead.TurnFace.plane), so the near lens foreshortens as the
    head turns; laid on the skin it wrapped round the cheek to the ear (goggles). The PM's near lens, against its
    front-on width: at most 0.70 at 75 degrees and 0.45 side on (on the skin: 0.87 and 0.63)."""
    import commons_box as K
    import turnhead as TH
    import facehouse as FC
    sp = K._pm()
    L, prof, w = TH.PEOPLE[FC._turn_person(sp)].build(sp)
    half, ew, ey = L['ecx'], L['ew'], L['eye_y']

    def near(yaw):
        f = TH.TurnFace(0, -150, yaw, L, prof, w)
        g = FC._Plane(f, max(f.front_z(s * half, ey) for s in (-1, 1)) + FC.LENS_OUT)
        return max(abs(g(s * (half + 0.6 * ew), ey)[0] - g(s * (half - 0.6 * ew), ey)[0]) for s in (-1, 1))
    w0 = near(0)
    r = {yaw: near(yaw) / w0 for yaw in (75, 90)}
    return r[75] <= 0.70 and r[90] <= 0.45, 'near lens against front: ' + ', '.join(f'{k}: {v:.2f}' for k, v in r.items())


@test
def side_jaw_has_a_corner():
    """Sam's note 20 and Y (21 Dec, every turned head): side on, the skull's base curves into the neck and the jaw has
    a corner below the ear, its underside running forward to the chin (it ran from behind the ear to the chin in one
    slant: a long hanging jaw). The standard head's back line is steep from the nape to JAW_ANGLE and at least 1.4
    times flatter from there to the chin; the tipped neck's back rises to the nape (views_d.TIP_NAPE, under 0.7)."""
    import turnhead as TH
    import views as V
    b = TH.TEMPLATE['back']
    z = lambda v: TH._interp(b, v)
    va, vc = TH.JAW_ANGLE[0], b[-1][0]
    ramus = (z(va) - z(TH.NAPE_V + 0.05)) / (va - TH.NAPE_V - 0.05)        # dz per dv: lower is steeper
    under = (z(vc) - z(va)) / (vc - va)
    nape = V.TIP_NAPE if hasattr(V, 'TIP_NAPE') else __import__('views_d').TIP_NAPE
    ok = under >= 1.4 * ramus and nape < 0.7 and TH.NECK['side'][0] <= -40
    return ok, f'back line dz/dv: nape to jaw corner {ramus:.2f}, corner to chin {under:.2f}; neck back to v {nape}'


@test
def nodding_hair_stays_on_head():
    """Sam's note 20 ("not correct hair" side on, 21 Dec): a nodding head's hair shell tips with it. It was drawn
    upright while the face, ears and front hair tipped: a strip of scalp opened between them. The PM side on, nodded
    15 degrees: a point of the hair shell keeps its place against the ear within 1.5 px of where pure tipping puts it."""
    import commons_box as K
    import turnhead as TH
    import facehouse as FC
    sp = K._pm()
    L, prof, w = TH.PEOPLE[FC._turn_person(sp)].build(sp)
    worst = 0.0
    for yaw in (60, 90):
        f = TH.TurnFace(0, -150, yaw, L, prof, w, pitch=15.0)
        for psi, v in ((-80, 0.0), (-60, -0.3), (-150, 0.2)):
            got = TH.hair_point(f, dict(prof, volume=0.0), psi, v)
            x, zz = f.ring(psi, v)
            X, Y, _ = f.screen3(float(x), v - 0.012 * min(1.0, max(0.0, -v / 0.3)), float(zz))
            worst = max(worst, abs(got[0] - (f.cx + X * TH.H)) + abs(got[1] - (f.top + Y * TH.H)))
    return worst <= 1.5, f'worst hair point off the tipped head: {worst:.2f} px'


@test
def crowd_mix_sits_on_the_bench():
    """Sam's Y, 20 Dec (build chat 15, the crowd mix): every pose of commons_crowd.MIX (upright, legs crossed, leaning
    back, arms folded, chin on hand, reading) passes the sitting kit's checks on the bench at the room's size (hips
    on the cushion, feet on the platform, nothing through the seat or the other leg, a back leaning on the bench's
    back), for men and women of the crowd; about a third read; the heads turn no more than TURN_MAX; the PM at the
    box is drawn at the room's size (CS.PEOPLE), as the MPs."""
    import commons_crowd as C
    import commons_box as K
    import commons_set as CS
    import people
    import sitting as ST
    mps = people.crowds('commons')['mps']
    bad = []
    for i in range(6):
        sp = people.crowd_person(mps, i)
        f = sp.get('height', 1.75) / 1.75 * CS.PEOPLE
        for name, _ in C.MIX:
            bad += [f'MP {i} {name}: {x}' for x in ST.check_frame(C.seated_pose(sp, f, name), 0.0, name)]
    n = 600
    reading = sum('reading' in C.pose_for(i) for i in range(n)) / n
    if not 0.28 <= reading <= 0.38:
        bad.append(f'{reading:.0%} reading (about a third)')
    turn = max(abs(C.head_turn(x, z, 90.0, C.SPEAKER) - 90.0) for x in (-4.0, -2.0) for z in (-12.0, 0.0, 12.0))
    if turn > C.TURN_MAX + 1e-6:
        bad.append(f'a head turned {turn:.0f} degrees')
    sp, cm = K._pm(), K.cam()
    room = K.place(sp, cm)[2]
    keep, CS.PEOPLE = CS.PEOPLE, 1.0
    try:
        kit = K.place(sp, cm)[2]
    finally:
        CS.PEOPLE = keep
    if abs(room / kit - CS.PEOPLE) > 0.03:
        bad.append(f'the PM drawn at {room / kit:.2f} of the kit size (the room: {CS.PEOPLE})')
    return not bad, '; '.join(bad[:4]) or (f'{len(C.MIX)} poses x 6 MPs pass; {reading:.0%} reading; the PM at '
                                           f'{room / kit:.2f} of the kit size')
