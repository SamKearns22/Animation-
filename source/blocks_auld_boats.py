"""MAP  blocks_auld_boats: the people of Auld Lang Syne's part "boats" (31 Dec 2026): The Patriot's gang from The Patriots 5, drawn new for the flat people. Danny Tommo is a traced head (references/faces/tommo) in the
kit's own `flat: coat, hood`; the twelve from the dinghy are The Patriots 2's.

  gang_head(...) ..... a masked head: The Patriot's own traced one with another skull, another balaclava (its colour and its opening), other brows, eyes and skin. Each man's is one call in references/faces/gangNAME/trace.py
  dress(s, line) ..... in a people file:  flat: gang coat | hoodie, lifejacket R G B, helmet R G B, badge     (blocks_uniforms.dress_as passes the line here)
                       coat, hoodie: the kit's zipped coat or hoodie, hood down; lifejacket: the foam one over it, its colour (orange left out); helmet: a hard open skate helmet over the balaclava, its strap under the
                       chin; badge: the round PP badge on his left sleeve, as The Patriot's
Under the wool a mouth shows as the kit's masked mouth (the wool goes dark and moves where he sings), as The Patriot's does. No religious dress: Sam's Patriots 5 joke belongs to that film.
"""
import os
import re

import numpy as np

import blocks_body as B
import blocks_face as BF
import blocks_flat as FL
import blocks_folk as FO

dk = B.dk
ORANGE, SHELL = (238, 104, 38), (74, 78, 86)
_mir = lambda p: [(-x, y) for x, y in p]                                                   # noqa: E731
_oval = lambda a, top, low, n=3.2: [(a * np.sign(np.cos(t)) * abs(np.cos(t)) ** (2 / n), (top + low) / 2 + (low - top) / 2 * np.sign(np.sin(t)) * abs(np.sin(t)) ** (2 / n)) for t in np.linspace(0, 2 * np.pi, 24, endpoint=False)]      # noqa: E731
# the openings: The Patriot's letterbox, a thin slit, a deep one that shows the nose, a round-ended one, one that sags at the corners
SLOTS = dict(box=None, slit=_oval(86, -52, 13, 4.5), deep=_oval(80, -58, 46, 3.4), round=_oval(82, -60, 24, 2.3),
             sag=[(-84, -44), (-60, -55), (0, -58), (60, -55), (84, -44), (90, -14), (86, 20), (72, 28), (36, 22), (0, 19), (-36, 22), (-72, 28), (-86, 20), (-90, -14)])


def gang_head(shape='plain', nose='plain', slot='box', wool=(36, 36, 41), skin=(236, 198, 178), brow=(104, 74, 54), brows=1., slope=0., eye=1., lid=.95, tall=1., wide=1.):
    """The Patriot's head made into another man's. brows: how heavy; slope: his brows' outer ends down (+) or up (-); eye: how wide his eyes are open; tall, wide: the skull."""
    P = BF.load('patriot', masked=False)
    P['points'] = np.load(os.path.join(BF.REFS, 'patriot', 'points.npy')) * [wide, 1, 1]
    P['head'] = [(y * (tall if y < 0 else 1), w * wide) for y, w in P['head']]
    for k in ('profile', 'back'):
        P[k] = [(y * (tall if y < 0 else 1), z) for y, z in P[k]]
    P['push'] = list(P.get('push', [])) + FO.SHAPES[shape] + FO.NOSES[nose]
    shade = tuple(int(v) for v in np.array(skin) * (.91, .87, .86))
    P['col'] = dict(P['col'], skin=skin, shade=shade, line=dk(shade, .6), brow=brow)
    for e in P['eyes'].values():
        for k in ('up', 'lo'):
            e[k] = [(x, y * eye) for x, y in e[k]]
    for b in P['brows'].values():
        b['p'] = [(x, -36 + (y + 36) * brows + slope * (abs(x) - 50) / 40) for x, y in b['p']]
    P['rest'] = dict(P.get('rest') or {}, lids=lid)
    k = dict(P['knit'], c=wool, rib=tuple(min(255, int(v * 1.35 + 14)) for v in wool), rim=dk(wool, .58))
    if SLOTS[slot]:
        k['slot'] = SLOTS[slot]
    P['knit'] = k
    return P


