"""MAP  blocks_auld_protest: the people of the protest in Trafalgar Square (Auld Lang Syne, 31 Dec 2026; who they are: our film Power Crime Action). Flat drawings, one colour a shape, front, turned in, side and back.
Photos: references/power-crime-action (senior-1 to -5, police-1 to -4, placard-1, -2, protest-1 to -3).

In a people file, one line:   flat: auld_protest WORD[, more]
  frock .................... the little old lady: a pink frock, black at the neck, cuffs and hem, white tights; `rims`: her rose-rimmed glasses are put on by the same word
  senior ................... the senior officer: white shirt tucked in, black tie, black epaulettes, a blank name bar, the chequered peaked cap, blue sunglasses
  hivis .................... an officer's long yellow coat: silver bands, the blue and white chequered band, a POLICE patch, the cap
  vest ..................... the same over a white shirt and black tie, no sleeves; the cap
  armour ................... Jenkins: black top, black body armour, a white POLICE patch on the chest; no cap, never a gun
  steward .................. an orange tabard with silver bands over their own jumper
A scarf of the colour 238 236 226 (`overcoat R G B, scarf 238 236 226`) is drawn as a keffiyeh: white, a black net over it, a fringe.
  hooked [R G B] ........... a protester's zipped autumn coat, a knitted scarf; `scarf R G B`

Held (a plan's `A holds: ...`, with `A arms: placard`, `aloft` or `stick`):  `both oppose` her sign | `both free` the FREE PALESTINE board | `R flag` a Palestinian flag on a stick

A board held `aloft` stands higher than a person's own drawing page: give whoever holds it `above` (metres), as source/auld_protest.py does, or its top is cut off.

HER SIGN (Sam's rule, Power Crime Action): I OPPOSE / GENOCIDE / I SUPPORT, and what comes under it is always hidden behind something. The words that would be there are in no file of this project and no drawing: SIGN holds
three lines, and nothing here can letter a fourth. The blank part below them must be covered in every picture: `python3 source/auld_protest_sign.py` draws every frame of the scene twice, the second time with the lower part in
another colour, and says how many dots of it can be seen (0 is right).

  dress(s, words) .......... puts it on a CAST entry (blocks_uniforms.dress_as calls it)
  cap(S, G) ................ the cap, worked out round the head, so it goes round with a turned face
"""
import math
import os
import sys

import cv2
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import blocks_body as B                 # noqa: E402
import blocks_flat as FL                # noqa: E402
import blocks_folk as FO                # noqa: E402
import blocks_uniforms as UN            # noqa: E402
from blocks_dd_b import On, _curve, cuff      # noqa: E402

dk = B.dk
BLACK, SILVER, WHITE, INKY = (34, 34, 40), (196, 202, 206), (240, 240, 234), (44, 44, 52)
YELLOW, BLUE, PINK, LENS = (212, 218, 62), (44, 70, 138), (226, 138, 170), (74, 116, 160)
CARD = (240, 238, 228)
LOWER = [CARD]                          # the colour of the part of her sign that must never be seen (the `sign` check changes it)
SIGN = ('I OPPOSE', 'GENOCIDE', 'I SUPPORT')      # and nothing else, ever

RIM = [(54 + 41 * np.cos(t), 6 + 38 * np.sin(t)) for t in np.linspace(0, 2 * np.pi, 16, endpoint=False)]
FO.GLASSES['rims'] = dict(FO.GLASSES['round'], rim=RIM, w=11, c=(224, 104, 144), arm_w=6, bridge=[(-13, 2), (0, -3), (13, 2)], arm=(95, 4, -4))      # the film's: big, round, striped pink and white (the white: _stripes)
FO.GLASSES['shades'] = dict(rim=[(12, -8), (22, -15), (58, -17), (92, -13), (99, -4), (95, 14), (82, 32), (60, 39), (38, 34), (21, 18)], z=60, bow=.0042, bridge=[(-15, -6), (0, -10), (15, -6)], arm=(97, -6, -6), w=4.6, c=(52, 50, 56),
                            glint=1., lens=LENS, arm_w=4.2)


