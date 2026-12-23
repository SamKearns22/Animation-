#!/usr/bin/env python3
"""MAP  faces: the measured face layout and its parts (one-route-kit Change 2, 20 Nov). Lifted out of three finished
films' files (now frozen at their bookmarks) so no kit file loads a finished film: the layout and parts from The
Patriots 4's cast, the eye and the clip from The Traitors' cast, the ears, tufts and house mouths from Ad-Vanced
Notice's cast. Same code, same pictures; the old characters' own measures (Romesh, Bash, Claudia) stay with their
films. The people kit fills MEASURED, PUSH and TUNE for a measured likeness (people_famous, people_walliams).

Map: colours dk, blend | clip_convex | eye | talk_or | the layout (AVG, MEASURED, target, layout, H, Face) |
the open jaw (JAW_DROP, Jaw, open_mouth: acting chat 5) |
outline_uv, eyes, brow_uv, brows, lop, nose, lips | ears, tufts, inside | house_mouth
"""
import math

import numpy as np

import fixtrace
import mouths
from ink import INK, curve, open_curve, oval



def blend(a, b, k):
    return tuple(int(round(x + (y - x) * k)) for x, y in zip(a, b))


def dk(c, k=0.8):
    return tuple(int(v * k) for v in c)


def clip_convex(subject, window):
    """The part of a shape inside a convex window (Sutherland-Hodgman): an iris kept inside its eye."""
    def inside(q, a, b):
        return (b[0] - a[0]) * (q[1] - a[1]) - (b[1] - a[1]) * (q[0] - a[0]) >= 0

    def cross(p1, p2, a, b):
        x1, y1, x2, y2, x3, y3, x4, y4 = *p1, *p2, *a, *b
        d = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
        if abs(d) < 1e-9:
            return p2
        u = ((x1 - x3) * (y3 - y4) - (y1 - y3) * (x3 - x4)) / d
        return (x1 + u * (x2 - x1), y1 + u * (y2 - y1))
    out = list(subject)
    for i in range(len(window)):
        a, b = window[i], window[(i + 1) % len(window)]
        inp, out = out, []
        if not inp:
            break
        s = inp[-1]
        for e in inp:
            if inside(e, a, b):
                if not inside(s, a, b):
                    out.append(cross(s, e, a, b))
                out.append(e)
            elif inside(s, a, b):
                out.append(cross(s, e, a, b))
            s = e
    return out


CHEEK_ARCH = 1.2        # the smiling eye: how far a full cheek lifts the lower lid's middle (eye heights)


# An eye that is not blinking always reads as open on a phone (Dumbsday V2 point 1, Sam's Y, 22 Dec; his notes "Rogers's
# eyes are a bit closed" were fixed by keys on one shot of one film). Small on screen, a lowered lid leaves less
# than the lid's own ink, so a sad line-up stood with its eyes shut for a whole shot (Thor's opening 1.4 dots under
# ink 1 dot wide). Judged by the opening left on the 1080-wide picture, so a close-up's heavy or squinting eye keeps
# all its acting and only a small one changes, smoothly as the camera comes in.
EYE_READS = 5.4                # the least opening between the lids, in dots of a 1080-wide picture, that reads
EYE_LID, EYE_SQUINT = 0.12, 0.10   # lid and squint come up no further open than this to reach it, then ...
EYE_TALLER, EYE_WIDER = 2.1, 1.2  # ... the whole eye grows, at most this much (the person's own eye shape stays theirs)
EYE_SHUT = 0.9                 # a lid down past this is shut on purpose (asleep, wincing): left shut


def dots(p, x, y):
    """How many dots of a 1080-wide picture one unit down the face covers at (x, y), through whatever carries the pen
    (a tipped or squashed head)."""
    cam = getattr(p, 'pen', p).cam
    (x0, y0), (x1, y1) = cam.P(x, y - 1.0), cam.P(x, y + 1.0)
    return math.hypot(x1 - x0, y1 - y0) / 2.0 / max(1e-6, p.img.size[0] / 1080.0)


def readable(p, ex, ey, w, h, st):
    """(ey, w, h, st) of an eye opened just enough to read at its size on screen (EYE_READS); unchanged when it is
    blinking, shut on purpose, or already reads."""
    lid, sq = st.get('lid', 0.0), st.get('squint', 0.0)
    if st.get('closed') or lid >= EYE_SHUT or h <= 0:
        return ey, w, h, st
    gap = lambda l, q: h * ((1 - l) + 0.8 * (1 - q)) * u                    # noqa: E731
    u = dots(p, ex, ey)
    now = gap(lid, sq)
    if now >= EYE_READS or u <= 0:
        return ey, w, h, st
    l1, q1 = min(lid, EYE_LID), min(sq, EYE_SQUINT)
    most = gap(l1, q1)
    k = 1.0 if most <= EYE_READS else (EYE_READS - now) / (most - now)
    st = dict(st, lid=lid + (l1 - lid) * k, squint=sq + (q1 - sq) * k)
    if st.get('cheek'):                                # a smiling eye's lower lid arches up over what is left
        st['cheek'] = st['cheek'] * (1 - k)
    g = min(EYE_TALLER, max(1.0, EYE_READS / max(most, 1e-6)))
    wide = 1 + (EYE_WIDER - 1) * (g - 1) / (EYE_TALLER - 1)
    return ey + 0.45 * h * (g - 1), w * wide, h * g, st   # (it grows down more than up: the brow sits just above)


def lash_marks(p, ex, ey, sgn, w, h, lid, k):
    """Long dark lashes along one eye's upper lid, longest at the outer corner; k (0..1) their length and count. Front
    and turned alike (Dumbsday V2 point 6: Yelena's were gone whenever she turned her head)."""
    for v in np.linspace(0.05, 1.0, 3 + int(4 * k)):
        x, y = ex + sgn * w * v, ey - h * (1 - v * v) * (1 - lid)
        ln = (3 + 6 * k) * (0.6 + 0.6 * v)
        a = math.radians(100 - 55 * v)                 # straight up at the middle, out at the corner
        p.line([(x, y), (x + sgn * ln * math.cos(a) * 0.5, y - ln * math.sin(a) * 0.6),
                (x + sgn * ln * math.cos(a), y - ln * math.sin(a))], INK, 1.3 + 0.8 * k)


