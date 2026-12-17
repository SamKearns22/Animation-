#!/usr/bin/env python3
"""MAP  people_work: work clothes for the people kit (Coplifting cast, 7 Dec; Sam's brief rows 5-9: Greggs uniforms
for the manager and the employee, the two officers' police uniforms, the robber's black hoodie and bag for life).
Each piece is a people-file extra (`extras: polo, badge` and so on), drawn in the front torso's own units and
wrapped round the turned body (views.WrapPen), with its own back where it shows from behind (people.turned()).

  polo_torso ........ a shop's polo shirt: a flat two-point collar, a placket with two buttons, the shop's logo on
                      the wearer's left chest (Greggs: yellow lower-case 'greggs' on a blue tab); `polo_back` the
                      collar's band from behind
  badge_torso ....... a white name badge on the wearer's right chest (the manager)
  police_torso ...... a UK response officer's hi-vis vest cover over a black top: hi-vis yellow, a silver band
                      round the body, POLICE in black on a silver chest panel, a radio on the shoulder, a body camera,
                      the black duty belt with pouches and buckle at the waist; `police_back` POLICE across the back
  hoodie_torso ...... a black pullover hoodie: the hood lying back round the neck (Patriot 5's disguise.hood made a
                      kit piece), its edges crossing at the throat, two drawstrings, the pouch pocket, a ribbed hem;
                      `hoodie_back` the hood lying on the upper back
  bag_prop(fill) .... a large woven bag for life hanging from the right hand by its two handles; fill 0 (empty,
                      flat and folded) to 1 (stuffed, bulging); a prop for the pose's 'props' list
Lettering is stroked (people_parts' glyph way), so it wraps with the body and never reads backwards (_Flip).
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import people_parts as PP      # noqa: E402
from ink import INK, curve, open_curve, oval  # noqa: E402

B, V = PP.B, PP.V
dk = lambda c, k=0.72: tuple(max(0, min(255, int(v * k))) for v in c)   # noqa: E731
lt = lambda c, d=40: tuple(min(255, int(v + d)) for v in c)              # noqa: E731

GREGGS_BLUE = (0, 84, 158)
GREGGS_YELLOW = (250, 190, 30)
HIVIS = (222, 236, 52)
SILVER = (196, 202, 208)
BELT = (44, 44, 48)            # a shade off the black top and trousers, or the belt vanished (critique 1)
BAG = (58, 120, 92)            # a faded supermarket green, no writing (any shop's own bag for life)
import limbs                   # noqa: E402  the arm hangs in front of the vest: never faded into its yellow (as
limbs.KEEP_OVER.update({HIVIS, dk(HIVIS, 0.7), SILVER})   # disguise.life_jacket's orange)

# Stroked glyphs on a unit cell: x 0..0.85, y 0 (cap or x-height top) .. 1 (baseline); lower case 'g' drops to 1.4.
GLYPHS = {
    'P': [[(0, 1), (0, 0), (0.55, 0), (0.8, 0.14), (0.8, 0.36), (0.55, 0.5), (0, 0.5)]],
    'O': [[(0.42, 0), (0.82, 0.2), (0.82, 0.8), (0.42, 1), (0.02, 0.8), (0.02, 0.2), (0.42, 0)]],
    'L': [[(0, 0), (0, 1), (0.75, 1)]],
    'I': [[(0.4, 0), (0.4, 1)]],
    'C': [[(0.8, 0.14), (0.5, 0), (0.15, 0.12), (0.02, 0.5), (0.15, 0.88), (0.5, 1), (0.8, 0.86)]],
    'E': [[(0.78, 0), (0, 0), (0, 1), (0.78, 1)], [(0, 0.5), (0.6, 0.5)]],
    'g': [[(0.78, 0.5), (0.6, 0.08), (0.3, 0.04), (0.06, 0.3), (0.12, 0.7), (0.4, 0.86), (0.7, 0.66), (0.78, 0.3)],
          [(0.78, 0.0), (0.78, 1.1), (0.6, 1.36), (0.3, 1.4), (0.06, 1.24)]],
    'r': [[(0.1, 0.0), (0.1, 1.0)], [(0.1, 0.42), (0.34, 0.08), (0.7, 0.02)]],
    'e': [[(0.06, 0.5), (0.8, 0.5), (0.72, 0.16), (0.42, 0.0), (0.12, 0.16), (0.02, 0.52), (0.14, 0.86), (0.44, 1.0),
           (0.78, 0.86)]],
    's': [[(0.74, 0.14), (0.44, 0.0), (0.12, 0.1), (0.12, 0.38), (0.66, 0.56), (0.72, 0.86), (0.4, 1.0), (0.04, 0.88)]],
}


def _mirrored(p, cx, cy):
    """True when the pen draws mirrored here (a turned or flipped body): lettering is then flipped back about cx."""
    cam = getattr(p, 'cam', None)
    if cam is None:
        return False
    a, b, c = (cam.P(*q) for q in ((cx, cy), (cx + 1, cy), (cx, cy + 1)))
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]) < 0


def word(p, cx, cy, text, h, col, stroke, pitch=1.0):
    """`text` in stroked letters, centred on (cx, cy), letters h tall (x-height for lower case)."""
    if _mirrored(p, cx, cy):
        p = PP._Flip(p, cx)
    # Each letter takes its own width plus one even gap (Sam, chat 10: "'Police' text has sloppy pagination": every
    # letter got the same box, so the thin I stood in a wide hole: "POL I CE").
    def span(ch):
        xs = [gx for st in GLYPHS.get(ch, []) for gx, _ in st] or [0.0, 0.5]
        return min(xs), max(xs)
    gap = h * 0.3 * pitch
    total = sum((span(ch)[1] - span(ch)[0]) * h for ch in text) + gap * (len(text) - 1)
    x = cx - total / 2
    for ch in text:
        lo, hi = span(ch)
        for st in GLYPHS.get(ch, []):
            p.line([(x + (gx - lo) * h, cy - h / 2 + gy * h) for gx, gy in st], col, stroke)
        x += (hi - lo) * h + gap


def _outline(sp):
    sw = sp.get('shoulders', 150)
    bottom = sp.get('bottom', V.JACKET)
    out = B.front_outline(sw, bottom, 2.0, sp.get('figure'), sp.get('arm_w', 30.0), B.seat_hem(sp))

    def edge(y):                                    # the body's own half width at y (any build: body.FIGS)
        got = V._span(out, min(max(y, 0.0), bottom - 0.5))
        return float(got[1]) - 1.0 if got else sw
    return sw, bottom, out, edge


def _inside(out, edge, pts):
    """Points kept under the body's top edge and inside its sides (a piece never pokes past the body's outline)."""
    return [(math.copysign(min(abs(x), edge(y) - 0.5), x) if y > 40 else x, max(y, B._top_y(out, x) + 0.8))
            for x, y in pts]


# ---------------------------------------------------------------------------------------------- the shop's polo
def polo_torso(img, p, sp, t):
    """The Greggs polo (navy, long sleeves: the outfit's jumper and shirt in the polo's colour): a flat collar lying
    round the neck with its two points down the front, a placket with two buttons (the top one open: a small V of
    skin), the logo on the wearer's left chest (our right, front on)."""
    col = tuple(sp.get('jacket', (34, 40, 62)))
    sw, bottom, out, edge = _outline(sp)
    p.poly([(-20, -10), (20, -10), (0, 30)], sp['skin'], None)              # the open neck (from the neck's foot:
    #   the jumper's own neck rim showed as a dark band across her throat above the collar, cast picture 2)
    p.poly([(-11, 30), (11, 30), (11, 118), (-11, 118)], dk(col, 0.86), INK, 1.4)   # the placket
    p.line([(0, 30), (0, 118)], dk(col, 0.6), 1.2)
    for y in (60, 94):
        p.ell(0, y, 3.6, 3.6, lt(col, 70), INK, 0.8)
    for sg in (-1, 1):                                                      # the collar's two flat halves
        p.poly(curve([(sg * 30, -10), (sg * 52, -6), (sg * 64, 8), (sg * 40, 52), (sg * 30, 54), (sg * 4, 26),
                      (sg * 16, 8)], 3), lt(col, 10), INK, 1.8)
    lx, ly = edge(110) * 0.46, 104
    p.poly(curve([(lx - 30, ly - 11), (lx + 30, ly - 11), (lx + 32, ly + 11), (lx - 32, ly + 11)], 2),
           GREGGS_BLUE, None)                                               # the logo's blue tab
    word(p, lx, ly - 3, 'greggs', 11.5, GREGGS_YELLOW, 2.2, pitch=0.86)


