#!/usr/bin/env python3
"""Coplifting (notes/coplifting.md): two police officers at a Greggs counter, evasive, while the manager tells them
about the daily robber, who comes back and fills a bag from the fridge behind them. Chat 5 build: the shop
(story/coplifting-places.txt, ONE plan, two locked cameras: side_a on the shop floor straight on at the counter,
side_b behind the counter straight out), the cast (story/coplifting-people.txt) standing where the plan puts them.
Started from source/satire_template.py's tables (BENCHMARK, SHOT_CAST, HAS); the drawing follows source/disgraced.py
(places kit painter, people kit, views.person). Voices, timing and moves come once Sam's takes arrive.

MAP
  STAND ................. where each person stands on the PLAN (x across as camera A sees it, depth from the street)
                          and which way they face (degrees on the plan: 0 faces camera A, 180 faces camera B)
  IN_VIEW ............... who each camera draws (side_b's lens stands where the manager would be: she is left out)
  frame(view, stand) .... one view painted with the people standing: pieces and people far to near from the lens
  stills ................ both views: python3 source/coplifting.py stills OUT_DIR
  BENCHMARK ............. rule 3 (from the notes' list)
  LINES, SHOTS, T ....... the script on stand-in times, the 19 shots (SHOT_VIEW: each shot's camera), the beats
  employee_at ........... the employee's round behind the manager: coplifting_work.ROUND (coffee, the oven, the
                          worktop; her work moves, the things she moves, a different task each counter-side shot)
  stand_at(t), picture(t)  who stands where at t; the frame at t (the board draws it)
"""
import math
import numpy as np
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from PIL import Image  # noqa: E402
import coplifting_grab as _GR  # noqa: E402
import coplifting_work as _WK  # noqa: E402
import touching as _TC  # noqa: E402

FILM = 'coplifting'
NAME = FILM
HAS = {'people', 'rooms', 'voices', 'props'}
TITLE = ('COPLIFTING',)
HOOK = ('Attending A Shoplifting Call Out \U0001F6A8', {'y': 330, 'until': 3.6})   # Sam's Hook Text, 17 Dec (his words)

# ---- where people stand, on the shop's ONE plan (metres; story/coplifting-places.txt): the counters' front is at
# depth 5.9, the till at x 0.45-0.8, the back counter at 7.75, the fridge on the right wall (x 1.75 to 2.4, depth
# 2.0 to 3.6). facing: 0 = towards camera A (out to the street), 180 = towards camera B (in to the counter),
# 90 = towards +x (the fridge wall), -90 = towards -x (the seating wall).
STAND = {
    'manager': (0.42, 6.6, 0.0),       # behind the till, facing the officers (chat 13: acting list row 18 "hands on
                                       # the counter": from 7.0 the counter top (back edge 6.3, 1.0 m high) was out
                                       # of her reach, so one step in; x kept: further left she hid the employee's
                                       # worktop, where she sets the tray down)
    'employee': (0.85, 7.55, 180.0),   # at coffee machine one, back to the shop floor, working (0.85, not 1.0:
                                       # her head clear of the app's buttons in camera A, x 900)
    'officer1': (0.05, 5.45, 180.0),   # at the counter, facing the manager (chat 10: camera B at their eye level and
    'officer2': (-0.38, 4.9, 180.0),    # 1.2 m away; Sam, 7 Dec: "Have cop 2 stand back two steps, so he's slightly behind
                                       # his colleague": 0.55 m back; officer 1 at 0.05 so the robber shows past him;
                                       # Sam: "move cop 2 a tiny bit to the right": -0.3 -> -0.38)
    'robber': (1.45, 2.95, 90.0),     # at the fridge (now on the right wall: Sam, 7 Dec, buttons), side-on, filling his bag
}
IN_VIEW = {'side_a': ['manager', 'employee'],
           'side_b': ['officer1', 'officer2', 'robber']}

# Rule 3: the 8-10 things that make a Greggs recognisable, each with how ours has it (refs: references/coplifting/shop/)
BENCHMARK = [dict(place='greggs', refs=['references/coplifting/shop'], at=1.0, items=[
    ('menu screens over the back counter', 'three screens with titles, a word and a photo panel (places_shop menu screen)'),
    ('glass bake cases full of bakes', 'three display counters: sausage rolls, steak bakes, pink jammies, yum yums, doughnuts'),
    ('coffee machines on the back counter', 'two machines, cup stacks and a milk jug'),
    ('coffee shelf with the slogan', 'coffee shelf piece'),
    ('blue Greggs sign', 'logo on the back wall and over the window inside'),
    ('the till on the counter', 'till piece on the low middle case'),
    ('ceiling with CCTV domes', 'ceiling tiles, five CCTV domes and downlights'),
    ('side-wall product fridge', 'chiller: baguettes in wire baskets, sandwiches, drinks, salads'),
    ('glass shop front and door', 'shop front with panes and the door, the street through the glass'),
    ('cafe tables and blue chairs', 'three cafe tables, six chairs, wood slats on the seating wall'),
])]

_S = {}


def _setup():
    if not _S:
        import people
        import people_parts as PP
        import places as PL
        from satire_style import install_circle_hands
        install_circle_hands(PP.B)
        PP.B.SS = 1                               # drawn at the film's size (as every satire film), so the clipping
                                                  # check's layers and the frame are the same size
        _S['B'], _S['V'], _S['PL'] = PP.B, PP.V, PL
        _S['P'] = people.install(people.load(FILM))
        _S['D'] = PL.load(FILM)
    return _S


def cam_xd(view, x, d):
    """A plan point as the view's camera sees it: (across, depth from the lens), as places.Piece.cam_xd."""
    c = _setup()['D']['views'][view]['camera']
    ax, ad = c.get('at', (0.0, 0.0))
    fa = math.radians(c.get('facing', 0.0))
    rx, rd = x - ax, d - ad
    return rx * math.cos(fa) - rd * math.sin(fa), rx * math.sin(fa) + rd * math.cos(fa)


def turn_in(view, facing):
    """A plan facing as views.person's turn in this view (0 = facing the lens)."""
    c = _setup()['D']['views'][view]['camera']
    t = (facing - c.get("facing", 0.0)) % 360.0
    return t - 360.0 if t > 180.0 else t


