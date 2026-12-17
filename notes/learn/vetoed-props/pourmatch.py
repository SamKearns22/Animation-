#!/usr/bin/env python3
"""Vetoed practice (pour-and-match chat, 17 Dec): the kerosene pour, the matchbox, the strike, the drop and the fire,
by moves by numbers (rule 102, source/moveplan.py's order), keyed on the film's own timeline (vetoed.T), hooked into
source/vetoed.py: trump_pose (the kerosene and match beats), people_at (items), paper_item (the wet patch) and
fire_item (the fire).

  1 the room ....... the film's locked desk camera (vetoed.CAMS['desk']), Trump on his film mark (vetoed.MARKS
                     'trump_stand', 3.45: the moves chat's), the desk as solids, his body as the shared solids
                     (clipcheck.person_solids, mirrored as the kit draws him: his R hand is on screen LEFT), the
                     bottle, box and match as solids AT THE SIZE THEY ARE DRAWN (1.5x / 2.2x life, vetoed.PROP_K)
  2 the tries ...... moveplan.sweep over the pour (where the hand is, how far he leans, how far the bottle tips) and
                     the drop (where the lit match is let go): every try judged, the passing ones kept
  3 the judge ...... judge(): figure guard, REACH (each hand within its arm, not stretched), THROUGH (props vs him and
                     the desk; his arms vs his own head and body and the desk), FACE (no arm, hand or prop over his
                     head and hair on screen), LAYER (a prop drawn over him is nearer the lens there), ON (rule 5:
                     every drop of kerosene lands on the desk top, the first on the bill; the match lands on the wet)
  4 the plan ....... the passing pour nearest the bill and widest across the desk; the drop nearest the bill
  5 the body ....... both hands put where the camera sees their world points (held3d.body_point, through the
                     film's own drawing scale: midterminal_set.put); elbows by moveplan.arm_to; the free hand braced
                     ON the desk top (moveplan.rest_on) while he leans over it
  6 the check ...... moveplan.scan over the film's own trump_pose (the hook as the film runs it), every 12th of a
                     second, 48th round a fault
  7 the record ..... moveplan.record('vetoed', ...)

Physics (rule 5): kerosene leaves the mouth once the bottle is tipped past FLOW_AT, at EXIT m/s along the neck plus
the hand's own speed, and falls under gravity onto the desk top; each drop that lands spreads into a disk; the patch
stays. The bottle is let go at his side and falls behind the desk. The match is struck along the box's strip (a flare,
then a steady flame), let go over the wet patch, falls still alight; where it lands the fire starts and runs out
across the wet only (SPREAD m/s), each cell growing to its height in about half a second.

    python3 notes/learn/vetoed-props/pourmatch.py plan          tries, plan, scan, record
    python3 notes/learn/vetoed-props/pourmatch.py scan          the scan only
    python3 notes/learn/vetoed-props/pourmatch.py still T OUT   one film frame (paper look)
    python3 notes/learn/vetoed-props/pourmatch.py near T OUT    one frame cropped round his hands, full size
"""
import functools
import json
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'source'))
import views as V                   # noqa: E402
import held3d                       # noqa: E402
import moveplan as MP               # noqa: E402
import clipcheck as C               # noqa: E402

G = 9.8
TOP = 0.766                         # the desk top's surface as the film draws on it (paper_item)
DESK_X, DESK_Z = (-0.95, 0.95), (2.515, 3.485)
DESK_TOP = ((-0.95, 0.72, 2.515), (0.95, 0.76, 3.485))
DESK_BODY = ((-0.915, 0.0, 2.545), (0.915, 0.72, 3.455))
FLOW_AT = 115.0                     # degrees tipped: a half-full bottle runs once its mouth is below the level
#   (95 let it run while the bottle still turned: the early drops hung above the later, a curl, critique r1-r2)
EXIT = 0.55                         # m/s out of the mouth
SPREAD = 0.7                        # m/s: the flame front across the wet
CELL = 0.06                         # m: fire cells
BOTTLE_MOUTH = 0.23                 # m from the fist along the bottle (vetoed_props.bottle: h - 0.03)
BOTTLE_BASE = 0.10                  # m from the fist the other way
BOTTLE_HW = 0.045                   # m: half its width
MATCH_L = 0.05                      # m: a kitchen match's length beyond the fist (vetoed_props.match)
TOUCH = C.TOUCH                     # 2 cm: Trump is drawn at rough sizes (no side view: truesize cannot measure him)
CLEAR_PX = 6                        # px: an arm or a prop at least this far off his head and hair on screen
WRIST = 0.08                        # m: the forearm's end by the fist, where a held prop may lie (axe.py's rule)
REACH_MAX = 0.97                    # an arm reaching further than this share of its length is stretched past life
AFTER = 0.8                         # s after the fire: the hands back to rest, the box pocketed
PLAN_FILE = os.path.join(HERE, 'pourmatch-plan.json')


def film():
    m = sys.modules.get('__main__')
    if getattr(m, 'NAME', '') == 'vetoed':
        return m
    import vetoed
    return vetoed


