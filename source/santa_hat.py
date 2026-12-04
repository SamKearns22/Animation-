"""santa_hat: the Santa hat as a head prop, turned (Huang-derful section 2, 5 Dec). The scene-1 chat owns huangderful.py
(its santa_prop, the front and three-quarter hat Sam has seen); this is the same hat with the turned views fixed after
the cast critique's hunt 1 (side-on the tip and pompom fall behind the head; from behind on our left; the band 8 higher
so the glasses' top rim shows). Section 2 uses it; huangderful.santa_prop can become `from santa_hat import santa_prop`
once scene 1 has merged.

MAP
  santa_prop() .... draw(p, view, sp, hx, hy): the hat in the head's own frame (views.HEAD_WEAR or j['head_props'])
"""
import math


def santa_prop(bounce=0.0):
    """The Santa hat as a HEAD PROP (Sam, 4 Dec, note 16; the section-2 chat found the old one slid over his eyes when he
    tipped his head back on "year": it had been laid on the picture at a fixed height). Drawn by the kit in the head's own
    frame, so it nods, tilts and turns with the head. Shape measured from a real photo: snug, short rounded crown, the tip
    flopped over one side with a pompom, a thick fluffy band that curves down round the temples, low on the forehead. The
    crown covers his hair at every height (hair: about 92 px each side 46 px above the band, top 116 above).
    Turned (5 Dec, cast critique hunt 1: side-on it was the front's shape, "a symmetric dome", the tip and pompom on the
    face's side): the tip flops over his LEFT side, so it shows on our right from the front and three-quarter, falls
    BEHIND the head side-on (his left is then the far side: drawn first, the crown over it), and on our left from behind.
    Side-on the band runs level from the brow and drops a little to the back of the head, as a hat's band does."""
    RED, DARK = (205, 28, 40), (110, 10, 20)
    FUR, FUR_E = (252, 252, 254), (176, 184, 200)
    def draw(p, view, sp, hx, hy):
        side = view == 'side'
        m = -1.0 if view in ('side', 'three_back', 'back') else 1.0      # which side of the picture the tip falls to
        sx = 1.0 if view in ('front', 'back') else .86
        ox = 0.0 if view in ('front', 'back') else (.2 if view == 'three' else (-.08 if side else -.2)) * sp.get('hw', 66)
        brim = hy - (78.0 if side else 86.0)       # 5 Dec: the band low on the brow, the glasses' top rim just showing
        P = lambda dx, dy: (hx + ox + dx * sx, brim + dy)
        fb = bounce * .5
        crown = [P(-116, -10), P(-116, -52), P(-102, -94), P(-74, -124), P(-38, -142), P(0, -150), P(36, -145), P(72, -130), P(102, -98), P(116, -52), P(116, -10)]
        flop = [P(30, -134), P(82, -126), P(122, -100), P(148, -62), P(154, -26), P(134, -22), P(126, -56), P(102, -84), P(60, -104)]
        if side:                                   # side-on the crown leans back towards the tip, hugging the skull
            crown = [(x_ - 0 * max(0.0, (brim - 10 - y_) / 140), y_ + 30 * max(0.0, (hx + ox - x_) / 116) ** 2) for x_, y_ in crown]
        if side:                                   # the tip hangs down the back of the head, lower than from the front
            flop = [P(-40, -132), P(-92, -118), P(-132, -84), P(-150, -36), P(-150, 14), P(-130, 18), P(-124, -30), P(-104, -70), P(-64, -100)]
        elif m < 0:
            flop = [(2 * (hx + ox) - x_, y_) for x_, y_ in flop]
        flop = [(x_, y_ + fb * (1 if y_ > brim - 40 else .3)) for x_, y_ in flop]
        if side:
            p.poly(flop, RED, DARK, 2.0)
        p.poly(crown, RED, DARK, 2.0)
        if not side:
            p.poly(flop, RED, DARK, 2.0)
        dip = (lambda dx: 34 * max(0.0, -dx / 126.0) ** 1.5) if side else (lambda dx: 20 * (dx / 126.0) ** 2)
        def disc(c, r): return [(c[0] + r * math.cos(q * .449) * sx, c[1] + r * math.sin(q * .449)) for q in range(14)]
        blobs = [(P(dx, -18 + dip(dx)), 16) for dx in range(-110, 111, 22)] + [(P(dx, 20 + dip(dx)), 17) for dx in range(-110, 111, 22)]
        top = [P(dx, -20 + dip(dx)) for dx in range(-126, 127, 14)]; bot = [P(dx, 20 + dip(dx)) for dx in range(126, -127, -14)]
        pc = P(-146, 40) if side else P(146 * m, -12); pc = (pc[0], pc[1] + fb)
        if side:                                   # the pompom first: it hangs behind the band, partly hidden
            for pad, col in ((2.5, FUR_E), (0.0, FUR)):
                p.poly(disc(pc, 25 + pad), col, None, 0)
        for pad, col in ((2.5, FUR_E), (0.0, FUR)):                    # two passes: a grey rim, then white over it
            p.poly(top + bot, col, None, 0)
            for c, r_ in blobs: p.poly(disc(c, r_ + pad), col, None, 0)
            if not side:
                p.poly(disc(pc, 25 + pad), col, None, 0)
    return draw
