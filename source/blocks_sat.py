"""MAP  blocks_sat: the LAP of anybody sat down, flat, from every angle (Sam, 2 Jan 2027: "The lap doesn't look great ... It needs to be fully referenced and able to handle laps at different angles").

Nothing to write in a plan: blocks_flat hands over to it whenever somebody sits. Measured from real photos (references/sitting, notes/lap-kit.md):
  a trouser leg is ONE piece of cloth, hip to hem: the thigh comes at us, turns over the knee in a soft corner and the shin hangs from it. No line crosses it; a short fold at the side of the knee says it bends.
  the knees are nearly as far apart as the shoulders (trousers), or together (a skirt); the seat shows between them; the trouser end rides up and a hand's breadth of sock shows.
  a coat lies on the thighs: its hem crosses them a third of the way to the knee, pulled out by them, and it falls open below the button. A jumper's hem goes round the belly and ends in the lap.

  legs(S, G, sides) ....... facing us, or any share of turned in: both trouser legs and what joins them (blocks_flat._legs)
  hem(G, P, n) ............ facing us: the lower edge of whatever is worn over them (blocks_flat._torso)
  behind(S, G), back_hem(G, P, n) ... from behind: his seat spread on what he sits on, the thighs beside it
  knees(s), tuck(who) ..... how far apart somebody's knees are and which foot is further back, if the film says nothing (blocks_poses.sit)
All of it grows with G['sat'] (0 stood, 1 sat), so sitting down and getting up have no jump.
"""
import math

import cv2
import numpy as np

import blocks_body as B
import blocks_flat as FL
from blocks_body import SG

KNEES = dict(m=.085, f=.035, child=.045, skirt=-.030)                # metres further out than the hips (a man's knee centres .35 m apart: six photos, .6 to .9 of his shoulders)
COVER = .36                                                          # how much of the thigh, hip to knee, a coat's hem covers on its outer side
SOCK = .050                                                          # how far the trouser end rides up the shin, metres
SOFT = .009                                                          # how soft cloth's corners are, metres
APEX = .078                                                          # a buttoned coat parts from here down (height over the hips)
smooth = lambda x: (lambda q: q * q * (3 - 2 * q))(float(np.clip(x, 0, 1)))      # noqa: E731


def knees(s):
    """How much further out than his hips somebody's knees are (metres of a size-1 body)."""
    if s.get('skirt'):
        return KNEES['skirt']
    if s['size'] < .88 or str(s.get('build', '')).startswith('child'):
        return KNEES['child']
    return KNEES['m' if s['sex'] == 'm' else 'f'] + .030 * max(0., s.get('thighs', 1.) * (.35 + .65 * s['limb']) - 1.) + .5 * max(0., s.get('belly', 0.) - .03)


def tuck(who):
    """Nobody sits as a mirror image: the foot on his easier side is a little further back."""
    w = who if isinstance(who, str) else str(who.get('who', ''))
    return (.045, 0.) if 'LR'[sum(map(ord, w)) % 2] == 'L' else (0., .045)


def _sizes(G):
    s = G['s']
    return (.35 + .65 * s['limb']), s.get('thighs', 1.), s.get('shins', 1.)


def thigh(G, sd):
    """(hip, knee, unit from hip to knee, length, outwards across it) of one thigh in the picture. Nearly end on, it still has a direction: out and down."""
    H, K, k = G['hip' + sd], G['kn' + sd], G['k']
    mid = (G['hipL'] + G['hipR']) / 2
    o = 1. if (H - mid)[0] >= 0 else -1.
    d = K - H
    L = float(np.linalg.norm(d))
    w = float(np.clip(L / (.09 * k), 0, 1))
    u = B.unit(B.unit(d) * w + np.array([.35 * o, -1.]) * (1 - w)) if L > 1e-6 else B.unit([.35 * o, -1.])
    n = np.array([-u[1], u[0]])
    return H, K, u, L, n if n[0] * o > 0 else -n


