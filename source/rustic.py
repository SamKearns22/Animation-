"""MAP  rustic: the paper look, built in: the paper's colours, shadows and grain, pencil in the hair, calmer eyes (Sam, 26 Dec). Every new film, clip and picture has it with nothing to write.
The edge: ONE FINE, EVEN PEN; PEOPLE AND OTHER CHARACTERS RIPPLE GENTLY, SETTINGS AND PROPS ARE STRAIGHT (Sam, 28 Dec; notes/archive/house-line-job.md). The thick swelling pen of 26 Dec is off: only the films in KEPT, drawn before that day, still have it, and no plan word turns it on.

  EDGE, KEPT, look_of, wear, fine .. which line this film has; how thick it is: houseline.py
  straight(S, draw) ....................... a thing in somebody's hand stays straight while they ripple (blocks_flat.hold does it)

  ON[0] .................. the one setting. film_plan.film sets it from the plan; read it when drawing, never when a file is loaded
  noise, field, levels ... the wobble: a fixed lattice of numbers read in a thing's OWN place and size, so an edge never crawls: levels() is for something that grows or shrinks (a zoom, a walk to us)
  snip(D) ................ the head's outside edges cut with scissors, in the head's own units (blocks_face.Draw, after solids())
  cut(q) ................. the same for the outlines of a head seen from the side (blocks_side._shapes)
  pencil(P) .............. pencil lines in the hair, more strands of the trace (blocks_face.Draw, blocks_side.Draw)
  calm(...) .............. lids a little lower, never past a floor; the iris a little smaller (blocks_face.Draw.eye, blocks_side.Draw._eye)
  person(S, G, bare) ..... everything one person painted on a sheet: wobble and uneven pen in the place of the head, the body and each half limb (blocks_flat.person)
  thing(S, bare, at, turn) the same for an animal or a creature, never a prop (a film's own extra calls it)
  page, mine, whole, line  the set's own rough line, laid once when the whole picture is painted (film_plan.Film.paint); people have theirs already and are left out of it
  LOOK, colour ........... duller, warmer colours; a longer shadow, more grain (house_look.apply)

Sizes are in dots of a finished 1080 picture.
"""
import zlib

import cv2
import numpy as np
from scipy import ndimage as nd

ON = [True]
EDGE = ['house']              # 'house': an even pen (houseline.py), a gentle ripple on people and other characters, every setting and prop straight: every new film, clip and picture (Sam, 28 Dec, his last word:
#                               "props/settings get straight lines but humans and other characters get the ripple").
#                               'rough': the thick, swelling pen of 26 Dec, OUT ("I absolutely do not want to see that original style again"): only for a film in KEPT
KEPT = {'first-strike': 'rough', 'commons': 'rough', 'christmas-preach': 'rough', 'rough-look': 'rough', 'patriots-2-new': 'smooth'}      # films drawn, and seen by Sam, before 28 Dec: they come out as they were. Nothing is added here


def look_of(name):
    """'house', 'rough' or 'smooth' (the old clean line, without the paper look's colours, eyes and pencil): what this film is drawn with."""
    return KEPT.get(str(name).replace('_', '-'), 'house')


def wear(look):
    """From here on everything is drawn with this look."""
    ON[0], EDGE[0] = look != 'smooth', 'rough' if look == 'rough' else 'house'


def fine():
    """The house line: one even width (houseline.LW), a gentle ripple on characters, settings and props straight."""
    return ON[0] and EDGE[0] != 'rough'


