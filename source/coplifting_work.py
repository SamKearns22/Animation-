#!/usr/bin/env python3
"""MAP  The employee's work behind the manager (Coplifting, chat 8; Sam's brief row 6: "stressed in the background
making coffees, taking trays out the holding oven, attending to her tasks"; Sam on the board, 7 Dec: "the employee
never moves").

She is seen only in camera A, from behind, so every task is one that reads from behind (rule 64): an arm up to the
coffee machine's screen, a cup lifted out and set down at her side, the oven door pulled down, her lean into the
oven, a tray carried side-on. Every thing she moves comes from somewhere and goes somewhere (Sam's grab notes: no
product appearing in a hand or vanishing in the air): the cup she lifts out stays on the counter; the fresh cup comes
off the stack by the milk jug; the tray leaves the oven (its `trays` goes down) and stays on the worktop; the door
she opens is shut again. Her hands land on each thing with the touching tool (check_thing every frame they touch).

  ROUND ............. her afternoon: ('walk', place, t) sets off at t; ('do', task, t) starts a task at t (None: on
                      arrival). Places: STAND_AT (x, depth, facing). Tasks: coffee, check (the oven: open, half out,
                      back, shut), fetch (a tray out of the oven, carried), set (the tray down on the worktop), shut
                      (the oven door), tidy (straightening the rolls on the worktop tray, loops till she leaves)
  timeline() ........ ROUND as timed pieces: (t0, t1, kind, what)
  at(t) ............. everything at t: where she stands, the task and its time, the door, the trays, the cups
  pose(...) ......... her joints at t (and what her hands touch, to check after drawing)
  things(...) ....... the loose things at t drawn in the room: cups set down, the tray on the worktop
  pieces(D, t) ...... the shop pieces' settings at t (the oven's door and trays, the machine's cup, the cup stack)
  rehearse(out) ..... rule 8's clip: python3 source/coplifting_work.py rehearse OUT.mp4
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

PACE = 1.15                    # m/s, a brisk walk (the kit's 'brisk' gait at this stride: no sliding feet)
STAND_AT = {'coffee': (0.85, 7.55, 180.0),     # coffee machine one
            'worktop': (0.05, 7.55, 180.0),    # the worktop between the oven and the coffee
            'oven': (-0.45, 7.25, 180.0)}      # at the oven's right (it stands at camera A's left edge: centred on
                                               # it, half of her was out of the picture), back from it: its door
                                               # swings down 0.41 m towards her
ROUND = [('at', 'coffee', 0.0), ('do', 'coffee', 3.6),
         ('walk', 'oven', 6.5), ('do', 'check', 8.85), ('do', 'fetch', 13.25),
         ('walk', 'worktop', 15.3), ('do', 'set', None),
         ('walk', 'oven', 16.9), ('do', 'shut', None),
         ('walk', 'coffee', 18.5), ('do', 'coffee', 20.0), ('do', 'coffee', 23.6),
         ('walk', 'oven', 26.5), ('do', 'check', 27.95),
         ('walk', 'worktop', 31.0), ('do', 'tidy', None),
         ('walk', 'coffee', 37.5), ('do', 'coffee', 38.3),
         ('walk', 'oven', 41.2), ('do', 'check', 42.9),
         ('walk', 'worktop', 48.0), ('do', 'tidy', None),
         ('walk', 'coffee', 56.0)]
LONG = {'coffee': 2.85, 'check': 2.95, 'fetch': 1.95, 'set': 0.55, 'shut': 0.85}   # each task's length (s)
TIDY = 0.6                     # one roll straightened
CUP_SPOTS = [(0.52, 7.93), (0.52, 7.82), (0.62, 7.81), (0.44, 7.95)]   # where finished cups are set down (x, depth)
STACK = 'the cups to hand by the milk jug'
STACK_TOP, CUP_NEST = 1.22, 0.012                      # the stack's top (m) and what one cup adds to it
WORK_TRAY = (-0.05, 7.98)      # the tray's middle on the worktop
CARRY = (0.30, 1.02)           # a carried tray: its middle this far in front of her, its floor this high
SLIDE, HALF = 0.36, 0.18       # how far a tray comes out of the oven to be taken; to be looked at
JIGGLE = [(0.012, -0.006), (-0.01, 0.008), (0.008, 0.01), (-0.012, -0.004), (0.006, -0.01), (-0.008, 0.006),
          (0.011, 0.004), (-0.006, -0.009), (0.009, -0.007)]   # each roll's lie on the tray before she straightens it


def _ease(u):
    u = max(0.0, min(1.0, u))
    return u * u * (3 - 2 * u)


GLANCE = (0.5, 0.85, 1.1, 1.5)      # into a coffee (s): the look starts, is full, starts back, is back
GLANCE_DEG = 45.0


def _span(u, a, b):
    return _ease((u - a) / (b - a)) if b > a else float(u >= b)


def _dist(a, b):
    return math.hypot(a[0] - b[0], a[1] - b[1])


_TL = []


def timeline():
    """ROUND as timed pieces (t0, t1, kind, what): 'stay' at a place, 'walk' (what: (from, to, carrying)), 'do' a task
    (what: (task, place)); tidy runs till she next sets off."""
    if _TL:
        return _TL
    place, t, carrying = None, 0.0, False
    out = []
    for i, (kind_, what, t0) in enumerate(ROUND):
        if kind_ == 'at':
            place, t = what, t0
            continue
        if kind_ == 'walk':
            if t0 > t:
                out.append((t, t0, 'stay', place))
            a, b = STAND_AT[place], STAND_AT[what]
            dur = _dist(a, b) / PACE
            out.append((t0, t0 + dur, 'walk', (place, what, carrying)))
            place, t = what, t0 + dur
            continue
        start = t if t0 is None else t0
        if start < t - 1e-6:
            raise ValueError(f'the employee: {what} at {start:.2f} s starts before she is free ({t:.2f} s)')
        if start > t:
            out.append((t, start, 'stay', place))
        nxt = next((r[2] for r in ROUND[i + 1:] if r[2] is not None), 1e9)
        end = nxt if what == 'tidy' else start + LONG[what]
        if end > nxt + 1e-6:
            raise ValueError(f'the employee: {what} at {start:.2f} s runs past her next move ({nxt:.2f} s)')
        out.append((start, end, 'do', (what, place)))
        carrying = what == 'fetch' or (carrying and what != 'set')
        place, t = place, end
    out.append((t, 1e9, 'stay', place))
    _TL.extend(out)
    return _TL


def _done(task, t, at_u=None):
    """How many of `task` have reached time at_u into them by t."""
    n = 0
    for t0, t1, k, w in timeline():
        if k == 'do' and w[0] == task and t >= t0 + (at_u if at_u is not None else t1 - t0):
            n += 1
    return n


def at(t):
    """Everything about the employee's work at t: x, d, facing; seg (t0, t1, kind, what) and u (s into it); the
    oven's door (0 shut, 1 flat) and trays; the machine's cup; cups set down; the stack's top; the tray in play
    (None, or (frame, place, x, d, z, facing, rolls, cut)); what each hand does."""
    seg = next(s for s in timeline() if s[0] <= t < s[1])
    t0, t1, kind_, what = seg
    u = t - t0
    st = dict(seg=seg, u=u)
    # where she stands
    if kind_ == 'walk':
        a, b = STAND_AT[what[0]], STAND_AT[what[1]]
        w = u / (t1 - t0)
        st['x'], st['d'] = a[0] + (b[0] - a[0]) * w, a[1] + (b[1] - a[1]) * w
        st['facing'] = math.degrees(math.atan2(b[0] - a[0], -(b[1] - a[1])))
        st['walk'] = u
    else:
        place = what if kind_ == 'stay' else what[1]
        st['x'], st['d'], st['facing'] = STAND_AT[place]
    # the oven's door: open during a check, from the fetch till the shut
    door = 0.0
    for s0, s1, k, w in timeline():
        if k != 'do' or s0 > t:
            continue
        v = t - s0
        if w[0] == 'check':
            door = _span(v, 0.3, 0.7) * (1 - _span(v, 2.3, 2.7))
        elif w[0] == 'fetch':
            door = _span(v, 0.3, 0.7)
        elif w[0] == 'shut':
            door = 1 - _span(v, 0.25, 0.65)
    st['door'] = door
    fetched = _done('fetch', t, 0.95)
    st['trays'] = 3 - fetched
    # the cups
    made = [s for s in timeline() if s[2] == 'do' and s[3][0] == 'coffee']
    st['cups_down'] = sum(1 for s in made if t >= s[0] + 1.85)
    st['stack_top'] = STACK_TOP - CUP_NEST * sum(1 for s in made if t >= s[0] + 2.15)
    st['machine_cup'] = 1
    st['cup'] = None                       # a cup in her hand: its foot's plan point (x, z, d)
    st['tray'] = None
    st['on_worktop'] = _done('set', t, 0.45) > 0
    return st


def _nudges(t):
    """How far her straightening has gone by t: nudge g (one roll, g % 9) is pushed straight from 0.25 to 0.45 s
    into it; returns (nudges fully done, (g, share) of the one under way or None)."""
    done, now = 0, None
    for s0, s1, k, w in timeline():
        if k != 'do' or w[0] != 'tidy' or t <= s0:
            continue
        span = min(t, s1) - s0
        n = int(span / TIDY)
        v = span - n * TIDY
        done += n + (1 if v >= 0.45 else 0)
        if t < s1 and 0.25 <= v < 0.45:
            now = (done, _span(v, 0.25, 0.45))
    return done, now


def _rolls(t):
    """The worktop tray's rolls at t: each starts askew (JIGGLE) and lies straight once she has pushed it."""
    import places_shop as S
    done, now = _nudges(t)
    out = []
    for i, (u, v) in enumerate(S.TRAY_ROLLS):
        ju, jv = JIGGLE[i]
        part = 1.0 if i < done else (now[1] if now and now[0] % len(JIGGLE) == i else 0.0)
        out.append((u + ju * (1 - part), v + jv * (1 - part)))
    return out


