"""MAP  blocks_uniforms: working clothes for the flat people (The Patriots 2 built again, 24 Dec 2026). Flat drawings, one colour a shape, front, side and back, on any build.

  In a people file, one line:   flat: WORDS
    paramedic ................ bottle-green shirt tucked in, epaulettes, chest pockets, black belt, cargo pockets (references/patriots-2-new/paramedics-1.jpg)
    scrubs R G B ............. V-neck scrubs with a chest pocket (doctor-1.jpg)
    tunic R G B .............. a nurse's tunic: open collar, white piping, zip, hip pockets, fob watch
    crew ..................... lifeboat crew: yellow jacket, red life jacket with black straps, white helmet with its chin strap (crew-1.jpg)
    lifejacket R G B ......... a foam life jacket over whatever coat the person's `outfit:` line gives (dinghy-1.jpg)
    smart R G B, square ...... over a suit (`outfit: suit`): the tie woven with small dots of that colour; square: a white pocket square; pin: an enamel pin of Pikachu's face on the other breast (blocks_wear.pin_face) (the King, Christmas Preach)
    labcoat [R G B] .......... a white lab coat, open; `footman`: a royal footman's everyday uniform under it (scarlet waistcoat edged in gold, black tailcoat, black tie: references/garments/christmas-preach/);
                               else the person's own shirt and tie, or jumper, shows. Swings with the legs, holds in a rope pull and off the ground
    overcoat R G B ........... a long open winter coat over their jumper or shirt; scarf R G B
    puffer R G B ............. a padded coat; scarf R G B
    polo R G B, badge R G B .. a shop's polo, collar and name badge in the second colour
    coat | hoodie ............ a zipped coat with pockets and a hood, a hoodie with its pouch and strings
    polo ..., plain, shades .. the same polo with no badge (off duty); shades: sunglasses pushed up on the head; belt [R G B]: a leather belt with a buckle, tan unless a colour is given; from the front, turned in and from behind, not side on (Keyboard Karen)
    press R G B .............. a conflict reporter's body armour with PRESS on chest and back, and the helmet to match, over the person's own jumper or shirt; `no helmet` (Keyboard Karen: references/keyboard-karen/press)
    then, after commas: stethoscope, lanyard, hood, no helmet
  dress_as(s, line) .......... puts it on a CAST entry (blocks_people calls it)
    oxygen ................... an oxygen mask over nose and mouth with its strap round the head, its tube going down to the chest (oxygen-mask-1, -2.jpg); as a line of its own (`flat: oxygen`) it goes over
                               whatever the person wears already, a balaclava too. The leads and the rest of the tube: the trolley's own `leads` and `tube` (places_medical)
"""
import re

import numpy as np

import blocks_body as B
import blocks_flat as FL
import blocks_shapes  # noqa: F401  (the plain garments these go over)
import blocks_wear as W
from blocks_dd_b import On, cuff

dk = B.dk
INK_ = FL.INK
BLACK, SILVER, WHITE = (34, 34, 40), (196, 202, 206), (244, 244, 240)
for _n, _of in (('tucked_tee', 'plain_tee'), ('tucked_jumper', 'plain_jumper')):          # a shirt tucked in: it ends at the belt
    B.WEAR[_n] = dict(B.WEAR[_of], hem=-.034)
    W.DESIGN[_n] = W.DESIGN[_of]
    FL.GARB[_n] = FL.GARB[_of]
_mir = lambda p: [(-x, y) for x, y in p]                                                   # noqa: E731
_skin = lambda s: tuple((s.get('tint') or {}).get('skin', s.get('skin', B.SK)))            # noqa: E731


def _both(o, p, col, w=.9, **k):
    o.piece(p, col, w, **k)
    o.piece(_mir(p), col, w, **k)


def _put(S, G, p, col, w=.9, line=None):
    S.shape(S.poly(FL.body(G, np.asarray(p, float) * [{'front': 1, 'right': 1, 'left': -1, 'back': -1}[G['view']], 1])), col, w)


# ------------------------------------------------------------------------------------------------ on the chest
def _paint(S, G, m):
    o, s = On(S, G, m), G['s']
    u = s['uni']
    {'paramedic': _paramedic, 'scrubs': _scrubs, 'tunic': _tunic, 'crew': _crew_front, 'coat': _coat, 'hoodie': _hoodie, 'polo': _polo, 'puffer': _puffer, 'press': _press}[u['kind']](o, s, u, FL._neck_w(G))
    if u.get('jacket'):
        _life(o, s, u['jacket'], FL._neck_w(G), u['kind'] != 'crew')


def _belt(o, y0=.010, y1=-.050):
    o.piece([(-.5, y0), (.5, y0), (.5, y1), (-.5, y1)], BLACK, .8)
    if o.v == 'front':
        o.piece([(-.024, y0 - .006), (.024, y0 - .006), (.024, y1 + .006), (-.024, y1 + .006)], SILVER, .7)


def _paramedic(o, s, u, n):
    top = s['top']
    if o.v == 'front':
        o.piece([(-n * .72, .53), (n * .72, .53), (0, .425)], _skin(s), .8)
        o.line([(0, .425), (.002, .2), (0, .0)], .75)
        for y in (.36, .28, .20, .12):
            o.ball(.0, y, .0055, dk(top, .7), .5)
        for sg in (1, -1):
            x = sg * o.w(.33) * .43
            o.piece([(x - .036, .345), (x + .036, .345), (x + .036, .262), (x, .254), (x - .036, .262)], dk(top, 1.12), .8)
            o.piece([(x - .039, .352), (x + .039, .352), (x + .037, .326), (x, .317), (x - .037, .326)], dk(top, 1.12), .8)
    elif o.side:
        x = o.f(.33) - .045
        o.piece([(x - .02, .350), (x + .035, .350), (x + .035, .255), (x - .02, .262)], dk(top, 1.12), .75)
    else:
        o.line([(-o.w(.40) * .8, .395), (0, .385), (o.w(.40) * .8, .395)], .7)
    _belt(o)


def _vee(o, s, n, deep, band):
    if o.v == 'front':
        o.piece([(-n * .98, .53), (n * .98, .53), (0, deep)], _skin(s), 0)
        for sg in (1, -1):
            o.strap([(sg * (n * .98 + .004), .53), (sg * -.004, deep - .004)], .0085, band, .8)


def _scrubs(o, s, u, n):
    top = s['top']
    _vee(o, s, n, .392, dk(top, .9))
    if o.v == 'front':
        x = o.w(.3) * .50
        o.piece([(x - .040, .318), (x + .040, .318), (x + .040, .230), (x - .040, .230)], dk(top, 1.05), .75)
        o.line([(x - .040, .304), (x + .040, .304)], .5)
        for sg in (1, -1):
            o.line([(sg * o.w(-.03) * .93, .0), (sg * o.w(-.03) * .90, -.066)], .6)
    elif o.v == 'back':
        o.line([(-.17, .405), (0, .392), (.17, .405)], .7)


def _tunic(o, s, u, n):
    top = s['top']
    if o.v == 'front':
        o.piece([(-n * .80, .53), (n * .80, .53), (0, .420)], _skin(s), .8)
        o.line([(0, .42), (.002, .2), (0, -.07)], .75)
        for sg in (1, -1):
            x = sg * o.w(.02) * .52
            o.piece([(x - .046, .052), (x + .046, .052), (x + .046, -.045), (x - .046, -.045)], top, .7)
            o.piece([(x - .046, .052), (x + .046, .052), (x + .046, .038), (x - .046, .038)], WHITE, .6)
        x = -o.w(.33) * .48                                                   # the fob watch, pinned upside down on her chest
        o.piece([(x - .009, .345), (x + .009, .345), (x + .007, .312), (x - .007, .312)], SILVER, .6)
        o.ball(x, .298, .0165, SILVER, .7)
        o.ball(x, .298, .0105, WHITE, .4)
    elif o.side:
        x = o.f(.02) - .055
        o.piece([(x - .03, .052), (x + .03, .052), (x + .03, .038), (x - .03, .038)], WHITE, .6)
    else:
        o.line([(-.17, .405), (0, .392), (.17, .405)], .7)
        o.strap([(-.06, .12), (.06, .12)], .012, top, .7)