# ------------------------------------------------------------------------------------------------ the cap
def cap(S, G):
    """The Met's peaked cap: a black crown wider than the head, a band of black and white checks round it, a silver badge, a short black peak. Every point is an angle round the head and a height up it."""
    import blocks_poses as PO
    q, F = PO.spots(G), B.face_of(G['s'])
    at, H, y1 = q['at'], F.y1 - F.y0, F.y1
    v = G['view']
    yaw = {'front': np.radians(27.) * np.sign(float(G.get('turned') or 0)), 'back': np.pi}.get(v, np.pi / 2)
    side = G['side']

    def pt(th, up, wide=126., deep=158.):
        """th: round the head from the front (+ to the right of the picture when he faces us), up: share of the head's height above the chin."""
        if side:                                                       # x is ahead of him
            return at(-14 + deep * math.cos(th), y1 - up * H)
        x = wide * math.sin(th + yaw) - (40. * math.sin(yaw) if v == 'front' else 0.)
        return at(x, y1 - up * H)
    A, Bt, C, D = .725, .845, .955, 1.075                              # the band's foot, its top, the crown's widest, the top of it
    sag = lambda th: -.022 * math.cos(th if side else th + yaw)         # noqa: E731  seen from a little above eye level: the near edge hangs lower
    sweep = np.linspace(-np.pi / 2, np.pi / 2, 25) - (0 if side else yaw)      # what is seen of it, left edge to right
    if side:
        sweep = np.linspace(np.pi, 0, 25)
        sag = lambda th: 0.                                             # noqa: E731
    ring = lambda up, w, d: [pt(t, up + sag(t), w, d) for t in sweep]   # noqa: E731
    # the crown: flat on top, a little higher in front, wider than the band all round
    front_up = .03
    if side:
        P = [pt(np.pi, Bt - .02, 0, 158), pt(np.pi, C - .035, 0, 188), pt(np.pi, C + .03, 0, 184), pt(np.pi, D - .035, 0, 120), pt(0, D + .02, 0, 40), pt(0, D + .035, 0, 130), pt(0, C + .035, 0, 172), pt(0, C - .01, 0, 168), pt(0, Bt, 0, 158)]
        crown = _curve(P)
    else:
        lift = front_up if v == 'front' else 0.
        L, R = sweep[0], sweep[-1]
        P = [pt(L, Bt - .01), pt(L, C - .03, 166), pt(L, C + .025, 164), pt(L, D - .03, 120), pt((L + R) / 2, D + lift, 126), pt(R, D - .03, 120), pt(R, C + .025, 164), pt(R, C - .03, 166), pt(R, Bt - .01)]
        crown = np.vstack([_curve(P, False), np.array(ring(Bt, 126, 158))[::-1]])
    S.shape(S.poly(crown), BLACK, 1)
    band = np.vstack([ring(Bt, 127, 159), ring(A, 125, 157)[::-1]])
    m = S.poly(band)
    S.shape(m, BLACK, .9)
    n = 26                                                              # checks right round the head, two rows
    mid = (A + Bt) / 2
    lo, hi = A + .018, Bt - .018
    for i in range(n):
        a, b = 2 * np.pi * i / n - np.pi, 2 * np.pi * (i + 1) / n - np.pi
        near = (lambda t: math.sin(t) >= -1e-6 or math.pi - abs(t) < 1e-6 or abs(t) < 1e-6) if side else (lambda t: math.cos(t + yaw) > .02)
        if not (near(a) and near(b)):
            continue
        u0, u1 = (lo, mid) if i % 2 else (mid, hi)
        S.fill(S.poly([pt(a, u0 + sag(a), 127, 159), pt(b, u0 + sag(b), 127, 159), pt(b, u1 + sag(b), 127, 159), pt(a, u1 + sag(a), 127, 159)]) & m, WHITE)
    for e in S.edge(m):
        S.stroke(e, .8, closed=True)
    if v == 'back':
        return
    # the peak, down over the forehead, and the badge above it
    if side:
        S.shape(S.poly(_curve([pt(0, A + .03, 0, 150), pt(0, A + .018, 0, 176), pt(0, A - .055, 0, 212), pt(0, A - .085, 0, 214), pt(0, A - .060, 0, 180), pt(0, A - .022, 0, 112), pt(0, A - .005, 0, 96)])), BLACK, .9)
        S.shape(S.poly(_curve([pt(0, C - .055, 0, 163), pt(0, C + .005, 0, 171), pt(0, C + .03, 0, 164), pt(0, C - .02, 0, 154)])), SILVER, .7)
        return
    ts = np.linspace(-1.12, 1.12, 21)
    ts = ts[np.cos(ts + yaw) > .05]
    top = [pt(t, A + .012 + sag(t), 127) for t in ts]
    low = [pt(t, A + .012 + sag(t) - .092 * math.cos(t / 1.12 * np.pi / 2) ** .6, 127 + 9 * math.cos(t)) for t in ts]
    S.shape(S.poly(np.vstack([top, low[::-1]])), BLACK, .9)
    bx = lambda dx, up: pt(dx / 150., up + sag(0), 140)                 # noqa: E731
    S.shape(S.poly(_curve([bx(-23, .925), bx(0, .872), bx(23, .925), bx(18, .962), bx(-18, .962)])), SILVER, .7)
    S.shape(S.poly([bx(-17, .958), bx(-25, 1.012), bx(-9, .988), bx(0, 1.026), bx(9, .988), bx(25, 1.012), bx(17, .958)]), SILVER, .7)


# ------------------------------------------------------------------------------------------------ on the chest
def _checks(o, y0, y1, step=.030, a=WHITE, b=BLUE):
    """Two rows of checks round the body between y0 and y1."""
    o.piece([(-.6, y0), (.6, y0), (.6, y1), (-.6, y1)], a, 0)
    ym = (y0 + y1) / 2
    for i in range(-14, 15):
        lo, hi = (y0, ym) if i % 2 else (ym, y1)
        o.piece([(i * step, lo), ((i + 1) * step, lo), ((i + 1) * step, hi), (i * step, hi)], b, 0)
    o.line([(-.6, y0), (.6, y0)], .7)
    o.line([(-.6, y1), (.6, y1)], .7)


def _bar(o, y, h=.017, col=SILVER):
    o.piece([(-.6, y - h), (.6, y - h), (.6, y + h), (-.6, y + h)], col, .6)


def _tie(o, n, low):
    ys = np.linspace(low, .470, 16)
    w = lambda y: float(np.interp(y, [low, low + .030, low + .06, .36, .455, .470], [0, .026, .028, .022, .013, .016]))      # noqa: E731
    o.piece([(-w(y), y) for y in ys] + [(w(y), y) for y in ys[::-1]], BLACK, .8)


def _patch(o, x, y, w=.078):
    """POLICE, white on blue, as on the real coat."""
    o.piece([(x - w / 2, y - .017), (x + w / 2, y - .017), (x + w / 2, y + .017), (x - w / 2, y + .017)], BLUE, .6)
    UN.letters(o.S, 'POLICE', lambda a, b: o.at([(x + a, y + b)])[0], w * .84, WHITE, o.m)


def _radio(o, x, y):
    o.piece([(x - .017, y - .034), (x + .017, y - .034), (x + .017, y + .030), (x - .017, y + .030)], BLACK, .7)
    o.piece([(x + .006, y + .030), (x + .013, y + .030), (x + .013, y + .066), (x + .006, y + .066)], BLACK, .6)


def _senior(S, G, m):
    o, s = On(S, G, m), G['s']
    n, top = FL._neck_w(G), s['top']
    if o.v == 'front':
        o.line([(.030, .40), (.030, .012)], .5)
        for sg in (1, -1):
            x = sg * o.w(.33) * .46
            o.piece([(x - .042, .318), (x + .042, .318), (x + .042, .222), (x, .212), (x - .042, .222)], top, .8)
            o.piece([(x - .045, .326), (x + .045, .326), (x + .043, .296), (x, .284), (x - .043, .296)], top, .8)
        x = -o.w(.36) * .46
        o.piece([(x - .034, .358), (x + .034, .358), (x + .034, .340), (x - .034, .340)], BLACK, .5)
        _tie(o, n, .045)
    elif o.side:
        x = o.f(.33) - .050
        o.piece([(x - .02, .322), (x + .035, .322), (x + .035, .222), (x - .02, .230)], top, .75)
    else:
        o.line([(-o.w(.40) * .8, .395), (0, .385), (o.w(.40) * .8, .395)], .7)
    UN._belt(o)


