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

KNEES = dict(m=.100, f=.035, child=.045, skirt=-.030)                # metres further out than the hips (a man's knee centres .35 m apart: six photos, .6 to .9 of his shoulders)
COVER = .42                                                          # how much of the thigh, hip to knee, a coat's hem covers on its outer side
SOCK = .050                                                          # how far the trouser end rides up the shin, metres
SOFT = .009                                                          # how soft cloth's corners are, metres
APEX = .108                                                          # a buttoned coat parts from here down, just under its button (height over the hips): a point, and straight edges from it
WAIST = .100                                                         # sat, a coat breaks here: above it, it hangs from the shoulders; below it, it lies on the thighs
CORNER = .30                                                         # its two front corners: this share of a thigh's half width inside the thigh's middle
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
    r1 = np.where(np.arange(len(t)) <= i, .086, np.interp(v, [0, .2, .55, .9, 1], [.088, .081, .070, .062, .061]))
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
    four = G['J']['F'].get('four')
    if four:                                                            # the leg laid across is drawn over the coat (four_front); here only what it grows from
        far, near = four, 'L' if four == 'R' else 'R'
    col, M = s['legs'], {}
    C = crotch(G)
    M = {sd: _leg(S, G, sd, w) for sd in (far, near)}
    mf, mn = M[far][0], M[near][0]
    pen = lambda m, n=2.: cv2.dilate(m, np.ones((2 * int(n * S.lw) + 1,) * 2, np.uint8))      # noqa: E731
    up = FL.body(G, [(.055, APEX + .05), (-.055, APEX + .05)])           # the front of the trousers goes up under the coat as far as its button: no daylight at the top of the coat's V
    up = up[np.argsort(up[:, 0] * (1 if G['hip' + far][0] < G['hip' + near][0] else -1))]
    top = mn | S.poly(np.array([G['hip' + far] + [0, .08 * k], *up, G['hip' + near] + [0, .08 * k], G['hip' + near] + [0, -.02 * k], C, G['hip' + far] + [0, -.02 * k]]))      # the near leg, and the front of the trousers between the two thighs
    gap = abs(G['knL'][0] - G['knR'][0]) / k - .180 * lk * th            # daylight between the knees
    r_ = float(np.clip(gap * .30, 0, .045)) * k * S.px if not four else 0.      # (an ankle on the other knee: only one leg goes down to the floor, there is no gap to go round)
    arch = FL._close(mf | top, r_) & ~(mf | top) if r_ > 1 else S.mask()      # the two inner seams meet in a round arch, never a slit
    low = S.mask()
    y_ = int(S.pt(C)[1] + .010 * k * S.px)
    a_ = np.nonzero(arch[max(0, y_):max(1, y_ + int(.12 * k * S.px))].any(1))[0] if r_ > 1 else ()
    low[max(0, y_ + (int(a_[-1]) if len(a_) else 0)):] = 255              # where there is daylight between the thighs, nothing above it is a line: one cloth
    top = top | arch
    for sd in (near,) if four else (far, near):
        out_ = G['J']['F'].get('floor_sat') == 'out'                     # legs straight out at us: the shoe's sole is what is nearest, it is drawn last
        if not boot:
            FL._shoe(S, G, sd, s['shoe']) if not out_ else None
            if w > .15:                                                 # the sock, from the shoe up inside the trouser end
                A, d = G['an' + sd], B.unit(G['an' + sd] - G['kn' + sd])
                S.shape(S.tube(np.linspace(A + d * .016 * k, A - d * (.030 + SOCK * w) * k, 6), np.linspace(.040, .044, 6) * k * lk, start=False, end=True), sock_col(s))
        if sd == far:
            S.shape(mf, col, hide=pen(top), soft=SOFT * k * S.px)
    S.shape(top, col, hide=(cv2.erode(mf, np.ones((2 * int(S.lw) + 1,) * 2, np.uint8)) & ~low) | (pen(arch) & pen(mf, 1.)), soft=SOFT * k * S.px)      # no line where the far thigh grows out of the same trousers
    if r_ > 1:                                                          # the daylight between the legs has ONE unbroken line round its top (Sam, 2 Jan: it broke where the two legs join)
        near_ = cv2.dilate(arch, np.ones((2 * int(.016 * k * S.px) + 1,) * 2, np.uint8)) if arch.any() else S.mask()
        for e in S.edge(mf | top, SOFT * k * S.px):
            S.stroke(e, 1., clip=near_, closed=True)
    for sd in (near,) if four else (far, near):                         # boots, a kit's own pockets: over the cloth
        m, path, rr = M[sd]
        if boot:
            FL._boot(S, G, sd, s['shoe'], *boot)
        if FL._kit(s, 'leg'):
            FL._kit(s, 'leg')(S, G, sd, path, rr, m if sd == near else m & ~mn)
        if not boot and G['J']['F'].get('floor_sat') == 'out':
            FL._shoe(S, G, sd, s['shoe'])
    if w > .3:
        _creases(S, G, far, near, M, C, w)