def pieces(D, t):
    """Set the shop pieces' settings for t (every view: the same oven, machine and stack)."""
    st = at(t) if t is not None else None
    for v in D['views'].values():
        for it in v['items']:
            raw = it['raw']
            if it['kind'] == 'holding oven':
                raw['open'] = '%.4f' % (st['door'] if st else 0.0)
                raw['trays'] = str(_oven_trays(st) if st else 3)
            elif it['kind'] == 'coffee machine' and it.get('name') == 'coffee machine one':
                raw['cup'] = str(_machine_cup(t) if st else 1)
            elif it['kind'] == 'solid' and it.get('name') == STACK:
                raw['z'] = '0.92 to %.3f' % (st['stack_top'] if st else STACK_TOP)


def _oven_trays(st):
    """The trays the oven draws itself: all those in it, less one while a check has the top one out on its runner."""
    t0, t1, k, w = st['seg']
    if k == 'do' and w[0] == 'check' and 0.95 <= st['u'] < 2.05:
        return st['trays'] - 1
    return st['trays']


def _machine_cup(t):
    """1 when a cup stands under the spout: lifted out at 1.4 s into a coffee, a fresh one put there at 2.5 s."""
    for s0, s1, k, w in timeline():
        if k == 'do' and w[0] == 'coffee' and s0 <= t < s1:
            return 0 if 1.4 <= t - s0 < 2.5 else 1
    return 1