PRESS = [1.]                  # how hard the pen presses (its thick places): 1 the house's; less for a film whose lines must stay fine (First Strike: "a much more understated look", Sam, 28 Dec)
CALM, FLOOR = .84, .72        # lids come down to this much of how they were, but never past where they show this share of the iris; eyes already that low are left alone (the King's: "become too closed?", Sam, 26 Dec)
SNIP = .27, .036              # the head's scissor snips: how long, how far out (100 head units)
SIZES = 500., 2000.           # dots to a metre: people drawn smaller than the first have a smaller wobble to match (a far head keeps its features), bigger than the second a bigger one
SET = 2.2                     # how far the set's lines wander
LOOK = dict(shadow_dx=5., shadow_dy=7., paper_depth=.72, light=.12, ink_px=4., patch=(0., .02), patch_big=(9., 10.), lines_join=True, thin_px=2.6, same=.08)      # over house_look.LOOK. ink_px: an outline is dark and up to 8 dots thick, not 6: a glasses rim with a rough edge was half outline, half shape.
# patch, patch_big, lines_join: skin beside skin, or coat beside coat, is ONE piece of paper whatever lines lie between, however big the patch; only another colour casts a shadow. house_look's own
# limit (a patch under 30% of the face) let the King's cheek through: beside his nose a shadow came and went all through the queue (Sam, 25 and 27 Dec).
# The shadows' edge and strength are house_look's own: near-hard ones (soft 1, .30, ink 5.7: the clip Sam passed) blinked on and off as heads moved, eight times as much (source/shadowtest.py; Sam, 25 Dec: "fix them permanently")
WHITE = (234, 229, 216)       # the white of an eye
_G = [np.random.default_rng(40 + i).uniform(-1, 1, (64, 64)).astype(np.float32) for i in range(5)]


# ------------------------------------------------------------------------------------------------ the wobble
def noise(i, u, v, step):
    """The lattice read at any places, straight between its points (so an edge moved by it is cut in straight snips)."""
    u, v = np.mod(np.asarray(u, np.float32) / step, 64), np.mod(np.asarray(v, np.float32) / step, 64)
    a, b = u.astype(np.int32), v.astype(np.int32)
    p, q = u - a, v - b
    a, b = a & 63, b & 63
    c, d = (a + 1) & 63, (b + 1) & 63
    g = _G[i]
    return (g[b, a] * (1 - p) + g[b, c] * p) * (1 - q) + (g[d, a] * (1 - p) + g[d, c] * p) * q


def levels(r):
    """A thing drawn r times the size its wobble was made for: [(how much finer the wobble is read, its weight)]. It grows with the thing, so it never slides over it; from about 1.6 times on it hands over
    to a finer one, so that a long walk to the camera does not end in huge snips."""
    L = np.log2(max(r, 1e-3))
    lo = np.floor(L)
    w = float(np.clip((L - lo - .55) / .4, 0, 1))
    w = w * w * (3 - 2 * w)
    return [(2. ** (lo + i), k) for i, k in ((0, 1 - w), (1, w)) if k > .01]


def field(u, v, cut, r=1., size=1.):
    """At places u, v (dots, in a part's own frame, at the size the wobble was made for): (dx, dy) now, and how hard the pen presses, 0 to 1. r: how much bigger it is drawn now; size: snips this much bigger."""
    dx = dy = pen = 0.
    for k, w in levels(r):
        a, b, s = u * k / size, v * k / size, w * size * r / k
        dx = dx + s * (cut * noise(0, a, b, 40) + .7 * noise(1, a, b, 5.3))
        dy = dy + s * (cut * noise(2, a, b, 40) + .7 * noise(3, a, b, 5.3))
        pen = pen + w * np.clip(.5 + .5 * noise(4, a, b, 9.3), 0, 1)
    return (dx, dy), pen * (0. if fine() else PRESS[0])          # the house pen is even: no line swells


# ------------------------------------------------------------------------------------------------ the head
def snip(D):
    """blocks_face.Draw's piece map with its edges cut in straight snips. The snips belong to the head: they turn and lean with it."""
    import blocks_face as BF
    h, w = D.N.shape
    r, P0 = BF.RES, BF.PIVOT
    _snips(D, h, w, r, P0)
    n = (D.N == BF.NECK).astype(np.uint8)                              # a sliver of neck beside the jaw is jaw: its own line ran beside the jaw's, in specks, when a head shook
    if n.any():
        thin = n & ~cv2.morphologyEx(n, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * int(round(4 * r)) + 1,) * 2))
        D.N[(thin > 0) & (cv2.dilate((D.N == BF.SKIN).astype(np.uint8), np.ones((2 * int(round(5 * r)) + 1,) * 2, np.uint8)) > 0)] = BF.SKIN


def _snips(D, h, w, r, P0):
    Y, X = np.mgrid[:h, :w].astype(np.float32)
    T = np.stack([X.ravel() / r + D.box[0] - P0[0], Y.ravel() / r + D.box[1] - P0[1]], 1) @ D.R[:2, :2] * [np.sign(D.R[0, 0]) or 1, 1]
    q = T / 100. / SNIP[0]
    dx, dy = (noise(i, q[:, 0], q[:, 1], 1.).reshape(h, w) * SNIP[1] * 100 * r for i in (0, 2))
    D.N, D.D = (cv2.remap(v.astype(np.float32), (X + dx).astype(np.float32), (Y + dy).astype(np.float32), cv2.INTER_NEAREST).astype(v.dtype) for v in (D.N, D.D))


