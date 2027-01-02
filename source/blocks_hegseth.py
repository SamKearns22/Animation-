"""MAP  blocks_hegseth: Pete Hegseth's own clothes (First Strike, 28 Dec 2026), drawn new from references/first-strike/sam-6 at full size: a charcoal navy suit with a wide dark check, a white shirt, a navy tie with
pairs of white and red stripes rising to the right of the picture, a folded pocket square like the US flag, a small shield pin on his left lapel, a dark watch on his left wrist.
A people file needs only `head: house hegseth` (and his height): blocks_people finds this file by the head's name and puts these clothes on him. His toys and how he flies them: toys.py. His two joys: `toy` and `toy big`
in references/faces/hegseth/trace.py.

  suit(s, n) ..... the front and back of the jacket, as every design of blocks_wear
  arm(...) ....... the check on a sleeve, and the watch
"""
import math

import cv2
import numpy as np

import blocks_body as B
import blocks_flat as FL
import blocks_shapes as SH
import blocks_wear as W
import toys                            # noqa: F401  (what he holds)

CLOTH, CHECK, SHIRT, NAVY, RED, WHITE, FLAG = (62, 64, 78), (55, 56, 69), (243, 242, 238), (38, 44, 84), (186, 44, 52), (240, 236, 228), (50, 86, 154)
WATCH = (34, 34, 40)
B.SEVEN['hegseth'] = dict({k: v for k, v in SH.shape('athletic', 'm').items() if k not in ('short', 'seam', 'style', 'skin', 'hair', 'brow')}, face='hegseth', wear='two_piece', kit='hegseth', design='hegseth', top=CLOTH, legs=CLOTH, shirt=SHIRT, tie=NAVY, square=FLAG, shoe=(40, 30, 28))
B.SEVEN['hegseth'].update(hand=.80, arms=.90, limb=1.02)      # hands and sleeves as in the finished films (Sam, 28 Dec: "not a caricature of objects and people"): a hand a fifth of his head's height, measured on five of them
B.CAST['hegseth'] = dict(style='none', skin=B.SK, hair=(40, 34, 32), brow=(40, 34, 32), **B.SEVEN['hegseth'])
BAND, STEP = .010, .092                # the check's dark bands: how wide, how far apart