def _crew_front(o, s, u, n):
    if o.v == 'front':
        o.line([(0, .47), (.002, .2), (0, -.07)], .8)
    for y in (.005,):
        o.piece([(-.5, y + .012), (.5, y + .012), (.5, y - .012), (-.5, y - .012)], SILVER, .6)


def _coat(o, s, u, n):
    top = s['top']
    if o.v == 'front':
        o.line([(0, .47), (.003, .2), (0, -.07)], .9)
        for sg in (1, -1):
            o.line([(sg * o.w(.1) * .72, .105), (sg * o.w(.1) * .46, .035)], .8)
    elif o.side:
        o.line([(o.f(.08) - .025, .105), (o.f(.03) - .075, .035)], .8)
    o.piece([(-.5, -.040), (.5, -.040), (.5, -.12), (-.5, -.12)], dk(top, .86), .7)


def _hoodie(o, s, u, n):
    top = s['top']
    if o.v == 'front':
        a = o.w(.05) * .62
        o.piece([(-a * .66, .125), (a * .66, .125), (a, .035), (a, -.030), (-a, -.030), (-a, .035)], dk(top, .94), .8)
        for sg in (1, -1):
            o.line([(sg * .026, .455), (sg * .030, .40), (sg * .027, .345)], 1.1, WHITE)
    o.piece([(-.5, -.040), (.5, -.040), (.5, -.12), (-.5, -.12)], dk(top, .86), .7)


def _life(o, s, c, n, foam):
    """A life jacket: two front panels, a yoke behind, black straps. foam: the thick square kind, longer; else the crew's, shaped at the waist."""
    lo = .085 if foam else .130
    hi, d = .474, dk(c, .86)
    w = o.w
    if o.v == 'front':
        q = [(n * .95, .53), (n + .042, .505), (w(.45) * .80, hi - .010), (w(.38) * .70, .36), (w(.3) * .76, .25), (w(.2) * .82, lo + .012), (w(.2) * .80, lo), (.010, lo), (.010, .355), (n * .62, .43)]
        _both(o, q, c, 1, round_=False)
        if foam:
            for sg in (1, -1):
                o.line([(sg * .018, .265), (sg * w(.27) * .78, .265)], .7)
        else:
            for sg in (1, -1):
                o.piece([(sg * w(.36) * .22, .372), (sg * w(.36) * .66, .372), (sg * w(.36) * .66, .350), (sg * w(.36) * .22, .350)], SILVER, .6)
        for y in ((.335, .165) if foam else (.205,)):
            e = w(y) * (.80 if y > .3 else 1.02)
            o.strap([(-e, y), (e, y)], .0115, BLACK, .7)
            o.piece([(-.026, y + .017), (.026, y + .017), (.026, y - .017), (-.026, y - .017)], SILVER if not foam else (58, 58, 64), .7)
    elif o.side:
        f, b = o.f, o.b
        o.piece([(f(.45) * .1, .52), (f(.455) + .05, .485), (.5, .40), (.5, lo), (f(.15) - .10, lo), (f(.3) - .115, .30), (f(.4) - .11, .42)], c, 1)
        o.piece([(-.5, .52), (-b(.45) * .2, .52), (-b(.4) * .25, .40), (-b(.3) * .42, .26), (-b(.2) * .42, lo + .03), (-.5, lo + .03)], c, 1)
        for y in ((.335, .165) if foam else (.205,)):
            o.strap([(-.5, y), (.5, y)], .0115, BLACK, .7)
    else:
        o.piece([(-n - .03, .53), (n + .03, .53), (w(.45) * .80, hi), (w(.36) * .74, .34), (w(.24) * .78, .22), (w(.2) * .78, lo + .02), (-w(.2) * .78, lo + .02), (-w(.24) * .78, .22), (-w(.36) * .74, .34), (-w(.45) * .80, hi)], c, 1)
        if not foam:
            o.piece([(-.075, .372), (.075, .372), (.075, .350), (-.075, .350)], SILVER, .6)
        o.piece([(-.030, .505), (.030, .505), (.024, .470), (-.024, .470)], d, .7)
        for y in ((.335, .165) if foam else (.205,)):
            e = w(y) * (.80 if y > .3 else 1.02)
            o.strap([(-e, y), (e, y)], .0115, BLACK, .7)


# ------------------------------------------------------------------------------------------------ at the neck, on the sleeves and legs
def _collar(S, G):
    s = G['s']
    if G['side'] and G.get('torso') is not None:                               # from the side the plain garment draws the body itself: what is on it goes on after
        _paint_all(S, G, G['torso'])
        for e in S.edge(G['torso']):
            S.stroke(e, 1, closed=True)
    u, n, top, v = s['uni'], FL._neck_w(G), s['top'], G['view']
    k = u['kind']
    if k in ('paramedic', 'tunic'):
        c = dk(top, 1.12) if k == 'paramedic' else WHITE
        if v == 'front':
            for sg in (1, -1):
                _put(S, G, [(sg * (n * .30), .452), (sg * (n * .98), .528), (sg * (n + .024), .500), (sg * (n + .010), .448), (sg * (n * .62), .418)], c, .85)
        elif G['side']:
            _put(S, G, [(-.094, .478), (-.082, .522), (.020, .512), (.072, .478), (.088, .440), (.052, .436), (-.010, .470)], c, .85)
        else:
            _put(S, G, [(-n - .026, .486), (-n - .004, .524), (n + .004, .524), (n + .026, .486), (0, .474)], c, .85)
    elif k == 'scrubs':
        c = dk(top, .9)
        if G['side']:
            _put(S, G, [(-.092, .482), (-.084, .508), (.010, .496), (.074, .455), (.084, .436), (.062, .432), (.0, .476)], c, .8)
        elif v == 'back':
            _put(S, G, [(-n - .018, .496), (-n - .002, .514), (0, .500), (n + .002, .514), (n + .018, .496), (0, .482)], c, .8)
    else:                                                                       # a coat's own collar, stood up; a hood lies round it
        c = dk(top, .9)
        if u.get('hood') or k == 'hoodie':
            if v == 'front':
                for sg in (1, -1):
                    _put(S, G, [(sg * n * .30, .438), (sg * n * .96, .535), (sg * (n + .040), .520), (sg * (n + .052), .478), (sg * (n * .8), .440)], c, .9)
            elif G['side']:
                _put(S, G, [(.070, .444), (.056, .492), (-.020, .528), (-.090, .530), (-.150, .492), (-.158, .430), (-.118, .404), (-.040, .448)], c, .9)
            else:
                _put(S, G, FL._curve([(-n - .046, .500), (-n * .8, .534), (n * .8, .534), (n + .046, .500), (n + .020, .420), (0, .368), (-n - .020, .420)]) if hasattr(FL, '_curve') else
                     [(-n - .046, .500), (-n * .8, .534), (n * .8, .534), (n + .046, .500), (n + .020, .420), (0, .368), (-n - .020, .420)], c, .9)
        else:
            from blocks_dd_b import stand
            stand(S, G, c, .532, .470, 1.24)
    if u.get('jacket') and v != 'back' and not G['side']:                        # the life jacket's own collar, over the coat's
        for sg in (1, -1):
            _put(S, G, [(sg * n * .60, .432), (sg * (n * .96), .518), (sg * (n + .044), .507), (sg * (n + .040), .462), (sg * (n * .72), .404)], u['jacket'], .9)


def _arm(S, G, sd, path, rr, m):
    s = G['s']
    u = s['uni']
    if u['kind'] == 'crew':
        cuff(S, G, path, rr, m, -.075, -.045, SILVER, .6)
    elif u['kind'] == 'tunic' and s.get('short'):
        L = np.linalg.norm(np.diff(path, axis=0), axis=1).sum() / G['k']
        e = s['uarm'] * s['short']
        if e < L:
            cuff(S, G, path, rr, m, e - .014, e, WHITE, .6)