def cut(q, k=1.):
    """An outline in head units (z ahead, y down) with the same snips; a point two outlines share goes the same way in both."""
    q = np.asarray(q, float)
    L = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]
    t = np.union1d(L, np.arange(0, L[-1], 4.))
    p = np.stack([np.interp(t, L, q[:, i]) for i in (0, 1)], 1)
    a = p / 100. / SNIP[0]
    face = 1 - .55 * np.clip((p[:, 0] + 20) / 40, 0, 1)                 # the profile itself keeps its likeness: less there
    return p + np.stack([noise(i, a[:, 0], a[:, 1], 1.) for i in (0, 2)], 1) * (SNIP[1] * 100 * k * face)[:, None]


def tone(c):
    """The pencil on this hair. White hair gets a lighter one (it turned the King grey)."""
    c = np.array(c, float)
    return tuple(int(v) for v in (c * .70 if c.sum() > 480 else c * .45 if c.sum() > 150 else np.minimum(c * 1.9 + 14, 255)))


def _lines(f, n, seed, inside):
    """n pencil lines inside an outline, fanning from its middle: [three points, how strong]."""
    r = np.random.default_rng(seed)
    f = f.astype(np.float32)
    lo, hi = f.min(0), f.max(0)
    cx, out = (lo[0] + hi[0]) / 2, []
    for _ in range(900):
        if len(out) >= n:
            break
        p = r.uniform(lo, hi)
        L = r.uniform(20, 50)
        s = (p[0] - cx) / (hi[0] - lo[0]) * 1.1 + r.normal(0, .12)
        d = np.array([s, np.sqrt(max(.1, 1 - min(.9, s * s)))]) * L
        if min(cv2.pointPolygonTest(f[:, None], tuple(map(float, q)), True) for q in (p, p + d / 2, p + d)) < inside:
            continue
        out.append(([tuple(p), tuple(p + d / 2 + r.normal(0, .8, 2)), tuple(p + d)], r.uniform(.9, 1.5), r.uniform(.4, .8)))
    return out


PENCIL = .02                  # a pencil line's own `face` mark: these may cross, or they came and went as a head shook


def pencil(F, side=False):
    """This face's pencil lines, as strands of its trace: they go wherever the hair goes. Worked out once a face."""
    P = F.P
    if P.get('masked') or not P.get('hair'):
        return []
    key = '_pencil_side' if side else '_pencil'
    if not hasattr(F, key):
        import blocks_face as BF
        out = []
        for n, h in enumerate(P['hair']):
            if h.get('behind') or side and 'side' not in h:
                continue
            c = h.get('c', P['col']['hair'])
            for p, w, a in _lines(BF.smooth(h['side' if side else 'front'], 200, True), 55 if sum(c) > 480 else 85, 5, 3):
                out.append(dict(p=p, n=n, w=w, c=tone(c), a=a, face=PENCIL, **({'side': True} if side else {})))
        setattr(F, key, out)
    return getattr(F, key)


def swept(F):
    """The pencil on a head that has its own three-quarter drawing (`three` in its trace): short lines along the way its strands are combed (`three['sweep']` adds paths where there are none), [dict(p, w, a)], on the drawing itself.
    Such a head had none until 2 Jan 2027, and Trump's hair looked plain beside Hegseth's (Sam: "How could we improve Trump and bring him in line to the same quality"). Worked out once a face."""
    if not hasattr(F, '_swept'):
        import blocks_face as BF
        W = F.P['three']; r = np.random.default_rng(5); n = 60 if sum(F.P['col']['hair']) > 480 else 90; out = []
        flow = [np.asarray(q, float) for q in [s['p'] for s in W.get('strands', ())] + list(W.get('sweep', ()))]
        shapes = [BF.smooth(q, 200, True).astype(np.float32) for q in list(W['hair']) + list(W.get('rear', ()))]
        if flow and shapes:
            mid, way = np.vstack([(f[1:] + f[:-1]) / 2 for f in flow]), np.vstack([f[1:] - f[:-1] for f in flow]); way = way / np.linalg.norm(way, axis=1)[:, None]
            lo, hi = np.vstack(shapes).min(0), np.vstack(shapes).max(0)
            for _ in range(2000):
                if len(out) >= n:
                    break
                L, q = r.uniform(16, 42), [r.uniform(lo, hi)]
                for _ in range(3):
                    w = np.exp(-(np.linalg.norm(mid - q[-1], axis=1) / 16) ** 2) + 1e-9; v = (way * w[:, None]).sum(0); q.append(q[-1] + v / max(np.linalg.norm(v), 1e-9) * L / 3)
                if max(min(cv2.pointPolygonTest(f[:, None], tuple(map(float, k)), True) for k in q) for f in shapes) > 4:
                    out.append(dict(p=[tuple(k) for k in q], w=r.uniform(.9, 1.5), a=r.uniform(.45, .85)))
        F._swept = out
    return F._swept


