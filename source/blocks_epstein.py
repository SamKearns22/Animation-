"""MAP  blocks_epstein: Jeffrey Epstein's ghost as in our film Midterminal (Auld Lang Syne, 31 Dec 2026): scorched, half see-through, in a short-sleeved polo, standing in the fire he brings with him. A people file needs only
`head: house epstein`: blocks_people finds this file by the head's name. Flat: he is one even tint over what is behind him (SEE), the flames are solid, hard-edged and move with the film's own clock.

  behind(S, G) ... before him: keeps the picture as it was (so he can be see-through), and lays the back row of flames
  over(S, G) ..... after him: makes him see-through, then the front row of flames round his legs and the small ones on him
  hold_both(F) ... his arms round the two men in front of him (Sam, 31 Dec: "Epstein in the middle with his hands round them both"): source/auld_trump.py
  tongue(...) .... one flame, three flat colours, its height and lean a function of time from its seed
His time: blocks_people.Actor.at puts the clock in the frame of anybody whose CAST entry says `clock` (f['t']).
"""
import math

import numpy as np

import blast
import blocks_body as B
import blocks_flat as FL
import blocks_shapes as SH
import blocks_uniforms as UN

POLO, TROUSERS = (92, 58, 48), (70, 48, 44)
NECK = (176, 94, 62)                            # in his open collar: his neck's own colour in references/faces/epstein/trace.py
SEE = .87                                       # how much of him there is; the rest is the room behind him
FIRE = ((206, 66, 30), (242, 134, 40), (252, 212, 104))                 # outside, middle, heart
s = dict({k: v for k, v in SH.shape('average', 'm').items() if k not in ('style', 'skin', 'hair', 'brow')}, face='epstein', top=POLO, legs=TROUSERS, shoe=(52, 38, 36), shirt=POLO, clock=1)
s = UN.dress_as(s, 'polo %d %d %d, plain' % POLO)
s.update(kit='epstein', hand=.80, arms=.92, uni=dict(s['uni'], badge=(122, 78, 62)))
B.SEVEN['epstein'] = s
B.CAST['epstein'] = dict(dict(style='none', hair=(158, 150, 142), brow=(62, 46, 40)), **s)

#       x (m from his middle), how tall (m), how wide (m), which tongue
BACK = ((-.33, .44, .095, 3), (-.22, .70, .110, 8), (-.08, .86, .120, 1), (.09, .78, .115, 12), (.22, .64, .105, 5), (.33, .40, .090, 10))
FRONT = ((-.28, .32, .095, 6), (-.15, .47, .105, 11), (.01, .38, .110, 2), (.15, .50, .105, 9), (.28, .30, .090, 14))
#       the joint it sits on, aside, up (m), how tall, how wide, which tongue
ON_HIM = (('shL', -.035, -.010, .130, .036, 4), ('elR', -.020, -.010, .105, .032, 7), ('hipR', -.030, .170, .110, .032, 13), ('shR', .030, .000, .115, .034, 10))
#       the fire at his back: it stands behind his shoulders and shows on both sides of his neck and head, so he burns in a close view too, where his legs are out of it (Sam, 31 Dec: "Close up on the shot")
AT_BACK = (('shR', -.075, -.06, .250, .062, 6), ('shR', -.005, -.05, .330, .070, 1), ('shR', .070, -.03, .270, .060, 11), ('shL', .080, -.06, .130, .055, 14), ('shL', -.012, -.05, .250, .070, 8), ('shL', -.065, -.03, .240, .058, 3))      # lower on this side: a tip showed over the shorter man's hair like a spike


def tongue(S, foot, high, wide, n, t, ink=1.):
    """One flame standing on `foot`: it grows, sinks and leans on its own slow, uneven clock."""
    w = lambda per, k: math.sin(2 * math.pi * t / per + n * k)                                # noqa: E731
    tall = high * (1 + .15 * w(.83 + .05 * (n % 5), 1.7) + .10 * w(.47 + .03 * (n % 3), 2.9))
    lean = .30 * w(1.31 + .07 * (n % 4), 2.3) + .16 * w(.61, 1.1)
    for k, col in enumerate(FIRE if wide > .026 else FIRE[:2]):
        q = blast.TONGUE[n % 16].copy()
        v, kh, kw = -q[:, 1], (1., .68, .38)[k], (1., .66, .36)[k]
        x = (q[:, 0] + lean * v ** 2) * wide * kw
        S.shape(S.poly(np.stack([foot[0] + x, foot[1] + v * tall * kh + .004 * k], 1)), col, ink if k == 0 else 0)