def eye(p, ex, ey, sgn, w, h, iris, st, lid_c, liner=2.6, lower=1.4, lashes=False, smoky=None, iris_r=0.95, pupil_r=0.42):
    """One opening between two lids, the iris cut to it (no line ever crosses the white). st: lid (0 open .. 1 shut),
    look (-1 .. 1 across), gaze_dy (down +), squint (lower lid up), closed. Small on screen it opens until it reads
    (readable); st 'lash_k' (0..1): long lashes riding the lid (lash_marks)."""
    ey, w, h, st = readable(p, ex, ey, w, h, st)
    us = np.linspace(-1, 1, 15)
    if smoky:                                          # made-up eyes: a flat dark shadow round the opening
        p.poly(curve([(ex - w - 4, ey + 1), (ex - w * 0.4, ey - h - 7), (ex + w * 0.5, ey - h - 8), (ex + w + 7, ey - 3),
                      (ex + w * 0.6, ey + h + 3), (ex - w * 0.5, ey + h + 3)], 4), smoky, None)
    if st.get('closed'):
        fixtrace.eye(p, True, [(ex + w * u, ey + v * h) for u, v in ((-1, 0), (0, -1), (1, 0), (0, 0.8))], iris, lid_c)
        p.line([(ex + w * u, ey + 1 + h * 0.45 * (1 - u * u)) for u in us], INK, liner)
        return
    lid, squint = st.get('lid', 0.0), st.get('squint', 0.0)
    up_open = [(ex + w * u, ey - h * (1 - u * u)) for u in us]
    # A heavy lid (acting learning, chat 2): past a quarter down the lid's edge flattens into a straight cut across
    # the coloured part (the bored, smug, sleepy eye), drawn a little heavier, instead of the same arch shrunk (at
    # half down that moved 3 frame dots at medium size and read as an open eye). Below a quarter: as before.
    fl = max(0.0, min(1.0, (lid - LID_FLAT_FROM) / 0.35))
    fl = fl * fl * (3 - 2 * fl)
    up = [(ex + w * u, ey - h * ((1 - fl) * (1 - u * u) * (1 - lid) + fl * min(1 - u * u, 1 - lid))) for u in us]
    liner = liner * (1 + 0.45 * fl)
    # The smiling eye (acting learning chat 6, st 'cheek' 0..1): a felt smile lifts the cheek, which pushes the lower
    # lid UP into an arch, its middle above its corners (S1: cheek raiser 6). A squint only flattens the lid; on an
    # eyes-only face (the Patriot's mask) the arch is the smile. 0 for every face before.
    cheek = max(0.0, min(1.0, st.get('cheek', 0.0)))
    lc = 0.8 * (1 - squint)
    if cheek:                                          # the arch stops just short of the eye's middle: the dark dot
        lc = min(lc, max(lc - CHEEK_ARCH * cheek, -0.05))   # stays in view (past it, a blank shut eye: chat 6's look)
    lo = [(ex + w * u, ey + h * lc * (1 - u * u)) for u in us]
    if cheek:                                          # never past the upper lid: a slit stays open
        lo = [(x, max(y, yu + h * 0.18 * (1 - u * u))) for (x, y), (_, yu), u in zip(lo, up, us)]
    opening = up + lo[::-1][1:-1]
    fixtrace.eye(p, lid >= EYE_SHUT, opening, iris, lid_c)
    p.poly(opening, (250, 250, 247), None)
    cx, cy = ex + st.get('look', 0.0) * w * 0.38, ey + st.get('gaze_dy', 0.0)
    circ = lambda r: [(cx + r * math.cos(a), cy + r * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 22, endpoint=False)]
    ir = clip_convex(opening[::-1], circ(h * iris_r))
    if len(ir) >= 3:
        p.poly(ir, iris, None)
    pu = clip_convex(opening[::-1], circ(h * pupil_r))
    if len(pu) >= 3:
        p.poly(pu, INK, None)
    if lid > 0.02:
        p.poly(up_open + up[::-1], lid_c, None)
    p.line(lo, INK if smoky else dk(lid_c, 0.7), lower)
    if cheek > 0.15:                                   # the cheek's soft fold under the arched lid
        k = min(1.0, (cheek - 0.15) / 0.5)
        p.line([(ex + w * 0.85 * u, ey + h * (0.55 + 0.25 * (1 - cheek)) - h * 0.35 * cheek * (1 - u * u)) for u in us],
               dk(lid_c, 0.78), 1.0 + 1.2 * k)
    if st.get('lash_k'):
        lash_marks(p, ex, ey, sgn, w, h, lid, st['lash_k'])
    if lashes == 'lid':                                # DWP'd chat 7 (Sam, 3 Dec: "2 stray black lines above her eyes"):
        # the lashes ON the upper lid, wherever the lid is (the GTA flicks sat at a wide-open lid's height, so on a
        # heavy-lidded eye they floated above it); the lid line thickened, two flicks off its outer end
        out = [(x, y) for (x, y), u in zip(up, us) if sgn * u > 0.55]
        p.line(up, INK, liner + 1.2)
        for q in (out[0], out[len(out) // 2], out[-1]):
            p.line([q, (q[0] + sgn * w * 0.16, q[1] - h * 0.32)], INK, liner * 0.75)
        return
    p.line(up, INK, liner)
    if lashes:
        tip = up[-1] if sgn > 0 else up[0]
        p.line([tip, (tip[0] + sgn * 7, tip[1] - 5)], INK, liner * 0.8)


def profile_eye(p, ex, ey, fwd, w, h, iris, st, lid_c, liner=2.6, lower=1.4, iris_r=0.95, pupil_r=0.42):
    """An eye seen from the side (Sam, 17 Dec, the Vetoed aide side on: "his eyes are looking directly to the side
    like he's a fish or a reptile, rather than facing forwards"). The front eye squashed sideways is still an almond
    with the iris in its middle: it stares out of the side of the head. Side on (Loomis; every profile drawing):
      - the opening is a WEDGE: its back corner a point, its front open, the upper lid sloping down and back to the
        corner, the lower lid a short shallow line; it is about half as wide as the eye seen from the front;
      - the iris is seen EDGE ON: a tall narrow oval pushed right up to the front of the opening, the pupil a sliver at
        its front; no white in front of it, the white only behind it;
    fwd: +1 if the face looks to screen right, -1 left. st as faces.eye (lid, closed, gaze_dy, squint); a glance
    across ('look') moves the iris only a little (from the side it mostly turns towards or away from us)."""
    ey, w, h, st = readable(p, ex, ey, w, h, st)
    us = np.linspace(0.0, 1.0, 9)
    h = h * 1.25                                                           # side on the opening looks taller for its width
    X = lambda a: ex + fwd * a * w * 1.6                                   # noqa: E731  forward along the face
    back = (X(-0.38), ey + h * 0.12)
    top, front, bot = (X(0.26), ey - h * 0.92), (X(0.42), ey - h * 0.05), (X(0.30), ey + h * 0.62)
    if st.get('closed'):                                                   # shut: the lid's line, corner to front
        p.line([(back[0] + (front[0] - back[0]) * u, back[1] + (front[1] + h * 0.35 - back[1]) * u
                 - h * 0.12 * math.sin(math.pi * u)) for u in us], INK, liner)
        return
    lid, squint = st.get('lid', 0.0), st.get('squint', 0.0)
    bot = (bot[0], bot[1] - h * 0.35 * squint)
    top_l = (top[0], top[1] + (bot[1] - top[1]) * 0.85 * lid)             # the lid comes down over the front
    up = [(back[0] + (top_l[0] - back[0]) * u, back[1] + (top_l[1] - back[1]) * u - h * 0.18 * math.sin(math.pi * u))
          for u in us]                                                     # upper lid: a slight arch back to front
    fr = [(top_l[0] + (bot[0] - top_l[0]) * u + fwd * w * 0.16 * math.sin(math.pi * u),
           top_l[1] + (bot[1] - top_l[1]) * u) for u in us[1:-1]]         # the eyeball's front, bulging forward
    lo = [(bot[0] + (back[0] - bot[0]) * u, bot[1] + (back[1] - bot[1]) * u + h * 0.06 * math.sin(math.pi * u))
          for u in us]
    opening = up + fr + lo[:-1]
    fixtrace.eye(p, lid >= EYE_SHUT, opening, iris, lid_c)
    p.poly(opening, (250, 250, 247), None)
    cx = X(0.30 + 0.04 * st.get('look', 0.0))
    cy = ey + st.get('gaze_dy', 0.0) - h * 0.05

    def oval(rx, ry, ox=0.0):
        return [(cx + fwd * ox * 1.3 + rx * 1.3 * math.cos(a), cy + ry * math.sin(a))
                for a in np.linspace(0, 2 * math.pi, 22, endpoint=False)]
    cl = opening if _area_signed(opening) < 0 else opening[::-1]
    ir = clip_convex(cl, oval(h * iris_r * 0.36, h * iris_r * 0.92))
    if len(ir) >= 3:
        p.poly(ir, iris, None)
    pu = clip_convex(cl, oval(h * pupil_r * 0.3, h * pupil_r * 0.95, ox=h * iris_r * 0.16))
    if len(pu) >= 3:
        p.poly(pu, INK, None)
    if lid > 0.02:                                                         # the lowered lid in the skin's shade
        up_open = [(back[0] + (top[0] - back[0]) * u, back[1] + (top[1] - back[1]) * u - h * 0.18 * math.sin(math.pi * u))
                   for u in us]
        p.poly(up_open + up[::-1], lid_c, None)
    p.line(lo, dk(lid_c, 0.7), lower)
    p.line(up + [(fr[0][0], fr[0][1])], INK, liner)                        # the upper lid line, over the front's top


def _area_signed(pts):
    return sum(x0 * y1 - x1 * y0 for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1])) / 2