def _knee(K, d, rx, ry, turn=0.):
    """The end of a thigh that comes at us: a soft-cornered square, level or a little turned. d: the way the shin hangs."""
    t = np.linspace(0, 2 * np.pi, 60, endpoint=False)
    p = 2 / 2.9
    x, y = np.sign(np.cos(t)) * np.abs(np.cos(t)) ** p * rx, np.sign(np.sin(t)) * np.abs(np.sin(t)) ** p * ry
    a = -d
    b = np.array([a[1], -a[0]])
    c, s = math.cos(turn), math.sin(turn)
    return K + np.outer(x * c - y * s, b) + np.outer(x * s + y * c, a)


def sock_col(s):
    if s.get('sock'):
        return s['sock']
    shoe, leg = np.array(s['shoe'][:3], float), np.array(s['legs'][:3], float)
    if shoe.mean() > 150:
        return (228, 226, 220)
    c = np.array([46, 44, 50], float)
    return tuple(int(v) for v in (c if np.abs(c - leg).mean() > 20 else c + 26))


def _leg(S, G, sd, w):
    """(mask of one trouser leg, its middle line, its half widths). w: 0 stood, 1 sat."""
    s, k = G['s'], G['k']
    lk, th, sn = _sizes(G)
    H, K, A = G['hip' + sd], G['kn' + sd], G['an' + sd]
    d2 = B.unit(A - K)
    boot = FL.BOOTS.get(s.get('kit') or s['wear'])
    ride = 0. if boot else SOCK * w * float(np.clip(1.25 - .25 * w, 0, 1))
    end = A - d2 * (.012 + ride) * k
    path = FL._bent(G, H, K, end, G.get('knee', .06))
    t = B.along(path)
    r0 = np.interp(t, [0, .12, .3, .46, .53, .62, .8, .93, 1], [.084, .085, .079, .069, .066, .065, .061, .060, .062])
    i = int(np.argmin(np.linalg.norm(path - K, axis=1)))
    v = np.clip((t - t[i]) / max(1e-6, 1 - t[i]), 0, 1)                 # down the shin
    r1 = np.where(np.arange(len(t)) <= i, .086, np.interp(v, [0, .2, .55, .9, 1], [.088, .084, .076, .069, .069]))
    rr = (r0 * (1 - w) + r1 * w) * k * lk * np.interp(t, [0, .30, .62, 1], [th, th, sn, sn])
    m = S.tube(path, rr)
    # the trouser end: stood it hangs over the shoe, sat it is pulled up and ends above it
    n = np.array([-d2[1], d2[0]])
    n = n if n[0] > 0 else -n
    x = np.linspace(-1, 1, 25)
    lo = (FL.HEM[0] - .012) * (1 - w) + .004 * w + (FL.HEM[1] * (1 - w) + .010 * w) * (1 - x * x)
    if not boot:
        q = end + n * (x * rr[-1])[:, None] + d2 * (lo * k)[:, None]
        S.poly(np.vstack([end - n * rr[-1] - d2 * .01 * k, q, end + n * rr[-1] - d2 * .01 * k]), m)
    # the thigh coming at us, and the knee it turns over
    if w > 0:
        _, _, u, L, out = thigh(G, sd)
        rh, rk = .086 * k * lk * th, .090 * k * lk * th
        a = np.linspace(0, 2 * np.pi, 40)
        hip = H + [0, .010 * k] + rh * np.stack([np.cos(a), np.sin(a)], 1)
        lean = .30 * math.atan2(u[0], max(.15, -u[1]))                  # the knee's square end leans a little the way the thigh goes
        kn = _knee(K + [0, .008 * k], d2, rk * (.80 + .20 * w), .070 * k * lk * th * w + 1e-4, lean * w)
        far = cv2.convexHull(np.vstack([hip, kn]).astype(np.float32))[:, 0].astype(float)
        m = m | S.poly(far)
        m = FL._close(m, .05 * k * S.px * w) if w > .05 else m
    return m, path, rr


def crotch(G):
    """Where the two inner seams meet, in the picture: between the hips, as low as the seat he sits on lets it show."""
    k = G['k']
    lk, th, _ = _sizes(G)
    mid = (G['hipL'] + G['hipR']) / 2
    way = (G['knL'] + G['knR']) / 2 - mid
    return mid + [float(np.clip(way[0], -.5 * k, .5 * k)) * .16, -(.050 + .030 * (lk * th - 1)) * k + .10 * min(0., way[1])]


