"""FROZEN COPY for the film 'huang' (frozen.py; rule 97, Sam 3 Dec): faces.py:GRIN_REF,house_mouth as it was on 2026-12-03 (shared fingerprint 31da957f92f8). The film's own: never edited for another film; the shared original may move on."""
import math
import numpy as np
import mouths
from ink import INK, curve, open_curve, oval


GRIN_REF = 2.0   # the camera scale of the close-ups Sam passed the grin at (the cast sheets' heads): the grin's lines


def house_mouth(p, f, L, kind, lip=None, skin=None, wide=1.12, gap=0.0, creases=1.0, drop=None, scaled=False):
    """His mouths for the moods: 'soft' (closed, corners up a little, earnest), 'grin' (open, top teeth, corners
    high), 'smirk' (closed, one corner up: our right). lip, skin: another person's colours (the face tool's house
    heads, chat 8); wide: the grin's width over the measured mouth; gap: a gap between the front teeth (its width in
    face heights); creases: the smile creases' length and depth; drop: the grin's depth below the lip line (thin-
    lipped faces measure almost none)."""
    hw, l0, l13, l17 = L['mw'] / 2, L['lip0'], L['lip13'], L['lip17']
    if drop is not None:
        l17 = max(l17, l13 + drop)
    lip, skin = lip or V_LIP, skin or V_SKIN
    if kind == 'grin':
        hw *= wide
        # Huang chat 2 (Sam on cast v2: "why does the lower mouth look too wide and weird? Upper one looks okay"):
        # the house's lines shrink slower than the drawing (Pen.w), so on a small figure the grin's outline and its
        # thick top lip were twice the close-up's share of the mouth: they covered the teeth and the dark inside, a
        # flat wide band. Below the close-up's size the grin's lines shrink WITH the mouth (its look kept).
        base = p.pen if hasattr(p, 'pen') else p
        cs = getattr(getattr(base, 'cam', None), 's', GRIN_REF)
        gk = min(1.0, (max(cs, 0.05) / GRIN_REF) ** 0.4) if scaled else 1.0   # (new films: people.install)
        top = [(-hw, l13 - 0.03), (-hw * 0.5, l13 - 0.012), (0.0, l13 - 0.008), (hw * 0.5, l13 - 0.012), (hw, l13 - 0.03)]
        bot = [(hw * 0.55, l17 + 0.012), (0.0, l17 + 0.03), (-hw * 0.55, l17 + 0.012)]
        # (chat 7, Sam's note 11, "a stray line comes off the top of his smile on the right": `bot` began with
        # the right corner, the end of `top` again: the curve through one point twice overshot into a spike)
        p.poly(curve(f.pts(top + bot), 3), (70, 26, 30), INK, 2.2 * gk)
        # Open Wounds chat 7 (Sam's note 10 on Blair's grin: "Tony's teeth look a bit...fleshy"): the teeth were a thin
        # strip at the top of a deep dark mouth, the top lip's line ran ACROSS them (its middle at lip0 + 0.008, below
        # the opening's top edge on a thin-lipped face) and, drawn with the closed curve, it doubled back as a loose
        # line over the mouth. Now (his photo): a full top row filling the opening's upper half, the thin top lip ON
        # the opening's top edge, every line open (open_curve), so nothing doubles back.
        D = (l17 + 0.03) - (l13 - 0.008)                                   # the opening's depth at the middle
        teeth = [(-hw * 0.88, l13 - 0.027), (-hw * 0.5, l13 - 0.011), (0.0, l13 - 0.007), (hw * 0.5, l13 - 0.011),
                 (hw * 0.88, l13 - 0.027), (hw * 0.66, l13 - 0.008 + 0.40 * D), (0.0, l13 - 0.008 + 0.55 * D),
                 (-hw * 0.66, l13 - 0.008 + 0.40 * D)]
        p.poly(curve(f.pts(teeth), 3), (250, 248, 240), None)
        if gap:
            p.poly(curve(f.pts([(-gap / 2, l13 - 0.008), (gap / 2, l13 - 0.008), (gap / 2.4, l13 + 0.5 * D),
                                (-gap / 2.4, l13 + 0.5 * D)]), 2), (70, 26, 30), None)
        if gk >= 0.8:                                    # (small: it lies on the outline, one more pixel over the
            p.line(open_curve(f.pts([(-hw, l13 - 0.03), (-hw * 0.5, l13 - 0.014), (0.0, l13 - 0.011),   # teeth)
                                     (hw * 0.5, l13 - 0.014), (hw, l13 - 0.03)]), 3), dk(lip, 0.8), 3.0 * gk)   # the thin top lip
        for sgn in (-1, 1):                                                                # smile creases
            if creases:
                p.line(open_curve(f.pts([(sgn * (hw + 0.03), l13 - 0.07 * creases), (sgn * (hw + 0.03 + 0.02 * creases),
                                         l13 - 0.02), (sgn * (hw + 0.035), l13 + 0.03 * creases)]), 3),
                       dk(skin, 0.75 - 0.05 * (creases - 1)), 1.6 * creases * gk)
        return
    if kind == 'soft':
        ends = (0.014, 0.014)
    else:                                                                                  # smirk
        ends = (-0.002, 0.04)
    a, b = ends
    line = [(-hw, l13 - a), (-hw * 0.4, l13 + 0.004 - a * 0.3), (0.0, l13 + 0.004), (hw * 0.4, l13 + 0.004 - b * 0.3),
            (hw, l13 - b)]
    top = curve(f.pts([(-hw, l13 - a), (-hw * 0.4, l0 + 0.006), (0.0, l0 + 0.01), (hw * 0.4, l0 + 0.006),
                       (hw, l13 - b)] + line[::-1][1:-1]), 3)
    bot = curve(f.pts(line + [(hw * 0.5, l17 - 0.012 - b * 0.3), (0.0, l17 - 0.004), (-hw * 0.5, l17 - 0.012 - a * 0.3)]), 3)
    p.poly(top, dk(lip, 0.86), INK, 1.5)
    p.poly(bot, lip, INK, 1.5)
    p.line(open_curve(f.pts(line), 3), INK, 2.4)
    for sgn, e in ((-1, a), (1, b)):                                                       # a dimple at a raised corner
        if e > 0.01:
            p.line(open_curve(f.pts([(sgn * (hw + 0.012), l13 - e - 0.02), (sgn * (hw + 0.022), l13 - e + 0.004)]), 2),
                   dk(skin, 0.75), 1.6)