def talk_or(p, sp, t, fx, my, rest):
    m = sp.get('mouth', 'rest')
    if isinstance(m, str) and m.startswith('v:') and m != 'v:rest':
        mouths.draw(p, sp, fx, my, m[2:])
    else:
        rest()


AVG = dict(face_wide=0.872, jaw_wide=0.82, forehead_wide=0.942, eyes_apart=1.325, eye_size=0.186, eye_open=0.313,
           eye_tilt=2.474, brow_high=0.586, brow_slope=-9.371, nose_long=0.417, nose_wide=0.641, mouth_wide=0.802,
           lip_top=0.121, lip_low=0.183, philtrum=0.133, chin_long=0.295)


MEASURED = {}      # a measured likeness's face, by who (people_famous / people_walliams fill it)
PUSH = {}          # how far each likeness is pushed
TUNE = {}          # per measure, an extra push where the first check found the drawing under the photo (rule 49)


def target(who, average=False):
    """The measures to draw: the person's, pushed further from the middle (or the middle itself, for the twin)."""
    if average:
        return dict(AVG)
    m, k = MEASURED[who], PUSH[who]
    return {key: AVG[key] + k * TUNE[who].get(key, 1.0) * (m[key] - AVG[key]) for key in AVG}


def layout(m):
    """Where everything goes, as fractions of the face height H (forehead top 0 .. chin 1; x from the middle),
    laid out on MediaPipe's average face (likeness.canonical) and moved to give the measures m."""
    fw = m['face_wide']
    ew = m['eye_size'] * fw
    gap = m['eyes_apart'] * ew
    ecx = gap / 2 + ew / 2
    ipd = 2 * ecx
    eye_y = 0.32
    eh = m['eye_open'] * ew                            # the opening's height (upper lid to lower lid)
    lid_top = eye_y - eh / 2
    brow_y = lid_top - m['brow_high'] * ew             # the brow's lower edge over the pupil (landmark 52)
    slope = math.tan(math.radians(m['brow_slope']))   # + rises to the outside
    nose_y = 0.283 + m['nose_long'] * 0.717
    lip0 = nose_y + m['philtrum'] * 0.717
    mw = m['mouth_wide'] * ipd
    lip13 = lip0 + m['lip_top'] * mw
    lip17 = lip13 + 0.006 + m['lip_low'] * mw
    want17 = 1.0 - m['chin_long'] * 0.717                # the chin's length: meet it halfway by moving the mouth
    k = 1.0 + 0.5 * ((want17 - nose_y) / (lip17 - nose_y) - 1.0)
    lip0, lip13, lip17 = (nose_y + (v - nose_y) * k for v in (lip0, lip13, lip17))
    return dict(fw=fw, jw=m['jaw_wide'] * fw, fhw=m['forehead_wide'] * fw, ew=ew, ecx=ecx, eye_y=eye_y, eh=eh,
                lid_top=lid_top, brow_y=brow_y, slope=slope, nose_y=nose_y, nw=m['nose_wide'] * ipd, lip0=lip0,
                lip13=lip13, lip17=lip17, mw=mw, tilt=math.tan(math.radians(m['eye_tilt'])))


H = 172.0          # the face height in the person's own units (the library's heads are about 190 from crown to chin)


class Face:
    """Turns the layout's fractions into the person's units: x across from the face's middle, y down from the top of
    the forehead. `tq` (0..1) turns it towards a three-quarter view facing our right (features slide to the near
    side, the far half narrows), so the likeness survives the turn (newsdesk_cast's way)."""

    def __init__(self, hx, hy, tq=0.0, turn=0.0, down=0.0):
        self.cx, self.top = hx + turn * 12, hy - 72 + 10 * down
        self.hx, self.tq = hx, tq

    def x(self, u):
        k = 1.0 - 0.38 * self.tq if u < 0 else 1.0 - 0.1 * self.tq     # the far side (our left) narrows
        return self.cx + 0.2 * self.tq * H + u * H * k

    jaw = None          # acting chat 5: a Jaw (the dropped jaw) moves everything under the lips down; None at rest

    def __call__(self, u, v):
        return (self.x(u), self.top + (v + (self.jaw.dy(u, v) if self.jaw else 0.0)) * H)

    def pts(self, uvs):
        return [self(u, v) for u, v in uvs]


# ---- The open jaw (acting learning chat 5, 3 Dec): startled's dropped jaw and furious's shout, front and turned.
# Learnt from real faces (Openverse photos, notes/learn/acting-library/photos/CREDITS.md): the jaw is a hinged bone,
# so dropping it moves the chin, the lower teeth and the lower lip down together, and the face gets LONGER (the chin
# and the jaw's outline move, the cheeks stretch); the top teeth and the upper lip stay with the skull. A gasp
# (surprise, S1 AU26/27): a narrow upright oval, lips soft, only the top teeth's edge. A shout (anger, S1 AU10+16+
# 20+26): the upper lip drawn up off the top teeth, the lower lip pulled down off the bottom row, the corners dragged
# down and out, a squarer opening about as wide as the closed mouth, the tongue low.
# Channels: sp['jaw'] 0..JAW_TOP (1: the chin drops JAW_DROP face heights) and sp['shout'] 0..1 (0 the gasp's soft
# oval, 1 the shout's lips drawn back). The drop is one field (Jaw.dy) used by every point drawn on the face, front
# (Face) and turned (turnhead.TurnFace), so the outline, a beard, stubble and the mouth all move as one jaw.
JAW_DROP = 0.15        # the chin's drop at jaw 1 (face heights): 36 frame dots on a medium shot's face, 72 close
JAW_TOP = 1.3


