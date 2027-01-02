#!/usr/bin/env python3
"""physical: the people and things of a plan behave like people and things, worked out before anything is drawn (rules into tools job, Sam's Y, 24 Dec: "at the front of the process rather than the rear").

Why: notes/rules-nothing-keeps.md. The notes Sam gave most often were things through things ("the clipping errors seem ceaseless") and things that vanish or jump ("THE BOTTLE JUST DISAPPEARS"). Each used to be
looked for in the finished pictures. Here the plan is put right first; nothing to switch on, nothing for a film to list. film_plan calls settle(F) once, when a plan is read.

KEPT (what was changed is said in one line, F.did; silence: nothing had to be)
  stand ............ a mark inside furniture or a wall is moved to the nearest clear floor, up to NUDGE m
  go_round ......... a walk whose way leads through furniture or a person bends round them (his steps still fit the ground); PASS m from anybody's middle
  chairs ........... the chair somebody will sit on, or has got up from, stands there the whole time, in every shot of the place, and never moves with him
  hand_to_hand ..... a thing taken up in the middle of a shot stands on the nearest surface before it and is fetched from there; let go of, it is put down there and stays; a phone or pen comes from the
                     pocket; one person lets go of it as another takes it: it is handed over
  let_go ........... a hand on a thing comes off before he walks away or sits, and goes back if he can still reach
  acts ............. somebody written to kneel, crouch or lie down in the middle of a shot goes down by the recorded way down; who is down stays down until the cut; where a stumble or a run ends is where he is
  whole ............ (in the drawing, cover.APART) two people who do not touch are drawn whole, the nearer over the further: no arm through anybody's chest
  real sizes ....... every held thing and set piece is measured against sizes.SIZES by itself (sized): one with no real size known, or far off it, is said
  the same person .. (blocks_people.cast) a known name gets their own traced head, and height, build and clothes from their last film where this one says nothing
TOLD, when it cannot be kept (F.cannot, among film_plan's faults): who, where, when, and what to write instead
"""
import math
import re

import cv2
import numpy as np
from PIL import Image

NUDGE = .45                     # m: a mark is moved this far at most
CLEAR = .12                     # m: from the middle of his feet to a piece's edge
WAY = .28                       # m: a walking body's half width (world.BODY_R is .32 with a bag at his side)
PASS = .48                      # m: between two people's middles as one goes by (SAT: somebody sitting, knees out)
SAT = .72
FETCH, BACK = .42, .42          # s: the hand to the thing; the thing up in front of the chest
SMALL = ('phone', 'pen')        # what a pocket holds
HANGS = ('bag',)                # held with the arm down
FLAT = dict(phone=(.072, .148), paper=(.164, .230), book=(.170, .236), clipboard=(.188, .264), pen=(.147, .011), mic=(.21, .05))      # laid down: wide, deep (m). The rest stand
FOOT = dict(mug=.036, pint=.075, bag=.312)                                                                                          # from the hand down to what it stands on
NO_TOP = re.compile(r'chair|sofa|bench|throne|plant|tree|bin\b|lamp|radiator|car\b|fence|rope|rug|cane|stage|door|window|bed|cot|hut|shelf|shelves|till|chiller|presents')
_NOT = {'sea band', 'low sky', 'ambulance', 'ambulance side', 'room', 'dressed room', 'plan room', 'street', 'rug', 'sunlight', 'floor tiles', 'slats', 'floor', 'carpet', 'ceiling', 'floor carpet', 'wall door', 'red stage', 'grotto hut'}
_ROOM = {'ambulance', 'dressed room', 'plan room', 'room'}


def settle(F):
    F.did, F.cannot, F.seats_at, F.lying = list(F.moved.values()), list(F.blocked.values()), [], []
    F.did += __import__('blocks_people').SAME.get(F.name, [])
    acts(F)
    go_round(F)
    chairs(F)
    import seated
    seated.settle(F)
    hand_to_hand(F)
    gestures_end(F)
    let_go(F)
    for w in F.cast:
        for sd in 'LR':
            F.K[w]['hand ' + sd].sort(key=lambda k: (k['t1'], k['t0']))
        F.K[w]['holds'].sort(key=lambda k: (k['t1'], k['t0']))
    F.did, F.cannot = list(dict.fromkeys(F.did)), list(dict.fromkeys(F.cannot))


def words(F):
    """Everything the tool did by itself, a line each."""
    return ['DONE FOR YOU: ' + q for q in F.did]


# -------------------------------------------------------- the floor
def opened(F, view):
    """Double doors that open in a shot of this view: whoever goes through them goes through the wall there, and that is right."""
    names = {r['thing'] for s in F.D['shots'] if s['view'] == view for r in s['changes'] if r['word'] == 'swing' and max(r['a'] + r['b']) > 45}
    return [p for p in F.pieces(view) if p.it['kind'] == 'swing doors' and p.it['name'] in names]


def solid(F, view, up=0.):
    """[(name, x0, x1, d0, d1)]: what stands on the floor of a view's place, for somebody whose feet are `up`."""
    return [(p.it['name'], p.x0, p.x1, p.d0, p.d1) for p in F.pieces(view) if p.d0 is not None and p.it['kind'] not in _NOT and p.d1 > p.d0 + .04 and p.z1 - max(p.z0, up) > .15 and p.z0 < up + 1.
            and p.x1 - p.x0 < 6 and p not in opened(F, view)]


def room(F, view):
    """(x0, x1, d0, d1) of the room round a view, or None (outdoors, or an old place with no room on a plan)."""
    return next(((p.x0, p.x1, p.d0, p.d1 + 6. * bool(opened(F, view))) for p in F.pieces(view) if p.d0 is not None and p.it['kind'] in _ROOM and p.d1 > p.d0 + 1.), None)


def _in(b, x, d, r):
    return b[1] - r < x < b[2] + r and b[3] - r < d < b[4] + r