def polo_back(img, p, sp, t):
    """The polo from behind: the collar's band across the back of the neck."""
    col = tuple(sp.get('jacket', (34, 40, 62)))
    if V.back_collar_risen(sp):                     # R6: the collar's band up the back of the neck (BACK_COLLAR_Y)
        c, w = V.BACK_COLLAR_Y, V.back_neck(V.BACK_COLLAR_Y) + 3
        p.poly(curve([(-w, c + 4), (0, c), (w, c + 4), (w + 6, c + 22), (0, c + 30), (-w - 6, c + 22)], 3),
               lt(col, 10), INK, 1.8)
        return
    p.poly(curve([(-48, -12), (0, -16), (48, -12), (52, 4), (0, 16), (-52, 4)], 3), lt(col, 10), INK, 1.8)


def badge_torso(img, p, sp, t):
    """A white name badge on the wearer's right chest (our left, front on): the manager's."""
    sw, bottom, out, edge = _outline(sp)
    x, y = -edge(110) * 0.48, 100
    p.poly([(x - 20, y - 8), (x + 20, y - 8), (x + 20, y + 8), (x - 20, y + 8)], (246, 246, 242), INK, 1.2)
    p.line([(x - 13, y - 1), (x + 13, y - 1)], GREGGS_BLUE, 2.0)
    p.line([(x - 9, y + 4), (x + 9, y + 4)], (150, 150, 156), 1.2)


