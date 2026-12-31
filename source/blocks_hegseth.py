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
    lap = [(a, .503), (a, .503), (a + .024, .476), (a + .043, .434), (a + .043, .434), (a + .014, .424), (a + .014, .424), (a + .048, .405), (a + .048, .405), (a + .040, .345), (a + .010, .245), (.020, low + .010), (.004, low), (.004, low)] \
        + [(half(y) - .0005, y) for y in np.linspace(low + .04, .455, 7)]
    D += [dict(p=q, c=top, w=1) for q in (W.mir(lap), lap)]
    D.append(dict(p=[(.003, low), (.005, .06), (.006, -.06)], closed=0, w=1))
    ring = lambda x, y, r: [(x + r * math.cos(q), y + r * math.sin(q)) for q in np.linspace(0, 2 * np.pi, 13)[:-1]]              # noqa: E731
    D += [dict(p=ring(-.010, y, .0060), c=(30, 30, 36), w=.6) for y in (low - .024, low - .115)]
    D += _square() + _pin(a + .023, .452)
    pocket = W.dbl((.072, .030), (.146, .036), (.148, .004), (.073, -.003))
    D += [dict(p=q, c=top, w=.8, sheet=1) for q in (pocket, W.mir(pocket))]
    return D + [dict(p=[(0, .488), (0, .20), (0, -.16)], closed=0, w=.7, back=1), dict(p=[(-n - .02, .497), (-n - .012, .478), (0, .470), (n + .012, .478), (n + .02, .497)], closed=0, w=.85, back=1)]


def _square():
    """The fold of a flag out of his breast pocket: blue with white stars, then red and white stripes, tapering to a point; the pocket's welt under it."""
    x0, x1, y, r = .098, .156, .338, .10                                                     # r: it rises to the right like the pocket
    lo, hi = (lambda x: y + (x - x0) * r), (lambda x: y + (x - x0) * r + .0265 * (1 - .72 * (x - x0) / (x1 - x0)))      # noqa: E731
    slab = lambda a, b: [(a, lo(a)), (b, lo(b)), (b, hi(b)), (a, hi(a))]                      # noqa: E731
    D = [dict(p=slab(x0, x1), c=WHITE, w=0, raw=1), dict(p=slab(x0, .128), c=FLAG, w=0, raw=1)]
    D += [dict(p=slab(a, a + .0056), c=RED, w=0, raw=1) for a in (.128, .1392, .1504)]
    star = lambda x, q, k: [(x + k * (1 if i % 2 == 0 else .45) * math.sin(math.pi * i / 5), q + k * (1 if i % 2 == 0 else .45) * math.cos(math.pi * i / 5)) for i in range(10)]      # noqa: E731
    D += [dict(p=star(x, (lo(x) + hi(x)) / 2, k), c=WHITE, w=0, raw=1) for x, k in ((.1040, .0062), (.1138, .0056), (.1228, .0050))]
    D.append(dict(p=slab(x0, x1), w=.7, raw=1))
    return D + [dict(p=[(x0 - .004, lo(x0 - .004)), (x1 + .006, lo(x1 + .006)), (x1 + .006, lo(x1 + .006) - .011), (x0 - .004, lo(x0 - .004) - .011)], c=CLOTH, w=.7, raw=1)]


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
    tight = float(way(fold - .05 * k) @ way(fold + .05 * k)) < .5
    for at in np.arange(.075, L[-1] / k, STEP) * k:                                             # round the sleeve, no longer than the sleeve is wide
        if tight and abs(at - fold) < .055 * k:
            continue
        c, u, v = (np.array([np.interp(at, L, A[:, j]) for j in (0, 1)]) for A in (path, d, nn))
        w = min(.09 * k, float(np.interp(at, L, rr)) * (.98 if tight else 9.))
        q = S.poly([c + u * b + v * w, c - u * b + v * w, c - u * b - v * w, c + u * b - v * w], q)
    mid = path + nn * (rr * .10)[:, None]
    for i in ([(L > .05 * k) & (L < fold - .05 * k), L > fold + .05 * k] if tight else [L > .05 * k]):      # and one band down it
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
FL.KIT['hegseth'] = dict(arm=arm)