def nearer(G):
    """(the further leg, the nearer one): by the feet where they cross, else by the knees; facing us squarely, always the same way round."""
    J = G['J']
    dz = J['anL'][2] - J['anR'][2]
    if (G['anL'][0] - G['anR'][0]) * (G['hipL'][0] - G['hipR'][0]) < 0:      # the ankles are crossed
        return 'RL' if dz > 0 else 'LR'
    if G.get('turned'):
        return 'RL' if J['hipL'][2] > J['hipR'][2] else 'LR'
    return 'RL'


def legs(S, G, sides):
    """Both trouser legs of somebody sat facing us (or getting up), back to front, and the cloth that joins them."""
    s, k, w = G['s'], G['k'], smooth(G['sat'])
    lk, th, _ = _sizes(G)
    boot = FL.BOOTS.get(s.get('kit') or s['wear'])
    far, near = nearer(G)
    col, M = s['legs'], {}
    C = crotch(G)
    M = {sd: _leg(S, G, sd, w) for sd in (far, near)}
    mf, mn = M[far][0], M[near][0]
    pen = lambda m, n=2.: cv2.dilate(m, np.ones((2 * int(n * S.lw) + 1,) * 2, np.uint8))      # noqa: E731
    top = mn | S.poly(np.array([G['hip' + far] + [0, .10 * k], G['hip' + near] + [0, .10 * k], G['hip' + near] + [0, -.02 * k], C, G['hip' + far] + [0, -.02 * k]]))      # the near leg, and the front of the trousers between the two thighs
    gap = abs(G['knL'][0] - G['knR'][0]) / k - .180 * lk * th            # daylight between the knees
    r_ = float(np.clip(gap * .30, 0, .045)) * k * S.px
    arch = FL._close(mf | top, r_) & ~(mf | top) if r_ > 1 else S.mask()      # the two inner seams meet in a round arch, never a slit
    low = S.mask()
    low[max(0, int(S.pt(C)[1] + .010 * k * S.px)):] = 255
    top = top | arch
    for sd in (far, near):
        if not boot:
            FL._shoe(S, G, sd, s['shoe'])
            if w > .15:                                                 # the sock, from the shoe up inside the trouser end
                A, d = G['an' + sd], B.unit(G['an' + sd] - G['kn' + sd])
                S.shape(S.tube(np.linspace(A + d * .016 * k, A - d * (.030 + SOCK * w) * k, 6), np.linspace(.040, .044, 6) * k * lk, start=False, end=True), sock_col(s))
        if sd == far:
            S.shape(mf, col, hide=pen(top), soft=SOFT * k * S.px)
    S.shape(top, col, hide=(cv2.erode(mf, np.ones((2 * int(S.lw) + 1,) * 2, np.uint8)) & ~low) | (pen(arch) & pen(mf, 1.)), soft=SOFT * k * S.px)      # no line where the far thigh grows out of the same trousers
    for sd in (far, near):                                              # boots, a kit's own pockets: over the cloth
        m, path, rr = M[sd]
        if boot:
            FL._boot(S, G, sd, s['shoe'], *boot)
        if FL._kit(s, 'leg'):
            FL._kit(s, 'leg')(S, G, sd, path, rr, m)
    if w > .3:
        _creases(S, G, far, near, M, C, w)


def _creases(S, G, far, near, M, C, w):
    """The few lines a seated trouser has: a short fold in from each side of the knee's bend (never across), one seam down to the crotch."""
    k = G['k']
    lk, th, _ = _sizes(G)
    for sd in (far, near):
        H, K, u, L, n = thigh(G, sd)
        d = B.unit(G['an' + sd] - K)
        c = M[sd][0] if sd == near else M[sd][0] & ~M[near][0]
        r = .084 * k * lk * th
        x = np.array([-d[1], d[0]])
        x = x if x @ n > 0 else -x                                       # outwards across the shin
        for o, ln, at in ((-1, .050, .066), (1, .034, .086)):             # longer on the inside, where the cloth is pinched
            a = K + x * o * r + d * at * k
            S.line([a - x * o * q * ln * k * w + d * (-.020 * q * (2 - q)) * k for q in np.linspace(0, 1, 8)], .8, clip=c)
    mid = (G['hipL'] + G['hipR']) / 2
    S.line([mid + (C - mid) * q + [0, .012 * k] for q in np.linspace(-.9, 1, 8)], .8, clip=M[far][0] | M[near][0] | S.poly(np.array([G['hip' + far], G['hip' + near], C])))