# ---------------------------------------------------------------------------------------------- the police
def _vest_hem(bottom):
    return bottom - 40


def _belt(p, edge, bottom, back=False):
    """The black duty belt at the waist: a buckle at the front; pouches (cuffs, spray, baton) on the hips."""
    y0, y1 = bottom - 38, bottom - 10
    p.poly([(-edge(y0), y0), (edge(y0), y0), (edge(y1), y1), (-edge(y1), y1)], BELT, INK, 1.6)
    for y in (y0 + 5, y1 - 5):                                                          # its stitching
        p.line([(-edge(y) + 4, y), (edge(y) - 4, y)], (96, 96, 102), 1.0)
    if back:
        return
    p.poly([(-18, y0 + 2), (18, y0 + 2), (18, y1 - 2), (-18, y1 - 2)], SILVER, INK, 1.4)        # the buckle
    p.poly([(-10, y0 + 8), (10, y0 + 8), (10, y1 - 8), (-10, y1 - 8)], dk(SILVER, 0.8), None)
    for sg, h in ((-1, 30), (1, 22)):                                   # the pouches: cuffs one side, spray the other
        x = sg * edge(y0) * 0.6
        p.poly([(x - 18, y0 - 8), (x + 18, y0 - 8), (x + 18, y1 + h), (x - 18, y1 + h)], (58, 58, 64), INK, 1.6)
        p.poly([(x - 18, y0 - 8), (x + 18, y0 - 8), (x + 18, y0 + 6), (x - 18, y0 + 6)], (74, 74, 80), INK, 1.2)


def police_torso(img, p, sp, t):
    """The hi-vis vest cover worn by UK response officers, over a black long-sleeved top (the outfit: jumper and
    shirt black): yellow from the shoulders to the waist, a round neck, the armholes cut in so the black shoulders
    show; a silver band round the body; a silver panel across the chest lettered POLICE in black; the radio clipped
    on the wearer's left shoulder (our right), the body camera on the right chest; the duty belt below it."""
    sw, bottom, out, edge = _outline(sp)
    hem = _vest_hem(bottom)
    ax = sw * 0.6                                   # the armhole's top, inside the shoulder's round
    pts = [(-40, -2), (-ax, 4), (-ax, 40), (-edge(150) * 0.94, 140), (-edge(200), 200), (-edge(hem), hem),
           (edge(hem), hem), (edge(200), 200), (edge(150) * 0.94, 140), (ax, 40), (ax, 4), (40, -2),
           (26, 22), (0, 30), (-26, 22)]
    p.poly(_inside(out, edge, curve(pts, 3)), HIVIS, INK, 2.2)
    p.line(open_curve([(-40, -2), (-26, 22), (0, 30), (26, 22), (40, -2)], 3), dk(HIVIS, 0.7), 1.6)   # the neck binding
    a, b = 300, 324                                 # the silver band round the body
    p.poly([(-edge(a) + 1, a), (edge(a) - 1, a), (edge(b) - 1, b), (-edge(b) + 1, b)], SILVER, INK, 1.4)
    w = min(edge(170) * 0.78, 118)                  # the POLICE panel across the chest
    p.poly([(-w, 150), (w, 150), (w, 192), (-w, 192)], SILVER, INK, 1.4)
    word(p, 0, 171, 'POLICE', 26, (16, 16, 20), 4.4, pitch=0.98)
    p.line([(0, 30), (0, 150)], dk(HIVIS, 0.72), 1.6)                        # the front's zip
    p.line([(0, 192), (0, 300)], dk(HIVIS, 0.72), 1.6)
    p.line([(0, 324), (0, hem)], dk(HIVIS, 0.72), 1.6)
    rx = ax * 0.62                                  # the radio on the wearer's left shoulder
    p.poly([(rx - 14, 46), (rx + 14, 46), (rx + 14, 112), (rx - 14, 112)], (40, 40, 46), INK, 1.4)
    p.line([(rx + 8, 46), (rx + 8, 22)], INK, 3.0)
    p.line([(rx - 8, 64), (rx + 8, 64)], (90, 90, 96), 1.2)
    cx = -ax * 0.6                                  # the body camera on the right chest
    p.poly([(cx - 16, 70), (cx + 16, 70), (cx + 16, 118), (cx - 16, 118)], (30, 30, 34), INK, 1.4)
    p.ell(cx, 86, 7, 7, (70, 80, 100), INK, 1.0)
    _belt(p, edge, bottom)