def ease(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


# ---------------------------------------------------------------------------------------------- 1 the room
@functools.lru_cache(None)
def cam():
    F = film()
    pos, look, focal = F.CAMS['desk']
    return F.MS.S.Cam(pos, look, focal=focal)


def spot():
    return film().MARKS['trump_stand']


@functools.lru_cache(None)
def sp():
    F = film()
    return F.trump_sp(F.T['pour'])


def height():
    return sp().get('height', 1.75)


def unit():
    return V.M_PER_UNIT * height() / 1.75


def place(x, z):
    """midterminal_set.put's own drawing frame (no camera tilt: views.ELEV, c 1) as held3d.body_point takes it."""
    c = cam()
    f = height() / 1.75
    (Xf, Yf), _ = c.project((x, 0.0, z))
    (_, Yn), _ = c.project((x, 928 * V.M_PER_UNIT * f, z))
    return Xf, Yf, (Yf - Yn) / 928.0, V.ELEV, 1.0


def yaw(x, z):
    return cam().yaw_of((x, 0, z), (0.0, -1.0))          # facing 180 (towards the lens), as trump_items puts him


def kit(j, W, x=None, z=None):
    """A world point -> the hand target in his frame the camera sees on the same screen point. MEASURED (17 Dec,
    drawn fists against held3d's aim): through midterminal_set.put the kit draws his x+ (his R hand) on screen RIGHT,
    not mirrored, although views.snap calls his -2.7 degree yaw mirrored; held3d then aims every hand the wrong way
    (a fist meant for x -0.42 drew at +0.33). So his drawing frame is given the unmirrored yaw."""
    x0, z0 = spot() if x is None else (x, z)
    return held3d.body_point(cam(), x0, z0, abs(yaw(x0, z0)), j, place(x0, z0), height())(tuple(float(v) for v in W))


def mirrored():
    return False                                         # as drawn (kit(): measured)


def body_solids(j, x=None, z=None):
    """His solids (his x+ is world x+, as the kit draws him through midterminal_set.put: measured, see kit())."""
    x, z = spot() if x is None else (x, z)
    jm = j
    if mirrored():
        jm = {k: ((-v[0], v[1], v[2]) if isinstance(v, tuple) and len(v) == 3 else v) for k, v in j.items()}
    keep = C.U
    C.U = unit()
    try:
        return C.person_solids('trump', jm, x, z, 0.0, sp())
    finally:
        C.U = keep


def desk_solids():
    return [C.box('desk', 'top', *DESK_TOP), C.box('desk', 'body', *DESK_BODY)]


def scr(p):
    (X, Y), k = cam().project(tuple(float(c) for c in p))
    return np.array((X, Y)), k


def unscreen(H, dX, dY):
    """The world point at the depth of H that sits (dX, dY) px from it on screen."""
    _, k = scr(H)
    return np.asarray(H, float) + np.array((dX / k, -dY / k, 0.0))


# ---------------------------------------------------------------------------------------------- 4 the plan (numbers)
# Every key is (time name, offset s, dict): R / L = ('w', world point) or ('k', kit point) or ('rest',) or
# ('desk', world point) for a palm braced on the top; tilt = the bottle's screen tilt (degrees, + = mouth to our
# right); lean = degrees forward. The plan file (written by `plan`) sets the numbers the tries chose.
DEFAULT = dict(pour_a=(0.40, 0.98, 2.70), pour_b=(0.0, 0.98, 2.76), lean=24.0, tilt=118.0,
               brace=(-0.36, TOP, 3.22), box=(-0.10, 1.12, 3.16), hold=(0.16, 1.30, 3.08),
               drop=(0.05, 0.96, 2.80), drop_lean=20.0, poles='lvl',
               carry=(150, 360, 120), put=(0.42, 0.916, 3.10), put_lean=14.0)
# put: where the bottle is stood on the desk after the pour (the fist a grip above the top: TOP + 0.10 x 1.5).
#   Sam, 18 Dec: lowered to his side it went INTO his body and vanished; carried at the hip its neck ran up
#   through his arm into his armpit. Neither was tested: prop_solids only saw the bottle while the hand had a
#   room point (world_hand), never in his own frame (carry, side). Now the hand is the drawn hand solid.
# hold: the lit match held up before his chest (x 0.30 put his arm straight out sideways: 18 Dec look)
CARRY = (150, 360, 120)             # board 2's key pose: the bottle carried in at the waist (vetoed.trump_pose)
POCKET = (-150, 430, 40)            # his left jacket pocket (kit L: screen right), where the matchbox lives
SIDE_R = (150, 440, 70)             # his right hand low at his side, behind the desk: the bottle let go here


OVERRIDE = {}                       # a try's numbers (the sweep), over the plan file's


@functools.lru_cache(None)
def _plan_file():
    if not os.path.exists(PLAN_FILE):
        return {}
    return {k: (tuple(v) if isinstance(v, list) else v) for k, v in json.load(open(PLAN_FILE)).items()}


def P():
    return {**DEFAULT, **_plan_file(), **OVERRIDE}      # (dict(**a, **b) refused a key in both)


def set_try(d):
    """Puts a try's numbers in (and forgets everything worked out from the last)."""
    OVERRIDE.clear()
    OVERRIDE.update(d)
    pour_drops.cache_clear()
    fire_cells_base.cache_clear()


def drop_fall():
    """The lit head's fall (the hand is still at the let-go: the ease ends at rest): from the head, a match's
    length above the fist as match_prop draws it, to the desk top."""
    return math.sqrt(2 * max(0.01, P()['drop'][1] + MATCH_L * _k('match') - TOP) / G)


def times():
    T = film().T
    tb, ts, tf = T['matchbox'], T['strike'], T['fire']
    return dict(i=T['in2'], m=T['mark2'], p=T['pour'], b=tb, s=ts, f=tf,
                full=T['pour'] + 0.35,          # tipped to the full pour
                sweep=tb - 0.75,                # the sweep across ends
                up=tb - 0.4,                    # tipped back upright
                low=tb - 0.12,                  # the bottle down at his side, behind the desk
                let=tb - 0.1,                   # let go
                box=tb + 0.3,                   # the box up before him, the right hand at it
                take=tb + 0.45,                 # a match drawn from the box
                lit=ts + 0.08,                  # struck: the flare
                held=ts + 0.3,                  # held up, alight
                rel=tf - drop_fall(),           # let go over the wet
                end=tf + AFTER)


def keys():
    """The hands' keys, in order: (t, lean, R, L, tilt, R prop, L prop)."""
    p, k = P(), times()
    BX = np.asarray(p['box'], float)
    at_box = tuple(BX + (0.075, 0.01, -0.01))           # the right fist at the strip (the box's right end on screen)
    struck = tuple(BX + (0.20, 0.05, -0.02))            # the stroke carries it away to our right
    return [
        (k['m'], 0.0, ('k', p['carry']), ('rest',), 0.0, 'bottle', None),
        (k['p'], p['lean'], ('w', p['pour_a']), ('desk', p['brace']), math.copysign(40.0, p['tilt']), 'bottle', None),
        (k['full'], p['lean'], ('w', p['pour_a']), ('desk', p['brace']), p['tilt'], 'bottle', None),
        (k['sweep'], p['lean'], ('w', p['pour_b']), ('desk', p['brace']), p['tilt'], 'bottle', None),
        (k['up'], p['lean'] * 0.6, ('w', tuple(np.add(p['pour_b'], (0, -0.08, 0.04)))), ('desk', p['brace']),
         p.get('up_tilt', math.copysign(15.0, p['tilt'])), 'bottle', None),
        (k['low'], p['put_lean'], ('w', p['put']), ('k', POCKET), 0.0, 'bottle', None),      # stood on the desk
        (k['let'], p['put_lean'], ('w', p['put']), ('k', POCKET), 0.0, None, 'box'),
        (k['b'] + 0.05, 0.0, ('w', tuple(np.add(p['put'], (-0.08, 0.16, 0.0)))), ('k', POCKET), 0.0, None, 'box'),
        (k['box'], 4.0, ('w', at_box), ('w', p['box']), 0.0, 'match', 'box'),
        (k['take'], 4.0, ('w', tuple(BX + (0.10, 0.03, -0.01))), ('w', p['box']), 0.0, 'match', 'box'),
        (k['s'] - 0.06, 4.0, ('w', at_box), ('w', p['box']), 0.0, 'match', 'box'),
        (k['s'] + 0.04, 4.0, ('w', struck), ('w', p['box']), 0.0, 'match', 'box'),
        (k['held'], 2.0, ('w', p['hold']), ('w', tuple(BX + (-0.02, -0.06, 0.04))), 0.0, 'match', 'box'),
        (k['rel'], p['drop_lean'], ('w', p['drop']), ('w', tuple(BX + (-0.04, -0.12, 0.06))), 0.0, 'match', 'box'),
        (k['f'] + 0.25, 4.0, ('w', tuple(np.add(p['drop'], (0.04, 0.10, 0.20)))), ('k', POCKET), 0.0, None, 'box'),
        (k['f'] + 0.45, 0.0, ('rest',), ('k', POCKET), 0.0, None, None),
        (k['end'], 0.0, ('rest',), ('rest',), 0.0, None, None),
    ]


def _at(t):
    """(u, a, b) between the two keys round t (u eased)."""
    ks = keys()
    if t <= ks[0][0]:
        return 0.0, ks[0], ks[0]
    for a, b in zip(ks, ks[1:]):
        if t < b[0]:
            return ease((t - a[0]) / max(1e-6, b[0] - a[0])), a, b
    return 0.0, ks[-1], ks[-1]


def _lean_u(t, a, b):
    """The body's share of a lean change: bending over LEADS the hands (he leans, then the hand reaches the desk) and
    straightening LAGS them (the hand leaves the desk, then he stands up): a hand on a far key while the body is
    still upright stretched the arm past its length (scan, 18 Dec: 0.97-1.00 between keys)."""
    raw = (t - a[0]) / max(1e-6, b[0] - a[0]) if b[0] > a[0] else 0.0
    on_a = {a[2][0], a[3][0]} & {'desk'}
    on_b = {b[2][0], b[3][0]} & {'desk'}
    if b[1] > a[1] and on_b and not on_a:
        return ease(raw / 0.6)
    if b[1] < a[1] and on_a and not on_b:
        return ease((raw - 0.4) / 0.6)
    return ease(raw)


def lean_at(t):
    u, a, b = _at(t)
    return a[1] + (b[1] - a[1]) * _lean_u(t, a, b)


def tilt_at(t):
    u, a, b = _at(t)
    return a[4] + (b[4] - a[4]) * u


def world_hand(t, side='R'):
    """Where a hand is in the room (None while it is given in his own frame)."""
    u, a, b = _at(t)
    i = 2 if side == 'R' else 3
    if a[i][0] in ('w', 'desk') and b[i][0] in ('w', 'desk'):
        return np.asarray(a[i][1], float) + (np.asarray(b[i][1], float) - np.asarray(a[i][1], float)) * u
    return None


def _tgt(j, key, side, rest):
    kind = key[0]
    if kind == 'k':
        return np.asarray(key[1], float)
    if kind == 'rest':
        el, wr = np.asarray(rest['el' + side], float), np.asarray(rest['wr' + side], float)
        return el + (wr - el) / (np.linalg.norm(wr - el) or 1) * (V.F.FORE * 0.98 + V.F.HAND['fist'])
    q = np.asarray(kit(j, key[1]), float)
    if kind == 'desk':
        import truesize
        q = np.asarray(truesize.on_surface(tuple(q), (0, -1, 0), 'palm'), float)
    return q


def _pole(j, side, q, key):
    if key[0] in ('w', 'desk'):
        return np.asarray(MP.arm_to(j, side, tuple(q), shape='palm' if key[0] == 'desk' else 'fist'), float)
    return np.asarray(V.POLES['down'], float)


def hands(j, t):
    """Puts both arms on their keys at t (the body's lean set first). Returns {side: (target, kind)}."""
    u, a, b = _at(t)
    j['lean'] = lean_at(t)
    rest = V.standing(sp())
    out = {}
    for side, i in (('R', 2), ('L', 3)):
        qa, qb = _tgt(j, a[i], side, rest), _tgt(j, b[i], side, rest)
        q = qa + (qb - qa) * u
        if a[i][0] in ('w', 'desk') or b[i][0] in ('w', 'desk'):
            wk = [kk for kk in ((b[i], a[i]) if u >= 0.5 else (a[i], b[i])) if kk[0] in ('w', 'desk')][0]
            pole = _pole(j, side, q, wk)   # worked out where the hand IS: two blended
            #                                     elbows swung inside his belly between keys (scan, 18 Dec)
        else:
            pa, pb = _pole(j, side, qa, a[i]), _pole(j, side, qb, b[i])
            pole = pa + (pb - pa) * u
        shape = 'palm' if (b if u >= 0.5 else a)[i][0] == 'desk' else 'fist'
        V.arm_to(j, side, tuple(q), tuple(pole / (np.linalg.norm(pole) or 1)), shape)
        out[side] = (tuple(q), shape)
    j['_tgt'] = {s: v[0] for s, v in out.items()}
    return out


# ---------------------------------------------------------------------------------------------- the props (drawn)
PLASTIC, LABEL, LABEL_D, FUEL = (236, 240, 242), (250, 246, 232), (40, 36, 30), (226, 168, 60)
PLASTIC_D, FUEL_D, SHINE, LABEL_RED, RING = (196, 204, 210), (184, 128, 40), (255, 255, 255), (200, 44, 38), (204, 52, 44)
BOT_Y, SHOULDER_Y, NECK_Y, MOUTH_Y = -0.10, 0.08, 0.15, 0.23     # m from the fist (the mouth where it always was)
NECK_HW, RING_HW, RING_Y = 0.016, 0.023, 0.165
BOX, STRIP, MATCH, MATCH_HEAD, BURNT = (66, 104, 170), (120, 74, 50), (232, 208, 160), (196, 40, 36), (52, 34, 26)
FLAME, FLAME_IN = (238, 120, 30), (252, 214, 80)
FLAME_M = 0.045                     # m: a match flame, 1.5x the 0.03 first drawn (a dot at phone size: critique r1)
REC = {}


def _k(name):
    return film().PROP_K[name]


FILL_FULL, FILL_LEFT = 0.8, 0.3                   # share of the bottle full: before the pour, after it


def fill_at(t):
    """How full the held bottle is at t: full until tipped right over, drained to FILL_LEFT across the sweep."""
    k = times()
    u = min(1.0, max(0.0, (t - k['full']) / max(1e-3, k['up'] - k['full'])))
    return FILL_FULL + (FILL_LEFT - FILL_FULL) * u


def _clip(poly, n, c):
    """The part of a polygon where n . p <= c (one half-plane, Sutherland-Hodgman)."""
    out = []
    for i, P0 in enumerate(poly):
        P1 = poly[(i + 1) % len(poly)]
        d0, d1 = n[0] * P0[0] + n[1] * P0[1] - c, n[0] * P1[0] + n[1] * P1[1] - c
        if d0 <= 0:
            out.append(P0)
        if (d0 <= 0) != (d1 <= 0):
            s_ = d0 / (d0 - d1)
            out.append((P0[0] + (P1[0] - P0[0]) * s_, P0[1] + (P1[1] - P0[1]) * s_))
    return out


def _area(poly):
    return 0.5 * abs(sum(x0 * y1 - x1 * y0 for (x0, y0), (x1, y1) in zip(poly, poly[1:] + poly[:1])))


def _fuel(inside, a, fill):
    """The fuel inside the bottle (local metres) at tilt a: the share `fill` of the inside, lying where gravity
    sends it (local 'down' is (-sin a, -cos a)), its surface level across the world."""
    up = (math.sin(a), math.cos(a))                     # world up in the bottle's own frame
    hs = [up[0] * x + up[1] * y for x, y in inside]
    lo, hi, want = min(hs), max(hs), fill * _area(inside)
    for _ in range(30):
        mid = (lo + hi) / 2
        if _area(_clip(inside, up, mid)) < want:
            lo = mid
        else:
            hi = mid
    out = _clip(inside, up, hi)
    return out if len(out) > 2 else None


def _bottle_hw(y):
    """The bottle's half width (m) at height y (m from the fist): a rounded base, straight sides, round shoulders
    into a narrow neck (Sam's note 5, 18 Dec: it read as a flat yellow rectangle)."""
    w, r = BOTTLE_HW, 0.014
    if y < BOT_Y + r:                                   # the rounded base corners
        d = (BOT_Y + r - y) / r
        return w - r + r * math.sqrt(max(0.0, 1 - d * d))
    if y <= SHOULDER_Y:
        return w
    if y <= NECK_Y:                                     # the shoulder: a quarter ellipse down to the neck
        d = (y - SHOULDER_Y) / (NECK_Y - SHOULDER_Y)
        return NECK_HW + (w - NECK_HW) * math.sqrt(max(0.0, 1 - d * d))
    return NECK_HW


def _bottle_side(y0, y1, x_of, n=14):
    """Points up the right side x_of(y) then down the left (-x_of), from y0 to y1."""
    ys = [y0 + (y1 - y0) * i / n for i in range(n + 1)]
    return [(x_of(y), y) for y in ys] + [(-x_of(y), y) for y in reversed(ys)]


def bottle_shapes(p, Q, a, ink=None, fill=FILL_FULL):
    """The open kerosene bottle's shapes (metres from the fist, Q -> the pen's points), for the held, falling and
    standing bottle alike: a round-shouldered plastic bottle (amber fuel showing through, its level falling with the
    tilt), a shade down its right side and a shine down its left, a cap ring below the threaded open neck, and a
    wrapped label (red band, a flammable diamond, print lines) curving round the body."""
    from ed import INK
    ink = ink or INK
    w, top = BOTTLE_HW, MOUTH_Y
    Qs = lambda pts: [Q(x, y) for x, y in pts]          # noqa: E731
    out = _bottle_side(BOT_Y, top, lambda y: _bottle_hw(y), 24)
    p.poly(Qs(out), PLASTIC, None, 0)
    inset = lambda y: max(0.0, _bottle_hw(y) - 0.005)   # noqa: E731
    fuel = _fuel(_bottle_side(BOT_Y + 0.005, top, inset, 24), a, fill)   # settles with gravity, whatever the tilt
    if fuel:
        p.poly(Qs(fuel), FUEL, None, 0)
        sh = _clip(fuel, (-1.0, 0.0), -0.45 * w)        # its right side in shade
        if len(sh) > 2:
            p.poly(Qs(sh), FUEL_D, None, 0)
    p.line(Qs([(-0.62 * w, BOT_Y + 0.03), (-0.62 * w, SHOULDER_Y - 0.004),
               (-0.55 * w, SHOULDER_Y + 0.012)]), SHINE, 2.2)                           # the shine
    lb, lt, sag = -0.05, 0.045, 0.008                    # the label wraps round: its edges bow down at the middle
    bow = lambda y, x: y - sag * (1 - (x / w) ** 2)       # noqa: E731
    xs = [w * (i / 8.0) for i in range(-8, 9)]
    p.poly(Qs([(x, bow(lb, x)) for x in xs] + [(x, bow(lt, x)) for x in reversed(xs)]), LABEL, None, 0)
    band = lt - 0.024
    p.poly(Qs([(x, bow(band, x)) for x in xs] + [(x, bow(lt, x)) for x in reversed(xs)]), LABEL_RED, None, 0)
    for k_ in (0.0, 0.009):                              # two print lines under the band
        p.line(Qs([(x, bow(band - 0.012 - k_, x)) for x in xs[2:15]]), LABEL_D, 1.2)
    cx, cy, d = 0.0, lb + 0.026, 0.017                   # the flammable diamond, a flame in it
    p.poly(Qs([(cx, cy + d), (cx + d, cy), (cx, cy - d), (cx - d, cy)]), LABEL_RED, ink, 1.0)
    p.poly(Qs([(cx - 0.006, cy - 0.008), (cx + 0.006, cy - 0.008), (cx + 0.004, cy + 0.002),
               (cx + 0.001, cy + 0.011), (cx - 0.002, cy + 0.003), (cx - 0.005, cy + 0.006)]), FLAME_IN, None, 0)
    p.poly(Qs([(x, bow(lb, x)) for x in xs] + [(x, bow(lt, x)) for x in reversed(xs)]), None, ink, 1.2)
    p.poly(Qs([(-RING_HW, RING_Y), (RING_HW, RING_Y), (RING_HW, RING_Y + 0.011), (-RING_HW, RING_Y + 0.011)]),
           RING, ink, 1.4)                               # the cap ring (the cap is off: it must pour)
    for ty in (RING_Y + 0.02, RING_Y + 0.031):           # the neck's screw thread
        p.line(Qs([(-NECK_HW, ty - 0.003), (NECK_HW, ty + 0.003)]), PLASTIC_D, 1.2)
    p.line(Qs(out + [out[0]]), ink, 2.0)                 # the outline over everything
    p.line(Qs([(-NECK_HW, top), (NECK_HW, top)]), ink, 2.0)          # the open rim


class FramePen:
    """A pen on frame pixels (1080 wide units, scaled to the frame) for items drawn outside the kit."""
    def __init__(self, d, kk):
        self.d, self.k = d, kk

    def poly(self, pts, col, line=None, lw=0):
        q = [(x * self.k, y * self.k) for x, y in pts]
        if col is not None:
            self.d.polygon(q, fill=col + (255,))
        if line:
            self.d.line(q + [q[0]], fill=line + (255,), width=max(1, int(lw * self.k)))

    def line(self, pts, col, lw):
        self.d.line([(x * self.k, y * self.k) for x, y in pts], fill=col + (255,), width=max(1, int(lw * self.k)))


def bottle_prop(tilt, fill=FILL_FULL):
    """The kerosene bottle (vetoed_props.bottle's look) with its cap OFF: an open neck (a capped bottle cannot pour)."""
    import burnham as B
    import prepper_cast as PC
    from ed import INK

    def draw(p, j2):
        u = 1.0 / (V.M_PER_UNIT * height() / 1.75 / _k('bottle'))
        c, _, _ = PC._one_hand(j2, 'R')
        a = math.radians(tilt)
        up = (-math.sin(a), -math.cos(a))
        rt = (-up[1], up[0])
        Q = lambda x, y: (c[0] + (rt[0] * x + up[0] * y) * u, c[1] + (rt[1] * x + up[1] * y) * u)   # noqa: E731
        bottle_shapes(p, Q, a, fill=fill)
        mx, my = Q(0.0, 0.26 - 0.03)
        REC['mouth'] = tuple(v / B.SS for v in p.cam.P(mx, my))
        REC['fist'] = tuple(v / B.SS for v in p.cam.P(*c))
        REC['upx'] = p.cam.S(u) / B.SS if hasattr(p.cam, 'S') else None   # frame px per metre, as drawn
    draw.held = True
    return draw


def box_prop():
    """A kitchen matchbox in the left fist, its striking strip on the end towards his right hand (our right)."""
    import prepper_cast as PC
    from ed import INK

    def draw(p, j2):
        u = 1.0 / (V.M_PER_UNIT * height() / 1.75 / _k('match'))
        c, _, _ = PC._one_hand(j2, 'L')
        w, h = 0.055 * u, 0.036 * u
        sw = 0.016 * u                                  # the strip, wide enough to read (critique r1)
        x0 = c[0] - w * 0.6 if mirrored() else c[0] - w * 0.4
        p.poly([(x0, c[1] - h), (x0 + w, c[1] - h), (x0 + w, c[1]), (x0, c[1])], BOX, INK, 1.8)
        p.poly([(x0 + w * 0.15, c[1] - h * 0.7), (x0 + w * 0.7, c[1] - h * 0.7), (x0 + w * 0.7, c[1] - h * 0.3),
                (x0 + w * 0.15, c[1] - h * 0.3)], (236, 226, 200), None, 0)               # the label
        sx = x0 if mirrored() else x0 + w - sw
        p.poly([(sx, c[1] - h), (sx + sw, c[1] - h), (sx + sw, c[1]), (sx, c[1])], STRIP, INK, 1.4)
    draw.held = True
    return draw


def flame(p, at, size, t, seed=1):
    """A match flame standing up from `at` (pen units), flickering; size in pen units."""
    from ed import INK
    rng = np.random.default_rng(seed * 31 + int(t * 24))
    fl = rng.uniform(0.85, 1.15)
    for col, sc in ((FLAME, 1.0), (FLAME_IN, 0.55)):
        r = size * 0.42 * sc
        top = (at[0] + rng.uniform(-0.15, 0.15) * r, at[1] - size * 1.5 * sc * fl)
        pts = [(at[0] + r * math.cos(v), at[1] + r * math.sin(v)) for v in np.linspace(0, math.pi, 9)]
        p.poly(pts + [(at[0] - r, at[1]), top], col, INK if sc == 1.0 else None, 1.4 if sc == 1.0 else 0)


def match_state(t):
    """('none'|'unlit'|'flare'|'lit'), flare share 0-1."""
    k = times()
    if t < k['s']:
        return 'unlit', 0.0
    d = t - k['s']
    return ('flare', 1.0 - d / 0.25) if d < 0.25 else ('lit', 0.0)


def match_prop(t):
    """The kitchen match in the right fist, held by its end, head up; struck: a flare and sparks, then a flame."""
    import prepper_cast as PC
    from ed import INK
    st, fl = match_state(t)

    def draw(p, j2):
        u = 1.0 / (V.M_PER_UNIT * height() / 1.75 / _k('match'))
        c, _, _ = PC._one_hand(j2, 'R')
        L = MATCH_L * u
        head = (c[0], c[1] - L)
        p.line([c, head], INK, 4.0)
        p.line([c, head], MATCH, 2.2)
        p.ell(head[0], head[1], 0.005 * u, 0.007 * u, MATCH_HEAD if st == 'unlit' else BURNT, INK, 1.2)
        if st != 'unlit':
            flame(p, head, FLAME_M * u * (1.0 + 0.35 * fl), t)   # the flare: brief, not a torch
        if st == 'flare':
            rng = np.random.default_rng(int(t * 48))
            for _ in range(5):
                a = rng.uniform(0, 2 * math.pi)
                r0, r1 = 0.02 * u, (0.03 + 0.04 * (1 - fl)) * u
                q0 = (head[0] + r0 * math.cos(a), head[1] + r0 * math.sin(a))
                q1 = (head[0] + r1 * math.cos(a), head[1] + r1 * math.sin(a))
                p.line([q0, q1], FLAME_IN, 1.6)
    draw.held = True
    return draw


# ---------------------------------------------------------------------------------------------- 5 the body (the hook)
def pose(t, sp_, walking, j):
    """The hook for vetoed.trump_pose (T['in2'] .. T['fire'] + AFTER): (j, forward). j comes in as the film made it
    (standing, or the gait while he walks in)."""
    k = times()
    j['props'] = []
    if t < k['m']:                                       # walking in, the bottle carried at the waist (board 2)
        V.arm_to(j, 'R', P()['carry'], 'down', 'fist')
        j['props'] = [bottle_prop(0.0)]
        j['grip'] = {'R'}
        j['wrap'] = {'R'}                                # the bottle nearer us than his arm: only the fist over it
        return j, False
    hands(j, t)
    u, a, b = _at(t)
    rp, lp = (a if u < 0.5 or a[5] == b[5] else b)[5], (a if u < 0.5 or a[6] == b[6] else b)[6]
    if t < k['let']:
        rp = 'bottle'
    if k['let'] <= t and t < k['rel']:
        rp = 'match' if t >= k['box'] - 0.05 else None
    if t >= k['rel']:
        rp = None
    if t < k['let'] - 0.15:
        lp = None
    if t >= k['f'] + 0.3:
        lp = None                                        # pocketed
    props = []
    if rp == 'bottle':
        props.append(bottle_prop(tilt_at(t), fill_at(t)))
    if lp == 'box':
        props.append(box_prop())
    if rp == 'match':
        props.append(match_prop(t))
    j['props'] = props
    j['grip'] = {sd for sd, pr in (('R', rp), ('L', lp)) if pr}
    j['wrap'] = {'R'} if rp == 'bottle' else set()     # the bottle is always nearer us than his forearm (he holds it
    #                                                    out before him): the arm drawn under it, only the fist over;
    #                                                    the whole arm over it hid its top half at his side (26.3 s, 18
    #                                                    Dec: Sam's notes 1 and 3, "it disappears", a third time)
    fwd = k['m'] + 0.15 <= t < k['let'] or k['box'] - 0.1 <= t < k['f'] + 0.3
    return j, fwd


# ---------------------------------------------------------------------------------------------- the kerosene (physics)
def mouth_world(t, H=None):
    """The bottle's mouth in the room: the drawn bottle (1.5x, tilted in the screen plane) unprojected at the hand's
    depth (H: the drawn hand; default the hand's room key, None while that is given in his own frame)."""
    H = world_hand(t, 'R') if H is None else np.asarray(H, float)
    if H is None:
        return None, None
    _, k = scr(H)
    f = height() / 1.75
    s = place(*spot())[2]
    ppm = s / (V.M_PER_UNIT * f)                         # px per metre in his drawing (flat: his own depth)
    a = math.radians(tilt_at(t))
    up = np.array((-math.sin(a), -math.cos(a)))          # vetoed_props: + tilts the mouth to our left
    off = up * BOTTLE_MOUTH * _k('bottle') * ppm
    M = unscreen(H, off[0], off[1])
    axis = (M - H) / (np.linalg.norm(M - H) or 1)
    return M, axis


@functools.lru_cache(None)
def pour_drops(dt=1.0 / 120):
    """Every drop the pour lets out: (t out, mouth point, velocity, t landed, landing point)."""
    k = times()
    out = []
    te = k['p']
    while te < k['let']:
        rising = abs(tilt_at(te + 0.02)) < abs(tilt_at(te)) - 0.4      # tipping back faster than 20 deg/s
        if abs(tilt_at(te)) >= FLOW_AT and not rising:
            M, ax = mouth_world(te)
            H, H2 = world_hand(te, 'R'), world_hand(te + 0.02, 'R')
            if M is not None and H is not None and H2 is not None:
                flow = min(1.0, (abs(tilt_at(te)) - FLOW_AT) / 15 + 0.3)
                # the liquid is not spun with the glass: it leaves along the neck with the HAND's speed, and stops
                # once he tips the bottle back (the mouth swinging up threw drops 0.6 m up and off: 18 Dec look)
                v = ax * EXIT * flow + (H2 - H) / 0.02
                A, Bq, Cq = -0.5 * G, v[1], M[1] - TOP
                s = (-Bq - math.sqrt(max(0.0, Bq * Bq - 4 * A * Cq))) / (2 * A)
                land = M + v * s + np.array((0, -0.5 * G * s * s, 0))
                out.append((te, M, v, te + s, land))
        te += dt
    return tuple(out)


def on_bill(x, z):
    cx, cz, w, d, turn = film().PAPER
    a = math.radians(turn)
    dx, dz = x - cx, z - cz
    u = dx * math.cos(a) + dz * math.sin(a)
    v = -dx * math.sin(a) + dz * math.cos(a)
    return abs(u) <= w / 2 and abs(v) <= d / 2


def on_desk(x, z):
    return DESK_X[0] + 0.02 <= x <= DESK_X[1] - 0.02 and DESK_Z[0] + 0.02 <= z <= DESK_Z[1] - 0.02


def wet_disks(t):
    """[(x, z, r)] the patch at t: each landed drop spreading to WET_R over about 0.6 s."""
    return [(L[0], L[2], 0.035 * (1 - math.exp(-(t - tl) / 0.25)))
            for _, _, _, tl, L in pour_drops() if tl <= t]


def wet_on_bill(t):
    ds = [d for d in wet_disks(t) if on_bill(d[0], d[1])]
    return min(1.0, len(ds) / 30.0)


def draw_wet(im, c, t, where='desk'):
    """The patch: dark wet wood on the top; on the bill, a grey soak (drawn after the bill)."""
    F = film()
    col = (46, 24, 10) if where == 'desk' else (168, 160, 136)
    sheen = (150, 112, 70) if where == 'desk' else (226, 224, 214)
    disks = [d for d in wet_disks(t) if d[2] >= 0.003 and (where == 'paper') == on_bill(d[0], d[1])]
    y = 0.7615 if where == 'desk' else 0.7668
    for x, z, r in disks:                              # darker than before: the patch must read (critique r1)
        F.MS.poly(im, c, [(x + r * math.cos(v), y, z + r * math.sin(v))
                          for v in np.linspace(0, 2 * math.pi, 10)[:-1]], col, None, 0)
    for x, z, r in disks[::5]:                         # a wet shine: small light glints on the patch
        F.MS.poly(im, c, [(x - 0.3 * r + 0.35 * r * math.cos(v), y + 0.0002, z - 0.2 * r + 0.12 * r * math.sin(v))
                          for v in np.linspace(0, 2 * math.pi, 8)[:-1]], sheen, None, 0)


def stream_item(t):
    """The falling kerosene: one line through the drops in the air, in order (broken where the flow stopped)."""
    F = film()
    from ed import INK
    flying = []
    for te, M, v, tl, L in pour_drops():
        if te <= t < tl:
            a = t - te
            flying.append((te, M + v * a + np.array((0, -0.5 * G * a * a, 0))))
        elif te > t:
            break

    def draw(im, c):
        if len(flying) < 2:
            return
        k = im.size[0] / 1080.0
        d = ImageDraw.Draw(im)
        runs, cur, last = [], [], None
        for te, w in flying:
            if last is not None and te - last > 0.02:
                runs.append(cur)
                cur = []
            cur.append(w)
            last = te
        runs.append(cur)
        for run in runs:
            if len(run) < 2:
                continue
            q = [tuple(v * k for v in c.project(tuple(w))[0]) for w in reversed(run)]
            wd = max(4, int(0.026 * c.project(tuple(run[0]))[1] * k))   # 1.5x life like the bottle: reads at phone size (critique r1)
            d.line(q, fill=INK + (255,), width=wd + int(3 * k), joint='curve')
            d.line(q, fill=FUEL + (255,), width=wd, joint='curve')
    zz = float(np.mean([w[2] for _, w in flying])) if flying else 2.8
    return (0.0, zz - 0.01, draw)


# ---------------------------------------------------------------------------------------------- bottle and match falling
def bottle_fall_item(t):
    """Let go low at his right side (k['let']), the bottle drops straight down behind the desk: drawn as held (its
    look and its 1.5x size), and only where the desk does not hide it (above the desk top's far edge on screen)."""
    k = times()
    x, z = spot()
    W0 = np.array((x + 0.24, 0.88, z + 0.06))            # at his hip, just behind the desk's far edge (z 3.485)
    a = t - k['let']
    W = W0 + np.array((0, -0.5 * G * a * a, 0))
    s = place(x, z)[2]

    def draw(im, c):
        kk = im.size[0] / 1080.0
        (X, Y), _ = c.project(tuple(W))
        (_, Yb), _ = c.project((float(W[0]), TOP, DESK_Z[1]))
        u = s / (V.M_PER_UNIT * height() / 1.75) * _k('bottle')
        lay = Image.new('RGBA', im.size, (0, 0, 0, 0))
        Q = lambda x_, y_: (X + x_ * u, Y - y_ * u)        # noqa: E731
        bottle_shapes(FramePen(ImageDraw.Draw(lay), kk), Q, 0.0, fill=FILL_LEFT)
        cut = np.asarray(lay).copy()
        cut[int(Yb * kk):, :, 3] = 0                        # the desk hides it below its far edge
        im.alpha_composite(Image.fromarray(cut))
    return (W[0], W[2], draw)


def bottle_desk_item(t):
    """The bottle stood upright on the desk where he let it go (P()['put']: its fist point), for the rest of the film."""
    W = np.asarray(P()['put'], float)
    s = place(*spot())[2]

    px = P().get('put_px')                               # where his hand last DREW it (plan: a frame before let-go)

    def draw(im, c):
        kk = im.size[0] / 1080.0
        (X, Y) = px if px else c.project(tuple(W))[0]
        u = s / (V.M_PER_UNIT * height() / 1.75) * _k('bottle')
        Q = lambda x_, y_: (X + x_ * u, Y - y_ * u)        # noqa: E731
        bottle_shapes(FramePen(ImageDraw.Draw(im), kk), Q, 0.0, fill=FILL_LEFT)
    return (W[0], film().MS.DESK[1] - 0.04, draw)     # sorted ON the desk top (its own z drew it under the desk: a
    #                                                    2-frame pop at the let-go, 18 Dec)


def put_px():
    """The drawn fist's frame point (1080 wide) the frame before the let-go: the standing bottle starts exactly where
    the held one was drawn (the room point drew it a few cm off: a jump at the let-go, 18 Dec look)."""
    F = film()
    REC.pop('fist', None)
    F.picture(times()['let'] - 0.01)
    return [round(float(v), 2) for v in REC['fist']] if 'fist' in REC else None


def match_fall():
    """(release point, velocity, landing time, landing point) of the dropped match: let go with the hand's speed."""
    k = times()
    H, H2 = world_hand(k['rel'] - 0.002, 'R'), world_hand(k['rel'], 'R')
    if H2 is None:
        return None
    head = H2 + np.array((0, MATCH_L * _k('match'), 0))     # the head as drawn: straight up from the fist
    v = (H2 - H) / 0.002 if H is not None else np.zeros(3)  # the hand's speed AT the let-go (a 0.02 s step read
    #                                                         0.3 m/s off the ease's tail and threw it 8 cm)
    A, Bq, Cq = -0.5 * G, v[1], head[1] - TOP
    s = (-Bq - math.sqrt(max(0.0, Bq * Bq - 4 * A * Cq))) / (2 * A)
    land = head + v * s + np.array((0, -0.5 * G * s * s, 0))
    return head, v, k['rel'] + s, land


def match_fall_item(t):
    mf = match_fall()
    k = times()
    if mf is None:
        return None
    head, v, tl, land = mf
    a = min(t, tl) - k['rel']
    W = head + v * a + np.array((0, -0.5 * G * a * a, 0)) if t < tl else land
    th = math.radians(90.0 * min(1.0, a / max(1e-3, tl - k['rel'])))    # head-up as held -> lying flat on landing
    lie = np.array((-0.94, 0.0, 0.34))                    # the way it falls over (across the desk)
    tail = W + MATCH_L * _k('match') * (np.array((0, -math.cos(th), 0)) + lie * math.sin(th))
    s = place(*spot())[2]

    class Pen:                                           # the flame drawn with frame px (vetoed's flame shapes)
        def __init__(self, d, kk):
            self.d, self.k = d, kk

        def poly(self, pts, col, line=None, lw=0):
            q = [(x * self.k, y * self.k) for x, y in pts]
            self.d.polygon(q, fill=col + (255,))
            if line:
                self.d.line(q + [q[0]], fill=line + (255,), width=max(1, int(lw * self.k)))

    def draw(im, c):
        from ed import INK
        kk = im.size[0] / 1080.0
        (X, Y), _ = c.project(tuple(W))
        u = s / (V.M_PER_UNIT * height() / 1.75) * _k('match')
        e, _ = c.project(tuple(tail))
        d = ImageDraw.Draw(im)
        d.line([(X * kk, Y * kk), (e[0] * kk, e[1] * kk)], fill=INK + (255,), width=int(4 * kk))
        d.line([(X * kk, Y * kk), (e[0] * kk, e[1] * kk)], fill=MATCH + (255,), width=int(2.2 * kk))
        if t < tl + 0.3:
            flame(Pen(d, kk), (X, Y), FLAME_M * u, t, seed=3)
    return (W[0], W[2] - 0.02, draw)


# ---------------------------------------------------------------------------------------------- the fire
@functools.lru_cache(None)
def fire_cells_base():
    """The wet patch in CELL cells, each with the time the flame front reaches it from where the match landed."""
    mf = match_fall()
    if mf is None:
        return ()
    _, _, tl, land = mf
    cells = {}
    for _, _, _, _, L in pour_drops():
        cells.setdefault((round(L[0] / CELL), round(L[2] / CELL)), []).append(L)
    out = []
    for key, ws in cells.items():
        c = np.mean(ws, 0)
        t_on = tl + math.dist((c[0], c[2]), (land[0], land[2])) / SPREAD
        r2 = np.random.default_rng(abs(key[0] * 977 + key[1] * 31))
        hmax = 0.42 * r2.uniform(0.75, 1.2) * min(1.0, 0.55 + 0.12 * len(ws))
        out.append((c, t_on, hmax, int(r2.integers(1, 9999))))
    return tuple(out)


def fire_item(t):
    """The kerosene alight from where the match landed (the hook for vetoed.fire_item)."""
    F = film()
    cells = []
    for c, t_on, hmax, seed in fire_cells_base():
        age = t - t_on
        if age > 0:
            h = hmax * (1 - math.exp(-age * 4.0)) + (0.1 * math.exp(-age * 6) if age < 0.4 else 0.0)
            cells.append((c, h, seed))

    def draw(im, c):
        kk = im.size[0] / 1080.0
        lay = Image.new('RGBA', im.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(lay)
        for w, h, seed in sorted(cells, key=lambda q: -q[0][2]):          # far first
            (x, y), k = c.project((w[0], TOP, w[2]))
            F.MV.flames(d, x * kk, y * kk, CELL * 1.6 * k * kk, h * k * kk, t, seed, n=3, lw=2.0 * kk)
        im.alpha_composite(lay)
    zs = [q[0][2] for q in cells] or [2.7]
    return (0.0, min(zs) - 0.05, draw)


def items(t):
    """Everything the pour and match leave in the room at t, for vetoed.people_at (not the fire: fire_item)."""
    k = times()
    out = []
    if k['p'] <= t < k['let'] + 0.5:
        out.append(stream_item(t))
    if t >= k['let']:
        out.append(bottle_desk_item(t))
    if k['rel'] <= t < k['f'] + 1.5:
        it = match_fall_item(t)
        if it:
            out.append(it)
    return out


# ---------------------------------------------------------------------------------------------- 3 the judge
_HEADBOX = {}


def head_box():
    """The drawn head WITH its hair (MS.put, as the film draws him): (left, top, right, bottom) px from the head
    solid's centre on screen."""
    if 'b' not in _HEADBOX:
        F = film()
        x, z = spot()
        j = V.standing(sp())
        lay = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0))
        import burnham as B
        import body
        keep = B.SS, body.SS
        B.SS = body.SS = 1
        try:
            F.MS.put(lay, cam(), sp(), x, z, 180.0, dict(j, props=[]), 0.0)
        finally:
            B.SS, body.SS = keep
        a = np.asarray(lay)[..., 3] > 0
        head = [q for q in body_solids(j) if q.part == 'head'][0]
        (hx, hy), k = scr(head.a)
        (_, ny), _ = scr((x, 1.45, z))
        rows = np.where(a[:int(ny)].any(1))[0]
        top = rows.min()
        band = a[top:int(hy + head.r * k)]
        cols = np.where(band.any(0))[0]
        _HEADBOX['b'] = (cols.min() - hx, top - hy, cols.max() - hx, head.r * k)
    return _HEADBOX['b']


