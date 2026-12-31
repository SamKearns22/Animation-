"""MAP  blocks_trump: Donald Trump's own clothes (Auld Lang Syne, 31 Dec 2026), drawn from references/faces/trump and references/midterminal/trump-1 to -6: a navy suit worn open, a white shirt, a plain red tie
that hangs below his belt, a small US flag pin on his left lapel, black shoes. A people file needs only `head: house trump` (and his height): blocks_people finds this file by the head's name.

  suit(s, n) ..... the front and back of the jacket, as every design of blocks_wear
  medal .......... his hand-made Nobel Peace Prize (Sam, 31 Dec: "a fake Nobel peace price that has obviously been carelessly hand made"): a disc cut out of a cardboard box with blunt scissors, gold paint that misses
                   the edge, a red gift ribbon stuck on with tape, NOBEL / PEACE / PRIZE in felt-tip. Our own design, nothing of the real medal's. A blocks_flat.HELD kind: ang (degrees from hanging straight down; + is
                   towards the right of the picture), big
  IN A PLAN: `trump plays: medal | still from TIME` ... he holds it out to be read, swings it about on its ribbon in time with the song (furthest over on each beat, never across his face), and at TIME catches it
                   against his chest and holds it for us to read. The beat is .7083 s and the shot starts on one (notes/auld-lang-syne-beats.md)
"""
import math

import numpy as np

import blocks_body as B
import blocks_flat as FL
import blocks_shapes as SH
import blocks_wear as W
import toys

NAVY, SHIRT, RED, BELT, WHITE, BLUE = (38, 47, 84), (243, 242, 238), (188, 36, 44), (30, 26, 28), (240, 238, 232), (52, 78, 146)
B.SEVEN['trump'] = dict({k: v for k, v in SH.shape('average', 'm').items() if k not in ('short', 'seam', 'style', 'skin', 'hair', 'brow')}, face='trump', wear='two_piece', design='trump', top=NAVY, legs=NAVY, shirt=SHIRT,
                        tie=RED, shoe=(28, 26, 28))
B.SEVEN['trump'].update(wide=1.34, waist=1.46, hips=1.26, limb=1.14, belly=.045, shx=.176, deep=1.16, hipx=.098, round=2, hand=.80, arms=.92)      # tall and heavy, carried in front; hands and sleeves sized as Hegseth's are
B.CAST['trump'] = dict(style='none', skin=B.SK, hair=(229, 200, 140), brow=(202, 154, 94), **B.SEVEN['trump'])
HEM, TIP, WAIST = -.235, -.030, .060            # m from the hip joints: below the jacket, the tie's point, the top of his trousers