def police_side(img, p, sp, t):
    """The vest seen side-on (its own drawing: the front's lettering wrapped round the side broke POLICE into 'LICE'
    and 'POL', cast picture 1): the yellow side from under the arm to the hem, the silver band round the body, the
    radio's edge on the front of the shoulder, the belt with a pouch on the hip. No lettering shows side-on."""
    bottom = sp.get('bottom', V.JACKET)
    hem = _vest_hem(bottom)
    body = V.torso_outline(sp, 'side', bottom)

    import disguise as D

    def band(y0, y1):                               # the body's outline cut to the band y0..y1 (a true cut: the
        return D._clip_y(body, y0, y1)              # clamped outline poked out past the body, cast picture 2)
    p.poly(band(16, hem), HIVIS, INK, 2.2)
    p.poly(band(300, 324), SILVER, INK, 1.4)
    p.poly(band(bottom - 38, bottom - 10), BELT, INK, 1.6)
    fx = max(x for x, y in body if 40 < y < 120)    # the chest's front edge
    p.poly([(fx - 22, 46), (fx - 4, 46), (fx - 4, 112), (fx - 22, 112)], (40, 40, 46), INK, 1.4)   # the radio
    p.line([(fx - 10, 46), (fx - 10, 22)], INK, 3.0)
    p.poly([(-20, bottom - 44), (14, bottom - 44), (14, bottom + 6), (-20, bottom + 6)], (34, 34, 38), INK, 1.4)   # a pouch


def police_strap_over(p, view, sp, hx, hy):
    """views.HEAD_WEAR (drawn after the arms): side-on, the vest's shoulder strap lies OVER the top of the arm, so
    the black sleeve starts under the strap (critique 1, cast: "the black arm starts at the collar ... reads as an arm
    growing from the chest"). The head prop's frame: the neck's foot at hy + 150 (disguise.blanket)."""
    if 'police' not in sp.get('kit_extras', ()) or view != 'side':
        return
    y0 = hy + 150
    sw = sp.get('shoulders', 150)
    w = 0.3 * sw
    p.poly(curve([(-w, y0 + 4), (0, y0 - 2), (w, y0 + 2), (w * 1.02, y0 + 46), (0, y0 + 52), (-w * 1.02, y0 + 48)], 2),
           HIVIS, INK, 2.0)


def police_back(img, p, sp, t):
    """The vest cover from behind: yellow, the silver band, POLICE across the shoulders; the belt."""
    sw, bottom, out, edge = _outline(sp)
    hem = _vest_hem(bottom)
    ax = sw * 0.6
    pts = [(-44, -6), (-ax, 4), (-ax, 40), (-edge(150) * 0.94, 140), (-edge(200), 200), (-edge(hem), hem),
           (edge(hem), hem), (edge(200), 200), (edge(150) * 0.94, 140), (ax, 40), (ax, 4), (44, -6), (0, 2)]
    p.poly(_inside(out, edge, curve(pts, 3)), HIVIS, INK, 2.2)
    a, b = 300, 324
    p.poly([(-edge(a) + 1, a), (edge(a) - 1, a), (edge(b) - 1, b), (-edge(b) + 1, b)], SILVER, INK, 1.4)
    w = min(edge(120) * 0.8, 124)
    p.poly([(-w, 100), (w, 100), (w, 150), (-w, 150)], SILVER, INK, 1.4)
    word(p, 0, 125, 'POLICE', 32, (16, 16, 20), 5.0, pitch=0.98)
    _belt(p, edge, bottom, back=True)