def _row(S, G, row, t, ink=1.):
    k, y = G['k'], min(G['anL'][1], G['anR'][1]) - .085 * G['k']
    x = (G['anL'][0] + G['anR'][0]) / 2
    for a, high, wide, n in row:
        tongue(S, (x + a * k, y - .012 * k * math.cos(a * 4)), high * k, wide * k, n, t, ink)


def _trial(S):
    return S.alone is not None or getattr(S, 'again', False)              # a trial drawing for his shape only, or an arm laid over again: no fire, no tint


def behind(S, G):
    G['s'] = dict(G['s'], skin=NECK)
    if _trial(S):
        return
    t, k = G['J']['F'].get('t', 0.), G['k']
    _row(S, G, BACK, t)
    for j, a, b, high, wide, n in AT_BACK:
        if j in G:
            tongue(S, np.asarray(G[j], float) + np.array([a, b]) * k, high * k, wide * k, n, t, .9)
    G['bare'] = S.im.copy()


def over(S, G):
    if _trial(S) or 'bare' not in G:
        return
    bare, t, k = G.pop('bare'), G['J']['F'].get('t', 0.), G['k']
    if (bare[::9, ::9] != bare[0, 0]).any():                            # alone on a clear page there is nothing to see through him
        him = (S.im != bare).any(-1)
        S.im[him] = np.round(S.im[him] * SEE + bare[him] * (1 - SEE)).astype(np.uint8)
    for j, a, b, high, wide, n in ON_HIM:
        if j in G:
            tongue(S, np.asarray(G[j], float) + np.array([a, b]) * k, high * k, wide * k, n, t, .85)
    _row(S, G, FRONT, t)


FL.KIT['epstein'] = dict(FL.KIT['polo'], behind=behind, over=over)


# ------------------------------------------------------------------------------------------------ an arm round each of the men in front of him
def hold_both(F):
    """F: the film (FROM_PLAN). In its plan `epstein hand L: on B` then means: his arm goes behind B, who stands nearer to us, and his hand lies on B's FAR shoulder. He stands further off than they do, so their bodies hide the arm by
    themselves. Returns extra(t) for the film's file: the two hands, on top of the shoulders they lie on, as everybody sways."""
    import blocks_auld_kyiv as KY
    import blocks_people as P
    was, deep = F.spot, []

    def spot(s, w, mk, sd, to, t, view):
        if to[0] != 'on' or to[1] not in F.cast or view != 'front':
            return was(s, w, mk, sd, to, t, view)
        if deep:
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
        q = max((G['sh' + j] for j in 'LR'), key=lambda j: abs(ox + j[0] - x))
        X, Y = cam.p(ox + q[0] * 1.02, od, o['up'] + q[1] + .045)
        X0, Y0 = cam.foot(x, d, mk['up'], F.hang(w, t))
        k = cam.ppm(d, mk['up'])
        return np.array([(X - X0) / k + (-.026 if sd == 'L' else .026), (Y0 - Y) / k - .030, d - od - .16])       # on the shoulder, not on the edge of it
    F.spot = spot

    def extra(t):
        st, out = F.state(t), []
        near = min(q['d'] for q in st['people']) - .3
        for p in st['people']:
            for sd in 'LR':
                a, b, _ = F.now(F.K[p['who']]['hand ' + sd], t)
                to = (b or a or {}).get('at')
                if to and to[0] == 'on' and to[1] in F.cast:
                    G, c = P.laid(p['who'], p['f'], p['view']), F.cast[p['who']]
                    X, Y, r = p['X'] + G['hand' + sd][0] / p['m'], p['Y'] - G['hand' + sd][1] / p['m'], B.hand_r(c) * G['k'] / p['m']
                    out.append((near, lambda im, X=X, Y=Y, r=r, skin=tuple(B.face_of(c).P['col']['skin']), m=p['m']: KY._hand(im, KY.B_cam(st), X, Y, r, skin, m), (round(X, 2), round(Y, 2), p['who'], sd)))
        return out
    return extra
