#!/usr/bin/env python3
"""MAP  toys: a grown man's toys and how he flies them (First Strike, 28 Dec 2026; Sam: "big 'playing with toys at Christmas' energy. Big 'here comes the aeroplane' as someone feeds a baby vibes").
Our own designs, no brand. Real toy sizes: the missile 25 cm long, the drone 30 cm across (a little copy of references/first-strike/sam-4-cuban-drone.jpg).

  HELD (blocks_flat) ... toymissile, toydrone, toyjet (an F-16): in a fist. how: ang (degrees: 0 nose to the right of the picture, + is up), way (-1: the nose to the left, its top still up), big (nearer to us)
  IN A PLAN (film_plan), anybody facing us and standing:
    A plays: aeroplane | dive from "action"            one arm up, the missile in slow, coaxing up-and-down swoops towards us; on the word it dives. His other hand is the plan's own (`hand L: on the lectern`)
    A plays: toys big | hit from "neutralised"         on his toes, a missile in his right hand chasing an F-16 in his left in quick loops; on the word it hits it; then he holds still, out of breath and happy
    A plays: toys near | hit from "dear"           the same chase in front of his own chest, elbows down, for a close shot of several people
    A plays: toys sat                              SAT on something, facing us or turned a little in (This Again, 2 Jan): the F-16 zooming in one wide sweeping arc after another, turning over at each end, his eyes on it all the way
                                                       and his head a beat behind them (Sam, 2 Jan: "following the plane around with his eyes"); a missile noses after it. He may talk all through; the same from the start of every shot
    A plays: toys held                             SAT, both toys held still in front of him, hardly breathing: his eyes and head are the plan's (`looks: at trump`)
    A plays: press | serious from "luckily" -.2 | dive from "action" | play from "action" +.9          the official and the boy (Sam, 28 Dec): between sentences he plays, eyes on the toy; while he speaks he faces us, chin
                                                       up, and the toys act out what he says with nobody at home in his face. `press` starts playing with the missile; `press big` with both toys, and has two more:
                                                       `show from "terrorists"` (he holds the F-16 up) and `hit from "neutralised"` (the missile gets it, it drops its nose and hangs there; he glances, and goes on)
    A plays: nothing from TIME                         down again
  flight(name, u, beat) ... where hands and toys are u seconds in (beat: the word's own seconds, None: it never comes): dict(hands, toys, eyes, nod, turn, lean, bounce, shrug); metres from between his feet, for a man of 1.8 m
  THE RULE OF BOTH MOVES (check() measures it): the toys go in arcs in the air, out in front and to the sides; both hands always above 1.24 m, no part of a toy below a lectern's top (1.15 m) or near his mouth.

    python3 source/toys.py check          the rule, measured on every drawing of both moves
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import blocks_body as B                 # noqa: E402
import blocks_flat as FL                # noqa: E402

RED, WHITE, YELLOW, BLUE, DARK, CREAM = (206, 52, 44), (240, 236, 224), (240, 190, 56), (58, 104, 168), (56, 54, 58), (236, 220, 184)
MOVES = {'aeroplane': 'dive', 'toys big': 'hit', 'toys near': 'hit', 'toys sat': 'hit', 'toys held': 'hit'}        # each move and the thing that happens in it on a word
PRESS = ('press', 'press big')                          # the official and the boy: any of CUES, in any order, each on its word
CUES = ('serious', 'play', 'dive', 'show', 'hit')
SAT = ('toys sat', 'toys held')                                     # the moves for somebody sat down: their heights are metres over the SEAT, and film_plan adds the seat's own height
OWN = {}                                                # a move that belongs to one person's own file (blocks_trump's medal): name -> fn(u, beat); its name and its word go in MOVES


# ------------------------------------------------------------------------------------------------ the two toys
def _put(G, sd, how, lift=0.):
    """Dots of the toy's own plane (x towards its nose, y up, metres) into the picture, the grip on the hand."""
    a, w, q = math.radians(how.get('ang', 0.)), how.get('way', 1), how.get('big', 1.) * SIZE
    X, Y = np.array([math.cos(a) * w, math.sin(a)]), np.array([-math.sin(a) * w, math.cos(a)])
    return lambda p: G['hand' + sd] + ((np.asarray(p, float) + [0, lift]) @ np.stack([X, Y])) * q


