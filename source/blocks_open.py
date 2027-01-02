"""MAP  blocks_open: a suit worn unbuttoned (Sam, 2 Jan 2027, notes/archive/laps-left-over-job.md part 2). The passed suit, its two fronts hanging apart: the shirt and tie down to a belt between them, the trousers under that.
In a film's people file: `outfit: suit 52 58 70, tie 120 40 44, unbuttoned` (people.py, blocks_people). Stood, sat, on the way up, facing us, turned in, side on; from behind it is the same coat.

  wear(s, belt=None) ......... a suited person (CAST entry) with the coat undone
  front(S, G, m) ............. called by blocks_flat._torso before the coat is painted: paints what shows between the fronts, returns the coat without it
  lapels(s, n) ............... the coat's own drawing (blocks_wear.two_piece's pieces, for an open coat)
  side(S, G, m) .............. the same, side on
References: references/sitting/front-stool-jacket-open.jpg, front-sofa-jacket-open.jpg, turned-left-chair-suit-open.jpg
"""
import cv2
import numpy as np

import blocks_body as B
import blocks_flat as FL
from blocks_body import dk

BELT, WAIST = .038, .068                                         # how deep the belt is; where its top sits over the hips
ROLL = .165                                                      # where the lapels end: the button that is undone
#          height over the hips: half the opening between the two fronts
OPENING = ((.560, 1.07, .006), (.462, 1., .012), (.400, .90, .008), (.300, .80, .006), (.165, .80, .006), (.100, .86, .008), (.030, .94, .010), (-.060, 1.02, .014), (-.095, 1.07, .016), (-.113, 1.18, .018), (-.124, 1.38, .022), (-.131, 1.75, .030), (-.160, 2.30, .040))


def wear(s, belt=None):
    if s['wear'] != 'two_piece':
        raise ValueError('only a suit can be worn open (outfit: suit ...)')
    if s.get('design') not in (None, 'two_piece') or FL._kit(s, 'paint'):
        raise ValueError('this suit has its own drawing and is only drawn buttoned')
    return dict(s, unbuttoned=True, belt=s.get('belt') or belt or (44, 36, 32))


def gap(s, y, n):
    """Half the opening at a height, metres; n: half the neck's width."""
    t = np.array(OPENING)[::-1]
    return np.interp(y, t[:, 0], t[:, 1] * n + t[:, 2]) * (1 + 2.2 * s.get('belly', 0.) * np.exp(-((np.asarray(y, float) - .10) / .16) ** 2))


def _hole(S, G, n, more=0.):
    """What shows between the fronts, as a mask (more: under their edges too)."""
    import blocks_sat
    ys = np.r_[np.linspace(.56, .17, 18), np.linspace(.15, -.160, 32)]
    x = gap(G['s'], ys, n) + more
    wide = 1 + (G['s']['wide'] - 1) * np.clip(x / .09, 0, 1)
    ys = np.where(ys < .1, .1 - (.1 - ys) * (1 - .13 * G.get('sat', 0.)), ys)                       # (sat, a coat's hem is nearer: blocks_sat.drape's own measure)
    R = np.stack([x * wide, ys], 1)
    to = (lambda p: blocks_sat.drape(G, p)) if G.get('sat') else (lambda p: FL.body(G, p))
    a, b = to(R), to(R * [-1, 1])
    return S.poly(np.vstack([a, b[::-1]])), a, b


