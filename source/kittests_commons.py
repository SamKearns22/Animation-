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
  long_hair_no_scraps ........... long hair down the back never shows through the body in front (build chat 16)
  crowd_mixed_along_benches ..... no row of one cut, no stubbled woman (build chat 16)
  laps_lie_on_the_bench ......... seen along the bench, the seat never hides its own sitter's lap (build chat 16)
  leaning_gown_stays_behind ..... leaning forward to rise, the gown's back is not across his throat (build chat 16)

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
    front-on width: at most 0.70 at 75 degrees and 0.35 side on (on the skin: 0.87 and 0.63)."""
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
    return r[75] <= 0.70 and r[90] <= 0.35, 'near lens against front: ' + ', '.join(f'{k}: {v:.2f}' for k, v in r.items())


@test
def glasses_stiff_on_a_moving_head():
    """Sam, 21 Dec (test scene; the third goggles note): "Andy's glasses has a life of their own throughout the clip,
    slipping up and down, stretching around the head like goggles". The two earlier tests measured still, level heads.
    Now the head MOVES: bowed, the front-on lens keeps a level top edge and its width; the lens never moves against the
    eye when he looks up (the PM's speaking code never lowers his glasses); side on the near lens is a narrow upright."""
    import inspect
    import numpy as np
    import body as B
    import views as V
    import facehouse as FC
    import turnhead as TH
    import commons_scene as CSN
    import commons_box as K
    bad = []
    if 'glasses_down' in inspect.getsource(CSN.BoxSpeaker):
        bad.append('the PM lowers his glasses')
    cam = B.Local(B.Cam(1.0, 0, 0), 0.0, 0.0, 1.0, 1)
    P = V.Pitched(cam, 14.0, (0.0, -150.0), 80.0, 100.0, 'front')
    y, half, ear = -165.0, 60.0, 82.0
    V.NOD_SOLID[0] = ('frame', 0.0, y, half, ear)
    try:
        q = np.array([P.P(x, y) for x in np.linspace(-half, half, 9)])
    finally:
        V.NOD_SOLID[0] = None
    skin = np.array([P.P(x, y) for x in np.linspace(-half, half, 9)])
    if np.ptp(q[:, 1]) > 0.5:
        bad.append(f'bowed, the frame bends {np.ptp(q[:, 1]):.1f}')
    if np.ptp(skin[:, 1]) < 2.0:
        bad.append('the test no longer sees the skin bend')
    sp = K._pm()
    L, prof, w = TH.PEOPLE[FC._turn_person(sp)].build(sp)
    half, ew, ey = L['ecx'], L['ew'], L['eye_y']
    wid = {}
    for pitch in (0.0, 20.0):
        f = TH.TurnFace(0, -150, 90, L, prof, w, 0.0, 0.0, pitch)
        g = FC._Plane(f, max(f.front_z(s * half, ey) for s in (-1, 1)) + FC.LENS_OUT)
        a, b = np.array(g(-(half + 0.6 * ew), ey)), np.array(g(-(half - 0.6 * ew), ey))
        wid[pitch] = float(np.linalg.norm(a - b)) / (1.2 * ew * FC.FA.H)
    if max(wid.values()) > 0.35 or abs(wid[0.0] - wid[20.0]) > 0.03:
        bad.append(f'side on, near lens {wid}')
    return not bad, '; '.join(bad) or f'stiff when bowed (skin bends {np.ptp(skin[:, 1]):.0f}); side on {wid[0.0]:.2f} of its width'


@test
def bowed_bob_keeps_its_crown():
    """Sam, 21 Dec: "this one lady's hair" (a bowed bob with the forehead broken through its crown). bob3d kept its own
    copy of the point-placing from before hair3d learnt to nod: every point now goes through hair3d's."""
    import inspect
    import bob3d
    src = inspect.getsource(bob3d._splat) + inspect.getsource(bob3d._strands)
    ok = 'hair3d._splat' in src and 'hair3d._screen' in src and 'f.view(' not in src
    return ok, 'the bob is placed by hair3d' if ok else 'bob3d places its own points again'


@test
def neck_never_over_the_jacket():
    """Sam, 21 Dec: "Andy side collar" (skin showing under the collar) and "Kemi back and neck" (the collar dropped to a
    bar across her shoulders). The PM side on, nodding, over a far arm already black: no skin in the jacket below the
    collar; the back collar still rises when the neck is drawn with a tipped head."""
    import numpy as np
    from PIL import Image
    import body as B
    import views as V
    import commons_box as K
    sp = dict(K._pm())
    was, B.SS = B.SS, 1
    try:
        im = Image.new('RGBA', (1080, 1920), (255, 255, 255, 255))
        j = V.standing(sp)
        j['nod'] = 1.0
        V.person(im, B.Cam(1.0, 540, 960), 540, 900, 1.6, sp, 0.0, 90.0, j)
    finally:
        B.SS = was
    a = np.asarray(im.convert('RGB')).astype(int)
    box = a[int(900 + 14 * 1.6):int(900 + 40 * 1.6), int(540 - 44 * 1.6):int(540 + 10 * 1.6)]
    skin = int((np.abs(box - np.array(sp['skin'])).max(axis=2) < 12).sum())
    rises = V.back_collar_risen(dict(sp, neck_off=True, neck_tip=True))
    return skin == 0 and rises, f'{skin} px of skin under the collar; back collar rises: {rises}'


@test
def side_jaw_has_a_corner():
    """Sam's note 20 (21 Dec) and Patriot Christmas notes 6 and 8 (23 Dec: "the head shape is not 100% right"), every turned
    head: side on, the jaw has a corner just under and in front of the ear's lobe (its back edge steep, its underside at
    least 1.4 times flatter, running to the chin), and the whole skull keeps the measures of two men photographed side on
    and front on (notes/learn/back-head/refs 06, 07): brow to the back 1.15 to 1.35 face heights, the forehead leaning back
    8 to 16 degrees, fullest between the forehead's top and the eyes, the neck over 0.45 of the head's depth. The head
    before (1.06 deep, 25 degrees, a neck of 0.37) fails."""
    import math
    import turnhead as TH
    import views as V

    def shape(front, back, neck, jaw):
        z = lambda t, v: TH._interp(t, v)                                              # noqa: E731
        depth = z(front, .265) - z(back, .12)
        lean = math.degrees(math.atan2(z(front, .24) - z(front, -.02), .26))
        full = min(back, key=lambda q: q[1])[0]
        out = []
        if not 1.15 <= depth <= 1.35:
            out.append('depth %.2f' % depth)
        if not 8 <= lean <= 16:
            out.append('forehead leans %.0f' % lean)
        if not 0.0 <= full <= .32:
            out.append('fullest at %.2f' % full)
        if (neck[1] - neck[0]) / TH.H < .45 * depth:
            out.append('neck %.2f of the head' % ((neck[1] - neck[0]) / TH.H / depth))
        if jaw:
            va, za = TH.JAW_ANGLE
            ramus = (za - jaw[0][1]) / (va - jaw[0][0])                                 # dz per dv: lower is steeper
            under = (z(back, back[-1][0]) - z(back, va)) / (back[-1][0] - va)
            if under < 1.4 * ramus or not 0.0 <= za <= .2:
                out.append('no corner: back edge %.2f, underside %.2f' % (ramus, under))
        return out
    T = TH.TEMPLATE
    now = shape(T['front'], T['back'], TH.NECK['side'], TH.JAW_BACK)
    old = shape([(-.1, .37), (0.0, .42), (.15, .46), (.265, .495), (.34, .445)], [(0.0, -.55), (.15, -.57), (.3, -.56), (1.06, .31)], (-44, 24), None)
    nape = V.TIP_NAPE if hasattr(V, 'TIP_NAPE') else __import__('views_d').TIP_NAPE
    return not now and len(old) >= 2 and nape < 0.7, f'now: {now or "as the photos"}; the head before: {old}'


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


@test
def long_hair_no_scraps():
    """Build chat 16 (21 Dec): seated, the woman in purple had loose scraps of hair across her belly: the solid body
    the back hair hides behind stopped above the hair's ends. Drawn front on on the bench, her hair in front ends
    where her two locks end: no hair colour low in the middle of her belly."""
    import commons_scene as C
    import commons_crowd as CC
    import sets as S
    from PIL import Image
    import body as B
    B.SS = 1                                               # one drawn pixel a pixel, as commons_scene draws
    p = C.seat_of('trott')
    sp = dict(C.cast()['named']['trott'], hair_c=(60, 150, 70))          # green: nothing else on her is that colour
    cm = S.Cam((p[2] - 2.6, p[3] + 0.9, p[4]), (p[2], p[3] + 0.6, p[4]), 2600.0)
    lay = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0))
    CC.put_on_bench(lay, cm, sp, *p[2:], -90.0, pose='upright')
    a = np.asarray(lay).astype(int)
    solid = a[..., 3] > 200
    hc = np.array(sp['hair_c'], float)
    hue = a[..., :3] / np.maximum(a[..., :3].sum(2, keepdims=True), 1)
    hair = solid & (np.abs(hue - hc / hc.sum()).sum(2) < 0.05) & (a[..., :3].sum(2) > 150)
    ys, xs = np.nonzero(solid)
    top, low, mid = ys.min(), ys.max(), int(np.median(xs))
    h = low - top
    belly = hair[top + int(h * 0.40): top + int(h * 0.68), mid - int(h * 0.05): mid + int(h * 0.05)]
    n = int(belly.sum())
    return n < 0.01 * belly.size, f'{n} hair pixels across the belly (of {belly.size})'