def frame(view, stand=None, t=None):
    s = _setup()
    B, V, PL, P, D = s['B'], s['V'], s['PL'], s['P'], s['D']
    stand = {w: STAND[w] for w in IN_VIEW[view]} if stand is None else stand   # {} = nobody (the empty room)
    img = B.canvas((255, 255, 255))
    cam = B.Cam(1.0, 540, 960)
    L = PL.LevelCam.of(D, view)
    actors, touch, work, beyond, hands = [], None, None, [], None
    for who, (x, d, facing) in stand.items():
        cx, cd = cam_xd(view, x, d)
        if cd < 0.4:
            raise ValueError(f'{who} stands behind or at the lens of {view} ({cd:.2f} m)')
        sp, joints, hy = dict(P[who]), None, None
        if t is not None:
            got = state(who, t)
            if got:
                sp, joints, hy = got
        if who == 'manager':
            sp = dict(sp, lip_scale=0.75)         # Sam, 17 Dec: her resting lips 25% smaller (they dwarfed her talking mouth)
        k = L.ppm(cd) * 0.00152 * sp.get('height', 1.75) / 1.75
        sx, sole_y = L.p(cx, cd, 0.0)
        first = []
        if who == 'robber' and t is not None:
            sp, joints, touch = robber_pose(view, L, sp, t, sx, sole_y, k, turn_in(view, facing), cd)
            hy = joints.pop('_head_yaw', hy)      # chat 14: his head turned to the product he goes for
            stepped = robber_step(view, L, joints, t, sp, facing)
            if stepped:                            # chat 15: a sidestep along the fridge, his soles on the floor
                sx, neck_y, k, joints = stepped
                sole_y = neck_y + 928 * k
        if who == 'employee' and t is not None:
            sp, joints, hy, work, first = _WK.pose(view, L, sp, t, sx, sole_y, k, turn_in(view, facing), cd)
        if who == 'manager' and t is not None and view == 'side_a':
            joints, hands = manager_hands(view, L, sp, joints, x, d, sx, sole_y, k, turn_in(view, facing))
        h, half = sp.get('height', 1.75), (0.3 if sp.get('build') == 'stout' else 0.25)
        box = (x - half, x + half, 0.0, h, d - 0.15, d + 0.15)        # the person's room on the plan, for the order
        drawn = (cd, lambda im, sx=sx, ny=sole_y - 928 * k, k=k, sp=sp, yaw=turn_in(view, facing), j=joints,
                       hy=hy, who=who, first=first: ([f(im) for f in first], DRAWN.__setitem__(
                           who, V.person(im, cam, sx, ny, k, sp, t or 0.0, yaw, j, head_yaw=hy))), box)
        if who == 'manager' and hands:              # her hands lie ON the counter top: laid again over the case
            actors.append(_hands_over(view, L, cam, sx, sole_y - 928 * k, k, sp, t, turn_in(view, facing), joints,
                                      hy, hands))
            hands = (hands, None)
        if d < FRONT_D and view == 'side_b':        # outside on the pavement: seen through the glass (chat 12)
            beyond.append(drawn[:2])
        else:
            actors.append(drawn)
    # a turned camera: every piece and person painted far to near by their distance from THIS lens (places.paint_with;
    # the back/mid/front layers go by plan depth, which says nothing on a turned camera)
    for v in D['views'].values():                    # the fridge empties as he takes (every view sees the same shelves)
        for it in v['items']:
            if it['kind'] == 'chiller':
                it['raw']['gone'] = _GR.chiller_gone(_GR.at(t, T['grab'], T['crazy'])) if t is not None else ''
    for v in D['views'].values():                    # the shop door: shut, or pushed open by him going out (chat 12)
        for it in v['items']:
            if it['kind'] == 'shop front':
                it['raw']['open'] = str(round(door_open(t), 4)) if t is not None else '0'
    _WK.pieces(D, t)                                 # the oven's door and trays, the machine's cup, the cup stack
    if t is not None:
        actors += _WK.things(view, t)                # the cups she has set down, the tray on the worktop
    PL.paint_with(img, D, view, cam, 0.0, actors, layers=('back', 'mid', 'front'), beyond=beyond)
    if touch:                                       # his hand closed on the product: did it land on it? (touching
        placed, pt = touch                           # tool: a frame whose hand missed is not made)
        placed.pts = DRAWN['robber']
        _TC.check_thing(placed, 'R', pt, who='the product he takes')
        GRAB_TOUCH[t] = (pt, placed)
    if hands:                                       # her palms on the counter top (the same check)
        placed, spots = hands[0]
        placed.pts = DRAWN['manager']
        for sd, pt in spots:
            _TC.check_thing(placed, sd, pt, who='the counter top')
    if work:                                        # the employee's hands on what she holds (the same check)
        WORK_TOUCH[t] = []
        for sd, pt, what in work[1]:
            work[0].pts = DRAWN['employee']
            _TC.check_thing(work[0], sd, pt, who=what)
            WORK_TOUCH[t].append((pt, work[0]))
    return img.convert('RGB')


# The manager's hand on the counter (acting list row 18, "still, hands on the counter"; chat 13): her right hand flat on
# the middle case's glass top (1.0 m, its back edge at depth 6.3) just left of the till's card reader (x 0.34; 0.28
# touched its side). Her left hangs relaxed: on her left the counter is the till (on its base, behind its screen, the
# hand showed only as a pale sliver: read as a thing on the till, looked at chat 13). Laid on the PICTURE
# (touching.reach): the counter is 0.4 m nearer the lens than her body, so a place in her own units drew the hand
# 60 px above it (hovering).
COUNTER_HANDS = {'L': (0.25, 6.22, 1.0)}      # the kit's 'L' arm: our left (her right) as she faces us


def manager_hands(view, L, sp, joints, x, d, sx, sole_y, k, yaw):
    """(joints, (placed, [(side, picture point)])): her hands laid flat on the counter top."""
    j = joints if joints is not None else _setup()["V"].standing(sp)
    unit = 0.00152 * sp.get('height', 1.75) / 1.75
    placed = _TC.Placed(sx, sole_y, k, yaw, lean=j.get('lean', 0.0), bob=j.get('bob', 0.0), name='the manager')
    spots = []
    for sd, (px, pd, pz) in COUNTER_HANDS.items():   # the kit's 'R' arm is on our right when she faces us
        pt = L.p(*cam_xd(view, px, pd), pz)
        _TC.reach(j, sd, placed, pt, 'palm', 'down', (d - pd) / unit)
        spots.append((sd, pt))
    return j, (placed, spots)


def _hands_over(view, L, cam, sx, ny, k, sp, t, yaw, j, hy, hands):
    """An actor (distance, draw, box) laying her hands and the forearm below the counter's back edge over the case
    (painted far to near, the whole case is nearer the lens than her body; the hands rest on its top)."""
    from PIL import ImageDraw
    placed, spots = hands
    edge = L.p(*cam_xd(view, COUNTER_HANDS['L'][0], 6.3), 1.035)[1]                                   # the back
    # rail's top (the case's frame, 3.5 cm): above it she is behind nothing; below it her forearms lie over the rail

    def draw(im):
        layer = Image.new('RGBA', im.size, (0, 0, 0, 0))
        pts = _setup()['V'].person(layer, cam, sx, ny, k, sp, t or 0.0, yaw, j, head_yaw=hy)
        placed.pts = pts
        m = Image.new('L', im.size, 0)
        dr = ImageDraw.Draw(m)
        r = _TC.HAND_R * placed.sr * placed.k + 2.5           # the drawn hand and its ink line, no more (a wider cut
        for sd, _ in spots:                                     # took a ring of her shirt from behind it)
            (wx, wy), (ex, ey) = placed.point('wr' + sd), placed.point('el' + sd)
            n = math.hypot(wx - ex, wy - ey) or 1.0                 # the drawn circle hand: 12 units past the wrist
            hx, hy2 = wx + (wx - ex) / n * 12 * placed.sr * placed.k, wy + (wy - ey) / n * 12 * placed.sr * placed.k
            dr.ellipse((hx - r, hy2 - r, hx + r, hy2 + r), fill=255)
            hw = (_TC.SLEEVE + 1.0) * placed.sr * placed.k          # the forearm over the back rail, its own width
            ux, uy = (ex - wx) / n, (ey - wy) / n
            dr.polygon([(wx - uy * hw, wy + ux * hw), (wx + uy * hw, wy - ux * hw),
                        (ex + uy * hw, ey - ux * hw), (ex - uy * hw, ey + ux * hw)], fill=255)
        dr.rectangle((0, 0, im.size[0], int(edge)), fill=0)      # above the back edge she is behind nothing
        # the till and its card reader stand nearer the lens than her forearm: where they are painted, they stay
        xs = [L.p(*cam_xd(view, tx, td), tz) for tx in (0.3, 0.85) for td in (5.93, 6.3) for tz in (1.0, 1.3)]
        box = tuple(int(v) for v in (min(p[0] for p in xs), min(p[1] for p in xs), max(p[0] for p in xs),
                                     max(p[1] for p in xs)))
        under = im.crop(box).convert('RGB')
        till = Image.new('L', under.size, 0)
        px_u, px_t = under.load(), till.load()
        for yy in range(under.size[1]):
            for xx in range(under.size[0]):
                r_, g_, b_ = px_u[xx, yy]
                if max(r_, g_, b_) < 80 and b_ - r_ < 15:            # dark grey, not her navy sleeve: the till
                    px_t[xx, yy] = 255
        m.paste(0, box, till)
        part = Image.new('RGBA', im.size, (0, 0, 0, 0))
        part.paste(layer, (0, 0), m)
        im.alpha_composite(part)
    near = cam_xd(view, 0.2, FRONT_CASE_D - 0.05)[1]
    return (near, draw, (0.0, 0.4, 0.9, 1.1, FRONT_CASE_D - 0.06, FRONT_CASE_D - 0.04))