def sole(S, G, A, toe, across, col):
    """A shoe's sole turned to us: its edge, the sole, the front of the heel. A: the middle of the heel; toe, across: unit ways in the picture."""
    k = G['k']
    at = lambda q, n=1.: A + (toe * ((q[:, 1:] + .055) * n) + across * (q[:, :1] * n)) * k      # noqa: E731
    S.shape(S.poly(at(FL._curve(FL.SOLE), 1.05) - toe * .005 * k), col)
    m = S.poly(at(FL._curve(FL.SOLE)))
    c = np.array(FL._sole_col(col), float)
    S.shape(m, tuple(int(v) for v in c + (np.array([150, 138, 124]) - c) * (.35 if c.mean() < 110 else 0.)), .8)
    S.line(at(np.array([(x, -.012 - .006 * (1 - (x / .05) ** 2)) for x in np.linspace(-.05, .05, 9)])), .7, clip=m)


def four_front(S, G):
    """Facing us or turned in: the leg whose ankle lies on the other knee, over the coat's hem: the thigh out to his side, a soft knee, the shin across his lap, the trouser end, the sock and the foot past the other knee."""
    s, k = G['s'], G['k']
    lk, th, sn = _sizes(G)
    sd = G['J']['F']['four']
    H, K, A = G['hip' + sd], G['kn' + sd], G['an' + sd]
    boot = FL.BOOTS.get(s.get('kit') or s['wear'])
    d = B.unit(A - K)
    if not boot:
        FL._shoe(S, G, sd, s['shoe'])
        S.shape(S.tube(np.linspace(A + d * .020 * k, A - d * .085 * k, 6), np.linspace(.041, .046, 6) * k * lk, start=False, end=True), sock_col(s))
    end = A - d * (.012 if boot else .052) * k
    t = np.linspace(0, 1, 24)
    shin = S.tube(K + (end - K) * t[:, None], np.interp(t, [0, .25, .6, 1], [.082, .080, .072, .066]) * k * lk * sn, start=True)
    a = np.linspace(0, 2 * np.pi, 40)
    ring = lambda c, r: c + r * k * lk * th * np.stack([np.cos(a), np.sin(a)], 1)      # noqa: E731
    thigh_ = S.poly(cv2.convexHull(np.vstack([ring(H + [0, -.004 * k], .080), ring(K, .084)]).astype(np.float32))[:, 0].astype(float))
    m = FL._close(shin | thigh_, .05 * k * S.px)
    out = 1. if K[0] > H[0] else -1.
    a, b = H + [-out * .115 * k, -.030 * k], H + [out * .050 * k, .088 * k]                     # the thigh comes out of the lap along the crease of the hip, a slant from the crotch up to his side (a step stood up in a jumper's hem)
    cut = S.poly(np.array([a + [0, -.2 * k], a, b, b + (b - a), b + [-out * .8 * k, .25 * k], a + [-out * .8 * k, -.2 * k]])) & ~cv2.dilate(shin, np.ones((2 * int(S.lw) + 1,) * 2, np.uint8))
    one = np.abs(np.array(s['legs'][:3], int) - np.array(s['top'][:3], int)).max() < 12        # a suit: coat and trousers are one cloth, no line between them there
    S.shape(m & ~cut, s['legs'], hide=(cv2.dilate(cut, np.ones((2 * int(2 * S.lw) + 1,) * 2, np.uint8)) & G['torso']) if one and G.get('torso') is not None else None, soft=SOFT * k * S.px)
    n = np.array([-d[1], d[0]])
    n = n if n[1] > 0 else -n                                            # up across the shin
    S.line([K + d * (.070 + .050 * q) * k + n * (.066 - .046 * q) * k * lk for q in np.linspace(0, 1, 7)], .8, clip=m)      # a fold in the crook of the knee
    S.line([K + d * (-.030 + .060 * q) * k - n * (.030 + .018 * q) * k * lk for q in np.linspace(0, 1, 7)], .7, clip=m)
    if boot:
        FL._boot(S, G, sd, s['shoe'], *boot)


