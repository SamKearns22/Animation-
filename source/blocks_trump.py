"""MAP  blocks_trump: Donald Trump's own clothes (Auld Lang Syne, 31 Dec 2026), drawn from references/faces/trump and references/midterminal/trump-1 to -6: a navy suit worn open, a white shirt, a plain red tie
that hangs below his belt, a small US flag pin on his left lapel, black shoes. A people file needs only `head: house trump` (and his height): blocks_people finds this file by the head's name.

  suit(s, n) ..... the front and back of the jacket, as every design of blocks_wear
"""
import numpy as np

import blocks_body as B
import blocks_shapes as SH
import blocks_wear as W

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