def _fist(S, G, sd, how):
    if not how.get('free'):
        S.shape(S.disc(G['hand' + sd], B.hand_r(G['s']) * G['k'] * .98), B.face_of(G['s']).P['col']['skin'], .9)


MISSILE = dict(                                           # every shape in metres, the grip at 0 0
    fin_far=[(-.112, .012), (-.112, .056), (-.090, .060), (-.050, .024)], fin_near=[(-.112, -.012), (-.112, -.056), (-.090, -.060), (-.050, -.024)],
    pipe=[(-.118, -.015), (-.100, -.017), (-.100, .017), (-.118, .015)],
    body=[(-.104, -.026), (.078, -.029), (.078, .029), (-.104, .026)],
    nose=[(.076, -.030), (.076, -.030), (.104, -.026), (.127, -.012), (.134, 0), (.127, .012), (.104, .026), (.076, .030), (.076, .030)],
    band=[(.052, -.0287), (.066, -.029), (.066, .029), (.052, .0287)], fin=[(-.112, -.007), (-.056, -.004), (-.056, .004), (-.112, .007)])
SIZE = .68                                               # both toys, beside the shapes' own metres: 17 cm and 15 cm long (Sam, 28 Dec: "everything should be normal and logical, proportioned"; at 1 the missile was longer than his head is wide)
_K = .60                                                  # the drone is seen from a little above: its wings are drawn that much of their length
DRONE = dict(
    wing=[(.052, .010), (-.052, .150 * _K), (-.088, .150 * _K), (-.050, .010)], tip=[(-.050, 0), (-.094, 0), (-.100, .044), (-.072, .044)],
    body=[(-.080, -.016), (-.080, .016), (-.040, .026), (.030, .027), (.080, .021), (.080, -.021), (.030, -.027), (-.040, -.026)],
    nose=[(.078, -.0215), (.078, -.0215), (.104, -.014), (.118, 0), (.104, .014), (.078, .0215), (.078, .0215)], hatch=[(-.018, .004), (.040, .005), (.036, .017), (-.014, .016)])


def toymissile(S, G, sd, how):
    at = _put(G, sd, how)
    P = lambda n: S.poly(at(MISSILE[n]))                                                     # noqa: E731
    for n, c in (('fin_far', RED), ('fin_near', RED), ('pipe', DARK), ('body', WHITE), ('band', YELLOW), ('fin', RED)):
        S.shape(P(n), c, .85)
    S.shape(S.poly(at(FL._curve(MISSILE['nose']))), RED, .9)
    _fist(S, G, sd, how)


def toydrone(S, G, sd, how):
    at = _put(G, sd, how, .026)
    flip = lambda p: [(x, -y) for x, y in p]                                                # noqa: E731
    fin = lambda sg: [(x, y + sg * .150 * _K) for x, y in DRONE['tip']]                       # noqa: E731
    a = how.get('spin', 0.)
    S.shape(S.poly(at([(-.084, -.034 * math.cos(a) - .005), (-.084, .034 * math.cos(a) + .005), (-.091, .034 * math.cos(a) + .005), (-.091, -.034 * math.cos(a) - .005)])), DARK, .7)      # its little propeller
    S.shape(S.poly(at(DRONE['wing'])), CREAM, .85)
    S.shape(S.poly(at(fin(1))), CREAM, .85)
    S.shape(S.poly(at(flip(DRONE['wing']))), CREAM, .85)
    S.shape(S.poly(at(FL._curve(DRONE['body']))), CREAM, .85)
    S.shape(S.poly(at(DRONE['hatch'])), DARK, .7)
    S.shape(S.poly(at(FL._curve(DRONE['nose']))), DARK, .85)
    S.shape(S.poly(at(fin(-1))), CREAM, .85)
    S.shape(S.disc(at([(-.084, -.150 * _K + .024)])[0], .0095 * how.get('big', 1.)), BLUE, .6)
    _fist(S, G, sd, how)


