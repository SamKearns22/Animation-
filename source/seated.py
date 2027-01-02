"""MAP  seated: what a film's plan can say about somebody sitting, and what it means in the drawing (Sam, 2 Jan 2027, notes/archive/laps-left-over-job.md). film_plan reads it with read() and lap(); physical.settle calls settle().

  A sits: 0.46 | on a chair | 0.44 on a sofa, left end | in an armchair | on an office chair | on a bar stool | on a throne | on the floor
          the number: how high the seat is (left out: as high as that seat is). `a`: the kit's own seat is drawn under him, in every shot of the place; a seat of the set needs only its height
          then any of: slumped | leaning back | legs crossed | ankle on knee | ankles crossed | knees together | knees apart; a sofa: left end | right end (as we see it when he faces us; two people at its two ends share
          one sofa); the floor: cross-legged (as he sits if nothing is said) | legs out
  B sits: on A's lap ................ somebody small, from cut to cut; A must be sitting. B goes where A is: no mark needed
  A lap: book | shut book | paper | papers | clipboard | phone | mug | cat | nothing from TIME
          on his lap from the cut; from TIME: he puts down there what he holds; `nothing from TIME`, `holds: R book from TIME`, or getting up: he takes it up into his hand first. A cat stays from cut to cut
  A arms: armrests | R armrest L lap  his hands on the arms of a sofa, an armchair, an office chair or a throne (the far arm of a sofa is out of reach: that hand stays in his lap)
"""
import math
import re

import numpy as np

import blocks_laps
import blocks_seats

LEGS = {'knees together': 'together', 'knees apart': 'apart', 'ankles crossed': 'ankles', 'legs crossed': 'crossed', 'ankle on knee': 'four'}      # (blocks_poses.sit); left out: as that person sits
FLOOR = {'cross-legged': 'floor', 'legs out': 'out'}
BACKS = {'slumped': dict(slump=13., lean=3., head=-9.), 'leaning back': dict(back=18.)}      # degrees; slumped, the head lifted again, or he would look at his knees
ENDS = {'left end': 1., 'right end': -1.}                                       # which way the sofa's middle is from him
CHAIR = .46                                                                     # m: the kit's plain chair
GROUND = .02                                                                    # m: `on the floor`, as the height of a seat
DOWN = .42                                                                      # s: a thing from the hand to the lap, or back
SAY = ('`sits: 0.46` (a seat of the set), `0.46 on a chair`, `' + '`, `'.join(f'{"in" if k == "armchair" else "on"} a{"n" * (k[0] in "ao")} {k}' for k in blocks_seats.SEATS) + "`, `on the floor` or `on A's lap`; after a comma: `"
       + '`, `'.join((*BACKS, *LEGS)) + '` (a sofa: `left end`, `right end`; the floor: `cross-legged`, `legs out`); or `stands from TIME`')


class Cannot(Exception):
    pass


def read(what):
    """`sits:` as written -> dict(h, chair, kind, ...); Cannot, with what to write instead."""
    out = dict(h=None, chair=False, kind=None, legs=None, back=None, end=0., off=0., lap_of=None, floor=False)
    if what == 'stands':
        return out
    head, *more = [q.strip() for q in what.split(',')]
    m = re.match(r"on (.+)'s lap$", head)
    if m:
        if more:
            raise Cannot("`sits: on A's lap`, and nothing after it")
        return dict(out, h=.60, lap_of=m.group(1))
    if re.match(r'on the (floor|ground)$', head):
        out.update(h=GROUND, floor=True, legs='floor')
        for q in more:
            if q not in FLOOR:
                raise Cannot(f'on the floor: `cross-legged` or `legs out`, not "{q}"')
            out['legs'] = FLOOR[q]
        return out
    m = re.match(r'(-?\d*\.?\d+)?\s*(?:(?:on|in) an? (.+))?$', head)
    kind = m and m.group(2)
    if not m or not (m.group(1) or kind) or kind and kind not in ('chair', *blocks_seats.KINDS):
        raise Cannot(SAY)
    kind = blocks_seats.KINDS.get(kind, kind)
    out.update(h=float(m.group(1)) if m.group(1) else CHAIR if kind == 'chair' else blocks_seats.SEATS[kind]['h'], chair=bool(kind), kind=kind if kind != 'chair' else None)
    for q in more:
        if q in LEGS:
            out['legs'] = LEGS[q]
        elif q in BACKS:
            out['back'] = q
        elif q in ENDS and out['kind'] == 'sofa':
            out['end'] = ENDS[q]
            out['off'] = ENDS[q] * blocks_seats.END
        else:
            raise Cannot(SAY)
    if out['back'] == 'leaning back' and out['kind'] == 'bar stool':
        raise Cannot('a bar stool has no back to lean against')
    return out