def _smooth(t):
    t = min(1.0, max(0.0, t))
    return t * t * (3 - 2 * t)


class Jaw:
    """The dropped jaw as a field: dy(u, v) face heights down for a point drawn at (u, v). Above the lips' meeting
    line nothing moves; just under it the lower lip drops with the mouth's opening shape (full in the middle, none at
    the corners: they stay joined); further down it eases into the bone's drop (the whole chin; the jaw's sides less,
    as the bone turns on its hinge under the ear; nothing past the face's edge: hair, ears)."""

    def __init__(self, L, sp, mw=None):
        s = max(0.0, min(1.0, sp.get('shout', 0.0)))
        self.d = JAW_DROP * max(0.0, min(JAW_TOP, sp.get('jaw', 0.0)))
        self.s = s
        self.ohw = (mw if mw is not None else L['mw']) / 2 * (0.52 + 0.4 * s)   # the opening's half width (a gasp
        #                                                       narrows to an upright oval; a shout is the mouth's width)
        self.p = 0.55 - 0.3 * s                                                 # 0.55 an oval, 0.25 squarer
        self.cdn = 0.02 * s + self.d * (0.22 + 0.18 * s)   # the corners come down as the jaw opens: a gasp's to a
        #         round oval (level corners hung the opening from a flat bar), a shout's dragged down (the top lip an
        #         arch over a box)
        self.l13, self.deep = L['lip13'], L['lip17'] + 0.06
        self.fe, self.jc = L['fw'] * 0.5, L['jw'] * 0.25

    def opening(self, u):
        g = 1 - (u / self.ohw) ** 2
        return g ** self.p if g > 0 else 0.0

    def bone(self, u):
        """The jaw turns on its hinge under the ear: the chin (middle) drops most, the jaw's corners (the sides) least,
        evenly in between (a smoothed step bulged the turned jaw into a pouch, chat 5's own look)."""
        a = abs(u)
        k = 1 - 0.75 * min(1.0, a / self.fe)
        return k * max(0.0, 1 - (a - self.fe) / 0.03) if a > self.fe else k

    def line(self, u):
        """Where the lips meet (face heights): level, or bent down to the dragged corners. Nothing above it drops
        (the shout's top lip hung down at the corners in hooks while the field started at the level line)."""
        g = 1 - (u / self.ohw) ** 2
        return self.l13 + self.cdn * (1 - max(0.0, g))

    def dy(self, u, v):
        b = self.line(u)
        if not self.d or v <= b:
            return 0.0
        t = _smooth((v - b) / (self.deep - b))
        o = self.opening(u)
        return self.d * (o + (self.bone(u) - o) * t)


def _ring_out(loop, thick):
    """Each point of a closed loop pushed outwards (away from the loop's middle side) by its own thickness."""
    n = len(loop)
    area = sum(loop[i][0] * loop[(i + 1) % n][1] - loop[(i + 1) % n][0] * loop[i][1] for i in range(n))
    sgn = -1.0 if area > 0 else 1.0
    out = []
    for i, (x, y) in enumerate(loop):
        (x0, y0), (x1, y1) = loop[i - 1], loop[(i + 1) % n]
        tx, ty = x1 - x0, y1 - y0
        d = math.hypot(tx, ty) or 1.0
        out.append((x - sgn * ty / d * thick[i], y + sgn * tx / d * thick[i]))
    return out


def open_mouth(p, f, L, sp, lip_c):
    """The open mouth on a dropped jaw (Jaw above), drawn in the face's own (u, v) so the jaw's field opens it and
    the turned face's frame wraps it round the head. Inside, teeth and tongue are placed on screen between the lips'
    inner edges, so nothing spills outside the opening; the lips are a band round the opening, fullest in the middle
    (a lip pushed straight down stood off the upright sides of a shout as spikes, chat 5's own look)."""
    jw = f.jaw if getattr(f, 'jaw', None) else Jaw(L, sp)
    s, l13, ohw = jw.s, L['lip13'], jw.ohw
    cdn = jw.cdn                                     # the corners dragged down (shout): the top lip an arch
    raise_ = 0.01 + 0.017 * s                        # the upper lip lifted off the top teeth (a gasp: their edge)
    dark, teeth, tongue = (70, 26, 30), (248, 248, 242), (196, 90, 96)
    us = [ohw * k for k in np.linspace(-1, 1, 25)]

    def g(u):
        return max(0.0, 1 - (u / ohw) ** 2)

    def top_in(u):
        return l13 + cdn * (1 - g(u)) - raise_ * g(u) ** 0.5

    def bot_in(u):
        return l13 + 0.0015 + cdn * (1 - g(u)) + 0.01 * s * g(u) ** 0.5

    hu = (f(0.0, 0.5)[1] - f(0.0, 0.0)[1]) * 2       # the face's height on screen (person units)
    n = len(us)
    T = _no_fold([f(u, top_in(u)) for u in us])
    Bt = _no_fold([f(u, bot_in(u)) for u in us])
    rest_y = [f(u, l13 - 0.0005)[1] for u in us]     # where the top teeth's edge sits (the skull's: never drops)
    loop = T + Bt[::-1][1:-1]
    up_t = [hu * (0.015 - 0.007 * s) * g(u) ** 0.4 for u in us]                    # the upper lip's fullness
    lo_t = [hu * (0.034 - 0.018 * s) * g(u) ** 0.5 for u in us]                    # the lower lip's (none at the
    #                                                   corners: a corner stood out past the mouth as a flap)
    ring = _ring_out(loop, up_t + lo_t[::-1][1:-1])
    p.poly(ring, lip_c, INK, 1.4)                    # both lips (unsmoothed: smoothing put points on the corners)
    p.poly(ring[:n] + T[::-1], dk(lip_c, 0.86), None)                               # the upper lip a shade darker
    p.poly(T + Bt[::-1], dark, None)

    # Inside, each part is a stretch of the column from the top lip's edge (T) to the bottom lip's (Bt) at the same
    # place, so it can never leave the opening (a turned shout's teeth poked out past the far corner, chat 5).
    def at(i, k):
        k = min(1.0, max(0.0, k))
        return (T[i][0] + (Bt[i][0] - T[i][0]) * k, T[i][1] + (Bt[i][1] - T[i][1]) * k)

    def k_y(i, y):                                   # the share of column i down to screen height y
        h = Bt[i][1] - T[i][1]
        return (y - T[i][1]) / h if h > 1e-6 else 1.0

    mid = [abs(u) < ohw * 0.7 for u in us]           # the tongue: a low hump on the floor's middle
    tg = [at(i, k_y(i, Bt[i][1] - hu * (0.03 + 0.005 * s) * g(us[i]) ** 0.5 * mid[i])) for i in range(n)]
    p.poly(tg + Bt[::-1], tongue, None)
    tt = [at(i, k_y(i, rest_y[i] + hu * 0.004 * s)) for i in range(n)]      # the top teeth, down to their own edge
    p.poly(T + tt[::-1], teeth, None)
    if s > 0.05:                                     # the bottom row: the lower lip pulled down off it (shout)
        lt = [at(i, max(k_y(i, tt[i][1]), k_y(i, Bt[i][1] - hu * 0.022 * s * g(us[i]) ** 0.3))) for i in range(n)]
        p.poly(lt + Bt[::-1], teeth, None)
    p.line(T + Bt[::-1] + T[:1], INK, 2.0)