# ------------------------------------------------------------------------------------------------ the pose
class _Ctx:
    """The employee as placed in a view this frame: plan points to picture points and to her body's frame."""

    def __init__(self, view, L, placed, cd, unit):
        import coplifting as C
        self.view, self.L, self.placed, self.cd, self.unit, self.C = view, L, placed, cd, unit, C

    def pic(self, P):
        icx, icd = self.C.cam_xd(self.view, P[0], P[2])
        return self.L.p(icx, icd, P[1]), (self.cd - icd) / self.unit

    def body(self, P):
        pt, depth = self.pic(P)
        return self.placed.body(*pt, depth)


def _pc(kind_, name=None, view='side_a'):
    import coplifting as C
    s = C._setup()
    return next(p for p in s['PL'].pieces(s['D'], view) if p.it['kind'] == kind_ and (name is None or
                                                                                       p.it.get('name') == name))


def _rest(side):
    """A hand hanging relaxed, a little in front of the hip (torso frame)."""
    return (-150.0 if side == 'L' else 150.0, 440.0, 30.0)


def _tray_pts(cx, z, cd, facing, which):
    """Hand spots on a tray (its middle at plan (cx, cd), floor z, turned facing): 'corners' (the near edge, a
    hand's width in from each corner), 'rims' (each side's rim, halfway back), 'under' (its middle, beneath)."""
    import places_shop as S
    F = S.At(None, cx, cd, facing)
    hw, hd = S.TRAY_W / 2, S.TRAY_D / 2
    if which == 'corners':
        return {'L': F.W(-hw + 0.08, -hd, z + 0.012), 'R': F.W(hw - 0.08, -hd, z + 0.012)}
    return {'L': F.W(-hw, 0.0, z + 0.012), 'R': F.W(hw, 0.0, z + 0.012)}