# ------------------------------------------------------------------------------------------------ what is worn over them
def _walk(p, n):
    """n points evenly along a line."""
    p = np.asarray(p, float)
    L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))]
    u = np.linspace(0, L[-1], n)
    return np.stack([np.interp(u, L, p[:, j]) for j in (0, 1)], 1)


def coat_edge(G, sg, side, apex):
    """One half of a buttoned coat's lower edge, from the side of the body (side) over the thigh to where the fronts part (apex), points of the picture. sg: 1 the right of the picture."""
    k = G['k']
    lk, th, _ = _sizes(G)
    sd = max('LR', key=lambda q: G['hip' + q][0] * sg)
    H, K, u, L, n = thigh(G, sd)
    r = .090 * k * lk * th
    L = max(L, .06 * k)
    far = min(COVER * L, .085 * k)
    eo = H + u * far * 1.04 + n * (r + .006 * k)                         # out at the side it goes round the thigh
    if (eo - side)[0] * sg < 0:                                          # a belly wider than the thighs: the coat hangs from the belly
        eo = np.array([side[0] - sg * .004 * k, eo[1]])
    em, ec = H + u * (far + .012 * k) + n * r * .30, H + u * (far + .012 * k) - n * r * .34      # nearly straight across the thigh's top
    ei = H + u * (far - .022 * k) - n * r * .60                          # the rounded corner of the front
    ef = ei * .5 + apex * .5
    return FL._curve(np.array([side, side, (side + eo) / 2 + n * .004 * k, eo + [0, .012 * k], eo - n * .010 * k - [0, .002 * k], em, ec, ei, ef, apex, apex]), False)


def hem(G, P, n):
    """The body's outline with its lower edge in the lap. P: the standing outline (blocks_flat._torso), its first n points the right side down to the hem."""
    s, k, w = G['s'], G['k'], smooth(G['sat'])
    N = 41
    P = np.asarray(P, float)
    lower = P[:n, 1] < .055
    i = int(np.argmax(lower)) if lower.any() else n - 1                  # from here down the cloth is in the lap
    top_r, top_l = FL.body(G, P[:i]), FL.body(G, P[2 * n - i:])
    stand = _walk(np.vstack([P[i:n], P[n:2 * n - i]]), 2 * N - 1)
    stand = FL.body(G, stand)
    a, b = top_r[-1], top_l[0]
    if s['wear'] == 'two_piece' and not FL._high(G):
        ap = FL.body(G, [(.003, APEX)])[0]
        R, L_ = _walk(coat_edge(G, 1, a, ap), N), _walk(coat_edge(G, -1, b, ap), N)
        sat = np.vstack([R, L_[::-1][1:]])
    else:                                                               # a jumper, shirt or short jacket: round the belly, and its edge lies on the lap
        x = np.linspace(1, -1, 2 * N - 1)
        long_ = B.WEAR[s['wear']]['hem'] < -.07
        y0 = (.012 if long_ else .022) * k
        c0 = FL.body(G, [(0, 0.)])[0]
        mid, half = (a + b) / 2, (a - b) / 2
        hx = half * 1.02
        dip = (.040 + .7 * s.get('belly', 0.) + .25 * max(0., s.get('deep', 1.) - 1)) * k * G['tip'] / FL.LAP
        edge = np.abs(x)
        y = c0[1] + y0 - dip * (1 - edge ** 3.2) ** .7
        way = .18 * ((G['knL'] + G['knR']) / 2 - (G['hipL'] + G['hipR']) / 2)[0] * (1 - edge ** 2) if G.get('turned') else 0.
        sat = np.stack([mid[0] + hx[0] * x + way, y], 1)
    return np.vstack([top_r, stand * (1 - w) + sat * w, top_l])