def _coat(S, G, m):
    """The long yellow coat: a zip, silver braces, a silver band round the chest and one at the hem, the checks at the waist."""
    o = On(S, G, m)
    braces = (.098,) if not o.side else ()
    for x in braces:
        for sg in (1, -1):
            o.piece([(sg * (x - .017), .56), (sg * (x + .017), .56), (sg * (x + .017), .19), (sg * (x - .017), .19)], SILVER, .6)
    if o.v == 'front':
        o.line([(0, .47), (.002, .2), (0, -.14)], .9)
    _bar(o, .185)
    _bar(o, -.075)
    _checks(o, .020, .072)
    if o.v == 'front':
        o.line([(0, .20), (0, -.14)], .9)
        _patch(o, .098, .325)
        _radio(o, -.098, .350)
    elif o.v == 'back':
        o.piece([(-.125, .372), (.125, .372), (.125, .312), (-.125, .312)], BLUE, .7)
        UN.letters(S, 'POLICE', lambda a, b: o.at([(-a, .342 + b)])[0], .215, WHITE, m)


def _vest(S, G, m):
    """The sleeveless one over his shirt and tie: open at the neck in a V, cut in at the shoulders."""
    o, s = On(S, G, m), G['s']
    n, w, lo = FL._neck_w(G), o.w, .035
    if o.v == 'front':
        _tie(o, n, .20)
    if o.side:
        f, b = o.f, o.b
        o.piece([(-b(.45) * .45, .535), (f(.45) * .55, .525), (f(.42) + .05, .440), (.5, .40), (.5, lo), (-.5, lo), (-.5, .42), (-b(.42) - .02, .47)], YELLOW, 1)
        o.piece([(-.045, .60), (.050, .60), (.052, .36), (.030, .285), (-.030, .285), (-.056, .36)], tuple(s['top']), .9)
    else:
        neck = [(n * .62, .478), (0, .468)] if o.v == 'back' else [(n * .98, .475), (n * .55, .37), (0, .245)]
        half = [(n * 1.10, .55), (n + .060, .515), (w(.44) * .72, .43), (w(.36) * .76, .36), (w(.30) * .88, .30), (w(.24) * 1.1, .262), (.5, lo)]
        o.piece([(-x, y) for x, y in half[::-1]] + [(-x, y) for x, y in neck[:-1]] + neck[::-1] + half, YELLOW, 1)
        q = o.S.poly(o.at([(-x, y) for x, y in half[::-1]] + [(-x, y) for x, y in neck[:-1]] + neck[::-1] + half)) & m
        for sg in (1, -1):
            o.piece([(sg * .076, .56), (sg * .106, .56), (sg * .106, .16), (sg * .076, .16)], SILVER, .6, clip=q)
    _bar(o, .155, .015)
    _checks(o, .070, .116)
    o.line([(-.6, lo), (.6, lo)], .9)
    if o.v == 'front':
        o.line([(0, .245), (0, lo)], .9)
        _patch(o, .098, .290)
        _radio(o, -.096, .330)
    elif o.v == 'back':
        o.piece([(-.120, .350), (.120, .350), (.120, .292), (-.120, .292)], BLUE, .7)
        UN.letters(S, 'POLICE', lambda a, b: o.at([(-a, .321 + b)])[0], .205, WHITE, m)
    o.piece([(-.6, lo - .002), (.6, lo - .002), (.6, -.050), (-.6, -.050)], BLACK, .8)


def _frock(S, G, m):
    """Black round a shallow V at the neck, and a row of small black buttons."""
    o, s = On(S, G, m), G['s']
    n = FL._neck_w(G)
    skin = UN._skin(s)
    if o.v == 'front':
        o.piece([(-n * .92, .56), (n * .92, .56), (n * .80, .47), (0, .385), (-n * .80, .47)], skin, 0)
        for sg in (1, -1):
            o.strap([(sg * (n * 1.02), .535), (sg * n * .84, .472), (sg * -.004, .378)], .0095, BLACK, .6)
        for y in (.33, .27, .21):
            o.ball(0, y, .0075, BLACK, .4)
    elif o.v == 'back':
        o.line([(0, .47), (0, .13)], .7)


def _hem(S, G, m, A, Bb):
    """The black band round the foot of the skirt."""
    a, b = np.asarray(A), np.asarray(Bb)
    k = G['k']
    L = lambda P: np.r_[0, np.cumsum(np.linalg.norm(np.diff(P[::-1], axis=0), axis=1))]      # noqa: E731
    up = lambda P: np.array([np.interp(.032 * k, L(P), P[::-1][:, j]) for j in (0, 1)])       # noqa: E731
    p, q = up(a), up(b)
    d = np.array([0, -.012 * k])
    x = np.linspace(0, 1, 15)
    line = np.array([p + (q - p) * t + d * 4 * t * (1 - t) for t in x])
    S.shape(S.poly(np.vstack([line, line[::-1] + [0, -.2 * k]])) & m, BLACK, .8)


# ------------------------------------------------------------------------------------------------ at the neck, on the arms, over it all
def _put(S, G, p, col, w=.85):
    UN._put(S, G, p, col, w)


def _shirt_collar(S, G, tie=True):
    n, v = FL._neck_w(G), G['view']
    if v == 'front':
        for sg in (1, -1):
            _put(S, G, [(sg * .006, .462), (sg * n * .96, .532), (sg * (n + .022), .502), (sg * (n + .004), .450), (sg * (n * .52), .418)], WHITE)
        if tie:
            _put(S, G, [(-.018, .476), (.018, .476), (.013, .442), (-.013, .442)], BLACK, .8)
    elif G['side']:
        _put(S, G, [(-.094, .478), (-.082, .522), (.020, .512), (.072, .478), (.088, .440), (.052, .436), (-.010, .470)], WHITE)
    else:
        _put(S, G, [(-n - .026, .486), (-n - .004, .524), (n + .004, .524), (n + .026, .486), (0, .474)], WHITE)


def _on_side(S, G, paint):
    if G['side'] and G.get('torso') is not None:                       # from the side the plain garment draws the body itself: what is on it goes on after
        paint(S, G, G['torso'])
        for e in S.edge(G['torso']):
            S.stroke(e, 1, closed=True)