# ------------------------------------------------------------------------------------------------ the helmet
def _helmet(S, G):
    """A skate helmet: a plain round shell down to the brows, longer at the back, two short vents, a strap under the chin."""
    import blocks_poses as PO
    from blocks_dd_b import _curve
    at, F, c = PO.spots(G)['at'], B.face_of(G['s']), G['s']['shell']
    y0, y1 = F.y0, F.y1
    H = y1 - y0
    a = float(F.hw(np.arange(y0 + 30, 0., 5.)).max()) + 20                                          # as wide as his own head and its wool
    h = lambda P, closed=True: S.poly([at(x, y) for x, y in _curve(P, closed)]) if closed else [at(x, y) for x, y in _curve(P, closed)]      # noqa: E731
    rim, ear, top = y1 - .70 * H, y1 - .46 * H, y0 - 28
    vent = dk(c, .55)
    if G['side']:
        S.line([at(-24, ear), at(-10, y1 - 70), at(40, y1 + 4)], 2.2, INK_)
        S.shape(h([(134, rim + 4), (134, rim + 4), (130, y1 - .84 * H), (84, y0 - 10), (-10, top), (-108, y0 - 4), (-160, y1 - .70 * H), (-162, y1 - .46 * H), (-150, y1 - .36 * H), (-150, y1 - .36 * H), (-96, y1 - .37 * H), (-58, ear), (-20, ear - 6), (16, rim + 10), (74, rim + 6)]), c, 1)
        S.line(h([(-160, y1 - .60 * H), (-60, rim - 6), (133, rim - 14)], False), .7)
        for x in (-66, 0, 66):
            S.shape(h([(x - 20, y0 + 26), (x + 18, y0 + 20), (x + 20, y0 + 30), (x - 18, y0 + 37)]), vent, .6)
    elif G['view'] == 'front':
        for sg in (1, -1):
            S.line([at(sg * (a - 8), ear), at(sg * (a - 22), y1 - 40), at(sg * 40, y1 + 6)], 2.2, INK_)
        S.shape(h([(-a + 14, ear + 8), (-a - 4, ear), (-a - 7, y1 - .66 * H), (-a + 6, y1 - .88 * H), (-a * .60, y0 - 12), (0, top), (a * .60, y0 - 12), (a - 6, y1 - .88 * H), (a + 7, y1 - .66 * H), (a + 4, ear), (a - 14, ear + 8), (a - 24, rim + 14), (a * .5, rim - 2), (0, rim - 6), (-a * .5, rim - 2), (-a + 24, rim + 14)]), c, 1)
        S.line(h([(-a - 4, rim + 2), (-a * .5, rim - 15), (0, rim - 20), (a * .5, rim - 15), (a + 4, rim + 2)], False), .7)
        for x in (-52, 0, 52):
            S.shape(h([(x - 8, y0 + 4), (x + 8, y0 + 4), (x + 8 + x * .10, y0 + 34), (x - 8 + x * .10, y0 + 34)]), vent, .6)
    else:
        S.shape(h([(-a + 10, y1 - .37 * H), (-a - 6, y1 - .52 * H), (-a - 6, y1 - .72 * H), (-a + 6, y1 - .88 * H), (-a * .60, y0 - 12), (0, top), (a * .60, y0 - 12), (a - 6, y1 - .88 * H), (a + 6, y1 - .72 * H), (a + 6, y1 - .52 * H), (a - 10, y1 - .37 * H), (0, y1 - .33 * H)]), c, 1)
        S.line(h([(-a - 5, y1 - .60 * H), (0, y1 - .64 * H), (a + 5, y1 - .60 * H)], False), .7)
        for x in (-52, 0, 52):
            S.shape(h([(x - 8, y0 + 18), (x + 8, y0 + 18), (x + 8 + x * .10, y0 + 52), (x - 8 + x * .10, y0 + 52)]), vent, .6)


INK_ = (30, 30, 36)