FRONT_CASE_D = 5.9                                  # the display cases' front (story/coplifting-places.txt)
def face_box(who, t):
    """The picture box (x0, y0, x1, y1) of who's head at t in the shot's camera, or None when they are not in it
    (rule 75's KEEP_CLEAR: the Hook Text must not cover a face)."""
    view = SHOT_VIEW[shot_of(t)]
    at = stand_at(t)
    if who not in IN_VIEW[view] or who not in at:
        return None
    x, d, _ = at[who]
    s = _setup()
    L = s['PL'].LevelCam.of(s['D'], view)
    cx, cd = cam_xd(view, x, d)
    if cd < 0.4:
        return None
    h = s['P'][who].get('height', 1.75)
    xa, ya = L.p(cx - 0.16, cd, h + 0.04)
    xb, yb = L.p(cx + 0.16, cd, h - 0.3)
    return (min(xa, xb), min(ya, yb), max(xa, xb), max(ya, yb))


KEEP_CLEAR = [(f'{w} face', (lambda t, w=w: face_box(w, t))) for w in ('manager', 'officer1', 'officer2', 'robber')]

WORK_TOUCH = {}                                     # t -> [(picture point, placed)] the employee's hands on things
GRAB_TOUCH = {}                                     # t -> (picture point, placed) of each frame his hand is on a product


def robber_pose(view, L, sp, t, sx, sole_y, k, yaw, cd):
    """The robber at t (coplifting_grab, its MAP): (sp with his scowl, joints, touch) where touch is (placed, the
    product's picture point) while his hand is on it, else None. Before the first grab and after he stops: the bag
    hanging at his side (its fill so far)."""
    import coplifting_cast as CAST
    import places_shop as S
    V = _setup()['V']
    sp = dict(sp, **CAST.FACE['robber'])
    st = _GR.at(t, T['grab'], T['crazy'])
    if t >= T['crazy']:
        return sp, robber_leaving(sp, t, st, yaw), None
    if t < T['grab']:                              # Sam, 8 Dec: his walk in, the empty bag at his side
        w = robber_arrive(t)
        if w['walk'] is not None:
            return sp, robber_leaving(sp, t, st, yaw, w), None
    j = CAST.pose(sp, st['fill'], 'L', yaw)
    if not T['grab'] <= t < T['crazy']:
        return sp, j, None
    j['lean'], j['bob'] = st['lean'], st['bob']     # bob: the knee dip for the low shelf (feet stay on the floor)
    V.arm_to(j, 'L', _GR.bag_hand(st), 'down', 'fist')
    where, val, shape = _GR.hand(st)
    placed = _TC.Placed(sx, sole_y, k, yaw, lean=st['lean'], bob=st['bob'], name='the robber')
    touch = None
    if where in ('item', 'from'):
        g = _GR.GRABS[st['i']][0]
        piece = next(p for p in _setup()['PL'].pieces(_setup()['D'], view) if p.it['kind'] == 'chiller')
        kind_, (x, z, d) = S.chiller_grip(piece, g)
        if g < _GR.BAG_LOAF:                       # chat 14: held in its upper part, so his arm passes over the
            z += _GR.GRIP_HIGH * S.CARD_H[kind_]   # shelf's front edge (the sandwich shelf is at his shoulder)
        else:                                      # chat 15: a loaf is taken by its top (his fist went through the
            z += _GR.LOAF_TOP                      # basket's floor closing on its middle)
        icx, icd = cam_xd(view, x, d)
        pt = L.p(icx, icd, z)
        depth = (cd - icd) / (0.00152 * sp.get('height', 1.75) / 1.75)
        p_item = placed.body(*pt, depth)
        unit = 0.00152 * sp.get('height', 1.75) / 1.75
        rise = _GR.RISE.get(kind_, 0.0) / unit
        lvl = _GR.level_pole(j, 'R', p_item, st['lean'], rise=rise)   # chat 15: the forearm in level, elbow out
        if where == 'item' and val >= 1.0:
            _TC.reach(j, 'R', placed, pt, 'fist', lvl, depth)
            touch = (placed, pt)
        else:                                      # chat 14 (the solid room: his hand rose through the shelf edges
            # from below on a straight line from the bag): out to a point just in front of the product, at its
            # height, then in; a loaf (chat 15): the point is above its basket's lip, and down onto it
            # (chat 15, the solid room: from a point still over the basket his hand dipped through the basket's
            #  front on its way down to the bag: a loaf is lifted up and OUT past the fridge's front first)
            front = float(piece.it['raw']['x'].split('to')[0])
            if not rise:
                near = (p_item[0], p_item[1], p_item[2] - _GR.APPROACH / unit)
            elif where == 'item':                  # in: down onto it from over the basket (chat 15)
                near = (p_item[0], p_item[1] - rise, p_item[2] - _GR.APPROACH / unit * 0.5)
            else:                                  # out: up and out past the front, then down to the bag
                out = max(_GR.APPROACH, x - front + _GR.LOAF_OUT)
                near = (p_item[0], p_item[1] - _GR.LOAF_LIFT / unit, p_item[2] - out / unit)
            k = _GR.SPLIT if where == 'item' else 1.0 - _GR.SPLIT
            if where == 'item':                    # chat 15: up close to his body to the shelf's height first,
                lift = (near[0], near[1], _GR.INTO[2] + _GR.LIFT_FWD * (near[2] - _GR.INTO[2]))   # then thrust in
                k1 = k * _GR.LIFT_SHARE
                hp = (_mix(_GR.INTO, lift, val / k1) if val < k1 else _mix(lift, near, (val - k1) / (k - k1))
                      if val < k else _mix(near, p_item, (val - k) / (1.0 - k)))
            else:
                path = [p_item, near, _GR.ABOVE]
                q, r, w = (path[0], path[1], val / k) if val < k else (path[1], path[2], (val - k) / (1.0 - k))
                hp = tuple(a + (b - a) * w for a, b in zip(q, r))
            # the elbow: level with the hand from the point in front of the shelf inwards; on the stretch to and
            # from the bag it turns smoothly from hanging down to that
            # (chat 15: pulling it out, once his hand is in front of the shelf a level elbow could only go forward
            #  into the fridge or into his chest: the yank drives the elbow BACK, quickly)
            lift = max(0.0, p_item[1] - hp[1])     # a loaf coming up out of its basket: the elbow stays where it
            pl = _GR.level_pole(j, 'R', hp, st['lean'], rise=max(0.0, rise - lift))   # was (chat 15)
            if where == 'item':
                # hanging down as it lifts, level as it goes in (chat 15)
                k1 = k * _GR.LIFT_SHARE
                pole = V.POLES['down'] if val < k1 else _mix(V.POLES['down'], pl, _GR._ease((val - k1) / (k - k1))) \
                    if val < k else pl
            else:                                  # back from the moment he yanks, then down by his side as the
                w2 = (val - k) / (1.0 - k)         # hand nears the bag (chat 15: 'back' all the way folded the elbow
                sw = k + 0.35 * (1.0 - k)          # across his chest; level until out, it poked under the shelf)
                s0 = k if rise else 0.0            # a loaf: only once it is up out of the basket
                pole = _mix(pl, YANK_POLE, _GR._ease((val - s0) / (sw - s0))) if val < sw else \
                    _mix(YANK_POLE, V.POLES['down'], _GR._ease((w2 - 0.35) / 0.65))
            V.arm_to(j, 'R', hp, pole, 'fist')
    else:
        V.arm_to(j, 'R', val, 'down', shape)
    _look_at_product(view, j, t, yaw)
    deg_, _ = V.snap(yaw)                          # chat 16 (Sam, 8 Dec: "broke the head and neck entirely"): the
    if V.project(j['shR'], deg_)[1] < V.project(j['shL'], deg_)[1]:   # far arm reaching up to the top shelf passes
        j['behind'] = set(j.get('behind', set())) | {'R'}             # BEHIND his head, never over his face
    if st['held'] is not None:                     # the product from the shelf to the bag: drawn before the bag,
        j['props'] = [_GR.card_prop(st['held'], st['pushed'])] + list(j['props'])   # whose front hides it going in
        if not st['pushed']:                       # chat 12 (looked: 46.0 and 46.85 s): the product was painted over his
            j['grip'], j['wrap'] = {'R'}, {'R'}    # fist, which vanished and the product floated: his fist goes over
                                                   # its middle (the arm stays behind it; not while shoving it in,
                                                   # where the bag's front must cover his hand)
    return sp, j, touch


