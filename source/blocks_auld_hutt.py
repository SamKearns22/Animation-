#!/usr/bin/env python3
"""MAP  blocks_auld_hutt: Prince Andrew as a great slug-bodied creature, and the gold gowns of the five fed-up women chained to him (Auld Lang Syne, 31 Dec 2026; from our film Andrew the Hutt).
HE is the joke, never they: floor-length, high-necked, long-sleeved gowns, ordinary standing poses, bored faces. Our own creature: a garden slug's skirt and tail, a shirt collar and tie; nothing traced from anyone's film.

  In a people file, one line:   flat: hutt gown [cuff L | cuff R]     the gold gown with its red trim and a plain iron cuff on that wrist (R if left out)
  creature(S, x, z, u, t, ex, ...) .. him on a blocks_flat.Sheet: x, z the middle of his foot in metres; u his size (1: 3.2 m high); breathes and sways by t; ex: a mouth and a face (blocks_speech.Lips.at gives it)
  extra(F, t) ....................... for a film's own extra(t): him on his platform and the chains, wherever the shot's place has a piece `hutt platform`. F: film_plan's FROM_PLAN
  SINGS[0] .......................... how his mouth is worked out: None: the plan's lines by `andrew` move it (`line 7 andrew: ... sung, off`: he is in nobody's `people:`), and with no such line in the plan he
                                      sings slow open notes by himself; or a function t -> dict(say=.., jaw=..) or {}
  SWAY[0] ........................... seconds for one sway, there and back (4.4); or a function t -> -1 (his left of the picture) to 1: the film's shared sway goes here
  LOOK[0] ........................... a function t -> dict(look=(x, y), brow=.., lids=..), or None: his own slow looks
He faces us only: no side or back view, no walk. His head stays flat and front on (it leans with the sway); his eyes look anywhere. His arms are his own two short ones: he cannot link hands.

    python3 source/blocks_auld_hutt.py OUT.png [T]      him alone
"""
import math
import os
import sys

import cv2
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import blocks_body as B                  # noqa: E402
import blocks_face as BF                 # noqa: E402
import blocks_flat as FL                 # noqa: E402
import blocks_shapes  # noqa: E402,F401
import houseline                         # noqa: E402
import rustic                            # noqa: E402
from arceus import curve                 # noqa: E402
from blocks_dd_b import On, cuff, stand  # noqa: E402
import blocks_auld_moscow                # noqa: E402,F401  its champagne glass, for anybody's hand

GOLD, GILT, IRON = (214, 172, 74), (212, 170, 84), (92, 94, 102)
SAND, BELLY, SPOT, FOLD, FOOT = (201, 164, 118), (232, 206, 160), (174, 134, 92), (158, 120, 84), (184, 146, 102)
SHIRT, TIE = (238, 236, 230), (34, 34, 42)
PINK, YELLOW, BLUE, WHITE = (214, 62, 112), (246, 206, 74), (62, 128, 190), (244, 240, 230)          # the hat, the blower, the confetti
SINGS, SWAY, LOOK, ACTS = [None], [4.4], [None], [None]
dk = B.dk
C = 'c'                                  # a corner, in a list of points for curve()


# ================================================================================================ the gown
def _trim(G):
    return dk(G['s']['top'], .74)


def _gown(S, G, m):
    """A plain long evening gown, high at the neck: a soft drape across the chest and a narrow gilt belt."""
    o = On(S, G, m)
    if not o.side:
        ink = dk(G['s']['top'], .62)
        for q in ([(-.34, .47), (-.05, .36), (.22, .19)], [(-.16, .47), (.06, .38), (.26, .26)]):
            o.line(q, .7, ink)
    o.piece([(-.5, .142), (.5, .142), (.5, .098), (-.5, .098)], GILT, .7)


def _gown_collar(S, G):
    if G['side'] and G.get('torso') is not None:
        _gown(S, G, G['torso'] & ~G['skirt'] if G.get('skirt') is not None else G['torso'])
    stand(S, G, _trim(G), .548, .470, 1.14)


def _gown_arm(S, G, sd, path, rr, m):
    cuff(S, G, path, rr, m, -.060, -.030, _trim(G), .7)
    if sd in G['s'].get('chained', 'R'):                                    # a plain iron cuff over the sleeve's end, and the ring the chain is on
        cuff(S, G, path, rr, m, -.036, -.002, IRON, .9, grow=.008)
        p = path[-1] + np.array([0, -.010]) * G['k']
        S.shape(S.disc(p, .013 * G['k']), IRON, .8)


def _folds(S, G, m, A, B_):
    """The skirt: long soft folds, A, B_: its two edges, waist to hem. (No red panel down the front, as the old film had: against the red platform it read as a gap
    between two trouser legs.)"""
    n, ink = len(A), dk(G['s']['top'], .62)
    at = lambda x, i: A[i] + (B_[i] - A[i]) * x                             # noqa: E731
    for x, y0, y1 in ((.24, .30, .985), (.44, .12, .985), (.70, .22, .985)):
        q = [at(.5 + (x - .5) * (.72 + .28 * i / n), i) for i in range(int(n * y0), int(n * y1))]
        if len(q) > 2:
            S.line(np.array(q), .7, ink, clip=m)


FL.KIT['hutt_gown'] = dict(paint=_gown, collar=_gown_collar, arm=_gown_arm)