def calm(op, iris, high):
    """(how open the lids are now, how much smaller the iris): op open before, iris its radius, high the eye's height when fully open."""
    to = max(op * CALM, min(op, FLOOR * 2 * iris / max(high, 1e-6)))
    k = float(np.clip((op - to) / max(1e-6, op * (1 - CALM)), 0, 1))
    return to, 1 - .14 * k


# ------------------------------------------------------------------------------------------------ a person on a sheet
REF = {}                      # who -> dots to a metre at the middle of this shot (film_plan.Film.paint): the size their wobble is made for. Nobody here: the size they are drawn
RAN = [0]                     # how many people were drawn


def size_of(ppm):
    return min(1., ppm / SIZES[0]) * max(1., ppm / SIZES[1])


def _segments(S, G, px):
    """The frames the wobble is read in, a part of the drawing each: {part: [(where it starts, its turn, where it ends)]} in finished dots."""
    import blocks_body as BB
    pt = lambda p: np.asarray(S.pt(np.asarray(p, float)[:2])) * px       # noqa: E731
    J = G['J']
    sh, hip = (pt(G['shL']) + pt(G['shR'])) / 2, (pt(G['hipL']) + pt(G['hipR'])) / 2
    Rh, o = J['R'][BB.B['head']], 1 if G['view'] == 'front' else -1
    roll = np.arctan2(Rh[0, 1], Rh[1, 1]) * .9 if G['side'] else np.clip(-np.arctan2(o * Rh[1, 0], abs(Rh[0, 0]) + .3) * 1.3, -.45, .45)
    t = sh - hip
    body = [(hip, np.arctan2(t[0], -t[1]))]
    A = pt(G['A']) if 'A' in G else sh
    seg = {'body': body, 'before': body, 'head': [(A + [J['u'] * S.px * px * float(J['F'].get('shake', 0.)), 0], roll)]}
    line = lambda a, b: (pt(G[a]), np.arctan2(*(pt(G[b]) - pt(G[a]))[::-1]), pt(G[b]))      # noqa: E731
    for s in 'LR':
        seg['arm' + s] = [line('sh' + s, 'el' + s), line('el' + s, 'hand' + s)]
    seg['legs'] = [line('hip' + s, 'kn' + s) for s in 'LR'] + [line('kn' + s, 'an' + s) for s in 'LR']
    return seg


def _changed(a, b):
    """Where two pictures differ, 255."""
    d = cv2.absdiff(np.ascontiguousarray(a), np.ascontiguousarray(b))
    return cv2.bitwise_not(cv2.inRange(d, (0, 0, 0), (0, 0, 0)))