YANK_POLE = (0.8, 0.3, -0.7)   # the elbow out and back as he yanks (pure 'back' folded it in with his hand high and
#                                in front of his chest: the figure guard, chat 15)


def _mix(a, b, w):
    return tuple(x + (y - x) * w for x, y in zip(a, b))


STEP_LIFT = 0.05      # m: the lifted foot clears the floor by this much mid-step


def _rest_feet(view, L, j, dd, yaw, unit, room):
    """The room points of his two soles as the ordinary drawing puts them, standing at depth dd (so a sidestep starts
    and ends exactly on the standing drawing: no jump at either end). {'L': (x, d, 0), 'R': ...}, room sides."""
    import stepup as SU
    import views as V
    view_deg, mirror = V.snap(yaw)
    if view_deg in (0, 180):
        mirror = False
    m = -1 if mirror else 1
    leg = {'L': 'R', 'R': 'L'} if mirror else {'L': 'L', 'R': 'R'}
    cx, cd = cam_xd(view, _GR.X_AT, dd)
    sx, sy = L.p(cx, cd, 0.0)
    k = L.ppm(cd) * unit
    neck = sy - 928 * k
    bob, dz = j.get('bob', 0.0), j.get('dz', 0.0)
    (ox, oy), _ = V.project((0.0, 0.0, dz), view_deg)
    out = {}
    for sd in 'LR':
        (px, py), _ = V.project(j['foot' + leg[sd]], view_deg)
        ax, ay = sx + m * (px + ox) * k, neck + (bob + py + oy) * k

        def err(x, d):
            tx, ty = room.screen(x, d, 0.0)
            return tx - ax, ty - SU.ANKLE_UP * room.scale(x, d) - ay
        x, d = _GR.X_AT, dd
        for _ in range(12):                        # Newton on the floor: the sole whose ankle is drawn there
            e0 = err(x, d)
            ex, ed = err(x + 1e-4, d), err(x, d + 1e-4)
            a, b, c, dd_ = (ex[0] - e0[0]) / 1e-4, (ed[0] - e0[0]) / 1e-4, (ex[1] - e0[1]) / 1e-4, (ed[1] - e0[1]) / 1e-4
            det = a * dd_ - b * c
            if abs(det) < 1e-9:
                break
            x, d = x - (dd_ * e0[0] - b * e0[1]) / det, d - (-c * e0[0] + a * e0[1]) / det
        out[sd] = (x, d, 0.0)
    return out


def robber_step(view, L, j, t, sp, facing):
    """Chat 15: his sidestep along the fridge between grab spots (coplifting_grab.spot), drawn with stepup: each sole
    a room point, the one leading the move (his left going towards camera B, his right going away) lifted and set
    down first, then the other; a planted sole never moves on the floor (stepup.slides, the no-skate rule). Returns
    (screen x, neck y, scale, joints) or None when he is not stepping."""
    if t is None or not T['grab'] <= t < T['crazy']:
        return None
    d, stp = _GR.spot(t, T['grab'], T['crazy'])
    if stp is None:
        return None
    import stepup as SU
    d0, d1, u = stp
    h = sp.get('height', 1.75)
    unit = 0.00152 * h / 1.75
    room = SU.Room(_setup()['D'], view, h)
    room.mpu = unit                                # this film's person unit (frame's k), so the ends match exactly
    yaw = turn_in(view, facing)
    F0, F1 = (_rest_feet(view, L, j, dd, yaw, unit, room) for dd in (d0, d1))
    lead = 'L' if d1 > d0 else 'R'                 # facing +x, his left side is towards +depth
    trail = 'R' if lead == 'L' else 'L'
    ul, ut = min(1.0, u / 0.5), max(0.0, (u - 0.5) / 0.5)
    feet = {lead: SU.arc(F0[lead], F1[lead], ul, STEP_LIFT), trail: SU.arc(F0[trail], F1[trail], ut, STEP_LIFT)}
    planted = tuple(sd for sd, w in ((lead, ul), (trail, ut)) if w <= 0.0 or w >= 1.0) or (trail,)
    X, neck_y, s, yaw2, j2 = SU.place(room, j, (_GR.X_AT, d), facing, feet, planted)
    assert abs(yaw2 - yaw) < 1e-6, (yaw2, yaw)
    import views as V                              # the drawn ankles on screen, a lifted foot None (stepup.slides)
    vd, mir = V.snap(yaw)
    m = -1 if (mir and vd not in (0, 180)) else 1
    (ox, oy), _ = V.project((0.0, 0.0, j2.get('dz', 0.0)), vd)
    leg = {'L': 'R', 'R': 'L'} if m < 0 else {'L': 'L', 'R': 'R'}
    STEP_ANKLES[t] = {sd: ((X + m * (px + ox) * s, neck_y + (j2.get('bob', 0.0) + py + oy) * s)
                           if feet[sd][2] <= 1e-9 else None)
                      for sd in 'LR' for (px, py), _ in [V.project(j2['foot' + leg[sd]], vd)]}
    return X, neck_y, s, j2


STEP_ANKLES = {}      # t -> {'L': (x, y) or None, 'R': ...}: his drawn ankles while stepping (for stepup.slides)


LOOK_LEAD = 0.18      # s: his eyes go to the product this long before his hand sets off (the eyes lead the hand)
HEAD_TURN = 45.0      # degrees: side to three-quarter (views.snap's next drawing), towards us only
NOD_RANGE = (-8.0, 14.0)   # nod units (views.NOD_DEG each): up for the top shelf, down for the low one


def _look_at_product(view, j, t, yaw):
    """Chat 14 (Sam, 8 Dec: he "does not change where he is looking to adapt to that item's position"): from just
    before each reach until his fist closes, his head turns and tips to the product (its own grip point on the shelf),
    then eases back as he yanks it to the bag. Sets j['nod'] and j['_head_yaw'] (views' head turn)."""
    import places_shop as S
    import views as V
    starts = _GR.times(T['grab'], T['crazy'])
    best = None
    for i, s0 in enumerate(starts):
        if s0 - LOOK_LEAD <= t < s0 + _GR.YANK:
            if t < s0:
                w = _GR._ease((t - (s0 - LOOK_LEAD)) / LOOK_LEAD)
            elif t < s0 + _GR.GRIP:
                w = 1.0
            else:
                w = 1.0 - _GR._ease((t - s0 - _GR.GRIP) / (_GR.YANK - _GR.GRIP))
            if best is None or w > best[1]:
                best = (i, w)
    if best is None or best[1] <= 0.0:
        return
    i, w = best
    piece = next(p for p in _setup()['PL'].pieces(_setup()['D'], view) if p.it['kind'] == 'chiller')
    _, (x, z, d) = S.chiller_grip(piece, _GR.GRABS[i][0])
    icx, icd = cam_xd(view, x, d)
    hx, hd, _ = stand_at(t)['robber']              # chat 15: where he stands for this grab
    hcx, hcd = cam_xd(view, hx, hd)
    st = _GR.at(t, T['grab'], T['crazy'])
    unit = 0.00152 * _setup()['P']['robber'].get('height', 1.75) / 1.75
    hz = _setup()['P']['robber'].get('height', 1.75) * 0.9 - st['bob'] * unit
    vx, vz, vy = icx - hcx, icd - hcd, z - hz
    want = math.degrees(math.atan2(vx, -vz))
    off = (want - yaw + 180.0) % 360.0 - 180.0         # the head is drawn in five turns: side, or the three-quarter
    toward = -1.0 if yaw > 0 else 1.0                  # turned TOWARDS us (the three-quarter back read as the back of
    if off * toward > HEAD_TURN / 2 and w > 0.5:       # his head in the low reach, looked chat 14); any other way
        j['_head_yaw'] = yaw + HEAD_TURN * toward      # stays side-on, and the nod does the rest
    else:
        j['_head_yaw'] = yaw
    pitch = math.degrees(math.atan2(-vy, math.hypot(vx, vz))) - st['lean']
    nod = max(NOD_RANGE[0], min(NOD_RANGE[1], pitch / V.NOD_DEG))
    j['nod'] = j.get('nod', 0.0) + nod * w


