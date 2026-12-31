"""MAP  blocks_auld_musk: the clothes of Auld Lang Syne's "musk" group (31 Dec 2026), each front, side and back, any pose of the kit.

A people file needs only `head: house musk`, `head: house huang` or `head: house hologram` (and a height): blocks_people finds these through blocks_musk, blocks_huang and blocks_hologram.
  musk ....... a dark charcoal jacket hanging open over a black T-shirt, dark jeans (references/faces/musk/04)
  huang ...... his black leather jacket, open: stand collar with its snap tab, silver zips, chest seams; a black T-shirt (references/faces/huang/02 and 04; Sam, 3 Dec: "I want an open jacket look, black t-shirt")
  hologram ... Musk's AI girlfriend of Halo No-No, our own design: a high-collared suit from neck to wrists and ankles with thin circuit lines, all of her one flat see-through blue (_through: SEEN of what is behind
               her shows, no glow, no shadow on the floor)
"""
import cv2
import numpy as np

import blocks_body as B
import blocks_dd_a
import blocks_flat as FL
import blocks_shapes as SH
from blocks_body import dk
from blocks_dd_b import On, cuff, stand
from blocks_flat import _curve, _neck_w, _on, body

TEE = (33, 33, 38)
JACKET, JEANS = (72, 74, 84), (50, 54, 68)
LEATHER, SEAM, ZIP = (54, 54, 62), (112, 112, 124), (176, 178, 184)
BLUE, DEEP, PALE = (70, 128, 214), (44, 88, 172), (196, 238, 255)
SEEN = .26                       # how much of what is behind her shows through

_man = lambda word, **k: dict({a: b for a, b in SH.shape(word, 'm').items() if a not in ('short', 'seam', 'style', 'skin', 'hair', 'brow')}, hand=.80, arms=.90, limb=1.02, **k)      # noqa: E731  hands and sleeves as Hegseth's
PEOPLE = dict(
    musk=dict(_man('average'), wide=1.24, waist=1.16, hips=1.05, belly=.010, shx=.170, face='musk', wear='auld_jacket', kit='auld_musk', top=JACKET, legs=JEANS, shoe=(34, 32, 34)),
    huang=dict(_man('average'), face='huang', wear='auld_leather', kit='auld_huang', top=LEATHER, legs=(44, 46, 56), shoe=(32, 30, 32)),
    hologram=dict({a: b for a, b in SH.shape('straight', 'f').items() if a not in ('short', 'seam', 'style', 'skin', 'hair', 'brow')}, face='hologram', wear='auld_suit', kit='auld_hologram', uni=dict(kind='none'), afloat=1,
                  top=BLUE, legs=BLUE, shoe=DEEP, hand=.84, arms=.84, waist=1.10, hips=.98, thighs=1.20, shins=.88))
B.WEAR.update(auld_jacket=dict(hem=-.135, grow=.022, sleeve=1., vneck=0), auld_leather=dict(hem=-.085, grow=.024, sleeve=1., vneck=0), auld_suit=dict(hem=-.058, grow=.007, sleeve=1., vneck=0))
FL.BOOTS['auld_hologram'] = (.36, (.066, .062, .050))
B.SEVEN.update(PEOPLE)
B.CAST.update({n: dict(style='none', skin=B.SK, hair=(40, 34, 32), brow=(40, 34, 32), **s) for n, s in PEOPLE.items()})


def _crew(S, G):
    """The T-shirt's round neck, low enough in front to show his neck, so that it never reads as a polo neck."""
    n, col = _neck_w(G), B.face_of(G['s']).P['col']
    if G['view'] != 'front':
        nk = B.face_of(G['s']).P['neck']
        return blocks_dd_a._crew(S, G, n, (nk['front'] - nk['back']) / 2 * B.head_unit(G['s']) / .0685, dk(TEE, 1.28))
    dip = lambda d, e: [(-n - e, .512), (-n * .86, .484 - d), (-n * .48, .463 - d), (0, .455 - d), (n * .48, .463 - d), (n * .86, .484 - d), (n + e, .512)]      # noqa: E731
    top, low = _curve(dip(0, -.004), False), _curve(dip(.0135, .0125), False)
    S.shape(S.poly(body(G, np.vstack([top, [(n - .008, .519), (-n + .008, .519)]]))), col['shade'], 0)      # his neck down to it, over the shirt's own top line
    q = S.poly(body(G, np.vstack([top, low[::-1]])))
    S.shape(q, dk(TEE, 1.28), .9)
    G['stand'] = cv2.dilate(q, np.ones((2 * int(S.lw) + 1,) * 2, np.uint8))