def _cap(S, G):
    """A plain knitted prayer cap: a low round crown sat on the hair above the brow, a band round its foot, a few stitched ribs."""
    import blocks_poses as PO
    from blocks_dd_b import _curve
    at, F, c = PO.spots(G)['at'], B.face_of(G['s']), G['s']['shell']
    y0, H = F.y0, F.y1 - F.y0
    foot, top = y0 + .19 * H, y0 - 26
    a = float(F.hw(np.arange(y0 + 30, 0., 5.)).max()) + 9
    h = lambda q, closed=True: S.poly([at(x, y) for x, y in _curve(q, closed)]) if closed else [at(x, y) for x, y in _curve(q, closed)]      # noqa: E731
    L, R = (-150, 84) if G['side'] else (-a, a)
    m, w = (L + R) / 2, (R - L) / 2
    S.shape(h([(L, foot), (L, foot), (L + .02 * w, foot - 34), (L + .16 * w, y0 + 4), (m - .5 * w, top + 5), (m, top), (m + .5 * w, top + 5), (R - .16 * w, y0 + 4), (R - .02 * w, foot - 34), (R, foot), (R, foot), (m + .5 * w, foot + 5), (m, foot + 7), (m - .5 * w, foot + 5)]), c, 1)
    S.line(h([(L + 2, foot - 24), (m - .5 * w, foot - 18), (m, foot - 16), (m + .5 * w, foot - 18), (R - 2, foot - 24)], False), .8)
    for q in (-.6, -.2, .2, .6):
        S.line(h([(m + q * w, foot - 20), (m + q * w * .92, (foot + top) / 2 - 8), (m + q * w * .62, top + 14 + 14 * abs(q))], False), .6)


def _kit(name, helmet, badge, cap=False):
    """The kit's own garment with the helmet laid over everything and the badge sewn on his left sleeve."""
    key = f'{name}+gang{int(helmet)}{int(badge)}{int(cap)}'
    if key not in FL.KIT:
        k = dict(FL.KIT[name])
        arm, over = k.get('arm'), k.get('over')

        def arms(S, G, sd, path, rr, m):
            if arm:
                arm(S, G, sd, path, rr, m)
            if badge and sd == 'L':
                FL._badge(S, G, sd, None, path, rr, m)

        def overs(S, G):
            if over:
                over(S, G)
            if helmet and not G.get('sat', 0) > 1:
                _helmet(S, G)
            if cap and not G.get('sat', 0) > 1:
                _cap(S, G)
        FL.KIT[key] = dict(k, arm=arms, over=overs)
    return key


def dress(s, line):
    """`flat: gang ...` on a person (CAST entry): see the MAP."""
    import blocks_uniforms as UN
    head, *more = [q.strip() for q in line.split(',')]
    what, opt = head.split()[1:] or ['coat'], {}
    for q in more:
        w, *v = q.split()
        if w not in ('lifejacket', 'helmet', 'badge', 'cap') or v and (len(v) != 3 or not all(re.fullmatch(r'\d+', x) for x in v)):
            raise ValueError(f'flat {line!r}: gang coat or gang hoodie, then lifejacket R G B, helmet R G B, badge')
        opt[w] = tuple(int(x) for x in v) or True
    if what not in (['coat'], ['hoodie']):
        raise ValueError(f'flat {line!r}: gang coat or gang hoodie')
    under = 'hoodie' if what == ['hoodie'] else 'hood'
    j = opt.get('lifejacket')
    if j:
        s = UN.dress_as(s, 'lifejacket %d %d %d, %s' % ((ORANGE if j is True else j) + (under,)))
    else:
        s = UN.dress_as(s, 'hoodie' if under == 'hoodie' else 'coat, hood')
    h, cap = opt.get('helmet'), opt.get('cap')
    if cap:                                                         # one of the travellers: bare-faced, a prayer cap
        return dict(s, shell=(240, 236, 224) if cap is True else cap, kit=_kit(s['kit'], False, False, True))
    return dict(s, masked=True, shell=SHELL if h in (True, None) else h, kit=_kit(s['kit'], bool(h), bool(opt.get('badge'))))


# ------------------------------------------------------------------------------------------------ the crowded boat
def sat_sway(F):
    """`A sways: big` for somebody sat (the plan's own is for people on their feet): the seat stays where it is, the back goes over with the song. F: the film (FROM_PLAN)."""
    was = F.frame

    def frame(s, w, mk, t, plain_=False):
        f, view, behind = was(s, w, mk, t, plain_)
        a, _, _ = F.now(F.K[w]['sits'], t)
        if not plain_ and a and a['h'] is not None:
            for q in F.K[w]['sways']:
                if q['t0'] <= t < q['t1']:
                    x = F.song.sway(t) * q['by'] * min(1., (t - q['t0']) / .5 if q['t0'] > s['t0'] + .02 else 1.)
                    f['R'] = np.array(f['R'])
                    for m, k in (('abdomen', 1.), ('chest', 1.35), ('neck', .8), ('head', .5)):
                        if m in B.B:
                            f['R'][B.B[m]] = B.Rz(x * 75. * k) @ f['R'][B.B[m]]
        return f, view, behind
    F.frame = frame


