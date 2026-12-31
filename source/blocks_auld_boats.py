"""MAP  blocks_auld_boats: the people of Auld Lang Syne's part "boats" (31 Dec 2026): The Patriot's gang from The Patriots 5, drawn new for the flat people. Danny Tommo is a traced head (references/faces/tommo) in the
kit's own `flat: coat, hood`; the twelve from the dinghy are The Patriots 2's.

  gang_head(...) ..... a masked head: The Patriot's own traced one with another skull, another balaclava (its colour and its opening), other brows, eyes and skin. Each man's is one call in references/faces/gangNAME/trace.py
  dress(s, line) ..... in a people file:  flat: gang coat | hoodie, lifejacket R G B, helmet R G B, badge     (blocks_uniforms.dress_as passes the line here)
                       coat, hoodie: the kit's zipped coat or hoodie, hood down; lifejacket: the foam one over it, its colour (orange left out); helmet: a hard open skate helmet over the balaclava, its strap under the
                       chin; badge: the round PP badge on his left sleeve, as The Patriot's
Under the wool a mouth shows as the kit's masked mouth (the wool goes dark and moves where he sings), as The Patriot's does. No religious dress: Sam's Patriots 5 joke belongs to that film.
"""
import os
import re

import numpy as np

import blocks_body as B
import blocks_face as BF
import blocks_flat as FL
import blocks_folk as FO

dk = B.dk
ORANGE, SHELL = (238, 104, 38), (74, 78, 86)
_mir = lambda p: [(-x, y) for x, y in p]                                                   # noqa: E731
_oval = lambda a, top, low, n=3.2: [(a * np.sign(np.cos(t)) * abs(np.cos(t)) ** (2 / n), (top + low) / 2 + (low - top) / 2 * np.sign(np.sin(t)) * abs(np.sin(t)) ** (2 / n)) for t in np.linspace(0, 2 * np.pi, 24, endpoint=False)]      # noqa: E731
# the openings: The Patriot's letterbox, a thin slit, a deep one that shows the nose, a round-ended one, one that sags at the corners
SLOTS = dict(box=None, slit=_oval(86, -52, 13, 4.5), deep=_oval(80, -58, 46, 3.4), round=_oval(82, -60, 24, 2.3),
             sag=[(-84, -44), (-60, -55), (0, -58), (60, -55), (84, -44), (90, -14), (86, 20), (72, 28), (36, 22), (0, 19), (-36, 22), (-72, 28), (-86, 20), (-90, -14)])


def gang_head(shape='plain', nose='plain', slot='box', wool=(36, 36, 41), skin=(236, 198, 178), brow=(104, 74, 54), brows=1., slope=0., eye=1., lid=.95, tall=1., wide=1.):
    """The Patriot's head made into another man's. brows: how heavy; slope: his brows' outer ends down (+) or up (-); eye: how wide his eyes are open; tall, wide: the skull."""
    P = BF.load('patriot', masked=False)
    P['points'] = np.load(os.path.join(BF.REFS, 'patriot', 'points.npy')) * [wide, 1, 1]
    P['head'] = [(y * (tall if y < 0 else 1), w * wide) for y, w in P['head']]
    for k in ('profile', 'back'):
        P[k] = [(y * (tall if y < 0 else 1), z) for y, z in P[k]]
    P['push'] = list(P.get('push', [])) + FO.SHAPES[shape] + FO.NOSES[nose]
    shade = tuple(int(v) for v in np.array(skin) * (.91, .87, .86))
    P['col'] = dict(P['col'], skin=skin, shade=shade, line=dk(shade, .6), brow=brow)
    for e in P['eyes'].values():
        for k in ('up', 'lo'):
            e[k] = [(x, y * eye) for x, y in e[k]]
    for b in P['brows'].values():
        b['p'] = [(x, -36 + (y + 36) * brows + slope * (abs(x) - 50) / 40) for x, y in b['p']]
    P['rest'] = dict(P.get('rest') or {}, lids=lid)
    k = dict(P['knit'], c=wool, rib=tuple(min(255, int(v * 1.35 + 14)) for v in wool), rim=dk(wool, .58))
    if SLOTS[slot]:
        k['slot'] = SLOTS[slot]
    P['knit'] = k
    return P