def person(S, G, bare, painted=None):
    """Everything this person painted on the sheet S (bare: the sheet before them), its edges and lines made rough in the place of the part each belongs to.
    painted: the dots they really painted (255), when their own colour is already on the sheet: blocks_flat.person."""
    RAN[0] += 1
    ss, page = S.ss, getattr(S, 'page', PAGE[0])
    px, step = 1. / (ss * page), max(1, int(round(page)))                 # a finished dot; and the wobble is worked out at every second one
    mask = _changed(S.im, bare) if painted is None else painted
    x, y, w, h = cv2.boundingRect(mask)
    if not w or not S.lab.any():
        return
    q = 2 * ss * step
    g = 3 * q
    y0, x0, y1, x1 = max(0, y - g) // q, max(0, x - g) // q, -(-min(S.H, y + h + g) // q), -(-min(S.W, x + w + g) // q)
    lab = S.lab[y0 * step:y1 * step:step, x0 * step:x1 * step:step]
    if not lab.any():
        return
    H, W = lab.shape
    ix = nd.distance_transform_edt(lab == 0, return_distances=False, return_indices=True)
    L = lab[ix[0], ix[1]]
    ppm = S.px * px
    r = ppm / (REF.get(G.get('who')) or ppm)
    size = size_of(ppm / r)
    seed = zlib.crc32(str(G['s'].get('face')).encode()) % 977
    seg = _segments(S, G, px)
    yy, xx = np.mgrid[:H, :W].astype(np.float32)
    xx, yy = ((xx + x0) * q + q / 2) * px, ((yy + y0) * q + q / 2) * px
    out = np.zeros((3, H, W), np.float32)
    for i, name in enumerate(S.names):
        m = L == i + 1
        if not m.any():
            continue
        Q, X, Y = seg.get(name) or seg['body'], xx[m], yy[m]
        who = np.zeros(len(X), int)
        if len(Q) > 1:
            D = []
            for a, _, b in Q:
                d = b - a
                t = np.clip(((X - a[0]) * d[0] + (Y - a[1]) * d[1]) / max(1e-6, d @ d), 0, 1)
                D.append(np.hypot(X - a[0] - t * d[0], Y - a[1] - t * d[1]))
            who = np.argmin(D, 0)
        v = np.zeros((3, len(X)), np.float32)
        for j, k_ in enumerate(Q):
            k = who == j
            if not k.any():
                continue
            c, s = np.cos(k_[1]), np.sin(k_[1])
            u, t = (X[k] - k_[0][0]) / r, (Y[k] - k_[0][1]) / r
            off = seed + 131. * (zlib.crc32(name.encode()) % 17) + 57. * j
            (a, b), p = field(c * u + s * t + off, -s * u + c * t + off * .7, 1.6 if name == 'head' else 3.0, r, size)
            v[:, k] = c * a - s * b, s * a + c * b, p
        out[:, m] = v
    join = cv2.morphologyEx(L.astype(np.uint8), cv2.MORPH_GRADIENT, np.ones((3, 3), np.uint8)) > 0      # where two parts meet the one's wobble runs over into the other's: a line on the join itself was torn into dots
    if join.any():
        w = np.clip(cv2.GaussianBlur(cv2.dilate(join.astype(np.float32), np.ones((9, 9), np.uint8)), (0, 0), 2), 0, 1)
        for v in out[:2]:
            v += (cv2.GaussianBlur(v, (0, 0), 4) - v) * w
    at = np.s_[y0 * q:min(S.H, y1 * q), x0 * q:min(S.W, x1 * q)]
    th, tw = at[0].stop - at[0].start, at[1].stop - at[1].start

    def big(a):
        a = cv2.resize(cv2.GaussianBlur(a, (0, 0), .9), (W * q, H * q), interpolation=cv2.INTER_LINEAR)
        return cv2.copyMakeBorder(a, 0, max(0, th - H * q), 0, max(0, tw - W * q), cv2.BORDER_REPLICATE)[:th, :tw]
    _lay(S.im, at, bare, mask, big(out[0]) / px, big(out[1]) / px, big(out[2]) * min(1., size), 1. / px, getattr(S, 'hard', None), S.whole.values())


