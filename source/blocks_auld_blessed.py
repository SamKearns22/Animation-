"""MAP  blocks_auld_blessed: Russell Brand's prison clothes, Jesus Christ's robe and sandals, and two people ARM IN ARM (Auld Lang Syne, 31 Dec 2026). Flat drawings, one colour a shape.
Page: notes/auld-lang-syne-blessed.md.

In a people file, one line:   flat: auld_blessed WORD
  prison ................... a grey prison sweatshirt over the joggers: ribbed cuffs and foot, a round neck (Brand, as in Blessed)
  robe [R G B] ............. a long plain robe to the ankles with long sleeves, a slit at the neck, a cord at the waist; bare feet in leather sandals (Jesus)

  dress(s, words) .......... puts it on a CAST entry (blocks_uniforms.dress_as calls it)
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
import blocks_skirts as SK              # noqa: E402
import blocks_uniforms as UN            # noqa: E402
from blocks_dd_b import On, _curve, cuff      # noqa: E402

dk = B.dk
ROBE, CORD, LEATHER = (236, 228, 208), (150, 112, 72), (124, 84, 54)


# ------------------------------------------------------------------------------------------------ Brand's sweatshirt
def _sweat(S, G, m):
    o, s = On(S, G, m), G['s']
    rib = dk(s['top'], .86)
    y = B.WEAR[s['wear']]['hem'] + .052
    o.piece([(-.6, y), (.6, y), (.6, y - .2), (-.6, y - .2)], rib, .7)
    if o.v != 'back' and not o.side:
        n = FL._neck_w(G)
        o.line([(-n * .55, .452), (0, .405), (n * .55, .452)], .6)          # the small V stitched under a sweatshirt's neck


def _sweat_arm(S, G, sd, path, rr, m):
    far = FL.FAR if G['side'] and sd != G['near'] else 1
    cuff(S, G, path, rr, m, -.052, -.014, dk(G['s']['top'], .86 * far), .7)


def _sweat_collar(S, G):
    if G['side'] and G.get('torso') is not None:
        _sweat(S, G, G['torso'])
        for e in S.edge(G['torso']):
            S.stroke(e, 1, closed=True)
    FL._collar(S, dict(G, s=dict(G['s'], kit=None)))                        # the kit's own jumper neck


FL.KIT['blessed_prison'] = dict(paint=_sweat, collar=_sweat_collar, arm=_sweat_arm)


# ------------------------------------------------------------------------------------------------ the robe, the cord, the sandals
def _robe(S, G, m):
    """The top of the robe: a slit at the neck, two soft folds from the shoulders to the cord."""
    o = On(S, G, m)
    col = dk(G['s']['top'], .62)
    n = FL._neck_w(G)
    if o.v == 'front':
        skin = B.face_of(G['s']).P['col']['skin']
        V = [(n * .96, .56), (n * .80, .468), (.018, .372), (0, .352), (-.018, .372), (-n * .80, .468), (-n * .96, .56)]
        o.piece(V, skin, 0)
        o.line(V, .9, round_=False)
        for sg in (1, -1):
            o.line([(sg * .098, .40), (sg * .078, .24), (sg * .052, .03)], .55, col)
    elif o.v == 'back':
        for sg in (1, -1):
            o.line([(sg * .100, .40), (sg * .080, .24), (sg * .050, .03)], .55, col)
    else:
        o.line([(.010, .30), (.022, .16), (.016, .03)], .55, col)


def _robe_collar(S, G):
    if G['side'] and G.get('torso') is not None:
        _robe(S, G, G['torso'])


def _cord(S, G):
    """The cord at his waist, over the robe and its skirt; its two ends hang down the front."""
    if G.get('sat', 0) > .3:
        return
    y0, y1 = .140, .108                                                    # over the join of the robe's top and its skirt
    if G['side']:
        f, b = FL._w(G, y0)[1], FL._w(G, y0)[2]
        g = G['face']
        q = [(-g * (b + .004), y0), (g * (f + .004), y0), (g * (f + .004), y1), (-g * (b + .004), y1)]
    else:
        w = FL._w(G, y0)[0] + .004
        q = [(-w, y0), (0, y0 - .010), (w, y0), (w, y1), (0, y1 - .010), (-w, y1)]
    S.shape(S.poly(FL.body(G, q)), CORD, .8)
    if G['view'] == 'front':
        for x, l in ((-.020, .330), (.006, .280)):
            a = FL.body(G, [(x, y1 - .006)])[0]
            sw, k = G.get('sway', 0.), G['k']
            p = np.array([a + [sw * .5 * u ** 1.4 + .012 * k * u, -l * k * u] for u in np.linspace(0, 1, 9)])
            S.shape(S.tube(p, np.full(9, .0068 * k)), CORD, .7)
            S.shape(S.disc(p[-1], .0125 * k), CORD, .7)
        S.shape(S.disc(FL.body(G, [(-.006, y1 + .006)])[0], .017 * G['k']), CORD, .8)


def _robe_print(S, G, m, A, Bb):
    """Long folds down the skirt of it, and a plain stitched hem."""
    a, b, k = np.asarray(A), np.asarray(Bb), G['k']
    col = dk(G['s']['skirt']['col'], .62)
    at = lambda P, u: np.array([np.interp(u, np.linspace(0, 1, len(P)), P[:, j]) for j in (0, 1)])      # noqa: E731
    for f, u0 in ((.20, .10), (.40, .30), (.64, .22), (.82, .08)):
        S.line(np.array([at(a, u) + (at(b, u) - at(a, u)) * (.5 + (f - .5) * (.72 + .28 * u)) for u in np.linspace(u0, .93, 9)]), .55, col, clip=m)
    _cord(S, G)


FL.KIT['blessed_robe'] = dict(paint=_robe, collar=_robe_collar, over=lambda S, G: None)
_FOOT = SK.foot


def _sandal(S, G, sd, leg, skin):
    """A bare foot on a leather sole, a strap over the toes and one round the ankle: every other shoe is the kit's own."""
    if G['s'].get('shoes') != 'sandal':
        return _FOOT(S, G, sd, leg, skin)
    k, at = G['k'], FL._foot(G, sd)
    join = lambda m: FL._close(m | leg, .045 * k * S.px)                # noqa: E731
    if G['side']:
        H, Bl = G['heel' + sd], G['ball' + sd]
        fw = B.unit(Bl - H)
        up = np.array([-fw[1], fw[0]]) * G['face']
        q = lambda x, y: Bl + (fw * (x - .115) + up * y) * k             # noqa: E731
        f = join(S.poly(_curve([q(*p) for p in [(-.074, .016), (-.066, .010), (.030, .012), (.115, .010), (.176, .012), (.190, .022), (.180, .036), (.136, .050), (.086, .068), (.056, .088), (.036, .112), (-.034, .112), (-.052, .084), (-.072, .046)]])))
        S.shape(f, skin)
        for P in ([(.118, .0), (.146, .0), (.128, .070), (.098, .074)], [(-.09, .062), (.10, .078), (.10, .098), (-.09, .084)]):
            S.shape(f & S.poly([q(*p) for p in P]), LEATHER, .8)
        S.shape(S.poly(_curve([q(*p) for p in [(-.080, .014), (-.078, 0), (-.078, 0), (.180, 0), (.198, .006), (.196, .016), (.196, .016)]])), dk(LEATHER, .8), .8)
        return
    ring = lambda y, f=(1, 1), z=(-1, 1): np.array([at(x * f[0], y, float(np.clip(u, *z)) * f[1]) for x, u in FL._curve(FL.SOLE)[::3]])      # noqa: E731
    hull = lambda *r_: cv2.convexHull(np.vstack(r_).astype(np.float32))[:, 0]      # noqa: E731
    S.shape(S.poly(hull(ring(0), ring(.014))), dk(LEATHER, .8))
    F = S.poly(hull(ring(.014, (.93, .96)), ring(.034, (.86, .94)), ring(.052, (.72, .88))))
    top = S.poly(hull(ring(.046, (.66, 1), (-.070, .098)), ring(.112, (.50, 1), (-.036, .026))))
    foot = FL._close(F | top | leg, .070 * k * S.px)
    S.shape(foot, skin)
    if G['view'] == 'front':
        S.shape(foot & S.poly(hull(ring(.020, (1.1, 1), (.055, .092)), ring(.060, (1.1, 1), (.050, .082)))), LEATHER, .8)      # over the toes
        for x in (-.018, -.004, .010, .022):                                                                                     # the toes
            S.line([at(x, .030, .122), at(x, .018, .134)], .6, dk(skin, .62), clip=F)
    S.shape(foot & S.poly(hull(ring(.084, (1.1, 1), (-.05, .03)), ring(.100, (1.1, 1), (-.05, .03)))), LEATHER, .8)             # round the ankle


SK.foot = _sandal


def dress(s, words):
    head, *more = [q.strip() for q in words.split(',')]
    kind, *nums = head.split() or ['']
    s = dict(s)
    s.pop('short', None), s.pop('seam', None)
    if kind == 'prison':
        s.update(wear='plain_jumper', kit='blessed_prison')
    elif kind == 'robe':
        c = tuple(int(v) for v in nums) or ROBE
        s.update(wear='tucked_jumper', kit='blessed_robe', top=c, bare=True, shoes='sandal', shoe=LEATHER, skirt=dict(long=.90, flare=.055, col=c, kind='plain', belt=None, tuck=True, print=_robe_print))
    else:
        raise ValueError(f'flat: auld_blessed {words!r}: prison or robe')
    s['uni'] = dict(kind=kind)
    return s