@test
def crowd_mixed_along_benches():
    """Build chat 16 (21 Dec): dealt out in seat order, whole rows had one haircut, and some women had stubble. No two
    neighbours share a crowd number's cut, no row has under four cuts, no woman of the crowd has stubble."""
    import commons_crowd as C
    import people
    mps = people.crowds('commons')['mps']
    order = C.seats()
    at = C.seating(order)
    cut = {p: C.mp(mps, i)['kit_face'] for p, i in at.items()}
    bad = []
    if sorted(at.values()) != list(range(len(order))):
        bad.append('someone seated twice or left out')
    for s in (-1, 1):
        for k in range(5):
            row = sorted([p for p in order if p[:2] == (s, k)], key=lambda p: p[4])
            if len({cut[p].get('hair') for p in row}) < 4:
                bad.append(f'row {s},{k}: one or two cuts')
            same = sum(at[a] % 10 == at[b] % 10 for a, b in zip(row, row[1:]))
            if same > 1:
                bad.append(f'row {s},{k}: {same} alike pairs')
    bad += ['a stubbled woman' for f in cut.values() if f.get('hair') in C.WOMEN and f.get('stub')][:1]
    return not bad, '; '.join(bad[:4]) or f'{len(order)} MPs mixed'


@test
def laps_lie_on_the_bench():
    """Build chat 16 (21 Dec): seen along the bench (camera 10) the flat seat cut through the laps, because a sitter's
    hips sink into the cushion and the drawn bench does not give. Healey's own seat hides none of him; a seat well
    nearer the lens still hides whoever is behind it."""
    import commons_scene as C
    import commons_crowd as CC
    from PIL import Image
    import body as B
    B.SS = 1                                               # one drawn pixel a pixel, as commons_scene draws
    cm = C.shot_cam(9)
    p = C.seat_of('healey')
    lay = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0))
    CC.put_on_bench(lay, cm, C.cast()['named']['healey'], *p[2:], 90.0, pose='upright')
    m = np.asarray(lay)[..., 3] > 0
    seat = C.own_seat(cm, *p[:2])
    d = cm.depth(C._knee(p, C.CS.PEOPLE))
    lost = int((m & C._hidden(d, seat, seat)).sum())
    cut = int((m & (d > seat + C.TOL)).sum())             # what the old rule hid
    far = C._hidden(np.float32(3.0), np.full((2, 2), 2.0, np.float32), np.full((2, 2), 2.0, np.float32)).all()
    ok = lost < 0.02 * m.sum() and cut > lost and bool(far)
    return ok, f'{lost} px of him behind his own seat (the old rule: {cut}); a far sitter still hidden: {bool(far)}'