def _no_fold(pts):
    """A turned mouth's far half folds back on itself round the cheek: from the middle out, each point no nearer the
    middle (across the screen) than the one before."""
    c = len(pts) // 2
    out = list(pts)
    for step in (-1, 1):
        i = c
        while 0 <= i + step < len(out):
            x0, (x1, y1) = out[i][0], out[i + step]
            if (x1 - x0) * step < 0:
                out[i + step] = (x0, y1)
            i += step
    return out


def outline_uv(L, chin_w=0.36, crown=-0.17):
    """The head's outline (fractions), round from the left temple over the crown and down to the chin."""
    fw, jw, fhw = L['fw'], L['jw'], L['fhw']
    right = [(fhw * 0.5 * 0.93, 0.0), (fhw * 0.5, 0.16), (fw * 0.5, 0.43), (fw * 0.5 * 0.97, 0.6),
             (jw * 0.5, 0.82), (jw * 0.5 * chin_w + 0.04, 0.965), (0.0, 1.0)]
    top = [(fhw * 0.5 * 0.7, crown * 0.6), (0.0, crown)]
    left = [(-u, v) for u, v in right[::-1][1:]]
    return [(-u, v) for u, v in top[::-1]] + top[1:] + right + left + [(-fhw * 0.5 * 0.93, 0.0), (-fhw * 0.5 * 0.7, crown * 0.6)]


def welling(p, ex, ey, w, h, k, squint=0.0):
    """Eyes filling up (sp['tears'] 0..1; The Patriot Christmas Special, 23 Dec): water standing on the lower lid, a light in
    it, and past a half a drop swelling over the lid."""
    us = np.linspace(-0.86, 0.86, 11)
    lo = [(ex + w * u, ey + h * 0.8 * (1 - squint) * (1 - u * u)) for u in us]
    d = h * (0.22 + 0.30 * k)
    p.poly([(x, y - d * (1 - (u / 0.9) ** 2)) for (x, y), u in zip(lo, us)] + lo[::-1], (176, 214, 236), None)
    p.line([(ex + w * u, ey + h * 0.8 * (1 - squint) * (1 - u * u) - d * 0.55) for u in (-0.45, -0.2, 0.05)], (250, 253, 255), 2.0)
    if k > 0.5:
        x, y, r = ex + w * 0.30, ey + h * 0.74 * (1 - squint), h * 0.62 * k
        p.poly(curve([(x, y - r * 0.5), (x + r * 0.42, y + r * 0.45), (x + r * 0.34, y + r * 0.95), (x, y + r * 1.15), (x - r * 0.34, y + r * 0.95), (x - r * 0.42, y + r * 0.45)], 3),
               (176, 214, 236), (92, 132, 160), 1.5)


def eyes(p, f, L, sp, iris, lid_c, liner=2.6, wide=0.0, iris_r=0.95, pupil_r=0.42, scale=1.0, lashes=False, lash_k=0.0):
    """Both eyes (traitors_cast.eye: one opening between two lids, the iris cut to it). wide (0..1): the stare."""
    w = L['ew'] * H / 2 * scale
    k = 1 + 0.55 * wide
    h = L['eh'] * H / 1.8 * k * scale
    st = dict(lid=sp.get('lid4', 0.08) * (1 - wide), look=sp.get('look', 0.0), squint=sp.get('squint', 0.0),
              closed=sp.get('blink', False), gaze_dy=sp.get('gaze_dy', 0.0), cheek=sp.get('cheek', 0.0), lash_k=lash_k)
    # Acting learning, chat 2 (3 Dec): the stare opens the LIDS, the coloured part keeps its size, so white shows
    # above it (FACS surprise: upper lid raiser). Before, the iris grew with the opening: a bigger eye, never a
    # stare (Sam, The Patriot 5: "far too big", "psycho").
    for sgn in (-1, 1):
        ex, ey = f(sgn * L['ecx'], L['eye_y'])
        ww = w * (1 - 0.3 * f.tq if sgn < 0 else 1.0)
        eye(p, ex, ey, sgn, ww, h, iris, st, lid_c, liner=liner, iris_r=iris_r / k, pupil_r=pupil_r / k, lashes=lashes)
        if sp.get('tears'):
            welling(p, ex, ey, ww, h, sp['tears'], sp.get('squint', 0.0))


BROW_FLOOR = 0.15     # the least gap between a brow's lower edge and the eye's top, in eye heights (brow_uv)


def brow_uv(L, thick=0.034, up=0.0, frown=0.0, arch=0.0, taper=0.0, peak=0.21):
    """One brow's outline (our right side, x from the face's middle) in the layout's fractions. arch bends the two
    ENDS down from the peak (face tool chat 10: lifting the peak instead lifted the whole brow off the measured
    height, so Kemi's thin arched brows sat a fifth of an eye above her own); peak: where the peak sits, eye widths
    out from the eye's middle (0.21 the house's)."""
    ecx, ew = L['ecx'], L['ew']
    xi, xo, xm = ecx - 0.69 * ew, ecx + 0.98 * ew, ecx + peak * ew
    y_m = L['brow_y'] - thick * 0.35 - up
    yi = y_m + L['slope'] * (xm - xi) * 1.0 + frown + arch * 0.6
    yo = y_m - L['slope'] * (xo - xm) + arch
    ym = y_m - 0.008
    th = thick
    # BROW_FLOOR (Sam, 19 Dec, Thor in Dumbsday: "eyebrows arch diagonally downwards until they are below his eye ...
    # I've seen this before in other films"): a measured down-slope, a frown and an arch all add at the ends, and
    # nothing stopped the sum, so a cross face drew the outer end down beside the eye. Every brow's lower edge now
    # stops above the eye's top (each end, every film): the brow can tilt as far as that, never past it.
    if 'eye_y' in L and 'eh' in L:
        floor = L['eye_y'] - L['eh'] / 1.8 - BROW_FLOOR * L['eh']
        yo = min(yo, floor - th * 0.15 * (1 - taper))
        yi = min(yi, floor - th * 0.55)
        ym = min(ym, floor - th * 0.45)
    return [(xi, yi - th * 0.45), (xm, ym - th * 0.6), (xo, yo - th * 0.2 * (1 - taper)), (xo + 0.01, yo + th * 0.15 * (1 - taper)),
            (xm, ym + th * 0.45), (xi, yi + th * 0.55)]


