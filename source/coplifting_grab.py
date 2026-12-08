#!/usr/bin/env python3
"""MAP  The robber's grabbing at the fridge (Coplifting, chat 7, 7 Dec; Sam's brief row 14: "the robber grabs
sandwiches, drink bottles, baguettes, salad boxes out of the product fridge and dumps them into a bag for life").

He stands side-on to camera B (STAND['robber'], facing the fridge), the bag for life in his near (left) hand, held
up in front of his belly so its mouth is open; his far (right) hand reaches into the fridge, closes on one product,
carries it to the bag and lets it go. The product leaves its shelf the moment his hand closes on it (the chiller's
`gone`; a baguette leaves its basket one loaf at a time), rides in his fist, and the bag fills a step at each drop.
The low shelf (salads) is past his arm standing: he bends forward from the hips for it (the touching tool refuses a
stretched arm, so the bend is real, not a long arm).

  GRABS ............. what he takes, in order (chiller index; a baguette: BAG_LOAF + basket * 10 + loaf)
  CYCLE, PHASES ..... one grab's timing: reach, close, carry, drop
  at(t) ............. what is happening at t: gone (taken so far), held product, phase, the bag's fill, the lean
  chiller_gone(t) ... the chiller's `gone` words at t (every view sees the same emptying shelves)
  pose(sp, t, placed, item_pt, item_depth) .. his joints at t: bag hand up, reaching hand on its way or on the product
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from places_shop import LOAF_GONE as BAG_LOAF, BACK_GONE   # a loaf: BAG_LOAF + basket * 10 + loaf; behind: BACK_GONE +
# What he takes, in order: built and checked by plan_grabs() (each must show on screen at that moment and be within
# his reach: Sam, 7 Dec: "the bottle that he picks up just suddenly appears in his hand. It's not one of the objects
# that's before him"). (chiller index, lean forward in degrees for its shelf.)
GRABS = [(49, 0.0, 2.45), (35, 0.0, 2.45), (21, 6.0, 2.45), (50, 0.0, 2.45), (1264, 8.0, 2.45), (22, 6.0, 2.45),
         (51, 0.0, 2.45), (42, 0.0, 3.1), (31, 0.0, 3.1), (1254, 8.0, 3.1), (18, 6.0, 3.1), (43, 0.0, 3.1),
         (30, 0.0, 3.1), (44, 0.0, 2.95), (32, 0.0, 2.95), (46, 0.0, 2.95), (19, 6.0, 2.95), (45, 0.0, 2.95)]
# (chat 15) (chiller index, lean forward in degrees, the spot's depth where he stands): sweep() judged every product
# from 8 spots with every check (31 of 70 pass from in front of them; 5 did from his one spot); plan_spots(order
# 2.45, 3.1, 2.95: the far end, the near end, then a small shuffle back to where the walk out starts); then judged
# every 48th of a second: loaves 1262 and 1253 grazed a basket divider / the shelf above, swapped for 30 and 46
WANT = [46, 33, BAG_LOAF + 264, 45, 21, 32, BAG_LOAF + 263, 44, 35, BAG_LOAF + 262, 47, 31, 20, 43, 34,
        BAG_LOAF + 254, 42, 30, BAG_LOAF + 253, 19, 41, 29, BAG_LOAF + 252, 22, 40, 28, BAG_LOAF + 261, 49, 36,
        BAG_LOAF + 260, 18, 39, 50, BAG_LOAF + 251, 48, 37, BAG_LOAF + 250, 51]   # front slots: each take empties one (taken)
LEAN = {'drink': 0.0, 'sandwich': 0.0, 'baguette': 8.0, 'salad': 6.0, 'water': 6.0}
# (chat 14, the solid room: at 14 + LUNGE degrees his head went into the fridge's front for the low shelves; the knee
#  dip does the lowering, the hips tip less)
RISE = {'baguette': 0.07}   # m: the elbow this far above the hand: a loaf lies low in its basket, behind the
#                             basket's front lip, so the hand comes over the lip and down onto it (chat 15)
LOAF_LIFT = 0.10  # m: a loaf comes up this far as it comes out over its basket's lip (chat 15)
LOAF_OUT = 0.06   # m: ... to this far in front of the fridge's front, before it heads down to the bag
LOAF_TOP = 0.03   # m: a loaf's grip point above its middle (its top: chat 15)
APPROACH = 0.17    # m: the reach passes this far in front of the product, at its height, before going in (chat 14)
LIFT_SHARE = 0.5   # chat 15: the reach first lifts the hand to the shelf's height close to his body (this share
LIFT_FWD = 0.3     # of the way to the point in front of it, this share forward), then thrusts it in level
SPLIT = 0.6        # the share of the reach spent getting there
GRIP_HIGH = 0.25   # his fist closes this share of the product's height above its middle
POLE = 'out'       # the reaching elbow (views.arm_to): out to the side, so the forearm comes in level over the shelf's edge
# chat 11 (looked: at 38 degrees from the hips his head left the picture's left edge on the low shelf, and the folded
# body read as a bent tube): the low shelf is reached by bending the KNEES. DIP: the body drops this much (person
# units, 928 = his height to the soles; the feet stay on the floor, the knees bend: views' `bob`), on the same
# curve as the lean; the hips tip only LEAN.
DIP = {'salad': 190.0, 'water': 190.0}
BACK_LUNGE = 0.0                  # (chat 10: a whole slot is taken at once, so no reach to the one behind)
MAX_BEND = 42.0                   # degrees from the hips at most (only the low salad shelf needs it)
LUNGE = 4.0                       # every reach throws his weight in a little (Sam: "really forceful grabbing");
# chat 10, Sam 7 Dec: "he's leaning far too forward with his head": 18 tipped him 18-26 degrees at every eye-level
# shelf, his head a head-width over the shelf; the force now comes from the snap and the shove, not the lean
# One grab, pacey (Sam, 7 Dec: "make the movements more pacey, like a robber who's shoving everything into his
# bags"): a snap reach, a short grip, a yank back over the bag, a shove down into it with the flat hand, out again.
CYCLE = 0.85                      # (was 0.8: on the new wall 20 products pass the plan, 20 x 0.85 fills the stretch)
REACH, GRIP, YANK, SHOVE = 0.2, 0.27, 0.47, 0.63      # the end of each phase (s into the grab); out until CYCLE
FILL0, FILL_STEP = 0.2, 0.04      # the bag's fill when he comes in, and per product
BAG_HAND = (-80.0, 330.0, 95.0)   # his left fist, torso frame (x across, y down, z forward): the bag up in front
ABOVE = (-45.0, 395.0, 105.0)     # his right fist just over the bag's mouth (the rim is 134 units below the left fist)
INTO = (-45.0, 478.0, 98.0)       # the flat hand shoved down into the mouth: the product goes in behind the bag's front
BAG_SIDE = (-95.0, 400.0, 0.0)    # the bag hand when he bends: down at his side, clear of the low shelf
JOLT = 22.0                       # the bag hand dips this much as he shoves (the push has weight)


def level_pole(j, side, target, lean=0.0, shape='fist', rise=0.0):
    """Chat 15 (the solid room: his forearm went 2-4 cm into the shelf the product stood on, whichever preset elbow
    way was tried; the shelves are 24 cm apart and his shoulder is level with the sandwich shelf). How a person really
    takes a thing off a shelf at chest height: the forearm comes in LEVEL through the gap, the elbow out to the side
    at the hand's height, outside the fridge. Returns the pole (views.arm_to's elbow way, as for the right arm) that
    puts his elbow on the arm's circle at the hand's height in the room (the torso's `lean` taken off), the outward
    one of the two; where no elbow is that high, the highest it can be. `rise` (person units): the elbow this much
    above the hand (a loaf in a basket is taken from above, over the basket's front lip)."""
    import views as V
    sg = -1 if side == 'L' else 1
    S = j['sh' + side]
    l1, l2 = V.F.UPPER * 0.98, V.F.FORE * 0.98 + V.F.HAND.get(shape, 14)
    d = V._sub(target, S)
    dist = math.sqrt(V._dot(d, d)) or 1e-6
    dist = min(max(dist, abs(l1 - l2) + 1e-3), l1 + l2 - 1e-3)
    n = V._unit(d)
    along = (l1 * l1 - l2 * l2 + dist * dist) / (2 * dist)
    h = math.sqrt(max(0.0, l1 * l1 - along * along))
    C = V._add(S, V._mul(n, along))
    a = math.radians(lean)
    wu = (0.0, -math.cos(a), -math.sin(a))             # the room's up, in the torso's frame (y down, z forward)
    u = V._sub(wu, V._mul(n, V._dot(wu, n)))
    u = V._unit(u) if V._dot(u, u) > 1e-9 else V._unit((n[1], -n[0], 0.0))
    v = (n[1] * u[2] - n[2] * u[1], n[2] * u[0] - n[0] * u[2], n[0] * u[1] - n[1] * u[0])
    T = V._add(S, V._mul(n, dist))
    K = V._dot(V._sub(C, T), wu) - rise                # the elbow's height over (the hand + rise) on the circle:
    A = h * V._dot(u, wu)                               # K + A cos th (v is level: no sin term)
    c = max(-1.0, min(1.0, -K / A)) if abs(A) > 1e-9 else 1.0
    th = math.acos(c)                                   # two elbows at that height: +th and -th; the outward one
    Es = [V._add(C, V._add(V._mul(u, h * math.cos(x)), V._mul(v, h * math.sin(x)))) for x in (th, -th)]
    # never folded in across his chest (the figure guard refuses it); of two outside the shoulder, the further back
    E = max(Es, key=lambda e: (sg * (e[0] - S[0]) > 0, -e[2]))
    pv = V._unit(V._sub(E, C))
    return (sg * pv[0], pv[1], pv[2])


def _ease(u):
    u = max(0.0, min(1.0, u))
    return u * u * (3 - 2 * u)


def _snap(u):
    """Fast out, hard stop (a grab, not a reach for a cup)."""
    u = max(0.0, min(1.0, u))
    return 1 - (1 - u) ** 3


def kind_of(g):
    import places_shop as S
    g = g - BACK_GONE if g >= BACK_GONE else g
    if g >= BAG_LOAF:
        return 'baguette'
    return next(k for (_, _, _, _, k, i) in S._chiller_slots(1.6, 0.5) if i == g)


# ---- where he stands (chat 15): each grab is taken from in front of its product. With every check of the solid room
# only 5 of 70 products passed from one spot (31 out of reach, 17 too far round to look at, 15 his forearm on a shelf
# edge), so he works along the fridge: a few spots (depths on the plan, x and facing as STAND), a sidestep between
# them (coplifting.frame draws it with stepup: each sole a room point, planted, the lifted foot arcing over the floor).
HOME_D = 2.95                     # m: the spot of his LAST grab: where the walk out starts (coplifting.STAND)
X_AT = 1.45                       # m: his plan x at every spot (0.3 m from the fridge's front, as chat 9 placed him)
STEP = 0.7                        # s: one sidestep (lead foot 0-0.5 of it, trailing foot 0.5-1)
STEP_MAX = 0.4                    # m: the most one sidestep covers (feet 0.2 apart: 0.6 apart at its widest)


def _d(i):
    return GRABS[i][2] if len(GRABS[i]) > 2 else HOME_D


def plan_time(t0, t1):
    """[('step', start, d_from, d_to) or ('grab', start, i)] between t0 and t1: grabs one after another, a sidestep
    (STEP; two if the move is longer than STEP_MAX) whenever the next grab's spot differs; nothing starts that cannot
    finish before t1."""
    out, t, d = [], t0, (_d(0) if GRABS else HOME_D)
    for i in range(len(GRABS)):
        nd = _d(i)
        n = 0 if abs(nd - d) < 1e-6 else int(math.ceil(abs(nd - d) / STEP_MAX - 1e-9))
        if t + n * STEP + CYCLE > t1 + 1e-6:
            break
        for k in range(n):
            a, b = d + (nd - d) * k / n, d + (nd - d) * (k + 1) / n
            out.append(('step', t, a, b))
            t += STEP
        d = nd
        out.append(('grab', t, i))
        t += CYCLE
    return out


def times(t0, t1):
    """The start of each grab between t0 (he starts) and t1 (he stops)."""
    return [e[1] for e in plan_time(t0, t1) if e[0] == 'grab']


def spot(t, t0, t1):
    """Where he stands at t: (d, None) on a spot, or (d, (d_from, d_to, u)) part way through a sidestep (u 0-1).
    Before the first grab: its spot; after the last: the last one's spot (HOME_D, where the walk out starts)."""
    plan = plan_time(t0, t1)
    d = _d(0) if GRABS else HOME_D
    for e in plan:
        if e[1] > t:
            break
        if e[0] == 'step':
            if t < e[1] + STEP:
                u = (t - e[1]) / STEP
                return e[2] + (e[3] - e[2]) * _ease(u), (e[2], e[3], u)
            d = e[3]
        else:
            d = _d(e[2])
    return d, None


def taken(g):
    """What one grab takes off the shelf: ONE product (chat 14, Sam 8 Dec: "The drink he picks up is two drinks
    overlaid on one another": chat 10 took the front one with its twin behind, both in his fist, so the slot emptied).
    The fridge is now stocked one deep (its places line: deep 1), so the one product empties its slot to the pale back
    wall and the eye sees it go. A loaf: that one loaf."""
    return [g]


def at(t, t0, t1):
    """What is happening at t: dict(gone=[...], held=grab or None, pushed (held under his flat hand), i=the grab under
    way (or None), u=seconds into it, fill=the bag, lean=degrees, jolt=0..1, bob=the knee dip in person units)."""
    starts = times(t0, t1)
    gone, held, cur, u, fill, lean, pushed, jolt, bob = [], None, None, 0.0, FILL0, 0.0, False, 0.0, 0.0
    for tc, gs in OFF:                         # taken while camera A was on screen
        if t >= tc:
            gone += gs
    for i, s in enumerate(starts):
        g, ln = GRABS[i][:2]
        if t < s:
            break
        u = t - s
        if u >= REACH + 0.03:                  # his hand closes on it: off the shelf
            gone += taken(g)
        if u >= SHOVE:                         # shoved in: in the bag
            fill += FILL_STEP
        if u < CYCLE or i == len(starts) - 1:
            cur = i
            if REACH + 0.03 <= u < SHOVE:
                held = g
                pushed = u >= YANK
            full = min(MAX_BEND, ln + LUNGE)
            w = _snap(u / REACH) if u < GRIP else 1 - _ease((u - GRIP) / (YANK - GRIP))
            lean, bob = full * w, DIP.get(kind_of(g), 0.0) * w
            if YANK <= u < CYCLE:
                jolt = math.sin(math.pi * min(1.0, (u - YANK) / (CYCLE - YANK)))
    return dict(gone=gone, held=held, pushed=pushed, i=cur, u=u, fill=min(1.0, fill), lean=lean, jolt=jolt, bob=bob)


def chiller_gone(state):
    return ' '.join(str(g) for g in state['gone'])


def hand(state):
    """The reaching hand: ('item', amount from INTO to the product, shape) or ('at', point, shape)."""
    if state['i'] is None:
        return 'at', INTO, 'fist'
    u = state['u']
    if u < REACH:
        return 'item', _snap(u / REACH), 'fist'
    if u < GRIP:
        return 'item', 1.0, 'fist'
    if u < YANK:
        return 'from', _ease((u - GRIP) / (YANK - GRIP)), 'fist'
    if u < SHOVE:
        w = _snap((u - YANK) / (SHOVE - YANK))
        return 'at', tuple(a + (b - a) * w for a, b in zip(ABOVE, INTO)), 'palm'
    if state['i'] == len(GRABS) - 1:
        return 'at', INTO, 'palm'
    return 'at', INTO, 'palm'


def bag_hand(state):
    """His left fist: up in front (the bag open) standing; down at his side as he bends for the low shelf; a dip as
    he shoves."""
    i = state['i']
    full = min(MAX_BEND, GRABS[i][1] + LUNGE) if i is not None else 0
    w = min(1.0, state['lean'] / full) if full and GRABS[i][1] > 0 else 0.0
    x, y, z = tuple(a + (b - a) * w for a, b in zip(BAG_HAND, BAG_SIDE))
    return x, y + JOLT * state['jolt'], z


class _Flat:
    """Draws a basket loaf in a person's own units: the shop kit's _baguette, lying across his hand."""
    def __init__(self, cx, cy, k):
        self.cx, self.cy, self.k = cx, cy, k
        self.L = self

    def ppm(self, cd):
        return self.k

    def cam_d(self, x, d):
        return 1.0

    def P(self, x, zz, d):
        return self.cx + x * self.k, self.cy - zz * self.k

    def W(self, u, v, z):
        return u, z, v


def card_prop(g, under_palm=False, side='R'):
    """The product he carries, drawn exactly as it stood on the shelf (the chiller's own picture of it, the same
    colour): in his fist by its middle, or under his flat hand as he shoves it down. Drawn before the bag, so the
    bag's front covers what is inside its mouth."""
    import places_shop as S
    import views as V
    k = 1.0 / V.M_PER_UNIT
    kind_ = kind_of(g)
    back = g >= BACK_GONE
    idx = g - BACK_GONE if back else g
    h = S.CARD_H[kind_] if g < BAG_LOAF or back else 0.07

    def draw(p, j2):
        wx, wy = j2['wr' + side]
        ex, ey = j2['el' + side]
        n = math.hypot(wx - ex, wy - ey) or 1.0
        off = 30 if under_palm else 22
        hx, hy = wx + (wx - ex) / n * off, wy + (wy - ey) / n * off
        foot = hy + h * k * (1.0 if under_palm else 0.5)
        if idx >= BAG_LOAF:                   # a wrapped loaf from the basket, lying across his hand
            f = _Flat(hx, foot, k)
            S._baguette(p, f, f, -0.17, 0.17, 0.0, 0.0, idx - BAG_LOAF + 100 * 0)
        else:                                 # one product in his fist (chat 14: one per hand)
            S._card(p, kind_, hx, foot, k, idx)
    draw.side = side
    return draw


def plan_grabs(view='side_b'):
    """Build GRABS from WANT, keeping only products he can reach (the touching tool, at the moment his hand closes)
    and that the eye sees go. Chat 11 (Sam, 7 Dec: "use the glow tool ... or the colour-seeing tool ... to see and
    understand our complicated shots, first time"): at the end of the yank (his hand back over the bag) the product's
    OWN picture is the change its take makes in the empty room (nobody drawn); what shows is the change it makes with
    everyone drawn; a take counts only when at least SHARE of its own picture shows. (Chat 10 counted changed dots, so a
    slot half behind his head or the bag passed on a sliver.) Whether a seen take is big enough on a phone is Sam's
    call (Sam, 7 Dec: "I will decide if it is too small for a phone"), not this test's. Prints each verdict; returns
    the list."""
    import numpy as np
    import coplifting as C
    import touching as TC
    keep, real = [], C._GR.chiller_gone
    t0, t1 = C.T['grab'], C.T['crazy']
    off = list(OFF)
    OFF[:] = []                                   # (planned afterwards from what he leaves: plan_offscreen)
    n = int((t1 - t0) // CYCLE)

    def look(stand, gone, tl):
        C._GR.chiller_gone = lambda s_: ' '.join(str(x) for x in gone)
        try:
            return np.asarray(C.frame(view, stand, tl).convert('RGB')).astype(int)
        finally:
            C._GR.chiller_gone = real

    for g in WANT + [x for x in _all_items() if x not in WANT]:
        if len(keep) >= n:
            break
        trial = keep + [(g, LEAN[kind_of(g)] + (BACK_LUNGE if g >= BACK_GONE else 0.0))]
        GRABS[:] = trial
        ts = t0 + (len(trial) - 1) * CYCLE
        try:
            C.picture(ts + REACH + 0.01)
        except TC.TouchFault as e:
            print(f'  {g} ({kind_of(g)}): out of reach: {e}')
            continue
        except Exception as e:                    # the figure guard refuses the pose (chat 14: an arm it cannot draw)
            print(f'  {g} ({kind_of(g)}): refused by the figure check: {str(e)[:120]}')
            continue
        try:
            why = _solid_faults(g, ts)
        except Exception as e:                    # a frame of the grab the figure guard refuses
            why = f'refused by the figure check: {str(e)[:120]}'
        if not why:
            pass                                  # chat 14: the solid room at the reach (Sam, 8 Dec: "He clips
        if why:                                   # through the fridge right hand door to take a sandwich, and does
            print(f'  {g} ({kind_of(g)}): {why}')  # not change where he is looking")
            continue
        tl = ts + YANK                            # his hand back over the bag, the product in his fist
        before = at(ts, t0, t1)['gone']           # the shelf just before this take
        stand = {w: p for w, p in C.stand_at(tl).items() if w in C.IN_VIEW[view]}
        own = (np.abs(look({}, before, tl) - look({}, before + taken(g), tl)).sum(2) > 30)
        seen = own & (np.abs(look(stand, before, tl) - look(stand, before + taken(g), tl)).sum(2) > 30)
        share = seen.sum() / own.sum() if own.any() else 0.0
        if share < SHARE:
            print(f'  {g} ({kind_of(g)}): hidden ({share:.0%} of its {int(own.sum())} dots show)')
            continue
        print(f'  {g} ({kind_of(g)}): ok, {share:.0%} of its {int(own.sum())} dots show')
        keep = trial
    OFF[:] = off
    GRABS[:] = keep                               # (no buttons check here: Sam, chat 10, "we moved him already ...
    return keep                                   # Right First Time and not implement useless checks")


def judge(g, d, view='side_b', before=()):
    """Chat 15: can he take product g standing at depth d, by every check plan_grabs uses (the touching tool's reach,
    the figure guard, the solid room through and look, at least SHARE of its own picture seen to go)? Judged as a
    lone grab at the start of the grabbing (camera B is on screen then), `before` already gone. Returns
    ('ok', share) or (why, share)."""
    import numpy as np
    import coplifting as C
    import touching as TC
    keep, off, real = list(GRABS), list(OFF), C._GR.chiller_gone
    t0, t1 = C.T['grab'], C.T['crazy']
    ts = t0
    try:
        OFF[:] = []
        GRABS[:] = [(g, LEAN[kind_of(g)] + (BACK_LUNGE if g >= BACK_GONE else 0.0), d)]
        try:
            C.picture(ts + REACH + 0.01)
        except TC.TouchFault as e:
            return f'out of reach: {str(e)[:90]}', 0.0
        except Exception as e:
            return f'refused by the figure check: {str(e)[:90]}', 0.0
        try:
            why = _solid_faults(g, ts)
        except Exception as e:
            why = f'refused by the figure check: {str(e)[:90]}'
        if why:
            return why, 0.0
        tl = ts + YANK
        before = list(before)

        def look(stand, gone):
            C._GR.chiller_gone = lambda s_: ' '.join(str(x) for x in gone)
            try:
                return np.asarray(C.frame(view, stand, tl).convert('RGB')).astype(int)
            finally:
                C._GR.chiller_gone = real
        stand = {w: p for w, p in C.stand_at(tl).items() if w in C.IN_VIEW[view]}
        own = (np.abs(look({}, before) - look({}, before + taken(g))).sum(2) > 30)
        seen = own & (np.abs(look(stand, before) - look(stand, before + taken(g))).sum(2) > 30)
        share = seen.sum() / own.sum() if own.any() else 0.0
        return ('ok' if share >= SHARE else f'hidden ({share:.0%} shows)'), share
    finally:
        GRABS[:], OFF[:] = keep, off


def _judge_job(a):
    g, d = a
    return g, d, judge(g, d)


def sweep(spots, reach=0.45, procs=4):
    """judge() for every product within `reach` m (along the fridge) of each spot, `procs` at a time.
    {(g, d): (verdict, share)}."""
    import multiprocessing as mp
    import places_shop as S
    import coplifting as C
    piece = next(p for p in C._setup()['PL'].pieces(C._setup()['D'], 'side_b') if p.it['kind'] == 'chiller')
    jobs = [(g, d) for d in spots for g in _all_items() if abs(S.chiller_grip(piece, g)[1][2] - d) <= reach]
    with mp.get_context('fork').Pool(procs) as pool:
        return {(g, d): v for g, d, v in pool.imap_unordered(_judge_job, jobs)}


def plan_spots(verdicts, order, t0, t1):
    """Chat 15: GRABS from sweep()'s verdicts {(g, d): (verdict, share)}. `order`: the spots he works, in turn (the
    last one HOME_D, where the walk out starts). Each product that passed goes to the passing spot nearest in front of
    it; at each spot he takes its products mixed by kind (drink, sandwich, loaf, salad, water in turn), and the spots
    share the time (sidesteps counted) by how many each offers. Returns the list (not written into GRABS)."""
    import places_shop as S
    import coplifting as C
    piece = next(p for p in C._setup()['PL'].pieces(C._setup()['D'], 'side_b') if p.it['kind'] == 'chiller')
    pd = {g: S.chiller_grip(piece, g)[1][2] for g in _all_items()}
    at = {d: [] for d in order}
    for g in _all_items():
        ok = [d for d in order if verdicts.get((g, d), ('',))[0] == 'ok']
        if ok:
            at[min(ok, key=lambda d: (abs(d - pd[g]), -verdicts[(g, d)][1]))].append(g)
    kinds = ['drink', 'sandwich', 'baguette', 'salad', 'water']
    for d in order:                                    # mixed by kind, nearest first within a kind
        by = {k: sorted([g for g in at[d] if kind_of(g) == k], key=lambda g: abs(pd[g] - d)) for k in kinds}
        mixed = []
        while any(by.values()):
            for k in kinds:
                if by[k]:
                    mixed.append(by[k].pop(0))
        at[d] = mixed
    steps = sum(int(math.ceil(abs(b - a) / STEP_MAX - 1e-9)) for a, b in zip(order, order[1:]) if abs(b - a) > 1e-6)
    n = int((t1 - t0 - steps * STEP + 1e-6) // CYCLE)
    tot = sum(len(v) for v in at.values()) or 1
    share = {d: min(len(at[d]), max(1, int(round(n * len(at[d]) / tot)))) for d in order if at[d]}
    while sum(share.values()) > n:
        share[max(share, key=lambda d: share[d])] -= 1
    while sum(share.values()) < n and any(share[d] < len(at[d]) for d in share):
        share[max((d for d in share if share[d] < len(at[d])), key=lambda d: len(at[d]) - share[d])] += 1
    return [(g, LEAN[kind_of(g)], d) for d in order if d in share for g in at[d][:share[d]]]


def _all_items():
    """Every product in the fridge: each slot (one deep) and each basket loaf, nearest his reach first."""
    import places_shop as S
    out = []
    for (u0, u1, v0, z, kind_, k) in S._chiller_slots(1.6, 0.5):
        if kind_ == 'baguette':
            out += [BAG_LOAF + k * 10 + j for j in range(len(S.LOAF_ROWS))]
        else:
            out.append(k)
    return out


def _solid_faults(g, ts):
    """Why grab g (starting at ts) is refused by the solid room, or '': through the frames of the reach, the grip
    and the yank, any part of him passing into the fridge (its posts, shelves, canopy); at the grip, his face (as
    drawn) more than world.EYES_TAKE from the product."""
    import coplifting as C
    import world
    # a few moments of the reach, grip and yank: a quick first sift (chat 15, Sam: every 48th of a second "seems
    # crazy"); the judge is the solid room over the film's own pictures (world.py over the whole grab span)
    for tt in (ts + REACH * 0.25, ts + REACH * 0.5, ts + REACH + 0.01, ts + GRIP, ts + (GRIP + YANK) / 2, ts + YANK):
        r, _, _ = world.measure(C, tt)
        for who, part, thing, pen, _ in world.through(r):
            if who == 'robber':
                return f'refused: his {part} passes {pen * 100:.0f} cm into {thing} at {tt - ts:.2f} s into the grab'
        if abs(tt - (ts + REACH + 0.01)) < 1e-6 and 'robber' in r.people:
            P = r.people['robber']
            ang = world.angle_to(P, world.hand_at(P, 'R'))
            if ang is not None and ang > world.EYES_TAKE:
                return f'refused: his face points {ang:.0f} degrees from it as his hand closes'
    return ''


# Products taken while camera A is on screen (Sam, 8 Dec: "I'd like that fridge to be at least 40% empty by the time
# he leaves. It's fine to imply that more was taken whilst we are facing the other way"): [(time, [products])], set
# by plan_offscreen() from the film's own cuts. Counted into `gone` from that time (the bag is already full by then).
OFF = []
EMPTY_AT_LEAST = 0.4


OFF_REACH = 0.45                  # m along the fridge: what he could have taken from where he has stood (chat 15)


def plan_offscreen(cuts, margin=4):
    """cuts: [(start, end)] of camera-A shots while he grabs. Spreads enough products over them that at least
    EMPTY_AT_LEAST of the fridge is gone when he leaves (plus `margin`), never one he grabs on screen, taken evenly
    along the shelves. Chat 15: only products within OFF_REACH of a spot he has stood at by the end of that cut (what
    goes while we look away is what he could have reached; a shortfall moves on to the next cut)."""
    import places_shop as S
    import coplifting as C
    every = _all_items()
    piece = next(p for p in C._setup()['PL'].pieces(C._setup()['D'], 'side_b') if p.it['kind'] == 'chiller')
    pd = {g: S.chiller_grip(piece, g)[1][2] for g in every}
    t0, t1 = C.T['grab'], C.T['crazy']
    mine = {e[0] for e in GRABS}
    need = max(0, int(math.ceil(EMPTY_AT_LEAST * len(every))) + margin - len(GRABS))
    total = sum(b - a for a, b in cuts) or 1.0
    OFF[:] = []
    picked, owed = set(), 0.0
    for i, (a, b) in enumerate(cuts):
        stood = {e[3] if e[0] == 'step' else _d(e[2]) for e in plan_time(t0, t1) if e[1] < b} | {spot(a, t0, t1)[0]}
        pool = [g for g in every if g not in mine and g not in picked
                and any(abs(pd[g] - d) <= OFF_REACH for d in stood)]
        want = need - len(picked) if i == len(cuts) - 1 else int(round(need * (b - a) / total + owed))
        want = max(0, min(want, len(pool)))
        pick = pool[::max(1, len(pool) // max(1, want))][:want] if want else []
        owed = need * (b - a) / total + owed - len(pick) if i < len(cuts) - 1 else 0.0
        picked |= set(pick)
        OFF.append((a + 0.1, pick))
    return OFF


SHARE = 0.6                       # the part of a product's own picture that must show as it goes ("most": half is not)


def rehearse(out, t0=44.4, t1=48.6, frames=None, box=(0, 740, 405, 1460)):
    """Rule 8's rehearsal clip: five grabs in shot 17 (round 2, Sam 7 Dec: pacey, shoved in), the
    film's own set and people, cropped round him at twice size (12 drawings a second, played at 24 fps, held two
    each). Each frame with his hand on a product is logged for the full-size touch sheet (rule 98)."""
    import subprocess
    import coplifting as C
    import house_look
    import humancheck as HC
    import touching as TC
    hc = HC.Writer(os.path.basename(out))           # the body check, every person, every drawing
    frames = frames or os.path.splitext(out)[0] + '-frames'
    os.makedirs(frames, exist_ok=True)
    # box: 405 x 720 round him at the fridge, 9 x 16 (chat 11: camera B moved in chat 10; his drawn box is x 54-194,
    # y 844-1358 at full size, measured with seeing.py whereis); None: the whole frame (the walk out)
    n0, n1 = int(round(t0 * 12)), int(round(t1 * 12))
    for n in range(n0, n1):
        t = n / 12
        C.GRAB_TOUCH.clear()
        HC.frame_begin()
        im = C.picture(t)
        hc.frame(t, HC.frame_end(t))
        im.save(os.path.join(frames, f'f{n:05d}.png'))
        if t in C.GRAB_TOUCH:
            TC.log(frames, t, C.GRAB_TOUCH[t][0], 'the robber on a product')
        look = house_look.for_sam(im).convert('RGB')
        look = look.crop(box).resize((1080, 1920), 3) if box else look.resize((1080, 1920), 3)
        look.save(os.path.join(frames, f'c{n - n0:05d}.jpg'), quality=92)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', '12', '-i', os.path.join(frames, 'c%05d.jpg'),
                    '-r', '24', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '20', out], check=True)
    notes = os.path.join(HERE, '..', 'notes', 'coplifting.md')
    hc.finish(out, notes=open(notes).read())
    import clipstamp                                # chat 14 (Sam, 8 Dec): every clip stamps itself: the clipping
    rec = clipstamp.stamp(out, C, [n / 12 for n in range(n0, n1, 3)])   # check and the solid room, a fault stops the send
    for x in rec['faults'] + rec['untested']:
        print('  ' + x)
    print(clipstamp.checks_line(rec))
    return out


if __name__ == '__main__':
    if sys.argv[1:2] == ['rehearse']:
        a = sys.argv[2:]
        print(rehearse(a[0], *(float(x) for x in a[1:3]), box=None if '--whole' in a else (0, 740, 405, 1460)))
    else:
        print(__doc__)