def _leg(S, G, sd, path, rr, m):
    if G['s']['uni']['kind'] in ('paramedic',):
        FL._cargo(S, G, sd, path, rr, m)


CLEAR, STRAP = (196, 218, 216), (64, 116, 176)


def _oxygen(S, G):
    """A clear oxygen mask: a soft cone from the bridge of the nose to the chin, a ridge, two rows of holes, its strap over the ears and the tube off its front."""
    import blocks_poses as PO
    from blocks_dd_b import _curve
    q = PO.spots(G)
    at, y1 = q['at'], B.face_of(G['s']).y1
    P = lambda pts, closed=True: [at(x, y) for x, y in _curve(pts, closed)]                       # noqa: E731
    c0, u = np.array(FL.body(G, [(0, .30)])[0]), q['u']
    if G['side']:
        S.line(P([(66, y1 - 92), (20, y1 - 112), (-60, y1 - 128), (-128, y1 - 140)], False), 4.4, INK_)
        S.line(P([(66, y1 - 92), (20, y1 - 112), (-60, y1 - 128), (-128, y1 - 140)], False), 2.8, STRAP)
        tip = np.array(at(168, y1 - 62))
        chest = np.array(FL.body(G, [(-.045, .37)])[0])
        mid = (tip + chest) / 2 + np.array(at(196, y1 + 10)) - np.array(at(120, y1 - 20))
        t = np.linspace(0, 1, 24)[:, None]
        tube = (1 - t) ** 2 * tip + 2 * t * (1 - t) * mid + t ** 2 * chest
        S.line(tube, 5., INK_)
        S.line(tube, 3.2, CLEAR)
        S.shape(S.poly(P([(92, y1 - 150), (120, y1 - 138), (150, y1 - 92), (156, y1 - 58), (134, y1 - 18), (92, y1 + 8), (66, y1 - 4), (58, y1 - 60), (66, y1 - 112)])), CLEAR, 1)
        S.shape(S.poly([at(150, y1 - 78), at(172, y1 - 76), at(174, y1 - 50), at(150, y1 - 44)]), (232, 240, 240), .9)
        S.line(P([(84, y1 - 138), (76, y1 - 90), (74, y1 - 40), (84, y1 - 2)], False), .8)
        for x, y in ((112, y1 - 84), (118, y1 - 68), (112, y1 - 52)):
            S.shape(S.poly([at(x + 5 * np.cos(g), y + 5 * np.sin(g)) for g in np.linspace(0, 6.28, 14)]), dk(CLEAR, .72), .5)
        S.shape(S.poly([at(60, y1 - 104), at(82, y1 - 104), at(82, y1 - 78), at(60, y1 - 78)]), (232, 240, 240), .8)
    elif G['view'] == 'front':
        for sg in (1, -1):
            S.line(P([(sg * 58, y1 - 84), (sg * 100, y1 - 104), (sg * 126, y1 - 122)], False), 4.4, INK_)
            S.line(P([(sg * 58, y1 - 84), (sg * 100, y1 - 104), (sg * 126, y1 - 122)], False), 2.8, STRAP)
        S.shape(S.poly(P([(0, y1 - 150), (26, y1 - 136), (58, y1 - 84), (56, y1 - 30), (28, y1 + 2), (0, y1 + 8), (-28, y1 + 2), (-56, y1 - 30), (-58, y1 - 84), (-26, y1 - 136)])), CLEAR, 1)
        S.line(P([(-40, y1 - 84), (-20, y1 - 116), (0, y1 - 124), (20, y1 - 116), (40, y1 - 84)], False), .8)
        for sg in (1, -1):
            for y in (y1 - 78, y1 - 62, y1 - 46):
                S.shape(S.poly([at(sg * 36 + 5 * np.cos(g), y + 5 * np.sin(g)) for g in np.linspace(0, 6.28, 14)]), dk(CLEAR, .72), .5)
        tip, chest = np.array(at(0, y1 - 40)), c0 + np.array([.10 * G['k'], -.02 * G['k']])
        t = np.linspace(0, 1, 24)[:, None]
        tube = (1 - t) ** 2 * tip + 2 * t * (1 - t) * (tip + np.array([.0, -.16 * G['k']])) + t ** 2 * chest
        S.line(tube, 5., INK_)
        S.line(tube, 3.2, CLEAR)
        S.shape(S.poly([at(16 * np.cos(g), y1 - 44 + 16 * np.sin(g)) for g in np.linspace(0, 6.28, 24)]), (232, 240, 240), .9)


def _with_oxygen(old):
    def go(S, G):
        if old:
            old(S, G)
        _oxygen(S, G)
    return go


def _over(S, G):
    """What lies over everything: epaulettes, stethoscope, lanyard, helmet, mask."""
    s = G['s']
    u, n, v = s['uni'], FL._neck_w(G), G['view']
    if u['kind'] == 'paramedic' and not G['side']:
        for sd in 'LR':
            a = FL.body(G, [(0, .476)])[0]
            sh = G['sh' + sd]
            sg = 1 if sh[0] > a[0] else -1
            k = G['k']
            p, q = a + np.array([sg * (n + .040) * k, -.002 * k]), sh + np.array([-sg * .020 * k, .046 * k])
            d = B.unit(q - p)
            e = np.array([-d[1], d[0]]) * .0165 * k
            S.shape(S.poly([p + e, q + e, q - e, p - e]), dk(s['top'], .72), .8)
            for f in (.55, .75):
                c = p + (q - p) * f
                S.line([c + e * .7, c - e * .7], .9, WHITE)
    if G.get('sat', 0) > 1:
        return
    if u.get('stethoscope'):
        _steth(S, G, n)
    if u.get('helmet') == 'press':
        _ballistic(S, G, u['armour'])
    elif u.get('helmet'):
        _helmet(S, G)
    if u.get('shades'):
        _shades(S, G)


def _tube(S, G, p, r, col, w=.7):
    from blocks_dd_b import _curve, _ribbon
    sg = {'front': 1, 'right': 1, 'left': -1, 'back': -1}[G['view']]
    S.shape(S.poly(FL.body(G, _ribbon(_curve(p, False), r) * [sg, 1])), col, w)


def _dot(S, G, x, y, r, col, w=.7):
    t = np.linspace(0, 2 * np.pi, 30)[:-1]
    _put(S, G, np.c_[x + r * np.cos(t), y + r * np.sin(t)], col, w)


STETH = (44, 54, 100)


def _steth(S, G, n):
    f = lambda y: FL._w(G, y)[1]                                                # noqa: E731
    if G['view'] == 'front':
        _tube(S, G, [(n + .002, .512), (n + .026, .46), (n + .030, .38), (n + .014, .285)], .0075, STETH)
        _dot(S, G, n + .012, .268, .021, SILVER)
        _dot(S, G, n + .012, .268, .012, (226, 230, 232), .5)
        _tube(S, G, [(-n - .002, .512), (-n - .026, .46), (-n - .030, .40), (-n - .024, .345)], .0075, STETH)
        for dx in (-.016, .016):
            _tube(S, G, [(-n - .024, .350), (-n - .024 + dx, .32), (-n - .024 + dx * 1.1, .275)], .0042, SILVER, .6)
            _dot(S, G, -n - .024 + dx * 1.1, .270, .0075, STETH, .6)
    elif G['side']:
        _tube(S, G, [(-.070, .512), (.0, .500), (f(.44) - .020, .452), (f(.38) - .018, .37), (f(.3) - .028, .290)], .0075, STETH)
        _dot(S, G, f(.27) - .030, .272, .018, SILVER)
    else:
        _tube(S, G, [(-n - .012, .500), (-n * .6, .482), (0, .476), (n * .6, .482), (n + .012, .500)], .0085, STETH)