# A toy F-16, seen from the side and a little above. What says F-16: one tall swept tail, a bubble canopy, the air intake under the chin, cropped wings with a missile on each tip, one round exhaust.
JETSIZE = 1.95                                           # beside the shapes' own metres, after SIZE: 23 cm long, a die-cast one on a boy's shelf
JET = dict(
    far_wing=[(.016, .012), (-.022, .044), (-.040, .044), (-.040, .012)], far_rail=[(-.048, .0425), (-.010, .0425), (-.003, .045), (-.010, .0475), (-.048, .0475)],
    far_tail=[(-.066, .008), (-.088, .024), (-.100, .024), (-.094, .008)],
    pipe=[(-.086, -.0105), (-.108, -.0075), (-.108, .0085), (-.086, .0125)],
    fin=[(-.034, .015), (-.050, .024), (-.080, .068), (-.100, .068), (-.092, .012)], stripe=[(-.0733, .058), (-.080, .068), (-.100, .068), (-.0981, .058)],
    body=[(-.090, .0125), (-.040, .0165), (.012, .0185), (.052, .0125), (.084, .0065), (.108, .0005), (.084, -.0065), (.050, -.0085), (.046, -.0195), (.012, -.0205), (-.040, -.0165), (-.090, -.0105)],
    nose=[(.078, .0078), (.095, .0042), (.112, .0002), (.095, -.0042), (.078, -.0070)],
    mouth=[(.0475, -.0080), (.0540, -.0110), (.0520, -.0205), (.0420, -.0215), (.0385, -.0150)],
    glass=[(.060, .0112), (.050, .0235), (.036, .0280), (.022, .0250), (.010, .0180), (.032, .0145)],
    wing=[(.022, -.0040), (-.026, -.0440), (-.047, -.0440), (-.046, -.0060)], rail=[(-.058, -.0470), (-.016, -.0470), (-.006, -.0440), (-.016, -.0410), (-.058, -.0410)],
    tail=[(-.066, -.0030), (-.094, -.0240), (-.108, -.0240), (-.098, -.0040)])
GREY, GREY2, GLASS = (168, 176, 186), (142, 151, 163), (74, 92, 112)


def toyjet(S, G, sd, how):
    """Its belly sits on his fingers and all of it is in front of them, so nothing of its shape is hidden (the drone's middle was behind his fist, and nobody could tell what it was: Sam, 28 Dec)."""
    put = _put(G, sd, how)
    at = lambda p: put((np.asarray(p, float) + [.012, .020]) * JETSIZE)                       # noqa: E731
    P = lambda n: S.poly(at(JET[n]))                                                         # noqa: E731
    _fist(S, G, sd, how)
    for n, c, w in (('far_tail', GREY2, .7), ('far_rail', WHITE, .6), ('far_wing', GREY2, .8), ('pipe', DARK, .8), ('fin', GREY, .85), ('stripe', RED, .7), ('body', GREY, .9), ('nose', DARK, .7), ('mouth', DARK, .7), ('glass', GLASS, .8),
                    ('tail', GREY2, .8), ('rail', WHITE, .7), ('wing', GREY2, .85)):
        S.shape(P(n), c, w)
    c, r = np.array([-.0215, -.0225]), .0088                                                  # a white star in a blue disc on the wing, squashed as the wing is
    S.shape(S.poly(at([c + [r * math.cos(g) * 1.0, r * .85 * math.sin(g)] for g in np.linspace(0, 2 * math.pi, 21)[:-1]])), (44, 62, 110), .4)
    S.shape(S.poly(at([c + np.array([math.cos(g), .85 * math.sin(g)]) * r * (.86 if i % 2 == 0 else .36) for i, g in enumerate(math.pi / 2 + np.arange(10) * math.pi / 5)])), WHITE, 0)


FL.HELD.update(toymissile=toymissile, toydrone=toydrone, toyjet=toyjet)


# ------------------------------------------------------------------------------------------------ the two moves
def ease(u):
    u = float(np.clip(u, 0, 1))
    return u * u * (3 - 2 * u)