@test
def leaning_gown_stays_behind():
    """Build chat 16 (21 Dec): as the Speaker leaned forward to get up, the back of his gown was drawn across his
    shirt and tie. A sheet of cloth hanging 40 units behind a body leaning 20 degrees is all behind it from the front,
    one 40 in front all in front (the old rule put the first in front at the shoulders)."""
    import cloth as CL
    import views as V
    out, old = [], []
    for z in (-40.0, 40.0):
        G = np.array([[V.leaned((x, y, z), 20.0) for x in (-60.0, 60.0)] for y in (20.0, 150.0, 300.0)])
        D = np.array([[V.project(tuple(q), 0.0)[1] for q in row] for row in G])
        out.append((D - CL._lean_shift(G, 20.0, 0.0)))
        old.append(D)
    ok = bool((out[0] < 0).all() and (out[1] > 0).all() and (old[0] > 0).any())
    return ok, f'behind {out[0].max():.0f}, in front {out[1].min():.0f} (the old rule: {old[0].max():.0f} behind)'


@test
def side_talking_mouth_stays_on_the_face():
    """Commons test scene v2 (22 Dec): seen from the side, Andy's talking mouth was a squeezed front mouth, half of it
    hung in the air past the lips like a whisker. Nothing of any talking shape may show outside the closed face."""
    import turnhead as TH
    from PIL import Image
    src = open(TH.__file__).read()
    kept = "if view == 'side':" in src and "inside(img, p, head, lambda pen: mouth(" in src   # every side mouth, closed too
    img = Image.new('RGBA', (400, 400), (0, 0, 0, 0))
    import body as B

    class Cam:
        s, flip = 1.0, 1

        def P(self, x, y):
            return x, y

        def S(self, v):
            return v
    p = B.Pen(img, Cam())
    TH.inside(img, p, [(100, 100), (200, 100), (200, 300), (100, 300)],
              lambda pen: pen.poly([(180, 180), (240, 180), (240, 220), (180, 220)], (0, 0, 0), None))
    a = np.asarray(img)[..., 3] > 0
    ok = kept and a[:, :200].any() and not a[:, 202:].any()
    return ok, f'the side mouth is kept inside the head: {kept}; past the edge: {int(a[:, 202:].sum())} px'