def way(k):
    """What tells one way of sitting from another: a film's people are kept by it (None: stood; only a height: that person's own way)."""
    return None if k is None or k['h'] is None else k['h'] if not (k['legs'] or k['back'] or k['lap_of'] or k['kind']) else (k['h'], k['legs'], k['back'], k['lap_of'], k['kind'], round(k['off'], 3))


def frame0(w, k, faces=0):
    """The frame of w sat as the plan says (way(k))."""
    import blocks_poses as PO
    if k['lap_of']:
        return blocks_laps.child(w)
    f = PO.sit(w, h=k['h'], legs=k['legs'], faces=faces, **BACKS.get(k['back'], {}))
    if k['kind']:
        f['seat_kind'] = k['kind']
        if k['off']:
            f['seat_off'] = k['off']
    return f


def lap(what):
    """`lap:` as written -> the thing's name, or None for nothing."""
    if what != 'nothing' and what not in (*blocks_laps.THINGS, 'cat'):
        raise Cannot(f'nobody has drawn a {what} on a lap: `lap: {" | ".join((*blocks_laps.THINGS, "cat"))}` or `nothing` (somebody small: `B sits: on A\'s lap`)')
    return None if what == 'nothing' else what


# -------------------------------------------------------- what is on a lap, and how it gets there
def _sat(F, w, t):
    """The way he sits at t, or None (stood, or on his way up or down)."""
    a, b, _ = F.now(F.K[w]['sits'], t)
    return a if a and a['h'] and not (b and b['h'] != a['h']) else None


def _key(k, t, **more):
    return dict(what='', frm=None, by=None, over=None, pace=None, n=k['n'], shot=k['shot'], t0=t - 1e-3, t1=t, given=(t, t), ours=True, **more)


def _held(F, w, t):
    a = F.now(F.K[w]['holds'], t)[0]
    return dict(a['held']) if a else {}


def _free(F, w, t):
    """The hand that is in his lap at t and holds nothing (his right sooner)."""
    A, held = F.arms(w, t, 'lap'), _held(F, w, t)
    return next((sd for sd in 'RL' if sd not in held and max(A.get(sd, [('lap', 1.)]), key=lambda v: v[1])[0] == 'lap'), None)