def _moved(F, off):
    """Everybody's mark, wherever it is asked for, with off(who, t) -> (across, away, up) laid on it."""
    was = F.mark

    def mark(w, t):
        m = was(w, t)
        q = off(w, t) if m else None
        return dict(m, x=m['x'] + q[0], d=m['d'] + q[1], up=m['up'] + q[2]) if q else m
    F.mark = mark


def leaps(F, G):
    """G: {who: [('drop', from, lands, across)]}: he comes down into the boat from over the picture, falling as things fall, and his knees give as he lands (.4 s). Before that he is out of the picture."""
    def off(w, t):
        for _, a, b, dx in G.get(w, ()):
            if F.shot(t)['t0'] > b:
                return None
            if t < b:
                u = float(np.clip((t - a) / (b - a), 0., 1.))
                return dx * (1 - u), 0., 5.6 * (1 - (.35 * u + .65 * u * u))
            v = (t - b) / .42
            return (0., 0., -.17 * np.sin(np.pi * min(1., v) ** .7)) if v < 1 else None
        return None
    _moved(F, off)


def jumps(F, G, air=.6, rise=.38):
    """G: {who: (takes off, from this far across his mark, and this far away, and this much higher)}: he is stood on the side of his own boat, crouches, springs, comes over the gap with his knees up and his feet apart, and his knees give as he
    lands on his mark. He is drawn aboard the boat he lands in all the while (`rides`), so his feet lie over the side he springs from."""
    leg = .80
    ease = lambda u: float(np.clip(u, 0, 1)) ** 2 * (3 - 2 * float(np.clip(u, 0, 1)))      # noqa: E731

    def at(w, t):                                                   # (how far along the leap 0..1, how bent his legs are in degrees, whether his feet are on something)
        a, b = G[w][0], G[w][0] + air
        if t < a:
            return 0., 40 * ease((t - a + .30) / .22), True
        if t < b:
            u = (t - a) / air
            return u, 18 + 30 * np.sin(np.pi * u), False
        return 1., 38 * np.sin(np.pi * min(1., (t - b + .06) / .46) ** .8), True

    def off(w, t):
        if w not in G or F.shot(t)['name'] != F.D['shots'][0]['name']:
            return None
        u, bend, foot = at(w, t)
        _, dx, dd, up = G[w]
        z = up * (1 - u) + 4 * rise * u * (1 - u)
        return dx * (1 - u), dd * (1 - u), z - (leg * (1 - np.cos(np.radians(bend))) if foot else 0.)
    _moved(F, off)
    was = F.frame

    def frame(s, w, mk, t, plain_=False):
        f, *q = was(s, w, mk, t, plain_)
        if w in G and s['name'] == F.D['shots'][0]['name']:
            e = at(w, t)[1]
            f['R'] = np.array(f['R'])
            for sd in 'LR':
                for m, k in (('thigh', .85), ('shin', -.95), ('foot', .1)):
                    f['R'][B.B[m + sd]] = B.Rz(B.SG[sd] * e * k) @ f['R'][B.B[m + sd]]
        return (f, *q)
    F.frame = frame


def held(F, arms=(), hands=()):
    """What a hug needs that no single drawing has: arms: (who, side, over, shot, from): who's arm is laid over the person he holds, who stands nearer to us than he does. hands: (whose, on whom, metres to the side of his middle, height over his
    feet, shot, from, over): a hand come round from behind, seen on the far edge of the one he holds (the arm itself is behind him: `arms: L behind`)."""
    import blocks_auld_kyiv as KY
    drawn, st_, now = F.draw_one, F.state, {}

    def state(t):
        st = st_(t)
        now.update(t=t, shot=F.shot(t)['name'], them={p['who']: p for p in st['people']})
        return st

    def draw_one(img, cam, p, shadow=True, only=None):
        G = drawn(img, cam, p, shadow, only)
        if only:
            return G
        for who, sd, over, shot, t0 in arms:
            if p['who'] == over and who in now['them'] and now['shot'] == shot and now['t'] >= t0:
                drawn(img, cam, now['them'][who], False, ('arm' + sd,))
        for who, on, dx, z, shot, t0, over in hands:
            if p['who'] == on and who in now['them'] and now['shot'] == shot and now['t'] >= t0:
                c, sh = F.cast[who], (G['shL'] + G['shR']) / 2
                u = min(1., (now['t'] - t0) / over)
                k = G['k'] / p['m']                                 # page dots a metre
                X, Y = p['X'] + sh[0] / p['m'] + dx * k * (.55 + .45 * u), p['Y'] - sh[1] / p['m'] - z * k
                KY._hand(img, cam, X, Y, B.hand_r(c) * now['r'](who), tuple(B.face_of(c).P['col']['skin']), p['m'])
        return G
    import blocks_people as P
    now['r'] = lambda w: P.laid(w, now['them'][w]['f'], now['them'][w]['view'])['k'] / now['them'][w]['m']
    F.state, F.draw_one = state, draw_one