def _oven_tray(st, slide):
    """The top tray drawn out of the oven by `slide` m: (x, z, d, facing) of its middle and floor."""
    oven = _pc('holding oven')
    sp = __import__('places_shop').oven_spots(oven, 0.0, st['trays'] + 1 if st['seg'][3][0] == 'fetch' and
                                              st['u'] >= 0.95 else st['trays'])
    x, z, d = sp['top']
    import places_shop as S
    return (x, z - 0.006, d + S.TRAY_D / 2 - slide, 180.0)


def _carried(st):
    """A carried tray's (x, z, d, facing): in front of her, at CARRY."""
    f = math.radians(st['facing'])
    return (st['x'] + math.sin(f) * CARRY[0], CARRY[1], st['d'] - math.cos(f) * CARRY[0], st['facing'])


def plan_hands(st):
    """What each hand does at this moment: {side: (a, b, w, contact)}: a and b are 'rest' or plan points (x, z, d),
    w the share of the way from a to b; contact: the hand is ON b (w 1) and is checked. Also the tray in play and
    the cup in hand (into st), and her lean."""
    import places_shop as S
    t0, t1, kind_, what = st['seg']
    u = st['u']
    hands = {'L': ('rest', 'rest', 0.0, False), 'R': ('rest', 'rest', 0.0, False)}
    st['lean'], st['head'] = 0.0, 0.0
    carrying = (kind_ == 'walk' and what[2]) or (kind_ == 'stay' and _holding(st))
    if carrying:
        tr = _carried(st)
        st['tray'] = (tr, None, None)
        rim = _tray_pts(tr[0], tr[1], tr[2], tr[3], 'rims')
        hands = {sd: (rim[sd], rim[sd], 1.0, True) for sd in 'LR'}
    if kind_ != 'do':
        return hands
    task = what[0]
    oven = _pc('holding oven')
    if task in ('check', 'fetch'):
        sp = S.oven_spots(oven, st['door'])
        shut = S.oven_spots(oven, 0.0)['handle']
        if u < 0.3:                                  # the door with her left hand: the oven is on her left
            hands['L'] = ('rest', shut, _span(u, 0.0, 0.3), u >= 0.3)
            st['lean'] = _door_lean(1.0) * _span(u, 0.0, 0.3)
        elif u < 0.7:
            hands['L'] = (sp['handle'], sp['handle'], 1.0, True)
            st['lean'] = _door_lean(1.0 - _span(u, 0.3, 0.7))
        slide = 0.0
        if task == 'check':
            slide = HALF * (_span(u, 0.95, 1.25) - _span(u, 1.75, 2.05))
        else:
            slide = SLIDE * _span(u, 0.95, 1.4)
        tr = _oven_tray(st, slide)
        lift = 0.0
        if task == 'fetch' and u >= 1.6:             # lifted clear, then down and in to her carrying height
            w = _span(u, 1.6, 1.95)
            c = _carried(st)
            tr = (tr[0] + (c[0] - tr[0]) * w, tr[1] + 0.03 * math.sin(math.pi * min(1.0, w * 1.6)) +
                  (c[1] - tr[1]) * _span(u, 1.7, 1.95), tr[2] + (c[2] - tr[2]) * w, 180.0)
        if u >= 0.7 and (task == 'fetch' or u < 2.05):
            out = u >= 0.95
            st['tray'] = (tr, oven, None if out or task == 'fetch' and u >= 0.95 else 0.0)
            corners = _tray_pts(tr[0], tr[1], tr[2], tr[3], 'corners')
            rims = _tray_pts(tr[0], tr[1], tr[2], tr[3], 'rims')
            for sd in 'LR':
                if u < 0.95:
                    hands[sd] = ('rest' if sd == 'R' else S.oven_spots(oven, 1.0)['handle'], corners[sd],
                                 _span(u, 0.7, 0.95), u >= 0.95)
                elif task == 'fetch' and 1.4 <= u < 1.6:
                    w = _span(u, 1.4, 1.6)
                    hands[sd] = (corners[sd], rims[sd], w, w >= 1.0)
                else:
                    hands[sd] = (rims[sd] if task == 'fetch' and u >= 1.6 else corners[sd],) * 2 + (1.0, True)
            st['lean'] = 25.0 * _span(u, 0.7, 0.95) - (19.0 * _span(u, 0.95, 1.4) if task == 'fetch' else
                                                         8.0 * _span(u, 0.95, 1.25) - 8.0 * _span(u, 1.75, 2.05))
            if task == 'fetch':
                st['lean'] -= 6.0 * _span(u, 1.6, 1.95)
        if task == 'check' and u >= 2.05:
            back = _tray_pts(*_oven_tray(st, 0.0), 'corners')['R']
            hands['R'] = (back, 'rest', _span(u, 2.05, 2.3), False)
            flat = S.oven_spots(oven, st['door'])['handle']
            if u < 2.3:
                hands['L'] = (_tray_pts(*_oven_tray(st, 0.0), 'corners')['L'], S.oven_spots(oven, 1.0)['handle'],
                              _span(u, 2.05, 2.3), u >= 2.3)
            elif u < 2.7:
                hands['L'] = (flat, flat, 1.0, True)
            else:
                hands['L'] = (S.oven_spots(oven, 0.0)['handle'], 'rest', _span(u, 2.7, 2.95), False)
            st['lean'] = (25.0 * (1 - _span(u, 2.05, 2.3)) if u < 2.3 else _door_lean(_span(u, 2.3, 2.7)) if u < 2.7
                          else _door_lean(1.0) * (1 - _span(u, 2.7, 2.95)))
    elif task == 'shut':
        sp = S.oven_spots(oven, st['door'])
        flat = S.oven_spots(oven, 1.0)['handle']
        if u < 0.25:
            hands['L'] = ('rest', flat, _span(u, 0.0, 0.25), u >= 0.25)
        elif u < 0.65:
            hands['L'] = (sp['handle'], sp['handle'], 1.0, True)
        else:
            hands['L'] = (S.oven_spots(oven, 0.0)['handle'], 'rest', _span(u, 0.65, 0.85), False)
        st['lean'] = (0.0 if u < 0.25 else _door_lean(_span(u, 0.25, 0.65)) if u < 0.65
                      else _door_lean(1.0) * (1 - _span(u, 0.65, 0.85)))
    elif task == 'set':
        c = _carried(dict(st, facing=180.0))
        w = _span(u, 0.0, 0.45)
        tr = (c[0] + (WORK_TRAY[0] - c[0]) * w, c[1] + (0.92 - c[1]) * w, c[2] + (WORK_TRAY[1] - c[2]) * w, 180.0)
        rim = _tray_pts(tr[0], tr[1], tr[2], tr[3], 'rims')
        if u < 0.45:
            st['tray'] = (tr, None, None)
            hands = {sd: (rim[sd], rim[sd], 1.0, True) for sd in 'LR'}
        else:
            hands = {sd: (rim[sd], 'rest', _span(u, 0.45, 0.55), False) for sd in 'LR'}
        st['lean'] = 15.0 * w * (1 - _span(u, 0.45, 0.55))
    elif task == 'tidy':
        rim = _tray_pts(WORK_TRAY[0], 0.92, WORK_TRAY[1], 180.0, 'rims')
        hands['L'] = (rim['L'], rim['L'], 1.0, True)
        k = int(u / TIDY)
        v = u - k * TIDY
        g = _nudges(st['seg'][0] + 1e-6)[0] + k      # this nudge's roll, counted over all her tidying
        ru, rv = _rolls(st['seg'][0] + st['u'])[g % len(JIGGLE)]
        Fw = S.At(None, WORK_TRAY[0], WORK_TRAY[1], 180.0)
        top = Fw.W(ru, rv, 0.92 + 0.012 + 0.05)
        hover = Fw.W(ru, rv - 0.04, 0.92 + 0.15)
        if v < 0.25:
            hands['R'] = (hover, top, _span(v, 0.0, 0.25), v >= 0.25)
        elif v < 0.45:
            hands['R'] = (top, top, 1.0, True)
        else:
            hands['R'] = (top, hover, _span(v, 0.45, TIDY), False)
        st['lean'] = 20.0
    elif task == 'coffee':
        m = __import__('places_shop').machine_spots(_pc('coffee machine', 'coffee machine one'))
        n = sum(1 for s in timeline() if s[2] == 'do' and s[3][0] == 'coffee' and s[0] < st['seg'][0])
        sx, sd_ = CUP_SPOTS[n % len(CUP_SPOTS)]
        spot = (sx, 0.92, sd_)
        stack = _pc('solid', STACK)
        top = ((stack.x0 + stack.x1) / 2, st['stack_top'] - 0.02, (stack.d0 + stack.d1) / 2)
        if u < 0.25:
            hands['R'] = ('rest', m['screen'], _span(u, 0.0, 0.25), u >= 0.25)
        elif u < 0.45:
            hands['R'] = (m['screen'], m['screen'], 1.0, True)
        elif u < 0.65:
            hands['R'] = (m['screen'], 'rest', _span(u, 0.45, 0.65), False)
        if GLANCE[0] <= u < GLANCE[3]:           # a look back over her shoulder at the oven (Sam, 7 Dec: the half-second
            # flick "feels robotic"): ease in, hold, ease out over a second; her head peaks at 45 degrees off the back
            # view, the middle of the three-quarter-back drawing (70 reached the side drawing: a pop)
            st['head'] = -GLANCE_DEG / 70.0 * _span(u, GLANCE[0], GLANCE[1]) * (1.0 - _span(u, GLANCE[2], GLANCE[3]))
        foot = None
        grip = lambda P: (P[0], P[1] + 0.06, P[2])                     # noqa: E731  a cup's middle above its foot
        if 1.15 <= u < 1.35:
            hands['L'] = ('rest', m['grip'], _span(u, 1.15, 1.35), u >= 1.35)
        elif 1.35 <= u < 1.9:
            w = _span(u, 1.45, 1.8)
            foot = tuple(a + (b - a) * w for a, b in zip(m['cup'], spot))
            foot = (foot[0], foot[1] + 0.04 * math.sin(math.pi * w), foot[2])
            hands['L'] = (grip(foot), grip(foot), 1.0, True)
            if u < 1.4:
                foot = None                         # still on the drip tray (the machine draws it)
            if u >= 1.85:
                foot = None                         # set down (things() draws it)
        elif 1.9 <= u < 2.1:
            hands['L'] = (grip(spot), (top[0], top[1], top[2]), _span(u, 1.9, 2.1), u >= 2.1)
        elif 2.1 <= u < 2.6:
            w = _span(u, 2.2, 2.5)
            s_foot = (top[0], top[1] - 0.06, top[2])           # its middle where the hand closed on it
            foot = tuple(a + (b - a) * w for a, b in zip(s_foot, m['cup']))
            foot = (foot[0], foot[1] + 0.05 * math.sin(math.pi * w), foot[2])
            hands['L'] = (grip(foot), grip(foot), 1.0, True)
            if u < 2.15 or u >= 2.5:
                foot = None
        elif u >= 2.6:
            hands['L'] = (grip(m['cup']), 'rest', _span(u, 2.6, 2.85), False)
        st['cup'] = foot
    return hands