# ---- the walk out (chat 12; Sam's brief row 16: "The robber finally stops and walks away during the final lines").
# He stops after "That's crazy", lets the full bag down to his side (LOWER s), then walks out at an unhurried pace:
# the kit's 'walk' gait (moves.gait: two steps a second, each foot planted on the floor and sliding back exactly as
# fast as he moves on, so no foot skates), the bag hanging heavy at his left side (its arm barely swings). Path on the
# plan: from the fridge to just inside the door, out through it (he pushes the glass door open with his right hand;
# the door swings out and its closer brings it back once he is clear), across the pavement, then left along the street
# and out of sight past the shop front's end. Outside he is seen only through the glass (paint_with's `beyond`).
# chat 14 (Sam, 8 Dec: "He clips through the fridge and the door"): the hand-made path cut the fridge's front corner
# (it headed for the door before he was past the fridge's end). The route is now PLANNED on the places file's own
# floor plan (world.route: every piece's footprint, the door's opening, his half-width with the bag world.BODY_R
# clear), from where he stands to just outside the door, then left along the street.
OUTSIDE = (1.75, -0.35)            # just outside the door (its opening x 1.3 to 2.2), then along the street
STREET_END = (3.3, -0.35)
_WALK = []


def walk_route():
    if not _WALK:
        import world
        _WALK[:] = world.route(_setup()['D'], STAND['robber'][:2], OUTSIDE) + [STREET_END]
    return _WALK


def door_x():
    """Where his route crosses the shop front's plane (x)."""
    for (xa, da), (xb, db) in zip(walk_route(), walk_route()[1:]):
        if (da - FRONT_D) * (db - FRONT_D) <= 0 and da != db:
            return xa + (xb - xa) * (da - FRONT_D) / (da - db)
    return OUTSIDE[0]


WALK_V = 0.9                       # m/s: the 'walk' gait's own speed (2 steps a second x 0.45 m), so no sliding
LOWER = 0.6                        # s: the bag comes down from in front of him to his side, then he sets off
TURN = 0.45                        # s: each change of direction turned through (the drawing passes three-quarter)
FRONT_D = 1.0                      # the shop front's plane (story/coplifting-places.txt: depth 1.0, door x 1.3 to 2.2)
DOOR_HINGE, DOOR_W = 2.2, 0.84
DOOR_MAX = 88.0                    # degrees: his shove swings the leaf nearly flat (chat 15: at 75 the open leaf still stood
#                                   22 cm into the doorway, and his right arm, swinging at his side as he walked through
#                                   its middle, went 3-4 cm into its edge at 62.13-62.30 s: the solid room)
PALM_LEAD = 0.06                   # m: the leaf kept this far ahead of his palm's middle (chat 14: the solid room found his
#                                   forearm 4 cm into the glass: the palm's own thickness and the arm behind it)


def _ang(a, b, w):
    d = (b - a + 180.0) % 360.0 - 180.0
    return a + d * max(0.0, min(1.0, w))


def robber_walk(t):
    """Where the robber is as he leaves: dict(x, d, facing, walk = s into the gait, lower = 0..1 the bag coming down)
    for t after "That's crazy"; gone=True once he is past the end of the shop front."""
    t0 = T['crazy'] + LOWER
    if t < t0:
        x, d, f = STAND['robber']
        return dict(x=x, d=d, facing=f, walk=None, lower=max(0.0, (t - T['crazy']) / LOWER))
    prev = STAND['robber'][2]
    (xa, da), (xb, db) = walk_route()[:2]
    first = math.degrees(math.atan2(xb - xa, -(db - da)))
    if t < t0 + TURN:                              # chat 14 (the solid room: his first step went into the fridge's
        x, d, _ = STAND['robber']                  # base as he turned while walking): he turns on the spot first
        return dict(x=x, d=d, facing=_ang(prev, first, (t - t0) / TURN), walk=None, lower=1.0)
    t0 += TURN
    prev = first
    s, el = (t - t0) * WALK_V, t - t0
    for (xa, da), (xb, db) in zip(walk_route(), walk_route()[1:]):
        ln = math.hypot(xb - xa, db - da)
        f = math.degrees(math.atan2(xb - xa, -(db - da)))
        if s <= ln:
            w = s / ln
            turned = _ang(prev, f, (s / WALK_V) / TURN)
            return dict(x=xa + (xb - xa) * w, d=da + (db - da) * w, facing=turned, walk=el, lower=1.0)
        s -= ln
        prev = f
    return dict(gone=True)


# ---- the walk in (Sam, 8 Dec: "walking down the street and into the shop on 'That's nuts'", "On 'what guy' he comes
# through the door"). Planned like the walk out: along the pavement from past the shop front's far end (seen through
# the glass all the way), then world.route on the places file's floor plan through the doorway's middle to his first
# grab spot. The same 'walk' gait (no skating), timed so his body crosses the doorway at T['door_in'] and his last step
# ends a whole gait cycle in (the pose he then stands in is the one the walk out starts from). The door: the shop's
# glass door swings both ways on its floor spring, so going in he pushes it IN with his free palm, as he pushes it out
# going out (door_open).
STREET_START = (-3.3, -0.35)       # past the shop front's far end (x -2.4), on the pavement
_IN = []


def arrive_route():
    if not _IN:
        import world
        _IN[:] = [STREET_START] + world.route(_setup()['D'], OUTSIDE, (_GR.X_AT, _GR._d(0)))
    return _IN


def _route_len(pts, upto_d=None):
    """Metres along pts; with upto_d, only till the walk first crosses that depth."""
    s = 0.0
    for (xa, da), (xb, db) in zip(pts, pts[1:]):
        ln = math.hypot(xb - xa, db - da)
        if upto_d is not None and (da - upto_d) * (db - upto_d) <= 0 and da != db:
            return s + ln * (upto_d - da) / (db - da)
        s += ln
    return s


FRONT_END = -2.4                   # the shop front's far end: where camera B first sees him through the glass
#                                   (looked, 8 Dec: the officers' heads then hide the pavement till a gap between them
#                                   and the doorway; the camera is locked, so the timing puts him at the window's end
#                                   on "That's nuts" and at the door on "What guy?")


def _arrive_times():
    """(t0 he sets off, t1 his last step lands, phase, v): v the walking speed that puts him at the front's end at
    T['in'] and through the doorway at T['door_in'] (about 1 m/s, a brisk walk; the gait's stride follows it, so no
    skating); phase shifts the gait so the walk ends on a whole cycle."""
    pts = arrive_route()
    lead = FRONT_END - STREET_START[0]
    v = (_route_len(pts, FRONT_D) - lead) / (T['door_in'] - T['in'])
    t0 = T['in'] - lead / v
    dur = _route_len(pts) / v
    return t0, t0 + dur, math.ceil(dur) - dur, v