def _open(o, G, half, hem):
    """What shows between the two fronts of an open jacket: the T-shirt to its hem, then the trousers. half(y): how far each front's edge is from the middle (from the side: how far back from his front)."""
    ys = np.linspace(hem - .03, .47, 26)
    if o.side:
        e = lambda y: o.f(min(y, .455))                                                                    # noqa: E731
        q = lambda a, b: [(e(y) + .06, y) for y in np.linspace(a, b, 14)] + [(e(y) - half(y), y) for y in np.linspace(b, a, 14)]      # noqa: E731
        edge = [(e(y) - half(y), y) for y in ys]
    else:
        q = lambda a, b: [(half(y), y) for y in np.linspace(a, b, 20)] + [(-half(y), y) for y in np.linspace(b, a, 20)]               # noqa: E731
        edge = [(half(y), y) for y in ys]
    o.piece(q(-.062, .56), TEE, 0)
    if hem < -.07:
        o.piece(q(hem - .03, -.062), G['s']['legs'], .8)
    return edge


# ------------------------------------------------------------------------------------------------ Elon Musk
def _musk(S, G, m):
    o, n, top = On(S, G, m), _neck_w(G), G['s']['top']
    if o.v == 'back':
        o.line([(0, .47), (.001, .20), (0, -.16)], .7)
        return
    if o.side:
        half = lambda y: float(np.interp(y, [-.17, .10, .30, .47], [.014, .017, .030, .046]))                # noqa: E731
        e = _open(o, G, half, -.135)
        o.line(e, .9)
        f = o.f
        o.piece([(f(.455) - .060, .505), (f(.455) - .064, .465), (f(.42) - .084, .428), (f(.415) - .056, .420), (f(.39) - .072, .394), (f(.30) - .058, .30), (f(.13) - .020, .11)] + [(f(min(y, .455)) - half(y), y) for y in np.linspace(.12, .49, 10)], top, .85)
        o.piece([(.036, .022), (-.050, .030), (-.050, -.002), (.036, -.010)], top, .8)
        return
    half = lambda y: float(np.interp(y, [-.17, .02, .12, .30, .43, .50, .56], [.052, .040, .036, .044, n * .90, n + .008, n + .012]))          # noqa: E731
    e = _open(o, G, half, -.135)
    a = n + .010
    lap = [(a, .503), (a + .024, .476), (a + .046, .432), (a + .016, .422), (a + .052, .402), (a + .047, .34), (a + .024, .22), (half(.09) + .002, .09)] + [(half(y), y) for y in np.linspace(.11, .50, 14)]
    for sg in (-1, 1):
        o.line([(sg * x, y) for x, y in e if y < .11], 1)
        o.piece([(sg * x, y) for x, y in lap], top, 1)
        x = o.w(.02) * .60
        o.piece([(sg * (x - .038), .024), (sg * (x + .040), .032), (sg * (x + .041), .002), (sg * (x - .037), -.006)], top, .8)
    x = o.w(.34) * .56                                                                                       # the breast pocket's welt, on his left
    o.piece([(x - .008, .322), (x + .034, .331), (x + .035, .320), (x - .007, .311)], top, .7)


def _musk_collar(S, G):
    n, v, g, top = _neck_w(G), G['view'], G['face'], G['s']['top']
    _crew(S, G)
    if v == 'back':
        S.shape(S.poly(body(G, _curve([(-n * 1.22, .488), (-n * 1.22, .488), (-n * 1.10, .518), (-n * 1.10, .518), (0, .508), (n * 1.10, .518), (n * 1.10, .518), (n * 1.22, .488), (n * 1.22, .488), (0, .466)]))), top, .85)
    elif G['side']:
        S.shape(S.poly(body(G, _curve(np.array([(-.082, .534), (-.082, .534), (-.098, .503), (-.098, .503), (-.044, .490), (.006, .472), (.006, .472), (.020, .490), (.020, .490), (-.032, .510)]) * [g, 1]))), top, .85)


FL.KIT['auld_musk'] = dict(paint=_musk, collar=_musk_collar)


# ------------------------------------------------------------------------------------------------ Jensen Huang
def _zip(o, p, r=.0042):
    o.strap(p, r, ZIP, .55)


def _huang(S, G, m):
    o, n = On(S, G, m), _neck_w(G)
    if o.v == 'back':
        o.line([(-.5, .345), (0, .334), (.5, .345)], .8, SEAM)
        o.line([(0, .334), (0, -.09)], .7, SEAM)
    elif o.side:
        half = lambda y: float(np.interp(y, [-.12, .10, .30, .47], [.020, .022, .030, .040]))                # noqa: E731
        _zip(o, _open(o, G, half, -.085))
        f = o.f
        o.line([(f(.36) - .034, .352), (.0, .350)], .8, SEAM)
        _zip(o, [(f(.13) - .070, .125), (f(.04) - .052, .035)])
    else:
        half = lambda y: float(np.interp(y, [-.12, .06, .20, .36, .44, .50, .56], [.066, .054, .050, .054, n * .86, n * 1.02, n * 1.06]))      # noqa: E731
        e = [q for q in _open(o, G, half, -.085) if q[1] < .43]
        for sg in (-1, 1):
            _zip(o, [(sg * x, y) for x, y in e])
            o.line([(sg * (half(.35) + .006), .346), (sg * .115, .352), (sg * .5, .372)], .8, SEAM)            # the seam across the chest
            x = o.w(.30) * .60
            _zip(o, [(sg * (x - .026), .292), (sg * (x + .030), .300)])                                       # a chest pocket's zip, and a slanted one below
            x = o.w(.08) * .66
            _zip(o, [(sg * (x + .010), .130), (sg * (x + .034), .030)])
    o.line([(-.5, -.050), (.5, -.050)], .8, SEAM)