def _in_head(q, hc, pad):
    l, t, r, b = head_box()
    return hc[0] + l - pad < q[0] < hc[0] + r + pad and hc[1] + t - pad < q[1] < hc[1] + b + pad


def _pt_seg2(p, a, b):
    ab = b - a
    u = 0.0 if not ab.dot(ab) else max(0.0, min(1.0, float((p - a).dot(ab) / ab.dot(ab))))
    return float(np.linalg.norm(p - (a + ab * u))), u


def prop_solids(t, j):
    """The props in his hands as solids, at their DRAWN size, where the camera sees them (the hand's depth)."""
    k = times()
    out = []
    names = {getattr(p, '__qualname__', '') for p in j.get('props', [])}
    hs = {q.part: np.asarray(q.a, float) for q in body_solids(j) if q.part in ('handR', 'handL')}
    H = hs.get('handR')                                  # the DRAWN hand, whatever frame its key is in
    if any('bottle_prop' in n for n in names) and H is not None:
        M, ax = mouth_world(t, H)
        base = H - ax * BOTTLE_BASE * _k('bottle')
        out.append(C.capsule('prop', 'bottle', base, M, BOTTLE_HW * _k('bottle')))
    L = hs.get('handL')
    if any('box_prop' in n for n in names) and L is not None:
        out.append(C.capsule('prop', 'box', L - (0.03, 0, 0), L + (0.03, 0, 0), 0.02 * _k('match')))
    if any('match_prop' in n for n in names) and H is not None:
        out.append(C.capsule('prop', 'match', H, H + (0, MATCH_L * _k('match'), 0), 0.006 * _k('match')))
    return out


