#!/usr/bin/env python3
"""MAP  blocks_hold: people holding each other, flat (Sam, 1 Jan: "Move through them all", after the weakest moments of Auld Lang Syne: a hand on a shoulder with no arm, sleeves cut off, a hug where no chests met).
ONE rule, kept by the tool and not by a check: an arm is one piece from its own shoulder to its hand, always. Nothing here can lay a hand down by itself unless its arm is seen going behind the one he holds.
Source/touching.py does the same for the old solid people (Sam's Y, 5 Dec); this is the flat people's. Every film may use it; it changes nobody who does not ask.

  behind(F, G) ......... G: {who: [(side, (neighbours), from, to)]}: that arm goes BEHIND those neighbours: whole on his own shoulder, seen in the gap, hidden by exactly their outline
  over(F, G) ........... G: [(who, side, over whom, from, to)]: that whole arm, shoulder to hand, lies over somebody who stands nearer to us (a pat, a hug, an arm across a back)
  far_hand(F, G) ....... G: [(who, side, on whom, from, to)]: after behind(): his hand comes up over the far shoulder of the one he holds. Refused (said aloud) when his arm is too short to get there
  hug(F, a, b, from, to, lift) ... chest to chest, side on: `a` faces right, `b` faces left (the plan says so). a's near arm low round b's back, b's near arm high round a's; both whole, both hands ON the back they hold, wherever
                         the two of them are; b's face comes round to us over a's shoulder (plan: `b turns: in`), a's head goes down against him
  clear_of_heads(F) .... a raised arm never comes up behind the head of somebody nearer (it reads as a third arm of his): it goes out to the side until it is clear, or down
  by_degrees() ......... a body and head turned any share of the way round (f['turned'] = .4); the kit's own turned drawing is all or nothing
  turns(F, G) .......... G: {who: [(time, share)]}: share of the turn, + the right of the picture, - the left: EYES go first (the plan's `looks`), then the head, then the shoulders, over about half a second, never all in one drawing
"""
import math

import cv2
import numpy as np
from PIL import Image

import blocks_body as B
import blocks_flat as FL

CAN = []                                                             # what could not be done as asked, said once


def _say(text):
    if text not in CAN:
        CAN.append(text)
        print('CANNOT:', text)


def ease(t, a, b):
    u = min(1., max(0., (t - a) / (b - a)))
    return u * u * (3 - 2 * u)


def _now(F):
    """F.now_ = dict(t, them): who is in the picture being drawn."""
    if hasattr(F, 'now_'):
        return F.now_
    was, F.now_ = F.state, dict(t=0., them={})

    def state(t):
        st = was(t)
        F.now_.update(t=t, them={p['who']: p for p in st['people']})
        return st
    F.state = state
    paint = F.paint

    def paint_(st, t, *a, **k):                                      # a state may be kept from an earlier time
        F.now_.update(t=t, them={p['who']: p for p in st['people']})
        return paint(st, t, *a, **k)
    F.paint = paint_
    return F.now_


class _by_hand:
    """People holding each other are laid in the order this tool says, not by distance arm by arm (cover.nearest cut their sleeves out again: one arm is in front of him AND behind his friend)."""

    def __init__(self, end=False):
        self.end = end

    def __enter__(self):
        import cover
        self.was, cover.ASIDE[0] = cover.ASIDE[0], None

    def __exit__(self, *a):
        import cover
        cover.ASIDE[0] = self.was
        if self.end and self.was and (cover.REC[0] is None or cover.REC[0].mode != 'cover'):
            self.was.clear()


def outline(size, cam, p, without=()):
    """Where p is on the page (a mask, 0 to 1), drawn without those arms."""
    import blocks_people as P
    with _by_hand():
        return _outline(P, size, cam, p, without)


def _outline(P, size, cam, p, without):
    arm, edge = FL._arm, FL._far_edge
    FL._arm = lambda S, G, sd, *a, **k: None if sd in without else arm(S, G, sd, *a, **k)
    FL._far_edge = lambda S, G, sd, was: None if sd in without else edge(S, G, sd, was)
    try:
        new = Image.new('RGBA', size, (0, 0, 0, 0))
        P.draw(new, cam, p['who'], p['f'], p['X'], p['Y'], p['m'], view=p['view'], shadow=False)
    finally:
        FL._arm, FL._far_edge = arm, edge
    return np.asarray(new)[..., 3] / 255.