def _huang_collar(S, G):
    """The stand collar, open, its two points falling outwards, the snap tab on his left."""
    n, v, g = _neck_w(G), G['view'], G['face']
    c, f, keep = dk(LEATHER, 1.16), (lambda y: FL._w(G, y)[1]), S.mask()
    _crew(S, G)

    def leaf(p, col=c, w=1.):
        q = S.poly(body(G, _curve(p) * [g, 1]))
        S.shape(q, col, w)
        return q
    if v == 'front':
        for sg in (1, -1):
            keep |= leaf([(sg * x, y) for x, y in ((n * .80, .418), (n * .80, .418), (n * .92, .462), (n - .001, .500), (n * 1.10, .538), (n * 1.10, .538), (n + .028, .516), (n + .042, .474), (n + .042, .474), (n + .030, .432), (n + .006, .404), (n + .006, .404))])
        x, y = n + .022, .452
        leaf([(x - .013, y + .014), (x - .013, y + .014), (x + .012, y + .006), (x + .012, y + .006), (x + .008, y - .012), (x + .008, y - .012), (x - .016, y - .004), (x - .016, y - .004)], dk(LEATHER, 1.32), .7)
        S.shape(S.disc(body(G, [(x, y)])[0], .0042 * G['k']), ZIP, .4)
    elif v == 'back':
        keep |= leaf([(-n * 1.34, .474), (-n * 1.34, .474), (-n * 1.14, .526), (-n * 1.14, .526), (0, .518), (n * 1.14, .526), (n * 1.14, .526), (n * 1.34, .474), (n * 1.34, .474), (0, .458)])
    else:
        keep |= leaf([(-.084, .536), (-.084, .536), (-.030, .526), (.018, .514), (.034, .494), (f(.45) - .030, .452), (f(.41) - .024, .404), (f(.41) - .024, .404), (f(.42) - .056, .410), (.012, .448), (-.050, .458), (-.104, .464), (-.104, .464), (-.100, .504)])
    G['stand'] = cv2.dilate(keep, np.ones((int(S.lw) | 1,) * 2, np.uint8))


def _huang_behind(S, G):
    """The inside of the collar behind his neck."""
    if G['view'] == 'front':
        n = _neck_w(G)
        S.shape(S.poly(body(G, _curve([(-n * 1.10, .538), (-n * 1.10, .538), (0, .530), (n * 1.10, .538), (n * 1.10, .538), (n + .028, .47), (n + .028, .47), (-n - .028, .47), (-n - .028, .47)]))), dk(LEATHER, .74))


def _huang_arm(S, G, sd, path, rr, m):
    cuff(S, G, path, rr, m, -.040, -.002, dk(LEATHER, 1.16), grow=.002)


FL.KIT['auld_huang'] = dict(paint=_huang, collar=_huang_collar, arm=_huang_arm, behind=_huang_behind)


# ------------------------------------------------------------------------------------------------ the hologram
def _trail(o, p, w=1.15, end=True):
    """One thin circuit line, square corners cut, with a small round end."""
    o.line(p, w, PALE, round_=False)
    if end:
        o.ball(*p[-1], .0052, PALE, 0)


def _suit(S, G, m):
    o = On(S, G, m)
    W = lambda y, a: o.w(y) * a                                                                              # noqa: E731
    if o.side:
        f, b = o.f, o.b
        _trail(o, [(f(.40) - .050, .455), (f(.36) - .050, .36), (f(.28) - .034, .30), (f(.16) - .034, .16)])
        _trail(o, [(-b(.40) + .040, .44), (-b(.30) + .040, .30), (-b(.20) + .054, .25), (-b(.06) + .054, .06)])
    elif o.v == 'front':
        for sg in (1, -1):
            _trail(o, [(sg * W(.44, .40), .47), (sg * W(.42, .52), .40), (sg * W(.34, .52), .33), (sg * W(.28, .36), .28), (sg * W(.18, .36), .17)])
            _trail(o, [(sg * W(.40, .74), .42), (sg * W(.34, .74), .32), (sg * W(.24, .62), .255), (sg * W(.10, .62), .085), (sg * W(.05, .46), .045), (sg * W(.0, .46), .0)])
        _trail(o, [(0, .455), (0, .395)])
    else:
        _trail(o, [(0, .47), (0, .04)])
        for sg in (1, -1):
            _trail(o, [(0, .36), (sg * W(.40, .30), .40), (sg * W(.40, .66), .40), (sg * W(.34, .66), .30)])
            _trail(o, [(0, .20), (sg * W(.16, .34), .155), (sg * W(.08, .34), .07)])