def panels(S, G, hem_y=None):
    """A long open coat or robe, sat facing us: its skirts fall beside the thighs to the floor, BEHIND the legs (Lincoln's, and a naturalist's on a stool). Drawn before the legs."""
    s, k, w = G['s'], G['k'], smooth(G['sat'])
    lk, th, _ = _sizes(G)
    L = (s['thigh'] + s['shin']) * s.get('robe_long', .86)
    for sg in (1, -1):
        sd = max('LR', key=lambda q: G['hip' + q][0] * sg)
        H, K, u, _, n = thigh(G, sd)
        r = .090 * k * lk * th
        y = max(K[1] - max(.10, L - .80 * s['thigh']) * k, G['an' + sd][1] + .02 * k)
        x = max(K[0] * sg + r + .034 * k, H[0] * sg + r + .060 * k) * sg
        y = (H[1] - (L - .02) * k) * (1 - w) + y * w                     # getting up, they are as long as they hang when he stands
        sw = G.get('sway', 0.)
        p = [(H[0], H[1] + .10 * k), (H[0] + sg * r, H[1] + .08 * k), (H[0] + (x - H[0]) * .72, H[1] - .01 * k), (x, K[1] + .01 * k), (x + sg * .006 * k + sw, y), (x + sg * .006 * k + sw, y), (x - sg * .075 * k + sw, y - .012 * k), (x - sg * .15 * k + sw, y), (x - sg * .15 * k + sw, y), (K[0] - sg * .02 * k, K[1])]
        S.shape(S.poly(FL._curve(np.array(p))), s['robe'] if s['wear'] == 'robe' else s['top'])


def front_of(G, sg, inn, outr):
    """One front of a long open coat, sat: (inner edge, outer edge) laid on the lap and ending there; what falls lower is panels()."""
    k, w = G['k'], smooth(G['sat'])
    lk, th, _ = _sizes(G)
    sd = max('LR', key=lambda q: G['hip' + q][0] * sg)
    H, K, u, L, n = thigh(G, sd)
    r = .090 * k * lk * th
    far = min(.46 * max(L, .06 * k), .10 * k)
    y0 = FL.body(G, [(0, .05)])[0][1]
    out = []
    for p, to in ((inn, H + u * far - n * r * .30), (outr, H + u * far * .85 + n * (r + .012 * k))):
        p = np.array(p, float)
        j = np.nonzero(p[:, 1] < y0)[0]
        if len(j) > 1:
            a = p[j[0] - 1] if j[0] else p[j[0]]
            v = np.linspace(0, 1, len(j))[:, None]
            p[j] = p[j] * (1 - w) + (a + (to - a) * v) * w
        out.append(p)
    return out