def _door_lean(shut):
    """Her lean while her hand is on the oven door's handle, `shut` 0 (flat) to 1 (closed): upright while the
    handle swings up past her chest (leaning in there folded her elbow: the arm guard), in only at the top, where
    the closed handle is just past her standing reach."""
    return 15.0 * max(0.0, (shut - 0.5) / 0.5)


def _holding(st):
    """Standing still with the tray in her hands: after a fetch, before she sets off."""
    t0 = st['seg'][0]
    prev = [s for s in timeline() if s[1] <= t0 + 1e-6]
    return bool(prev) and prev[-1][2] == 'do' and prev[-1][3][0] == 'fetch'


def pose(view, L, sp, t, sx, sole_y, k, yaw, cd):
    """(sp, joints, touches, draw_first) for the employee at t: her body (standing, or the brisk gait walking), her
    hands on what they hold (touching.reach), her lean and glance. touches: [(side, picture point, what)] to check
    after drawing; draw_first: [draw(img)] the thing in her hands, drawn before her (her hands go over it)."""
    import coplifting as C
    import moves as MV
    import touching as TC
    V = C._setup()['V']
    st = at(t)
    unit = 0.00152 * sp.get('height', 1.75) / 1.75
    if 'walk' in st:
        j = MV.gait(sp, st['walk'], 'brisk', stride=PACE / MV.GAITS['brisk']['sps'] / unit)
    else:
        j = V.standing(sp)
    # plan_hands names her hands as she has them (her right towards +x when her back is to camera A); the people kit
    # draws its 'R' arm on our right when facing us, so on our LEFT from behind: its sides are hers swapped
    hands = {('R' if sd == 'L' else 'L'): v for sd, v in plan_hands(st).items()}
    j['lean'] = j.get('lean', 0.0) + st['lean']
    placed = TC.Placed(sx, sole_y, k, yaw, lean=j['lean'], bob=j.get('bob', 0.0), name='the employee')
    ctx = _Ctx(view, L, placed, cd, unit)
    touches = []
    deg = V.snap(yaw)[0]
    away = V.VIEWS[deg] in ('back', 'three_back')
    for sd, (a, b, w, on) in hands.items():
        if a == 'rest' and b == 'rest':
            if 'walk' not in st:
                V.arm_to(j, sd, _rest(sd), 'down', 'fist')
            continue
        if on:
            pt, depth = ctx.pic(b)
            TC.reach(j, sd, placed, pt, 'fist', 'down', depth)   # (arms drawn over the body with one outline: see the j['over'] below)
            touches.append((sd, pt, 'what her hand is on'))
        else:
            pa = _rest(sd) if a == 'rest' else ctx.body(a)
            pb = _rest(sd) if b == 'rest' else ctx.body(b)
            p = tuple(q + (r - q) * w for q, r in zip(pa, pb))
            V.arm_to(j, sd, p, 'down', 'fist')
        if away and j['wr' + sd][2] > j['sh' + sd][2] + 10:
            j['over'] = set(j.get('over', set())) | {sd}   # Sam, 8 Dec: shoulder and arm one flowing shape: drawn after the
            #                                              body with limbs._fillet's one outline (DWP'd chat 8's join)
    hy = None
    if st['head']:
        hy = yaw + 70.0 * st['head']
    first = []
    if st['tray'] is not None:
        first.append(_tray_draw(st['tray']))
    if st['cup'] is not None:
        first.append(_cup_draw(st['cup']))
    return sp, j, hy, ((placed, touches) if touches else None), first