def suit(s, n):
    top, D = s['top'], []
    for back in (0, 1):                                                                        # the check: flat bands, no pen line
        for x in np.arange(-3, 4) * STEP + .046:
            D.append(dict(p=[(x - BAND / 2, -.30), (x + BAND / 2, -.30), (x + BAND / 2, .52), (x - BAND / 2, .52)], c=CHECK, w=0, raw=1, back=back))
        for y in np.arange(-3, 6) * STEP + .035:
            D.append(dict(p=[(-.36, y - BAND / 2), (.36, y - BAND / 2), (.36, y + BAND / 2), (-.36, y + BAND / 2)], c=CHECK, w=0, raw=1, back=back))
    low = .150                                                                                 # where the jacket shuts
    half = lambda y: (n - .004) * float(np.clip((y - low) / (.462 - low), 0, 1)) ** 1.15        # noqa: E731
    ys = np.linspace(low, .462, 10)
    D.append(dict(p=[(-half(y), y) for y in ys] + [(-n - .006, .56), (n + .006, .56)] + [(half(y), y) for y in ys[::-1]], c=s['shirt'], w=0, raw=1))
    wide = lambda y: min(float(np.interp(y, [low, .185, .22, .30, .40, .464], [0, .024, .027, .024, .017, .011])), max(0., half(y) - .001))      # noqa: E731  the tie
    ty = np.linspace(low, .464, 24)
    D.append(dict(p=[(-wide(y), y) for y in ty] + [(wide(y), y) for y in ty[::-1]], c=s['tie'], w=0, raw=1))
    for y0 in (.425, .335, .240):                                                              # pairs of stripes, white over red, rising to the right
        for dy, c in ((.0, WHITE), (-.0115, RED)):
            x = np.linspace(-1, 1, 7)
            edge = lambda d: [(q * wide(y0 + dy + d + .55 * q * wide(y0)), y0 + dy + d + .55 * q * wide(y0)) for q in x]              # noqa: E731,B023
            D.append(dict(p=edge(.0058) + edge(-.0058)[::-1], c=c, w=0, raw=1))
    D.append(dict(p=[(-wide(y), y) for y in ty[::-1]] + [(wide(y), y) for y in ty], closed=0, w=.85, raw=1))
    a = n + .010
    lap = [(a, .503), (a, .503), (a + .018, .476), (a + .024, .434), (a + .024, .434), (a + .004, .424), (a + .004, .424), (a + .027, .405), (a + .027, .405), (a + .018, .345), (a - .008, .245), (.020, low + .010), (.004, low), (.004, low)] \
        + [(half(y) - .0005, y) for y in np.linspace(low + .04, .455, 7)]
    for q, way in ((W.mir(lap), -1), (lap, 1)):                                                # the lapels are the same cloth folded over: the check goes on across them, leaning with the fold (it stopped at them, and the chest looked plain: 2 Jan)
        c_ = W.curve(q, True)
        D.append(dict(p=c_, c=top, w=0, raw=1))
        t = math.radians(13) * way
        u_, v_ = np.array([math.cos(t), math.sin(t)]), np.array([-math.sin(t), math.cos(t)])     # across and up the folded cloth
        D += [dict(p=p_, c=CHECK, w=0, raw=1) for at, d_ in [(.082 * way, u_)] + [(y, v_) for y in (.245, .337, .429)] for p_ in [_within(c_, d_, at + (0. if d_ is u_ else 0.))] if len(p_) > 2]
        D.append(dict(p=q, w=1))
    D.append(dict(p=[(.003, low), (.005, .06), (.006, -.06)], closed=0, w=1))
    ring = lambda x, y, r: [(x + r * math.cos(q), y + r * math.sin(q)) for q in np.linspace(0, 2 * np.pi, 13)[:-1]]              # noqa: E731
    D += [dict(p=ring(-.010, y, .0060), c=(30, 30, 36), w=.6) for y in (low - .024, low - .115)]
    D += _square(s['wide']) + _pin(a + .010, .452)
    pocket = W.dbl((.072, .030), (.146, .036), (.148, .004), (.073, -.003))
    D += [dict(p=q, c=top, w=.8, sheet=1) for q in (pocket, W.mir(pocket))]
    return D + [dict(p=[(0, .488), (0, .20), (0, -.16)], closed=0, w=.7, back=1), dict(p=[(-n - .02, .497), (-n - .012, .478), (0, .470), (n + .012, .478), (n + .02, .497)], closed=0, w=.85, back=1)]


def cloth(S, G, m):
    """The check on the coat seen from the side."""
    k, g, q = G['k'], G['face'], S.mask()
    at = lambda p: FL.body(G, np.array(p, float) * [g, 1])                                   # noqa: E731
    for x in np.arange(-3, 4) * STEP + .030:
        q = S.poly(np.vstack([at([(x - BAND / 2, y) for y in np.linspace(-.25, .50, 24)]), at([(x + BAND / 2, y) for y in np.linspace(.50, -.25, 24)])]), q)
    for y in np.arange(-3, 6) * STEP + .035:
        q = S.poly(at([(-.3, y - BAND / 2), (.3, y - BAND / 2), (.3, y + BAND / 2), (-.3, y + BAND / 2)]), q)
    own = np.abs(S.im.astype(np.int16) - np.array(G['s']['top'], np.int16)).max(-1) <= 3
    S.im[(q > 127) & (m > 127) & own] = np.array(CHECK, np.uint8)


def _within(p, d, at):
    """The part of a shape (points) that lies in one band of the check: across d, BAND wide, at that distance."""
    for s_, lim in ((1, at - BAND / 2), (-1, -(at + BAND / 2))):
        h = (p @ d) * s_ - lim
        out = []
        for i in range(len(p)):
            j = (i + 1) % len(p)
            if h[i] >= 0:
                out.append(p[i])
            if (h[i] >= 0) != (h[j] >= 0):
                out.append(p[i] + (p[j] - p[i]) * h[i] / (h[i] - h[j]))
        p = np.array(out)
        if len(p) < 3:
            return p
    return p