def robber_arrive(t):
    """Where the robber is as he comes in: dict(x, d, facing, walk, lower=1.0, arriving=True); walk None before he sets
    off (he is out of sight past the shop front) and once he has turned to the fridge. gone=True before he sets off."""
    t0, t1, phase, v = _arrive_times()
    pts = arrive_route()
    if t < t0:
        return dict(gone=True, walk=None, x=pts[0][0], d=pts[0][1], facing=90.0)
    end_f = STAND['robber'][2]
    if t >= t1:
        (xa, da), (xb, db) = pts[-2:]
        last = math.degrees(math.atan2(xb - xa, -(db - da)))
        return dict(x=xb, d=db, facing=_ang(last, end_f, (t - t1) / TURN) % 360, walk=None, lower=1.0, arriving=True)
    s, prev = (t - t0) * v, None
    for (xa, da), (xb, db) in zip(pts, pts[1:]):
        ln = math.hypot(xb - xa, db - da)
        f = math.degrees(math.atan2(xb - xa, -(db - da)))
        prev = f if prev is None else prev
        if s <= ln:
            return dict(x=xa + (xb - xa) * s / ln, d=da + (db - da) * s / ln, facing=_ang(prev, f, (s / v) / TURN) % 360,
                        walk=t - t0 + phase, lower=1.0, arriving=True, v=v)
        s -= ln
        prev = f
    return dict(x=pts[-1][0], d=pts[-1][1], facing=end_f, walk=None, lower=1.0, arriving=True)


def _door_in(t):
    """0..1 the door swung IN as he comes through (as door_open's push out, mirrored)."""
    t0, t1, _, _ = _arrive_times()
    if t < t0:
        return 0.0
    bar = (DOOR_HINGE - door_x()) / DOOR_W
    ang, clear = 0.0, None
    for k in range(int((min(t, t1) - t0) * 24) + 1):
        tt = t0 + k / 24.0
        w = robber_arrive(tt)
        if w.get('gone') or w['walk'] is None:
            continue
        if clear is None and ang > 0 and w['d'] > FRONT_D + 1.05:
            clear = tt
        if clear is None:
            palm_d = w['d'] + 0.5 * _push(w) + PALM_LEAD * (_push(w) > 0)
            u = (palm_d - FRONT_D) / (DOOR_W * bar)
            if u > 0:
                ang = max(ang, min(DOOR_MAX, math.degrees(math.asin(min(1.0, u)))))
    if clear is None and t >= t1:
        clear = t1
    if clear is not None:
        ang *= 1.0 - _ease_c((t - clear) / 1.2)
    return ang / 90.0


def door_open(t):
    """The shop door (its 'open': 0 shut, -1 swung out flat): pushed by his right palm, the leaf kept at his palm as he
    walks through (the push bar crosses his path BAR of the way from the hinge), held at most DOOR_MAX degrees; once he is
    clear of its swing the closer brings it back (1.2 s)."""
    if t < T['crazy']:
        return _door_in(t)
    bar = (DOOR_HINGE - door_x()) / DOOR_W
    ang, clear = 0.0, None
    for k in range(int((t - T['crazy']) * 24) + 1):
        tt = T['crazy'] + k / 24.0
        w = robber_walk(tt)
        if w.get('gone') or w['walk'] is None:
            continue
        if clear is None and ang > 0 and w['d'] < FRONT_D - 1.05:
            clear = tt                             # his back is past the leaf's free edge
        if clear is None:
            palm_d = w['d'] - 0.5 * _push(w) - PALM_LEAD * (_push(w) > 0)
            u = (FRONT_D - palm_d) / (DOOR_W * bar)
            if u > 0:
                ang = max(ang, min(DOOR_MAX, math.degrees(math.asin(min(1.0, u)))))
    if clear is not None:
        ang *= 1.0 - _ease_c((t - clear) / 1.2)
    return -ang / 90.0


def _ease_c(u):
    u = max(0.0, min(1.0, u))
    return u * u * (3 - 2 * u)


def _push(w):
    """0..1: his right hand up on the door from 0.7 m before it till his body is through."""
    if w.get('gone') or w['walk'] is None:
        return 0.0
    x = FRONT_D - w['d'] if w.get('arriving') else w['d'] - FRONT_D    # how far he still is from the doorway
    return _ease_c((0.75 - x) / 0.35) * (1.0 - _ease_c((-0.25 - x) / 0.3))


def robber_leaving(sp, t, st, yaw, w=None):
    """His pose from "That's crazy" on: the bag lowered to his side, then the walk (moves.gait), the bag arm hanging
    with a small swing, the right hand pushing the door. w: robber_arrive's for the walk in (his empty bag)."""
    import coplifting_cast as CAST
    import moves as MV
    V = _setup()['V']
    w = robber_walk(t) if w is None else w
    base = V.standing(sp)
    if w.get('gone'):
        return CAST.pose(sp, st['fill'], 'L', yaw)
    if w['walk'] is None:                          # lowering the bag from in front of him to his side
        j = CAST.pose(sp, st['fill'], 'L', yaw)
        end = _GR.at(T['crazy'] - 1e-3, T['grab'], T['crazy'])
        a, b = _GR.bag_hand(end), base['wrL']
        e = _ease_c(w['lower'])
        V.arm_to(j, 'L', tuple(q + (r - q) * e for q, r in zip(a, b)), 'down', 'fist')
        return j
    unit = 0.00152 * sp.get('height', 1.75) / 1.75
    g = MV.GAITS['walk']
    j = MV.gait(sp, w['walk'], 'walk', stride=w.get('v', WALK_V) / g['sps'] / unit)
    deg = V.snap(yaw)[0]
    # his LEFT hand carries the bag; the kit's straight-back drawing is its front drawing turned round, so there its
    # 'R' arm is his left (looked, chat 12: with 'L' the bag jumped to his right hand as the drawing went three-quarter
    # back -> back)
    bag, free = ('R', 'L') if V.VIEWS[deg] == 'back' else ('L', 'R')
    gl, hang = j['wr' + bag], base['wr' + bag]     # the bag arm: hangs heavy, a third of the gait's swing
    V.arm_to(j, bag, (hang[0] + (6.0 if bag == 'R' else -6.0), hang[1], hang[2] + (gl[2] - hang[2]) * 0.3),
             'down', 'fist')
    pw = _push(w)
    if pw > 0:                                     # the free palm forward onto the door's push bar
        r0 = j['wr' + free]
        tgt = (60.0 if free == 'R' else -60.0, 380.0, 300.0)
        V.arm_to(j, free, tuple(q + (r - q) * pw for q, r in zip(r0, tgt)), 'down', 'palm' if pw > 0.5 else 'fist')
    j['props'] = list(j.get('props', [])) + [CAST.PW.bag_prop(st['fill'], bag, face=abs(math.sin(math.radians(yaw))))]
    j['grip'] = set(j.get('grip', set())) | {bag}
    j.setdefault('hand', {})[bag] = 'fist'
    if V.VIEWS[deg] in ('back', 'three_back'):     # walking away: what reaches forward is behind his back
        for sd in 'LR':
            if j['wr' + sd][2] > j['sh' + sd][2] + 10:
                j['behind'] = set(j.get('behind', set())) | {sd}
    return j


# ---- the script on stand-in times (about 2.6 words a second, 0.45 s between lines; Sam's takes replace them).
# who: c1 officer 1, c2 officer 2, m the manager. Words exactly as Sam's brief (notes' checklist rows 17-48).
# Sam's takes, 17 Dec (sounds/coplifting/NAME.m4a): who, the words as Sam said them (speech-to-text heard), the take.
# Two lines differ from the brief: C1_1 has no "uh" and asks it; C1_8 says "we want you to know that we think it".
_SCRIPT = [
    ('c1', 'Hey, we heard there was a shoplifting?', 'C1_1'), ('m', 'Four hours ago.', 'M_1'),
    ('c2', "That's nuts.", 'C2_1'), ('c1', 'Tell us about it.', 'C1_2'), ('m', "It's the usual guy.", 'M_2'),
    ('c1', 'What guy?', 'C1_3'), ('c2', 'Yeah, what guy?', 'C2_3'), ('m', 'The one I call you about every day.', 'M_3'),
    # Sam, 8 Dec ("The joke lands too late"): from "Every day?" to "Every day for months." cut; kept whole, with their
    # acting, in reserve/coplifting (README.md there says how to put a scene back)
    ('m', "Oh look, he's back.", 'M_4'),
    ('c2', 'You got any, like, CCTV of this guy?', 'C2_4'), ('m', 'Yeah. Send it to you daily.', 'M_5'),
    ('c1', 'Damn, you should, like, show that to someone.', 'C1_4'), ('c2', 'Could help.', 'C2_5'),
    ('c1', 'Help someone find him.', 'C1_5'),
    ('c2', 'Someone should definitely stop this guy.', 'C2_6'), ('m', "He's literally right there.", 'M_6'),
    ('c1', 'Like, right behind us?', 'C1_6'), ('c2', "That's crazy.", 'C2_7'), ('c1', 'So crazy.', 'C1_7'),
    ('c2', 'God, it is a scourge, you know. An absolute scourge.', 'C2_8'),
    ('c1', 'We hate that this is happening to you and we want you to know that we think it totally sucks.', 'C1_8'),
    ('c2', 'Big sucks.', 'C2_9'),
]
ROWS = list(range(17, 25)) + list(range(35, 49))   # each line's brief row (rows 25-34 in reserve since 8 Dec)
SOUNDS = os.path.join(os.path.dirname(HERE), 'sounds', 'coplifting')
import takes as _TK            # noqa: E402
try:
    LINES = _TK.timed_lines(SOUNDS, [(str(i),) + ln for i, ln in enumerate(_SCRIPT)], {'0': 0.6}, draft_wps=2.6)