def _collar(paint, kind):
    def f(S, G):
        if kind != 'frock':                                              # (a dress is one piece from the side: nothing drawn on it, no line round its top)
            _on_side(S, G, paint)
        if kind == 'shirt':
            _shirt_collar(S, G)
        elif kind == 'coat':
            from blocks_dd_b import stand
            stand(S, G, INKY, .528, .464, 1.30)
        elif kind == 'frock' and G['side']:
            _put(S, G, [(-.090, .500), (-.084, .518), (.010, .500), (.074, .452), (.084, .432), (.062, .430), (.0, .480)], BLACK, .6)
        elif kind == 'frock' and G['view'] == 'back':
            n = FL._neck_w(G)
            _put(S, G, [(-n - .018, .496), (-n - .002, .514), (0, .500), (n + .002, .514), (n + .018, .496), (0, .482)], BLACK, .6)
    return f


def _sleeve(kind):
    def f(S, G, sd, path, rr, m):
        far = FL.FAR if G['side'] and sd != G['near'] else 1
        if kind == 'coat':
            cuff(S, G, path, rr, m, .175, .208, dk(SILVER, far), .6, sd=sd)
            cuff(S, G, path, rr, m, -.135, -.102, dk(SILVER, far), .6)
        elif kind == 'frock':
            cuff(S, G, path, rr, m, -.052, -.020, dk(BLACK, far), .6)
        elif kind == 'shirt':
            cuff(S, G, path, rr, m, -.050, -.018, dk(WHITE, far), .6)
        how = (G['J']['F'].get('held') or {}).get(sd)                     # what the hand holds goes in front of its own cuff
        if how and sd not in G.get('laid', ()):
            FL.hold(S, G, sd, how)
    return f


def _boards(S, G):
    """The senior man's epaulettes: black, a silver pip and crown on each."""
    if G['side']:
        return
    n, k = FL._neck_w(G), G['k']
    for sd in 'LR':
        a = FL.body(G, [(0, .476)])[0]
        sh = G['sh' + sd]
        sg = 1 if sh[0] > a[0] else -1
        p, q = a + np.array([sg * (n + .034) * k, .004 * k]), sh + np.array([-sg * .030 * k, .034 * k])
        d = B.unit(q - p)
        e = np.array([-d[1], d[0]]) * .021 * k
        S.shape(S.poly([p + e * .8, q + e, q - e, p - e * .8]), BLACK, .8)
        for f in (.42, .72):
            c = p + (q - p) * f
            r = .0085 * k
            S.shape(S.poly([c + d * r, c + e / np.linalg.norm(e) * r, c - d * r, c - e / np.linalg.norm(e) * r]), SILVER, .4)


def _stripes(S, G):
    """The white stripes on her pink glasses."""
    import blocks_poses as PO
    if G['view'] != 'front':
        return
    at = PO.spots(G)['at']
    for sg in (-1, 1):
        for i in range(9):
            a, b = 2 * np.pi * i / 9, 2 * np.pi * (i + .5) / 9
            q = [(r, t) for r, ts in ((1.09, np.linspace(a, b, 5)), (.91, np.linspace(b, a, 5))) for t in ts]
            S.fill(S.poly(np.array([at(sg * (54 + 41 * r * np.cos(t)), 6 + 38 * r * np.sin(t)) for r, t in q])), WHITE)


def _over(S, G):
    if G['s']['uni'].get('kind') == 'frock':
        _stripes(S, G)
    if G['s']['uni'].get('kind') == 'senior':
        _boards(S, G)
    if G.get('sat', 0) <= 1 and G['s']['uni'].get('cap'):
        cap(S, G)


def _armour(S, G, m):
    """Jenkins: a black vest over a black top, POLICE on a white patch."""
    o = On(S, G, m)
    n, w = FL._neck_w(G), o.w
    c = (52, 54, 64)
    if not o.side:
        half = [(n * 1.10, .50), (n + .055, .495), (w(.40) * .74, .40), (w(.30) * .90, .30), (.5, .27), (.5, .03)]
        o.piece([(-x, y) for x, y in half[::-1]] + half, c, .9)
    o.piece([(-.074, .335), (.074, .335), (.074, .292), (-.074, .292)], WHITE, .7)
    UN.letters(S, 'POLICE', lambda a, b: o.at([(a, .3135 + b)])[0], .118, BLACK, m)
    if o.v == 'front':
        _radio(o, -.112, .385)
        for x in (-.105, -.035, .035, .105):
            o.piece([(x - .029, .150), (x + .029, .150), (x + .029, .062), (x - .029, .062)], (42, 44, 54), .7)
            o.line([(x - .029, .128), (x + .029, .128)], .6)


def _tabard(S, G, m):
    """The steward's orange waistcoat, two silver bands round it."""
    o = On(S, G, m)
    n, w = FL._neck_w(G), o.w
    half = [(n * 1.10, .55), (n + .060, .515), (w(.44) * .74, .43), (w(.36) * .78, .36), (w(.30) * .90, .30), (w(.24) * 1.1, .262), (.5, .02)]
    q = [(-x, y) for x, y in half[::-1]] + [(-n * .98, .475), (0, .33), (n * .98, .475)] + half
    o.piece(q, (232, 120, 40), 1)
    k = o.S.poly(o.at(q)) & m
    for y in (.215, .115):
        o.piece([(-.6, y - .017), (.6, y - .017), (.6, y + .017), (-.6, y + .017)], SILVER, .6, clip=k)
    o.line([(0, .33), (0, .02)], .9)
    o.line([(-.6, .02), (.6, .02)], .9)


for _k, _p, _c, _own in (('armour', _armour, 'coat', False), ('steward', _tabard, 'none', False), ('senior', _senior, 'shirt', False), ('hivis', _coat, 'coat', False), ('vest', _vest, 'shirt', True), ('frock', _frock, 'frock', False)):
    FL.KIT['protest_' + _k] = dict(paint=_p, collar=_collar(_p, _c), arm=_sleeve(_c), over=_over, **(dict(own=True) if _own else {}))


KEFF, _KNIT = (238, 236, 226), UN._scarf