def faults(t, j=None):
    """Every test on the pose the film draws at t (the hook as vetoed.trump_pose runs it)."""
    F = film()
    k = times()
    if j is None:
        how, (x, z) = F.trump_at(t)
        walking = math.dist((x, z), spot()) > 0.02
        j, _ = F.trump_pose(t, F.trump_sp(t), walking)
        if walking:
            return []                                       # walking in: the carry is board 2's held pose
    out = []
    # REACH: each hand's target within its arm, and the drawn fist on it
    for side in 'LR':
        q = j.get('_tgt', {}).get(side)
        if q is None:
            continue
        L = V.F.UPPER * 0.98 + V.F.FORE * 0.98 + V.F.HAND.get(j['hand'].get(side, 'fist'), 14)
        r = math.dist(j['sh' + side], q) / L
        down = (q[1] - j['sh' + side][1]) / (math.dist(j['sh' + side], q) or 1)
        if r > REACH_MAX and down < 0.9:                   # a hanging arm is straight (his rest pose: 0.99)
            out.append(f'REACH his {side} arm stretched to {r:.2f} of its length')
    body = body_solids(j)
    desk = desk_solids()
    props = prop_solids(t, j)
    by = {s.part: s for s in body}
    holder = dict(bottle='R', match='R', box='L')
    wrists = [np.asarray(s.b, float) for s in body if s.part.startswith('forearm')]
    for pr in props:
        for s in body:
            if s.part.startswith('hand'):
                continue                                    # the hand holds it (the fist round it)
            if s.part == 'forearm' + holder[pr.part]:       # only the wrist end may touch what the fist holds (the
                a_, b_ = np.asarray(s.a, float), np.asarray(s.b, float)   # whole forearm was excused: Sam, 18 Dec,
                n_ = np.linalg.norm(b_ - a_)                # the bottle's neck up through his arm, never flagged)
                if n_ <= WRIST + 0.01:
                    continue
                s = C.capsule('body', s.part, a_, b_ - (b_ - a_) / n_ * WRIST, s.r)
            o = C.overlap(pr, s)
            if o > TOUCH:
                out.append(f'THROUGH the {pr.part} into his {s.part} by {o * 100:.0f} cm')
        for d in desk:
            o = C.overlap(pr, d)
            if o > TOUCH:
                out.append(f'THROUGH the {pr.part} into the desk {d.part} by {o * 100:.0f} cm')
    for side in 'LR':
        for limb in ('forearm' + side, 'hand' + side, 'arm' + side):
            if limb not in by:
                continue
            for core in ('head', 'body'):
                if limb.startswith('arm') and core == 'body':
                    continue
                for s in body:
                    if s.part == core:
                        o = C.overlap(by[limb], s)
                        if o > TOUCH:
                            out.append(f'THROUGH his {limb} into his own {core} by {o * 100:.0f} cm')
                            break
            for d in desk:
                o = C.overlap(by[limb], d)
                lim = TOUCH + (0.03 if j['hand'].get(side) == 'palm' and limb.startswith('hand') else 0.0)
                if o > lim:
                    out.append(f'THROUGH his {limb} into the desk {d.part} by {o * 100:.0f} cm')
    for side in 'LR':                                       # the elbow itself never inside his body (the upper
        if 'arm' + side not in by:                          # arm may lie along his side, so it is not tested)
            continue
        el = np.asarray(by['arm' + side].b, float)
        for s in body:
            if s.part == 'body':
                dd, _ = _pt_seg2(el, np.asarray(s.a, float), np.asarray(s.b, float))
                if s.r - dd > TOUCH:
                    out.append(f'THROUGH his {side} elbow into his own body by {(s.r - dd) * 100:.0f} cm')
                    break
    for s in body:
        if s.part in ('head', 'body'):
            for d in desk:
                o = C.overlap(s, d)
                if o > TOUCH and s.part == 'head':
                    out.append(f'THROUGH his head into the desk by {o * 100:.0f} cm')
    # FACE: no arm, hand or prop over his head and hair on screen
    head = by['head']
    hc, kh = scr(head.a)
    for s in body:
        if s.part.startswith(('arm', 'forearm', 'hand')):
            a, ka = scr(s.a)
            b, _ = scr(s.b)
            if any(_in_head(a + (b - a) * u, hc, s.r * ka + CLEAR_PX) for u in np.linspace(0, 1, 9)):
                out.append(f'FACE his {s.part} over his head on screen')
    for pr in props:
        a, ka = scr(pr.a)
        b, _ = scr(pr.b)
        if any(_in_head(a + (b - a) * u, hc, pr.r * ka + CLEAR_PX) for u in np.linspace(0, 1, 9)):
            out.append(f'FACE the {pr.part} over his head on screen')
    # LAYER: a prop drawn over him is nearer the lens where it covers him
    camp = np.asarray(cam().pos, float)
    for pr in props:
        for u in np.linspace(0, 1, 7):
            p = pr.a + (pr.b - pr.a) * u
            if any(np.linalg.norm(p - w) < 0.09 for w in wrists):
                continue                                    # in the fist: the kit draws the hand over it
            q, _ = scr(p)
            dp = float(np.linalg.norm(p - camp))
            for s in body:
                if s.part.startswith('hand'):
                    continue
                a, ka = scr(s.a)
                b, _ = scr(s.b)
                dd, v = _pt_seg2(q, a, b)
                if dd < s.r * ka:
                    front = float(np.linalg.norm(s.a + (s.b - s.a) * v - camp)) - s.r
                    if dp > front + 0.01:
                        out.append(f'LAYER the {pr.part} drawn over his {s.part} but behind it')
    return sorted(set(out))