def _ride(S, path, rr, side, a, b, m, w=1.15):
    """A circuit line down a limb, from share a to b of its length, `side` of the way from its middle to its edge."""
    d = np.gradient(path, axis=0)
    d /= np.linalg.norm(d, axis=1, keepdims=True) + 1e-9
    nn, L = np.stack([-d[:, 1], d[:, 0]], 1), np.r_[0, np.cumsum(np.linalg.norm(np.diff(path, axis=0), axis=1))]
    u = np.linspace(a, b, 26) * L[-1]
    e = np.array([side * (1 if q < (a + .62 * (b - a)) * L[-1] else .35) for q in u])
    q = np.stack([np.interp(u, L, path[:, j] + 0 * L) for j in (0, 1)], 1) + np.stack([np.interp(u, L, nn[:, j]) for j in (0, 1)], 1) * (e * np.interp(u, L, rr))[:, None]
    S.line(q, w, PALE, clip=m)
    S.fill(S.disc(q[-1], .0052 * S.k_) & m, PALE)


def _suit_arm(S, G, sd, path, rr, m):
    S.k_ = G['k']
    if sd not in G.get('tucked', ()):
        _ride(S, path, rr, .30 if (sd == 'L') == (G['view'] != 'back') else -.30, .16, .80, m)
    cuff(S, G, path, rr, m, -.022, -.002, DEEP, grow=.001)


def _suit_leg(S, G, sd, path, rr, m):
    S.k_ = G['k']
    _ride(S, path, rr, .34 if (sd == 'L') == (G['view'] != 'back') else -.34, .14, .88, m)


def _one_piece(S, G):
    """No hem at the hips: body and legs are one suit with one line round it, the hip and the top of the legs in easy curves. Then the high collar."""
    if G.get('sat', 0) < .3 and not (G['side'] and FL._lift(G) > .3):
        k, on = G['k'], (S.im != S.bare).any(-1).astype(np.uint8) * 255
        band = S.poly(body(G, [(-.24, -.030), (.24, -.030), (.24, -.150), (-.24, -.150)]))
        whole = FL._close(on & S.poly(body(G, [(-.24, .02), (.24, .02), (.24, -.40), (-.24, -.40)])), (.17 if G['side'] else .075) * k * S.px)
        r = np.ones((2 * int(S.lw * 2.2 + 2) + 1,) * 2, np.uint8)
        new = band & whole & ~on
        hem = S.poly(body(G, [(-.24, -.036), (.24, -.036), (.24, -.076), (-.24, -.076)])) & cv2.erode(whole, r)
        S.im[(cv2.dilate(new, r) & band & cv2.erode(whole, np.ones((3, 3), np.uint8)) | hem) > 0] = np.array(BLUE, np.uint8)
        for e in S.edge(whole):
            S.stroke(e, 1, clip=band, closed=True)
    stand(S, G, DEEP, .526, .476, spread=1.20)


def _through(S, G):
    """All of her one flat see-through tint: what is behind her shows through, everywhere alike."""
    if G.get('through'):
        return
    G['through'] = 1
    on = (S.im != S.bare).any(-1)
    ys, xs = np.nonzero(on.any(1))[0], np.nonzero(on.any(0))[0]
    if not len(ys):
        return
    w = np.s_[ys[0]:ys[-1] + 1, xs[0]:xs[-1] + 1]
    # big shapes behind her show, small things do not: a hall's little lights came through her face as spots (31 Dec). Worked out on a small copy, so it costs next to nothing at any size
    k = max(1, int(round(.006 * G['k'] * S.px)))
    b = S.bare[w]
    small = cv2.medianBlur(cv2.resize(b, (max(1, b.shape[1] // k), max(1, b.shape[0] // k)), interpolation=cv2.INTER_AREA), 13)
    b = cv2.resize(small, (b.shape[1], b.shape[0]), interpolation=cv2.INTER_NEAREST if k < 2 else cv2.INTER_LINEAR)
    S.im[w][on[w]] = np.round(S.im[w][on[w]] * (1 - SEEN) + b[on[w]] * SEEN).astype(np.uint8)


FL.KIT['auld_hologram'] = dict(paint=_suit, collar=_one_piece, arm=_suit_arm, leg=_suit_leg, over=_through)