def stand(F, view, x, d, up=0., n=0, who=''):
    """A mark on clear floor: itself, or the nearest place that is."""
    S, R = solid(F, view, up), room(F, view)
    far = lambda q: R is None or R[0] + CLEAR <= q[0] <= R[1] - CLEAR and R[2] <= q[1] <= R[3] - CLEAR                    # noqa: E731
    hit = [b for b in S if _in(b, x, d, 0.)]
    if not hit and far((x, d)):
        return x, d
    e = CLEAR + .005
    Q = [q for b in S for q in ((b[1] - e, d), (b[2] + e, d), (x, b[3] - e), (x, b[4] + e))]
    Q += [(float(np.clip(x, R[0] + e, R[1] - e)), float(np.clip(d, R[2], R[3] - e)))] if R else []
    Q = sorted((math.hypot(a - x, b - d), a, b) for a, b in Q if far((a, b)) and not any(_in(s, a, b, CLEAR) for s in S))
    what = hit[0][0] if hit else 'the wall'
    if not Q or Q[0][0] > NUDGE:
        F.blocked[(who, x, d)] = f'line {n}: {who} at {x:.2f} {d:.2f} is {"inside" if hit else "behind"} {what}' + (f': the nearest clear floor is {Q[0][1]:.2f} {Q[0][2]:.2f}' if Q else '')
        return x, d
    F.moved[(who, x, d)] = f'line {n}: {who} stood {"inside" if hit else "in"} {what}: moved {Q[0][0] * 100:.0f} cm, to {Q[0][1]:.2f} {Q[0][2]:.2f}'
    return round(Q[0][1], 3), round(Q[0][2], 3)


# -------------------------------------------------------- walks
def along(k, u):
    """Where on his way he is, u 0 to 1 of its length."""
    if k.get('line') is None:
        return k['a'] + (k['b'] - k['a']) * u
    P, s = k['line']
    return np.array([np.interp(u * s[-1], s, P[:, i]) for i in (0, 1)])


def heading(k, u):
    """Which way he walks there, on the plan: the whole way's, or the leg's he is on."""
    if not k.get('legs'):
        return k['b'] - k['a']
    m = u * k['way']
    return next(v for q, v in reversed(k['legs']) if q <= m + 1e-6)


def _even(P, n):
    """A way with its corners rounded, as n places the same distance apart."""
    for _ in range(3):
        Q = [P[0]]
        for a, b in zip(P, P[1:]):
            Q += [a * .8 + b * .2, a * .2 + b * .8]
        P = np.array([*Q, P[-1]])
    c = np.concatenate([[0.], np.cumsum(np.hypot(*np.diff(P, axis=0).T))])
    u = np.linspace(0, c[-1], n)
    return np.stack([np.interp(u, c, P[:, i]) for i in (0, 1)], 1)


def _way(a, b, S, people, R, g=.07):
    """The shortest way on foot from a to b, corner by corner (world._route's search, with the people and the room), or None."""
    import heapq
    lo, hi = np.minimum(a, b) - 1.6, np.maximum(a, b) + 1.6
    if R:
        lo, hi = np.maximum(lo, (R[0] + .1, max(R[2], .8))), np.minimum(hi, (R[1] - .1, R[3] - .1))
    lo, hi = np.minimum(lo, np.minimum(a, b)), np.maximum(hi, np.maximum(a, b))
    n = ((hi - lo) / g).astype(int) + 1
    X, D = np.meshgrid(lo[0] + np.arange(n[0]) * g, lo[1] + np.arange(n[1]) * g, indexing='ij')
    room_ = np.full(X.shape, 9.)
    for q in S:
        room_ = np.minimum(room_, np.hypot(np.maximum(np.maximum(q[1] - X, X - q[2]), 0), np.maximum(np.maximum(q[3] - D, D - q[4]), 0)) - WAY - .05)
    for x, d, r in people:
        room_ = np.minimum(room_, np.hypot(X - x, D - d) - r - .05)
    cell = lambda p: tuple(int(v) for v in np.clip(np.round((p - lo) / g), 0, n - 1))                                     # noqa: E731
    at = lambda c: lo + np.array(c) * g                                                       # noqa: E731
    s, e = cell(a), cell(b)
    free = lambda c: room_[c] >= 0 or np.hypot(*(at(c) - a)) < .30 and room_[c] >= room_[s] - .02 or np.hypot(*(at(c) - b)) < .30 and room_[c] >= room_[e] - .02                  # noqa: E731
    best, prev, todo = {s: 0.}, {}, [(0., s)]
    while todo:
        _, c = heapq.heappop(todo)
        if c == e:
            break
        for i, j in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (1, -1), (-1, 1), (-1, -1)):
            q = c[0] + i, c[1] + j
            if not (0 <= q[0] < n[0] and 0 <= q[1] < n[1]) or not free(q):
                continue
            v = best[c] + math.hypot(i, j)
            if v < best.get(q, 1e9):
                best[q], prev[q] = v, c
                heapq.heappush(todo, (v + math.hypot(q[0] - e[0], q[1] - e[1]), q))
    if e not in best:
        return None
    C = [e]
    while C[-1] != s:
        C.append(prev[C[-1]])
    C = [tuple(q) for q in C[::-1]]

    def clear(p, q):
        m = max(abs(p[0] - q[0]), abs(p[1] - q[1])) * 2 + 1
        return all(free((int(round(p[0] + (q[0] - p[0]) * u)), int(round(p[1] + (q[1] - p[1]) * u)))) for u in np.linspace(0, 1, m))
    out, i = [a], 0
    while i < len(C) - 1:
        j = len(C) - 1
        while j > i + 1 and not clear(C[i], C[j]):
            j -= 1
        out.append(at(C[j]) if j < len(C) - 1 else b)
        i = j
    return np.array(out)