def brows(p, f, L, c, thick=0.034, raise_=0.0, frown=0.0, arch=0.0, taper=0.0, peak=0.21):
    """Filled brows from inner to outer end at the measured height and slope. raise_ lifts them (surprise);
    frown pulls the inner ends down (narrowed, accusing). raise_ may be a pair (our left, our right): one brow up.
    arch bends the ends down from the peak; taper (0..1) thins the outer end (the face tool's house heads)."""
    for sgn in (-1, 1):
        up = raise_[0 if sgn < 0 else 1] if isinstance(raise_, (tuple, list)) else raise_
        uv = brow_uv(L, thick, up, frown, arch, taper, peak)
        p.poly(curve(f.pts([(sgn * u, v) for u, v in uv]), 3), c, None)


LOPSIDED = dict(brow=0.032, mouth=3.2, hair=0.075)   # Job K proposal 5 (Sam: Y, 11 Nov), the driver sheet's amounts


def lop(sp):
    """A face a touch uneven, for INVENTED people only (a likeness head stays as measured): sp['lopsided'] True for
    LOPSIDED, or a dict of its keys. brow: our left brow that much higher; mouth: our right corner lifted (smile
    units); hair: the side hair on our right reaching that much higher (the head's own drawing reads it)."""
    v = sp.get('lopsided')
    return dict(LOPSIDED) if v is True else dict(v or {})


NOSES = ('full', 'small', 'button', 'straight', 'snub')   # Sam, 4 Dec (Huang-derful): "We can't just have one nose
#   that people use." full: the kit's first nose (bridge line, inked wings); small: a short, narrow nose, the wings a
#   soft shade, only the base inked; button: a little round tip; straight: a long thin bridge in shade, a neat inked
#   base; snub: short and a touch upturned, the nostrils showing. A cast picks one each (people file: "nose: small").


def nose(p, f, L, skin, style=None):
    """The nose in one of the kit's shapes (NOSES); 'full' (the default) is the bridge as one line down one side, the
    tip and the nostril wings at the measured width."""
    nw, y = L['nw'], L['nose_y']
    sd = dk(skin, 0.72)
    if style and style != 'full':
        if style not in NOSES:
            raise ValueError(f'faces.nose: no nose {style!r} (the kit has {", ".join(NOSES)})')
        k = dict(small=0.7, button=0.62, straight=0.68, snub=0.72)[style]
        w = nw * k
        if style == 'straight':
            p.line(open_curve(f.pts([(-0.02, L['eye_y'] + 0.03), (-0.028, y - 0.06), (-0.018, y - 0.02)]), 3), sd, 1.6)
        if style in ('small', 'snub'):
            for sgn in (-1, 1):                    # the wings: a soft shade, no ink
                p.line(open_curve(f.pts([(sgn * w * 0.34, y - 0.05), (sgn * w * 0.48, y - 0.028), (sgn * w * 0.3, y - 0.006)]), 3), sd, 1.6)
        if style == 'button':
            p.line(open_curve(f.pts([(-w * 0.36, y - 0.024), (-w * 0.3, y - 0.002), (0.0, y + 0.006), (w * 0.3, y - 0.002),
                                (w * 0.36, y - 0.024)]), 3), INK, 1.5)
        else:
            lift = 0.012 if style == 'snub' else 0.0
            p.line(open_curve(f.pts([(-w * 0.26, y - 0.004 - lift), (0.0, y + 0.003 - lift), (w * 0.26, y - 0.004 - lift)]), 3), INK, 1.4)
        nr = (3.2, 2.0) if style != 'snub' else (3.8, 2.6)
        for sgn in (-1, 1):
            p.poly(oval(*f(sgn * w * 0.17, y - 0.014 - (0.01 if style == 'snub' else 0.0)), nr[0], nr[1], 10), dk(skin, 0.55), None)
        return
    p.line(f.pts([(-0.025, L['eye_y'] + 0.02), (-0.04, y - 0.07)]), sd, 1.8)
    for sgn in (-1, 1):                                # the wings: a curve round each side of the nose's base
        p.line(open_curve(f.pts([(sgn * nw * 0.32, y - 0.075), (sgn * nw * 0.5, y - 0.045), (sgn * nw * 0.46, y - 0.012),
                            (sgn * nw * 0.26, y - 0.002)]), 3), INK, 1.8)
    p.line(open_curve(f.pts([(-nw * 0.2, y - 0.002), (-0.03, y + 0.005), (0.0, y - 0.004), (0.03, y + 0.005),
                        (nw * 0.2, y - 0.002)]), 3), INK, 1.6)
    for sgn in (-1, 1):
        p.poly(oval(*f(sgn * nw * 0.2, y - 0.016), 5, 3, 10), dk(skin, 0.5), None)