def dress_as(s, line):
    """`flat: hutt gown` on a CAST entry: floor-length, high-necked, long-sleeved."""
    import blocks_skirts as SK
    w = line.split()
    if w[:2] != ['hutt', 'gown'] or len(w) not in (2, 4):
        raise ValueError(f'flat {line!r}: hutt gown, or hutt gown cuff L (or R)')
    col = s.get('top', GOLD)
    s = SK.dress(s, col, long=1.05, flare=.035)
    for k in ('short', 'seam'):
        s.pop(k, None)
    s.update(wear='plain_jumper', kit='hutt_gown', top=col, chained=w[3] if len(w) == 4 else 'R', shoe=(46, 36, 38), tights=(46, 36, 38))
    s['skirt'] = dict(s['skirt'], print=_folds)
    s.update(head=s['head'] * .90, neck=s.get('neck', 74) * 1.10)            # a fashion model's proportions: a small head on a long neck
    if s.get('tint'):                                                       # made up for the evening: shadow on the lids, a dark brow
        s['tint'] = dict(s['tint'], lid=(150, 104, 112), brow=dk(s['tint'].get('hair', (90, 60, 50)), .55))
    return s


def smartphone(S, G, sd, how):
    """A big phone held up in front of her, its back to us: big enough to be read as one from across the room (.10 x .20 m; a real one is .078 x .163)."""
    import blocks_poses as PO
    at, o, k = PO._prop(S, G, sd, dict(how, tilt=how.get('tilt', 0)))
    w, y0, y1, r = .050, -.035, .165, .014
    q = [(cx + r * math.cos(a), cy + r * math.sin(a)) for cx, cy, a0 in ((w - r, y1 - r, 0), (-w + r, y1 - r, 90), (-w + r, y0 + r, 180), (w - r, y0 + r, 270)) for a in np.radians(np.linspace(a0, a0 + 90, 5))]
    S.shape(S.poly(at(np.array(q))), how.get('col', (36, 38, 46)), soft=1. * S.ss)
    S.shape(S.poly(at(np.array([(.004, y1 - .062), (.038, y1 - .062), (.038, y1 - .014), (.004, y1 - .014)]))), (120, 124, 138), .6)
    PO._fist(S, G, sd, how, S.disc(G['hand' + sd], B.hand_r(G['s']) * G['k']), PO._skin(G))


FL.HELD['smartphone'] = smartphone


# ================================================================================================ his head
_FACE = {}


def _face():
    """Andrew's own traced head (references/faces/andrew), spread sideways from the cheeks down, the mouth much wider."""
    if 'f' not in _FACE:
        P = BF.load('andrew')
        P = dict(P, push=P['push'] + [dict(at=(0, 205), r=(420, 105), s=(1.86, 1.0)), dict(at=(0, -20), r=(420, 160), s=(1.16, 1.0))])
        _FACE['f'] = BF.Face(P)
    return _FACE['f']


WIDE = {}


def _wide():
    """Milburn's ten mouths, as everybody's, only much wider: a slow slug's gape."""
    if not WIDE:
        for n, (gob, bent, teeth, tongue) in BF.Draw.MILBURN.items():
            kx, ky = (1.55, 1.25) if n in 'OUW' else (2.05, 1.12)
            f = lambda q: None if q is None else tuple(np.array(q) * [kx, ky, kx, ky]) if isinstance(q, tuple) else [(x * kx, y * ky) for x, y in q]      # noqa: E731
            WIDE[n] = (f(gob), bent, f(teeth), f(tongue))
    return WIDE


_HEADS = {}


def _head(ex, scale, pen):
    """His head as a picture: (RGBA, its box in the head's units), kept, since he holds a look."""
    key = (tuple(sorted((k, tuple(np.round(v, 2)) if isinstance(v, tuple) else round(float(v), 2)) for k, v in ex.items())), round(scale, 4), pen)
    if key not in _HEADS:
        if len(_HEADS) > 60:
            _HEADS.clear()
        F, was = _face(), BF.Draw.MILBURN
        BF.Draw.MILBURN = _wide()
        try:
            im, _, box = F.layer(np.eye(3), scale, dict(ex), line=pen)
        finally:
            BF.Draw.MILBURN = was
        _HEADS[key] = np.asarray(im), box
    return _HEADS[key]


CHIN = 232.                              # the lowest of his jowls, in the head's units
UNIT = .00318                            # metres a unit: the head is 1.45 m tall


# ================================================================================================ his body
def _wag(t, F=None):
    """His sway, -1 to 1: the film's own shared sway if it has a song, else his own slow one."""
    s = SWAY[0]
    if callable(s):
        return float(s(t))
    song_ = getattr(F, 'song', None)
    if song_ is not None:
        return float(song_.sway(t))
    return math.sin(2 * math.pi * t / s)


def _breath(t):
    """0 out, 1 in: in slower than out, never quite the same twice."""
    u = (t / 3.9 + .06 * math.sin(t * .7)) % 1
    return .5 - .5 * math.cos(math.pi * u / .58) if u < .58 else .5 + .5 * math.cos(math.pi * (u - .58) / .42)


ease = lambda q: float(np.clip(q, 0, 1)) ** 2 * (3 - 2 * float(np.clip(q, 0, 1)))                    # noqa: E731