def _pen(view='side_a'):
    import coplifting as C
    s = C._setup()
    pc = _pc('back counter', view=view)
    return pc


def _tray_draw(tray):
    (x, z, d, facing), oven, _ = tray

    def draw(img):
        import body as B
        import coplifting as C
        import places_shop as S
        pc = _pen()
        p = B.Pen(img, B.Local(C._setup()['B'].Cam(1.0, 540, 960), pc.ox, pc.oy, pc.k))
        F = S.At(pc, x, d, facing)
        cut = None
        if oven is not None:                     # the part still inside the oven is behind its front: not drawn
            cut = oven.d0 - d
        S.tray(p, F, z, cut=cut)
    return draw


def _cup_draw(foot):
    def draw(img):
        import body as B
        import coplifting as C
        import places_shop as S
        pc = _pen()
        p = B.Pen(img, B.Local(C._setup()['B'].Cam(1.0, 540, 960), pc.ox, pc.oy, pc.k))
        S.paper_cup(p, S.At(pc, foot[0], foot[2], 180.0), 0.0, 0.0, foot[1])
    return draw


def things(view, t):
    """The loose things standing in the room at t, as painter actors (depth from the lens, draw(img), plan box):
    the cups she has set down and the tray on the worktop."""
    import coplifting as C
    if view != 'side_a':
        return []
    st = at(t)
    out = []
    for i in range(st['cups_down']):
        x, d = CUP_SPOTS[i % len(CUP_SPOTS)]
        cd = C.cam_xd(view, x, d)[1]
        out.append((cd, _cup_draw((x, 0.92, d)), (x - 0.07, x + 0.07, 0.92, 1.05, d - 0.07, d + 0.07)))
    if st['on_worktop']:
        import places_shop as S
        x, d = WORK_TRAY
        rolls = _rolls(t)

        def draw(img, rolls=rolls):
            import body as B
            pc = _pen()
            p = B.Pen(img, B.Local(C._setup()['B'].Cam(1.0, 540, 960), pc.ox, pc.oy, pc.k))
            S.tray(p, S.At(pc, x, d, 180.0), 0.92, rolls=rolls)
        cd = C.cam_xd(view, x, d)[1]
        out.append((cd, draw, (x - S.TRAY_W / 2, x + S.TRAY_W / 2, 0.92, 0.99, d - S.TRAY_D / 2, d + S.TRAY_D / 2)))
    return out


