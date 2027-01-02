"""MAP  blocks_trump: Donald Trump's own clothes (Auld Lang Syne, 31 Dec 2026), drawn from references/faces/trump and references/midterminal/trump-1 to -6: a navy suit, buttoned, a white shirt, a long
plain red tie, a small US flag pin, black shoes: the suit he wore in Midterminal (animations/midterminal-vertical.mp4, 51 s), as his head is that film's (references/faces/trump/trace.py). A people file needs only `head: house trump` (and his height): blocks_people finds this file by the head's name.

  suit(s, n) ..... the front and back of the jacket, as every design of blocks_wear
  medal .......... his hand-made Nobel Peace Prize (Sam, 31 Dec: "a fake Nobel peace price that has obviously been carelessly hand made"): a disc cut out of a cardboard box with blunt scissors, gold paint that misses
                   the edge, a red gift ribbon stuck on with tape, NOBEL / PEACE / PRIZE in felt-tip. Our own design, nothing of the real medal's. A blocks_flat.HELD kind: ang (degrees from hanging straight down; + is
                   towards the right of the picture), big
  IN A PLAN: `trump plays: medal | still from TIME` ... he holds it out to be read, swings it about on its ribbon in time with the song (furthest over on each beat, in front of his chest), and at TIME catches it
                   against his chest and holds it for us to read. The beat is .7083 s and the shot starts on one (notes/auld-lang-syne-beats.md)
"""
import math

import numpy as np

import blocks_body as B
import blocks_flat as FL
import blocks_shapes as SH
import blocks_wear as W
import toys

NAVY, SHIRT, RED, WHITE, BLUE = (34, 42, 74), (243, 242, 238), (196, 28, 40), (240, 238, 232), (52, 78, 146)
B.SEVEN['trump'] = dict({k: v for k, v in SH.shape('average', 'm').items() if k not in ('short', 'seam', 'style', 'skin', 'hair', 'brow')}, face='trump', wear='two_piece', design='trump', top=NAVY, legs=NAVY, shirt=SHIRT,
                        tie=RED, knot=1.45, shoe=(28, 26, 28))
B.SEVEN['trump'].update(wide=1.34, waist=1.46, hips=1.26, limb=1.14, belly=.045, shx=.176, deep=1.16, hipx=.098, round=2, hand=.80, arms=.92)      # tall and heavy, carried in front; hands and sleeves sized as Hegseth's are
B.CAST['trump'] = dict(style='none', skin=B.SK, hair=(229, 200, 140), brow=(202, 154, 94), **B.SEVEN['trump'])
HEM, TIP, SHUT = -.235, .105, .165              # m from the hip joints: below the jacket, the tie's point, where the jacket's fronts meet


def suit(s, n):
    """The jacket buttoned, as in Midterminal (Sam, 31 Dec: "base its Trump more like our Trump from MidTerminal"): a narrow V, the long tie hanging out over the button, one seam down to the hem, no pockets, the pin on the left of
    the picture."""
    top, D = s['top'], []
    half = lambda y: float(np.interp(y, [SHUT, .30, .40, .464], [.004, .030, n - .012, n - .002]))      # noqa: E731  how far each front edge stands from the middle
    ys = np.linspace(SHUT, .464, 14)
    D.append(dict(p=[(-half(y), y) for y in ys] + [(-n - .006, .56), (n + .006, .56)] + [(half(y), y) for y in ys[::-1]], c=s['shirt'], w=0, raw=1))
    a = n + .010
    lap = [(a, .503), (a, .503), (a + .026, .476), (a + .046, .428), (a + .046, .428), (a + .018, .418), (a + .018, .418), (a + .052, .392), (a + .052, .392), (a + .040, .320), (.032, .235), (half(SHUT) + .001, SHUT), (half(SHUT), SHUT)] \
        + [(half(y) - .0005, y) for y in np.linspace(SHUT + .02, .455, 8)]
    D += [dict(p=q, c=top, w=1) for q in (W.mir(lap), lap)]
    D.append(dict(p=[(.004, SHUT), (.006, .08), (.004, -.08), (.008, HEM)], closed=0, w=.9))
    wide = lambda y: float(np.interp(y, [TIP, TIP + .036, .20, .32, .40, .464], [0, .0330, .0300, .0245, .0190, .0130]))      # noqa: E731
    ty = np.r_[TIP, np.linspace(TIP + .036, .464, 20)]
    D.append(dict(p=[(-wide(y), y) for y in ty] + [(wide(y), y) for y in ty[::-1]], c=s['tie'], w=.85, raw=1))
    D += [dict(p=[(.016 + .0062 * np.cos(q), y + .0062 * np.sin(q)) for q in np.linspace(0, 2 * np.pi, 13)[:-1]], c=(20, 24, 42), w=.6) for y in (TIP - .022, TIP - .125)]
    D += _flag(-a - .072, .385)
    return D + [dict(p=[(0, .488), (0, .20), (0, -.16)], closed=0, w=.7, back=1), dict(p=[(-n - .02, .497), (-n - .012, .478), (0, .470), (n + .012, .478), (n + .02, .497)], closed=0, w=.85, back=1)]