except Exception as _e:        # no sound tools: the stand-in clock, so a drawing still draws
    print(f'coplifting: takes not read ({_e}); stand-in clock', file=sys.stderr)
    LINES = _TK.timed_lines(SOUNDS, [(str(i),) + ln[:2] + (None,) for i, ln in enumerate(_SCRIPT)], {'0': 0.6})
import audiokit as _AK         # noqa: E402
for _ln in LINES:              # the talking stretches and length the subtitles time by
    _ln['_dur'] = _ln['end'] - _ln['start']
    _ln['_stretches'] = _AK.pauses(_ln['_voice'], 0.18) if _ln.get('_voice') is not None else [(0.0, _ln['_dur'])]
DUR = round(LINES[-1]['end'] + 1.2, 2)
# the 19 shots (notes' shot table): a cut every time the other side of the counter speaks; side B (the officers) on
# the officers' lines, side A (the manager) on hers. Shot n starts 0.2 s before its first line.
SHOT_VIEW = {}
SHOTS = []
for _i, ln in enumerate(LINES):
    _v = 'side_a' if ln['who'] == 'm' else 'side_b'
    if not SHOTS or SHOT_VIEW[SHOTS[-1][0]] != _v:
        _n = str(len(SHOTS) + 1)
        SHOT_VIEW[_n] = _v
        _st = 0.0 if not SHOTS else max(0.0, ln['start'] - 0.2)
        if SHOTS:
            SHOTS[-1] = (SHOTS[-1][0], SHOTS[-1][1], _st)
        SHOTS.append((_n, _st, DUR))
assert len(SHOTS) == 11, len(SHOTS)       # 19 till Sam's cut (8 Dec)
# beats (the board's key moments): "he's back", the robber at the fridge, "He's right there", he stops, he leaves
_L = {r: ln for r, ln in zip(ROWS, LINES)}           # by the brief's row, so a cut never renumbers the beats
T = {'back': _L[35]['start'] + 0.3, 'grab': _L[36]['start'] + 0.5, 'there': _L[42]['start'],
     'crazy': _L[44]['end'], 'out': _L[47]['start']}
# Sam, 8 Dec: "The robber should be walking down the street and into the shop on 'That's nuts'" and "On 'what guy' he
# comes through the door": he is on the street, seen through the glass, from "That's nuts"; his body crosses the
# doorway on officer 1's "What guy?"; he walks on to the fridge (robber_arrive)
T['in'] = _L[19]['start']
T['door_in'] = _L[22]['start'] + 0.3
# Sam, 8 Dec: "I'd like that fridge to be at least 40% empty by the time he leaves. It's fine to imply that more was
# taken whilst we are facing the other way": products go during camera A's shots while he grabs (coplifting_grab.OFF)
_GR.plan_offscreen([(a, b) for n, a, b in SHOTS if SHOT_VIEW[n] == 'side_a' and a < T['crazy'] and b > T['grab']])
SHOT_CAST = {n: (['manager'] if v == 'side_a' else ['officer1', 'officer2']) for n, v in SHOT_VIEW.items()}
for _n, _a, _b in SHOTS:                     # camera B from his walk in along the street (Sam, 8 Dec) to the end
    if SHOT_VIEW[_n] == 'side_b' and _b > T['in']:
        SHOT_CAST[_n] = SHOT_CAST[_n] + ['robber']
# Rule 38: who must face the lens in each shot (posecheck's front-on check; a mark is a word of the drawn name): the
# manager in camera A, both officers in camera B. The robber (side-on at the fridge, then walking out) and the
# employee (her back to us, working) are not marked: their turn is the staging.
SHOT_MARKS = {n: (['manager'] if v == 'side_a' else ['officer 1', 'officer 2']) for n, v in SHOT_VIEW.items()}
DOOR = (1.75, 1.35, 0.0)          # just inside the door, facing out to the street


# The employee's round behind the manager (Sam, 7 Dec, on the board: "the employee never moves"): her places at the
# back counter, each in camera A, back to the shop floor; chat 8: her work at each (coplifting_work.ROUND).
def employee_at(t):
    """(x, depth, facing) of the employee at t (coplifting_work.at: walking side-on between her places)."""
    st = _WK.at(t)
    return (st['x'], st['d'], st['facing'])


def shot_of(t):
    return next((s[0] for s in SHOTS if s[1] <= t < s[2]), SHOTS[-1][0])


def stand_at(t):
    """Where everyone stands at t (the board's positions; the moves stage replaces the robber's slide with his walk):
    the robber comes back at "Oh look, he's back", fills his bag at the fridge, stops after "That's crazy" and walks
    out of the door during the last lines."""
    out = {w: STAND[w] for w in ('manager', 'officer1', 'officer2')}
    out['employee'] = employee_at(t)
    if t < T['grab']:                               # Sam, 8 Dec: walking in from the street (robber_arrive)
        w = robber_arrive(t)
        if not w.get('gone'):
            out['robber'] = (w['x'], w['d'], w['facing'])
    elif t >= T['grab']:
        if t < T['crazy']:                          # chat 15: at the spot in front of what he takes (or stepping)
            out['robber'] = (_GR.X_AT, _GR.spot(t, T['grab'], T['crazy'])[0], STAND['robber'][2])
        else:
            w = robber_walk(t)                      # chat 12: his walk out (robber_walk), through the door
            if not w.get('gone'):
                out['robber'] = (w['x'], w['d'], w['facing'])
    return out


def picture(t):
    """The frame at t without captions: the shot's view with whoever is in it, acting (story/coplifting-moves.txt)."""
    view = SHOT_VIEW[shot_of(t)]
    st = stand_at(t)
    img = frame(view, {w: p for w, p in st.items() if w in IN_VIEW[view]}, t)
    # rule 43, built in (autolook): where each speaker must look, from THIS camera, logged for the eye check
    import autolook
    autolook.log_frame(t, view, st, LOOKS_AT, cam_xd, DRAWN, IN_VIEW[view])
    return img


# Who looks at whom (the acting list: the officers face the manager, she faces them). Where someone looks away on
# purpose (her eyes go to the robber on "Oh look, he's back") it is listed in LOOK_AWAY with the reason.
LOOKS_AT = {'officer1': ['manager'], 'officer2': ['manager'], 'manager': ['officer1', 'officer2']}
LOOK_AWAY = []
frame_at = picture


# ================================================================================================ the acting
# The moves kit (source/acting.py) reads story/coplifting-moves.txt: one block per acting-list row (rule 74) and per
# person in its shot. Its "shots" are the ROWS: each line of the script is a stretch of the film (r17 .. r48, the brief's
# row numbers, as the acting list in notes/coplifting.md), from just before the line to just before the next; the cuts
# stay SHOTS. Stand-in timing until Sam records: the words spread over each line by their length (word_at).
import figure as F         # noqa: E402
import mouths              # noqa: E402