def go_round(F):
    import film_plan as FP
    for w, k in sorted(((w, k) for w in F.cast for k in F.moves[w] if k['kind'] in FP.WALK), key=lambda q: q[1]['t0']):
        s = F.shot(max(k['t0'], 0.) + 1e-6)
        up = (F.mark(w, k['t0']) or {}).get('up', 0.)
        S = solid(F, s['view'], up)
        others = [v for v in s['people'] if v != w]
        N, a, b = 72, k['a'], k['b']
        U = np.linspace(0, 1, N + 1)
        T = k['t0'] + (k['t1'] - k['t0']) * U
        there = {v: [(m['x'], m['d'], SAT if (F.now(F.K[v]['sits'], t)[0] or {}).get('h') else PASS) if (m := F.mark(v, t)) else None for t in T] for v in others}
        nor = np.array([-(b - a)[1], (b - a)[0]]) / max(k['way'], 1e-6)
        nor = nor if nor[1] >= 0 else -nor                                                   # + is away from us
        R = room(F, s['view'])

        def gaps(P):
            """For each step of a way: (how much room is missing there, whose)."""
            out = []
            for i, (x, d) in enumerate(P):
                g = [(WAY - math.hypot(max(q[1] - x, x - q[2], 0.), max(q[3] - d, d - q[4], 0.)), q[0]) for q in S]
                g += [(L[i][2] - math.hypot(x - L[i][0], d - L[i][1]), v) for v, L in there.items() if L[i]]
                g += [(.2 - min(x - R[0], R[1] - x, R[3] - d), 'the wall')] if R else []
                out.append(max(g, default=(-9., '')))
            return out
        P0 = a + (b - a) * U[:, None]
        G0 = gaps(P0)
        ends = max(.02, G0[0][0] + .02), max(.02, G0[-1][0] + .02)                            # (he may set off from close to something, and stop close to it)
        ok = lambda G: all(g <= (ends[0] if u * k['way'] < .45 else ends[1] if (1 - u) * k['way'] < .45 else .02) for (g, _), u in zip(G, U))                     # noqa: E731
        if ok(G0):
            continue
        bad = [i for i, ((g, _), u) in enumerate(zip(G0, U)) if g > .02]
        names = list(dict.fromkeys(G0[i][1] for i in bad))
        lo, hi = U[bad[0]], U[bad[-1]]
        lo, hi = float(np.clip(lo, .12, .88)), float(np.clip(hi, .12, .88))
        ease = lambda q: q * q * (3 - 2 * q)                                                  # noqa: E731
        W = np.where(U < lo, ease(np.clip(U / lo, 0, 1)), np.where(U > hi, ease(np.clip((1 - U) / (1 - hi), 0, 1)), 1.))
        found = None
        for A in np.arange(.08, 1.85, .06):
            for sg in (1, -1):
                P = P0 + nor * (A * sg) * W[:, None]
                if ok(gaps(P)):
                    found = P, A * sg
                    break
            if found:
                break
        who = ' and '.join(names[:3])
        k['legs'] = None
        if not found:                                                                        # no bend does it (round a table's corner): the shortest way on the floor, leg by leg
            P = _way(a, b, S, [L[len(L) // 2] for L in there.values() if L[len(L) // 2]], R)
            if P is not None and ok(gaps(_even(P, N + 1))):
                found = _even(P, N + 1), 0.
                k['legs'] = [(float(q), v / max(np.hypot(*v), 1e-9)) for q, v in zip(np.concatenate([[0.], np.cumsum(np.hypot(*np.diff(P, axis=0).T))])[:-1], np.diff(P, axis=0))]
        if not found:
            F.cannot.append(f'line {k["n"]}: {w} {k["kind"]} through {who} from {k["a"][0]:.2f} {k["a"][1]:.2f} to {k["b"][0]:.2f} {k["b"][1]:.2f}, and there is no clear way round: walk it in two legs, or move the mark')
            continue
        P, A = found
        c = np.concatenate([[0.], np.cumsum(np.hypot(*np.diff(P, axis=0).T))])
        fr, by = k['given']
        secs = None if fr is None or by is None else by - fr
        k['way'] = float(c[-1])
        k['F'], k['go'], k['pace'] = FP._walk(w, k['kind'], round(k['way'], 3), None if secs is None else round(secs, 3))
        k['line'] = P, c
        k['t0'] = fr if fr is not None else by - (len(k['F']) - 1) / 24.
        k['t1'] = k['t0'] + (len(k['F']) - 1) / 24.
        F.did.append(f'line {k["n"]}: {w}\'s way led through {who}: {w} now ' + (f'passes {abs(A):.1f} m {"further off" if A > 0 else "nearer us"}' if A else f'goes round, {k["way"]:.1f} m'))
        F.moves[w].sort(key=lambda q: q['t0'])


# -------------------------------------------------------- acts
WAY_DOWN = dict(kneel='kneel_down', crouch='crouch_down', lie_back='lie_down')
OFF = .30                       # m: a hand, foot or elbow this far from where it is standing up is another pose


def _off(F, w, f, view):
    import blocks_people as P
    import blocks_poses as PO
    a, b = P.laid(w, f, view), F.kept.setdefault(('stood', w, view), P.laid(w, PO.turn(PO.stand(w), view) if view != 'front' else PO.stand(w), view))
    return max(float(np.hypot(*((a[k][:2] - a['hipL'][:2]) - (b[k][:2] - b['hipL'][:2])))) for k in ('handL', 'handR', 'anL', 'anR', 'elL', 'elR')), a['J']['P'][1] / b['J']['P'][1]


def acts(F):
    import film_plan as FP
    for w in F.cast:
        for k in F.moves[w]:
            if k['kind'] != 'does':
                continue
            s = F.shot(k['t0'] + 1e-6)
            mk = F.mark(w, k['t0'] + 1e-6)
            if mk is None:
                continue
            look = lambda: FP._act(w, k['what'], F.way_of(w, dict(mk, move=None), s, k['t0']))                              # noqa: E731
            dance = k['what'].startswith('dance ')
            if k['t0'] > s['t0'] + .1 and not dance and _off(F, w, look()['F'][0], look()['view'])[0] > OFF and _off(F, w, look()['F'][0], look()['view'])[1] < .85:
                if k['what'] in WAY_DOWN:
                    F.did.append(f'line {k["n"]}: {w} goes down by "{WAY_DOWN[k["what"]]}" at {k["t0"]:.1f} s and stays there ("{k["what"]}" alone would be there in one drawing)')
                    k['what'] = WAY_DOWN[k['what']]
                else:
                    F.cannot.append(f'line {k["n"]}: {w} would be in "{k["what"]}" in one drawing at {k["t0"]:.1f} s, and nobody has drawn the way there: start it at a cut')
            d = look()
            cut = min([s['t1']] + [q['t0'] for q in F.moves[w] if q['t0'] > k['t0'] + .05])
            i = len(d['F']) - 1 if dance else min(int(round((k['t1'] - k['t0']) * 24)), len(d['F']) - 1)
            if k['t1'] < cut - .1 and not dance and _off(F, w, d['F'][i], d['view'])[1] < .85:   # down on the floor: he does not spring up when the words run out
                F.did.append(f'line {k["n"]}: {w} stays down after "{k["what"]}" until {cut:.1f} s (write get_up or rise to have {w} up again)')
                k['t1'] = cut
                i = min(int(round((cut - k['t0']) * 24)), len(d['F']) - 1)
            gone = 0. if dance else float(np.asarray(d['F'][i]['root'])[0] - np.asarray(d['F'][0]['root'])[0])
            k['ease'] = not dance
            first = 0. if dance else float(np.asarray(d['F'][0]['root'])[0])
            if abs(first) > .02:                                                             # it begins where he stands (a recorded stumble began a metre to one side: he jumped there)
                x, a = F.seen(s['view'], mk['x'], mk['d'])
                k['lead'] = np.subtract(_plan(F, s['view'], x - first, a), (mk['x'], mk['d']))
            if abs(gone) > .05:                                                              # across the picture: his place on the plan goes with him
                x, a = F.seen(s['view'], mk['x'], mk['d'])
                k['gone'] = np.subtract(_plan(F, s['view'], x + gone, a), (mk['x'], mk['d']))


# -------------------------------------------------------- real sizes, and words on a phone
# (proprows puts each of these things in the film's own list, notes/FILM.md)
REAL = dict(bailer='cut 2L bottle', mug='mug', pint='pint glass', phone='phone', paper='A4 paper', book='open paperback', clipboard='clipboard', mic='microphone', pen='biro', bag='briefcase, end on', hammer='mjolnir', shield='round shield', card='rare card', slab='graded card', binder='card binder', toymissile='toy missile', toydrone='toy drone', toyjet='toy jet', medal='card medal')
OUTDOORS = {'terrace', 'shop row', 'street tree', 'rug', 'sunlight', 'pot plant', 'oak bookcase', 'library gallery', 'library carpet'}             # made as wide as the place asks
READ = 24                       # dots (of the picture's 1080 across) a letter must be tall to be read on a phone: 9 points, about 1.4 mm


def held_true(F, kind):
    """(wide, tall) of a held thing by its own length and breadth, however it is tilted in the hand, the longer side where its real size has it."""
    if ('true', kind) not in F.kept:
        import blocks_people as P
        import blocks_poses as PO
        import sizes
        w = next(iter(F.cast))
        G = dict(P.laid(w, PO.stand(w)), k=1.)
        G['handR'] = np.zeros(2)
        S = P.FL.Sheet((500, 700), (0, 0), 700., ss=1, bg=(1, 2, 3))
        P.FL.HELD[kind](S, G, 'R', dict(kind=kind, free=True))
        a, b = sorted(v / 700. - .004 for v in cv2.minAreaRect(np.argwhere((S.im != S.im[0, 0]).any(-1)).astype(np.float32))[1])
        r = sizes.SIZES.get(REAL.get(kind, kind), (0, 1))
        F.kept[('true', kind)] = (b, a) if r[0] > r[1] else (a, b)
    return F.kept[('true', kind)]


def sized(F):
    """[(name, a real thing's kind in sizes.SIZES, wide, tall, None)]: PROP_SIZES, filled by the plan itself."""
    out = []
    for kind in dict.fromkeys(v['kind'] for w in F.cast for k in F.K[w]['holds'] for v in k['held'].values()):
        a, b = held_true(F, kind)
        out.append((f'the {kind} held', REAL.get(kind, kind), a, b, None))
    import sizes
    seen = set()
    for view in dict.fromkeys(s['view'] for s in F.D['shots']):
        for p in F.pieces(view):
            k, real = p.it['kind'], getattr(p, 'true', None) or p.kind.get('size')
            if id(p.it) in seen or p.d0 is None or k in OUTDOORS or k in _NOT:
                continue
            seen.add(id(p.it))
            if k == 'table' and p.real[2] < .6:                     # a coffee table is a real table too (the ready living room's own was called a fault, and stopped the film's check)
                real = (1.05, .6, .43)
            if real and not p.kind.get('wall'):
                out.append((p.it['name'], (real[0], real[2]), p.real[0], p.real[2], None))
            elif k in sizes.SIZES and 'x' in p.it['raw'] and 'z' in p.it['raw']:
                out.append((p.it['name'], k, p.x1 - p.x0, p.z1 - p.z0, None))
    return out


def size_faults(F):
    import proprows
    import sizes
    out, his = [], proprows.agreed(F.name)
    for name, kind, a, b, _ in sized(F):
        if name in his:                                          # Sam chose that size: his words are in its row of the film's list
            continue
        if isinstance(kind, tuple):
            for got, want, way in ((a, kind[0], 'wide'), (b, kind[1], 'tall')):
                if not 1 - sizes.TOL <= got / want <= 1 + sizes.TOL:
                    out.append(f'{name}: {got:.2f} m {way}; a real one is about {want} m (leave the size out and it is drawn real)')
            continue
        q = sizes.check(name, kind, a, b)
        if q:
            out.append(q)
    return out


def readable(F):
    """Every word in the set, how tall its letters are in each shot that shows it. Lines to look at: a shop's name far off need not be read, the word the joke hangs on must be."""
    import body as B
    import setparts
    out = []
    for s in F.D['shots']:
        cam, small = B.Cam(*F.camera(s, (s['t0'] + s['t1']) / 2)), {}
        for p in F.pieces(s['view']):
            if not any(isinstance(p.args.get(k), str) and p.args[k].strip() for k in ('text', 'text2', 'words', 'sign', 'title')):
                continue
            was, setparts.LETTERS[0] = setparts.LETTERS[0], []
            try:
                p.fresh().draw(B.canvas(), cam, 0.)
                for text, tall, (x, y) in setparts.LETTERS[0]:
                    if text[:1] == '#':                                                # a whole card, not words
                        continue
                    if 0 < x < 1080 * B.SS and 0 < y < 1920 * B.SS and text.strip() and tall / B.SS < READ:
                        small[text] = tall / B.SS
            finally:
                setparts.LETTERS[0] = was
        if small:
            out.append(f'shot {s["name"]}: too small to read on a phone: ' + ', '.join(f'"{q}" ({v:.0f} dots tall; {READ} or more reads)' for q, v in list(small.items())[:4])
                       + (f' and {len(small) - 4} more' if len(small) > 4 else ''))
    return out


# -------------------------------------------------------- chairs
def _runs(F):
    """[(first shot's start, last shot's end, place)]: shots of one place between which no time has passed (`join: later`)."""
    out = []
    for s in F.D['shots']:
        p = F.place(s)
        r = next((q for q in reversed(out) if q[2] is p), None)
        if r is None or s['join'] == 'later':
            out.append([s['t0'], s['t1'], p])
        else:
            r[1] = s['t1']
    return out


def _run(F, t):
    p = F.place(F.shot(t))
    return next((q for q in reversed(_runs(F)) if q[2] is p and q[0] <= t + 1e-6), (0., F.dur, p))


def chairs(F):
    for w in F.cast:
        for k in F.K[w]['sits']:
            if not k['h'] or not k['chair']:
                continue
            t = max(k['t0'], 0.) + 1e-4
            mk = F.mark(w, k['t1'] + 1e-4)
            if mk is None:
                continue
            q = dict(who=w, x=mk['x'], d=mk['d'], up=mk['up'], faces=mk['faces'], h=k['h'], run=tuple(_run(F, t)[:2]), place=F.place(F.shot(t)), n=k['n'], turned=mk.get('turned'), kind=k['kind'], off=k['off'])
            if k['kind'] == 'sofa':                                                            # one sofa for everybody who sits on it: each one's place on it is measured from its middle
                import seated
                old = next((c for c in F.seats_at if c['place'] is q['place'] and c['run'] == q['run'] and seated.same(c, q)), None)
                if old is not None:
                    M, e = seated.middle(old)
                    k['off'] = float((M - [q['x'], q['d']]) @ e)
                    old['also'].append(dict(q, off=k['off']))
                    continue
                q['also'] = []
            if not any(c['place'] is q['place'] and c['run'] == q['run'] and math.hypot(c['x'] - q['x'], c['d'] - q['d']) < .1 for c in F.seats_at):
                F.seats_at.append(q)


def chair_at(F, s, w, mk, t):
    """The chair w is at now (his feet where they are when he sits on it), or None. (A chair belongs to its own stretch of film up to the cut and not on it: on the first drawing of the next one the last one's chair was still there, 2 Jan.)"""
    return next((c for c0 in F.seats_at for c in (c0, *c0.get('also', ())) if c['place'] is F.place(s) and c['run'][0] - 1e-4 <= t < c['run'][1] - 1e-4 and mk and math.hypot(c['x'] - mk['x'], c['d'] - mk['d']) < .06
                 and not (mk['move'] and mk['move']['kind'] in ('walks', 'runs') and mk['move']['t0'] <= t < mk['move']['t1'])), None)


def seat_drawn(F, s, c, t):
    """(how the chair is drawn from this camera: chair()'s own words, which way he sits in it)"""
    import blocks_people as P
    import blocks_poses as PO
    view = F.view_of(c['who'], dict(x=c['x'], d=c['d'], up=c['up'], faces=c['faces'], move=None, turned=c.get('turned')), s, t)
    inn = 0 if view != 'front' or not c.get('turned') else F.turned_in(c['who'], dict(faces=c['faces'], move=None, turned=True), F.way_of(c['who'], dict(x=c['x'], d=c['d'], up=c['up'], faces=c['faces'], move=None), s, t), t)
    key = ('seat', c['who'], c['h'], view, inn, c.get('kind'), c.get('off'))
    if key not in F.kept:
        f = dict(PO.sit(c['who'], h=c['h']), tip=P.FL.LAP, **(dict(turned=inn) if inn else {}), **(dict(seat_off=c['off']) if c.get('off') else {}))
        F.kept[key] = dict(P.FL.seat_of(P.laid(c['who'], PO.turn(f, view) if view != 'front' else f, view)), **(dict(kind=c['kind']) if c.get('kind') else {}))
    return F.kept[key], view


def seat_room(q):
    """How far a seat reaches round its sitter: (x0, x1, y0, y1) metres (q: seat_drawn's words)."""
    if q.get('kind', 'chair') == 'chair':
        return q['x'] - .4, q['x'] + .4, -.12, q['h'] + .6
    import blocks_seats
    c = blocks_seats.SEATS[q['kind']]
    a = c['wide'] + c['arm'] + .10
    a = math.hypot(a, .5) if q['front'] else .62
    o = q.get('off', 0.) * (math.cos(math.radians(q.get('yaw', 0.))) if q['front'] else 0.)
    return q['x'] + o - a, q['x'] + o + a, -.45, q['h'] + c['back'] + .55


def nearest_on(F, s, c, t):
    """Of those on one sofa, the one nearest the lens: its near arm is beside them (physical.chair_at's entry)."""
    c0 = next((q for q in F.seats_at if q is c or any(o is c for o in q.get('also', ()))), c)
    return min((c0, *c0.get('also', ())), key=lambda q: F.seen(s['view'], q['x'], q['d'])[1]) is c


# -------------------------------------------------------- things in the hand
def arm(F, w):
    """How far a hand gets from its shoulder (m), and how high the shoulder is."""
    if ('arm', w) not in F.kept:
        import blocks_people as P
        import blocks_poses as PO
        J = P.laid(w, PO.stand(w))['J']
        F.kept[('arm', w)] = float(np.linalg.norm(J['shR'] - J['elR']) + np.linalg.norm(J['elR'] - J['wrR'])) * .985 + .05, float(J['shR'][1])
    return F.kept[('arm', w)]


def _plan(F, view, x, d):
    """seen() the other way round: a place as the camera has it (across, away) -> the plan's metres."""
    _, c = F.level(view)
    (ax, ad), a = c.get('at', (0., 0.)), math.radians(c.get('facing', 0.))
    return ax + x * math.cos(a) + d * math.sin(a), ad - x * math.sin(a) + d * math.cos(a)


def _hand0(F, s, w, mk, sd, t):
    """Where his shoulder is on the plan, and which way is forward for him (as this camera has it)."""
    view = F.view_of(w, mk, s, t)
    x, d = F.seen(s['view'], mk['x'], mk['d'])
    out = dict(front=(1., 0.), back=(-1., 0.), left=(0., 1.), right=(0., -1.))[view]          # his left, across and away
    on = dict(front=(0., -1.), back=(0., 1.), left=(-1., 0.), right=(1., 0.))[view]
    o = .19 * (1 if sd == 'L' else -1)
    return np.array([x + out[0] * o, d + out[1] * o]), np.array(on), view


def _table(F, s, w, sd, t):
    """The nearest place on a surface his hand gets to: (plan x, plan away, height, the thing's name), or None."""
    mk = F.mark(w, t)
    sh, on, view = _hand0(F, s, w, mk, sd, t)
    reach, high = arm(F, w)
    a = F.now(F.K[w]['sits'], t)[0]
    high = high - (.42 if a and a['h'] else 0.) + mk['up']
    best = None
    for p in F.pieces(s['view']):
        if p.d0 is None or p.it['kind'] in _NOT or NO_TOP.search(p.it['kind']) or p.d1 < p.d0 + .2 or p.x1 < p.x0 + .2 or not .35 < p.z1 - mk['up'] < 1.35 or p.z0 > .3 + mk['up']:
            continue
        m = min(.09, (p.x1 - p.x0) / 4, (p.d1 - p.d0) / 4)
        for x in np.arange(p.x0 + m, p.x1 - m + .01, .06):
            for d in np.arange(p.d0 + m, p.d1 - m + .01, .06):
                q = np.array(F.seen(s['view'], x, d))
                v = q - sh
                far = math.sqrt(v @ v + (high - p.z1 - .06) ** 2)
                if far > reach or v @ on < -.10:
                    continue
                c = far - .25 * float(v @ on) / max(far, .1)                                  # near, and in front of him sooner than beside him
                if best is None or c < best[0]:
                    best = c, (float(x), float(d), p.z1, p.it['name'])
    return best and best[1]


def _key(k, sd, at, t0, t1):
    return dict(what='', frm=None, by=None, over=None, pace=None, n=k['n'], shot=k['shot'], t0=t0, t1=t1, given=(t0, t1), at=at, ours=True)


def hand_to_hand(F):
    import playing as PY
    ev = []
    for w in F.cast:
        was = {}
        for k in list(F.K[w]['holds']):
            now = {sd: v['kind'] for sd, v in k['held'].items()}
            if k['given'] != (None, None):
                for sd in 'LR':
                    if was.get(sd) != now.get(sd):
                        ev += [(w, sd, k, kind, take) for kind, take in ((was.get(sd), False), (now.get(sd), True)) if kind]
            was = now
    when = lambda k: k['given'][1] if k['given'][1] is not None else k['given'][0] + FETCH                                 # noqa: E731: his hand is on it then
    ev.sort(key=lambda e: when(e[2]))
    done = set()
    for i, (w, sd, k, kind, take) in enumerate(ev):
        if i in done:
            continue
        tg = when(k)
        s = F.shot(max(0., k['t0']) + 1e-6)
        mk = F.mark(w, tg)
        if mk is None or w not in s['people'] or not PY._inside(F, s, mk['x'], mk['d'], min(tg, s['t1'] - .01), 0.):
            continue                                                                          # nobody sees it
        if k.get('lapped'):
            continue                                                                          # on to his own lap, or up off it (seated.settle)
        run = _run(F, tg)
        verb = 'takes up' if take else 'lets go of'
        # another person takes it as he lets go
        o = next((j for j, (v, _, q, kd, tk) in enumerate(ev) if j not in done and j != i and v != w and kd == kind and tk != take and abs(when(q) - tg) < .45 and F.shot(max(0., q['t0']) + 1e-6) is s), None)
        if o is not None:
            v, sv, q, _, _ = ev[o]
            mv = F.mark(v, tg)
            a, b = (np.array(F.seen(s['view'], m['x'], m['d'])) for m in (mk, mv))
            z = min(arm(F, w)[1] + mk['up'], arm(F, v)[1] + mv['up']) - .28
            mid = (a + b) / 2
            if max(np.hypot(*(a - mid)), np.hypot(*(b - mid))) > min(arm(F, w)[0], arm(F, v)[0]) + .12:
                F.cannot.append(f'line {k["n"]}: {w} and {v} stand {np.hypot(*(a - b)):.1f} m apart, too far to hand the {kind} over at {tg:.1f} s: bring them closer first')
                done |= {i, o}
                continue
            for who, side, key, tk, other, own in ((w, sd, k, take, v, a), (v, sv, q, not take, w, b)):
                hold = mid + (own - mid) * min(1., .052 / max(np.hypot(*(own - mid)), 1e-6))   # a hand either side of it, never one over the other
                _reach(F, who, side, key, ('at', *_plan(F, s['view'], *hold), z, kind), tg, tk, {'with': other})
            done |= {i, o}
            F.did.append(f'line {k["n"]}: {w if not take else v} hands the {kind} to {v if not take else w}, both hands on it at {tg:.1f} s')
            continue
        if take:
            old = next((c for c in F.lying if c['kind'] == kind and c['run'][1] > tg and c['place'] is run[2] and c['run'][0] <= tg), None)
        else:
            old = None
        spot = _table(F, s, w, sd, tg)
        if old is not None:                                                                   # it is where it was last put down
            sh, _, _ = _hand0(F, s, w, mk, sd, tg)
            if math.hypot(*(np.array(F.seen(s['view'], old['x'], old['d'])) - sh)) < arm(F, w)[0]:
                _reach(F, w, sd, k, ('at', old['x'], old['d'], old['z'], kind), tg, True, dict(thing=old['on']))
                old['run'] = (old['run'][0], tg)
                continue
            F.cannot.append(f'line {k["n"]}: the {kind} {w} {verb} at {tg:.1f} s is on {old["on"]}, out of reach: go to it first')
            continue
        if spot is not None:
            x, d, z, on = spot
            _reach(F, w, sd, k, ('at', x, d, z, kind), tg, take, dict(thing=on))
            F.lying.append(dict(kind=kind, who=w, sd=sd, mark=dict(mk, move=None), x=x, d=d, z=z, on=on, place=run[2], run=(run[0], tg) if take else (tg, run[1])))
            F.did.append(f'line {k["n"]}: {w} {"takes the " + kind + " off" if take else "puts the " + kind + " down on"} {on} at {tg:.1f} s, and it {"stands there before that" if take else "stays there"}')
        elif not take and (F.now(F.K[w]['sits'], tg)[0] or {}).get('h') and all(n == 'lap' for n, x in F.arms(w, k['t1'], 'lap').get(sd, [('lap', 1.)]) if x > .02):
            F.did.append(f'line {k["n"]}: {w} lays the {kind} down in their lap at {k["t1"]:.1f} s')           # flat on the thighs: from there on it is not seen (House of Commons: the Speaker's page)
        elif kind in SMALL:
            _reach(F, w, sd, k, ('pocket',), tg, take)
            F.did.append(f'line {k["n"]}: {w} {"takes the " + kind + " out of" if take else "puts the " + kind + " back in"} a pocket at {tg:.1f} s')
        else:
            F.cannot.append(f'line {k["n"]}: the {kind} {w} {verb} at {tg:.1f} s would {"come from nowhere" if take else "vanish"}: no table within reach (stand nearer one, hand it over, or change it at a cut)')


def _reach(F, w, sd, k, at, tg, take, more=()):
    """The hand's own way: to the thing, on it at tg, and on from there."""
    K = F.K[w]['hand ' + sd]
    if take:
        K += [_key(k, sd, at, tg - FETCH, tg), _key(k, sd, ('held', k['held'][sd]['kind']), tg, tg + BACK), _key(k, sd, None, tg + BACK, tg + BACK)]
    else:
        kind = at[-1] if at[0] == 'at' else 'phone'
        K += [_key(k, sd, ('held', kind), tg - FETCH, tg - FETCH), dict(_key(k, sd, at, tg - FETCH, tg), straight=True), _key(k, sd, None, tg + .04, tg + .04 + BACK)]
    for q in K[-3:]:
        q.update(more)
    k['t0'], k['t1'] = tg - 1e-3, tg
    k['fetched'] = True


def on_table(F, s, t):
    """What stands about in this shot at t, put down or not yet taken up."""
    return [c for c in F.lying if c['place'] is F.place(s) and c['run'][0] - 1e-6 <= t < c['run'][1] - 1e-6]


# -------------------------------------------------------- hands that let go
GESTURE = ('chest', 'accuse', 'raise', 'wave', 'shrug', 'out')      # said with a hand, for a moment: not a way of standing (folded, hips, behind ... carry on)


def gestures_end(F):
    """A hand gesture ends with its scene: at a cut to another place, or to later, the hand is down unless the plan says otherwise there (Sam, 27 Dec: the King's hand stayed on his heart through the whole
    queue and into the shot after: "in the 'sincere' pose for too long")."""
    import playing as PY
    S = F.D['shots']
    cuts = [b for a, b in zip(S, S[1:]) if not PY.joined(F, a, b)]
    for w in F.cast:
        K = F.K[w]['arms']
        for k in sorted(K, key=lambda k: (k['t1'], k['t0'])):
            sides = [sd for sd, v in k['arms'].items() if v[0][0] in GESTURE]
            for sd in sides:
                end = min((q['t0'] for q in K if q is not k and q['t0'] >= k['t1'] and sd in q['arms']), default=F.dur)
                b = next((b for b in cuts if k['t1'] < b['t0'] < end - 1e-6), None)
                if b is not None:
                    t = b['t0']
                    K.append(dict(k, what='hang', arms={sd: [('hang', 1.)]}, t0=t, t1=t, given=(t, t), shot=b['name'], ours=True))
                    F.did.append(f'line {k["n"]}: {w}\'s hand is down again from the cut at {t:.1f} s ({k["arms"][sd][0][0]} was for shot {k["shot"]}; write `{w} arms:` in shot {b["name"]} to keep it up)')
        K.sort(key=lambda k: (k['t1'], k['t0']))


def let_go(F):
    import film_plan as FP
    for w in F.cast:
        for sd in 'LR':
            K = sorted(F.K[w]['hand ' + sd], key=lambda k: (k['t1'], k['t0']))
            for i, k in enumerate(K):
                if not k['at'] or k['at'][0] != 'on' or k.get('ours'):
                    continue
                end = K[i + 1]['t0'] if i + 1 < len(K) else F.dur
                go = [(q['t0'] - FP.LEAD - .05, q['t1'], v, q['kind'], False) for v in ((w, k['at'][1]) if k['at'][1] in F.cast else (w,)) for q in F.moves[v] if k['t1'] < q['t0'] < end]
                go += [(q['t0'], q['t1'], w, 'sits down' if q['h'] else 'gets up', True) for q in F.K[w]['sits'] if q['given'] != (None, None) and k['t1'] < q['t0'] < end]
                go += [(m['t'], m['t'], w, 'is somewhere else after the cut', None) for m in F.marks[w] if k['t1'] < m['t'] < end]
                if not go:
                    continue
                t0, t1, v, why, back = min(go, key=lambda q: q[0])
                if back is None:                                                              # a new mark at a cut: only when the thing is out of his reach there
                    mk, s = F.mark(w, t0 + 1e-4), F.shot(t0 + 1e-4)
                    if w not in s['people'] or _gets(F, s, w, mk, sd, k['at'][1], t0 + 1e-4):
                        continue
                    F.K[w]['hand ' + sd].append(_key(k, sd, None, t0, t0))
                    F.did.append(f'line {k["n"]}: {w}\'s hand is off {k["at"][1]} from the cut at {t0:.1f} s (out of reach there)')
                    continue
                F.K[w]['hand ' + sd].append(_key(k, sd, None, max(k['t1'], t0 - .30), t0))
                note = f'line {k["n"]}: {w}\'s hand comes off {k["at"][1]} at {t0:.1f} s, before {v} {why}'
                if back and end > t1 + .5:
                    mk, s = F.mark(w, t1 + 1e-4), F.shot(t1 + 1e-4)
                    if _gets(F, s, w, mk, sd, k['at'][1], t1 + 1e-4):
                        F.K[w]['hand ' + sd].append(dict(k, t0=t1, t1=t1 + .4, given=(t1, t1 + .4), ours=True))
                        note += ', and goes back after'
                F.did.append(note)


def _gets(F, s, w, mk, sd, name, t):
    """Whether his hand gets to a thing or a person from where he is."""
    sh, _, _ = _hand0(F, s, w, mk, sd, t)
    reach, high = arm(F, w)
    a, b, _ = F.now(F.K[w]['sits'], t)
    high = high + mk['up'] - (.42 if (b or a or {}).get('h') else 0.)
    if name in F.cast:
        o = F.mark(name, t)
        return o is not None and math.hypot(*(np.array(F.seen(s['view'], o['x'], o['d'])) - sh)) < reach + .15
    p = F.thing(s['view'], name)
    if p is None:
        return False
    x, d = _plan(F, s['view'], *sh)
    return math.sqrt(max(p.x0 - x, x - p.x1, 0.) ** 2 + max(p.d0 - d, d - p.d1, 0.) ** 2 + (high - p.z1) ** 2) < reach


# -------------------------------------------------------- what is left to tell
def own_arms(F):
    """His own arm further into his own chest than cloth gives (Patriot Christmas note 34), four times a second, before it is drawn."""
    import blocks_people as P
    import flatsolid
    out, told = [], set()
    for t in np.arange(.1, F.dur, .25):
        s = F.shot(t)
        for w in s['people']:
            mk = F.mark(w, t)
            if mk is None or (w, s['name']) in told:
                continue
            f, view, _ = F.frame(s, w, mk, t)
            deep = flatsolid.sunk(P.laid(w, f, view))
            if deep:
                told.add((w, s['name']))
                out.append(f'shot {s["name"]}, {t:.1f} s: {w}\'s {"left" if deep[0][0][-1] == "L" else "right"} arm goes {deep[0][1] * 100:.0f} cm into the chest: another place for that hand')
    return out


def meets(F):
    """Anybody inside anything, or two people in one place, at any moment somebody goes somewhere; and a hand further into its own chest than cloth gives."""
    import film_plan as FP
    out, told = [], set()
    for w in F.cast:
        for k in F.moves[w]:                                                                 # a stumble or a run by an act: its way is the recording's, so it can only be told
            if k['kind'] != 'does' or k.get('gone') is None:
                continue
            s, a = F.shot(k['t0'] + 1e-6), F.mark(w, k['t0'] - 1e-4) or F.mark(w, k['t0'] + 1e-4)
            hit = []
            for u in np.linspace(0, 1, 13):
                x, d, t = a['x'] + k['gone'][0] * u, a['d'] + k['gone'][1] * u, k['t0'] + (k['t1'] - k['t0']) * u
                hit += [q[0] for q in solid(F, s['view'], a['up']) if _in(q, x, d, .05)]
                hit += [v for v in s['people'] if v != w and (o := F.mark(v, t)) and math.hypot(x - o['x'], d - o['d']) < .35]
            if hit:
                out.append(f'line {k["n"]}: "{k["what"]}" takes {w} {np.hypot(*k["gone"]):.1f} m, through {" and ".join(dict.fromkeys(hit))}: start further off, or nearer us')
        for k in F.moves[w]:
            if k['kind'] not in FP.WALK:
                continue
            for t in np.arange(max(0., k['t0']), min(k['t1'], F.dur - .01), .125):
                s, m = F.shot(t), F.mark(w, t)
                if w not in s['people'] or m is None:
                    continue
                for v in s['people']:
                    o = F.mark(v, t)
                    if v != w and o and math.hypot(m['x'] - o['x'], m['d'] - o['d']) < .30 and frozenset((w, v)) not in told:
                        told.add(frozenset((w, v)))
                        out.append(f'line {k["n"]}: {w} and {v} walk into each other at {t:.1f} s ({math.hypot(m["x"] - o["x"], m["d"] - o["d"]) * 100:.0f} cm between them): let one set off later, or go further off')
    return out


# -------------------------------------------------------- drawn with the people
def box(F, s, p, solids=True):
    """Somebody's (or a chair's) box on the plan, (x0, x1, z0, z1, d0, d1), so that the set's own painter puts them among its pieces by the same test as everything else (places.turned_order).
    Until 24 Dec a new film gave only a distance, and a noticeboard on the far wall was painted over a head."""
    mk, G = p['mark'], p.get('G')
    if G is None:
        r = .23
        A = [(-r, -r), (r, r)]
    else:
        J = G['J']
        J_ = [q + sd for q in ('hip', 'kn', 'an', 'sh') for sd in 'LR']
        x, z = [float(G[q][0]) for q in J_], [float(J[q][2] - J['P'][2]) for q in J_]
        A = [(min(x) - .05, -max(z) - .08), (max(x) + .05, -min(z) + .10)]
    X, D = F.seen(s['view'], mk['x'], mk['d'])
    Q = [_plan(F, s['view'], X + a, D + b) for a in (A[0][0], A[1][0]) for b in (A[0][1], A[1][1])]
    x0, x1, d0, d1 = min(q[0] for q in Q), max(q[0] for q in Q), min(q[1] for q in Q), max(q[1] for q in Q)
    for _, a, b, c, e in solid(F, s['view'], mk['up']) if solids else ():                    # knees under a table, a coat against a counter: he is on the side his feet are on
        if not (x0 < b and x1 > a and d0 < e and d1 > c) or a < mk['x'] < b and c < mk['d'] < e:
            continue
        cut = [(b - x0, 'x0', b) if mk['x'] >= b else None, (x1 - a, 'x1', a) if mk['x'] <= a else None, (e - d0, 'd0', e) if mk['d'] >= e else None, (d1 - c, 'd1', c) if mk['d'] <= c else None]
        _, side, v = min(q for q in cut if q)
        x0, x1, d0, d1 = (v if side == n else o for n, o in zip(('x0', 'x1', 'd0', 'd1'), (x0, x1, d0, d1)))
    return x0, x1, mk['up'], mk['up'] + 1.75, d0, d1


def page(img, cam, X, Y, m, d, R, fn):
    """fn(S) drawn on the picture on a sheet of its own: X, Y the film's dots of its (0, 0); R: (x0, x1, y0, y1) metres round it; d: metres from the lens (whatever is nearer stays in front)."""
    import blocks_people as P
    import body
    import cover
    SS = img.size[0] / body.W
    x, y = cam.P(X, Y)
    ppm = cam.S(1.) / m
    ss = P.FINE[0] or (3 if SS <= 1 else 2)
    x0, x1, y0, y1 = max(0, int(x + R[0] * ppm)), min(img.size[0], int(x + R[1] * ppm) + 1), max(0, int(y - R[3] * ppm)), min(img.size[1], int(y - R[2] * ppm) + 1)
    if x1 - x0 < 3 or y1 - y0 < 3:
        return
    w, h = x1 - x0, y1 - y0
    under = np.array(img.crop((x0, y0, x1, y1)).convert('RGBA'))
    S = P.FL.Sheet((w, h), ((x0 + w / 2 - x) / ppm, (y - (y0 + h / 2)) / ppm), ppm, ss=ss)
    bg = np.repeat(np.repeat(under[..., :3], ss, 0), ss, 1)
    S.im[:] = bg
    S.lw = max(P.FL.LINE * P.FL.PEN * S.px, .8 * ss * SS)
    fn(S)
    a = cv2.resize((S.im != bg).any(-1).astype(np.float32), (w, h), interpolation=cv2.INTER_AREA)
    c = cv2.resize(S.im, (w, h), interpolation=cv2.INTER_AREA)
    zb = cover.depths_of(img)
    if zb is not None:
        z = zb[y0:y1, x0:x1]
        win = (a > 0) & (d - .06 <= z + cover.NEAR_TOL)
        z[win] = d + .06
        a[~win] = 0
    under[..., :3] = np.where(a[..., None] > 0, c, under[..., :3])
    img.paste(Image.fromarray(under).convert(img.mode), (x0, y0))


def draw_chair(img, cam, c):
    import blocks_people as P
    q = c['seat']
    page(img, cam, c['X'], c['Y'], c['m'], c['d'], seat_room(q), lambda S: P.FL.chair(S, **q, **(dict(part=c['part']) if c.get('part') else {}), **(dict(empty=True) if c.get('empty') and q.get('kind') else {})))


def draw_act(img, cam, c, a):
    import blocks_people as P
    G = P.laid(c['who'], a['F'][c['i']], c['view'])
    page(img, cam, c['X'], c['Y'], c['m'], c['d'], (-4.5, 4.5, -.4, 3.4), lambda S: a[c['side']](S, G, c['i']))


def draw_lying(img, cam, c):
    """A thing standing or lying where it was put down: the hand's own drawing of it, without the hand."""
    import blocks_people as P
    import blocks_poses as PO
    import body as B
    if c['kind'] in FLAT:
        Q = np.array([(x / 1., y) for x, y in c['quad']])
        col = dict(phone=(44, 46, 54), paper=(244, 241, 232), book=(124, 48, 52), clipboard=(132, 92, 58), pen=(40, 62, 120), mic=(46, 48, 54))[c['kind']]
        B.poly(img, cam, [tuple(q) for q in Q], fill=col, w=2.6)
        return
    G = dict(P.laid(c['who'], PO.turn(PO.stand(c['who']), c['view']) if c['view'] != 'front' else PO.stand(c['who']), c['view']))
    G['hand' + c['sd']] = np.zeros(2)
    G['sh' + c['sd']] = P.FL._on(G, .25)[0] + P.FL._on(G, .25)[1] * (.2 if c['sd'] == 'L' else -.2) * (1 if c['view'] == 'front' else -1)
    page(img, cam, c['X'], c['Y'], c['m'], c['d'], (-.3, .3, -.4, .4), lambda S: P.FL.HELD[c['kind']](S, G, c['sd'], dict(kind=c['kind'], free=True)))