def _lanyard(o, s, n):
    c = (40, 92, 160)
    if o.v == 'front':
        for sg in (1, -1):
            o.strap([(sg * n * .94, .50), (sg * n * .60, .36), (sg * .006, .190)], .0048, c, .6)
        o.piece([(-.030, .190), (.030, .190), (.030, .108), (-.030, .108)], WHITE, .8)
        o.piece([(-.030, .190), (.030, .190), (.030, .172), (-.030, .172)], c, .5)
        o.piece([(-.020, .160), (.004, .160), (.004, .126), (-.020, .126)], (188, 178, 168), .5)
        for y in (.152, .140):
            o.line([(.010, y), (.024, y)], .5)
    elif o.side:
        x = o.f(.2)
        o.strap([(o.f(.44) - .03, .47), (x - .010, .19)], .0048, c, .6)
        o.piece([(x - .020, .190), (x + .004, .190), (x + .004, .108), (x - .020, .108)], WHITE, .8)


def _helmet(S, G):
    """A white lifeboat helmet over the ears, open at the face, with its chin strap."""
    import blocks_poses as PO
    from blocks_dd_b import _curve
    q = PO.spots(G)
    F = B.face_of(G['s'])
    at, y0, y1 = q['at'], F.y0, F.y1
    h = lambda P: S.poly([at(x, y) for x, y in _curve(P)])                       # noqa: E731
    H = y1 - y0
    if G['side']:
        S.line([at(-30, y1 - 92), at(40, y1 + 2)], 2.2, BLACK)
        P = [(96, y1 - .60 * H), (132, y1 - .66 * H), (132, y1 - .86 * H), (76, y0 - 16), (-24, y0 - 34), (-112, y0 - 10), (-162, y1 - .64 * H), (-160, y1 - .38 * H), (-126, y1 - .19 * H), (-56, y1 - .16 * H), (-4, y1 - .22 * H), (18, y1 - .42 * H), (50, y1 - .56 * H)]
        S.shape(h(P), WHITE, 1)
        S.line([at(x, y) for x, y in _curve([(-159, y1 - .52 * H), (-50, y1 - .62 * H), (52, y1 - .72 * H), (131, y1 - .77 * H)], False)], .7)
    elif G['view'] == 'front':
        for sg in (1, -1):
            S.line([at(sg * 118, y1 - .24 * H), at(sg * 96, y1 - 34), at(sg * 40, y1 + 4)], 2.2, BLACK)
        P = [(-112, y1 - .20 * H), (-146, y1 - .20 * H), (-156, y1 - .45 * H), (-143, y1 - .80 * H), (-84, y0 - 14), (0, y0 - 32), (84, y0 - 14), (143, y1 - .80 * H), (156, y1 - .45 * H), (146, y1 - .20 * H), (112, y1 - .20 * H), (114, y1 - .45 * H), (92, y1 - .62 * H), (0, y1 - .665 * H), (-92, y1 - .62 * H), (-114, y1 - .45 * H)]
        S.shape(h(P), WHITE, 1)
        S.line([at(x, y) for x, y in _curve([(-148, y1 - .76 * H), (0, y1 - .80 * H), (148, y1 - .76 * H)], False)], .7)
    else:
        P = [(-122, y1 - .17 * H), (-150, y1 - .45 * H), (-143, y1 - .80 * H), (-84, y0 - 14), (0, y0 - 32), (84, y0 - 14), (143, y1 - .80 * H), (150, y1 - .45 * H), (122, y1 - .17 * H), (0, y1 - .13 * H)]
        S.shape(h(P), WHITE, 1)
        S.line([at(x, y) for x, y in _curve([(-156, y1 - .50 * H), (0, y1 - .56 * H), (156, y1 - .50 * H)], False)], .7)