def leg(S, G, sd, path, rr, m):
    """The check goes on down the trousers: the suit is one cloth (2 Jan). Bands across at their true distances along the leg (a thigh that comes at us has them closer together), two down it."""
    k, s, far = G['k'], G['s'], G['side'] and sd != G['near']
    base = B.dk(s['legs'], FL.FAR if far else 1)
    d = np.gradient(path, axis=0)
    d /= np.linalg.norm(d, axis=1, keepdims=True) + 1e-9
    nn = np.stack([-d[:, 1], d[:, 0]], 1)
    L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(path, axis=0), axis=1))]
    i = int(np.argmin(np.linalg.norm(path - G['kn' + sd], axis=1)))
    near_, low_ = max(.74, L[i] / (s['thigh'] * k)) if L[i] > .12 * s['thigh'] * k else 0., (L[-1] - L[i]) / (s['shin'] * k)                     # how much of its true length each half shows
    b, q = BAND * .5 * k, S.mask()
    at = lambda l, A: np.array([np.interp(l, L, A[:, j]) for j in (0, 1)])                    # noqa: E731
    marks = [(L[i] - z * near_ * k, near_) for z in np.arange(.060, s['thigh'], STEP) if near_ > .12] + [(L[i] + z * low_ * k, low_) for z in np.arange(STEP - .060, s['shin'], STEP)]
    bent = float(d[max(0, i - 12)] @ d[min(len(d) - 1, i + 12)]) < .8
    for l, f in marks:
        if 0 < l < L[-1] and not (bent and abs(l - L[i]) < .030 * k):
            c, u, v = at(l, path), B.unit(at(l, d)), B.unit(at(l, nn)) * min(.15, float(np.interp(l, L, rr)) / k * 1.45) / .15      # no wider than the leg: never into the other one
            q = S.poly([c + u * b * min(1., .5 + f / 2) + v * .15 * k, c - u * b * min(1., .5 + f / 2) + v * .15 * k, c - u * b * min(1., .5 + f / 2) - v * .15 * k, c + u * b * min(1., .5 + f / 2) - v * .15 * k], q)
    for o in (-STEP / 2, STEP / 2):
        mid = path + nn * (np.minimum(STEP / 2, rr / k * .62) * np.sign(o) * k)[:, None]
        q = S.poly(np.vstack([mid + nn * b, (mid - nn * b)[::-1]]), q)
    own = np.abs(S.im.astype(np.int16) - np.array(base, np.int16)).max(-1) <= 3                 # the trousers' own cloth and nothing else
    S.im[(q > 127) & (m > 127) & own] = np.array(B.dk(CHECK, FL.FAR if far else 1), np.uint8)


def _square(wide):
    """The fold of a flag out of his breast pocket: three white stars on blue, each on its own, then red and white stripes, tapering to a point; the pocket's welt under it, closed all round. It sits between the lapel
    (slimmed on 2 Jan to the photo's width, sam-6: its point six tenths of the way to the sleeve; its edge is at .101 here) and the sleeve (.155): crossing either, a line ran through it (Sam, 2 Jan). wide: how much the chest is widened when it is laid on him (a star must not be)."""
    x0, x1, xb, y, r = .1090, .1470, .1300, .318, .10                                         # xb: where the blue ends; r: it rises to the right like the pocket
    lo, hi = (lambda x: y + (x - x0) * r), (lambda x: y + (x - x0) * r + .0270 * (1 - .58 * (x - x0) / (x1 - x0)))      # noqa: E731
    slab = lambda a, b: [(a, lo(a)), (b, lo(b)), (b, hi(b)), (a, hi(a))]                      # noqa: E731
    n = (x1 - xb) / 5
    D = [dict(p=slab(x0, x1), c=WHITE, w=0, raw=1), dict(p=slab(x0, xb), c=FLAG, w=0, raw=1)]
    D += [dict(p=slab(xb + n * i, xb + n * (i + 1)), c=RED, w=0, raw=1) for i in (0, 2, 4)]
    star = lambda x, q, k: [(x + k / wide * (1 if i % 2 == 0 else .45) * math.sin(math.pi * i / 5), q + k * (1 if i % 2 == 0 else .45) * math.cos(math.pi * i / 5)) for i in range(10)]      # noqa: E731
    D += [dict(p=star(x, y + q, .0050), c=WHITE, w=0, raw=1) for x, q in ((.1136, .0190), (.1250, .0172), (.1188, .0078))]
    D.append(dict(p=slab(x0, x1), w=.7, raw=1))
    return D + [dict(p=[(x0 - .003, lo(x0 - .003)), (x1 + .003, lo(x1 + .003)), (x1 + .003, lo(x1 + .003) - .010), (x0 - .003, lo(x0 - .003) - .010)], c=CLOTH, w=.7, raw=1)]