def behind(F, G, reach=()):
    """reach: [(who, side, from, to)]: arms of the neighbours' own that are round him in turn: they are not part of the outline that hides his (his sleeve was cut off where her arm crossed it)."""
    now, drawn = _now(F), F.draw_one
    F.reach_ = [*getattr(F, 'reach_', ()), *reach]
    F.behind_ = getattr(F, 'behind_', {})
    for w, q in G.items():
        F.behind_.setdefault(w, []).extend(q)
    if getattr(F, 'behind_on', False):
        return
    F.behind_on = True

    def mine(w, t):
        return [q for q in F.behind_.get(w, ()) if q[2] <= t < q[3]]

    def draw_one(img, cam, p, shadow=True, only=None):
        q = mine(p['who'], now['t'])
        if only or not q:
            return drawn(img, cam, p, shadow, only)
        before = img.copy()
        out = drawn(img, cam, p, shadow, only)
        own = outline(img.size, cam, p, [v[0] for v in q])           # himself without those arms: always in front of them
        hide = np.zeros(own.shape)
        for sd, them, *_ in q:
            for n in them:
                if n in now['them']:
                    hide = np.maximum(hide, outline(img.size, cam, now['them'][n], [v[0] for v in mine(n, now['t'])] + [v[1] for v in F.reach_ if v[0] == n and v[2] <= now['t'] < v[3]]))
        m = Image.fromarray(np.uint8(255 * hide * (1 - own)))
        with _by_hand(end=True):
            img.paste(before, (0, 0), m)
        return out
    F.draw_one = draw_one


def over(F, G):
    now, drawn = _now(F), F.draw_one

    def draw_one(img, cam, p, shadow=True, only=None):
        out = drawn(img, cam, p, shadow, only)
        if not only:
            for who, sd, on, a, b in G:
                if on == p['who'] and a <= now['t'] < b and who in now['them']:
                    import blocks_people as P
                    with _by_hand(end=True):
                        P.INKED[0] = True
                        try:
                            drawn(img, cam, now['them'][who], False, ('arm' + sd,))
                        finally:
                            P.INKED[0] = False
        return out
    F.draw_one = draw_one


def far_hand(F, G):
    """The hand that comes up over the far shoulder; its arm is behind(), seen in the gap."""
    import blocks_auld_kyiv as KY
    import blocks_people as P
    now, drawn = _now(F), F.draw_one

    def draw_one(img, cam, p, shadow=True, only=None):
        out = drawn(img, cam, p, shadow, only)
        if only:
            return out
        for who, sd, on, a, b in G:
            q = now['them'].get(who)
            if q is None or not a <= now['t'] < b:
                continue
            last = max((now['them'][v]['d'], v) for v in (who, on) if v in now['them'])      # the nearer of the two is drawn last: the hand goes on after him
            near = min((now['them'][v]['d'], v) for v in (who, on) if v in now['them'])[1]
            if p['who'] != near or not last:
                continue
            H = P.laid(who, q['f'], q['view'])
            X, Y = q['X'] + H['hand' + sd][0] / q['m'], q['Y'] - H['hand' + sd][1] / q['m']
            o = now['them'].get(on)
            if o is not None:
                J = P.laid(on, o['f'], o['view'])
                j = max('LR', key=lambda j: abs(o['X'] + J['sh' + j][0] / o['m'] - q['X']))
                off = math.hypot(o['X'] + J['sh' + j][0] / o['m'] - X, o['Y'] - J['sh' + j][1] / o['m'] - Y) * q['m']
                if off > .20:
                    _say(f'{who}\'s hand is {off * 100:.0f} cm from {on}\'s far shoulder at {now["t"]:.2f} s: his arm does not get there, so no hand is drawn (stand nearer)')
                    continue
            KY._hand(img, cam, X, Y, B.hand_r(F.cast[who]) * H['k'] / q['m'], tuple(B.face_of(F.cast[who]).P['col']['skin']), q['m'])
        return out
    F.draw_one = draw_one