def mix(a, b, u):
    return {k: (np.asarray(a[k], float) * (1 - u) + np.asarray(b[k], float) * u) for k in a}


def _one(x, y, ang, big, z=.20):
    return dict(p=np.array([x, y, z]), ang=float(ang), big=float(big))


SWOOP = 1.5                                                # seconds from the top of one swoop to the top of the next


def _swoop(u):
    f = 2 * math.pi * u / SWOOP
    near = (1 - math.cos(f)) / 2                          # nearest to us at the bottom of the scoop
    return _one(-.37 + .085 * math.sin(f - .55), 1.500 + .105 * math.cos(f), -28 * math.sin(f), 1.0 + .07 * near, .20 + .10 * near)


def aeroplane(u, beat=None):
    up, low = _one(-.40, 1.630, 18, 1.0, .18), _one(-.25, 1.340, -40, 1.12, .32)
    m = _swoop(u)
    if beat is not None and u > beat - .34:               # drawn back and up before it, then down and at us
        m = mix(_swoop(min(u, beat)), up, ease((u - beat + .34) / .30)) if u <= beat else mix(up, low, ease((u - beat) / .36) ** .8)
    x, y = m['p'][:2]
    late = beat is not None and u > beat
    return dict(hands={'R': m['p']}, toys={'R': dict(kind='toymissile', ang=round(float(m['ang']), 1), big=round(float(m['big']), 3))}, eyes=_eyes(x + .04, y), nod=float(-(y - 1.50) * 22.), turn=float(np.clip(x * 38, -15, 15)),
                lean=2. + 1.5 * float(np.clip((m['big'] - 1.) / .12, 0, 1.)), bounce=.0, shrug=.012 if not late else .022)


def _eyes(x, y):
    """The eyes on a thing at x, y (metres): they lead, the head turns with them, so they never sit in the corners (it looked shifty)."""
    return float(np.clip(x / .50, -1, 1)) * .55, float(np.clip((y - 1.66) / .32, -1, 1)) * .75


LOOP, LAG = 1.0, 1.05                                      # seconds a loop takes; how far behind the drone the missile is (radians)
HOP = .42                                                  # seconds between two bounces


def _loops(u):
    f = 2 * math.pi * u / LOOP
    sway = .025 * math.sin(2 * math.pi * u / 2.3)          # the whole chase drifts from side to side: no two loops the same
    g = f - LAG
    d = _one(.350 + sway * .6 + .060 * math.cos(f), 1.500 + .085 * math.sin(f), 30 * math.cos(f), 1.0, .24)
    m = _one(-.345 + sway + .070 * math.cos(g), 1.475 + .095 * math.sin(g), 34 * math.cos(g), 1.0, .24)
    return m, d


def toys_big(u, beat=None):
    m, d = _loops(u)
    t = 1e9 if beat is None else u - beat
    wind = (_one(-.36, 1.400, -8, 1.0, .24), _one(.34, 1.390, 8, 1.0, .24))                          # the last look before it strikes
    hit = (_one(.040, 1.270, 4, 1.0, .30), _one(.205, 1.285, 6, 1.0, .28))                # nose on tail, in front of his tie
    if beat is not None and t > -.62:
        b = min(u, beat - .24)
        m0, d0 = _loops(b)
        if t <= -.24:
            q = ease((t + .62) / .34); m, d = mix(m0, wind[0], q), mix(d0, wind[1], q)
        elif t <= 0:
            q = ((t + .24) / .24) ** 1.6; m, d = mix(wind[0], hit[0], q), mix(wind[1], hit[1], q)
        else:                                              # knocked up and over, still in his fist; the missile springs back
            q = 1 - math.exp(-t * 9)
            ring = math.exp(-t * 3.2) * math.sin(t * 17)
            m = mix(hit[0], _one(-.33, 1.420, 8, 1.0, .24), q)
            d = mix(hit[1], _one(.36, 1.530, -64, 1.0, .24), q)
            m['p'][1] += .018 * ring; d['p'][1] += .030 * ring; d['ang'] += 20 * ring
    still = 0. if beat is None else ease((t - .55) / .45)                                    # the bouncing dies down into breath
    hop = abs(math.sin(math.pi * u / HOP))
    big = 1.6 * math.exp(-t * 2.6) if 0 < t < 9 else 1.
    breath = math.sin(2 * math.pi * u / .62)
    at = (m['p'] * .35 + d['p'] * .65) if t < 0 or t > 1e8 else d['p'] * (1 - still) + np.array([.0, 1.70, 0]) * still      # his eyes: on the chase, on the hit, then up at us
    return dict(hands={'R': m['p'], 'L': d['p']}, toys={'R': dict(kind='toymissile', ang=round(float(m['ang']), 1), big=round(float(m['big']), 3)),
                                                      'L': dict(kind='toyjet', ang=round(float(d['ang']), 1), big=round(float(d['big']), 3))},
                eyes=_eyes(at[0], at[1]), nod=float(-(at[1] - 1.52) * 20.) - 1.5 * hop * (1 - still), turn=float(np.clip(at[0] * 38, -14, 14)), lean=2.,
                bounce=.022 * hop * (1 - still) * big + .004 * breath * still, shrug=.014 * (1 - still) + (.008 + .008 * breath) * still)