WHO = {'c1': 'officer1', 'c2': 'officer2', 'm': 'manager'}
ACT_ID = [f'r{r}' for r in ROWS]            # each line's brief row (ROWS: a cut line keeps no row)
ACT_SPAN = {}
for _i, _ln in enumerate(LINES):
    _a = 0.0 if _i == 0 else max(0.0, _ln['start'] - 0.2)
    if _i:
        ACT_SPAN[ACT_ID[_i - 1]] = (ACT_SPAN[ACT_ID[_i - 1]][0], _a)
    ACT_SPAN[ACT_ID[_i]] = (_a, DUR)
for _n, _ln in enumerate(LINES, 1):         # beats: sN a line's start, eN its end (any block may time from them)
    T[f's{_n}'], T[f'e{_n}'] = _ln['start'], _ln['end']


def act_of(t):
    return next((k for k in ACT_ID if ACT_SPAN[k][0] <= t < ACT_SPAN[k][1]), ACT_ID[-1])


def word_at(n, words, k=1):
    """When line n (1-32) reaches `words` (the k-th time) on the stand-in timing: the words spread over the line by
    their length, as the lips are; Sam's takes replace this."""
    ln = LINES[n - 1]                      # Sam's takes: the heard time of each word
    ws = [(w0, re.sub(r"[^a-z']", '', w.lower())) for w0, _, w in ln['words']]
    want = [re.sub(r"[^a-z']", '', w.lower()) for w in words.replace('…', ' ').split()]
    seen = 0
    for i in range(len(ws)):
        if [x for _, x in ws[i:i + len(want)]] == want:
            seen += 1
            if seen == k:
                return ws[i][0]
    raise KeyError(f'line {n} has no {words!r}')


import words as _WD            # noqa: E402
TRACK = {w: sorted((a, b, sh) for ln in LINES if ln['who'] == c
                   for a, b, sh in _WD.track([(x, y, wd) for x, y, wd in ln['words']]))
         for c, w in WHO.items()}
# Rule 74: each speaker's head tilts and nods on their own lines (headlife), from the STAND-IN syllables until Sam's
# takes give the loudness (as patriots5.head_life); laid on the head by views (sp['head_life'], face_sp), on top of
# the moves file's nods and shakes. Keyed by the script's speaker codes (LINES' 'who'), as pre-flight reads it.
HEAD_LIFE = {}


def head_life(code):
    if code not in HEAD_LIFE:
        import headlife
        fps = headlife.FPS
        env = np.zeros(int(DUR * fps) + 2)
        for a, b, sh in TRACK.get(WHO[code], ()):
            if sh != 'rest':
                env[int(a * fps):int(b * fps) + 1] = 0.6
        HEAD_LIFE[code] = headlife.HeadLife(env, 0.0, fps=fps, seed=53 + len(HEAD_LIFE))
    return HEAD_LIFE[code]


for _c in WHO:                       # filled at load, so the checks see it
    head_life(_c)
_CODE = {w: c for c, w in WHO.items()}
BLINKS = {w: F.blinks(seed, 0.5, DUR, talking=True) for w, seed in
          (('manager', 23), ('officer1', 29), ('officer2', 31), ('employee', 37), ('robber', 41))}


def face_sp(shot, who, t, mood, shades=None):
    """The moves kit's seam: who's build, lips on their own lines, blinks; the face's feeling is laid over it by the
    kit (the passed set); the eyes go where the block's focus keys say."""
    d = dict(_setup()['P'][who])
    d['look'] = 0.0
    shape = mouths.at(TRACK.get(who, []), t)
    d['mouth'] = 'set' if shape == 'rest' else 'v:' + shape
    d['blink'] = F.blinking(t, BLINKS[who])
    if who in _CODE:
        d['head_life'] = HEAD_LIFE[_CODE[who]]
    return d


def screen_s(shot, who, t):
    """views.person's scale for who in the row's shot (the moves kit sizes head moves from it)."""
    view = SHOT_VIEW[shot_of(ACT_SPAN[shot][0] + 0.01)]
    x, d, _ = stand_at(ACT_SPAN[shot][0] + 0.01).get(who, STAND.get(who, (0.0, 3.0, 0.0)))
    L = _setup()['PL'].LevelCam.of(_setup()['D'], view)
    return L.ppm(cam_xd(view, x, d)[1]) * 0.00152


DRAWN = {}
_MOVES = {}


def _acting_side():
    """Coplifting's side of the kit: stand-in timing; everyone standing where stand_at puts them (the film places
    them; marks unused); head moves sized from each camera's distance."""
    import coplifting as M
    return dict(
        module=M, T=M.T, word_at=M.word_at, line_end=lambda n: M.LINES[n - 1]['end'],
        line_start=lambda n: M.LINES[n - 1]['start'], span=lambda shot: M.ACT_SPAN[shot],
        ground=lambda on, x, d: None, props={}, extras={}, seats={},
        sp=M.face_sp, mark=lambda shot, who: None, people=set(), acting_list='notes/coplifting.md', hooks={},
        stands_in={}, screen_s=M.screen_s, shot_names=M.ACT_ID,
        deadpan=dict(face=0.5, listen=0.0, talk=0.6))   # Sam 10 Dec: faces 'too much' (acting.deadpan)


import acting as _AC       # noqa: E402  the kit holds no film: each film hands it its own side
_AC.register(FILM, _acting_side)


def state(who, t):
    """(sp, joints, head yaw) for who at t from the moves file, or None when the row has no block for them (the
    employee's work and the robber's grabbing come in their own blocks later: drawn standing till then)."""
    if not _MOVES:
        _MOVES.update(desc=_AC.load(FILM), film=_AC.film_side(FILM))
    m = _MOVES
    row = act_of(t)
    key = _AC.block_key(row, who, m['desc']['shots'])
    if key not in m['desc']['shots'] or m['desc']['shots'][key]['who'] != who:
        return None
    sp, _, _, j, hy = _AC.person(m['desc'], m['film'], key, t)
    return sp, j, hy


def stills(out_dir):
    os.makedirs(out_dir, exist_ok=True)
    out = []
    for v in IN_VIEW:
        p = os.path.join(out_dir, f'still-{v}.jpg')
        frame(v).save(p, quality=88)
        out.append(p)
        print(p)
    return out


import subtitles as SUB  # noqa: E402
PIECE_FIX = {}


def caption_at(t):
    """The subtitle at t (rule 62): the script's words on the stand-in times, until Sam's takes arrive."""
    return SUB.caption_at(LINES, t, PIECE_FIX)


def overlay(img, t):
    c = caption_at(t)
    if c:
        SUB.draw(img, c)                            # the kit's look (rule 62), on last so wording never re-renders
    return img


def soundtrack(stems=False):
    import audiokit as AK
    n = int(DUR * AK.SR) + 1
    voice = np.zeros(n)
    for ln in LINES:
        if ln['_voice'] is None:
            continue
        i = int(ln['start'] * AK.SR)
        seg = ln['_voice'][:max(0, n - i)]
        voice[i:i + len(seg)] += seg
    mix, g = AK.master(voice, n)
    return mix


if __name__ == '__main__':
    if sys.argv[1:2] == ['stills']:
        stills(sys.argv[2])
    elif sys.argv[1:2] == ['final']:   # the animatic (--small) and the final: the engine, as every film does; silent
        import audiokit as AK          # until Sam's takes arrive (stand-in timing)
        import film_engine as E
        a = sys.argv[1:]
        small = '--small' in a
        E.render(FILM, a[1], size=(540, 960) if small else (1080, 1920), ss=1 if small else 2, fps=12, dur=DUR,
                 picture=picture, overlay=overlay, shot_of=shot_of,
                 sound=soundtrack, write_wav=AK.write_wav,
                 set_ss=lambda v: setattr(_setup()['B'], 'SS', v), crf=26 if small else 20, reuse='--reuse' in a,
                 redo=tuple(a[a.index('--redo') + 1].split(',')) if '--redo' in a else (),
                 span=(float(a[a.index('--span') + 1]), float(a[a.index('--span') + 2])) if '--span' in a else None,
                 stamp=False if '--nostamp' in a else None)
    else:
        print(__doc__)