def acts(t, plan=None):
    """What he is up to at t: dict(at_mouth 0 to 1: the party blower at his lips, out 0 to 1: how far it is unrolled, blow: he is blowing, gasp 0 to 1: heaving for breath after it, bites [(when, how hard)]: what sets him
    wobbling). plan: dict(blows=[(from, to)], beats=[times])."""
    bl = sorted((plan or {}).get('blows') or [(.4 + 2.2 * k, 1.2 + 2.2 * k) for k in range(int(t / 2.2) + 2)])
    out = dict(at_mouth=0., out=0., blow=False, gasp=0., bites=[])
    for i, (a, b) in enumerate(bl):
        near_ = i and a - bl[i - 1][1] < .75                                # the next puff comes at once: the blower stays by his lips
        after = i + 1 < len(bl) and bl[i + 1][0] - b < .75
        up = 1. if near_ and t >= bl[i - 1][1] else ease((t - a + .26) / .22)
        dn = 0. if after else ease((t - b - .10) / .24)
        if a - .26 <= t < b + .40 or near_ and bl[i - 1][1] <= t < b:
            out['at_mouth'] = max(out['at_mouth'], up * (1 - dn))
        if a <= t < b:                                                      # a wheeze: out most of the way, it sags as his breath fails, then one last heave
            u = (t - a) / (b - a)
            out['blow'] = True
            out['out'] = float(np.interp(u, (0, .20, .45, .62, .78, .92, 1), (0, .80, .66, .48, 1., .94, .55))) + .02 * math.sin(t * 60)
        elif b <= t < b + .16:
            out['out'] = .55 * (1 - ease((t - b) / .16))
        if b + .06 <= t < b + .50:
            out['gasp'] = max(out['gasp'], math.sin(math.pi * min(1., (t - b - .06) / .44)))
        out['bites'] += [(q, w) for q, w in ((a, 1.5), (a + .66 * (b - a), 1.1), (b + .08, 1.2)) if q <= t]
    return out


def _jig(t, beats, hits):
    """A wobble that starts at every beat and every bite and dies away: function of a height -> metres across."""
    B_ = [(b, .5) for b in beats if 0 <= t - b < 1.1] + [(b, w) for b, w in hits if 0 <= t - b < 1.1]

    def go(z):
        return sum(w * math.exp(-(t - b) / .30) * np.sin(2 * math.pi * 2.6 * (t - b) - 1.9 * np.asarray(z, float)) for b, w in B_) if B_ else 0. * np.asarray(z, float)
    return go


BODY = [(-2.30, .10), (-2.42, .24), (-2.40, .42), (-2.28, .50), (-2.12, .44), (-1.92, .40, C), (-1.92, .40, C), (-1.68, .52), (-1.44, .60), (-1.28, .62, C), (-1.28, .62, C), (-1.10, .86), (-.94, .98), (-.82, 1.00, C), (-.82, 1.00, C),
        (-.78, 1.30), (-.64, 1.48), (-.52, 1.52, C), (-.52, 1.52, C), (-.46, 1.84), (-.22, 2.08), (.04, 2.22), (.46, 2.30), (.90, 2.22), (1.18, 2.04), (1.36, 1.82), (1.42, 1.56, C), (1.42, 1.56, C), (1.60, 1.42), (1.66, 1.20),
        (1.58, 1.02, C), (1.58, 1.02, C), (1.80, .90), (1.88, .66), (1.78, .46, C), (1.78, .46, C), (1.92, .34), (1.90, .16), (1.78, .06, C), (-2.10, .05, C)]
FRONT = [(.02, .06, C), (-.10, .40), (-.13, .80), (-.06, 1.22), (.10, 1.58), (.46, 1.72), (.84, 1.58), (1.04, 1.22), (1.14, .80), (1.12, .40), (1.02, .06, C)]
SPOTS = [(-1.94, .28, .055), (-1.70, .38, .045), (-1.44, .28, .065), (-1.20, .52, .05), (-1.02, .34, .06), (-.90, .78, .06), (-.68, .50, .05), (-.60, 1.02, .06), (-.42, .72, .045), (-.30, 1.02, .04), (1.44, 1.24, .05), (1.62, .74, .055),
         (1.32, .74, .045), (1.52, .28, .05), (1.30, 1.52, .035)]
FOLDS = ([(-1.92, .41), (-1.80, .30), (-1.80, .18)], [(-1.28, .63), (-1.12, .50), (-1.08, .30)], [(-.82, 1.01), (-.62, .84), (-.56, .56)], [(-.52, 1.53), (-.34, 1.40), (-.24, 1.18)], [(1.42, 1.57), (1.28, 1.44), (1.20, 1.24)],
         [(1.58, 1.03), (1.40, .96), (1.28, .78)], [(1.78, .47), (1.56, .44), (1.36, .30)])
WET = [(-1.60, .50, .16, .020, 14), (-1.02, .84, .13, .020, 44), (-.68, 1.36, .10, .020, 50), (-.30, 1.90, .16, .024, 46), (1.62, 1.28, .09, .020, -62), (1.80, .76, .09, .020, -66), (1.12, 1.96, .10, .020, -44)]      # wet patches: x, z, half length, half width, lie


def _blob(c, r, seed, sq=1., n=20):
    g = np.linspace(0, 2 * np.pi, n + 1)[:-1]
    q = r * (1 + .17 * np.sin(3 * g + seed) + .11 * np.sin(2 * g + 2.3 * seed))
    return np.c_[c[0] + q * np.cos(g), c[1] + sq * q * np.sin(g)]