SNAP, LET = .20, .34                                       # seconds he takes to be the official again; to be the boy


def press(u, cues, big=False):
    """The official and the boy, u seconds in. cues: [(one of CUES, its second)]."""
    at = lambda n: [t for c, t in cues if c == n]                                     # noqa: E731
    w = 0.                                                                               # 0 the boy, 1 the official
    for c, t in sorted((q for q in cues if q[0] in ('serious', 'play')), key=lambda q: q[1]):
        if u > t:
            w = w + (1 - w) * ease((u - t) / SNAP) if c == 'serious' else w * (1 - ease((u - t) / LET))
    # the boy
    v = u if big else u * 1.2
    m0, d0 = _loops(v) if big else (_swoop(v), _one(.35, 1.36, 14, 1.0, .24))
    hop = abs(math.sin(math.pi * u / HOP))
    c0 = m0['p'] * .35 + d0['p'] * .65 if big else m0['p'] + np.array([.04, 0, 0])
    # the official: toys held still like papers, one small beat of the hand now and then
    beat = .012 * max(0., math.sin(2 * math.pi * u / 1.3))
    m1, d1 = _one(-.325, 1.300 + beat, 14, 1.0, .26), _one(.325, 1.300 + beat * .5, 14, 1.0, .26)
    look = 0.
    for t in at('dive'):                                                                 # up and back, then down at us, his eyes never leaving us
        if u > t - .46:
            up, low = _one(-.390, 1.600, 16, 1.0, .20), _one(-.250, 1.345, -40, 1.10, .32)
            m1 = mix(m1, up, ease((u - t + .46) / .40)) if u <= t else mix(up, low, ease((u - t) / .30) ** .8)
            if u > t + .75:
                m1 = mix(m1, _one(-.325, 1.300, 14, 1.0, .26), ease((u - t - .75) / .4))
    for t in at('show'):
        if u > t:
            d1 = mix(d1, _one(.345, 1.500, 10, 1.05, .28), ease((u - t) / .30))
    for t in at('hit'):
        if u > t - .50:
            a, b = (_one(-.380, 1.440, -4, 1.0, .24), _one(.345, 1.480, 10, 1.04, .28)), (_one(.040, 1.290, 4, 1.0, .30), _one(.205, 1.305, 6, 1.0, .28))
            if u <= t - .20:
                q = ease((u - t + .50) / .30); m1, d1 = mix(m1, a[0], q), mix(d1, a[1], q)
            elif u <= t:
                q = ((u - t + .20) / .20) ** 1.6; m1, d1 = mix(a[0], b[0], q), mix(a[1], b[1], q)
            else:                                                                        # the missile goes back to its place; the drone drops its nose and hangs there
                q, k = 1 - math.exp(-(u - t) * 8), math.exp(-(u - t) * 4) * math.sin((u - t) * 15)
                m1, d1 = mix(b[0], _one(-.325, 1.300, 14, 1.0, .26), q), mix(b[1], _one(.335, 1.345, -66, 1.0, .26), q)
                d1['ang'] += 16 * k
            look = ease((u - t - .12) / .10) * (1 - ease((u - t - .55) / .12))           # one glance at it
    pan = 6. * math.sin(2 * math.pi * u / 3.8)                                           # slowly along the rows of reporters
    e0, e1 = np.array(_eyes(c0[0], c0[1])), np.array([-pan * .012, 0.]) * (1 - look) + np.array(_eyes(.335, 1.36)) * look
    m, d = mix(m0, m1, w), mix(d0, d1, w)
    f = lambda a, b: float(a * (1 - w) + b * w)                                      # noqa: E731
    toy = lambda kind, q, **k: dict(kind=kind, ang=round(float(q['ang']), 1), big=round(float(q['big']), 3), **k)      # noqa: E731
    return dict(hands=dict(R=m['p'], **({'L': d['p']} if big else {})), toys=dict(R=toy('toymissile', m), **({'L': toy('toyjet', d)} if big else {})),
                eyes=tuple(float(q) for q in e0 * (1 - w) + e1 * w), nod=f(-(c0[1] - 1.52) * 20. - 1.5 * hop, -3.), turn=f(np.clip(c0[0] * 38, -14, 14), pan), lean=f(2., 0.),
                bounce=f((.022 if big else .014) * hop, 0.), shrug=f(.014, 0.))