def thing(S, bare, at, turn=0., cut=3., ref=None):
    """A CHARACTER that is no person drawn by the kit (an animal, a creature, somebody drawn by a file of their own). Never a car or any other prop: those are straight, and need nothing. Everything painted on S since `bare`, made rough in its own place, so its edges go with it and never crawl. at: a point of it, metres;
    turn: how far it leans, degrees, anticlockwise; ref: dots to a metre its wobble is made for (its size at the middle of the shot), if it grows or shrinks."""
    if not ON[0]:
        return
    RAN[0] += 1
    mask = _changed(S.im, bare)
    x, y, w, h = cv2.boundingRect(mask)
    if not w:
        return
    px, q = 1. / (S.ss * getattr(S, 'page', PAGE[0])), 2
    g = int(round(8 / px))
    at_ = np.s_[max(0, y - g):min(S.H, y + h + g), max(0, x - g):min(S.W, x + w + g)]
    H, W = at_[0].stop - at_[0].start, at_[1].stop - at_[1].start
    yy, xx = np.mgrid[:int(np.ceil(H * px / q)) + 1, :int(np.ceil(W * px / q)) + 1].astype(np.float32)      # every second finished dot
    A = np.asarray(S.pt(np.asarray(at, float)), float) * px
    r = S.px * px / (ref or S.px * px)
    X, Y = (xx * q + at_[1].start * px - A[0]) / r, (yy * q + at_[0].start * px - A[1]) / r
    c, s = np.cos(-np.radians(turn)), np.sin(-np.radians(turn))
    (a, b), pen = field(c * X + s * Y + 300, -s * X + c * Y + 200, cut, r, size_of(S.px * px / r))
    M = np.float32([[px / q, 0, 0], [0, px / q, 0]])
    big = lambda v: cv2.warpAffine(cv2.GaussianBlur(np.asarray(v, np.float32), (0, 0), .9), M, (W, H), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)      # noqa: E731
    _lay(S.im, at_, bare, mask, big(c * a - s * b) / px, big(s * a + c * b) / px, big(pen), 1. / px)


def straight(S, draw):
    """A thing in somebody's hand: drawn on their sheet, and kept straight while their own edges ripple (blocks_flat.hold)."""
    if not fine() or S.lab is None:
        return draw()
    was = S.im.copy()
    draw()
    m = _changed(S.im, was) > 0
    if getattr(S, 'hard', None) is None:
        S.hard = np.zeros(m.shape, bool), np.zeros_like(S.im)
    S.hard[0][m] = True
    S.hard[1][m] = S.im[m]


def _lay(im, at, bare, mask, dx, dy, pen, dot, hard=None, along=()):
    """The piece `at` of im moved by dx, dy, its lines thicker where the pen presses; what was bare shows where an edge has gone in.
    along: masks that go with it, so that a part cut out by its own shape keeps its own rippled line."""
    a, b, mask = im[at], bare[at], mask[at]
    Y, X = np.mgrid[:a.shape[0], :a.shape[1]].astype(np.float32)
    if hard is not None:                                          # the ripple dies away towards what they hold, so the thing is straight and the hand's edge still meets it (pasted back over, it cut the hand's line)
        h = hard[0][at] & (hard[1][at] == a).all(-1)
        if h.any():
            keep = np.clip((cv2.distanceTransform((~h).astype(np.uint8), cv2.DIST_L2, 5) - 2.5 * dot) / (9 * dot), 0, 1)
            dx, dy = dx * keep, dy * keep
    X += dx
    Y += dy
    o = cv2.remap(a, X, Y, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    on = cv2.remap(mask, X, Y, cv2.INTER_LINEAR) > 127
    o[~on] = b[~on]
    el = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * int(round(dot)) + 1,) * 2)
    fat = cv2.erode(o, el)
    pen = np.asarray(pen * (cv2.dilate(on.astype(np.uint8), el) > 0), np.float32)
    im[at] = cv2.blendLinear(o, fat, 1 - pen, pen)
    for m in along:
        q = (cv2.remap(m[at], X, Y, cv2.INTER_LINEAR) > 127).astype(np.uint8)
        m[at] = cv2.erode(np.where(pen > .02, cv2.dilate(q, el), q), np.ones((3, 3), np.uint8)) * 255      # less its outermost dot, which is half what lies under it (a navy thread below the line)


# ------------------------------------------------------------------------------------------------ the set
_NOW = {}
PAGE = [1.]                   # dots of the picture being painted to a finished one: for a sheet that does not say (Sheet.page)


def page(img):
    """A new picture begins: nobody is on it yet."""
    PAGE[0] = img.size[0] / 1080
    if fine():                                                    # the set has no ripple to keep anybody out of
        _NOW.clear()
        return
    _NOW.update(img=img, on=np.zeros(img.size[::-1], bool), rec=np.zeros((*img.size[::-1], 3), np.uint8))


def mine(img, box, m):
    """These dots (m, in the box) are a person's, as they are now: the set's line is not laid over them."""
    if _NOW.get('img') is not img:
        return
    x0, y0, x1, y1 = box
    a = np.asarray(img.crop(box).convert('RGB'))
    _NOW['rec'][y0:y1, x0:x1][m] = a[m]
    _NOW['on'][y0:y1, x0:x1] |= m


