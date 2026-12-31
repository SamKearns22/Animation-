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
    from blocks_dd_b import stand
    if G['side'] and G.get('torso') is not None:
        _sweat(S, G, G['torso'])
        for e in S.edge(G['torso']):
            S.stroke(e, 1, closed=True)
    stand(S, G, dk(G['s']['top'], .86), .506, .462, 1.24, .9)               # the ribbed round neck


FL.KIT['blessed_prison'] = dict(paint=_sweat, collar=_sweat_collar, arm=_sweat_arm)


def dress(s, words):
    head, *more = [q.strip() for q in words.split(',')]
    kind, *nums = head.split() or ['']
    s = dict(s)
    s.pop('short', None), s.pop('seam', None)
    if kind == 'prison':
        s.update(wear='plain_jumper', kit='blessed_prison')
    else:
        raise ValueError(f'flat: auld_blessed {words!r}: prison or robe')
    s['uni'] = dict(kind=kind)
    return s