def letters(S, word, at, width, col, clip=None):
    """A word in plain capitals laid on cloth or a helmet, no pen line round it. at(x, y): where a point lands on the sheet; x and y in the word's own box, x -.5 to .5 of `width`, y up from its middle, the same unit."""
    import os

    import cv2
    from PIL import Image, ImageDraw, ImageFont
    f = ImageFont.truetype(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts', 'DejaVuSans-Bold.ttf'), 200)
    x0, y0, x1, y1 = f.getbbox(word)
    im = Image.new('L', (x1 - x0 + 20, y1 - y0 + 20))
    ImageDraw.Draw(im).text((10 - x0, 10 - y0), word, font=f, fill=255)
    cs, _ = cv2.findContours((np.asarray(im) > 127).astype(np.uint8), cv2.RETR_CCOMP, cv2.CHAIN_APPROX_TC89_L1)
    k = width / (x1 - x0)
    m = None
    for c in cs:                                                               # the holes of P and R: left out where an odd number of outlines lie over them
        c = c[:, 0, :].astype(float)
        q = S.poly(np.array([at(*q) for q in np.c_[(c[:, 0] - im.width / 2) * k, (im.height / 2 - c[:, 1]) * k]]))
        m = q if m is None else m ^ q
    S.fill(m if clip is None else m & clip, col)


def _press(o, s, u, n):
    """Body armour over a shirt: wide shoulder pads, a round neck, PRESS high on the chest, rows of webbing, a belt of it round the sides."""
    c = u['armour']
    d, w, lo = dk(c, .74), o.w, .030
    if o.side:
        f, b = o.f, o.b
        o.piece([(-b(.45) * .45, .535), (f(.45) * .55, .525), (f(.42) + .05, .440), (.5, .40), (.5, lo), (-.5, lo), (-.5, .42), (-b(.42) - .02, .47)], c, 1)
        o.piece([(-.045, .60), (.050, .60), (.052, .36), (.030, .285), (-.030, .285), (-.056, .36)], tuple(s['top']), .9)      # the arm hole: his shirt shows round the shoulder
        o.piece([(-.5, .235), (.5, .235), (.5, .085), (-.5, .085)], d, .8)
        for y in (.185, .135):
            o.line([(-.5, y), (.5, y)], .7)
        return
    back = o.v == 'back'
    neck = [(n * .62, .468), (0, .456)] if back else [(n * .74, .455), (n * .40, .420), (0, .408)]
    half = [(n * 1.02, .54), (n + .066, .515), (w(.44) * .74, .43), (w(.36) * .74, .36), (w(.30) * .84, .30), (w(.24) * 1.1, .262), (w(.1) * 1.2, lo)]
    turn = 0. if back else float(o.G.get('turned') or 0)                       # turned in, the arm hole on the far side goes round out of sight: the edge there runs down in one easy curve (it stood out in a step at the webbing: 29 Dec)
    far = [(n * 1.02, .54), (n + .066, .515), (w(.44) * .80, .44), (w(.38) * .82, .38), (w(.32) * .82, .32), (w(.27) * .825, .27), (w(.21) * .86, .21), (w(.15) * .92, .15), (w(.09) * .98, .09), (w(.03) * 1.04, lo)]
    L, R = (far if turn < 0 else half), (far if turn > 0 else half)
    o.piece([(-x, y) for x, y in L[::-1]] + [(-x, y) for x, y in neck[:-1]] + neck[::-1] + R, c, 1)
    for sg in (1, -1):                                                        # the pads on the shoulders
        o.piece([(sg * n * 1.0, .545), (sg * (n + .070), .52), (sg * (n + .062), .455), (sg * (n + .004), .455)], d, .8)
    end = lambda sg, y: sg * (float(np.interp(-y, [-q[1] for q in far], [q[0] for q in far])) if turn * sg > 0 else .5)      # the webbing ends where the vest does  # noqa: E731
    for y in (.232, .172, .112):
        o.piece([(end(-1, y + .013), y + .013), (end(1, y + .013), y + .013), (end(1, y - .013), y - .013), (end(-1, y - .013), y - .013)], d, .7)
    if back:
        letters(o.S, 'PRESS', lambda x, y: o.at([(-x, .335 + y)])[0], .215, WHITE, o.m)
    else:
        d_ = float(o.G.get('turned') or 0)                                   # turned in, the word goes round with the chest and stays whole on it (its last letter ran off the far edge: 29 Dec)
        letters(o.S, 'PRESS', lambda x, y: o.at([(x * (1. if not d_ else .80) - d_ * .030, .335 + y)])[0], .215, WHITE, o.m)


def _ballistic(S, G, c):
    """A reporter's helmet: a round shell down over the ears, its rim turned out a little, PRESS on the front, a black strap under the chin."""
    import blocks_poses as PO
    from blocks_dd_b import _curve
    q = PO.spots(G)
    F = B.face_of(G['s'])
    at, y0, y1 = q['at'], F.y0, F.y1
    H, d = y1 - y0, dk(c, .74)
    h = lambda P: S.poly([at(x, y) for x, y in _curve(P)])                       # noqa: E731
    if G['side']:
        S.line([at(-52, y1 - .44 * H), at(-14, y1 - 60), at(40, y1 + 3)], 2.4, BLACK)
        S.line([at(-96, y1 - .40 * H), at(-14, y1 - 60)], 2.4, BLACK)
        P = [(140, y1 - .70 * H), (146, y1 - .735 * H), (128, y1 - .84 * H), (80, y0 - 14), (-20, y0 - 36), (-116, y0 - 14), (-172, y1 - .72 * H), (-184, y1 - .44 * H), (-176, y1 - .385 * H), (-110, y1 - .36 * H), (-40, y1 - .39 * H), (0, y1 - .52 * H), (40, y1 - .66 * H)]
        S.shape(h(P), c, 1)
        S.line([at(x, y) for x, y in _curve([(-180, y1 - .47 * H), (-104, y1 - .43 * H), (-50, y1 - .46 * H), (-12, y1 - .58 * H), (36, y1 - .72 * H), (138, y1 - .765 * H)], False)], .7)
    elif G['view'] == 'front':
        d_, inn = float(G.get('turned') or 0), G.get('inward')                   # turned in, shell, rim, letters and strap go round with the head; the near flap comes forward over the ear (it stayed facing front: 29 Dec)
        on = G.get('on_face') or (lambda x, y: np.stack([x, y], 1))
        for sg in (1, -1):                                                        # each side goes down in front of the ear and away under the jaw, ending ON the jaw's own line; the two meet under the chin, out of sight. Until 30 Dec both ran on
            y = np.linspace(y1 - .42 * H, y1 - 2, 60); jaw = on(sg * F.hw(y), y)    # over the chin and stopped short of each other, the near one off the jaw onto the neck, and they stayed put while the chin nodded (Sam: "Check helmet strap")
            if d_ and inn and sg != d_:                                            # turned in, the near one: in front of the ear, a little forward as it goes down
                v = np.linspace(0, 1, 60); P = np.stack([d_ * (-80. + 16. * v ** 1.6), y], 1); P[:, 1] += (on(d_ * -60. + 0 * y, y)[:, 1] - y) * v
            else:                                                                 # the far one, or both from the front: just inside the edge of the face, out to it as the jaw turns under
                P = on(sg * F.hw(y) * ((.93 if not d_ else .86) + (.07 if not d_ else .14) * np.clip((y - y[0]) / (.26 * H), 0, 1) ** 2), y)
            past = np.nonzero((P[:, 0] - jaw[:, 0]) * sg >= -.6)[0]; n = (past[past > 4][:1].tolist() or [60])[0] + 1
            S.line([at(p, q) for p, q in P[:n]], 2.4, BLACK)
        if not d_:
            out, rim = [(-122, .385), (-160, .40), (-164, .52), (-150, .82)], [(122, .385), (116, .56), (88, .69), (0, .72), (-88, .69), (-116, .56)]
            far, band = [(150, .82), (164, .52), (160, .40)], [(-158, .45), (-132, .60), (-96, .74), (0, .77), (96, .74), (132, .60), (158, .45)]
        else:                                                                  # its near flap comes down over the whole ear and the hair behind it (a dark scrap of hair showed under it: 30 Dec)
            out, rim = [(-86, .340), (-120, .280), (-153, .312), (-171, .50), (-156, .82)], [(120, .40), (118, .56), (102, .69), (36, .72), (-44, .69), (-80, .56)]
            far, band = [(142, .82), (154, .54), (148, .415)], [(-163, .44), (-100, .60), (-56, .74), (36, .77), (112, .74), (133, .60), (150, .47)]
        f = lambda Q: [((d_ or 1.) * x, y1 - v * H) for x, v in Q]                    # noqa: E731
        P = f(out) + [((d_ or 1.) * x, y) for x, y in ((-92, y0 - 20), (0, y0 - 38), (92, y0 - 20))] + f(far) + f(rim)
        S.shape(h(P), c, 1)
        S.line([at(x, y) for x, y in _curve(f(band), False)], .7)
        letters(S, 'PRESS', lambda x, y: at(d_ * (40 - .0011 * (x * d_ - 40) ** 2 * (x * d_ > 0)) + x * (1. if not d_ else .92), y1 - .925 * H - y), 150, WHITE)
    else:
        P = [(-150, y1 - .37 * H), (-164, y1 - .45 * H), (-150, y1 - .82 * H), (-92, y0 - 20), (0, y0 - 38), (92, y0 - 20), (150, y1 - .82 * H), (164, y1 - .45 * H), (150, y1 - .37 * H), (0, y1 - .33 * H)]
        S.shape(h(P), c, 1)
        S.line([at(x, y) for x, y in _curve([(-162, y1 - .43 * H), (0, y1 - .39 * H), (162, y1 - .43 * H)], False)], .7)
        letters(S, 'PRESS', lambda x, y: at(x, y1 - .80 * H - y), 150, WHITE)


def _shades(S, G):
    """Sunglasses pushed up on the head, the way they are worn: one frame lying across the front of the hair, its lower rims just at the hairline (higher, it perched on the crown: Sam, 29 Dec, "a bit too high on head"),
    its arms running back over the hair to the tops of the ears. Turned in, they go round with the head, the far lens narrower, and BOTH arms show: the near one whole, the far one down the far edge of the hair
    (Sam, 29 Dec: "no opposite strap is visible at 3/4"). Before that they were two loose discs over the forehead, still facing front on a turned head."""
    import blocks_face as BF
    import blocks_poses as PO
    from blocks_dd_b import _curve
    if G['view'] == 'back':
        return
    q = PO.spots(G)
    F = B.face_of(G['s'])
    at, top, ear = q['at'], F.y0 + 18., float((F.P.get('ear') or {}).get('y', 20))      # top: the height of the frame's own middle line
    c, g = (46, 38, 42), (92, 78, 84)

    def arm(P, w):                                                              # a flat strip with the pen line round it
        P = np.array(_curve(P, False), float)
        n = np.gradient(P, axis=0)
        n = np.c_[-n[:, 1], n[:, 0]] / (np.hypot(*n.T) + 1e-9)[:, None] * w / 2
        S.shape(S.poly([at(*p) for p in np.vstack([P + n, (P - n)[::-1]])]), c, .6)
    if G['side']:
        arm([(76, top + 0), (30, top + 26), (-12, ear - 46), (-24, ear - 34)], 7.)
        P = [(68, top - 22), (84, top - 20), (101, top + 6), (103, top + 20), (91, top + 20), (75, top + 2)]
        S.shape(S.poly([at(*p) for p in _curve(P)]), c, .9)
        return
    tin = G.get('turned') or 0
    d_, th = np.sign(tin), np.radians(27.)                                       # (blocks_face.TURNED)

    def go(x, y):                                                               # the frame is a shallow bow in front of the crown: turned in, it is that bow gone round with the head
        return (x, y) if not tin else (d_ * (170 * np.sin(np.arcsin(np.clip(x * d_ / 170, -1, 1)) + th) - 100 * np.sin(th)), y)
    e = float(F.hw(np.array([ear - 40.]))[0])
    edge = lambda x, y: float(G['inward'](x, y)) if G.get('inward') else x        # noqa: E731
    for sg in (1, -1):
        h_ = np.array(go(sg * 90, top + 6))
        if tin and sg == d_:                                                     # the far one: a short stretch down the far edge of the hair, gone round the head before it reaches the ear
            z = np.array([edge(sg * (e + 1), ear - 62), ear - 62])
            arm([h_, h_ * .5 + z * .5 + [sg * 5, -4], z], 6.)
        elif tin:                                                               # the near one: back over the hair on our side to the top of the ear
            z = np.array([edge(sg * (e - 6), ear - 40) + sg * (20 - BF.EAR_IN), ear - 42])      # the top of the ear, wherever the head's own drawing stands it
            arm([h_, h_ * .62 + z * .38 + [sg * 14, -8], h_ * .28 + z * .72 + [sg * 10, -4], z], 6.5)
        else:
            arm([h_, (sg * 107, top + 26), (sg * 119, top + 54), (sg * (e + 6), ear - 40)], 6.5)
    arm([go(-14, top - 6), go(0, top - 10), go(14, top - 6)], 6.)
    rim = [(9, -10), (18, -18), (48, -21), (78, -12), (94, 2), (92, 20), (76, 33), (48, 34), (22, 26), (11, 8)]
    m = np.mean(rim, 0)
    for sg in (1, -1):
        for k, col, w in ((1., c, .9), (.74, g, 0)):
            P = [go(sg * (m[0] + (x - m[0]) * k), top + m[1] + (y - m[1]) * k) for x, y in rim]
            S.shape(S.poly([at(*p) for p in _curve(P)]), col, w)


def _paint_all(S, G, m):
    _paint(S, G, m)
    if G['s']['uni'].get('lanyard'):
        _lanyard(On(S, G, m), G['s'], FL._neck_w(G))


FL.KIT['uniform'] = dict(paint=_paint_all, collar=_collar, arm=_arm, leg=_leg, over=_over)
FL.KIT['press'] = dict(FL.KIT['uniform'], own=True, rows=True, collar=lambda S, G: _press_collar(S, G))
FL.KIT['puffer'] = dict(paint=_paint_all, collar=lambda S, G: (_collar(S, G), G['s']['uni'].get('scarf') and _scarf(S, G, G['s']['uni']['scarf'])), arm=lambda *a: _puffer_arm(*a), over=_over)
FL.KIT['uniform_jacket'] = dict(FL.KIT['uniform'], own=True)              # under a life jacket the sleeve is another colour than the chest


# ------------------------------------------------------------------------------------------------ coats, a shop's polo (Christmas Preach, 25 Dec)
GOLD, SCARLET, TAILS = (214, 172, 78), (190, 34, 44), (38, 38, 44)


def _livery(o, s, u, n):
    """A royal footman's everyday uniform as it shows inside an open coat: white shirt, black tie, scarlet waistcoat edged in gold, the black tailcoat's fronts (references/garments/christmas-preach/)."""
    if o.v == 'back':
        return
    if o.side:
        f = o.f
        ys = np.linspace(.300, .50, 8)
        fx = [f(min(y, .455)) for y in ys]
        q = [(x - .034 * ((y - .300) / .20) ** .8, y) for x, y in zip(fx, ys)]
        o.piece(q + [(x + .04, y) for x, y in zip(fx, ys)][::-1], WHITE, .75)
        o.piece([(x - .010, y) for x, y in zip(fx, ys)] + [(x + .04, y) for x, y in zip(fx, ys)][::-1], BLACK, .7)
        o.line(q, 1.1, GOLD)
        o.line([(f(y) - .006, y) for y in np.linspace(.29, -.05, 8)], 1.1, GOLD)
        return
    o.piece([(-n * .98, .53), (n * .98, .53), (.052, .40), (0, .285), (-.052, .40)], WHITE, .7)
    o.piece([(-.0115, .47), (.0115, .47), (.019, .36), (.010, .306), (0, .287), (-.010, .306), (-.019, .36)], BLACK, .7)
    for sg in (1, -1):
        o.strap([(sg * n * 1.0, .53), (sg * .055, .40), (sg * .001, .283)], .0032, GOLD, .5)
    o.strap([(0, .285), (0, -.08)], .0032, GOLD, .5)
    for y in np.linspace(.250, .010, 6):
        o.ball(-.013, y, .0062, GOLD, .6)
    _both(o, [(n + .004, .53), (n + .010, .45), (.082, .36), (.078, .27), (.092, .16), (.112, -.08), (.40, -.08), (.40, .53)], TAILS, .8)


def _shirt_tie(o, s, u, n):
    """A shirt and tie inside an open coat."""
    if o.v == 'front':
        o.line([(-n * .98, .50), (0, .455), (n * .98, .50)], .6)
        t = s.get('tie')
        if t:
            o.piece([(-.0115, .47), (.0115, .47), (.026, .20), (.022, .16), (0, .125), (-.022, .16), (-.026, .20)], t, .75)


def _knit(o, s, u, n):
    """A jumper inside an open coat."""
    if o.v == 'front':
        o.strap([(-n * 1.0, .53), (-.045, .478), (0, .464), (.045, .478), (n * 1.0, .53)], .0070, dk(s['top'], .82), .7)
        o.piece([(-.5, -.030), (.5, -.030), (.5, -.12), (-.5, -.12)], dk(s['top'], .84), .7)


def _long_paint(S, G, m):
    o, s = On(S, G, m), G['s']
    u = s['uni']
    if o.v == 'back':                                                          # its yoke, half belt and vent
        w = dk(s['robe'], .9)
        o.line([(0, .48), (0, .06)], .7)
        if u['kind'] == 'labcoat':
            o.line([(0, .06), (0, -.30)], .8)
            return
        o.piece([(-.085, .100), (.085, .100), (.085, .066), (-.085, .066)], w, .8)
        for x in (-.070, .070):
            o.ball(x, .083, .0065, dk(s['robe'], .55), .5)
        o.line([(0, .066), (0, -.30)], .8)
        return
    dict(footman=_livery, shirt=_shirt_tie, jumper=_knit)[u['under']](o, s, u, FL._neck_w(G))


def _lapel(S, G, sg):
    """One front's collar and lapel, lying open."""
    from blocks_dd_b import _leaf, _curve
    n, g = FL._neck_w(G), G['s'].get('gape', 0.)
    x = n + .058 - g
    p = [(n * .99, .500), (n * 1.06, .538), (n * 1.06, .538), (n + .032, .522), (n + .062, .478), (n + .062, .478), (n + .040, .450), (n + .040, .450), (n + .072, .432), (n + .072, .432), (n + .054, .34), (x + .008, .215), (x + .004, .215), (n + .026 - g * .5, .34), (n + .006, .440)]
    _leaf(S, G, _curve(p) * [sg, 1], G['s']['robe'], .9)
    S.line(FL.body(G, np.array([(n + .040, .450), (n + .012, .468)]) * [sg, 1]), .8)


def _long_collar(S, G):
    from blocks_dd_b import _leaf, _curve, _w
    s, n, v = G['s'], FL._neck_w(G), G['view']
    u, c = s['uni'], s['robe']
    G['stand'] = S.mask() if G.get('stand') is None else G['stand']
    if u['under'] in ('footman', 'shirt'):                                     # the shirt's own collar, standing round the neck
        if v == 'front':
            for sg in (1, -1):
                _leaf(S, G, np.array([(sg * .004, .478), (sg * n * .96, .530), (sg * (n + .008), .506), (sg * (n * .72), .438)]), WHITE, .8)
            _leaf(S, G, np.array([(-.0165, .488), (.0165, .488), (.0115, .455), (-.0115, .455)]), BLACK if u['under'] == 'footman' else s.get('tie') or WHITE, .8)
        elif G['side']:
            _leaf(S, G, _curve([(-.076, .546), (-.076, .546), (-.020, .528), (.040, .500), (.074, .478), (.074, .478), (.066, .446), (.066, .446), (.020, .478), (-.080, .510), (-.080, .510)]) * [G['face'], 1], WHITE, .8)
        else:
            _leaf(S, G, _curve([(-n * 1.02, .506), (-n * 1.0, .532), (-n * 1.0, .532), (0, .524), (n * 1.0, .532), (n * 1.0, .532), (n * 1.02, .506), (0, .500)]), WHITE, .8)
    _pocket(S, G, G['torso'])
    if v == 'front':
        for sg in (1, -1):
            _lapel(S, G, sg)
    elif v == 'back':
        _leaf(S, G, _curve([(-n * 1.10, .524), (-n * 1.10, .524), (0, .514), (n * 1.10, .524), (n * 1.10, .524), (n + .036, .490), (n + .036, .490), (0, .468), (-n - .036, .490), (-n - .036, .490)]), c, .9)
    else:
        _long_leaf(S, G)
    if u.get('scarf'):
        _scarf(S, G, u['scarf'])


def _long_leaf(S, G):
    """The coat's collar from the side."""
    from blocks_dd_b import _leaf, _curve, _w
    f = lambda y: _w(G, y)[1]                                                  # noqa: E731
    p = [(-.088, .530), (-.088, .530), (-.030, .518), (.022, .494), (f(.42) - .040, .430), (f(.33) - .036, .330), (f(.24) - .034, .220), (f(.24) - .034, .220), (f(.33) - .066, .330), (f(.40) - .086, .405), (f(.40) - .086, .405), (f(.42) - .062, .428), (f(.42) - .062, .428), (-.010, .462), (-.096, .494), (-.096, .494)]
    _leaf(S, G, _curve(p) * [G['face'], 1], G['s']['robe'], .9)


def _pocket(S, G, m):
    """Patch pockets on a lab coat's skirts; an overcoat has slanting welts."""
    s, o = G['s'], On(S, G, m)
    lab = s['uni']['kind'] == 'labcoat'
    if o.v == 'back' or G.get('sat', 0) > .3:
        return
    c = dk(s['robe'], .97) if lab else dk(s['robe'], .88)
    all_ = ~S.mask()                                                           # they hang below the body's own edge
    if o.side:
        x = -.012
        if lab:
            o.piece([(x - .055, .012), (x + .050, .012), (x + .050, -.110), (x - .055, -.110)], c, .75, clip=all_)
        else:
            o.piece([(x - .020, .055), (x + .000, .062), (x + .034, -.035), (x + .014, -.042)], c, .75, clip=all_)
        return
    n = FL._neck_w(G)
    a, b = n + .088 - s.get('gape', 0.), o.w(.0) * 1.03
    if not lab and FL._joint(s) - .045 < a + .040:                      # the hanging arm covers all but a splinter of it: a detail too small to read is a glitch
        return
    for sg in (1, -1):
        if lab:
            o.piece([(sg * a, .012), (sg * b, .012), (sg * (b + .006), -.110), (sg * (a + .006), -.110)], c, .75, clip=all_)
        else:
            o.piece([(sg * (a + .012), .060), (sg * (a + .032), .054), (sg * (a + .050), -.040), (sg * (a + .030), -.046)], c, .75, clip=all_)


def _long_arm(S, G, sd, path, rr, m):
    from blocks_dd_b import _lifted
    if G['side'] and sd == G['near'] and G['el' + sd][1] < G['sh' + sd][1]:
        _long_leaf(S, G)
        if G['s']['uni'].get('scarf'):
            _scarf(S, G, G['s']['uni']['scarf'])
    if G['view'] == 'front' and _lifted(G, sd):
        _lapel(S, G, B.SG[sd])


FL.KIT['long_coat'] = dict(paint=_long_paint, collar=_long_collar, arm=_long_arm, over=_over)


def _scarf(S, G, c):
    """A thick knitted scarf once round the neck, one end down the front."""
    from blocks_dd_b import stand, _leaf, _curve
    d = dk(c, .84)
    n, g = FL._neck_w(G), G['face']
    if G['view'] == 'front':
        _leaf(S, G, _curve([(.010, .470), (.050, .470), (.062, .33), (.066, .225), (.066, .225), (.020, .220), (.020, .220), (.016, .34)]), c, .9)
        for y in (.250, .268):
            S.line(FL.body(G, [(.022, y), (.063, y + .003)]), .7)
    elif G['side'] and G['view'] == 'left':
        f = lambda y: FL._w(G, y)[1]                                            # noqa: E731
        _leaf(S, G, _curve([(.040, .470), (f(.44) + .010, .455), (f(.34) + .014, .33), (f(.26) + .010, .235), (f(.26) + .010, .235), (f(.26) - .026, .235), (f(.26) - .026, .235), (f(.34) - .024, .34)]) * [g, 1], c, .9)
    G['stand'] = None if G.get('stand') is None else G['stand']
    keep = G['stand']
    stand(S, G, c, .548, .448, 1.36)
    G['stand'] = G['stand'] if keep is None else G['stand'] | keep
    q = [(-n * 1.20, .515), (0, .486), (n * 1.20, .515)] if not G['side'] else [(-.088 * g, .515), (0, .496), (.080 * g, .480)]
    S.line(FL.body(G, _curve(q, False)), .75, clip=G['stand'])


def _polo(o, s, u, n):
    """A toy shop's polo: a buttoned placket, the name badge on the left breast."""
    top = s['top']
    if o.v == 'front':
        o.piece([(-n * 1.02, .535), (n * 1.02, .535), (.004, .405), (-.004, .405)], _skin(s), .7)      # its edges lie under the collar: no strip of shirt inside it
        o.piece([(-.016, .425), (.016, .425), (.016, .312), (-.016, .312)], dk(top, .93), .8)
        for y in (.385, .345):
            o.ball(0, y, .0052, WHITE, .5)
        if u.get('plain'):
            return
        d = -1. if o.G.get('turned', 0) > 0 else 1.                    # turned in towards that side, the sleeve covers that breast: the badge is on the other one, whole
        q = lambda *P: [(x * d, y) for x, y in P]                     # noqa: E731
        o.piece(q((.034, .345), (.096, .345), (.096, .306), (.034, .306)), WHITE, .8)
        o.piece(q((.034, .345), (.096, .345), (.096, .334), (.034, .334)), u['badge'], .5)
        o.line(q((.043, .320), (.087, .320)), 1.5, BLACK)
    elif o.v == 'left' and not u.get('plain'):
        x = o.f(.335) - .070
        o.piece([(x - .020, .352), (x + .020, .352), (x + .020, .314), (x - .020, .314)], WHITE, .8)
        o.piece([(x - .020, .352), (x + .020, .352), (x + .020, .341), (x - .020, .341)], u['badge'], .5)


def _polo_collar(S, G):
    s, n, v = G['s'], FL._neck_w(G), G['view']
    c = s['uni']['badge']
    if G['side'] and G.get('torso') is not None:
        _paint(S, G, G['torso'])
        for e in S.edge(G['torso']):
            S.stroke(e, 1, closed=True)
    if v == 'front':
        for sg in (1, -1):
            _put(S, G, [(sg * .012, .420), (sg * n * .96, .530), (sg * (n + .026), .506), (sg * (n + .022), .452), (sg * .056, .402)], c, .85)
    elif G['side']:
        _put(S, G, [(-.094, .478), (-.082, .524), (.020, .512), (.072, .478), (.090, .430), (.050, .424), (-.010, .468)], c, .85)
    else:
        _put(S, G, [(-n - .026, .484), (-n - .004, .524), (n + .004, .524), (n + .026, .484), (0, .470)], c, .85)


def _polo_arm(S, G, sd, path, rr, m):
    s = G['s']
    L = np.linalg.norm(np.diff(path, axis=0), axis=1).sum() / G['k']
    e = s['uarm'] * s.get('short', .62)
    if e < L:
        cuff(S, G, path, rr, m, e - .020, e, s['uni']['badge'], .7)


FL.KIT['polo'] = dict(paint=_paint, collar=_polo_collar, arm=_polo_arm, over=_over)


def _puffer(o, s, u, n):
    """A padded coat: rolls of filling between the seams, a zip."""
    for y in np.arange(.400, -.06, -.072):
        o.line([(-.5, y + .010), (-.15, y + .002), (0, y - .004), (.15, y + .002), (.5, y + .010)], .85)
    if o.v == 'front':
        o.piece([(-.008, .47), (.008, .47), (.008, -.10), (-.008, -.10)], dk(s['top'], .8), .7)


def _puffer_arm(S, G, sd, path, rr, m):
    k = G['k']
    L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(path, axis=0), axis=1))] / k
    for a in np.arange(.13, L[-1] - .03, .075):
        i = int(np.clip(np.searchsorted(L, a), 1, len(path) - 1))
        d = B.unit(path[i] - path[i - 1])
        e = np.array([-d[1], d[0]]) * rr[i] * 1.0
        S.line([path[i] + e, path[i] - e], .8, clip=m)