def physics_faults():
    """ON (rule 5): every drop lands on the desk top, the first on the bill, most of the pour over the bill or the
    desk round it; the match lands on the wet; the bottle is let go below where the desk hides it."""
    out = []
    drops = pour_drops()
    if not drops:
        return ['ON no kerosene leaves the bottle']
    off = [d for d in drops if not on_desk(d[4][0], d[4][2])]
    if off:
        out.append(f'ON {len(off)} of {len(drops)} drops land off the desk top')
    if not on_bill(drops[0][4][0], drops[0][4][2]):
        out.append(f'ON the first drop lands at ({drops[0][4][0]:.2f}, {drops[0][4][2]:.2f}), not on the bill')
    bill = sum(on_bill(d[4][0], d[4][2]) for d in drops)
    if bill < 0.25 * len(drops):
        out.append(f'ON only {bill} of {len(drops)} drops land on the bill')
    mf = match_fall()
    if mf is None:
        out.append('ON the match is not let go from a hand in the room')
    else:
        land = mf[3]
        near = min(math.dist((land[0], land[2]), (d[4][0], d[4][2])) for d in drops)
        if near > 0.04:
            out.append(f'ON the match lands {near * 100:.0f} cm from the nearest kerosene')
        if abs(mf[2] - film().T['fire']) > 0.05:
            out.append(f'ON the match lands at {mf[2]:.2f}, not at the fire ({film().T["fire"]:.2f})')
    return out