def lips(p, f, L, sp, lip_c, fx_my):
    """Closed lips at the measured width and fullness; talking shapes from mouths.draw (the series' lip sync)."""
    if sp.get('jaw', 0.0) > 0:                      # acting chat 5: the dropped jaw's open mouth (open_mouth)
        return open_mouth(p, f, L, sp, lip_c)
    fx, my = fx_my
    mw, l0, l13, l17 = L['mw'], L['lip0'], L['lip13'], L['lip17']
    ls = sp.get('lip_scale')                         # Sam, 17 Dec (Coplifting): a person's closed lips thinner (0.75 = 25% less)
    if ls and ls != 1.0:
        l0, l17, mw = l13 - (l13 - l0) * ls, l13 + (l17 - l13) * ls, mw * ls     # width as well as thickness
    smile = sp.get('smile', 0.0)
    sr = smile + lop(sp).get('mouth', 0.0)              # our right corner (lifted on a lopsided face)

    # A smirk (Sam, 26 Nov, Open Wounds note 24.2: "it doesn't read as a satisfied smirk but a neutral expression";
    # FACS: a smirk is ONE lip corner pulled up and back, unilateral AU12, lips closed; satisfied adds the cheek
    # raised on that side, AU6). sp['smirk'] 0..1 lifts our right corner SMIRK_UP face heights and pulls it out, the
    # lips pressed a little thinner, a short crease at that corner. smile alone lifts both corners 0.004 a unit:
    # half a pixel at 0.45, too little to read.
    k = max(-SMIRK_TOP, min(SMIRK_TOP, sp.get('smirk', 0.0)))         # below 0: our LEFT corner (the near cheek of a head
    side = -1 if k < 0 else 1                                # turned the other way)
    k = abs(k)

    # corners (Disgraced chat 5, Sam 30 Nov: Milburn's facial acting is the minimum): BOTH closed-lip corners up
    # (+, pleased, proud) or down (-, tired, defeated) by CORNERS_UP face heights a unit. smile's 0.004 a unit is
    # half a pixel and never read on a turned face; a separate channel, so finished films keep their mouths.
    cn = max(-CORNERS_TOP, min(CORNERS_TOP, sp.get('corners', 0.0))) * CORNERS_UP

    def rest_line():
        """Disgraced chat 7 (Sam, 30 Nov, note 4 and after: Huw's closed lip "has an angle so he looks like he is
        biting his lip", then "really poor with strange angles and flaps of skin above it"). The closed mouth as one
        soft line, level corner to corner (both corners lifted by `corners` alike; no one-sided smirk), with slim
        lips either side of it that taper to the corners: no flap above, no pointed ends."""
        hw = mw / 2 * 0.92
        ly = l13 - 0.004 * smile - 0.4 * cn                   # level: the corners lift gently
        mid = l13 + 0.006 + 0.1 * cn                           # pleased: the middle sits a touch below the corners
        line = curve([(-hw, ly), (-hw * 0.45, mid - 0.001), (0.0, mid), (hw * 0.45, mid - 0.001), (hw, ly)], 6)
        scr = f.pts(line)
        # on a turned face the far corner wraps round the cheek and folds back on itself (the old drawing's "biting"
        # hook): from the middle outwards, keep each half only while it still runs away from the middle on screen
        c = len(scr) // 2
        keep = [c]
        for step in (-1, 1):
            i, d = c, 0.0
            while 0 <= i + step < len(scr):
                dx = scr[i + step][0] - scr[i][0]
                dy = scr[i + step][1] - scr[i][1]
                if (d and dx * d <= 0) or abs(dy) > 0.6 * abs(dx):     # folds back, or turns up steeply (a tick)
                    break
                d = d or dx
                i += step
                keep.append(i)
        # the lips (Sam, chat 7: "I do like the clean line style and shape, I just think it needs a little bit of
        # 'lip'", to match the journalist's): a slim upper lip and a fuller lower one in the lip colour, thinly
        # inked like his, each tapering to nothing at the corners (rounded, no points), over the same kept span
        ks = sorted(keep)
        taper = lambda u: max(0.0, 1 - (u / hw) ** 2) ** 0.6           # noqa: E731
        up = [(u, y - 0.011 * taper(u) + (0.003 if abs(u) < hw * 0.12 else 0.0)) for u, y in (line[i] for i in ks)]
        lo = [(u, y + 0.02 * taper(u)) for u, y in (line[i] for i in ks)]
        mid_line = [line[i] for i in ks]
        p.poly(curve(f.pts(mid_line + up[::-1]), 2), dk(lip_c, 0.86), INK, 1.3)
        p.poly(curve(f.pts(mid_line + lo[::-1]), 2), lip_c, INK, 1.3)
        p.line([scr[i] for i in ks], INK, 2.4)

    def turned_acting():
        """A turned face's (three-quarter) closed mouth when it acts: corners DOWN or a smirk. Acting learning chat 8.
        Down (chat 7's look: barely changed, a small pout). Learnt from photos of turned frowns (study only): the line
        is an ARCH, highest in the middle, BOTH ends bending down, the near end hooking down at its last third (FACS
        15), the lower lip following the line (not fattened: that was the pout), a short fold under the near corner.
        The old line dropped evenly from a third in, so on the turned arch it was one straight slope: tilted lips.
        Smirk (chat 8's measure: on the FAR corner it moved 3.5 to 5.7 frame dots at a medium shot, under the phone's
        10; its crease floated off the near corner as specks). Learnt from photos of turned smirks: the line rises
        from the middle towards the smirking corner and curls up there, the lips following it, the cheek creased
        beside it. The front's lift sat all in the last few points, which the arch squeezes into a stub at the far
        corner. turnhead.mouth_frame marks a turned mouth; the turned rest and smile are drawn as before."""
        hw = mw / 2
        d = -cn                                                  # the corners' drop, face heights (down is +v)
        cf = TURN_DOWN if d > 0 else 1.0
        prof = ((0.0, 0.0), (0.3, 0.06), (0.62, 0.3), (0.85, 0.66), (1.0, 1.0))      # a corner's share along a half
        sprof = {0.0: 0.0, 0.3: 0.14, 0.62: 0.42, 0.85: 0.72, 1.0: 1.0}               # the smirk's rise along its half
        #   (the middle already up SMIRK_MID of it: the whole line rises across towards the smirk, as in the photos)
        lift = SMIRK_UP * k * TURN_SMIRK

        def y(s, a, g):
            return (l13 + 0.004 + d * cf * g - (0.004 if a == 1.0 else 0.0)
                    - lift * ((SMIRK_MID + (1 - SMIRK_MID) * sprof[a]) if s == side else SMIRK_MID * (1 - a)))
        line = [(s * hw * a, y(s, a, g)) for s in (-1, 1) for a, g in (prof[::-1] if s < 0 else prof[1:])]
        thick = lambda a, t: t * max(0.0, 1 - a ** 2) ** 0.55      # noqa: E731  each lip tapers to the corners
        top_t = l13 - l0 - 0.004
        bot_t = (bl_rest - l13) * (TURN_DOWN_LOWER if d > 0 else 1.0) * (1 - 0.25 * min(1.0, k))   # pressed: thinner
        up = [(u, v - thick(abs(u) / hw, top_t)) for u, v in line]
        lo = [(u, v + thick(abs(u) / hw, bot_t)) for u, v in line]
        p.poly(curve(f.pts(line + up[::-1]), 3), dk(lip_c, 0.86), INK, 1.5)
        p.poly(curve(f.pts(line + lo[::-1]), 3), lip_c, INK, 1.5)
        p.line(open_curve(f.pts(line), 3), INK, 2.2)
        crease = dk(sp.get('skin', V_SKIN), 0.72)
        sx = [f(s * hw, line[0][1])[0] - f(0.0, l13)[0] for s in (-1, 1)]
        n = -1 if abs(sx[0]) > abs(sx[1]) else 1                # the near corner: the longer half on screen
        end = {-1: line[0], 1: line[-1]}                         # each corner's (u, v)
        if d > 0.012 and not (k > 0.2 and side == n):            # the fold the pulled-down corner presses into the cheek
            cx_, cy_ = end[n]
            p.line(open_curve(f.pts([(cx_ * 1.015, cy_ + 0.008), (cx_ * 1.045, cy_ + 0.012 + 0.3 * d),
                                     (cx_ * 1.05, cy_ + 0.012 + 0.7 * d)]), 3), crease, 1.6)
        if k > 0.2 and side == n:                                # the smirk's crease, close beside its corner (near
            #                                                          side only: at the far corner it sat on the lip)
            cx_, cy_ = end[side]
            p.line(open_curve(f.pts([(cx_ * 1.03, cy_ - 0.016 * k), (cx_ * 1.07, cy_ + 0.004),
                                     (cx_ * 1.03, cy_ + 0.02 * k)]), 3), crease, 1.6)

    bl_rest = L['lip17']

    def rest():
        if sp.get('rest_line'):
            return rest_line()
        if L.get('turned') and (cn < 0 or k):
            return turned_acting()
        hw = mw / 2
        ry = l13 - 0.004 * sr - SMIRK_UP * k - cn               # the smirking corner
        rx = hw * (1 + 0.1 * k)
        bl = l17 - 0.012 * k                                    # pressed: the lower lip a little thinner
        pts = (lambda q: f.pts([(side * x, y) for x, y in q])) if k else f.pts
        ly = l13 - 0.004 * smile - cn                            # the other corner
        top = curve(pts([(-hw, ly), (-hw * 0.4, l0 + 0.006 - 0.3 * cn), (0.0, l0 + 0.012 - 0.004 * k),
                           (hw * 0.4, l0 + 0.006 - 0.01 * k - 0.3 * cn), (rx, ry), (0.0, l13 + 0.004)]), 3)
        bot = curve(pts([(-hw, ly), (0.0, l13 + 0.004), (rx, ry), (hw * 0.5, bl - 0.01 - 0.008 * k - 0.3 * cn),
                           (0.0, bl), (-hw * 0.5, bl - 0.01 - 0.3 * cn)]), 3)
        p.poly(top, dk(lip_c, 0.86), INK, 1.5)
        p.poly(bot, lip_c, INK, 1.5)
        # acting learning chat 2: drawn as a closed loop this line doubled back as a straight second mouth line once
        # the corners or a smirk moved it; open now whenever the mouth acts. At rest it stays exactly as Sam approved
        # the finished faces (there the loop lies on the line, about 1 frame dot off; reserve job R17)
        line = open_curve if (cn or k) else curve
        p.line(line(pts([(-hw, ly - 0.002 * smile), (-hw * 0.3, l13 + 0.004 - 0.25 * cn),
                          (hw * 0.3, l13 + 0.004 - 0.008 * k - 0.25 * cn),
                            (rx, ry - 0.002 * k)]), 3), INK, 2.2)
        if k > 0.2:                                             # the crease the pulled corner presses into the cheek
            p.line(open_curve(pts([(rx + 0.012, ry - 0.018 * k), (rx + 0.02, ry + 0.004), (rx + 0.012, ry + 0.022 * k)]), 3),
                   dk(sp.get('skin', V_SKIN), 0.72), 1.6)
    talk_or(p, dict(sp, lips=True, lip_c=lip_c), 0.0, fx, my, rest)