# ---------------------------------------------------------------------------------------------- the hoodie
def hoodie_torso(img, p, sp, t):
    """A black pullover hoodie, hood down (Sam's answer 3, 7 Dec): the hood lies back round the neck (its rolled edge
    shows above each shoulder, as disguise.hood), its two edges cross at the throat; two pale drawstrings hang from
    the crossing; the pouch pocket across the belly with its slanted openings; a ribbed band at the hem. Seams in a
    lighter grey so they read on black."""
    col = tuple(sp.get('jacket', (22, 20, 22)))
    hood = lt(col, 26)
    seam = lt(col, 62)
    sw, bottom, out, edge = _outline(sp)
    for sg in (-1, 1):                              # the hood's roll behind the neck, over each shoulder
        p.poly(curve([(sg * 30, -6), (sg * 62, -16), (sg * 90, 2), (sg * 70, 16), (sg * 40, 12)], 3), hood, INK, 2.2)
    for sg in (-1, 1):                              # its two front edges, crossing at the throat
        p.poly(curve([(sg * 40, -4), (sg * 58, 4), (sg * 12, 58), (0, 50)], 3), hood, INK, 2.0)
        p.line(open_curve([(sg * 36, 2), (sg * 16, 40), (0, 48)], 3), seam, 1.2)
    cord = (200, 200, 204)
    for sg in (-1, 1):                              # the drawstrings
        pts = [(sg * 10, 50), (sg * 13, 110), (sg * 11, 168)]
        p.line(open_curve(pts, 3), INK, 4.6)
        p.line(open_curve(pts, 3), cord, 2.8)
        p.poly([(sg * 11 - 3, 166), (sg * 11 + 3, 166), (sg * 11 + 3, 182), (sg * 11 - 3, 182)], (150, 150, 156), INK, 0.8)
    ya, yb = bottom - 190, bottom - 46              # the pouch pocket
    xa, xb = edge(ya) * 0.5, edge(ya + 50) * 0.74
    p.line([(-xa, ya), (xa, ya)], seam, 2.0)
    for sg in (-1, 1):
        p.line(open_curve([(sg * xa, ya), (sg * (xa + xb) * 0.52, ya + 30), (sg * xb, ya + 62)], 3), seam, 2.0)
        p.line([(sg * xb, ya + 62), (sg * xb, yb)], seam, 1.6)
    p.line([(-xb, yb), (xb, yb)], seam, 1.6)
    hb = bottom - 28                                # the ribbed hem
    p.line([(-edge(hb) + 2, hb), (edge(hb) - 2, hb)], seam, 1.8)
    for k in range(-8, 9):
        x = k * edge(hb) / 9.0
        p.line([(x, hb + 4), (x, bottom - 4)], lt(col, 18), 1.0)


def hoodie_back(img, p, sp, t):
    """The hood lying on the upper back (disguise.hood's back), its centre seam; the ribbed hem."""
    col = tuple(sp.get('jacket', (22, 20, 22)))
    hood = lt(col, 26)
    sw, bottom, out, edge = _outline(sp)
    if V.back_collar_risen(sp):                     # R6: the hood's top rises round the back of the neck to the
        c = V.BACK_COLLAR_Y                         # chin's height, as every back collar (views.BACK_COLLAR_Y)
        p.poly(curve([(-74, -18), (-46, c + 8), (0, c - 2), (46, c + 8), (74, -18), (66, 70), (0, 116), (-66, 70)], 3),
               hood, INK, 2.2)
        p.line(open_curve([(0, c + 2), (0, 112)], 2), lt(col, 62), 1.4)
        p.line(open_curve([(-44, -10), (0, 80), (44, -10)], 3), dk(hood, 0.7), 1.6)
    else:
        p.poly(curve([(-72, -10), (0, -22), (72, -10), (66, 70), (0, 116), (-66, 70)], 3), hood, INK, 2.2)
        p.line(open_curve([(0, -18), (0, 112)], 2), lt(col, 62), 1.4)
        p.line(open_curve([(-44, 2), (0, 84), (44, 2)], 3), dk(hood, 0.7), 1.6)
    hb = bottom - 28
    p.line([(-edge(hb) + 2, hb), (edge(hb) - 2, hb)], lt(col, 62), 1.8)