def starts(F, G):
    """G: {who: [(at, how far across, how long, how far up)]}: a sudden jerk of the whole body, and back slower: a lunge that stops short, a flinch, a duck (up under 0), a lift off the feet."""
    def off(w, t):
        x = z = 0.
        for a, dx, n, dz in G.get(w, ()):
            u = (t - a) / n
            if 0 < u < 1:
                k = np.sin(np.pi / 2 * u / .22) if u < .22 else np.cos(np.pi / 2 * (u - .22) / .78) ** 2
                x, z = x + dx * k, z + dz * k
        return (x, 0., z) if x or z else None
    _moved(F, off)


def shrugs(F, who, a, b, high=.065):
    """From a to b seconds: his shoulders go up to his ears, stay, and drop (the hands are the plan's: `hand R: to`)."""
    was = F.frame

    def frame(s, w, mk, t, plain_=False):
        f, *q = was(s, w, mk, t, plain_)
        if w == who and a < t < b:
            u = min(1., (t - a) / .16, (b - t) / .16)
            f['shrug'] = {sd: high * u for sd in 'LR'}
            f['R'] = np.array(f['R'])
            f['R'][B.B['head']] = B.Rx(7. * u) @ f['R'][B.B['head']]
            f['R'][B.B['neck']] = B.Rx(10. * u) @ f['R'][B.B['neck']]      # the head sinks between them and tips to one side (1 Jan: shoulders alone did not read)
            f['tilt'] = float(f.get('tilt') or 0.) + 7. * u
        return (f, *q)
    F.frame = frame


def hops(F, shot, G):
    """In that shot: up and down on the beat of the song, down on it. G: {who: how high, metres}."""
    def off(w, t):
        return (0., 0., G[w] * abs(np.sin(np.pi * F.song.beat(t)))) if w in G and F.shot(t)['name'] == shot else None
    _moved(F, off)


def rocks(F, G):
    """G: [(names, from, to, metres)]: they rock from side to side together, as one, two beats each way (a hug)."""
    def off(w, t):
        x = sum(by * F.song.sway(t) * min(1., (t - a) / .4, (b - t) / .3) for names, a, b, by in G if w in names and a < t < b)
        return (x, 0., 0.) if x else None
    _moved(F, off)


def lunges(F, G):
    """G: {who: (from, there, how far off he was)}: he throws himself at his mark, fast from the first moment, and stops against whoever stands there."""
    def off(w, t):
        if w in G and G[w][0] - 1e-3 <= t < G[w][1]:
            a, b, dx = G[w]
            u = float(np.clip((t - a) / (b - a), 0., 1.))
            return dx * (1 - u * (2 - u)), 0., 0.
        return None
    _moved(F, off)


def no_shadows(F):
    """Nobody aboard has a shadow of his own on the deck: the near tube hides it, and a man still in the air would have one under his feet."""
    was = F.draw_one
    F.draw_one = lambda img, cam, p, shadow=True, only=None: was(img, cam, p, False, only)


def rock(F, land, deep=.055):
    """The dinghy goes down under everybody who lands in her, and comes up again, rocking out (all of places_sea's boats of this film ask ride())."""
    import places_sea as SEA
    if hasattr(SEA.ride, 'was'):
        return
    was = SEA.ride

    def ride(x, d, t, *a, **k):
        h, g = was(x, d, t, *a, **k)
        for i, b in enumerate(sorted(land.values())):
            q = t - b
            if 0 < q < 2.:
                e = np.exp(-2.6 * q)
                h -= deep * e * np.sin(2 * np.pi * q / .8)
                g += (.012 if i % 2 else -.014) * e * np.sin(2 * np.pi * q / .9)
        return float(h), float(g)
    ride.was = was
    SEA.ride = ride