def creature(S, x, z, u, t, ex=None, act=None, sway=None, beats=(), shadow=True):
    """Him on the sheet. act: acts() at t; sway: -1 to 1; beats: when the song beats. Returns dict(fist=(x, z)): the hand that holds the chains."""
    act = act or acts(t)
    sw, br = _wag(t) if sway is None else sway, _breath(t)
    jig = _jig(t, beats, act['bites'])
    swell, lurch = act['gasp'], .55 * act['out']                             # he heaves for breath, and sinks as he blows it out
    bare = S.im.copy()
    ex = dict(ex or {})
    if act['at_mouth'] > .6 and not act['gasp']:                            # lips shut round the mouthpiece, straining
        import blocks_speech as BS
        ex.update(say=BS.CUT.index('U') + 1, jaw=BS.OPEN['U'], smile=0., squint=.8 if act['blow'] else .3, lids=.55 if act['blow'] else .9, brow=.2, look=(.35, .15))
    elif act['gasp'] > .12 and _said(ex) == 'rest':                         # gasping: the mouth wide, the eyes popping
        import blocks_speech as BS
        c = 'A' if act['gasp'] > .5 else 'a'
        ex.update(say=BS.CUT.index(c) + 1, jaw=BS.OPEN[c], smile=0., squint=0., lids=1.2, brow=1.3, worry=1.)

    def W(p, lean=1., soft=1.):
        """His own metres -> the sheet's: the breath swells his front, the wobble runs up him, the sway bends him over more the higher up."""
        p = np.atleast_2d(np.asarray(p, float))[:, :2].copy()
        h = np.clip(p[:, 1] / 2.3, 0, 1.5)
        mid = np.exp(-((p[:, 1] - .95) / .75) ** 2)
        out = .5 + (p[:, 0] - .5) * (1 + (.022 * br + .05 * swell) * mid * (p[:, 0] > -.8))
        w = soft * np.clip(p[:, 1] / .5, 0, 1) * np.exp(-((p[:, 1] - .9) / .85) ** 2)
        p[:, 0] = out + .034 * w * jig(p[:, 1]) + lean * sw * .13 * h ** 1.5
        p[:, 1] = p[:, 1] * (1 + .012 * br - .035 * lurch) - .02 * abs(sw) * h + .016 * w * jig(p[:, 0] * 1.3 + 2.)
        return p * u + [x, z]

    def cut(pts, closed=True):
        q = curve([(a * 100, b * 100, *c) for a, b, *c in pts], closed)
        return np.asarray(q, float)[:, :2] / 100.
    # the slime he lies in, running over the platform's edge
    if shadow:
        k = np.linspace(-2.44, 2.02, 260)
        low = -.055 - .012 * np.sin(k * 5.1) - .010 * np.sin(k * 11.7 + 1)
        for a, d, w, sp in ((-1.98, .20, .050, .31), (-1.22, .34, .060, .23), (-.52, .15, .045, .41), (.16, .26, .055, .27), (.92, .38, .062, .19), (1.52, .18, .050, .36)):
            low -= d * (.80 + .20 * math.sin(t * sp * 2 + a * 7)) * np.exp(-((k - a) / w) ** 4)
        e_ = np.sqrt(np.clip(np.minimum(k + 2.44, 2.02 - k) / .16, 0, 1))      # it thins out at both ends
        S.shape(S.poly(W(np.vstack([np.c_[k, .02 + .02 * e_], np.c_[k, .02 + (low - .02) * e_][::-1]]), 0, 0)), SLIME, .8)
    # the foot: a slug's soft frilled skirt, under everything; it ripples along slowly
    k = np.linspace(0, 1, 120)
    end = np.minimum(1, np.minimum(k, 1 - k) / .02) ** .5                   # rounded off at both ends
    S.shape(S.poly(W(np.vstack([np.c_[-2.30 + 4.24 * k, .06 + .10 * end], np.c_[1.94 - 4.24 * k, .06 - (.034 + .014 * np.sin(k * 74 - t * .9)) * end]]), 0, 0)), FOOT, .9)
    # the body, its spots, its rolls, its wet skin
    m = S.poly(W(cut(BODY)))
    S.shape(m, SAND, 1.)
    slim = cv2.erode(m, np.ones((3, 3), np.uint8), iterations=max(1, int(S.lw)))
    for i, (a, b, r) in enumerate(SPOTS):
        S.fill(slim & S.poly(W(_blob((a, b), r * 1.12, i, .72))), SPOT)
    for a, b, l_, w_, lie in WET:
        g, c_, s_ = np.linspace(0, 2 * np.pi, 26)[:-1], math.cos(math.radians(lie)), math.sin(math.radians(lie))
        q = np.c_[l_ * np.cos(g), w_ * np.sin(g) * (1 + .3 * np.cos(2 * g))]
        S.fill(slim & S.poly(W(q @ np.array([[c_, s_], [-s_, c_]]) + [a, b - .05])), WETSKIN)
    for q in FOLDS:
        S.line(W(cut(q, False)), .85, FOLD)
    f = S.poly(W(cut(FRONT)))
    S.shape(f, BELLY, .9, clip=m)
    for b, a0, a1, d in ((1.32, .10, .92, .07), (1.02, .00, 1.02, .09), (.72, -.05, 1.07, .09), (.42, -.02, 1.04, .08), (.19, .06, .98, .05)):      # the rolls of his front, hanging one over the next
        a = np.linspace(a0, a1, 30)
        S.line(W(np.c_[a, b - d * np.sin(np.pi * (a - a0) / (a1 - a0)) ** .7]), .9, FOLD, clip=f)
    for i, (a, b) in enumerate(((.24, 1.02), (.70, 1.20), (.46, .67), (.92, .74), (.04, .70), (.80, .42), (.30, .34))):      # confetti stuck to him
        S.shape(S.poly(W(_paper((a, b), .030, i * 1.3))), (PINK, BLUE, WHITE, YELLOW)[i % 4], .6)
    # the collar and the tie, small, under his chins
    top = 1.46
    S.shape(S.poly(W([(.435, top - .10), (.565, top - .10), (.550, top - .21), (.450, top - .21)])), TIE, .9)
    S.shape(S.poly(W([(.452, top - .21), (.548, top - .21), (.590, top - .60), (.500, top - .70), (.410, top - .60)])), TIE, .9)
    for sg in (-1, 1):
        q = S.poly(W([(.5 + sg * .02, top - .08), (.5 + sg * .56, top + .24), (.5 + sg * .56, top + .02), (.5 + sg * .25, top - .30)]))
        S.shape(q, SHIRT, .9)

    # his arms: short, thick, soft; circle hands
    def limb(a, b, r0, r1, root=False):
        q = np.linspace(a, b, 24)
        r = np.linspace(r0, r1, 24) * u
        S.shape(S.tube(W(q, 1, .5), r, end=not root), SAND, .95)
        if root:                                                            # the shoulder grows out of him: no line across it
            S.fill(S.tube(W(q[:15], 1, .5), r[:15] * np.linspace(1.12, .86, 15)) & slim, SAND)
    fist = np.array([-.06, 1.05])
    am = act['at_mouth']
    lift = .5 + .5 * math.sin(2 * math.pi * t / 5.3 + 1.)
    rest, mouth_ = np.array([1.66, 1.66 + .06 * lift]), np.array([1.04, 1.84])
    P_ = rest + (mouth_ - rest) * am
    P_[1] += .10 * math.sin(math.pi * am) * (0 < am < 1)                    # up and over, not straight across
    E1, E2 = np.array([-.62, 1.16]), np.array([1.90 - .10 * am, 1.16 + .10 * am])
    limb(np.array([-.24, 1.66]), E1, .215, .165, True)
    limb(E1, fist, .160, .118)
    S.fill(S.disc(W(E1)[0], .140 * u), SAND)
    S.shape(S.disc(W(fist)[0], .138 * u), BF_SKIN, .95)
    limb(np.array([1.20, 1.66]), E2, .215, .165, True)
    # another chin, then his head
    S.shape(S.poly(W(cut([(.02, 1.70), (.10, 1.50), (.30, 1.385), (.50, 1.36), (.70, 1.385), (.90, 1.50), (.98, 1.70)]))), BF_SKIN, .95)
    px = S.px * UNIT * u                                                    # the sheet's dots to a unit of the head
    im, box = _head(ex, px, S.lw)
    base = W([(.5, 1.50)])[0]
    ang = -5.0 * sw + 1.6 * float(jig(1.5))
    c, s = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    p0 = S.pt(base)
    M = np.array([[1, 0, box[0] * px], [0, 1, (box[1] - CHIN) * px]])       # the picture's dots -> from his chin
    R = np.array([[c, s], [-s, c]])
    M = np.c_[R @ M[:, :2], R @ M[:, 2] + p0]
    a = cv2.warpAffine(im, M.astype(np.float32), (S.W, S.H), flags=cv2.INTER_AREA if px < 1 else cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0)).astype(np.float32)
    al = a[..., 3:4] / 255.
    on = al[..., 0] > 0
    S.im[on] = np.round(S.im[on] * (1 - al[on]) + a[..., :3][on] * al[on]).astype(np.uint8)
    face = (al[..., 0] > .9).astype(np.uint8) * 255

    def H(p):
        """Places on his face, in the head's units (x right, y down from between the eyes) -> the sheet's metres."""
        q = (np.atleast_2d(np.asarray(p, float)) - [0, CHIN]) @ R.T * UNIT * u
        return base + q * [1, -1]
    if act['blow'] or act['gasp'] > .3:                                     # red in the face from it
        for sg in (-1, 1):
            S.fill(face & S.poly(H(_blob((sg * 92, 74), 27, sg, .8))), (222, 128, 116))
    _hat(S, H, t, float(jig(2.6)))
    said = _said(ex)
    tip = _tongue(S, H, said, t, 0.)
    if am < .6:
        _drool(S, H, t, sw, tip, 0.)
    # the party blower, and the arm that holds it, over his face
    _blower(S, W(P_, 1, .5)[0], u, act['out'], am, H([(6, MY + 5)])[0], t)
    limb(E2, P_, .160, .118)
    S.fill(S.disc(W(E2, 1, .5)[0], .140 * u), SAND)
    S.shape(S.disc(W(P_, 1, .5)[0], .138 * u), BF_SKIN, .95)
    _bits(S, H([(0, MY + 6)])[0], z + .02, u, t, act['bites'])
    rustic.thing(S, bare, tuple(W([(.5, 1.)], 0, 0)[0]), 0.)
    return dict(fist=W(fist)[0])


