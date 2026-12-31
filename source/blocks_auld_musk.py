"""MAP  blocks_auld_musk: the clothes of Auld Lang Syne's "musk" group (31 Dec 2026), each front, side and back, any pose of the kit.

A people file needs only `head: house musk`, `head: house huang` or `head: house hologram` (and a height): blocks_people finds these through blocks_musk, blocks_huang and blocks_hologram.
  musk ....... a dark charcoal jacket hanging open over a black T-shirt, dark jeans (references/faces/musk/04)
  huang ...... his black leather jacket, open: stand collar with its snap tab, silver zips, chest seams; a black T-shirt (references/faces/huang/02 and 04; Sam, 3 Dec: "I want an open jacket look, black t-shirt")
  hologram ... Musk's AI girlfriend of Halo No-No, our own design: a high-collared suit from neck to wrists and ankles with thin circuit lines, all of her one flat see-through blue (_through: SEEN of what is behind
               her shows, no glow, no shadow on the floor)
  dancer ..... the dancer in red of Huang-derful (story/huangderful-people.txt, `lin`): a red shirt dress, small white flowers, a turned-down collar, buttons to the waist, short sleeves, a full skirt
  round_her(F) extra(t) for the film's file: a man's arm round somebody, his hand resting on their FAR arm (in the plan: `huang hand R: on dancer`)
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
RED, PETAL, HEART = (190, 40, 52), (244, 226, 214), (236, 186, 92)
SEEN = .26                       # how much of what is behind her shows through

_man = lambda word, **k: dict({a: b for a, b in SH.shape(word, 'm').items() if a not in ('short', 'seam', 'style', 'skin', 'hair', 'brow')}, hand=.80, arms=.90, limb=1.02, **k)      # noqa: E731  hands and sleeves as Hegseth's
PEOPLE = dict(
    musk=dict(_man('average'), wide=1.24, waist=1.16, hips=1.05, belly=.010, shx=.170, face='musk', wear='auld_jacket', kit='auld_musk', top=JACKET, legs=JEANS, shoe=(34, 32, 34)),
    huang=dict(_man('average'), face='huang', wear='auld_leather', kit='auld_huang', top=LEATHER, legs=(44, 46, 56), shoe=(32, 30, 32)),
    dancer=dict({a: b for a, b in SH.shape('straight', 'f').items() if a not in ('short', 'seam', 'style', 'skin', 'hair', 'brow')}, face='dancer', wear='plain_tee', kit='auld_dress', short=.42, seam=.115, bare=True, uni=dict(kind='none'),
                top=RED, legs=RED, shoe=(120, 28, 36), shoes='pump', heel=.02, hand=.84, arms=.90, skirt=dict(long=.60, flare=.085, col=RED, kind='gather', belt=None, tuck=True)),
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
        hem |= S.poly(body(G, [(-.07, -.030), (.07, -.030), (.07, -.150), (-.07, -.150)])) & cv2.erode(whole, r)      # and no speck of the old seam left in the middle, where the legs begin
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


# ------------------------------------------------------------------------------------------------ the dancer in red
def _dress(S, G, m):
    """The buttons down the front, to the waist, on one placket line."""
    o = On(S, G, m)
    if o.v == 'front':
        o.line([(.012, .45), (.012, .06)], .7, dk(RED, .66))
        for y in (.385, .305, .225, .145):
            o.ball(-.004, y, .0062, PETAL, .5)


def _dress_collar(S, G):
    """A turned-down collar with two points, open at the throat."""
    n, v, g = _neck_w(G), G['view'], G['face']
    c = dk(RED, .82)
    leaf = lambda p, col=c, w=.9: S.shape(S.poly(body(G, _curve(p) * [g, 1])), col, w)                        # noqa: E731
    if v == 'front':
        S.shape(S.poly(body(G, [(-n * .92, .53), (n * .92, .53), (n * .80, .485), (.0, .425), (-n * .80, .485)])), B.face_of(G['s']).P['col']['shade'], 0)
        for sg in (1, -1):
            leaf([(sg * x, y) for x, y in ((n * .86, .528), (n * .86, .528), (n + .010, .506), (n + .040, .452), (n + .040, .452), (n * .92, .420), (.004, .420), (.004, .420), (n * .52, .468))])
    elif v == 'back':
        leaf([(-n * 1.30, .470), (-n * 1.30, .470), (-n * 1.06, .524), (-n * 1.06, .524), (0, .514), (n * 1.06, .524), (n * 1.06, .524), (n * 1.30, .470), (n * 1.30, .470), (0, .448)])
    else:
        leaf([(-.078, .532), (-.078, .532), (-.020, .516), (.030, .486), (.050, .446), (.050, .446), (.010, .446), (-.060, .462), (-.092, .470), (-.092, .470)])


def _flowers(S, G):
    """Small flowers all over the cloth, body, sleeves and skirt: five round petals and a heart, each only where the dress itself shows, so nothing in front of it is ever painted on."""
    if G.get('flowered'):
        return
    G['flowered'] = 1
    k, r = G['k'], np.random.RandomState(11)
    red = np.abs(S.im.astype(np.int16) - np.array(RED, np.int16)).max(-1) <= 3
    ys = np.arange(.47, -.60, -.066)
    for i, y in enumerate(ys):
        for x in np.arange(-.36, .361, .074):
            x_, y_ = x + (.037 if i % 2 else 0) + r.uniform(-.009, .009), y + r.uniform(-.009, .009)
            a0 = r.uniform(0, 1.2)
            q = body(G, [(x_, max(y_, -.05))])[0] - [0, (max(y_, -.05) - y_) * k]
            q = q + [G.get('sway', 0.) * max(0., -.05 - y_), 0]
            disc = S.disc(q, .0150 * k) > 0
            if not disc.any() or (disc & ~red).any():                                                         # whole ones only: half a flower at an edge reads as a stain
                continue
            for j in range(5):
                e = a0 + j * 2 * np.pi / 5
                S.fill(S.disc(q + np.array([np.cos(e), np.sin(e)]) * .0082 * k, .0062 * k), PETAL)
            S.fill(S.disc(q, .0046 * k), HEART)


FL.KIT['auld_dress'] = dict(paint=_dress, collar=_dress_collar, over=_flowers)


# ------------------------------------------------------------------------------------------------ an arm round somebody
def round_her(F):
    """In this film `huang hand R: on dancer` means: his arm goes behind her back and his hand comes to rest on her FAR upper arm. She stands a little nearer to us than he does, so her body hides his arm by itself; seen from
    behind she stands a little further off, and his arm lies across her back. Returns extra(t) for the film's file: that hand, on top of the arm it holds, wherever the two of them are as they sway."""
    from blocks_auld_kyiv import B_cam, _hand
    was, P, deep = F.spot, __import__('blocks_people'), []

    def spot(s, w, mk, sd, to, t, view):
        if to[0] != 'on' or to[1] not in F.cast or view not in ('front', 'back'):
            return was(s, w, mk, sd, to, t, view)
        if deep:                                                                                               # asked only where the other's arms are: his own hang meanwhile
            return F.named_at(w, mk, sd, 'hang', t, view)
        cam, _ = F.level(s['view'])
        x, d = F.seen(s['view'], mk['x'], mk['d'])
        o = F.mark(to[1], t)
        deep.append(1)
        try:
            f = F.frame(s, to[1], o, t, plain_=True)
        finally:
            deep.pop()
        G = P.laid(to[1], f[0], f[1])
        ox, od = F.seen(s['view'], o['x'], o['d'])
        j = max('LR', key=lambda j: abs(ox + G['sh' + j][0] - x))
        q = G['sh' + j] * .62 + G['el' + j] * .38
        X, Y = cam.p(ox + q[0], od, o['up'] + q[1])
        X0, Y0 = cam.foot(x, d, mk['up'], F.hang(w, t))
        k = cam.ppm(d, mk['up'])
        return np.array([(X - X0) / k, (Y0 - Y) / k, d - od - (.26 if view == 'front' else -.10)])
    F.spot = spot
    import flatsolid
    deep_as, holder = flatsolid.zs, {'huang'}                                                                  # (from the front his whole arm is behind her: worked out from its length alone, his cuff came out through her chest)
    lies = dict(front=(-.02, -.12, -.12), back=(.05, .28, .30))                                                # (from behind it lies ON her back, all of it: his forearm sank into her and his hand was left on its own)
    flatsolid.zs = lambda G, sd: lies[G['view']] if sd == 'R' and G.get('view') in lies and G['s'].get('face') in holder else deep_as(G, sd)

    def extra(t):
        s, st = F.shot(t), F.state(t)
        out = []
        for p in st['people']:
            for sd in 'LR':
                a, b, _ = F.now(F.K[p['who']]['hand ' + sd], t)
                to = (b or a or {}).get('at')
                if to and to[0] == 'on' and to[1] in F.cast:
                    G, c = P.laid(p['who'], p['f'], p['view']), F.cast[p['who']]
                    X, Y = p['X'] + G['hand' + sd][0] / p['m'], p['Y'] - G['hand' + sd][1] / p['m']
                    r, skin, cam = B.hand_r(c) * G['k'] / p['m'], tuple(B.face_of(c).P['col']['skin']), B_cam(st)
                    dim = F.shade(st['view'], p['f'].get('lit', 0.))                                           # the night falls on this hand as on the rest of him
                    if dim is not None:
                        skin = tuple(int(v) for v in dim(np.uint8([[skin]]))[0, 0])
                    near = min(q['d'] for q in st['people']) - .3
                    out.append((near, lambda im, X=X, Y=Y, r=r, skin=skin, m=p['m']: _hand(im, cam, X, Y, r, skin, m), (round(X, 2), round(Y, 2), p['who'], sd)))
            if p['who'] == 'musk':
                out.append(cortana(F, st, p, t, P, B_cam(st)))
        return out
    return extra