SMIRK_UP = 0.04                  # a full smirk's corner lift (face heights): about 8 px on a house head
CORNERS_UP = 0.03                # both corners' lift at corners 1 (face heights): about 6 px on a house head
# Acting learning, chat 2 (3 Dec): the range past 1, so a medium shot (face 240 frame dots tall) can reach the
# 10-dot floor a phone shows; 1 keeps its old size, so every setting Sam passed looks the same. Top sizes from the
# phone-size sheet (no clown mouth): actcheck flags a setting above them.
CORNERS_TOP = 1.8
LID_FLAT_FROM = 0.25           # a top lid lower than this flattens into a heavy, straight cut (eye)
SMIRK_TOP = 1.3
TURN_DOWN = 1.5                  # acting chat 8: a turned face's corner drop at the corner (a share of cn, as the front)
TURN_DOWN_LOWER = 0.75            # its lower lip's fullness, a share of the rest's (fuller read as a pout)
TURN_SMIRK = 1.3                 # acting chat 8: a turned smirk's lift, a share of the front's (the arch squeezes it)
SMIRK_MID = 0.3                  # a turned smirk lifts the mouth's middle this share of its corner's lift
V_SKIN = (232, 178, 152)          # the house mouth's default skin and lip (fair, pink)
V_LIP = (204, 134, 120)


def ears(p, f, L, skin, turn=0.0):
    """`turn` (-1..1): the head's leftover turn in this front drawing as a share of the 22.5 degrees where views.snap
    swaps to the turned drawing (near ear only); the far ear (our left for a turn to the right, +) narrows and slides
    in to nothing by then, so it never pops out at the swap (Sam, 10 Dec)."""
    far = -1 if turn > 0 else 1
    w = min(1.0, abs(turn))
    for sgn in (-1, 1):
        if sgn < 0 and f.tq > 0.5:
            continue
        kx = 1.0 - w if (sgn == far and w) else 1.0
        if kx < 0.12:
            continue
        ex, ey = f(sgn * (L['fw'] * 0.5 + 0.01), 0.42)
        ex -= sgn * 11 * (1.0 - kx)
        p.poly(oval(ex, ey, 11 * kx, 24, 20), skin, INK, 2.4)
        __import__('fixtrace').part(p, 'ear', oval(ex, ey, 11 * kx * 1.15, 24 * 1.1, 20))   # fixcheck: skin by rights
        p.line([(ex - sgn * 2 * kx, ey - 10), (ex + sgn * 3 * kx, ey), (ex - sgn * 1 * kx, ey + 10)], dk(skin, 0.7), 1.4)


def tufts(pts, amp, step, out=1.0, seed=0):
    """A hair edge: the polyline resampled every `step` and every other point pushed `amp` to one side (out=+1 to the
    left of the travel direction, -1 to the right), so the edge is a row of small pointed tufts, not a ruled line."""
    import random
    rng = random.Random(seed)
    res = []
    for (u0, v0), (u1, v1) in zip(pts, pts[1:]):
        d = math.hypot(u1 - u0, v1 - v0)
        n = max(1, int(d / step))
        nu, nv = -(v1 - v0) / (d + 1e-9), (u1 - u0) / (d + 1e-9)
        for k in range(n):
            t = k / n
            u, v = u0 + (u1 - u0) * t, v0 + (v1 - v0) * t
            if k % 2:
                a = amp * out * rng.uniform(0.6, 1.0)
                u, v = u + nu * a, v + nv * a
            res.append((u, v))
    res.append(pts[-1])
    return res


def inside(poly, x, y):
    """Point in polygon (ray casting)."""
    n, c = len(poly), False
    for i in range(n):
        (x1, y1), (x2, y2) = poly[i], poly[i - 1]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1 + 1e-12) + x1:
            c = not c
    return c


GRIN_WIDE = 0.76   # Sam, 4 Dec (Huang chat 6, his grin 3): "Make that mouth size standard in our project, as the wide
#                    grin problem is an old one": every shared grin is this share of the mouth measured off the photos
#                    (was 1.12 here and 1.15 in people_famous; his photos' own width, 1.0, still read wide)
GRIN_REF = 2.0   # the camera scale of the close-ups Sam passed the grin at (the cast sheets' heads): the grin's lines
#                  keep that share of the mouth on anyone drawn smaller (house_mouth)


def house_mouth(p, f, L, kind, lip=None, skin=None, wide=None, gap=0.0, creases=1.0, drop=None, scaled=False):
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
        hw *= GRIN_WIDE if wide is None else wide
        # Huang chat 2 (Sam on cast v2: "why does the lower mouth look too wide and weird? Upper one looks okay"):
        # the house's lines shrink slower than the drawing (Pen.w), so on a small figure the grin's outline and its
        # thick top lip were twice the close-up's share of the mouth: they covered the teeth and the dark inside, a
        # flat wide band. Below the close-up's size the grin's lines shrink WITH the mouth (its look kept).
        base = p.pen if hasattr(p, 'pen') else p
        cs = getattr(getattr(base, 'cam', None), 's', GRIN_REF)
        gk = min(1.0, (max(cs, 0.05) / GRIN_REF) ** 0.4) if scaled else 1.0   # (the front house grin)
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
