#!/usr/bin/env python3
"""hat_size: ONE size for Jensen's Santa hat across the whole film (Sam, 5 Dec, note 57: "the Santa hat's dimensions in
sequence 2 are not the same as 1 and 3 and needs fixing").

Why: the hat had two makers, huangderful.santa_prop (scene 1 and the Oval Office: a flat drawing) and santa_hat.py (shot 2:
the same flat drawing turned, and a solid hat for a tipped head), each with its own numbers; the solid one stood 40% taller
(crown 1.21 face heights above the band, the flat one 0.87) and nothing tied them together. Now both makers read the numbers
here, the solid hat's cone is fitted to them, and kittest `santa_hat_one_size` measures the two together so they cannot
drift apart again. Units: head units (1 face height = 172), as the flat hat is drawn.

MAP
  CROWN, FLOP ........ the flat hat's cloth, points (dx, dy) from the band's middle row (dy up is negative)
  BAND ............... the fur band: rows' dy, lump radii, dip, half width, blob step
  POM ................ the pompom: where the flat hat puts it, its radius
  front_box() ........ the flat hat's front silhouette in face heights from the band row: (left, right, top, bottom,
                       pompom centre x, y, radius): what the solid hat is measured against
"""
H = 172.0
CROWN = [(-116, -10), (-116, -52), (-102, -94), (-74, -124), (-38, -142), (0, -150), (36, -145), (72, -130), (102, -98),
         (116, -52), (116, -10)]
FLOP = [(30, -134), (82, -126), (122, -100), (148, -62), (154, -26), (134, -22), (126, -56), (102, -84), (60, -104)]
BAND = dict(rows=(-18, 20), radii=(16, 17), dip=20, edge=126, edge_rows=(-20, 20), step=22, reach=110, rim=2.5)
POM = dict(at=(146, -12), r=25)


def front_box():
    """The flat hat seen from the front, in face heights from the band's middle row (up is negative)."""
    xs = [q[0] for q in CROWN + FLOP] + [BAND['edge'] + BAND['radii'][0], -BAND['edge'] - BAND['radii'][0]]
    ys = [q[1] for q in CROWN + FLOP]
    return dict(left=min(xs) / H, right=max(xs) / H, top=min(ys) / H, pom=(POM['at'][0] / H, POM['at'][1] / H, POM['r'] / H),
                half_band=(BAND['edge'] + BAND['radii'][0]) / H)
