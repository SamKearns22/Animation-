"""MAP: THE HOUSE LINE: one fine, even outline for everything (Sam, 28 Dec: "One fine outline for everything, as thin as Hegseth's press room": "Y"). The numbers are here and nowhere else.
  LW, DT ................. the outline, and the line inside a shape, in dots of the finished 1080 page
  line(asked, full, k) ... what a pen really draws. asked: the width a drawing asks for; full: that module's own number for an outline; k: dots of its sheet to a finished one. In a new film a module's number only
                           says WHICH line it is (an outline, a line inside, a hair), or that it is a thing with a thickness of its own (a cable, a pole: thing=True). How thick a line is comes from here.
                           In a film that keeps the line it was passed with (rustic.KEPT) it comes back as asked.
  nib(px, ss, page) ...... a person's line on a sheet: finer when they are small, never thicker than LW
  Every flat pen asks one of the two: body.Pen (all sets), blocks_flat.Sheet (people, cards, held things), places_miami.Pen, places_havana.Cut, drone, blast (towers, swarm), blocks_reporters, blocks_crowd, practice.
  python3 source/linetest.py   draws and measures it, beside our posted films
Below: the older rule for the old solid kits (whale, wolf, horse, robot), matched to the old solid people (R8 A6, 27 Nov).
Open Wounds note 16 (Sam, 26 Nov: "the line work on the wolves is very thick in comparison to our house style") was
one kit drawing its own outline. The fix there (wolf.house_ctx) is now the shared rule: every kit's outline is the
people's own at the same size on screen.
  weight(ppm)      the people's pen weight (lying._lw) for a body this many frame pixels a metre: for kits that draw
                   with burnham's Pen (wolf, horse, robot) or scale their own lines from it.
  px(W)            the house outline in final frame pixels for kits that draw their own fixed-pixel line (whale):
                   measured to match a person at the same frame width (people measure about 2 px at 1080 wide, any size).
  ctx(X, s, ppm)   set a kit's drawing context (X.ol, X.line_k) to the house weight: wolf.house_ctx's rule for any kit.
  ring(img)        the measurer: how thick the outer ink outline is round a drawing on white (house ink only, reached
                   from the outside edge, so a dark coat or the whale's dark back is not read as line).
  faults(rows)     kits off the house line; the survey itself (each kit beside a person) is kittests.line_survey,
                   since it draws a film's cast (kittest one_line_weight_every_kit).
python3 source/kittests.py one_line_weight_every_kit   (the survey, each kit beside a person)
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rustic                # noqa: E402  (which line this film has)

LW, DT = 1.1, .75            # Sam, 28 Dec


def line(asked, full, k=1., thing=False, small=1.):
    """The width to draw, in dots of the sheet. small: under 1 for something drawn small, whose line goes down with it."""
    if not rustic.fine():
        return asked * k
    r = asked / full
    if thing and r >= 1.5:
        return asked * k                                    # a cable, a clock's hand: its own thickness
    return (LW * small if r >= .8 else min(asked, DT)) * k


def nib(px, ss=1, page=None):
    """A person's line on a sheet: px dots of the sheet to a metre; ss: how many times too big it is drawn; page: dots of the page to a finished one."""
    import blocks_flat as FL
    own = max(FL.LINE * FL.PEN * px, .8 * ss * (page or 1.))
    return min(own, LW * ss * (page or max(1., rustic.PAGE[0]))) if rustic.fine() else own

OUT = (20, 16, 16)          # the house ink (satire_style.OUT)
INK_SEEN = (22, 18, 19)     # the people's ink as it lands in a frame (measured, 27 Nov)
PX_1080 = 1.5               # an own-pixel outline at 1080 wide that looks and measures like a person's (27 Nov)
LOW, HIGH = 0.7, 1.35       # a kit's outline within these times a person's counts as the house line


def weight(ppm):
    """The people's own pen weight for a body this many frame pixels a metre (lying._lw)."""
    import lying
    return float(lying._lw(ppm))


def px(W=1080):
    """The house outline in final frame pixels for a frame W wide (kits that draw their own pixel lines)."""
    return max(1.0, PX_1080 * W / 1080.0)


def ctx(X, s, ppm, native=5.0):
    """A kit drawing context of scale s whose own outline is `native` kit units: set to the house weight at ppm
    (X.ol) with every crease and inner line in proportion (X.line_k). wolf.house_ctx is this with native 5."""
    ol = weight(ppm)
    X.line_k = min(1.0, ol / max(1e-6, native * s))
    X.ol = min(native * s, ol) if native * s > 1.0 else ol
    return X


def ring(img):
    """Outline width (px) round a drawing on white: the house-ink shapes that reach the outside edge, their area
    over half their edge length (a line w wide has area w x length and two sides). Solid ink patches wider than any
    line (a black mane, a pupil) are taken out first; dark coats are not house ink, so never read as line."""
    from scipy import ndimage as ND
    a = np.asarray(img.convert('RGB')).astype(int)
    white = a.min(-1) > 245
    lab, _ = ND.label(white)
    bg = np.isin(lab, np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) & white
    d = ND.distance_transform_edt(~bg)
    ink = np.abs(a - np.array(INK_SEEN)).max(-1) <= 20
    yy, xx = np.mgrid[-7:8, -7:8]
    ink &= ~ND.binary_opening(ink, structure=(yy * yy + xx * xx) <= 49)
    lab2, _ = ND.label(ink)
    keep = np.unique(lab2[ink & (d <= 2.5)])
    m = np.isin(lab2, keep[keep > 0])
    edge = int((m & ~ND.binary_erosion(m)).sum())
    return 2.0 * float(m.sum()) / max(1, edge)


if __name__ == '__main__':
    print(__doc__)                    # the survey: python3 source/kittests.py one_line_weight_every_kit