def front(S, G, m):
    """Shirt, tie, belt and the top of the trousers, in the picture; the coat's mask without them, and the mask of the two together."""
    s, n = G['s'], FL._neck_w(G)
    hole, a, b = _hole(S, G, n)
    at = lambda p: FL.body(G, p)                                                                   # noqa: E731
    box = lambda y0, y1, x_=.30: S.poly(np.vstack([at([(x, y0) for x in np.linspace(-x_, x_, 9)]), at([(x, y1) for x in np.linspace(x_, -x_, 9)])]))      # noqa: E731
    between = _hole(S, G, n, .016)[0]
    under = between & (m | box(WAIST - BELT, .20))                                  # (sat, a buttoned coat parts just under its button: the shirt goes on down)
    shirt = under & box(WAIST - .004, .60)
    w = float(gap(s, WAIST, n)) * max(1., s['wide']) + .05
    S.fill(under & box(WAIST - .002, -.05, w), s['legs'])
    S.fill(shirt, s['shirt'])
    if s.get('tie'):
        t = s['tie']
        tip = WAIST - .012
        p = [(w, y) for w, y in ((.0115, .464), (.017, .41), (.023, .34), (.028, .27), (.032, .20), (.0345, .13), (.0345, tip + .040), (0, tip))]
        q = at(FL._curve(np.array(p[:-1]), False)), at(FL._curve(np.array(p[:-1]), False) * [-1, 1])
        tie = S.poly(np.vstack([q[0], at([p[-1]]), q[1][::-1]])) & under
        S.shape(tie, t, .85)
        if s.get('tie_dots'):
            for i, y in enumerate(np.arange(tip + .030, .452, .0088)):
                w = float(np.interp(y, [.06, .10, .13, .20, .27, .34, .41, .464], [.008, .030, .0345, .032, .028, .023, .017, .0115])) - .0040
                for x in (np.arange(-3, 4) + .5 * (i % 2)) * .0105:
                    if abs(x) < w:
                        S.fill(S.disc(at([(x, y)])[0], .0023 * G['k']) & tie, s['tie_dots'])
    else:                                                                                          # an open neck: skin above the top button, the shirt's own buttons below it
        S.fill(S.poly(at([(-n - .004, .520), (n + .004, .520), (0, .365)])) & under, B.face_of(s).P['col']['shade'])
        S.line(at([(0, .365), (0, WAIST)]), .7, clip=under)
        for y in np.arange(.320, WAIST + .03, -.070):
            S.shape(S.disc(at([(-.006, y)])[0], .0042 * G['k']), dk(s['shirt'], .86), .5)
    if G.get('sat'):                                                                               # the trousers between the fronts are one cloth with one seam, whatever the coat used to hide there
        _one_cloth(S, G, between, at)
    band = lambda x0, x1, y0, y1: S.poly(np.vstack([at([(x, y0) for x in np.linspace(x0, x1, 7)]), at([(x, y1) for x in np.linspace(x1, x0, 7)])]))      # noqa: E731
    y, h = WAIST, BELT
    S.shape(band(-w, w, y, y - h), s['belt'], .8, clip=under)
    S.shape(band(-.022, .022, y - .002, y - h + .002), (206, 178, 96), .8)
    S.shape(band(-.012, .012, y - .010, y - h + .010), s['belt'], .6)
    coat = m & ~hole
    N, lab, st, _ = cv2.connectedComponentsWithStats((coat > 127).astype(np.uint8))                # what is left of a front hangs from its shoulder: a scrap of hem on the thigh is nothing
    high, least = box(.12, .60) > 0, .003 * (G['k'] * S.px) ** 2
    edge = lambda q: q[0] == 0 or q[1] == 0 or q[0] + q[2] == S.W or q[1] + q[3] == S.H            # noqa: E731  (cut off by the picture's own edge)
    drop = [i for i in range(1, N) if st[i, 4] < least and not edge(st[i]) and not (high & (lab == i)).any()]
    if drop:
        coat[cv2.dilate(np.isin(lab, drop).astype(np.uint8), np.ones((5, 5), np.uint8)) > 0] = 0
    return coat, np.minimum(np.maximum.accumulate(m, 1), np.maximum.accumulate(m[:, ::-1], 1)[:, ::-1]) if G.get('sat') else m                               # (and the whole of him, with no slot between the fronts for an arm's own mending to fill)