BF_SKIN, SLIME, WETSKIN, TONGUE = (233, 182, 164), (188, 194, 132), (222, 192, 146), (198, 96, 98)
MY = 120.                                # where his mouth is, down from between his eyes


def _said(ex):
    import blocks_speech as BS
    n = int(ex.get('say', 1) or 1)
    return BS.CUT[n - 1] if n > 1 else 'rest'


def _tongue(S, H, said, t, lurch):
    """A fat tongue that hangs out over his lip whenever the mouth is open, rolls from side to side and flaps in a belch. Returns its tip, or None."""
    long_ = dict(A=74, a=60, O=62, L=58, E=50, etc=40).get(said, 0)
    if not long_:
        return None
    top = dict(A=22, a=12, O=20, L=14, E=8, etc=6)[said]
    w = dict(O=19, etc=26).get(said, 33)
    side = 13 * math.sin(t * 2.3) + 6 * math.sin(t * 5.1) + lurch * 16 * math.sin(t * 38)
    long_ += 5 * math.sin(t * 3.7) + 16 * lurch
    k = np.linspace(0, 1, 14)
    mid = np.c_[side * k ** 1.6, MY + top + (long_ - top) * k + 6 * k ** 2]
    half = w * (.80 + .34 * np.sin(np.pi * np.clip(k * .82 + .06, 0, 1)))
    half = np.where(k > .72, half * np.sqrt(np.clip(1 - ((k - .72) / .30) ** 2, 0, 1)), half)
    q = np.vstack([mid + np.c_[-half, 0 * half], (mid + np.c_[half, 0 * half])[::-1]])
    S.shape(S.poly(H(q)), TONGUE, .9)
    S.line(H(mid[2:10]), .8, dk(TONGUE, .66))
    for i, y in ((-1, .46), (1, .60)):                                      # wet on it: two flat patches
        S.fill(S.poly(H(_blob((side * y ** 1.6 + i * w * .48, MY + top + (long_ - top) * y), 6.5, 2 + i, 1.7))), (224, 146, 142))
    return mid[-1] + [0, 1]