# ------------------------------------------------------------------------------------------------ rule 8's clip
def rehearse(out, spans=((3.6, 6.4), (13.2, 16.8)), frames=None):
    """Rule 8's rehearsal clip: her coffee (shot 2) and the tray out of the oven, carried and set down (shot 6), the
    whole of camera A as the film shows it (paper look), at 12 drawings a second."""
    import subprocess
    import coplifting as C
    import house_look
    import humancheck as HC
    import touching as TC
    hc = HC.Writer(os.path.basename(out))
    frames = frames or os.path.splitext(out)[0] + '-frames'
    os.makedirs(frames, exist_ok=True)
    k = 0
    for t0, t1 in spans:
        for n in range(int(round(t0 * 12)), int(round(t1 * 12))):
            t = n / 12
            C.WORK_TOUCH.clear()
            HC.frame_begin()
            im = C.frame('side_a', {w: p for w, p in C.stand_at(t).items() if w in C.IN_VIEW['side_a']}, t)
            hc.frame(t, HC.frame_end(t))
            im.save(os.path.join(frames, f'f{n:05d}.png'))
            for pt, placed in C.WORK_TOUCH.get(t, []):
                TC.log(frames, t, pt, 'the employee on what she holds')
            house_look.for_sam(im).convert('RGB').save(os.path.join(frames, f'c{k:05d}.jpg'), quality=92)
            k += 1
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', '12', '-i', os.path.join(frames, 'c%05d.jpg'),
                    '-r', '24', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '20', out], check=True)
    notes = os.path.join(HERE, '..', 'notes', 'coplifting.md')
    hc.finish(out, notes=open(notes).read())
    return out


if __name__ == '__main__':
    if sys.argv[1:2] == ['rehearse']:
        print(rehearse(sys.argv[2]))
    elif sys.argv[1:2] == ['timeline']:
        for s in timeline():
            print('%6.2f %6.2f %-5s %s' % s)
    else:
        print(__doc__)