@test
def turned_eye_one_piece():
    """Patriot Christmas (Sam, 23 Dec: "3/4 heads -- eye alignment needs work"): on a turned head the far eye's white was
    narrowed and its lid lines were not (views.Eyes drew lines through the camera it was made with), so the lids ran past
    the white and over the cheek's edge; and an upright head's eyes leant over. Now: every mark of an eye goes through
    the same narrowed pen, and an upright tipped head's eye stands straight (TurnFace.local has no lean)."""
    import body as B
    import turnhead as TH
    import views as V
    from PIL import Image
    img = Image.new('RGBA', (200, 100), (0, 0, 0, 0))

    class Cam:
        s, flip = 1.0, 1

        def P(self, x, y):
            return x, y

        def S(self, v):
            return v

    def width(cls):
        im = Image.new('RGBA', (200, 100), (0, 0, 0, 0))
        p = cls(B.Pen(im, Cam()))
        with TH.squashed(p, 100, 0.5):
            p.line([(40, 50), (160, 50)], (0, 0, 0), 2)
        xs = np.nonzero((np.asarray(im)[..., 3] > 0).any(0))[0]
        return int(xs.max() - xs.min())

    class Before(V.Eyes):
        def line(self, pts, colr=(0, 0, 0), lw=4):
            return B.Pen.line(self, pts, colr, lw)
    now, old = width(V.Eyes), width(Before)
    T = TH.TEMPLATE
    f = TH.TurnFace(0, 0, TH.YAW['three'], dict(ecx=.2, eye_y=.32), T, [(-.42, .1), (0.0, .43), (.32, .45), (1.06, .2)], pitch=0.0)
    J, _ = f.local(.2, .32)
    lean = abs(float(J[0, 1])) + abs(float(J[1, 0]))
    _ = img
    return now < 70 and old > 110 and lean < 0.02, f'a lid of 120 narrowed by half draws {now} wide (before: {old}); lean {lean:.3f}'