# ---------------------------------------------------------------------------------------------- 6 the check
def span():
    k = times()
    return k['i'], k['end']


def scan(log=print):
    t0, t1 = span()
    f = MP.scan(lambda t: faults(t), t0, t1)
    for t, fs in f.items():
        log(f'  {t:.3f} s  ' + '; '.join(fs)[:220])
    return f


# ---------------------------------------------------------------------------------------------- 2 the tries, 4 plan
POUR_TRIES = dict(y=(1.05, 1.12, 1.20), lean=(12.0, 16.0, 20.0, 24.0),
                  tilt=(145.0, 155.0, 165.0, -145.0, -155.0, -165.0),   # held up before him, tipped nearly upside down (Sam, 18 Dec:
                  #   "lift the bottle up in front of him and pour"; 130 swung it under his arm across his body)
                  ax=(0.22, 0.30, 0.38), az=(2.72, 2.78, 2.84), bx=(-0.10, -0.02, 0.06),
                  up=(-15.0, 0.0, 15.0))            # upright again leaning away from his elbow, not into his forearm
CARRY_TRIES = [(150, 300, 150), (160, 320, 180), (140, 280, 200), (170, 330, 160), (130, 300, 220), (160, 280, 170),
               (150, 360, 120)]                   # his mark is inside the desk (film's known fault): carry above it