def _pin(x, y):
    """A small enamel shield on his left lapel: our own, blue over red with a pale middle."""
    sh = [(-.0085, .010), (.0085, .010), (.0085, -.002), (0, -.012), (-.0085, -.002)]
    at = lambda q: [(x + a, y + b) for a, b in q]                                              # noqa: E731
    return [dict(p=at(sh), c=RED, w=0, raw=1), dict(p=at([(-.0085, .010), (.0085, .010), (.0085, .002), (-.0085, .002)]), c=FLAG, w=0, raw=1),
            dict(p=at([(-.0025, .010), (.0025, .010), (.0025, -.009), (-.0025, -.009)]), c=WHITE, w=0, raw=1), dict(p=at(sh), w=.7, raw=1)]


def arm(S, G, sd, path, rr, m):
    """The check on the sleeve (only where the sleeve's own cloth shows, so never over a toy) and the watch."""
    k, far = G['k'], G['side'] and sd != G['near']
    base = B.dk(G['s']['top'], FL.FAR if far else 1)
    d = np.gradient(path, axis=0)
    d /= np.linalg.norm(d, axis=1, keepdims=True) + 1e-9
    nn = np.stack([-d[:, 1], d[:, 0]], 1)
    L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(path, axis=0), axis=1))]
    q = S.mask()
    b = BAND * .5 * k
    way = lambda at: B.unit(np.array([np.interp(at + .035 * k, L, path[:, j]) - np.interp(at - .035 * k, L, path[:, j]) for j in (0, 1)]))      # noqa: E731
    fold = max(L, key=lambda at: -float(way(at - .035 * k) @ way(at + .035 * k)) if .1 * k < at < L[-1] - .1 * k else -9.)       # the elbow; bent sharply, no band crosses it: they ran over one another like a scribble (31 Dec)
    bend = float(way(fold - .05 * k) @ way(fold + .05 * k))
    tight, room = bend < .86, .046 + .024 * float(np.clip(.5 - bend, 0, 1))                             # from 30 degrees on (2 Jan: at 50 the bands still fanned across one another)
    for at in np.arange(.075, L[-1] / k, STEP) * k:                                             # round the sleeve, no longer than the sleeve is wide
        if tight and abs(at - fold) < room * k:
            continue
        c, u, v = (np.array([np.interp(at, L, A[:, j]) for j in (0, 1)]) for A in (path, d, nn))
        w = min(.09 * k, float(np.interp(at, L, rr)) * (.98 if tight else 9.))
        q = S.poly([c + u * b + v * w, c - u * b + v * w, c - u * b - v * w, c + u * b - v * w], q)
    mid = path + nn * (rr * .10)[:, None]
    for i in ([(L > .05 * k) & (L < fold - room * k), L > fold + room * k] if tight else [L > .05 * k]):      # and one band down it
        if i.sum() > 1:
            q = S.poly(np.vstack([mid[i] + nn[i] * b, (mid[i] - nn[i] * b)[::-1]]), q)
    own = np.abs(S.im.astype(np.int16) - np.array(base, np.int16)).max(-1) <= 3                 # the sleeve's own cloth and nothing else: never a hand or a toy in front of it
    S.im[(q > 127) & (m > 127) & own] = np.array(B.dk(CHECK, FL.FAR if far else 1), np.uint8)
    if sd in G.get('tucked', ()) or far:
        return
    Wr, fa, r = G['wr' + sd], B.unit(G['wr' + sd] - G['el' + sd]), B.hand_r(G['s']) * k          # the hand's near edge is .28 of a hand short of the wrist: cuff and watch go before that
    lk = .4 + .6 * (.3 + .7 * G['s']['limb']) * G['s'].get('arms', 1.)
    band = lambda a, b, w: S.tube([Wr + fa * (a * k - .28 * r), Wr + fa * (b * k - .28 * r)], np.array([w, w]) * k * lk, start=False)      # noqa: E731
    S.shape(band(-.024 if sd == 'L' else -.014, .02, .0375), G['s']['shirt'], .85)
    if sd == 'L':
        S.shape(band(-.011, .02, .0395), WATCH, .8)
    how = (G['J']['F'].get('held') or {}).get(sd)                                                # the hand, and what it holds, in front of its own cuff
    S.shape(S.disc(G['hand' + sd], r), B.face_of(G['s']).P['col']['skin'])
    if how and sd not in G.get('laid', ()):
        FL.hold(S, G, sd, how)


W.DESIGN['hegseth'] = suit
FL.KIT['hegseth'] = dict(arm=arm, leg=leg, cloth=cloth)