def suit(s, n):
    top, D = s['top'], []
    half = lambda y: float(np.interp(y, [HEM, -.10, .05, .20, .34, .44, .464], [.085, .064, .052, .050, .054, n - .010, n - .004]))      # noqa: E731  how far each front edge hangs from the middle: the jacket is never buttoned
    ys = np.linspace(HEM, .464, 22)
    D.append(dict(p=[(-half(y), y) for y in ys] + [(-n - .006, .56), (n + .006, .56)] + [(half(y), y) for y in ys[::-1]], c=s['shirt'], w=0, raw=1))
    lo = np.linspace(HEM, WAIST, 9)
    D.append(dict(p=[(-half(y), y) for y in lo] + [(half(y), y) for y in lo[::-1]], c=s['legs'], w=0, raw=1))                  # his trousers, and the belt
    D.append(dict(p=[(-half(WAIST), WAIST), (half(WAIST), WAIST), (half(WAIST - .024), WAIST - .024), (-half(WAIST - .024), WAIST - .024)], c=BELT, w=.6, raw=1))
    wide = lambda y: float(np.interp(y, [TIP, TIP + .034, .10, .22, .32, .40, .464], [0, .0345, .0335, .0285, .0235, .0175, .0115]))      # noqa: E731
    ty = np.r_[TIP, np.linspace(TIP + .034, .464, 22)]
    D.append(dict(p=[(-wide(y), y) for y in ty] + [(wide(y), y) for y in ty[::-1]], c=s['tie'], w=.85, raw=1))
    a = n + .010
    turn = .165                                                                                                               # where the lapels run out
    lap = [(a, .503), (a, .503), (a + .022, .478), (a + .038, .434), (a + .038, .434), (a + .012, .427), (a + .012, .427), (a + .043, .406), (a + .043, .406), (a + .038, .350), (a + .018, .260), (half(turn) + .001, turn), (half(turn), turn)] \
        + [(half(y) - .0005, y) for y in np.linspace(turn + .02, .455, 8)]
    D += [dict(p=q, c=top, w=1) for q in (W.mir(lap), lap)]
    edge = [(half(y), y) for y in np.linspace(turn, HEM, 12)]
    D += [dict(p=q, closed=0, w=1) for q in (edge, W.mir(edge))]
    D += [dict(p=[(half(y) + .013 + .0055 * np.cos(q), y + .0055 * np.sin(q)) for q in np.linspace(0, 2 * np.pi, 13)[:-1]], c=(24, 26, 40), w=.6) for y in (turn - .030, turn - .115)]
    D.append(dict(p=W.dbl((.094, .350), (.138, .358), (.139, .347), (.095, .339)), c=top, w=.7))                                # breast pocket, side pockets
    pocket = W.dbl((.088, .028), (.158, .034), (.160, .002), (.089, -.005))
    D += [dict(p=q, c=top, w=.8, sheet=1) for q in (pocket, W.mir(pocket))]
    D += _flag(a + .022, .449)
    return D + [dict(p=[(0, .488), (0, .20), (0, -.16)], closed=0, w=.7, back=1), dict(p=[(-n - .02, .497), (-n - .012, .478), (0, .470), (n + .012, .478), (n + .02, .497)], closed=0, w=.85, back=1)]


def _flag(x, y, w=.024, h=.016):
    """The pin: red and white stripes, a blue corner; no more than a phone can show."""
    box = lambda a, b, c, d: [(x + a * w, y + b * h), (x + c * w, y + b * h), (x + c * w, y + d * h), (x + a * w, y + d * h)]      # noqa: E731
    D = [dict(p=box(-.5, -.5, .5, .5), c=WHITE, w=0, raw=1)] + [dict(p=box(-.5, b, .5, b + .2), c=RED, w=0, raw=1) for b in (-.5, -.1, .3)]
    return D + [dict(p=box(-.5, -.1, -.02, .5), c=BLUE, w=0, raw=1), dict(p=box(-.5, -.5, .5, .5), w=.6, raw=1)]


W.DESIGN['trump'] = suit