def _press_collar(S, G):
    """The shirt's own collar above the armour; from the side the armour itself is laid here, as every garment is."""
    s, n, v = G['s'], FL._neck_w(G), G['view']
    if G['side'] and G.get('torso') is not None:
        _paint_all(S, G, G['torso'])
        for e in S.edge(G['torso']):
            S.stroke(e, 1, closed=True)
    c = dk(s['top'], 1.05)
    if v == 'front':
        for sg in (1, -1):
            _put(S, G, [(sg * .010, .436), (sg * n * .94, .532), (sg * (n + .016), .508), (sg * (n + .010), .462), (sg * .044, .412)], c, .85)
    elif G['side']:
        _put(S, G, [(-.090, .484), (-.080, .524), (.020, .512), (.068, .480), (.080, .444), (.046, .440), (-.010, .474)], c, .85)
    else:
        _put(S, G, [(-n - .020, .488), (-n - .002, .524), (n + .002, .524), (n + .020, .488), (0, .476)], c, .85)


# ------------------------------------------------------------------------------------------------ putting it on
OWN = dict(covert='blocks_auld_binface', binface='blocks_auld_binface', trident='blocks_auld_kyiv', pixel='blocks_auld_kyiv')      # a word whose garment is drawn in a film's own file: the file; its dress(s, line) puts it on
KINDS = ('paramedic', 'scrubs', 'tunic', 'crew', 'coat', 'hoodie', 'lifejacket', 'press')