def _drool(S, H, t, sw, tip, lurch):
    """Strings of spit from the corners of his mouth and the end of his tongue: they stretch, swing a little behind him, let go and drop, and start again."""
    for i, (a, b, T, L, w) in enumerate(((-74, 9, 3.1, 128, 5.6), (78, 7, 2.6, 104, 5.0), (None, 0, 1.9, 92, 6.2), (-46, 14, 4.3, 70, 4.2))):
        if a is None:
            if tip is None:
                continue
            a, b = tip[0], tip[1] - MY - 3
        q = ((t + i * .83) % T) / T
        grow = ease(q / .78)
        fall = max(0., q - .80) * T
        long_ = L * (.18 + .82 * grow) if q < .80 else L * (1 - .72 * ease((q - .80) / .10))
        k = np.linspace(0, 1, 16)
        swing = 12 * math.sin(t * 2.2 + i * 2) * (.4 + .6 * grow) - 14 * sw * grow + lurch * 26 * math.sin(t * 31 + i)
        mid = np.c_[a + swing * k ** 2, MY + b + long_ * k]
        half = w * (.30 + .70 * (1 - k) ** 1.4 + (1.15 * np.exp(-((k - .94) / .10) ** 2) if q < .80 else 0.))
        S.shape(S.poly(H(np.vstack([mid + np.c_[-half, 0 * half], [mid[-1] + [0, half[-1] * 1.1]], (mid + np.c_[half, 0 * half])[::-1]]))), SPIT, .65, soft=.8 * S.ss)
        if q >= .80:                                                        # the drop, on its own, falling by weight
            y = MY + b + L + .5 * 9.8 * fall ** 2 / UNIT * .35
            S.shape(S.poly(H(np.c_[a + swing + 6.4 * np.cos(np.linspace(0, 6.28, 14)[:-1]), y + 9.0 * np.sin(np.linspace(0, 6.28, 14)[:-1])])), SPIT, .65, soft=.8 * S.ss)


SPIT = (214, 222, 188)


def _bits(S, at, floor, u, t, bites):
    """Spit flying out round the blower at every puff: thrown up and out, down again by weight, gone where they land."""
    for j, (b, hard) in enumerate(bites):
        age = t - b
        if not 0 <= age < 1.3:
            continue
        r = np.random.default_rng(1000 + int(round(b * 100)))
        for i in range(int(2 * hard + 1)):
            g, v = math.radians(float(r.uniform(195, 345))), float(r.uniform(1.2, 2.7)) * (.8 + .25 * hard)
            p = at + np.array([math.cos(g) * v * age, math.sin(g) * v * age * .9 - 4.9 * age * age]) * u
            size, c = float(r.uniform(.010, .022)) * u, SPIT
            if p[1] < floor:
                continue
            S.shape(S.poly(_blob(p, size, float(r.uniform(0, 6)), float(r.uniform(.6, 1.2)), 9)), c, .6, soft=.6 * S.ss)


def _paper(c, r, turn_):
    """A bit of confetti: a small square of paper."""
    g = turn_ + np.arange(4) * math.pi / 2 + np.array([0, .3, 0, .3])
    return np.c_[c[0] + r * np.cos(g), c[1] + r * np.sin(g)]


def _hat(S, H, t, wob):
    """A paper cone party hat, too small for him, a little to one side, on an elastic under his chins; a pompom on its point that wobbles."""
    for sg in (-1, 1):
        S.line(H([(sg * 78 + 14, -196), (sg * 138, -60), (sg * 150, 60), (sg * 128, 170)]), .8, (150, 60, 78))
    a, b, top = np.array([-66., -196.]), np.array([98., -186.]), np.array([44. + 10 * wob, -424.])
    k = np.linspace(0, 1, 16)
    foot = a + (b - a) * k[:, None] + np.c_[0 * k, 26 * np.sin(np.pi * k)]
    m = S.poly(H(np.vstack([foot, [top]])))
    S.shape(m, PINK, .95)
    slim = cv2.erode(m, np.ones((3, 3), np.uint8), iterations=max(1, int(S.lw)))
    for q0, q1, c in ((.16, .36, YELLOW), (.56, .76, BLUE)):                 # bands round it
        lo, hi = foot + (top - foot) * q0, foot + (top - foot) * q1
        S.shape(S.poly(H(np.vstack([lo, hi[::-1]]))), c, .6, clip=slim)
    g = np.linspace(0, 2 * np.pi, 40)[:-1]
    r = 27 + 5 * np.cos(9 * g)
    S.shape(S.poly(H(np.c_[top[0] + r * np.cos(g), top[1] - 6 + r * np.sin(g)])), WHITE, .9)