# ------------------------------------------------------------------------------------------------ the helmet
def _helmet(S, G):
    """A skate helmet: a plain round shell down to the brows, longer at the back, two short vents, a strap under the chin."""
    import blocks_poses as PO
    from blocks_dd_b import _curve
    at, F, c = PO.spots(G)['at'], B.face_of(G['s']), G['s']['shell']
    y0, y1 = F.y0, F.y1
    H = y1 - y0
    a = float(F.hw(np.arange(y0 + 30, 0., 5.)).max()) + 20                                          # as wide as his own head and its wool
    h = lambda P, closed=True: S.poly([at(x, y) for x, y in _curve(P, closed)]) if closed else [at(x, y) for x, y in _curve(P, closed)]      # noqa: E731
    rim, ear, top = y1 - .70 * H, y1 - .46 * H, y0 - 28
    vent = dk(c, .55)
    if G['side']:
        S.line([at(-24, ear), at(-10, y1 - 70), at(40, y1 + 4)], 2.2, INK_)
        S.shape(h([(134, rim + 4), (134, rim + 4), (130, y1 - .84 * H), (84, y0 - 10), (-10, top), (-108, y0 - 4), (-160, y1 - .70 * H), (-162, y1 - .46 * H), (-150, y1 - .36 * H), (-150, y1 - .36 * H), (-96, y1 - .37 * H), (-58, ear), (-20, ear - 6), (16, rim + 10), (74, rim + 6)]), c, 1)
        S.line(h([(-160, y1 - .60 * H), (-60, rim - 6), (133, rim - 14)], False), .7)
        for x in (-66, 0, 66):
            S.shape(h([(x - 20, y0 + 26), (x + 18, y0 + 20), (x + 20, y0 + 30), (x - 18, y0 + 37)]), vent, .6)
    elif G['view'] == 'front':
        for sg in (1, -1):
            S.line([at(sg * (a - 8), ear), at(sg * (a - 22), y1 - 40), at(sg * 40, y1 + 6)], 2.2, INK_)
        S.shape(h([(-a + 14, ear + 8), (-a - 4, ear), (-a - 7, y1 - .66 * H), (-a + 6, y1 - .88 * H), (-a * .60, y0 - 12), (0, top), (a * .60, y0 - 12), (a - 6, y1 - .88 * H), (a + 7, y1 - .66 * H), (a + 4, ear), (a - 14, ear + 8), (a - 24, rim + 14), (a * .5, rim - 2), (0, rim - 6), (-a * .5, rim - 2), (-a + 24, rim + 14)]), c, 1)
        S.line(h([(-a - 4, rim + 2), (-a * .5, rim - 15), (0, rim - 20), (a * .5, rim - 15), (a + 4, rim + 2)], False), .7)
        for x in (-52, 0, 52):
            S.shape(h([(x - 8, y0 + 4), (x + 8, y0 + 4), (x + 8 + x * .10, y0 + 34), (x - 8 + x * .10, y0 + 34)]), vent, .6)
    else:
        S.shape(h([(-a + 10, y1 - .37 * H), (-a - 6, y1 - .52 * H), (-a - 6, y1 - .72 * H), (-a + 6, y1 - .88 * H), (-a * .60, y0 - 12), (0, top), (a * .60, y0 - 12), (a - 6, y1 - .88 * H), (a + 6, y1 - .72 * H), (a + 6, y1 - .52 * H), (a - 10, y1 - .37 * H), (0, y1 - .33 * H)]), c, 1)
        S.line(h([(-a - 5, y1 - .60 * H), (0, y1 - .64 * H), (a + 5, y1 - .60 * H)], False), .7)
        for x in (-52, 0, 52):
            S.shape(h([(x - 8, y0 + 18), (x + 8, y0 + 18), (x + 8 + x * .10, y0 + 52), (x - 8 + x * .10, y0 + 52)]), vent, .6)


INK_ = (30, 30, 36)


def _kit(name, helmet, badge):
    """The kit's own garment with the helmet laid over everything and the badge sewn on his left sleeve."""
    key = f'{name}+gang{int(helmet)}{int(badge)}'
    if key not in FL.KIT:
        k = dict(FL.KIT[name])
        arm, over = k.get('arm'), k.get('over')

        def arms(S, G, sd, path, rr, m):
            if arm:
                arm(S, G, sd, path, rr, m)
            if badge and sd == 'L':
                FL._badge(S, G, sd, None, path, rr, m)

        def overs(S, G):
            if over:
                over(S, G)
            if helmet and not G.get('sat', 0) > 1:
                _helmet(S, G)
        FL.KIT[key] = dict(k, arm=arms, over=overs)
    return key


def dress(s, line):
    """`flat: gang ...` on a person (CAST entry): see the MAP."""
    import blocks_uniforms as UN
    head, *more = [q.strip() for q in line.split(',')]
    what, opt = head.split()[1:] or ['coat'], {}
    for q in more:
        w, *v = q.split()
        if w not in ('lifejacket', 'helmet', 'badge') or v and (len(v) != 3 or not all(re.fullmatch(r'\d+', x) for x in v)):
            raise ValueError(f'flat {line!r}: gang coat or gang hoodie, then lifejacket R G B, helmet R G B, badge')
        opt[w] = tuple(int(x) for x in v) or True
    if what not in (['coat'], ['hoodie']):
        raise ValueError(f'flat {line!r}: gang coat or gang hoodie')
    under = 'hoodie' if what == ['hoodie'] else 'hood'
    j = opt.get('lifejacket')
    if j:
        s = UN.dress_as(s, 'lifejacket %d %d %d, %s' % ((ORANGE if j is True else j) + (under,)))
    else:
        s = UN.dress_as(s, 'hoodie' if under == 'hoodie' else 'coat, hood')
    h = opt.get('helmet')
    return dict(s, masked=True, shell=SHELL if h in (True, None) else h, kit=_kit(s['kit'], bool(h), bool(opt.get('badge'))))