def _one_cloth(S, G, where, at):
    if G['J']['F'].get('four') or G['J']['F'].get('floor_sat'):
        return
    col, k = np.array(G['s']['legs'], int), G['k']
    like = (np.abs(S.im.astype(int) - col).max(-1) < 14).astype(np.uint8) * 255
    S.im[((where > 0) & (FL._close(like, 2.2 * S.lw) > 0) & (like == 0))] = col
    import blocks_sat
    a = at([(0., WAIST - BELT)])[0]
    b = G.get('fly')
    if b is None:                                                                                  # nearly up: straight down, to the top of the daylight between his legs
        up = -B.unit(blocks_sat.crotch(G) - a)
        for i in range(int(.24 * k * S.px)):
            x, y = np.round(S.pt(a - up * i / S.px)).astype(int)
            if not (0 <= x < S.W and 0 <= y < S.H) or i > .03 * k * S.px and np.abs(S.im[y, x].astype(int) - col).max() > 30:
                break
        b = a - up * i / S.px
    S.line(blocks_sat._walk([a, a * .45 + b * .55 + [0, .004 * k], b], 12), .8)


def lapels(s, n):
    """The coat's drawing, as blocks_wear's designs: points (x across, y up), colours, pens."""
    f, top, D = s['sex'] == 'f', s['top'], []
    mir = lambda p: [(-x, y) for x, y in p]                                                        # noqa: E731
    dbl = lambda *p: [q for q in p for _ in (0, 1)]                                                # noqa: E731
    a, k, g = n + .010, .9 if f else 1, lambda y: float(gap(dict(s, belly=0.), y, n))
    lap = [(a, .503), (a, .503), (a + .020 * k, .478), (a + .032 * k, .432), (a + .032 * k, .432), (a + .010 * k, .427), (a + .010 * k, .427), (a + .036 * k, .404), (a + .036 * k, .404), (a + .032 * k, .350),
           (g(.25) + .024 * k, .25), (g(ROLL) + .004, ROLL), (g(ROLL) - .001, ROLL - .004), (g(ROLL) - .001, ROLL - .004)] + [(g(y) - .001, y) for y in np.linspace(ROLL + .03, .455, 8)]
    D += [dict(p=q, c=top, w=1) for q in (mir(lap), lap)]
    for y in (ROLL - .022, ROLL - .105) if not f else (ROLL - .022,):                            # its buttons on one front, their holes on the other
        x, h = g(y) + .015, g(y) + .006
        D.append(dict(p=[(-x + .0055 * np.cos(t), y + .0055 * np.sin(t)) for t in np.linspace(0, 2 * np.pi, 13)[:-1]], c=dk(top, .55), w=.6))
        D.append(dict(p=[(h, y), (h + .016, y)], closed=0, w=.7, raw=1))
    if s.get('square'):
        D.append(dict(p=dbl((.120, .352), (.117, .369), (.129, .375), (.139, .367), (.152, .382), (.159, .369), (.156, .357)), c=s['square'], w=.8))
    if not f:
        x = .035 if s.get('square') else .008
        D.append(dict(p=dbl((.082 + x, .352), (.122 + x, .360), (.123 + x, .350), (.083 + x, .342)), c=top, w=.7))
    if s.get('pin'):
        from blocks_wear import pin_face
        D += [dict(p=q, w=w, **(dict(c=c) if c else {}), **({} if closed else dict(closed=0)), **({} if smooth else dict(raw=1))) for q, c, w, closed, smooth in pin_face(-.120, .366)]
    flap = dbl((.092, .032), (.150, .037), (.152, .005), (.093, -.001))
    D += [dict(p=q, c=top, w=.8, sheet=1) for q in (flap, mir(flap))]
    return D