def hug(F, a, b, t0, t1, take=.25, low=.165, high=.335, bow=16., pats=(), late=0.):
    """low, high: how far up the back (body heights over the hips) a's hand and b's hand lie; bow: a's head goes down against b's shoulder, degrees; pats: when a's hand smacks his back; late: seconds before b hugs back (until then his arms do what the plan says: surprise comes first)."""
    import blocks_people as P
    spot, frame, deep = F.spot, F.frame, []
    near = {a: 'R', b: 'L'}

    def spot_(s, w, mk, sd, to, t, view):
        o = b if w == a else a if w == b else None
        if o is None or deep or to[0] != 'to' or not t0 + (late if w == b else 0.) <= t < t1 + .5 or view not in ('left', 'right'):
            return spot(s, w, mk, sd, to, t, view)
        m = F.mark(o, t)
        if m is None:
            return spot(s, w, mk, sd, to, t, view)
        deep.append(1)
        try:
            f = F.frame(s, o, m, t, plain_=True)
        finally:
            deep.pop()
        H = P.laid(o, f[0], f[1])
        k, face = H['k'], H['face']
        c, ax, _ = FL._on(H, low if w == a else high)                # on the back of the one he holds, a hand's width in from its edge
        x, d = F.seen(s['view'], mk['x'], mk['d'])
        ox, od = F.seen(s['view'], m['x'], m['d'])
        pat = max([0.] + [float(np.interp(t, [v - .16, v - .06, v], [0, 1, 0])) for v in pats]) if sd == near[w] and w == a else 0.
        q = c - np.array([face * (.085 + .05 * pat) * k, -.03 * pat]) if sd == near[w] else c
        return np.array([ox - x + q[0], m['up'] - mk['up'] + q[1], .16 if sd == near[w] else -.10])

    def frame_(s, w, mk, t, plain_=False):
        if w in near and t0 <= t < t1 + .5:                          # side on, the elbow folds as far as the other's back asks (the kit stretches an arm nearly straight for a hand on a desk seen from the front: 20 cm past his back)
            was, F.elbows = getattr(F, 'elbows', {}), {**getattr(F, 'elbows', {}), w: dict(L=.9, R=.9)}
            try:
                f, *q = frame(s, w, mk, t, plain_)
            finally:
                F.elbows = was
        else:
            f, *q = frame(s, w, mk, t, plain_)
        if w == a and t0 <= t < t1 + .3:
            u = ease(t, t0, t0 + take) * (1 - ease(t, t1 - .1, t1 + .3))
            f = dict(f, R=np.array(f['R']))
            for m, v in (('neck', .6), ('head', 1.)):
                f['R'][B.B[m]] = f['R'][B.B[m]] @ B.Rx(bow * v * u)
        return (f, *q)
    F.spot, F.frame = spot_, frame_
    behind(F, {b: [('R', (a,), t0 + late, t1)], a: [('L', (b,), t0, t1)]}, reach=[(a, 'R', t0, t1), (b, 'L', t0 + late, t1)])      # their far arms are round the far side of each other
    over(F, [(a, 'R', b, t0, t1), (b, 'L', a, t0 + late, t1)])


def clear_of_heads(F, who, shots=None, gap=.03):
    """Worked out on the picture itself, once a shot (so that no arm flicks up and down): a raised forearm of `who` that would come up behind the head of anybody nearer stays down for that shot; the other arm still waves."""
    import blocks_people as P
    import blocks_poses as PO
    frame, shut, busy = F.frame, {}, []

    def hit(p, sd, o):
        G, H = P.laid(p['who'], p['f'], p['view']), P.laid(o['who'], o['f'], o['view'])
        if G['hand' + sd][1] < G['sh' + sd][1] - .02:
            return False
        c = PO.spots(H)
        X, top, low = o['X'] + float(c['crown'][0]) / o['m'], o['Y'] - float(c['crown'][1]) / o['m'] - .10 / o['m'], o['Y'] - (float(c['chin'][1]) - .10) / o['m']
        on = [G['el' + sd] * (1 - u) + G['hand' + sd] * u for u in (0, .33, .67, 1)]
        return any(abs(p['X'] + q[0] / p['m'] - X) < (.17 + gap) / o['m'] and top < p['Y'] - q[1] / p['m'] < low for q in on)

    def frame_(s, w, mk, t, plain_=False):
        f, *q = frame(s, w, mk, t, plain_)
        if w not in who or busy or shots and s['name'] not in shots:
            return (f, *q)
        if s['name'] not in shut:
            busy.append(1)
            try:
                shut[s['name']] = set()
                for u in np.linspace(s['t0'] + .02, s['t1'] - .02, 7):
                    them = F.state(float(u))['people']
                    for p in them:
                        if p['who'] in who and p['view'] == 'front':
                            shut[s['name']] |= {(p['who'], sd) for sd in 'LR' for o in them if o['d'] < p['d'] and hit(p, sd, o)}
            finally:
                busy.pop()
            for v, sd in sorted(shut[s['name']]):
                print(f'DONE FOR YOU: shot {s["name"]}: {v}\'s {dict(L="left", R="right")[sd]} arm stays down: raised, it came up behind a nearer head, like an arm of his')
        down = [sd for v, sd in shut[s['name']] if v == w]
        if down and f.get('arms'):
            f = dict(f, arms={k: v for k, v in f['arms'].items() if k not in down})
        return (f, *q)
    F.frame = frame_