def floor_side(S, G, sides):
    """Cross-legged on the floor, side on: the near thigh lies out towards us, its shin folded under it, the toe of the other shoe showing in front."""
    s, k, g = G['s'], G['k'], G['face']
    lk, th, sn = _sizes(G)
    near = sides[-1]
    H, fl = G['hip' + near], G['J']['F'].get('floor', 0.)
    col = (s.get('tights') or B.face_of(s).P['col']['skin']) if s.get('bare') else s['legs']
    P = lambda x, y: np.array([H[0] + g * x * k, fl + y * k])            # noqa: E731
    toe = [(.20, .004), (.20, .004), (.44, .002), (.470, .018), (.455, .046), (.38, .070), (.30, .085), (.20, .085)]
    m = S.poly(FL._curve(np.array([P(*q) for q in toe])))
    S.shape(m, s['shoe'])
    S.shape(S.poly([P(*q) for q in ((.18, .018), (.50, .018), (.50, -.02), (.18, -.02))]), FL._sole_col(s['shoe']), .8, clip=m)
    a = np.linspace(0, 2 * np.pi, 48)
    ring = lambda c, r: np.asarray(c) + r * k * np.stack([np.cos(a), np.sin(a)], 1)      # noqa: E731
    r0, r1, r2 = .094 * lk * th, .078 * lk * th, .058 * lk * sn
    m = S.poly(cv2.convexHull(np.vstack([ring(P(-.02, r0), r0), ring(P(.255, .070 + r1 * .9), r1), ring(P(.235, r2), r2), ring(P(.0, r2), r2)]).astype(np.float32))[:, 0].astype(float))
    S.shape(m, col, soft=SOFT * k * S.px)
    S.line(_walk(FL._curve(np.array([P(.310, .060), P(.24, .062), P(.15, .052), P(.06, .046)]), False), 16), .8, clip=m) if not s.get('bare') else None      # where the thigh lies on the shin
    G['near_leg'] = m


def four_side(S, G, far):
    """Side on, the far ankle lies on the near knee: its trouser end and the sole of its shoe, turned to us, over the near thigh."""
    s, k, g = G['s'], G['k'], G['face']
    lk, th, sn = _sizes(G)
    H, K = G['hip' + G['near']], G['kn' + G['near']]
    if (G['J']['F'].get('on_lap') or {}).get('kind') != 'person':      # what lies on his lap is behind the shoe that is turned to us
        import blocks_laps
        blocks_laps.draw(S, G)
    A = G['an' + far]
    toe = B.unit(np.array([g, .30]))
    up = np.array([-toe[1], toe[0]]) * g
    c = A + up * .004 * k
    if not FL.BOOTS.get(s.get('kit') or s['wear']):
        S.shape(S.disc(c - toe * .012 * k, .072 * k * lk * sn), s['legs'])      # the trouser end, end on
        S.shape(S.disc(c - toe * .010 * k, .050 * k * lk), sock_col(s), .8)
    sole(S, G, c - toe * .030 * k, toe, up, s['shoe'])      # (drawn a little lighter than a standing shoe's edge, or it is one dark shape)


def _creases(S, G, far, near, M, C, w):
    """The few lines a seated trouser has: a short fold in from each side of the knee's bend (never across), one seam down to the crotch."""
    k = G['k']
    lk, th, _ = _sizes(G)
    for sd in (near,) if G['J']['F'].get('four') else (far, near):
        H, K, u, L, n = thigh(G, sd)
        d = B.unit(G['an' + sd] - K)
        c = M[sd][0] if sd == near else M[sd][0] & ~M[near][0]
        if G['J']['F'].get('four'):                                       # only where his trousers are: under the shin laid across, a fold's end stuck out beside the leg
            c = c & cv2.erode(((np.abs(S.im.astype(np.int16) - np.array(G['s']['legs'][:3], np.int16)).max(-1) < 12) * 255).astype(np.uint8), np.ones((3, 3), np.uint8))
        r = .084 * k * lk * th
        x = np.array([-d[1], d[0]])
        x = x if x @ n > 0 else -x                                       # outwards across the shin
        for o, ln, at in ((-1, .050, .066), (1, .034, .086)):             # longer on the inside, where the cloth is pinched
            a = K + x * o * r + d * at * k
            S.line([a - x * o * q * ln * k * w + d * (-.020 * q * (2 - q)) * k for q in np.linspace(0, 1, 8)], .8, clip=c)
    if G['J']['F'].get('four'):
        return
    a, b = FL.body(G, [(.003, APEX - .01)])[0], top_of_gap(S, G, M[far][0] | M[near][0], C)      # the front seam: from the coat's button to the very top of the gap, never loose in the cloth (Sam, 2 Jan)
    G['fly'] = b
    S.line(_walk([a, a * .45 + b * .55 + [0, .004 * k], b], 12), .8)