# ------------------------------------------------------------------------------------------------ the medal
CARD, GOLD, STREAK, RIBBON, TAPE, PEN = (176, 134, 88), (226, 182, 62), (204, 158, 62), (184, 44, 46), (232, 222, 190), (34, 30, 38)
LONG, WIDE = .380, .190                          # m from his fist to the middle of the card; from its middle to its edge
_R = np.random.default_rng(31)
_A = np.linspace(0, 2 * np.pi, 20)[:-1] + _R.uniform(-.07, .07, 19)
_CUT = WIDE * _R.uniform(.935, 1.02, 19)[:, None] * np.stack([np.cos(_A), np.sin(_A) * .97], 1)                 # straight snips, no two the same length
_B = np.linspace(0, 2 * np.pi, 27)[:-1]
_PAINT = WIDE * (np.interp(_B, [0, .8, 1.5, 2.2, 3.0, 3.6, 4.1, 4.7, 5.5, 6.29], [.93, .90, .84, .92, .90, .74, .78, .92, .88, .93]) + _R.uniform(-.02, .02, 26))[:, None] * np.stack([np.cos(_B), np.sin(_B) * .97], 1)
_ring = lambda x, y, a, b, u, v, n=12: [(x + a * math.cos(q), y + b * math.sin(q)) for q in np.linspace(math.radians(u), math.radians(v), n)]      # noqa: E731
PENNED = dict(                                   # each letter as a hand makes it with a fat felt-tip: strokes in a box 1 high, about .8 wide
    N=[[(.02, 0), (.05, 1.0), (.72, .04), (.75, 1.04)]], O=[_ring(.40, .5, .38, .50, 100, 480, 20)], L=[[(.08, 1.0), (.05, .02), (.70, .06)]], I=[[(.22, 1.0), (.18, 0)]], Z=[[(.04, .94), (.72, 1.0), (.02, .04), (.76, 0)]],
    B=[[(.08, 0), (.10, 1.0)], [(.10, .98), (.50, .96), (.64, .78), (.50, .56), (.12, .53), (.56, .48), (.72, .26), (.54, .03), (.08, 0)]], E=[[(.70, .98), (.08, .96), (.06, .02), (.72, .04)], [(.08, .52), (.56, .54)]],
    P=[[(.08, 0), (.10, 1.0)], [(.10, .98), (.52, .97), (.70, .76), (.54, .50), (.10, .46)]], A=[[(0, 0), (.38, 1.02), (.74, 0)], [(.14, .36), (.62, .34)]], C=[_ring(.44, .5, .40, .50, 48, 312, 14)],
    R=[[(.08, 0), (.10, 1.0)], [(.10, .98), (.52, .97), (.68, .77), (.52, .54), (.10, .50)], [(.34, .52), (.74, 0)]])
WORDS = (('NOBEL', .050, .062, (.98, 1.0, 1.02, .96, .92)), ('PEACE', -.034, .066, (1.04, .98, 1.02, 1.0, 1.0)), ('PRIZE', -.115, .058, (1.06, 1.04, 1.0, .94, .84)))      # the word, its foot, its height (m), how big each letter came out


def _penned():
    """[a stroke's dots, m from the middle of the card]: written once, crooked, running out of room."""
    r, out = np.random.default_rng(7), []
    for word, foot, high, big in WORDS:
        wide = [(.40 if c == 'I' else .80) * high * .86 * b for c, b in zip(word, big)]
        gap = .0135
        x = -(sum(wide) + gap * (len(word) - 1)) / 2 - .002
        for c, b, w in zip(word, big, wide):
            a, y = math.radians(r.uniform(-6, 6)), foot + r.uniform(-.0045, .0045)
            for q in PENNED[c]:
                q = np.asarray(q, float) * [high * .86 * b, high * b]
                out.append(q @ np.array([[math.cos(a), math.sin(a)], [-math.sin(a), math.cos(a)]]) + [x, y])
            x += w + gap
    return out


_INK = _penned()