# ------------------------------------------------------------------------------------------------ Cortana, small, as in Halo No-No
SUIT, SUIT_D, FACE, HAIR, GLOW = (62, 104, 204), (44, 78, 172), (150, 216, 250), (38, 62, 156), (110, 190, 255)
LAUGHS = ((.45, 1.40), (1.80, 2.95))                                                                         # seconds of the scene: his two jokes


def _laugh(t):
    return max(min(1., max(0., (t - a) / .14)) * min(1., max(0., (b - t) / .14)) for a, b in LAUGHS)


def _sprite(H, L, t, back):
    """Her, H dots tall on a clear page 1.5 H square, feet at its foot: the little hologram of Halo No-No (dark bob with a jagged fringe, big eyes, light belt, scan lines, blue glow), in a suit from neck to toe. L 0 to 1: how much she laughs."""
    import math
    from PIL import Image, ImageDraw, ImageFilter
    n = 3
    W, foot = int(1.5 * H), int(1.38 * H)
    im = Image.new('RGBA', (W * n, W * n), (0, 0, 0, 0))
    d, lw = ImageDraw.Draw(im), max(1.3, .0062 * H) * n
    ink = (18, 26, 66, 255)
    hop = L * .010 * abs(math.sin(t * 2 * math.pi * 2.6))
    at = lambda q: [(float(W * n / 2 + x * H * n), float((foot - (y + hop) * H) * n)) for x, y in q]          # noqa: E731

    def shape(q, col, w=1., smooth=True):
        q = at(_curve(q) if smooth else q)
        d.polygon(q, fill=(*col, 255))
        if w:
            d.line(q + q[:2], fill=ink, width=max(1, int(round(lw * w))), joint='curve')

    def line(q, col, w=1.):
        d.line(at(q), fill=(*col, 255), width=max(1, int(round(lw * w))), joint='curve')

    def ball(x, y, r, col, w=1., ry=None):
        (a, b), e, f = at([(x, y)])[0], r * H * n, (ry or r) * H * n
        if w:
            d.ellipse([a - e - lw * w / 2, b - f - lw * w / 2, a + e + lw * w / 2, b + f + lw * w / 2], fill=ink)
            e, f = e - lw * w / 2, f - lw * w / 2
        d.ellipse([a - e, b - f, a + e, b + f], fill=(*col, 255))
    mir = lambda q: q + [(-x, y) for x, y in q[::-1]]                                                        # noqa: E731

    def arm(sg):
        sh = np.array([sg * .098, .700])
        rest_h, rest_e = np.array([sg * .088, .835]), np.array([sg * .185, .640])                            # her way of Halo No-No: both hands at her cheeks
        if sg < 0:
            lh, le = np.array([-.045, .560]), np.array([-.190, .575])                                       # laughing: one hand on her middle ...
        else:
            lh, le = np.array([.080, .800]), np.array([.190, .640])                                         # ... the other by her mouth
        h, e = rest_h + (lh - rest_h) * L, rest_e + (le - rest_e) * L
        for w, c in ((.050 * H * n + 2 * lw, ink), (.050 * H * n, (*SUIT, 255))):
            q = at([sh, e, h])
            d.line(q, fill=c, width=int(round(w)), joint='curve')
            for a, b in q:
                d.ellipse([a - w / 2, b - w / 2, a + w / 2, b + w / 2], fill=c)
        ball(*h, .035, FACE)
    if back:
        arm(1), arm(-1)
    for sg in (1, -1):                                                                                       # legs, close together, toes down: she floats
        shape([(sg * x, y) for x, y in ((.004, .43), (.004, .43), (.092, .44), (.092, .40), (.074, .24), (.058, .12), (.044, .02), (.030, -.02), (.018, .02), (.014, .12), (.010, .25))], SUIT)
        line([(sg * .016, .235), (sg * .070, .228)], PALE, .9)
        line([(sg * .018, .085), (sg * .050, .080)], PALE, .9)
    shape(mir([(.0, .765), (.040, .765), (.060, .735), (.112, .715), (.116, .66), (.086, .60), (.070, .54), (.088, .46), (.094, .40), (.0, .385)]), SUIT)
    line([(-.092, .672), (-.05, .650), (0, .643), (.05, .650), (.092, .672)], PALE, .9)
    line([(0, .635), (0, .56)], PALE, .9)
    shape([(-.078, .548), (.078, .548), (.082, .518), (-.082, .518)], PALE, .9, smooth=False)
    shape([(-.036, .800), (.036, .800), (.044, .742), (-.044, .742)], SUIT_D, .9, smooth=False)                # the high collar
    # the head: tipped back a little as she laughs, turned to him (the left of the picture)
    tx, y0 = -.010, .885 + .006 * L
    shape(mir([(.0, y0 + .118), (.070, y0 + .104), (.112, y0 + .050), (.120, y0 - .020), (.116, y0 - .092), (.100, y0 - .100), (.0, y0 - .096)]), HAIR)
    if back:
        line([(-.05, y0 + .070), (-.02, y0 + .084), (.03, y0 + .082)], (96, 140, 226), .9)
        for x in (-.05, 0, .05):
            line([(x, y0 - .02), (x * 1.15, y0 - .085)], SUIT_D, .8)
    else:
        shape([(tx + x, y0 + y) for x, y in ((-.080, .055), (0, .075), (.080, .055), (.084, -.010), (.060, -.066), (.0, -.100), (-.060, -.066), (-.084, -.010))], FACE)
        shape([(tx * .5 + x, y0 + y) for x, y in ((-.098, .060), (-.060, .100), (0, .110), (.060, .100), (.098, .060), (.092, -.030), (.074, .036), (.050, .028), (.036, .046), (.008, .022), (-.012, .048), (-.040, .024), (-.058, .042), (-.078, .020), (-.092, -.030))], HAIR, 1., smooth=False)
        line([(-.045, y0 + .082), (-.01, y0 + .092), (.03, y0 + .088)], (96, 140, 226), .9)
        for sg in (-1, 1):
            x, y = tx * 1.6 + sg * .040, y0 - .012
            if L > .5:                                                                                       # shut tight with laughing
                line([(x - .026, y - .008), (x - .014, y + .008), (x, y + .013), (x + .014, y + .008), (x + .026, y - .008)], (20, 34, 110), 2.2)
            else:
                ball(x, y, .0255, (246, 252, 255), 1., ry=.030)
                ball(x - .006, y - .002, .0165, (34, 70, 190), 0, ry=.022)
                ball(x - .007, y - .004, .008, (14, 22, 70), 0, ry=.012)
                ball(x - .001, y + .008, .006, (255, 255, 255), 0)
        mx, my = tx * 1.6, y0 - .058
        if L > .3:
            o = L * (.75 + .25 * abs(math.sin(t * 2 * math.pi * 2.6)))
            shape([(mx - .034, my + .010), (mx - .034, my + .010), (mx, my + .006), (mx + .034, my + .010), (mx + .034, my + .010), (mx + .022, my - .022 * o), (mx, my - .032 * o), (mx - .022, my - .022 * o)], (120, 34, 70), 1.)
            shape([(mx - .026, my + .007), (mx + .026, my + .007), (mx + .022, my - .003), (mx - .022, my - .003)], (250, 252, 255), 0, smooth=False)
        else:
            line([(mx - .026, my + .006), (mx - .014, my - .005), (mx, my - .009), (mx + .014, my - .005), (mx + .026, my + .006)], (20, 34, 110), 1.6)
        arm(1), arm(-1)
    im = im.resize((W, W), Image.LANCZOS)
    a = np.asarray(im).astype(np.float32)
    rows = (np.arange(W) // max(1, int(round(.011 * H)))) % 2 == 0                                           # the scan lines of a hologram
    a[rows, :, :3] = a[rows, :, :3] * .88 + np.array(GLOW, np.float32) * .12
    glow = np.asarray(im.getchannel('A').filter(ImageFilter.GaussianBlur(.035 * H))).astype(np.float32) / 255
    al = a[..., 3:] / 255 * .93
    g = np.clip(glow * 1.25, 0, 1)[..., None] * .62
    out = al + g * (1 - al)
    rgb = (a[..., :3] * al + np.array(GLOW, np.float32) * g * (1 - al)) / np.maximum(out, 1e-4)
    return Image.fromarray(np.dstack([rgb, out * 255]).clip(0, 255).astype(np.uint8), 'RGBA'), W // 2, foot


def cortana(F, st, p, t, P, cam, tall=.66):
    """The small hologram over the little projector on Musk's left palm: (metres away, draw(im), what tells one drawing from the next)."""
    from PIL import Image, ImageDraw
    G, back = P.laid(p['who'], p['f'], p['view']), p['view'] == 'back'
    X, Y = p['X'] + G['handL'][0] / p['m'], p['Y'] - G['handL'][1] / p['m']
    k = G['k'] / p['m']
    r, L = B.hand_r(F.cast[p['who']]) * k, 0. if back else _laugh(t)
    bob = .008 * np.sin(2 * np.pi * t / 1.6)

    def draw(im):
        x, y = cam.P(X, Y)
        m = k * cam.S(1.)                                                                                    # dots to a metre
        top = y - r * cam.S(1.) * .80                                                                        # the top of his palm
        n = 3
        w, h = int(.40 * m), int(.24 * m)
        big = Image.new('RGBA', (w * n, h * n), (0, 0, 0, 0))
        d, q = ImageDraw.Draw(big), lambda a, b: (w * n / 2 + a * m * n, h * n * .90 - b * m * n)              # noqa: E731
        d.polygon([q(-.030, .03), q(.030, .03), q(.115, .20), q(-.115, .20)], fill=(*GLOW, 88))
        d.polygon([q(-.062, 0), q(.062, 0), q(.050, .032), q(-.050, .032)], fill=(70, 76, 94, 255), outline=(20, 22, 30, 255), width=max(1, int(.005 * m * n)))
        d.ellipse([*q(-.042, .040), *q(.042, .024)], fill=(196, 238, 255, 255))
        big = big.resize((w, h), Image.LANCZOS)
        im.paste(big.convert(im.mode), (int(round(x - w / 2)), int(round(top - h * .90))), big.getchannel('A'))
        s, cx, foot = _sprite(max(24, int(round(tall * m))), L, t, back)
        im.paste(s.convert(im.mode), (int(round(x)) - cx, int(round(top - (.085 + bob) * m)) - foot), s.getchannel('A'))
    return min(q['d'] for q in st['people']) - .25, draw, ('cortana', round(X, 3), round(Y, 3), round(L, 2), round(t, 2))