def whole(img, fn):
    """Something drawn by a road of its own (a fall with the chair, a film's extra): if there are people in it, all of it has its own line."""
    if _NOW.get('img') is not img:
        return fn(img)
    n, was = RAN[0], np.array(img.convert('RGB'))
    out = fn(img)
    if RAN[0] != n:
        now = np.array(img.convert('RGB'))
        mine(img, (0, 0, *img.size), _changed(now, was) > 0)
    return out


def small(place, found, w, cam):
    """The lettering drawn on this set (setparts.LETTERS: words, letter height, middle, in the picture's dots), kept in the view's own dots: the back of a set is drawn once and laid down again. Returns all of it."""
    k, (z, cx, cy) = w / 1080, cam
    L = _LETTERS.setdefault(place, {})
    for text, tall, (x, y) in found:
        x, y, q = (x / k - 540) / z + cx, (y / k - 960) / z + cy, tall / k / z
        L[text, round(x / 8), round(y / 8)] = (x, y, .36 * q, .47 * q, .15) if text[:1] == '#' else (x, y, .5 * len(text) * q * .85 + q, q)      # '#': a whole card (cards._lay_picture), its own rough line already on it: held nearly still
    return tuple(L.values())


_LETTERS = {}


def _set_field(w, h, cam, z0, words=()):
    """The set's wobble for a camera (zoom, middle): read in the view's own dots, so it stays on the wall while the camera moves."""
    key = (w, h, tuple(round(float(q), 4) for q in cam), round(z0, 4), words)
    if _NOW.get('key') != key:
        z, cx, cy = cam
        k = w / 1080
        yy, xx = np.mgrid[:h, :w].astype(np.float32)
        u, v = ((xx + .5) / k - 540) / z + cx, ((yy + .5) / k - 960) / z + cy
        (dx, dy), pen = field(u * z0, v * z0, SET, z / z0)
        if words:                                                    # small lettering stays readable: the smaller, the straighter
            calm_ = np.ones((h, w), np.float32)
            for x, y, half, tall, *held in words:
                f = held[0] if held else float(np.clip(tall * z / 40, .2, 1))
                if f < 1:
                    X, Y, a, b = ((x - cx) * z + 540) * k, ((y - cy) * z + 960) * k, half * z * k, 1.1 * tall * z * k
                    at = np.s_[max(0, int(Y - b)):max(0, int(Y + b)), max(0, int(X - a)):max(0, int(X + a))]
                    calm_[at] = np.minimum(calm_[at], f)
            calm_ = cv2.GaussianBlur(calm_, (0, 0), 3 * k)
            dx, dy, pen = dx * calm_, dy * calm_, pen * calm_
        _NOW.update(key=key, field=tuple(np.asarray(q, np.float32) for q in (xx + dx * k, yy + dy * k, pen)))
    return _NOW['field']


def line(img, cam, z0, words=()):
    """The set's own rough line on the finished picture. cam: (zoom, cx, cy); z0: the zoom this shot's line was made for; words: small()."""
    if fine():
        return img                                                # settings are straight (Sam, 28 Dec)
    from PIL import Image
    a = np.array(img.convert('RGB'))
    h, w = a.shape[:2]
    k = w / 1080
    on = _NOW['on'] & (_changed(a, _NOW['rec']) == 0) if _NOW.get('img') is img else np.zeros((h, w), bool)
    X, Y, pen = _set_field(w, h, cam, z0, words)
    s = cv2.remap(a, X, Y, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    m = on.astype(np.uint8) * 255
    hit = cv2.remap(m, X, Y, cv2.INTER_LINEAR) > 0
    s[hit | on] = a[hit | on]
    r = int(round(k))
    fat = cv2.erode(s, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1,) * 2))
    p = np.asarray(pen * (cv2.dilate(m, np.ones((2 * r + 1,) * 2, np.uint8)) == 0), np.float32)
    s = cv2.blendLinear(s, fat, 1 - p, p)
    out = Image.fromarray(s)
    if img.mode == 'RGBA':
        out.putalpha(img.getchannel('A'))
    _NOW.pop('img', None)
    return out


# ------------------------------------------------------------------------------------------------ the colours
def colour(a):
    """Duller and a little warmer (a: 0 to 1)."""
    g = a.mean(2, keepdims=True)
    return (g + (a - g) * .88) * np.array([1., .99, .955], np.float32)