def toys_near(u, beat=None):
    """`toys big` for a close shot of several people (Sam, 31 Dec: "Close up on the shot"): the same chase and crash, held in front of his own chest, below his chin, elbows down, inside the width of his shoulders."""
    f, t = 2 * math.pi * u / LOOP, 1e9 if beat is None else u - beat
    g = f - LAG
    m, d = _one(-.160 + .025 * math.cos(g), 1.315 + .045 * math.sin(g), 28 * math.cos(g), 1.0, .26), _one(.092 + .020 * math.cos(f), 1.305 + .035 * math.sin(f), 20 * math.cos(f), 1.0, .26)
    if t > -.40:
        back, hit = (_one(-.200, 1.300, 0, 1.0, .26), _one(.115, 1.315, 4, 1.0, .26)), (_one(-.050, 1.310, 2, 1.0, .28), _one(.115, 1.315, 4, 1.0, .27))
        if t <= -.16:
            q = ease((t + .40) / .24); m, d = mix(m, back[0], q), mix(d, back[1], q)
        elif t <= 0:
            q = ((t + .16) / .16) ** 1.6; m, d = mix(back[0], hit[0], q), mix(back[1], hit[1], q)
        else:
            q, ring = 1 - math.exp(-t * 9), math.exp(-t * 3.2) * math.sin(t * 17)
            m, d = mix(hit[0], _one(-.180, 1.300, 8, 1.0, .26), q), mix(hit[1], _one(.105, 1.300, -48, 1.0, .26), q)
            m['p'][1] += .012 * ring; d['p'][1] += .022 * ring; d['ang'] += 20 * ring
    still = 0. if beat is None else ease((t - .45) / .40)                                    # then he looks up at us, delighted
    hop = abs(math.sin(math.pi * u / HOP)) * (1 - still)
    down = max(0., math.sin(2 * math.pi * u / 2.4 - .6)) ** .5 * (1 - still)                    # his eyes go down to the toys and come back up to us, over and over
    if beat is not None and -.40 < t < .45:
        down = 1.
    toy = lambda kind, q: dict(kind=kind, ang=round(float(q['ang']), 1), big=round(float(q['big']), 3))      # noqa: E731
    return dict(hands={'R': m['p'], 'L': d['p']}, toys={'R': toy('toymissile', m), 'L': toy('toyjet', d)}, eyes=(.12 * down, .10 - .75 * down), nod=-2. + 7. * down - 1. * hop, turn=2. * math.cos(f) * down, lean=1., bounce=.012 * hop, shrug=.010 * hop)