def _scarf(S, G, c):
    """A keffiyeh for a scarf of the colour KEFF (any other colour: the kit's own knitted one): one long end down the front, a black net over it, a fringe."""
    if tuple(c) != KEFF or G['view'] != 'front':
        return _KNIT(S, G, c)
    from blocks_dd_b import stand
    y0, y1, w = .10, .49, .036
    P = lambda q: FL.body(G, np.asarray(q, float))                          # noqa: E731
    for i in range(7):                                                      # the fringe
        x = -w + .004 + i * (2 * w - .008) / 6
        S.line(P([(x, y0 + .004), (x + .002, y0 - .026)]), .8)
    m = S.poly(P([(-w, y0), (w, y0), (w * .92, y1), (-w * .92, y1)]))
    S.shape(m, KEFF, .9)
    for i in range(-2, 10):
        y = y0 + i * .048
        S.line(P([(-w, y), (w, y + .072)]), .7, clip=m)
        S.line(P([(w, y), (-w, y + .072)]), .7, clip=m)
    keep = G.get('stand')
    stand(S, G, KEFF, .556, .438, 1.46)
    q, n = G['stand'], FL._neck_w(G)
    for i in range(-5, 6):
        S.line(P([(i * .030, .43), (i * .030 + .050, .56)]), .6, clip=q)
        S.line(P([(i * .030, .43), (i * .030 - .050, .56)]), .6, clip=q)
    G['stand'] = q if keep is None else q | keep
    assert n


UN._scarf = _scarf

# ------------------------------------------------------------------------------------------------ the signs and the flags
import blocks_poses as PO               # noqa: E402

GREEN, RED, FLAGBLACK = (42, 122, 78), (196, 46, 50), (40, 38, 42)
STICK = (176, 142, 98)
_STATE = PO._st


def _st(G, sd, name):
    """Three more places for a pair of hands: `placard` (the sides of a card in front of the chest), `aloft` (the lower corners of a board held up in front of the face, as in the film), `stick` (a flag's stick, up beside the shoulder)."""
    if name not in ('placard', 'aloft', 'stick'):
        return _STATE(G, sd, name)
    s, k = G['s'], G['k']
    c, ax, up = FL._on(G, .25)
    o = (1. if (G['sh' + sd] - c) @ ax > 0 else -1.) if not G['side'] else G['face']
    Sh, r = G['sh' + sd], B.hand_r(s) * k
    lu, lf = s['uarm'] * k, s['farm'] * k + .72 * r
    at = lambda x, y: FL.body(G, [(x * o, y)])[0]                        # noqa: E731
    if name == 'placard':
        H, d = at(.240 if not G['side'] else FL._w(G, .22)[1] + .16, .365 * s.get('size', 1.) / .92), (ax * o * .10 + up)
    elif name == 'aloft':
        q = PO.spots(G)['crown']
        H, d = q + ax * o * .350 * k - up * .262 * k, (-ax * o * .10 + up)
    else:
        H, d = at(FL._joint(s) + .070 if not G['side'] else FL._w(G, .3)[1] + .20, .370), (ax * o * .22 + up)
    d = B.unit(np.asarray(d, float))
    far = np.linalg.norm(H - Sh)
    if far > (lu + lf) * .99:
        H = Sh + (H - Sh) * (lu + lf) * .99 / far
    E = H - d * lf * .84
    if np.linalg.norm(E - Sh) > lu:
        E = Sh + B.unit(E - Sh) * lu
    return E, H


PO._st = _st
PO.STATES = tuple(PO.STATES) + ('placard', 'aloft', 'stick')


def _words(S, at, lines, w, top, col, size=.085, gap=.018, font='PermanentMarker-Regular.ttf'):
    """Hand lettering on a card, every line as tall as the others, squeezed to the card's width."""
    from PIL import Image, ImageDraw, ImageFont
    f = ImageFont.truetype(os.path.join(HERE, 'fonts', font), 200)
    y = top
    for word in lines:
        x0, y0, x1, y1 = f.getbbox(word)
        im = Image.new('L', (x1 - x0 + 20, y1 - y0 + 20))
        ImageDraw.Draw(im).text((10 - x0, 10 - y0), word, font=f, fill=255)
        cs, _ = cv2.findContours((np.asarray(im) > 127).astype(np.uint8), cv2.RETR_CCOMP, cv2.CHAIN_APPROX_TC89_L1)
        ky = size / (y1 - y0)
        kx = min(ky, w / (x1 - x0))
        m = None
        for c in cs:
            c = c[:, 0, :].astype(float)
            q = S.poly(at(np.c_[(c[:, 0] - im.width / 2) * kx, y - c[:, 1] * ky + 10 * ky]))
            m = q if m is None else m ^ q
        S.fill(m, col)
        y -= size + gap


def _card(S, G, sd, how, w, y0, y1):
    """(where a point of the card lands, the hands in the middle of its sides or None) or None when the other hand draws it."""
    if G['side'] and sd != G['near'] or how.get('two') and sd == 'L' and not G['side']:
        return None
    at, o, k = PO._prop(S, G, sd, how)
    c = (G['handL'] + G['handR']) / 2 - G['hand' + sd] if how.get('two') and not G['side'] else np.zeros(2)
    f = .34 if G['side'] else 1.
    go = lambda p: at(np.asarray(p, float) * [f, 1]) + c                 # noqa: E731
    return go, S.poly(go([(-w / 2, y0), (w / 2, y0), (w / 2, y1), (-w / 2, y1)]))


HERS, LINE = (.47, -.300, .242), -.075   # her card: width, foot and top (metres from her hands); everything under LINE must be hidden behind something
SEEN = []                               # (the last drawing's) where the part that must be hidden lies


def oppose(S, G, sd, how):
    got = _card(S, G, sd, how, *HERS)
    if got is None:
        return
    at, m = got
    w, y0, y1 = HERS
    S.shape(m, CARD, 1)
    if LOWER[0] != CARD:
        S.fill(S.poly(at([(-w / 2, y0), (w / 2, y0), (w / 2, LINE), (-w / 2, LINE)])) & m, LOWER[0])
    if G['view'] != 'back':
        _words(S, at, SIGN, w * .79, y1 - .021, (36, 34, 40), size=.074, gap=.020)
    if not how.get('free'):
        PO._thumbs(S, G, sd, how.get('two'))