# ---------------------------------------------------------------------------------------------- the bag for life
def bag_prop(fill=1.0, side='R', col=BAG, face=1.0):
    """A large woven bag for life hanging from one fist by its two handles (Sam's brief row 9: "large bag for
    life"): about 40 cm wide, 36 tall and 16 deep (a supermarket's large bag). Carried at the side its broad face
    runs front to back: `face` 0 shows the narrow end (seen from the front), 1 the broad face (side-on); for a turn
    of yaw degrees, abs(sin(yaw)). Empty (fill 0) it hangs flat and folded; full (1) it bulges and the tops of a
    sandwich box, a bottle and a baguette show over the rim. The handles run up into the fist (critique 1, cast:
    "hand floats above the bag with a gap"); drawn behind the hand (draw.held). Person units."""
    u = 1.0 / V.M_PER_UNIT
    W, H, D = 0.40 * u, 0.36 * u, 0.16 * u
    f = max(0.0, min(1.0, fill))
    fc = max(0.0, min(1.0, face))

    def draw(p, j2):
        wx, wy = j2['wr' + side]
        ex, ey = j2['el' + side]
        n = math.hypot(wx - ex, wy - ey) or 1.0
        hx, hy = wx + (wx - ex) / n * 22, wy + (wy - ey) / n * 22        # the fist's middle, past the wrist
        top = hy + 0.17 * u                         # the rim, below the fist by the handles' drop (a long
        #   drop, so the handles show between fist and rim: critique 2, "no handles in it")
        w = (D + (W - D) * fc) * (0.86 + 0.14 * f)
        bulge = 0.06 * u * f * (0.4 + 0.6 * fc)
        x0, x1 = hx - w / 2, hx + w / 2
        y1 = top + H
        for sg in (-1, 1):                          # the two handles, up into the fist
            pts = [(hx + sg * w * 0.3, top + 6), (hx + sg * w * 0.22, top - 0.05 * u), (hx + sg * 4, hy)]
            p.line(open_curve(pts, 3), INK, 9.0)
            p.line(open_curve(pts, 3), dk(col, 0.86), 6.0)
        if f > 0.15:                                # what shows over the rim (a sandwich box, a bottle, a baguette)
            p.poly([(hx - w * 0.34, top + 10), (hx - w * 0.32, top - 0.08 * u * f), (hx - w * 0.04, top - 0.08 * u * f),
                    (hx - w * 0.06, top + 10)], (236, 228, 210), INK, 1.6)
            p.poly([(hx + w * 0.04, top + 10), (hx + w * 0.08, top - 0.12 * u * f), (hx + w * 0.18, top - 0.12 * u * f),
                    (hx + w * 0.2, top + 10)], (150, 196, 220), INK, 1.6)
            p.poly(curve([(hx + w * 0.22, top + 10), (hx + w * 0.3, top - 0.16 * u * f), (hx + w * 0.4, top - 0.15 * u * f),
                          (hx + w * 0.36, top + 10)], 2), (214, 170, 96), INK, 1.6)
        body = [(x0, top), (x1, top), (x1 + bulge, top + H * 0.5), (x1 + bulge * 0.4, y1), (x0 - bulge * 0.4, y1),
                (x0 - bulge, top + H * 0.5)]
        p.poly(curve(body, 2), col, INK, 2.4)
        p.poly([(x0 + 2, top), (x1 - 2, top), (x1 - 2, top + 14), (x0 + 2, top + 14)], dk(col, 0.82), None)   # the hem
        p.line([(x0 + 6, top + 14), (x1 - 6, top + 14)], dk(col, 0.7), 1.4)
        if fc < 0.5:                                # the narrow end: the gusset's fold down the middle
            p.line([(hx, top + 18), (hx, y1 - 6)], dk(col, 0.74), 1.6)
        elif f < 0.5:                               # empty: hangs folded, a crease down the middle
            p.line([(hx, top + 18), (hx + 4, y1 - 8)], dk(col, 0.74), 1.6)
        else:                                       # full: the weave stretched over the boxes inside
            p.line(open_curve([(x0 + 12, top + H * 0.62), (hx, top + H * 0.68), (x1 - 12, top + H * 0.6)], 3), dk(col, 0.8), 1.4)
        p.line([(x0 + 10, y1 - 16), (x1 - 10, y1 - 16)], dk(col, 0.8), 1.2)   # the bottom's fold
    draw.held = True
    return draw