SWEEP = 3.5                                                # seconds from one end of the plane's arc round and back to it (Sam, 2 Jan: "wider and more gradual"; 1.55 before)
ARC = dict(at=(.133, .558), a=.375, b=.060, tilt=28., dip=.125)      # its path, metres over the seat: the middle, half its length, half its width, how it leans: from low across his lap to high by his far shoulder; and how far it dips between the two, a swoop, so it never passes his mouth


def _sweep(v):
    """Where the plane is at v seconds, and which way it is going: (x, y, dx, dy, the turn round the arc)."""
    f = 2 * math.pi * v / SWEEP
    f = f + .24 * math.sin(f - 1.1)                          # a little quicker down and through, a little slower over the top
    k = 1 + .05 * math.sin(2 * math.pi * v / 8.3)            # no two sweeps the same size
    c, s, t = math.cos(f), math.sin(f), math.radians(ARC['tilt'])
    a, b = ARC['a'] * k, ARC['b'] * k
    return (ARC['at'][0] + a * c * math.cos(t) + b * s * math.sin(t), ARC['at'][1] + a * c * math.sin(t) - b * s * math.cos(t) - ARC['dip'] * s * s,
            -a * s * math.cos(t) + b * c * math.sin(t), -a * s * math.sin(t) - b * c * math.cos(t) - 2 * ARC['dip'] * s * c, f)


SHOULDER, REACH = (.23, .667), .54                              # his left shoulder over the seat; how far from it the plane may go, across him: further, his elbow comes in over his chest and the upper arm is lost (a stump: This Again, 2 Jan)


def toys_sat(u, beat=None):
    """Two toys in the hands of somebody sat down, metres over his seat. The plane (his left hand) goes round one wide lazy arc: down across his lap, under the missile, up and back past his shoulder. The missile (his right) noses
    after it in a small loop of its own. His eyes are on the plane; his head drifts after it, half a second behind and never in a hurry (Sam, 2 Jan: the plane wider and more gradual, the head slower)."""
    x, y, dx, dy, f = _sweep(u)
    s = math.sin(f)
    way = float(np.clip(dx / .20, -1, 1))                   # which way it flies: it comes round at each end, seen for a few drawings nose on
    way = way if abs(way) > .36 else math.copysign(.36, way)
    d = _one(x, y, float(np.clip(math.degrees(math.atan2(dy, abs(dx) + .08)), -38, 38)), 1.0 + .06 * s, .26 + .05 * s)
    g = f - 1.0
    m = _one(-.345 + .045 * math.cos(g), .640 + .050 * math.sin(g), 20 * math.cos(g) + 6, 1.0, .25)
    lo, hi = -.21, .46                                       # the two ends of the plane's way, across
    late = np.mean([_sweep(u - v)[:2] for v in np.linspace(.12, 1.1, 10)], 0)                  # where the plane was over the last second: his head goes by that
    gaze = lambda q: float(np.interp(q, [lo, hi], [-38., 50.]))      # noqa: E731  how far round a thing is, degrees
    turned = float(np.interp(late[0], [lo, hi], [-.62, .70]))                                # share of the turned-in head, + to the right of the picture
    toy = lambda kind, q, **h: dict(kind=kind, ang=round(float(q['ang']), 1), big=round(float(q['big']), 3), **h)      # noqa: E731
    return dict(hands={'R': m['p'], 'L': d['p']}, toys={'R': toy('toymissile', m), 'L': toy('toyjet', d, way=round(way, 2))},
                eyes=(float(np.clip((gaze(x) - 27. * turned) / 26., -1, 1)), float(np.interp(y, [.30, .78], [-.95, -.12]))), nod=float(np.interp(late[1], [.30, .78], [11., 0.])), turn=0., head=turned, lean=0., bounce=0., shrug=.004 + .004 * s)