def free(S, G, sd, how):
    """The FREE PALESTINE board: a wide one, held up in front of the face of the man in rust."""
    w, y0, y1 = .78, -.062, .304
    got = _card(S, G, sd, how, w, y0, y1)
    if got is None:
        return
    at, m = got
    S.shape(m, CARD, 1)
    if G['view'] != 'back':
        _words(S, at, ('FREE', 'PALESTINE'), w * .70, y1 - .032, (36, 34, 40), size=.116, gap=.034)
    if not how.get('free'):
        PO._thumbs(S, G, sd, how.get('two'))


def board(S, G, sd, how):
    """One of the crowd's boards. how: words, ink."""
    w, y0, y1 = .56, -.10, .235
    got = _card(S, G, sd, how, w, y0, y1)
    if got is None:
        return
    at, m = got
    S.shape(m, CARD, 1)
    _words(S, at, how['words'], w * .84, y1 - .040, how['ink'], size=.108, gap=.030)
    PO._thumbs(S, G, sd, how.get('two'))


def tall(S, G, sd, how):
    """The big flags at the back: on a long pole, all flying the same way, over everybody's heads."""
    at, o, k = PO._prop(S, G, sd, dict(how, tilt=how.get('tilt', 0.)))
    h = how.get('high', 1.35)
    S.shape(S.poly(at([(-.011, -.30), (.011, -.30), (.011, h + .02), (-.011, h + .02)])), STICK, .8)
    banner(S, lambda q: at(np.asarray(q, float) + [.011, h]), 1.08, .64, how.get('phase', 0.), 1, .030)
    PO._thumbs(S, G, sd)


def banner(S, at, w, h, phase=0., flip=1, wave=.016):
    """A Palestinian flag flying from its left edge (flip -1: its right): black, white and green, a red triangle at the stick. at: metres from the top of the stick's edge. It moves with phase (turns)."""
    X = np.linspace(0, w, 25)
    dy = lambda x: wave * np.sin(2 * np.pi * (1.15 * x / w - phase)) * (x / w) ** .7 - .05 * h * (x / w) ** 2      # noqa: E731
    row = lambda v: [(flip * x, -v * h + float(dy(x))) for x in X]       # noqa: E731
    P = lambda q: at(np.asarray(q, float))                               # noqa: E731
    m = S.poly(P(row(0) + row(1)[::-1]))
    S.shape(m, WHITE, 1)
    S.shape(S.poly(P(row(0) + row(1 / 3)[::-1])), FLAGBLACK, .7)
    S.shape(S.poly(P(row(2 / 3) + row(1)[::-1])), GREEN, .7)
    t = [(flip * w * .36 * u, -h * .5 * u + float(dy(w * .36 * u))) for u in np.linspace(0, 1, 8)]
    b = [(flip * w * .36 * u, -h + h * .5 * u + float(dy(w * .36 * u))) for u in np.linspace(1, 0, 8)]
    S.shape(S.poly(P(t + b)), RED, .7)
    for e in S.edge(m):
        S.stroke(e, 1, closed=True)


def flag(S, G, sd, how):
    """A flag on a stick in one hand: the stick .28 m below the hand and .78 above it, the flag .66 by .40. how: phase 0 to 1, tilt."""
    at, o, k = PO._prop(S, G, sd, dict(how, tilt=how.get('tilt', 6. * (1 if sd == 'L' else -1))))
    S.shape(S.poly(at([(-.009, -.28), (.009, -.28), (.009, .80), (-.009, .80)])), STICK, .8)
    out = -1 if (G['hand' + sd][0] < FL.body(G, [(0, .2)])[0][0]) else 1      # it flies away from him
    out = how.get('out', out)
    banner(S, lambda q: at(np.asarray(q, float) + [out * .009, .785]), .66, .40, how.get('phase', 0.), out)
    if not how.get('free'):
        PO._thumbs(S, G, sd)


FL.HELD.update(oppose=oppose, free=free, flag=flag, board=board, tall=tall)
FL.CHEST_WIDE.update(('oppose', 'free'))


# ------------------------------------------------------------------------------------------------ the crowd behind them
"""The film's own crowd (Power Crime Action): row upon row of mostly older people sat on folding chairs in coats of maroon, navy, tan, grey, teal and rust, many in keffiyehs, some with boards, and behind them those who stand, a wall of big
Palestinian flags over their heads. Each is drawn once for each mouth (and each beat of a flag), kept on disk, and sways: who stands, as one piece about their feet; who sits, from the seat up."""
ROWS = ((4.8, 6, 1.), (5.6, 7, 1.), (6.5, 8, 1.), (7.6, 9, .9), (8.9, 10, .75), (10.4, 12, .3), (12.3, 14, 0.), (14.8, 17, 0.))          # metres from the lens, how many, the share who sit
LEAN = 2.6                               # how far they sway each way (degrees), on the song's own beat
HAZE, DARK = (34, 44, 78), (.26, .46)    # the night the far rows sink into; how much of the day is gone from the nearest row and the farthest (the singers in front: .26)
SEAT, METAL = .42, (74, 76, 86)
COATS = ((92, 34, 52), (38, 46, 82), (152, 122, 80), (78, 80, 90), (36, 78, 84), (148, 66, 38), (112, 104, 124), (60, 56, 50), (92, 34, 52), (62, 70, 96), (86, 92, 60), (52, 52, 58))
SCARVES = (KEFF, None, KEFF, None, None, (206, 178, 106), None)
SAYS = ((('FREE', 'PALESTINE'), (36, 34, 40)), (('FREE', 'PALESTINE'), (190, 40, 46)), (('CEASEFIRE', 'NOW'), (36, 34, 40)), (('FREE', 'PALESTINE'), (30, 112, 66)))       # what the crowd's boards say in that film, and in what ink
_CARDS = {}