def side(S, G, m):
    """Side on: the coat's front edge hangs back from the chest and the belly; the shirt and tie show in front of it down to the belt, and the trousers below."""
    s, g, k = G['s'], G['face'], G['k']
    f = lambda y: FL._w(G, min(y, .455))[1]                                                         # noqa: E731
    at = lambda p: FL.body(G, np.array(p, float) * [g, 1])                                         # noqa: E731
    d = int(round(.036 * k * S.px))
    low = np.roll(m, -g * d, 1)                                                                    # the same coat, this much further back: what it leaves is the strip its front edge has given up
    if g > 0:
        low[:, S.W - d:] = 0
    else:
        low[:, :d] = 0
    belt = at([(-.5, WAIST), (.6, WAIST), (.6, .9), (-.5, .9)])
    above = S.poly(belt)
    strip = m & ~low
    chest = S.poly(at([(f(y) + .05, y) for y in np.linspace(.49, .30, 8)] + [(f(y) - .036 - .010 * max(0., (y - .30) / .19), y) for y in np.linspace(.30, .49, 8)]))
    strip = (strip & S.poly(at([(0., -.4), (.7, -.4), (.7, .47), (0., .47)]))) | (m & chest)
    strip = strip & S.poly(at([(f(.30) - .060, -.4), (.9, -.4), (.9, .52), (f(.455) - .060, .52)]))
    th = FL._throat(G)
    S.fill(strip & above, s['shirt'])
    legs = strip & ~above
    near = G.get('near_leg')
    sat = FL._lift(G) > .3
    legs = legs & ~near if near is not None else legs
    if sat:                                                                                       # sat, the crease of his hip; stood, the trousers are there already (blocks_flat._seat_side)
        S.fill(legs, s['legs'])
    if s.get('tie'):
        tie = m & above & S.poly(at([(f(y) + .05, y) for y in np.linspace(.49, WAIST, 14)] + [(f(y) - .014, y) for y in np.linspace(WAIST, .49, 14)]))
        S.shape(tie & strip, s['tie'], .7)
    else:
        S.fill(m & S.poly(at([(f(.40) + .02, .372), (f(.40) - .004, .380), (f(.455) - .05, .50), (.2, .50)])), B.face_of(s).P['col']['shade'])
    band = strip & S.poly(at([(-.5, WAIST), (.6, WAIST), (.6, WAIST - BELT), (-.5, WAIST - BELT)]))
    if near is not None and sat:                                                      # sat, his thigh is in front of the belt
        band = band & ~near
    if band.any():
        S.shape(band, s['belt'], .8, soft=.6 * S.ss)
    coat = m & ~strip
    edge = cv2.dilate(strip & above | (legs if sat else S.mask()), np.ones((2 * int(S.lw) + 1,) * 2, np.uint8))
    for e in S.edge(m):
        S.stroke(e, 1, clip=edge, closed=True)
    S.shape(coat, s['top'], 1., soft=.010 * k * S.px if sat else None)
    bot = ROLL
    inn = lambda y: f(y) - .036 - .010 * max(0., (y - .30) / .19)                                   # noqa: E731
    lap = [(f(.455) - .058, .505), (f(.455) - .060, .47), (f(.42) - .084, .425), (f(.42) - .084, .425), (f(.41) - .058, .420), (f(.41) - .058, .420), (f(.39) - .078, .395), (f(.39) - .078, .395), (f(.30) - .062, .30), (inn(bot), bot)]
    if th and s.get('tie'):
        lap = [(min(x, x + (th[0] - .040 - (f(.455) - .058)) * float(np.clip((y - .36) / .10, 0, 1))), y) for x, y in lap]
    S.line(at(FL._curve(np.array(lap), False)), .85, clip=coat)
    if FL._bend_hip(G) < 30:
        S.line(at(FL._curve(np.array([(.020, .030), (.020, .030), (-.055, .036), (-.055, .036), (-.055, .006), (-.055, .006), (.020, .000), (.020, .000)]))), 1.05, clip=coat)
    return coat