def settle(F):
    """Put down on a lap from the hand, and picked up from it before he gets up or at the plan's word; whoever sits on a lap has one to sit on. Called before physical.hand_to_hand, which has the rest of what is held."""
    for w in F.cast:
        for k in F.K[w]['sits']:                                                 # straight from a walk into a seat: the last step is over first (he flashed up sat, one drawing, in the middle of it)
            if not k['h'] or k['given'] == (None, None):
                continue
            go = next((m for m in F.moves[w] if m['kind'] in ('walks', 'runs') and m['t1'] - .05 <= k['t0'] < m['t1'] + m['still']), None)
            if go:
                k['t0'] = go['t1'] + go['still']
                k['t1'] = max(k['t1'], k['t0'] + .8)
    for w in F.cast:
        K, H = F.K[w]['lap'], F.K[w]['holds']
        for k in list(K):
            s = F.shot(max(0., k['t1']) + 1e-4)
            k['on'] = None
            if k['thing'] and _sat(F, w, k['t1'] + 1e-4) is None:
                F.cannot.append(f'line {k["n"]}: {w} has no lap at {k["t1"]:.1f} s: sit them down first')
                K.remove(k)
                continue
            if k['given'] == (None, None):
                continue
            T = k['given'][1] if k['given'][1] is not None else k['given'][0] + DOWN
            k.update(t0=T - 1e-3, t1=T)
            was = next((q for q in reversed(K) if q is not k and q['t1'] <= T - 1e-3), None)
            was = was and was['thing']
            if 'cat' in (k['thing'], was) and k['thing'] != was:
                F.cannot.append(f'line {k["n"]}: nobody has drawn a cat jumping on to a lap or off it: it comes and goes at a cut')
            elif k['thing']:                                                     # from the hand: let go of then, if the plan has not said so
                sd = next((sd for sd, v in _held(F, w, T - .05).items() if v['kind'] == blocks_laps.HAND[k['thing']]), None)
                if sd is None:
                    F.cannot.append(f'line {k["n"]}: the {k["thing"]} on {w}\'s lap would come from nowhere at {T:.1f} s: write `{w} holds: R {blocks_laps.HAND[k["thing"]]}` before it, or have it there from the cut')
                    continue
                if not any(abs(q['t1'] - T) < .5 and not any(v['kind'] == blocks_laps.HAND[k['thing']] for v in q['held'].values()) for q in H):
                    H.append(_key(k, T, held={q: v for q, v in _held(F, w, T - .05).items() if v['kind'] != blocks_laps.HAND[k['thing']]}))
            elif was and not any(abs(q['t1'] - T) < .5 for q in H):              # taken up: into the hand that lies on it
                H.append(_key(k, T, held=dict(_held(F, w, T - .05), **{_free(F, w, T - .05) or 'R': dict(kind=blocks_laps.HAND[was])})))
        K.sort(key=lambda k: (k['t1'], k['t0']))
        H.sort(key=lambda k: (k['t1'], k['t0']))
        for up in [q for q in F.K[w]['sits'] if q['h'] is None and q['given'] != (None, None)]:      # getting up: whatever lies there is in his hand first
            a = F.now(K, up['t0'] - .01)[0]
            if not a or not a['thing']:
                continue
            if a['thing'] == 'cat':
                F.cannot.append(f'line {up["n"]}: {w} gets up at {up["t0"]:.1f} s with a cat on their lap: `{w} lap: nothing` from a cut before it')
                continue
            T = up['t0'] - DOWN - .05
            sd = _free(F, w, T - .05) or 'R'
            H.append(_key(up, T, held=dict(_held(F, w, T), **{sd: dict(kind=blocks_laps.HAND[a['thing']])})))
            H.sort(key=lambda k: (k['t1'], k['t0']))
            F.did.append(f'line {up["n"]}: {w} picks the {a["thing"]} up off their lap at {T:.1f} s, before getting up')
        was = {}
        for k in H:                                                              # every thing that leaves or comes into a hand over a lap
            T = k['t1'] if k['given'] == (None, None) else k['given'][1] if k['given'][1] is not None else k['given'][0] if k.get('ours') else k['given'][0] + DOWN
            now, sat = k['held'], _sat(F, w, T)
            if k['given'] != (None, None) and sat and sat['h'] > GROUND:
                there = F.now(K, T - .01)[0]
                there = there and there['thing']
                out = {sd for sd in was if was[sd]['kind'] != (now.get(sd) or {}).get('kind')}
                new = {sd for sd in now if now[sd]['kind'] != (was.get(sd) or {}).get('kind')}
                if new and there and blocks_laps.HAND.get(there) in {now[sd]['kind'] for sd in new}:
                    k.update(t0=T - 1e-3, t1=T, lapped=True)
                    if not any(q['t1'] == T for q in K):
                        K.append(_key(k, T, thing=None, on=None))
                    F.did.append(f'line {k["n"]}: {w} takes the {there} up off their lap at {T:.1f} s')
                elif out and not now and was[min(out)]['kind'] in LAID and not k.get('fetched') and (any(abs(q['t1'] - T) < .5 and q['thing'] for q in K) or _to_lap(F, w, k, min(out), T)):
                    k.update(t0=T - 1e-3, t1=T, lapped=True)
                    q = next((q for q in K if abs(q['t1'] - T) < .5 and q['thing']), None)
                    if q is None:
                        K.append(_key(k, T, thing=LAID[was[min(out)]['kind']], on=None))
                    else:
                        q.update(t0=T - 1e-3, t1=T)
                    (q or K[-1])['on'] = min(out) if blocks_laps.THINGS[(q or K[-1])['thing']][-1] else None
                    F.did.append(f'line {k["n"]}: {w} puts the {was[min(out)]["kind"]} down on their lap at {T:.1f} s, and it stays there')
            was = now
        K.sort(key=lambda k: (k['t1'], k['t0']))
        for i, k in enumerate(K):                                                # a mug stands on a lap as long as a hand is on it
            if k['thing'] != 'mug':
                continue
            end = min(K[i + 1]['t1'] if i + 1 < len(K) else F.dur, F.dur)
            bad = next((t for t in np.arange(k['t1'] + .1, end, .25) if _sat(F, w, t) and w in F.shot(t)['people'] and not any(dict(F.arms(w, t, 'lap').get(sd, [('lap', 1.)])).get('lap', 0.) > .5 for sd in (k['on'] or 'LR'))), None)
            if bad is not None:
                F.cannot.append(f'line {k["n"]}: nobody\'s hand is on the mug on {w}\'s lap at {bad:.1f} s: it would fall over. Leave a hand in the lap, or have them hold it')
        for k in F.K[w]['arms']:
            if 'armrest' in str(k['arms']) and not armed(_sat(F, w, k['t1'] + 1e-3)):
                F.cannot.append(f'line {k["n"]}: there are no chair arms for {w} at {k["t1"]:.1f} s: an armchair, a sofa, an office chair or a throne has them')
        for k in F.K[w]['sits']:
            o = k['lap_of']
            if not o:
                if k['floor']:
                    up = next((q for q in F.K[w]['sits'] if q['t1'] > k['t1']), None)
                    up = up if up and up['given'] != (None, None) else None
                    if k['given'] != (None, None) or up is not None:
                        F.cannot.append(f'line {(up or k)["n"]}: nobody has drawn {w} sitting down on the floor or getting up from it: change it at a cut')
                continue
            s = F.shot(k['t1'] + 1e-4)
            import blocks_people as P
            if k['given'] != (None, None):
                F.cannot.append(f"line {k['n']}: {w} is on {o}'s lap from a cut, and off it at one: nobody has drawn the climb")
            if o not in F.cast or o not in s['people'] or _sat(F, o, s['t0'] + 1e-3) is None:
                F.cannot.append(f"line {k['n']}: {o} is not sitting in shot {s['name']}: there is no lap for {w}")
            if P.tall(w) > blocks_laps.SMALL:
                F.cannot.append(f"line {k['n']}: {w} is {P.tall(w):.2f} m tall: nobody over {blocks_laps.SMALL} m sits on a lap in this drawing")