def _marcher(i, sat):
    """The i-th of the crowd: a CAST entry, and what they hold (None, board or tall)."""
    r = np.random.default_rng(9001 + 17 * i)
    sex = 'mw'[(i * 5 + i // 7) % 2]
    old = r.random() < .78
    build = str(r.choice(['older', 'average', 'heavy', 'slim', 'stocky'] if sex == 'm' else ['pear', 'full', 'straight', 'slim', 'hourglass']))
    s = FO.someone(4100 + i, sex, None, build, 'jumper')
    a = list(FO.MADE[s['face']])
    hair = a[1] if a[1] not in ('quiff',) else 'parted'
    skin = a[6]
    s['face'] = FO.head(base='man' if sex == 'm' else 'woman', hair=hair, shape=a[2], nose=a[3], glasses=str(r.choice(['round', 'square'])) if r.random() < .4 else None, beard=a[5], skin=skin,
                        col=str(r.choice(['grey', 'white'])) if old else a[7], old=2 if old else 1)
    c, sc = COATS[(i * 7 + 3) % len(COATS)], SCARVES[(i * 3 + i // 5) % len(SCARVES)]
    s = UN.dress_as(s, f'overcoat {c[0]} {c[1]} {c[2]}' + (f', scarf {sc[0]} {sc[1]} {sc[2]}' if sc else ''))
    u = r.random()
    return s, ('board' if u < .34 else None) if sat else ('tall' if u < .82 else None)


K = 2                                    # the crowd is drawn once, at 2160 dots across, whatever size the film is made at, and scaled from there


def _crowd_cards(view):
    """The crowd for one camera (dict up, horizon, lens in the film's dots) at the size the film is being made at now, nearest row last."""
    import body as BY
    from PIL import Image
    C, z = _drawn(view), BY.SS / K
    if z == 1:
        return C
    key = (repr(view), z)
    if key not in _CARDS:
        def less(im, x, y):
            x0, y0 = int(math.floor(x * z)), int(math.floor(y * z))
            w, h = int(math.ceil((x + im.shape[1]) * z)) - x0, int(math.ceil((y + im.shape[0]) * z)) - y0
            box = (x0 / z - x, y0 / z - y, (x0 + w) / z - x, (y0 + h) / z - y)
            e = 4                                                        # clear dots round it, so that the box may run a little over
            big = np.zeros((im.shape[0] + 2 * e, im.shape[1] + 2 * e, 4), np.float32)
            big[e:-e, e:-e] = im
            big[..., :3] *= big[..., 3:] / 255.                          # weighed by how solid each dot is: no dark rim
            q = np.dstack([np.asarray(Image.fromarray(big[..., c]).resize((w, h), Image.LANCZOS if z > 1 else Image.BOX if z == .5 else Image.HAMMING, box=tuple(np.clip(v + e, 0, m) for v, m in zip(box, (big.shape[1], big.shape[0]) * 2)))) for c in range(4)])
            a = np.clip(q[..., 3:], 0, 255)
            return np.dstack([np.clip(q[..., :3] * 255. / np.maximum(a, 1), 0, 255), a]).round().astype(np.uint8), x0, y0
        _CARDS[key] = [dict(q, foot=(q['foot'][0] * z, q['foot'][1] * z), seat=q['seat'] and q['seat'] * z, cards=[less(*c) for c in q['cards']]) for q in C]
    return _CARDS[key]


def _drawn(view):
    """Every card of the crowd for one camera at K, kept on disk."""
    import hashlib
    import pickle

    k = K
    key = hashlib.md5(repr((view, k, ROWS, COATS, HAZE, DARK, 13)).encode()).hexdigest()[:12]
    if key in _CARDS:
        return _CARDS[key]
    f = os.path.join(os.path.dirname(HERE), 'out', f'auld_protest-crowd-{key}.pkl')
    if os.path.exists(f):
        _CARDS[key] = pickle.load(open(f, 'rb'))
        return _CARDS[key]
    import multiprocessing
    from concurrent.futures import ProcessPoolExecutor
    jobs, i = [], 0
    for d, n, sit in ROWS:
        ppm = view['lens'] * k / d
        r = np.random.default_rng(int(d * 10))
        gap = 1080 * k / ppm * 1.12 / n
        for j in range(n):
            x = (j - (n - 1) / 2) * gap + (gap * .25 if n % 2 else -gap * .25) + float(r.uniform(-.12, .12)) * gap
            jobs.append((i, d, ppm, 540 * k + x * ppm, view['horizon'] * k + view['up'] * ppm, float(r.uniform(-.22, .22)), float(r.uniform(0, 1)), bool(r.random() < sit), abs(x / d + .039) < .16))      # the last: right behind her sign (she stands at -.14, 3.6): no board there, its letters peeped out beside hers
            i += 1
    if multiprocessing.current_process().daemon or multiprocessing.parent_process() is not None:
        out = [_one(q) for q in jobs]
    else:
        with ProcessPoolExecutor(4 if view['lens'] * k < 2600 else 2, mp_context=multiprocessing.get_context('forkserver')) as ex:
            out = list(ex.map(_one, jobs, chunksize=4))
    out.sort(key=lambda q: -q['d'])
    os.makedirs(os.path.dirname(f), exist_ok=True)
    tmp = f'{f}.{os.getpid()}'
    pickle.dump(out, open(tmp, 'wb'))
    os.replace(tmp, f)
    _CARDS[key] = out
    return out


def _one(job):
    """One of the crowd, each drawing they need."""
    import blocks_crowd as BC
    import rustic
    rustic.wear(rustic.look_of('auld_protest'))
    i, d, ppm, ox, oy, late, beat, sat, clear = job
    cv2.setNumThreads(1)
    import places_parts              # noqa: F401  (first: places_estate and places_furniture read each other)
    import places_estate as PE
    from PIL import Image
    s, thing = _marcher(i, sat)
    thing = None if clear and thing == 'board' else thing
    who = f'marcher_{i}'
    B.CAST[who] = s
    r = np.random.default_rng(50 + i)
    sd = 'RL'[i % 2]
    words, ink = SAYS[int(r.integers(len(SAYS)))]
    high = float(r.uniform(1.20, 1.55))
    cards = []
    for q in range(4 if thing == 'tall' else 2):
        g = PO.sit(who, SEAT) if sat else PO.stand(who)
        g['ex'] = dict(say=(1, 5, 1, 4)[q], jaw=.6 * (q % 2))
        if thing == 'tall':
            g['arms'], g['held'] = {sd: 'stick', 'RL'[sd == 'R']: 'hang'}, {sd: dict(kind='tall', phase=q / 4, high=high)}
        elif thing:
            g['arms'], g['held'] = {'L': 'placard', 'R': 'placard'}, {k: dict(kind='board', two=True, words=words, ink=ink) for k in 'LR'}
        elif sat:
            g['arms'] = {'L': 'lap', 'R': 'lap'}
        G = FL.track(who, [g], view='front')[0]
        im, x0, y0 = _wide(BC, G, ppm, ox, oy, sat, thing == 'tall')
        far = [ROWS[0][0], ROWS[-1][0]]
        im = np.array(PE.nightfall(Image.fromarray(im), float(np.interp(d, far, DARK))))
        h = float(np.interp(d, far, [.02, .24]))
        im[..., :3] = np.round(im[..., :3] * (1 - h) + np.array(HAZE) * h).astype(np.uint8)
        cards.append((im, x0, y0))
    return dict(d=d, foot=(ox, oy), cards=cards, late=late, beat=beat, flag=thing == 'tall', seat=oy - SEAT * ppm if sat else None)


def _wide(BC, G, ppm, ox, oy, sat=False, tall_=False):
    """A card with room for a flag or a board: the crowd kit's own card is cut close round the body."""
    c = G['J']['P'][0]
    up, left, right = (1.60, .55, .55) if sat else (3.15, .60, 1.75) if tall_ else (2.05, .55, .55)
    w, h = int((left + right) * ppm), int((up + .12) * ppm)
    x0, y0 = int(ox + (c - left) * ppm), int(oy - up * ppm)
    at = ((x0 + w / 2 - ox) / ppm, (oy - y0 - h / 2) / ppm)
    im = []
    for bg in ((0, 0, 0), (255, 255, 255)):
        S = FL.Sheet((w, h), at, ppm, bg=bg)
        FL.shadow(S, G)
        if sat:
            FL.chair(S, 0., SEAT, col=METAL, front=True)
        FL.person(S, G)
        im.append(S.done().astype(np.float32))
    a = np.clip(1 - (im[1] - im[0]).mean(-1) / 255, 0, 1)
    col = np.where(a[..., None] > .004, im[0] / np.maximum(a[..., None], .004), 0)
    im = np.dstack([np.clip(col, 0, 255), a * 255]).round().astype(np.uint8)
    ys, xs = np.nonzero(im[..., 3])                                      # only the drawing itself is kept, and a little round it for the sway
    p = 6
    u, v, r_, b_ = max(0, xs.min() - p), max(0, ys.min() - p), xs.max() + p, ys.max() + p
    return im[v:b_, u:r_].copy(), x0 + int(u), y0 + int(v)


def crowd(t, view, sway=lambda t: 0., singing=True):
    """For a film's own extra(t): the crowd's rows, [(metres from the lens, draw(img), what tells one drawing from the next)]. view: dict(up=, horizon=, lens=) as the places file has them.
    sway: the song's own (FROM_PLAN.song.sway), so they go the way the singers in front go."""
    from PIL import Image
    C = _crowd_cards(view)
    n = int(round(t * 12)) // 2                                          # they move on every second picture, like the people in front
    t = n / 6.

    def row(d):
        def go(img):
            for q in (q for q in C if q['d'] == d):
                a = -LEAN * float(sway(t + q['late'] * .3)) * (1 + q['late'] * .8)      # nobody quite in step
                i = int((t * 2.2 + q['beat'] * 3) % 2) if singing else 0
                if q['flag']:
                    i = int((t * 2.4 + q['beat'] * 4) % 4)
                im, x0, y0 = q['cards'][i]
                p = Image.fromarray(im)
                c = (q['foot'][0] - x0, q['foot'][1] - y0)
                if q['seat'] is None:
                    e = int(abs(math.sin(math.radians(a))) * p.height) + 2      # room at the sides for the lean
                    p = p.transform((p.width + 2 * e, p.height), Image.AFFINE, (1, 0, -e, 0, 1, 0))
                    p = p.rotate(a, Image.BICUBIC, center=(c[0] + e, c[1]))
                    x0 -= e
                else:                                                      # sat: the chair and the legs stay put, he leans from the seat up
                    z, u = int(q['seat'] - y0), math.tan(math.radians(a))
                    up = p.transform(p.size, Image.AFFINE, (1, -u, u * z, 0, 1, 0), Image.BICUBIC).crop((0, 0, p.width, z))
                    p = p.copy()
                    p.paste(up, (0, 0))
                img.paste(p, (x0, y0), p)
        return go
    return [(d, row(d), ('crowd', d, n)) for d, *_ in ROWS]

# ------------------------------------------------------------------------------------------------ on a person
def _face(s, **new):
    """The same invented head with something about it changed (glasses, haircut, beard)."""
    a = list(FO.MADE[s['face']])
    base, hair, shape, nose, glasses, beard, skin, col = a[:8]
    k = dict(base=base[len('invented-'):], hair=hair, shape=shape, nose=nose, glasses=glasses, beard=beard, skin=skin, col=col, old=a[9] if len(a) > 9 else 0)
    k.update(new)
    return FO.head(**k)


def dress(s, words):
    head, *more = [q.strip() for q in words.split(',')]
    kind, *nums = head.split() or ['']
    s = dict(s)
    if kind == 'frock':
        import blocks_skirts as SK
        s.pop('short', None), s.pop('seam', None)
        s.update(wear='tucked_jumper', top=PINK, bare=True, tights=WHITE, shoes='pump', shoe=BLACK, skirt=dict(long=.60, flare=.045, col=PINK, kind='plain', belt=None, tuck=True, print=_hem))
        s['face'] = _face(s, glasses='rims')
        assert SK
    elif kind == 'senior':
        s.update(wear='tucked_jumper', top=WHITE, legs=INKY, shoe=BLACK)
        s['face'] = _face(s, glasses='shades')
    elif kind == 'vest':
        s.update(wear='tucked_jumper', top=WHITE, legs=INKY, shoe=BLACK)
    elif kind == 'armour':
        s.update(wear='plain_jumper', top=(40, 42, 52), legs=INKY, shoe=BLACK)
    elif kind == 'steward':
        s.update(wear='plain_jumper')
    elif kind == 'hivis':
        s.update(wear='plain_jumper', top=YELLOW, legs=INKY, shoe=BLACK)
    else:
        raise ValueError(f'flat: auld_protest {words!r}: frock, senior, hivis, vest, armour or steward')
    s.pop('short', None), s.pop('seam', None)
    s.update(kit='protest_' + kind, uni=dict(kind=kind, cap=kind in ('senior', 'hivis', 'vest') and 'no cap' not in more))
    return s