def toys_held(u, beat=None):
    """Both toys forgotten in mid-air while he waits for somebody's answer."""
    b = .006 * math.sin(2 * math.pi * u / 3.4)
    m, d = _one(-.315, .440 + b, 12, 1.0, .25), _one(.300, .470 + b, 10, 1.0, .26)
    toy = lambda kind, q: dict(kind=kind, ang=round(float(q['ang']), 1), big=1.0)      # noqa: E731
    return dict(hands={'R': m['p'], 'L': d['p']}, toys={'R': toy('toymissile', m), 'L': toy('toyjet', d)}, eyes=None, nod=7., turn=0., lean=0., bounce=0., shrug=.006)


def flight(name, u, beat=None):
    if name in PRESS:
        return press(u, beat or [], name == 'press big')
    return {'aeroplane': aeroplane, 'toys big': toys_big, 'toys near': toys_near, 'toys sat': toys_sat, 'toys held': toys_held, **OWN}[name](u, beat)


# ------------------------------------------------------------------------------------------------ the rule, measured
def outline(toy, hand):
    """Every corner of a toy as it is drawn, metres from between his feet."""
    G = {'handR': np.asarray(hand[:2], float)}
    if toy['kind'] == 'toymissile':
        at, q = _put(G, 'R', toy), [p for v in MISSILE.values() for p in v]
    elif toy['kind'] == 'toyjet':
        at, q = _put(G, 'R', toy), [((x + .012) * JETSIZE, (y + .020) * JETSIZE) for v in JET.values() for x, y in v]
    else:
        at, q = _put(G, 'R', toy, .026), [p for v in (DRONE['wing'], [(x, -y) for x, y in DRONE['wing']], DRONE['nose'], [(x, y + .09) for x, y in DRONE['tip']], [(x, y - .09) for x, y in DRONE['tip']]) for p in v]
    return at(q)


def check(top=1.15, mouth=(0., 1.60), half=.70):
    """[(the move, second, what is wrong)] over every drawing of both moves; and prints how near each comes."""
    out, near = [], {}
    for name, secs, beat in (('aeroplane', 4., 3.), ('toys big', 6., 4.), ('press', 7., [('serious', 1.2), ('dive', 4.), ('play', 5.)]),
                             ('press big', 12., [('serious', 1.2), ('show', 3.), ('hit', 4.4), ('play', 5.6), ('serious', 8.), ('play', 10.)])):
        for i in range(int(secs * 12)):
            q = flight(name, i / 12, beat)
            for sd, h in q['hands'].items():
                h = np.asarray(h, float) + [0, q['bounce'] + q['shrug'], 0]                    # as drawn: his shoulders and his bounce carry the hands up with them
                P = outline(q['toys'][sd], h)
                v = dict(hand=h[1] - 1.24, lectern=P[:, 1].min() - top - .01, mouth=np.hypot(P[:, 0] - mouth[0], P[:, 1] - mouth[1] - q['bounce']).min() - .16, side=half - np.abs(P[:, 0]).max())
                for k, x in v.items():
                    near[name, k] = min(near.get((name, k), 9.), float(x))
                    if x < 0:
                        out.append((name, round(i / 12, 2), f'{sd} {k} {x:.3f}'))
    for i in range(160):                                                                    # sat: over his lap, never near his mouth (.79 m over the seat), inside the picture's side
        q = flight('toys sat', i / 12)
        for sd, h in q['hands'].items():
            P = outline(q['toys'][sd], h)
            v = dict(hand=float(h[1]) - .25, mouth=np.hypot(P[:, 0], P[:, 1] - .79).min() - .15, side=.56 - np.abs(P[:, 0]).max(), reach=REACH - math.hypot(h[0] - SHOULDER[0], h[1] - SHOULDER[1]) if sd == 'L' else 9.)
            for k, x in v.items():
                near['toys sat', k] = min(near.get(('toys sat', k), 9.), float(x))
                if x < 0:
                    out.append(('toys sat', round(i / 12, 2), f'{sd} {k} {x:.3f}'))
    print('\n'.join(f'{a}: {k} clear by {v * 100:.0f} cm more than the rule asks' for (a, k), v in near.items()))
    return out


if __name__ == '__main__':
    if sys.argv[1:2] == ['check']:
        bad = check()
        print('\n'.join(map(str, bad)) or 'the rule holds on every drawing')
        sys.exit(bool(bad))
    print(__doc__)