def armed(k):
    """Whether the seat of `sits:` k has arms to lay a hand on (a seat of the set is taken to have them)."""
    return bool(k) and (blocks_seats.SEATS[k['kind']]['arm'] > 0 if k['kind'] else not (k['chair'] or k['floor'] or k['lap_of']))


def out(k):
    """How far in front of the middle of his seat he stands, got up from it side on: clear of its arms (0: it has none, he gets up where he is)."""
    return blocks_seats.SEATS[k['kind']]['deep'] + .13 if k and k['kind'] and armed(k) else 0.


LAID = {'book': 'book', 'paper': 'paper', 'clipboard': 'clipboard', 'phone': 'phone', 'mug': 'mug'}      # out of the hand -> as it lies on the lap


def _to_lap(F, w, k, sd, t):
    """Whether what that hand lets go of goes on his lap: the hand is there afterwards, and no table is in reach."""
    import physical as PH
    s, mk = F.shot(t), F.mark(w, t)
    return bool(mk) and all(n == 'lap' for n, x in F.arms(w, t + DOWN, 'lap').get(sd, [('lap', 1.)]) if x > .02) and PH._table(F, s, w, sd, t) is None


def on(F, w, t):
    """(what is on his lap at t: f['on_lap'], or None). A moment before it is put down, and after it is picked up, the hand already goes to where it lies: then it is not drawn ('coming')."""
    a, b, _ = F.now(F.K[w]['lap'], t)
    if a and a['thing']:
        return dict(kind=a['thing'], **(dict(on=a['on']) if a['on'] else {}))
    K = F.K[w]['lap']
    soon = next((k for k in K if k['thing'] and t < k['t1'] <= t + DOWN and k['given'] != (None, None)), None)
    gone = next((K[i - 1] for i in range(len(K) - 1, 0, -1) if not K[i]['thing'] and K[i]['t1'] <= t < K[i]['t1'] + DOWN and K[i]['given'] != (None, None)), None)
    k = soon or gone
    return dict(kind=k['thing'], coming=1, **(dict(on=k['on']) if k['on'] else {})) if k and k['thing'] else None


# -------------------------------------------------------- the seats
LEFT = {'us': (1., 0.), 'away': (-1., 0.), 'left': (0., 1.), 'right': (0., -1.)}      # his own left hand on the plan, by the way he faces


def middle(c):
    """The middle of the sofa somebody sits on (c: physical.chairs' entry), on the plan, and the way to his left."""
    e = LEFT.get(c['faces'], (1., 0.))
    if c.get('turned') and c['faces'] in ('left', 'right'):
        e = (math.cos(math.radians(27)), (1 if c['faces'] == 'left' else -1) * math.sin(math.radians(27)))
    return np.array([c['x'], c['d']]) + np.array(e) * c['off'], np.array(e)


def same(c, q):
    """Two people on one sofa: q's place is on the sofa that is already there for c."""
    if c['kind'] != 'sofa' or q['kind'] != 'sofa' or c['faces'] != q['faces']:
        return False
    (m, e), (n, _) = middle(c), middle(q)
    v = m - np.array([q['x'], q['d']])
    return abs(v @ [-e[1], e[0]]) < .12 and abs(v @ e) < blocks_seats.SEATS['sofa']['wide'] - .12