def _flag(x, y, w=.024, h=.016):
    """The pin: red and white stripes, a blue corner; no more than a phone can show."""
    box = lambda a, b, c, d: [(x + a * w, y + b * h), (x + c * w, y + b * h), (x + c * w, y + d * h), (x + a * w, y + d * h)]      # noqa: E731
    D = [dict(p=box(-.5, -.5, .5, .5), c=WHITE, w=0, raw=1)] + [dict(p=box(-.5, b, .5, b + .2), c=RED, w=0, raw=1) for b in (-.5, -.1, .3)]
    return D + [dict(p=box(-.5, -.1, -.02, .5), c=BLUE, w=0, raw=1), dict(p=box(-.5, -.5, .5, .5), w=.6, raw=1)]


W.DESIGN['trump'] = suit


# ------------------------------------------------------------------------------------------------ the medal
CARD, GOLD, STREAK, RIBBON, TAPE, PEN = (176, 134, 88), (226, 182, 62), (204, 158, 62), (184, 44, 46), (232, 222, 190), (34, 30, 38)
LONG, WIDE = .380, .190                          # m from his fist to the middle of the card; from its middle to its edge, as drawn here
SIZE = .71                                       # and how much of that it really is: 27 cm across (38 cm filled the close shot Sam asked for)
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
    a, q, o = math.radians(how.get('ang', 0.)), how.get('big', 1.) * SIZE * G['k'], G['hand' + sd]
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
BEAT, HELD_FOR, IN, OUT = 60 / 84.7, 1.30, 33., 33.               # s; how long he shows it first; degrees it swings to either side


def swing(u, beat=None):
    """Where his hands and the medal are u seconds in (as toys.flight): metres from between his feet, for a man of 1.83 m. All of it in front of his own chest, below his chin: three men fill the picture (Sam, 31 Dec: "Close up on the
    shot"), so there is no room beside him."""
    e = toys.ease
    go = e((u - HELD_FOR) / 1.1)                                                               # the swing grows over a beat and a half
    f = math.pi * u / BEAT
    c = math.cos(f)                                                                            # a beat to the left of the picture (even ones), a beat to the right (odd ones), so he catches it on an odd one
    ang = go * ((OUT if c > 0 else IN) * c) + (1 - go) * 3. * c
    x, y, z = .035 + go * .030 * math.sin(f), 1.365 + go * (.014 * abs(c)), .27                # his fist goes ahead of it and drives it
    big, hands = 1.04 - .04 * go, {}
    look = e((u - 1.55) / .15) * (1 - e((u - 2.75) / .18))                                     # one fond look at it, then back to us
    held = 0. if beat is None else e((u - beat + .06) / .34)
    if held:                                                                                    # caught against his chest, held up to be read
        x, y, ang, big = x + (.015 - x) * held, y + (1.375 - y) * held, ang + (-5. - ang) * held, big + (1.10 - big) * held
    if beat is not None and u > beat - .45:                                                    # his other hand comes up to meet it and takes its lower edge
        w = e((u - beat + .45) / .60)
        hands['L'] = np.array([.27, .90, .14]) * (1 - w) + np.array([.115, .980, .27]) * w
    hop = abs(math.sin(f)) * go * (1 - held)
    return dict(hands={'R': np.array([x, y, z]), **hands}, toys={'R': dict(kind='medal', ang=round(-ang, 1), big=round(big, 3))}, eyes=(0., .10 - .80 * look), nod=-3. + 8. * look, turn=-2.5 * go * c * (1 - held), lean=1.,
                bounce=.010 * hop, shrug=.010 * hop)


toys.MOVES['medal'] = 'still'
toys.OWN['medal'] = swing