def medal(S, G, sd, how):
    """The ribbon doubled in his fist, the card swinging at the end of it. how: ang, big."""
    a, q, o = math.radians(how.get('ang', 0.)), how.get('big', 1.) * G['k'], G['hand' + sd]
    T = np.array([[math.cos(a), math.sin(a)], [-math.sin(a), math.cos(a)]])
    at = lambda p: o + (np.asarray(p, float) @ T) * q                                          # noqa: E731  m from his fist, the ribbon along -y
    on = lambda p: at(np.asarray(p, float) + [0, -LONG])                                       # noqa: E731  m from the middle of the card
    end = lambda p: o + np.asarray(p, float) * q                                               # noqa: E731  what hangs loose hangs straight down
    S.shape(S.poly(end([(.014, 0), (.034, 0), (.040, -.066), (.030, -.058), (.020, -.070)])), RIBBON, .8)
    top = -LONG + WIDE
    for x in (-1, 1):
        S.shape(S.poly(at([(x * .002 - .011, 0), (x * .002 + .011, 0), (x * .046 + .012, top - .045), (x * .046 - .012, top - .045)])), RIBBON, .85)
    S.shape(S.poly(on(_CUT)), CARD, 1.)
    S.shape(S.poly(on(_PAINT)), GOLD, 0)
    pen = S.px * q / S.lw
    for p in ([(-.150, .066), (-.070, .118)], [(-.158, -.020), (-.128, .010)], [(.090, -.128), (.142, -.074)], [(.100, .112), (.150, .056)]):      # where the brush ran dry
        S.stroke(S.pt(on(p)), .0085 * pen, STREAK)
    for x in (-1, 1):                                                                          # the ribbon's ends over the front of the card, and the tape that holds them
        S.shape(S.poly(on([(x * .045 - .012, WIDE - .004), (x * .045 + .012, WIDE - .004), (x * .049 + .012, WIDE - .052), (x * .049 - .012, WIDE - .049)])), RIBBON, .7)
    S.shape(S.poly(on([(-.088, .148), (.080, .160), (.082, .182), (-.086, .171)])), TAPE, .7)
    for p in _INK:
        S.stroke(S.pt(on(p)), .0115 * pen, PEN)
    if not how.get('free'):
        S.shape(S.disc(o, B.hand_r(G['s']) * G['k'] * .98), B.face_of(G['s']).P['col']['skin'], .9)


FL.HELD['medal'] = medal
BEAT, HELD_FOR, IN, OUT = 60 / 84.7, 1.30, 34., 52.               # s; how long he shows it first; degrees it swings towards his chest and away from him


def swing(u, beat=None):
    """Where his hands and the medal are u seconds in (as toys.flight): metres from between his feet, for a man of 1.83 m."""
    e = toys.ease
    go = e((u - HELD_FOR) / 1.1)                                                               # the swing grows over a beat and a half
    f = math.pi * u / BEAT                                                                     # + is out, away from him: furthest over on every beat
    c = math.cos(f)                                                                            # a beat out (even ones), a beat in (odd ones), so he catches it on an odd one
    ang = go * ((OUT if c > 0 else IN) * c) + (1 - go) * 4. * c
    x, y, z = -.350 + go * .040 * math.sin(f), 1.480 + go * (.030 * abs(c) + .012), .26           # his fist goes ahead of it and drives it
    big, hands = 1.06 - .06 * go, {}
    eyes, nod, turn = (0., .10), -3.5, -3. * go * c
    look = e((u - 1.55) / .15) * (1 - e((u - 2.75) / .18))                                     # one fond look at it, then back to us
    held = 0. if beat is None else e((u - beat + .06) / .34)
    if held:                                                                                    # caught against his chest, held up to be read
        x, y, z = x + (-.115 - x) * held, y + (1.455 - y) * held, z + (.30 - z) * held
        ang, big = ang + (-7. - ang) * held, big + (1.08 - big) * held
    a = math.radians(-ang)
    m = np.array([x + LONG * big * math.sin(a), y - LONG * big * math.cos(a)])
    if beat is not None and u > beat - .45:                                                    # his other hand comes up to meet it and takes its lower edge
        w = e((u - beat + .45) / .60)
        hands['L'] = np.array([.30, .84, .12]) * (1 - w) + np.array([.055, .898, .26]) * w
    q = toys._eyes(m[0], m[1])
    hop = abs(math.sin(f)) * go * (1 - held)
    return dict(hands={'R': np.array([x, y, z]), **hands}, toys={'R': dict(kind='medal', ang=round(-ang, 1), big=round(big, 3))}, eyes=(eyes[0] + (q[0] - eyes[0]) * look, eyes[1] + (q[1] - eyes[1]) * look), nod=nod + 6. * look,
                turn=turn - 9. * look, lean=1., bounce=.010 * hop, shrug=.010 * hop)


toys.MOVES['medal'] = 'still'
toys.OWN['medal'] = swing