def _blower(S, fist, u, out, am, mouth, t):
    """A paper party blower: the mouthpiece in his fist, a striped paper tube that unrolls away from him as he blows (out 0 to 1) and curls up again. am: 1 at his lips (mouth), 0 held up at his side."""
    d0, d1 = np.array([.34, .94]), fist - mouth
    d1 = d1 / (np.linalg.norm(d1) + 1e-9) + [0, .05]
    d = d0 + (d1 - d0) * am
    d /= np.linalg.norm(d)
    n = np.array([-d[1], d[0]])
    f = lambda q: fist + (np.outer(np.asarray(q, float)[:, 0], d) + np.outer(np.asarray(q, float)[:, 1], n)) * u          # noqa: E731
    back = float(np.linalg.norm(fist - mouth)) / u * am + .20 * (1 - am)
    S.shape(S.poly(f([(-back, -.034), (-back, .034), (.20, .062), (.20, -.062)])), WHITE, .9)            # the mouthpiece
    L, w = .24 + 1.02 * max(0., out) + .30 * (1 - am), .070                    # at his side it hangs a little open, stripes showing
    k = np.linspace(.18, L, 40)
    bend = lambda x: .05 * out * np.sin((x - .18) * 4 + t * 30) * (x - .18)                               # noqa: E731  it quivers
    tube_ = S.poly(f(np.vstack([np.c_[k, bend(k) + w], np.c_[k, bend(k) - w][::-1]])))
    S.shape(tube_, YELLOW, .95)
    slim = cv2.erode(tube_, np.ones((3, 3), np.uint8), iterations=max(1, int(S.lw)))
    for i in range(int((L - .18) / .17) + 1):
        x = .24 + .17 * i
        S.fill(slim & S.poly(f([(x, -.2), (x + .07, -.2), (x + .11, .2), (x + .04, .2)])), PINK)
    r = .058 + (.125 - .05 * (1 - am)) * (1 - np.clip(out, 0, 1)) ** .8                         # what is still rolled up, at its end
    c = np.array([L + r * .35, float(bend(np.array([L]))[0]) + w - r])
    g = np.linspace(0, 2 * np.pi, 34)[:-1]
    S.shape(S.poly(f(c + r * np.c_[np.cos(g), np.sin(g)])), YELLOW, .95)
    g = np.linspace(0, 2 * np.pi * (1. + 1.4 * (1 - out)), 50)
    S.line(f(c + (r * .82 * (1 - g / g[-1] * .8))[:, None] * np.c_[np.cos(g + 1.5), np.sin(g + 1.5)]), 1., PINK)