# ------------------------------------------------------------------------------------------------ turning to somebody
_deg = [False]


def by_degrees():
    """A person part of the way round (f['turned'] = .4): the turned-in drawing is made for 27 degrees; its angle is ONE number in the body and one in the head, so it is drawn at that share of it. f['head_part']: the head alone, its own share."""
    import blocks_face as BF
    import blocks_people as P
    if _deg[0]:
        return
    _deg[0] = True

    def at(f, go):
        u, h = abs(float(f.get('turned') or 0.)), abs(float(f.get('head_part') or 0.))
        if not (0 < u < 1 or h):
            return go()
        was = FL.INWARD, FL.SHOULDERS, FL.HIPS, BF.TURNED
        v = u if u > 0 else 1.
        c = math.cos(math.radians(27. * v))
        FL.INWARD, FL.SHOULDERS, FL.HIPS, BF.TURNED = 27. * v, (c, c), c, 27. * (h or v)
        try:
            return go()
        finally:
            FL.INWARD, FL.SHOULDERS, FL.HIPS, BF.TURNED = was
    draw, laid = P.draw, P.laid

    def draw_(img, cam, who, f, *a, **k):
        head = getattr(B.face_of(who if isinstance(who, dict) else P.CAST[who]), '__dict__', {}) if hasattr(P, 'CAST') else {}
        for q in (head, getattr(head.get('F'), '__dict__', {})):      # (the head keeps how far its dome comes forward, at the angle it was first asked for)
            q.pop('_dome', None)
        return at(f, lambda: draw(img, cam, who, f, *a, **k))
    P.draw, P.laid = draw_, lambda who, f, *a, **k: at(f, lambda: laid(who, f, *a, **k))


def turns(F, G, head=.30, body=.45, lag=.12):
    """G: {who: [(time, share)]}, or (time, share of the head, share of the body): less for somebody whose arms are round others. The head has gone round by `head` seconds, the shoulders start `lag` later and take `body`."""
    by_degrees()
    frame, kept = F.frame, F.turned_in

    def share(w, t, after, n, part=1):
        v, last = 0., 0.
        for q in G[w]:
            t0, to = q[0], q[min(part, len(q) - 1)]
            u = ease(t, t0 + after, t0 + after + n)
            v = last + (to - last) * u
            if u < 1:
                break
            last = to
        return v

    def turned_in(w, mk, v, t):
        if w not in G or v != 'front':
            return kept(w, mk, v, t)
        u = share(w, t, lag, body, 2)
        return round(u, 3) if abs(u) > .04 else 0

    def frame_(s, w, mk, t, plain_=False):
        f, *q = frame(s, w, mk, t, plain_)
        if w in G and q[0] == 'front':
            h, b = share(w, t, 0., head), float(f.get('turned') or 0.)
            if abs(h) > .04 and not f.get('head_own'):              # (a head that follows a toy has its own share: toys.py)
                f = dict(f, head_part=round(abs(h), 3))
                if not b:
                    f['head_turn'] = math.copysign(1., h)
        return (f, *q)
    F.turned_in, F.frame = turned_in, frame_