def _dress_new(s, kind, nums, more, line):
    """smart, labcoat, overcoat, polo, puffer (Christmas Preach): see the MAP."""
    col = lambda q: tuple(int(v) for v in q)                                                    # noqa: E731
    opt = {}
    for q in more:
        w, *v = q.split()
        if w not in ('footman', 'badge', 'scarf', 'square', 'lanyard', 'pin', 'plain', 'shades', 'belt') or v and (len(v) != 3 or not all(re.fullmatch(r'\d+', x) for x in v)):
            raise ValueError(f'flat {line!r}: after {kind} come footman, square, pin, lanyard, shades, badge R G B, scarf R G B, belt R G B')
        opt[w] = col(v) or True
    if nums and (len(nums) != 3 or not all(re.fullmatch(r'\d+', q) for q in nums)):
        raise ValueError(f'flat {line!r}: a colour is three numbers')
    c = col(nums) or None
    if kind == 'smart':
        if s['wear'] != 'two_piece':
            raise ValueError('smart goes over a suit (outfit: suit ..., tie ...)')
        return dict(s, tie_dots=c, square=WHITE if opt.get('square') is True else opt.get('square'), pin=bool(opt.get('pin')))
    if kind in ('labcoat', 'overcoat'):
        under = 'footman' if opt.get('footman') else 'shirt' if s['wear'] == 'two_piece' else 'jumper'
        top = SCARLET if under == 'footman' else s['shirt'] if under == 'shirt' else s['top']
        s = dict(s, wear='robe', kit='long_coat', robe=c or (246, 246, 242), top=top, robe_long=.50 if kind == 'labcoat' else .60, gape=.034 if kind == 'labcoat' else .022, uni=dict(kind=kind, under=under, scarf=opt.get('scarf')))
        s.pop('design', None)
        return s
    if kind == 'polo':
        return dict(s, wear='tucked_tee', kit='polo', top=c or s['top'], short=s.get('short', .62), seam=s.get('seam', .13), high=.055, uni=dict(kind='polo', badge=opt.get('badge') if isinstance(opt.get('badge'), tuple) else (250, 206, 60), lanyard=opt.get('lanyard'), plain=bool(opt.get('plain')), shades=bool(opt.get('shades'))), **({} if not opt.get('belt') else dict(belt=(134, 88, 54) if opt['belt'] is True else opt['belt'])))
    return dict(s, kit='puffer', top=c or s['top'], uni=dict(kind='puffer', hood=False, scarf=opt.get('scarf')))