def top_of_gap(S, G, m, C):
    """The highest point of the daylight between two seated legs (or where their inner seams meet, when they touch)."""
    o, x = S.pt(np.array([0., 0.])), sorted(S.pt(np.array(G['kn' + sd], float))[0] for sd in 'LR')
    y0, y1 = int(S.pt(C + [0, .05 * G['k']])[1]), int(S.pt(C - [0, .16 * G['k']])[1])
    xa, xb = max(0, int(x[0])), max(1, int(x[1]))
    hole = S.im[max(0, y0):max(1, y1), xa:xb]
    lab = m[max(0, y0):max(1, y1), xa:xb] < 128
    if not lab.size or not hole.size:                                    # his lap is out of the picture
        return C
    col = np.array(G['s']['legs'][:3], int)
    lab = lab & (np.abs(hole.astype(int) - col).max(-1) > 12)            # not the trousers' own front, which joins the two legs
    lab = cv2.erode(lab.astype(np.uint8), np.ones((int(5 * S.lw) | 1,) * 2, np.uint8))      # wider than a pen line
    if not lab.any():
        return C
    n, L = cv2.connectedComponents(lab)                                  # the gap is the daylight nearest the crotch: what shows beside the far thigh of somebody turned in is not it (a seam ran out of his coat into the air)
    c = S.pt(C) - [xa, max(0, y0)]
    off = [float(np.hypot(*(np.argwhere(L == i)[:, ::-1] - c).T).min()) for i in range(1, n)]
    if min(off) > .11 * G['k'] * S.px:
        return C
    lab = L == 1 + int(np.argmin(off))
    i = int(np.nonzero(lab.any(1))[0][0])
    j = float(np.nonzero(lab[i])[0].mean())
    return np.array([(xa + j - o[0]) / S.px, (o[1] - max(0, y0) - i + 2.5 * S.lw) / S.px])


# ------------------------------------------------------------------------------------------------ what is worn over them
def _walk(p, n):
    """n points evenly along a line."""
    p = np.asarray(p, float)
    L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))]
    u = np.linspace(0, L[-1], n)
    return np.stack([np.interp(u, L, p[:, j]) for j in (0, 1)], 1)


def _lap(G, sg):
    """Where a coat's hem lies on the thigh at one side of the picture (sg 1: the right): (its front corner, its outer end, the thigh's hip, direction, outwards, half width)."""
    k = G['k']
    lk, th, _ = _sizes(G)
    sd = max('LR', key=lambda q: G['hip' + q][0] * sg)
    H, K, u, L, n = thigh(G, sd)
    r = .090 * k * lk * th
    far = float(np.clip(COVER * L, .050 * k, .100 * k))
    lean = float(u[0]) * sg                                              # a thigh that goes off to the side: the hem still hangs nearly level, so it lies further along on top of it and less far underneath
    return H + u * far * (1 - .30 * lean) - n * r * CORNER * (1 - .5 * abs(lean)), H + u * far * (1.02 + (.75 if lean > 0 else 1.5) * lean) + n * (r + .009 * k), H, u, n, r