def round_shoulders(F):
    """`A hand L: on B` in the plan: A's arm goes round behind B, his hand on B's FAR shoulder (Kyiv's, blocks_auld_kyiv.round_shoulders, for a crowd: B stands or sits a little nearer us than A, so the arm is behind B by its
    real distance; each person's shoulders are worked out once a drawing). A on B's near side only: a child is held by the shoulder. Returns extra(t), which finds those hands for the drawing and tells one drawing from the next by them."""
    import blocks_auld_kyiv as KY
    import blocks_people as P
    was, deep, kept = F.spot, [], {}

    def shoulders(s, w, t, view):
        key = (w, round(t, 4), s['name'])
        if key not in kept:
            if len(kept) > 400:
                kept.clear()
            o = F.mark(w, t)
            deep.append(1)
            try:
                f = F.frame(s, w, o, t, plain_=True)
            finally:
                deep.pop()
            kept[key] = o, P.laid(w, f[0], f[1])
        return kept[key]

    def spot(s, w, mk, sd, to, t, view):
        if to[0] != 'on' or to[1] not in F.cast or view != 'front':
            return was(s, w, mk, sd, to, t, view)
        if deep:                                                    # asked only where the other's shoulders are: his own arms hang meanwhile
            return F.named_at(w, mk, sd, 'hang', t, view)
        cam, _ = F.level(s['view'])
        x, d = F.seen(s['view'], mk['x'], mk['d'])
        o, G = shoulders(s, to[1], t, view)
        ox, od = F.seen(s['view'], o['x'], o['d'])
        q = max((G['sh' + j] for j in 'LR'), key=lambda j: abs(ox + j[0] - x))
        X, Y = cam.p(ox + q[0] * 1.02, od, o['up'] + q[1] + .045)
        X0, Y0 = cam.foot(x, d, mk['up'], F.hang(w, t))
        k = cam.ppm(d, mk['up'])
        return np.array([(X - X0) / k, (Y0 - Y) / k, min(-.02, d - od - .20)])
    F.spot = spot
    frame = F.frame

    def straight(s, w, mk, t, plain_=False):                         # (Kyiv's) an arm round somebody goes straight out behind him, the elbow back, away from us
        f, view, *q = frame(s, w, mk, t, plain_)
        if not plain_ and not deep and view == 'front':
            for sd in 'LR':
                a, b, _ = F.now(F.K[w]['hand ' + sd], t)
                to = (b or a or {}).get('at')
                if to and to[0] == 'on' and to[1] in F.cast:
                    B.reach(f, w, 'arm' + sd, B.joints(w, f)['wr' + sd], pole=np.array([0, .25, -1.]))
        return (f, view, *q)
    F.frame = straight

    def extra(t):
        s, st = F.shot(t), F.state(t)
        out, on, cam = [], {}, KY.B_cam(st)
        for p in st['people']:
            for sd in 'LR':
                a, b, u = F.now(F.K[p['who']]['hand ' + sd], t)
                to = (b or a or {}).get('at')
                if not to or to[0] != 'on' or to[1] not in F.cast or p['view'] != 'front' or b and u < .85:
                    continue
                o = next((q for q in st['people'] if q['who'] == to[1]), None)
                G, c = P.laid(p['who'], p['f'], p['view']), F.cast[p['who']]
                X, Y = p['X'] + G['hand' + sd][0] / p['m'], p['Y'] - G['hand' + sd][1] / p['m']
                r, skin = B.hand_r(c) * G['k'] / p['m'], tuple(B.face_of(c).P['col']['skin'])
                if o:
                    on.setdefault(o['who'], []).append(lambda im, X=X, Y=Y, r=r, skin=skin, m=p['m']: KY._hand(im, cam, X, Y, r, skin, m))
                    out.append((round(X, 2), round(Y, 2), p['who'], sd))
        F.hands_on = on
        return [(.3, lambda im: None, out)]
    drawn = F.draw_one

    def draw_one(img, cam, p, shadow=True, only=None):
        G = drawn(img, cam, p, shadow, only)
        for hand in F.hands_on.get(p['who'], ()) if not only else ():       # laid on him as soon as he is drawn, so whoever stands in front of him covers it
            hand(img)
        return G
    F.draw_one, F.hands_on = draw_one, {}
    return extra