# ================================================================================================ the chains
def chain(S, a, b, sag, link=.075, size=1., only=None):
    """A hanging chain from a to b (metres on the sheet): links alternately flat on and edge on. only: a function (x, y) -> which links are drawn."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    k = np.linspace(0, 1, 160)[:, None]
    p = a + (b - a) * k + np.array([0, -1.]) * sag * 4 * k * (1 - k)
    L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))]
    n = max(3, int(L[-1] / link))
    s = np.linspace(0, L[-1], n + 1)
    q = np.stack([np.interp(s, L, p[:, j]) for j in (0, 1)], 1)
    d = np.gradient(q, axis=0)
    d /= np.linalg.norm(d, axis=1, keepdims=True) + 1e-9
    g = np.linspace(0, 2 * np.pi, 15)[:-1]
    for i, (c, e) in enumerate(zip(q, d)):
        if only is not None and not only(*c):
            continue
        w = (.027 if i % 2 == 0 else .012) * size
        o = np.array([-e[1], e[0]])
        E = lambda m_: c + np.outer(np.cos(g) * link * .66 * m_, e) + np.outer(np.sin(g) * w * m_, o)          # noqa: E731
        S.shape(S.poly(E(1.)), IRON, .7, soft=.6 * S.ss)
        if i % 2 == 0 and w * S.px > 3 * S.ss:                              # near enough to see: the hole in the link
            S.fill(S.poly(E(.48)), (52, 40, 44))
    return p


# ================================================================================================ in a film
def song(t):
    """Slow open notes, when no line of his is in the plan: a held mouth, swapped."""
    n = ('A', 'O', 'a', 'M', 'A', 'E', 'O', 'U', 'M', 'A', 'a', 'O', 'E', 'rest')
    i = int(t / .42)
    import blocks_speech as BS
    c = n[(i * 5 + i // 14) % len(n)]
    return dict(say=BS.CUT.index(c) + 1, jaw=BS.OPEN[c])


def _his(F):
    return [ln for ln in F.lines if 'andrew' in (ln.get('who'), *(ln.get('also') or ())) and ln.get('_said')]


def _mouth(F, t):
    if SINGS[0] is not None:
        return dict(SINGS[0](t) or {})
    import blocks_speech as BS
    for ln in _his(F):                                                      # his words straight from the line, whether the plan calls it `off` or not
        if ln['start'] - .3 <= t <= ln['end'] + .3:
            k = ('lips', ln['no'], round(ln['start'], 3))
            if k not in _KEPT:
                said = [(ln['start'] + a, ln['start'] + b, w) for a, b, w in ln['_said']]
                _KEPT[k] = BS.Lips(said, (ln['_voice'], F.sr, ln['start']) if ln.get('_voice') is not None else None)
            return dict(_KEPT[k].at(t)[0])
    if _his(F):
        return {}
    return song(t)


def looks(t):
    """Where he looks and how: delighted with himself, eyes half shut with pleasure, up at the ceiling, at his blower; never at the women."""
    if LOOK[0] is not None:
        return dict(LOOK[0](t) or {})
    u = t % 9.
    e = dict(look=(0, 0), brow=.9, lids=.86, squint=.35, smile=.9)
    if 2.2 <= u < 3.6:
        e.update(look=(.8, .0), brow=1.1)
    elif 5.4 <= u < 6.8:
        e.update(look=(-.2, -.7), lids=.70)
    if (t % 4.7) > 4.55:
        e['lids'] = 0.
    return e


def _acting(F, t):
    """When he blows: ACTS[0] = dict(blows=[(from, to)]), else every 2.2 seconds."""
    if ACTS[0] is not None:
        return dict(ACTS[0], beats=_beats(F, t))
    return dict(beats=_beats(F, t))


def _beats(F, t):
    g = getattr(F, 'song', None)
    if g is not None:
        return [float(b - g.frm) for b in g.beats if t - 1.2 < b - g.frm <= t]
    return [.708 * i for i in range(max(0, int(t / .708) - 1), int(t / .708) + 1)]


_KEPT = {}


def extra(F, t):
    """[(metres from the lens, draw(img), key)]: him on `hutt platform`, and a chain from his fist to the cuff of everyone in the shot who wears one."""
    st = F.state(t)
    b = next((q for q in F.pieces(st['view']) if q.it['kind'] == 'hutt platform'), None)
    if b is None:
        return []
    z, cx, cy = st['cam']
    lens, _ = F.level(st['view'])
    a = b.it.get('raw', {})
    sx, d = F.seen(st['view'], b.mid[0], b.mid[1])
    d -= .15                                                                # he lies on the front half of it
    X, Y = lens.foot(sx, d, b.z1)
    ppm = lens.ppm(d)
    ex = dict(looks(t), **_mouth(F, t))
    plan = _acting(F, t)
    act = acts(t, plan)
    fist = []

    def sheet(img, X, Y, ppm, box):
        """A sheet over a part of the picture (box: metres round (0, 0), which is X Y in the film's dots)."""
        k = img.size[0] / 1080.
        q = ppm * z * k
        x0, y0 = ((X - cx) * z + 540) * k, ((Y - cy) * z + 960) * k
        l_, r_, lo, hi = max(0, int(x0 + box[0] * q)), min(img.size[0], int(x0 + box[1] * q) + 1), max(0, int(y0 - box[3] * q)), min(img.size[1], int(y0 - box[2] * q) + 1)
        if r_ - l_ < 4 or hi - lo < 4:
            return None, None
        at = ((l_ + r_) / 2 - x0) / q, (y0 - (lo + hi) / 2) / q
        S = FL.Sheet((r_ - l_, hi - lo), at, q, bg=np.asarray(img.crop((l_, lo, r_, hi)).convert('RGB')), ss=2 if k > .9 else 3)
        S.lw = houseline.nib(S.px, S.ss, k)
        S.page = k
        return S, (l_, lo)

    def him(img):
        from PIL import Image
        S, at = sheet(img, X, Y, ppm, (-2.85, 2.75, -.55, 4.2))
        if S is None:
            return
        g = creature(S, 0., 0., 1., t, ex, act, _wag(t, F), plan['beats'])
        img.paste(Image.fromarray(S.done()), at)
        fist[:] = [g['fist']]
    who = [p for p in st['people'] if B.CAST.get(p['who'], {}).get('kit') == 'hutt_gown']
    if not who:
        return [(d, him, 'hutt', round(t, 3), sorted((k, str(v)) for k, v in ex.items()))]
    near, front = max(p['d'] for p in who) + .06, min(p['d'] for p in who) - .06

    def chains(img, over=False):
        """Behind the row, his fist seen from the lens, brought to it; over: each chain's last stretch once more, in front of the woman who wears it (below her chin, on her side of the gap), down to her cuff."""
        import blocks_people as P
        from PIL import Image
        e = fist[0] if fist else np.array([-.06, 1.07])
        A = np.array([X + e[0] * ppm - 540., 960. - (Y - e[1] * ppm)]) / 200.
        row, ends = sorted(who, key=lambda p: p['X']), []
        for p in row:
            G = P.laid(p['who'], p['f'], p['view'])
            w = np.asarray(G['wr' + B.CAST[p['who']]['chained']], float)
            ends.append((np.array([p['X'] + w[0] / p['m'] - 540., 960. - (p['Y'] - w[1] / p['m'])]) / 200., 1. / p['m'] / 200., (960. - p['Y'] + (G['shL'][1] + .02) / p['m']) / 200.))
        q = np.array([A] + [E for E, _, _ in ends])
        S, at = sheet(img, 540., 960., 200., (q[:, 0].min() - .25, q[:, 0].max() + .25, q[:, 1].min() - .45, q[:, 1].max() + .25))
        if S is None:
            return
        bare = S.im.copy()
        xs = [(p['X'] - 540.) / 200. for p in row]
        for i, (E, m, chin) in enumerate(ends):
            only = None
            if over:
                lo = (xs[i - 1] + xs[i]) / 2 if i and xs[i] > A[0] else -9.
                hi = (xs[i] + xs[i + 1]) / 2 if i + 1 < len(xs) and xs[i] < A[0] else 9.
                only = lambda x, y, lo=lo, hi=hi, c=chin: lo < x < hi and y < c          # noqa: E731
            chain(S, A, E, .16 + .05 * (i % 3) + .012 * math.sin(1.7 * t + i), .070 * m, m, only)
        if not over:
            S.shape(S.disc(A, .138 * ppm / 200.), BF_SKIN, .95)             # his fist closed round them, over their ends
        rustic.thing(S, bare, (0., 0.), 0.)
        img.paste(Image.fromarray(S.done()), at)
    return [(d, him, 'hutt', round(t, 3), sorted((k, str(v)) for k, v in ex.items())), (near, chains, 'chains', round(t, 3)),
            (front, lambda img: chains(img, True), 'chains over', round(t, 3))]


if __name__ == '__main__':
    from PIL import Image
    t_ = float(sys.argv[2]) if len(sys.argv) > 2 else .8
    rustic.wear('rough') if hasattr(rustic, 'wear') else None
    S_ = FL.Sheet((1080, 760), (-.25, 1.55), 205., bg=(122, 92, 88), ss=2)
    S_.lw = houseline.nib(S_.px, 2, 1.)
    creature(S_, 0., 0., 1., t_, dict(looks(t_), **song(t_)), acts(t_), None, [.708 * i for i in range(20) if t_ - 1.2 < .708 * i <= t_])
    Image.fromarray(S_.done()).save(sys.argv[1])