# ------------------------------------------------------------------------------------------------ from behind
def behind(S, G, sides):
    """Sat with his back to us: the shins and shoes beyond the seat, what shows of the thighs beside him, then (G['on_seat'](S, G): the seat itself, if whoever draws the place hands it over) his own seat spread on it."""
    s, k, w = G['s'], G['k'], smooth(G['satb'])
    lk, th, sn = _sizes(G)
    boot = FL.BOOTS.get(s.get('kit') or s['wear'])
    bare = s.get('bare')
    col = (s.get('tights') or B.face_of(s).P['col']['skin']) if bare else s['legs']
    for sd in sides:
        H, K, A = G['hip' + sd], G['kn' + sd], G['an' + sd]
        if not boot and not bare:
            FL._shoe(S, G, sd, s['shoe'])
        d = B.unit(A - K)
        K = K + np.array([(H - K)[0] * .20, -.030 * k]) * w                   # further off, so a little smaller and nearer the middle
        end = A - d * (.012 + SOCK * .8 * w * (not boot and not bare)) * k
        path = FL._bent(G, H, K, end, .05)
        t = B.along(path)
        rr = np.interp(t, [0, .12, .3, .46, .53, .62, .8, .93, 1], [.084, .085, .079, .069, .066, .065, .061, .060, .062]) * k * lk * np.interp(t, [0, .30, .62, 1], [th, th, sn, sn])
        if bare:
            rr = rr * np.interp(t, [0, .5, .7, .95, 1], [1, .85, .85, .55, .55])
        m = S.tube(path, rr, end=bool(bare))
        a = np.linspace(0, 2 * np.pi, 40)
        ring = lambda c, r: c + r * k * lk * th * np.stack([np.cos(a), np.sin(a)], 1)      # noqa: E731
        m = m | S.poly(cv2.convexHull(np.vstack([ring(H, .084), ring(K, .068)]).astype(np.float32))[:, 0].astype(float))
        if bare:
            import blocks_skirts
            blocks_skirts.foot(S, G, sd, m, B.face_of(s).P['col']['skin'])
            if s.get('skirt') and w > .05:                               # the cloth along her thighs, what shows of it beside her
                j = len(path) * 9 // 20
                S.shape(S.tube(path[:j], rr[:j] * 1.10 * w, end=True), s['skirt'].get('col', s['top']))
            continue
        if not boot and w > .15:
            S.shape(S.tube(np.linspace(A + d * .016 * k, A - d * (.030 + SOCK * w) * k, 6), np.linspace(.040, .044, 6) * k * lk, start=False, end=True), sock_col(s))
        S.shape(m, col)
        if boot:
            FL._boot(S, G, sd, s['shoe'], *boot)
    if G.get('on_seat'):
        G['on_seat'](S, G)
    if not bare or s.get('skirt'):
        c = s['skirt'].get('col', s['top']) if s.get('skirt') else s['legs']
        m = S.poly(seat_edge(G, .10, 0.))
        S.shape(m, c)
        if not s.get('skirt'):
            mid = (G['hipL'] + G['hipR']) / 2
            S.line([mid + [0, y * k] for y in np.linspace(.04, -FL._under(s) * .96 / 1., 6)], .8, clip=m)      # the seat's middle seam


def seat_edge(G, top, more):
    """A seat spread on what he sits on, as an outline: soft corners, flat underneath. top: how high it starts; more: how much wider (a coat over it), metres."""
    s, k, w = G['s'], G['k'], smooth(G['satb'])
    lk, th, _ = _sizes(G)
    mid = (G['hipL'] + G['hipR']) / 2
    un = (FL._under(s) - .006) * k
    hx = abs(G['hipL'][0] - G['hipR'][0]) / 2 + (.088 + .018 * w) * k * lk * th + more * k
    wt = FL._w(G, top)[0] * k
    p = [(wt, top * k), (wt, top * k), (hx * .97, .01 * k), (hx, -un * .55), (hx * .93, -un * .97), (hx * .80, -un), (hx * .80, -un)]
    R = FL._curve(np.array(p), False)
    return mid + np.vstack([R, (R * [-1, 1])[::-1]])


def back_hem(G, P, n):
    """The body's outline from behind: a coat's tails spread over his seat and end on the chair; a jumper ends above it."""
    s, k, w = G['s'], G['k'], smooth(G['satb'])
    P = np.asarray(P, float)
    low = P[:n, 1] < .055
    i = int(np.argmax(low)) if low.any() else n - 1
    a, b = FL.body(G, P[:i]), FL.body(G, P[2 * n - i:])
    N = 61
    stand = FL.body(G, _walk(np.vstack([P[i:n], P[n:2 * n - i]]), N))
    if s['wear'] in ('two_piece', 'robe') or B.WEAR[s['wear']].get('skirt'):
        E = seat_edge(G, .055, .014)
        sat = _walk(np.vstack([[a[-1]], E[2:-2], [b[0]]]), N)
    else:
        x = np.linspace(1, -1, N)
        mid, half = (a[-1] + b[0]) / 2, (a[-1] - b[0]) / 2
        sat = np.stack([mid[0] + half[0] * 1.04 * x, FL.body(G, [(0, 0.)])[0][1] - (.018 + .016 * (1 - np.abs(x) ** 3)) * k], 1)
    return np.vstack([a, stand * (1 - w) + sat * w, b])