def coat_edge(G, sg, side, apex):
    """One half of a buttoned coat's lower edge, from the waist's side (side) out over the thigh, nearly straight across it, round a small corner and straight up to the button (apex). Points of the picture."""
    k = G['k']
    ci, eo, H, u, n, r = _lap(G, sg)
    if (eo - side)[0] * sg < 0:                                          # a belly wider than the thighs: the coat hangs from the belly
        eo = np.array([side[0] - sg * .004 * k, eo[1]])
    out = []
    for q in (.25, .6):                                                  # the thigh's own outline, where it is further out than a straight line: the coat goes round it, no thigh shows above the hem
        b = H + n * (r + .010 * k) + (eo - H - n * (r + .009 * k)) * q
        c = side + (eo - side) * float(np.clip((side - b)[1] / max(1e-6, (side - eo)[1]), 0, 1))
        out.append(b if (b - c)[0] * sg > 0 and b[1] < side[1] - .012 * k else c + [sg * .004 * k, 0])
    w_ = eo - ci
    return FL._curve(np.array([side, side, *out, eo + [0, .010 * k], eo, eo - w_ * .06 + u * .006 * k, ci + w_ * .55 + u * .010 * k, ci + w_ * .20 + u * .007 * k, ci + w_ * .03 - u * .006 * k, ci * .90 + apex * .10, ci * .5 + apex * .5, apex, apex]), False)


def drape(G, p):
    """Points of a coat's drawing (x across, y up; a standing body's metres) in the picture, sat: what is under the waist lies on the thighs with the cloth it is drawn on (pockets, a check, the undone button)."""
    k, w = G['k'], smooth(G['sat'])
    p = np.asarray(p, float)
    if len(p) > 2 and np.ptp(p[:, 0]) < .03 and np.ptp(p[:, 1]) < .03 and abs(p[:, 0].mean()) < .02 and p[:, 1].mean() < APEX:      # the lower button is undone: it sits on the edge its own side has
        p = p + [(-.022 - p[:, 0].mean()) * w, 0]
    if np.abs(p[:, 0]).max() < .012 and np.ptp(p[:, 1]) > .10:           # the line down the coat's front stops where the coat falls open
        p = np.stack([p[:, 0], p[:, 1] * (1 - w) + np.maximum(p[:, 1], APEX) * w], 1)
    q = FL.body(G, p)
    low = p[:, 1] < WAIST
    if not low.any() or w <= 0:
        return q
    wide = FL._w(G, WAIST)[0]
    base = FL.body(G, np.stack([p[:, 0], np.full(len(p), WAIST)], 1))
    t = ((WAIST - p[:, 1]) / (WAIST + .100))[:, None]                     # 0 the waist, 1 the hem
    c = ((np.abs(p[:, 0]) - .004) / (wide - .004))[:, None]               # 0 the front edge, 1 the side
    to = q.copy()
    for sg in (1, -1):
        i = low & ((p[:, 0] > 0) == (sg > 0))
        if i.any():
            ci, eo = _lap(G, sg)[:2]
            to[i] = base[i] + (ci + (eo - ci) * c[i] - base[i]) * t[i]
    return q * (1 - w) + to * w


def coat_creases(S, G, m):
    """What says that the coat has sat down with him: it is pinched at the button and folded at the waist. A few short lines, never a shade."""
    k, w = G['k'], smooth(G['sat'])
    if w < .35:
        return
    wide = FL._w(G, WAIST)[0]
    for p in ([(wide * 1.0, .128), (wide * .84, .121), (wide * .66, .124)], [(-wide * 1.0, .116), (-wide * .80, .110), (-wide * .58, .114)], [(.030, .112), (.052, .100), (.078, .096)], [(-.030, .110), (-.048, .100), (-.066, .097)]):
        q = FL.body(G, p)
        S.line(_walk(FL._curve(q, False), 14), .75 * w, clip=m)


def hem(G, P, n):
    """The body's outline with its lower edge in the lap. P: the standing outline (blocks_flat._torso), its first n points the right side down to the hem."""
    s, k, w = G['s'], G['k'], smooth(G['sat'])
    N = 41
    P = np.asarray(P, float)
    coat = s['wear'] == 'two_piece' and not FL._high(G)
    lower = P[:n, 1] < (WAIST if coat else .055)
    i = int(np.argmax(lower)) if lower.any() else n - 1                  # from here down the cloth is in the lap
    top_r, top_l = FL.body(G, P[:i]), FL.body(G, P[2 * n - i:])
    stand = _walk(np.vstack([P[i:n], P[n:2 * n - i]]), 2 * N - 1)
    stand = FL.body(G, stand)
    a, b = top_r[-1], top_l[0]
    if coat:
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
        if not boot and not bare and not G['J']['F'].get('floor_sat'):      # (on the floor his feet are in front of him)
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