def dress_as(s, line):
    """`flat: ...` of a people file on a person (CAST entry): see the MAP."""
    if line.startswith('auld_'):                                               # `flat: auld_PART words`: a part of Auld Lang Syne draws its own clothes (source/blocks_auld_PART.py, dress(s, words))
        import importlib
        return importlib.import_module('blocks_' + line.split()[0].strip(',')).dress(s, line.split(None, 1)[1])
    if line.strip() == 'oxygen':
        old = s.get('kit') or s['wear']
        name = f'{old}+oxygen'
        if name not in FL.KIT:
            k = dict(FL.KIT.get(old, {}))
            FL.KIT[name] = dict(k, over=_with_oxygen(k.get('over')))
        return dict(s, kit=name, uni=s.get('uni') or dict(kind='none'))
    head, *more = [q.strip() for q in line.split(',')]
    kind, *nums = head.split()
    if kind in OWN:
        return __import__(OWN[kind]).dress(s, line)
    if kind == 'greatcoat':                                       # an overcoat worn buttoned up (blocks_auld_moscow)
        return __import__('blocks_auld_moscow').greatcoat(s, nums, [q for q in more if q], line)
    if kind in ('smart', 'labcoat', 'overcoat', 'polo', 'puffer'):
        return _dress_new(s, kind, nums, more, line)
    if kind == 'gang':                                                  # The Patriot's gang (Auld Lang Syne, 31 Dec)
        return __import__('blocks_auld_boats').dress(s, line)
    more = [q for q in more if q]
    if kind not in KINDS or not all(re.fullmatch(r'\d+', q) for q in nums) or len(nums) not in (0, 3) or any(q not in ('stethoscope', 'lanyard', 'hood', 'hoodie', 'no helmet') for q in more):
        raise ValueError(f'flat {line!r}: {", ".join(KINDS)} (scrubs, tunic, lifejacket and press with R G B), then stethoscope, lanyard, hood, no helmet')
    c = tuple(int(v) for v in nums) or None
    short = s['wear'] == 'plain_tee'
    s, u = dict(s, kit='uniform'), dict(kind=kind, **{q: True for q in more if q in ('stethoscope', 'lanyard', 'hood')})
    if kind == 'paramedic':
        s['wear'] = 'tucked_tee' if short else 'tucked_jumper'
    elif kind in ('scrubs', 'tunic') and c:
        s['top'] = c
    elif kind == 'crew':
        u.update(jacket=(206, 44, 52), helmet='no helmet' not in more)
    elif kind == 'lifejacket':
        u.update(kind='hoodie' if 'hoodie' in more else 'coat', jacket=c or (238, 104, 38))
    elif kind == 'press':
        u.update(armour=c or (52, 88, 140), helmet='no helmet' not in more and 'press')
        s['uni'] = u
        return dict(s, kit='press')
    s['uni'] = u
    if u.get('jacket'):
        s['kit'] = 'uniform_jacket'
    return s