PUT_TRIES = dict(x=(0.36, 0.42, 0.48), z=(3.00, 3.08, 3.16, 3.24), lean=(8.0, 14.0, 20.0))


def pour_try(g):
    y, lean, tilt, ax, az, bx, up = g
    return dict(pour_a=(ax, y, az), pour_b=(bx, y, az + 0.05), lean=lean, tilt=tilt, up_tilt=up)


def judge_carry(g, _spot):
    """The bottle carried in at his side (the walk's held pose, the same arm at his mark): bottle vs his arm and body."""
    set_try(dict(carry=tuple(g)))
    bad = faults(times()['m'])
    return ('; '.join(sorted(set(bad)))[:300], 0.0) if bad else ('ok', -abs(g[1] - 400) / 100.0)


def judge_put(g, _spot, base=None):
    """The bottle stood on the desk after the pour: tipped back, carried there, let go, the hand away."""
    x, z, ln = g
    set_try(dict(base or {}, put=(x, round(TOP + BOTTLE_BASE * _k('bottle'), 3), z), put_lean=ln))
    k = times()
    bad = []
    for t in np.arange(k['up'], k['box'], 1 / 24):
        bad += faults(float(t))
    if bad:
        return '; '.join(sorted(set(bad)))[:300], 0.0
    return 'ok', round(-ln / 100.0 - abs(z - 3.1), 3)


def judge_pour(g, _spot, base=None):
    """One pour: the body at the tip, across the sweep and tipped back; the kerosene's landing (ON)."""
    set_try(dict(base or {}, **pour_try(g)))
    k = times()
    bad = []
    for t in (k['m'], (k['m'] + k['p']) / 2, k['p'], (k['p'] + k['full']) / 2,
              k['full'], (k['full'] + k['sweep']) / 2, k['sweep'], (k['sweep'] + k['up']) / 2,
              k['up'] - 0.06, k['up']):        # the tip back too (a high pour swung the bottle over his face)
        bad += faults(t)
    bad += [f for f in physics_faults() if 'match' not in f]
    if bad:
        return '; '.join(sorted(set(bad)))[:300], 0.0
    drops = pour_drops()
    on = sum(on_bill(d[4][0], d[4][2]) for d in drops) / len(drops)
    xs = [d[4][0] for d in drops]
    vx = [d[2][0] for d in drops if abs(d[2][0]) > 0.05]
    hook = min(sum(v > 0 for v in vx), sum(v < 0 for v in vx)) / max(1, len(vx))   # drops thrown both ways: the
    #   stream bends back on itself (a hook that read as a saw, critique r1 and r2): the neck must lead the sweep
    return 'ok', round(on + 1.5 * (max(xs) - min(xs)) - g[1] / 100.0 + 2 * (g[0] - 1.0) - 3 * hook, 3)   # on the bill, wider, less
    #  bent, and the mouth well above the desk (a 13 cm stream did not read at phone size: critique r1)


def drop_tries():
    """Where the lit match is let go: over the wet (each 6 cm cell's middle), at two heights, three leans."""
    pts = [(round(d[4][0], 3), round(d[4][2], 3)) for d in pour_drops()[::8] if 0.0 <= d[4][0] <= 0.3]
    return [(x, y, z, ln) for x, z in pts for y in (1.02, 1.07, 1.12) for ln in (14.0, 19.0, 24.0)]


def aim_drop(base, x, y, z, ln):
    """The fist's let-go point whose falling HEAD lands on (x, z) (the try names where it lands, not the fist)."""
    d = [x, y, z]
    for _ in range(3):
        set_try(dict(base or {}, drop=tuple(d), drop_lean=ln))
        mf = match_fall()
        if mf is None:
            break
        d[0] += x - mf[3][0]
        d[2] += z - mf[3][2]
    set_try(dict(base or {}, drop=tuple(round(v, 4) for v in d), drop_lean=ln))
    return tuple(round(v, 4) for v in d)


def judge_drop(g, _spot, base=None):
    x, y, z, ln = g
    aim_drop(base, x, y, z, ln)
    k = times()
    bad = []
    for t in (k['held'] + 0.1, k['rel'] - 0.08, k['rel'] - 0.01):
        bad += faults(t)
    bad += [f for f in physics_faults() if 'match' in f]
    if bad:
        return '; '.join(sorted(set(bad)))[:300], 0.0
    mf = match_fall()
    return 'ok', round(-math.dist((mf[3][0], mf[3][2]), film().PAPER[:2]) - ln / 100.0, 3)


BOX_TRIES = dict(x=(-0.14, -0.08, -0.02), y=(1.14, 1.20, 1.26), z=(2.96, 3.04, 3.12))


def judge_box(g, _spot, base=None):
    """Where the left hand holds the matchbox (the right takes a match, strikes on its strip, holds it up): every
    24th of a second from the bottle's let-go to the match's."""
    set_try(dict(base or {}, box=tuple(g)))
    k = times()
    bad = []
    for t in np.arange(k['let'], k['rel'] + 0.01, 1 / 24):
        bad += faults(float(t))
    if bad:
        return '; '.join(sorted(set(bad)))[:300], 0.0
    return 'ok', round(g[2] - abs(g[0] + 0.08) - abs(g[1] - 1.20), 3)   # near him, centred, chest-low


def plan(log=print):
    import itertools
    film()
    vc = MP.sweep(CARRY_TRIES, (spot()[1],), judge_carry, procs=4)
    okc = sorted([(sh, g) for (g, _), (v, sh) in vc.items() if v == 'ok'], reverse=True)
    log(f'carry: {len(okc)} of {len(CARRY_TRIES)} tries pass')
    if not okc:
        for (g, _), (v, _) in vc.items():
            log(f'  {g}: {v[:160]}')
        return None
    carry = dict(carry=okc[0][1])
    T = POUR_TRIES
    tries = list(itertools.product(T['y'], T['lean'], T['tilt'], T['ax'], T['az'], T['bx'], T['up']))
    vp = MP.sweep(tries, (spot()[1],), functools.partial(judge_pour, base=carry), procs=4)
    ok = sorted([(sh, g) for (g, _), (v, sh) in vp.items() if v == 'ok'], reverse=True)
    log(f'pour: {len(ok)} of {len(tries)} tries pass')
    if not ok:
        why = {}
        for (g, _), (v, _) in vp.items():
            for f in v.split('; '):
                why[f.split(' by ')[0][:70]] = why.get(f.split(' by ')[0][:70], 0) + 1
        for f, n in sorted(why.items(), key=lambda q: -q[1])[:12]:
            log(f'  {n:4d}  {f}')
        return None
    pour = dict(carry, **pour_try(ok[0][1]))
    log(f'pour chosen: {pour} (score {ok[0][0]})')
    pt = list(itertools.product(PUT_TRIES['x'], PUT_TRIES['z'], PUT_TRIES['lean']))
    vq = MP.sweep(pt, (spot()[1],), functools.partial(judge_put, base=pour), procs=4)
    okq = sorted([(sh, g) for (g, _), (v, sh) in vq.items() if v == 'ok'], reverse=True)
    log(f'put: {len(okq)} of {len(pt)} tries pass')
    if not okq:
        why = {}
        for (g, _), (v, _) in vq.items():
            for f in v.split('; '):
                why[f.split(' by ')[0][:70]] = why.get(f.split(' by ')[0][:70], 0) + 1
        for f, n in sorted(why.items(), key=lambda q: -q[1])[:12]:
            log(f'  {n:4d}  {f}')
        return None
    x_, z_, ln_ = okq[0][1]
    pour.update(put=(x_, round(TOP + BOTTLE_BASE * _k('bottle'), 3), z_), put_lean=ln_)
    log(f'put chosen: {pour["put"]} lean {ln_}')
    set_try(pour)
    dt = drop_tries()
    vd = MP.sweep(dt, (spot()[1],), functools.partial(judge_drop, base=pour), procs=4)
    okd = sorted([(sh, g) for (g, _), (v, sh) in vd.items() if v == 'ok'], reverse=True)
    log(f'drop: {len(okd)} of {len(dt)} tries pass')
    if not okd:
        why = {}
        for (g, _), (v, _) in vd.items():
            for f in v.split('; '):
                why[f.split(' by ')[0][:70]] = why.get(f.split(' by ')[0][:70], 0) + 1
        for f, n in sorted(why.items(), key=lambda q: -q[1])[:12]:
            log(f'  {n:4d}  {f}')
        return None
    x, y, z, ln = okd[0][1]
    chosen = dict(pour, drop=aim_drop(pour, x, y, z, ln), drop_lean=ln)
    bt = list(itertools.product(BOX_TRIES['x'], BOX_TRIES['y'], BOX_TRIES['z']))
    vb = MP.sweep(bt, (spot()[1],), functools.partial(judge_box, base=chosen), procs=4)
    okb = sorted([(sh, g) for (g, _), (v, sh) in vb.items() if v == 'ok'], reverse=True)
    log(f'box: {len(okb)} of {len(bt)} tries pass')
    if not okb:
        why = {}
        for (g, _), (v, _) in vb.items():
            for f in v.split('; '):
                why[f.split(' by ')[0][:70]] = why.get(f.split(' by ')[0][:70], 0) + 1
        for f, n in sorted(why.items(), key=lambda q: -q[1])[:12]:
            log(f'  {n:4d}  {f}')
        return None
    chosen['box'] = okb[0][1]
    log(f'box chosen: {chosen["box"]}')
    vd |= vb
    log(f'drop chosen: {chosen["drop"]} lean {ln}')
    json.dump({k: (list(v) if isinstance(v, tuple) else v) for k, v in chosen.items()}, open(PLAN_FILE, 'w'),
              indent=1)
    OVERRIDE.clear()
    _plan_file.cache_clear()
    set_try({})
    chosen['put_px'] = put_px()
    log(f'put drawn at {chosen["put_px"]}')
    json.dump({k: (list(v) if isinstance(v, tuple) else v) for k, v in chosen.items()}, open(PLAN_FILE, 'w'),
              indent=1)
    _plan_file.cache_clear()
    f = scan(log)
    pf = physics_faults()
    log(f'scan: {len(f)} fault times; physics: {"; ".join(pf) or "ok"}')
    allv = {('pour', str(g)): v for (g, _), v in vp.items()} | {('drop', str(g)): v for (g, _), v in vd.items()}
    k = times()
    MP.record('vetoed', 'kerosene pour, matchbox, strike, drop (practice)', allv,
              [('walk in with the bottle', k['i']), ('tip over the bill', k['p']), ('sweep across the desk', k['full']),
               ('bottle let go at his side', k['let']), ('matchbox from his pocket', k['b']), ('strike', k['s']),
               (f'match let go over the wet at ({x:.2f}, {z:.2f})', k['rel']), ('fire', k['f'])],
              note=f'notes/learn/vetoed-props/pourmatch.py; he stands on the film mark {spot()}; scan faults: '
                   f'{len(f)}; physics: {"; ".join(pf) or "ok"}')
    return chosen, f


def still(t, out):
    F = film()
    F.still(t).save(out, quality=92)
    return out


def near(t, out, box=None):
    """One frame at full size, cropped round his hands and the desk top (the look, rule 102 step 8)."""
    F = film()
    im = F.picture(t).convert('RGB')
    kk = im.size[0] / 1080.0
    x0, y0, x1, y1 = box or (140, 700, 940, 1300)
    im.crop((int(x0 * kk), int(y0 * kk), int(x1 * kk), int(y1 * kk))).save(out)
    return out


if __name__ == '__main__':
    sys.modules['pourmatch'] = sys.modules['__main__']    # the film's hook must use THIS copy (the tries' numbers)
    a = sys.argv[1:]
    if a and a[0] == 'plan':
        plan()
    elif a and a[0] == 'scan':
        print(f'{len(scan())} fault times')
        print('\n'.join(physics_faults()) or 'physics: ok')
    elif a and a[0] == 'still':
        print(still(float(a[1]), a[2]))
    elif a and a[0] == 'near':
        print(near(float(a[1]), a[2]))
