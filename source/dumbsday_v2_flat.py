#!/usr/bin/env python3
"""Dumbsday V2 with the body kit's FLAT people (Sam, 23 Dec; notes/dumbsday-flat-plan.md, group E: the join). Imports dumbsday_v2 and changes nothing in
it: the same script, shots, lengths, cameras, places, sizes, order in depth, moves (story/dumbsday-v2-moves.txt), lips and blinks. Only who draws the people differs.

MAP
  WHO, who_of() ........ which kit person draws each hero (dd_* once their group has landed, the kit's Thor until then); python3 ... who prints it
  face_ex() ............ V2's face for this moment (lips on Sam's takes, feeling, blink) in the traced head's own words
  Place ................ where a person stands in the picture: V2's units (neck at 0, y down) to dots; the crown and the soles are where V2 has them
  _moves(), lips() ..... this look's own acting (story/dumbsday-v2-flat-moves.txt over V2's file); lips from the sounds of the words (blocks_speech)
  melt(), given_way() .. the line-up's hero poses giving way on "terrible"
  posed() .............. V2's joints (arms, stance, lean, glance: the head turns up to HEAD_TURN) as the kit's bones; AT_FACE: a hand that touches the head goes to the flat head's own place
  draw_flat() .......... the kit's person on V2's picture (only the dots they cover change); returns where the hands and joints came out
  hero(), doom() ....... one person at their mark, with what they hold laid over the circle hand (hammer, shield, staff, pistol, rings, lightning, tail)
  blown() .............. the ride's wind: hair, coats, the tail
  coaster_frame() ...... V2's ride with all eleven seated as flat people
  picture(), alone(), main() ... as V2's

    python3 source/dumbsday_v2_flat.py stills OUT_DIR T [T ...]      one picture a time (add --full for full size, with seconds taken)
    python3 source/dumbsday_v2_flat.py sheet OUT.jpg                 one picture a shot
    python3 source/dumbsday_v2_flat.py who                           who is drawn by which kit person
    python3 source/dumbsday_v2_flat.py final OUT.mp4 [--small] ...   as V2's (needs Sam's Y first)
"""
import math
import os
import sys
import time

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import dumbsday_v2 as D             # noqa: E402  the film: read only
import blocks_body as K             # noqa: E402  the kit's bones and people
import blocks_flat as FL            # noqa: E402  the kit's flat drawings
import blocks_face as BF            # noqa: E402
import dumbsday_places as PL        # noqa: E402  the tidied square and funfair (Sam's Y, 23 Dec)
import dumbsday_v2_set as DS        # noqa: E402
import blocks_speech as BS          # noqa: E402  lips that flow with Sam's takes

for _g in 'abcd':                   # the groups' people, each added as it lands
    try:
        __import__(f'blocks_dd_{_g}')
    except ModuleNotFoundError as e:
        if e.name != f'blocks_dd_{_g}':
            raise


def __getattr__(name):              # everything not changed here is V2's own (SHOTS, DUR, soundtrack, overlay ...)
    return getattr(D, name)


NAME = 'dumbsday-v2-flat'
FPS = D.FPS
HEROES = list(D.HEROES_ALL)
STANDIN = 'thor'
WHO = {w: 'dd_' + w for w in HEROES + ['doom']}
SEEN = dict(steve=1221, thor=1229, cyclops=1265, reed=1256, samw=1250, gambit=1263, shangchi=1266, mystique=1281, nightcrawler=1268, yelena=1248, doom=1185)
#                                     how tall V2 draws each, soles to crown, in V2's units (928 to the neck): measured on V2's own drawings
TALK = 1.35                         # the jaw a little wider than the kit's, so that speech reads at phone size
LEAST_OPEN, MOST_SQUINT = .82, .25  # nobody's eyes close to slits (Sam, 19 and 23 Dec: "Rogers's eyes are a bit closed"); blinks are apart from this
SIDE = {'L': 'R', 'R': 'L'}         # V2's L is the left of the picture; the kit's L is the person's own left


def who_of(w):
    k = WHO[w]
    return k if k in K.CAST else STANDIN


# ------------------------------------------------------------------------------------------------ the acting
def _moves():
    """V2's moves file with this look's own blocks laid over it (story/dumbsday-v2-flat-moves.txt: Sam, 23 Dec, "add some acting beats to Thor's section"); V2's file is not touched."""
    A = D._AC
    d = A.load(D.NAME)
    with open(os.path.join(os.path.dirname(HERE), 'story', NAME + '-moves.txt')) as f:
        new = A.parse(f.read())
    for k in ('places', 'body', 'gaits'):
        d[k] = dict(d.get(k, {}), **new.get(k, {}))
    d['shots'].update(new['shots'])
    D._MOVES.update(desc=d, film=A.film_side(D.NAME))


_moves()


def _remember():
    """How far a nod or a slump moves the eyes is measured by drawing V2's old heads, about a minute for each worker of a render: measured once, kept beside the film."""
    import ast
    import json
    A, path = D._AC, os.path.join(HERE, 'data', NAME + '-px.json')
    if os.path.exists(path):
        A._PX_CURVE.update({ast.literal_eval(k): [tuple(q) for q in v] for k, v in json.load(open(path)).items()})
    real = A.px_curve

    def px_curve(*a, **k):
        n = len(A._PX_CURVE)
        r = real(*a, **k)
        if len(A._PX_CURVE) != n:
            tmp = f'{path}.{os.getpid()}'
            old = json.load(open(path)) if os.path.exists(path) else {}
            json.dump(dict(old, **{repr(q): [[float(x), float(y)] for x, y in v] for q, v in A._PX_CURVE.items()}), open(tmp, 'w'))
            os.replace(tmp, path)
        return r
    A.px_curve = px_curve


_remember()

# ------------------------------------------------------------------------------------------------ the face
_LIPS = {}


def lips(who, t):
    """(the lips' values, how much they are talking 0 to 1) for who at t: the sounds of their own words, on Sam's takes."""
    if not _LIPS:
        for ln in D.LINES:
            if ln['who'] in HEROES and D.heard(ln):
                _LIPS.setdefault(ln['who'], []).append(BS.Lips(D.heard(ln), (ln['_voice'], D.SR, ln['start'])))
    for L in _LIPS.get(who, ()):
        if L.span[0] - .4 < t < L.span[1] + .5:
            ex, talk = L.at(t)
            ex['jaw'] = min(1.2, ex['jaw'] * TALK)
            return ex, talk
    return {}, 0.


two = lambda v: v if isinstance(v, (tuple, list)) else (v, v)


def face_ex(sp, look=0., say=None):
    """V2's face values in the traced head's words. look: where the eyes go for a turn of the head (-1 to 1); say: lips() for this moment."""
    ex, talk = say or ({}, 0.)
    ex, still = dict(ex), 1. - talk
    c = float(np.mean(two(sp.get('corners', 0)))) + .35 * abs(float(np.mean(two(sp.get('smirk', 0)))))
    ex['smile'] = float(np.clip(c * (.95 if c > 0 else .6) * (1. - .22 * talk), -.9, 1.3))
    add = {}
    if sp.get('sing_smile') and c > .5:                                  # V2's grin: the teeth show
        add = dict(jaw=.30, wide=.75, lip_up=.35)
    if sp.get('jaw'):
        add['jaw'] = .8 * float(sp['jaw'])
    for k, v in add.items():                                             # the feeling's own mouth gives way to the words and comes back after them, never in one jump
        ex[k] = ex.get(k, 0.) + v * still
    ex['lids'] = float(np.clip(1 - .62 * sp.get('lid4', 0) + .8 * sp.get('wide', 0), LEAST_OPEN, 1.4))
    f = float(np.mean(two(sp.get('frown', 0))))
    ex['frown' if f > 0 else 'worry'] = min(1.1, abs(f) * (8 if f > 0 else 11))
    b = two(sp.get('brow_up', 0))
    if abs(b[0] - b[1]) > .01:
        ex['browR'], ex['browL'] = float(b[0]) * 11, float(b[1]) * 11     # V2's first is the left of the picture
    else:
        ex['brow'] = float(b[0]) * 11
    ex['squint'] = min(MOST_SQUINT, float(sp.get('squint', 0)))
    ex['look'] = (float(np.clip(look + .7 * sp.get('look', 0), -1, 1)), float(np.clip(.55 * sp.get('gaze_dy', 0), -1, 1)))
    if sp.get('blink') and sp['blink'] is not False:
        ex['blink'] = 1. if sp['blink'] is True else float(sp['blink'])
    return {k: v for k, v in ex.items() if k in ('lids', 'look') or v}


# ------------------------------------------------------------------------------------------------ where they stand
_CROWN = {}


def crown(kw):
    """(soles to crown, hips to soles) of a kit person standing, metres."""
    if kw not in _CROWN:
        J = K.joints(kw, K.frame())
        g = min(J['heelL'][1], J['ballL'][1])
        s, F = J['s'], K.face_of(J['s'])
        _CROWN[kw] = (J['A'][1] + (130 - F.y0) * J['u'] - g, J['P'][1] - g)
    return _CROWN[kw]


class Place:
    """X, Yf: the dots of the picture (1080 wide) where the soles stand; s: V2's dots a unit. unit: metres of the kit a V2 unit."""

    def __init__(self, kw, X, Yf, s, who):
        self.kw, self.X, self.Yf, self.s = kw, float(X), float(Yf), float(s)
        self.seen = float(SEEN[who])
        self.unit = crown(kw)[0] / self.seen
        self.ppm = self.s / self.unit

    def dot(self, p):
        return np.array([self.X + p[0] * self.ppm, self.Yf - p[1] * self.ppm])

    def screen(self, x, y):                       # as V2's Placed.screen: units in, dots out
        return self.X + x * self.s, self.Yf + (y - 928.) * self.s


def _turned(v, yaw):
    """A V2 body direction (x across, y down, z to us) as the kit's (y up), the body turned yaw degrees."""
    a = math.radians(yaw)
    x, y, z = v
    return np.array([x * math.cos(a) + z * math.sin(a), -y, -x * math.sin(a) + z * math.cos(a)])


HEAD_TURN = 18.                                    # the most a flat head turns to look at someone (rule 38 allows 25; looked at on five people and Doom, 23 Dec)
SIDE_ON = 55.
TILT = .14                                         # V2 looks a little down on its people: a hand held out to us sits lower
AT_FACE = {'cyclops': {'R': (168., 112.)}}        # two fingers at the visor: beside the eye, head units (out from the middle, up from the neck's pivot)


GUARD = {'shangchi': ((66., -205.), (112., -58.))}  # fists up in the line-up, as V2's picture shows them: elbow and hand from the shoulder (outwards, up; V2's units). Told to
#                                                    the rig as pointing at us, they came out folded behind his own arms


def _bring(G, sd, to):
    """The hand to a place in the picture, the elbow half as far with it. The bones already point as V2's do, so this is a small shift; nothing is solved from two answers, so an
    elbow never snaps from one side to the other (it did: notes/learn/body-kit/ddjumps.py)."""
    A, s, k = G['sh' + sd], G['s'], G['k']
    r = K.hand_r(s) * k * .72

    def held(p, c, lo, hi):                                             # p no nearer to c than lo, no further than hi
        d = p - c
        n = np.linalg.norm(d)
        return c + (d / n if n > 1e-6 else np.array([0., -1.])) * float(np.clip(n, lo, hi))
    E = held(G['el' + sd] + .5 * (to - G['hand' + sd]), A, .35 * s['uarm'] * k, s['uarm'] * k)
    H = held(np.asarray(to, float), E, .40 * s['farm'] * k, s['farm'] * k + r)
    G['el' + sd], G['hand' + sd], G['wr' + sd] = E, H, H - K.unit(H - E) * r


# ---- the line-up's hero poses, and how they give way when Thor says it ("the whole team's poses melting": the beat sheet, shot 9)
MELT = dict(steve=-.35, cyclops=.10, nightcrawler=.30, gambit=.45, yelena=.20, shangchi=.55, samw=.40, mystique=.75, reed=.05)      # seconds after "terrible", each in their own time
MELT_LOW = dict(gambit=.45, nightcrawler=.35, samw=.8)            # how far, where the pose is held by something (the staff, a hand near the ground, the shield)


def melt(who, t):
    if D.act_of(t) != 's10' or who not in MELT:
        return 0.
    a = D.word_at(10, 'terrible') + MELT[who]
    return MELT_LOW.get(who, 1.) * D._AC.ease(float(np.clip((t - a) / .7, 0, 1)))


def given_way(j, j0, w):
    """The action pose j with its arms w of the way to those of j0 (just standing), the back straightening out of its fighting lean and the shoulders dropped. The feet stay planted."""
    j = dict(j)
    for v2 in 'LR':
        for a in ('el', 'wr'):
            j[a + v2] = tuple(np.array(j[a + v2], float) * (1 - w) + (np.array(j0[a + v2], float)) * w)
    d = 22. * w
    for v2 in 'LR':
        for a in ('sh', 'el', 'wr'):
            q = np.array(j[a + v2], float)
            j[a + v2] = (q[0], q[1] + d * (a == 'sh' or 1), q[2])
    j['nod'] = j.get('nod', 0.) + 6. * w
    return j


def at_face(j, v2):
    """How far a hand on its way to the head has come, 0 to 1."""
    return float(np.clip((230. - j['wr' + v2][1]) / 330., 0, 1))


def posed(kw, pl, j, yaw=0., hy=None, ex=None, who=None, seated=False):
    """The kit's drawing G for V2's joints j. The body stays square to us (rule 38): a small turn shows in the arms, the feet and the eyes. Someone turned well away (in the
    background of another's close shot) is the kit's side drawing."""
    a = (yaw + 180) % 360 - 180
    view = 'front' if abs(a) < SIDE_ON else 'back' if abs(a) > 180 - SIDE_ON else 'right' if a > 0 else 'left'
    deg, _ = D.V.drawn_snap(a)
    yaw = 0. if view != 'front' or deg == 0 else a      # V2 draws a small turn front on, the arms with it
    s = K.CAST[kw]
    f = K.frame()
    u, bob = pl.unit, float(j.get('bob', 0.)) + .5 * float(j.get('dip', 0.))
    f['root'] = np.array([0., crown(kw)[1] - bob * u, 0.])
    lean = float(np.clip(j.get('lean', 0.), -12, 36))
    roll = float(np.clip(j.get('head_roll', 0.), -16, 16))
    low_ = float(np.clip((np.mean([j['sh' + q][1] for q in 'LR']) - 60.) / 26., 0, 1)) if not seated else 0.      # shoulders dropped: 0 to 1
    for b, q, z in (('pelvis', .25, .0), ('abdomen', .7, .22), ('chest', 1., .40), ('neck', .8, .55)):            # the whole trunk goes with a tilt of the head, not the head alone
        f['R'][K.B[b]] = K.Rz(-roll * z) @ K.Rx(lean * q)
    f['R'][K.B['head']] = K.Rz(-roll) @ K.Rx(float(np.clip(j.get('nod', 0.) + 5. * low_, -14, 14)))
    f['ex'] = ex or {}
    for v2, sd in SIDE.items():
        sg = K.SG[sd]
        sh, el, wr = (np.array(j[a + v2], float) for a in ('sh', 'el', 'wr'))
        for bone, d in (('uarm', el - sh), ('farm', wr - el)):
            i = K.B[bone + sd]
            f['R'][i] = K.between(f['R'][i] @ np.array([sg, 0., 0.]), _turned(d, yaw)) @ f['R'][i]
        f['shrug'] = dict(f.get('shrug', {}), **{sd: float(np.clip((60. - sh[1]) * u, -.045, .05))})
        J = K.joints(kw, f)
        if seated:
            f['R'][K.B['thigh' + sd]] = K.Rz(sg * 6) @ K.Rx(-84)
            f['R'][K.B['shin' + sd]] = np.eye(3)
            continue
        ft = np.array(j['foot' + v2], float)
        fw = _turned(ft, yaw)
        an = np.array([fw[0] * u, J['s']['ankle'] * J['k'] + max(0., 890. - bob - ft[1]) * u * (1 if bob < 1 else 0), fw[2] * u])
        kp = j.get('knee_pole' + v2)
        K.reach(f, kw, 'leg' + sd, an, pole=None if kp is None else _turned(kp, 0))
        f['R'][K.B['foot' + sd]] = K.Ry(sg * (9 + min(5., bob * .04)))
    if view != 'front':
        f['R'] = np.einsum('ij,njk->nik', K.Ry(FL.VIEWS[view]), f['R'])
    p = dict(view=view, turn=0., pivot=f['root'], head=float(np.clip(.9 * (hy or 0.), -HEAD_TURN, HEAD_TURN)) if view == 'front' and not seated else 0, look=0.)
    G = FL.flat(kw, f, p)
    low = float(np.clip((bob - 30.) / 30., 0, 1)) if view == 'front' and not seated else 0.
    if low:                                        # a low stance has a clear knee: the thigh out to it, the shin nearly straight down to a flat foot
        G['knee'] = .06 - .045 * low
        for sd in 'LR':
            q, an = G['kn' + sd], G['an' + sd]
            w = low * (.75 if bob < 220 else .35)
            q[0] += (an[0] + K.SG[sd] * .045 - q[0]) * w
    for v2, sd in SIDE.items() if view == 'front' else ():      # a hand that is not hanging comes to V2's own place in the picture, whatever the new arm's length
        x, y, z = D.V.leaned(j['wr' + v2], j.get('lean', 0.))
        up = float(np.clip((385. - (j['wr' + v2][1] - j['sh' + v2][1])) / 190., 0, 1)) * (1. - at_face(j, v2) if v2 in AT_FACE.get(who, {}) else 1.)
        if up:
            q = _turned((x, y, z), yaw)
            fa = K.unit(G['wr' + sd] - G['el' + sd]) * K.hand_r(s) * G['k'] * .72
            to = np.array([q[0], 928. - bob + q[1] - TILT * q[2]]) * u + fa
            _bring(G, sd, G['hand' + sd] + (to - G['hand' + sd]) * up)
    up_ = float(np.clip((330. - max(j['wr' + q][1] - j['sh' + q][1] for q in 'LR') + 60.) / 330., 0, 1)) if who in GUARD else 0.   # his guard comes down with his arms
    if who in GUARD and bob > 50 and view == 'front' and up_:
        for sd in 'LR':
            was = G['el' + sd], G['hand' + sd]
            e, h = (G['sh' + sd] + np.array([K.SG[sd] * x, y]) * u for x, y in GUARD[who])
            e, h = was[0] + (e - was[0]) * up_, was[1] + (h - was[1]) * up_
            G['el' + sd], G['hand' + sd], G['wr' + sd] = e, h, h - K.unit(h - e) * K.hand_r(s) * G['k'] * .72
    for v2, (x, y) in (AT_FACE.get(who, {}) if view == 'front' else {}).items():
        w = at_face(j, v2)
        if w:                                      # it travels with the arm's own rise, taking over from V2's place little by little (it snapped: 20.6 s)
            sd, uu = SIDE[v2], G['J']['u']
            sx = K.SG[sd]
            A = FL._on(G, K.COLLAR)[0] + [0, s.get('neck', 84) * uu]
            to = A + np.array([sx * x, y - 0.]) * uu
            _bring(G, sd, G['hand' + sd] + (to - G['hand' + sd]) * w)
    G['sway'] = 0.
    return G


# ------------------------------------------------------------------------------------------------ the drawing
SHEET = [None]                                     # dots drawn for each dot of the picture (None: 3 on a small picture, 2 on a full-size one)


class Quick(FL.Sheet):
    """The kit's page, laying each colour only where there is some (the same picture, about twice as fast on a big one)."""

    def _ink(self, a, x0, y0, col):
        import cv2
        x, y, w, h = cv2.boundingRect(a)
        if not w or not h:
            return
        a = a[y:y + h, x:x + w]
        r = self.im[y0 + y:y0 + y + h, x0 + x:x0 + x + w]
        some = (a > 0) & (a < 255)
        k = a[some][:, None].astype(np.float32) / 255
        r[some] = np.round(r[some] * (1 - k) + np.array(col, np.float32) * k).astype(np.uint8)
        r[a == 255] = np.round(np.array(col, np.float32)).astype(np.uint8)


def draw_flat(img, G, pl, sway=0., inside=None, first=None):
    """The kit's person on V2's picture. Only the dots they cover change. first(S, G): something drawn behind them."""
    import cv2
    SS = D.B.SS
    ss = SHEET[0] or (3 if SS == 1 else 2)
    G['sway'] = sway
    k = pl.ppm * SS
    P = np.array([v for a, v in G.items() if a[:2] in ('sh', 'el', 'wr', 'kn', 'an', 'he', 'ba', 'hi', 'ha') and isinstance(v, np.ndarray) and v.shape == (2,)])
    top = pl.Yf - pl.seen * 1.10 * pl.s
    q = np.stack([pl.X + P[:, 0] * pl.ppm, pl.Yf - P[:, 1] * pl.ppm], 1)
    m = .62 * pl.ppm * .7
    x0, x1 = q[:, 0].min() - m, q[:, 0].max() + m
    y0, y1 = min(top, q[:, 1].min() - .15 * pl.ppm), q[:, 1].max() + .35 * pl.ppm
    pad = 40 * SS                                  # past the picture's edge and trimmed: cut at the edge itself, a pen line ran along it
    x0, y0 = max(-pad, int(x0 * SS)), max(-pad, int(y0 * SS))
    x1, y1 = min(img.size[0] + pad, int(x1 * SS) + 1), min(img.size[1] + pad, int(y1 * SS) + 1)
    bx = (max(0, x0), max(0, y0), min(img.size[0], x1), min(img.size[1], y1))
    if bx[2] - bx[0] < 4 or bx[3] - bx[1] < 4:
        return False
    clear = img.mode == 'RGBA' and img.crop(bx).getchannel('A').getextrema()[0] < 255
    trim = (bx[0] - x0, bx[1] - y0, bx[2] - x0, bx[3] - y0)
    under = np.array(img.crop((x0, y0, x1, y1)))
    w, h = x1 - x0, y1 - y0
    at = ((x0 + w / 2) / SS - pl.X) / pl.ppm, (pl.Yf - (y0 + h / 2) / SS) / pl.ppm

    def run(bg):
        S = Quick((w, h), at, k, bg=(0, 0, 0), ss=ss)
        S.im[:] = bg
        S.lw = max(FL.LINE * FL.PEN * S.px, .8 * ss * SS)
        if first:
            first(S, G)
        FL.person(S, G)
        return S.im
    big = np.repeat(np.repeat(under[..., :3], ss, 0), ss, 1)
    out = run(big)
    if clear:                                      # on a clear page (a person alone): what is drawn is what differs from a colour nobody wears, all but the ink's own so that no edge carries a rim of it
        key = np.zeros_like(big) + np.array(np.array(K.INK) + 2, np.uint8)
        out = run(key)
        hit = (out != key).any(-1)
    else:
        hit = (out != big).any(-1)
    if inside:
        l, r, y = ((inside[0] * SS - x0) * ss, (inside[1] * SS - x0) * ss, (inside[2] * SS - y0) * ss)
        y = max(0, int(y))
        hit[y:, :max(0, int(l))] = False
        hit[y:, max(0, int(r)):] = False
    a = cv2.resize(hit.astype(np.float32), (w, h), interpolation=cv2.INTER_AREA)
    c = cv2.resize(out, (w, h), interpolation=cv2.INTER_AREA)
    if clear:
        lay = Image.fromarray(np.dstack([c, np.round(a * 255).astype(np.uint8)])).crop(trim)
        img.alpha_composite(lay, bx[:2])
        return True
    res = under.copy()
    res[..., :3] = np.where(a[..., None] > 0, c, under[..., :3])
    img.paste(Image.fromarray(res).crop(trim), bx[:2])
    return True


class Pts:
    """Where the drawing's joints came out, for V2's own effects: pts in dots, screen() as it is."""

    def __init__(self, G, pl):
        self.pts = {n + v2: tuple(pl.dot(G[n + sd])) for v2, sd in SIDE.items() for n in ('sh', 'el', 'wr', 'hand')}

    def screen(self, x, y):
        return x, y


class TailPts:
    """The same in V2's units, for the tail."""

    def __init__(self, G, pl):
        inv = lambda p: tuple(((pl.dot(p) - (pl.X, pl.Yf)) / pl.s + (0, 928.)))
        self.pts = {n + v2: inv(G[a + sd]) for v2, sd in SIDE.items() for n, a in (('hip', 'hip'), ('foot', 'an'))}
        self.screen = pl.screen


def _ink_shadow(img, pl, G):
    """The soft flat shadow under planted feet, as V2 lays it (on the mud, before the person)."""
    from PIL import ImageDraw
    SS = D.B.SS
    lay = Image.new('RGBA', img.size, (0, 0, 0, 0))
    g = ImageDraw.Draw(lay)
    xs = [pl.dot(G[a + sd]) for a in ('heel', 'ball') for sd in 'LR']
    x0, x1 = min(q[0] for q in xs), max(q[0] for q in xs)
    y = max(q[1] for q in xs) - .01 * pl.ppm
    r = .10 * pl.ppm
    for grow, a in ((1.0, 34), (.72, 44)):
        c, w = (x0 + x1) / 2, (x1 - x0) / 2 + r
        g.ellipse([(c - w * grow) * SS, (y - .055 * pl.ppm * grow) * SS, (c + w * grow) * SS, (y + .055 * pl.ppm * grow) * SS], fill=(40, 34, 28, a))
    img.alpha_composite(lay)


# ------------------------------------------------------------------------------------------------ what they hold
def _prop(img, c, G, pl, who, j, aim, t, depth):
    """V2's own props at V2's own angles, at the flat hand."""
    import dumbsday_v2_props as DP
    side = 'L' if who == 'samw' else 'R'
    hx, hy = pl.dot(G['hand' + SIDE[side]])
    k = c.focal / depth
    g = np.asarray(c.pos) + np.asarray(c.f) * depth + np.asarray(c.r) * ((hx - 540) / k) - np.asarray(c.u) * ((hy - 960) / k)
    _, ppm = c.project(tuple(g))
    real = D.V.M_PER_UNIT * D.CAST[who].get('height', 1.75) / 1.75
    cc = DP.Cutout(c, g, (pl.s / real) / float(np.mean(ppm)))
    fx, fz = aim[0] / math.hypot(*aim), aim[1] / math.hypot(*aim)
    if who == 'yelena':
        fw = np.array((fz, 0.0, -fx)) * 0.55 + np.array((0.0, -0.8, 0.0)) + np.array((fx, 0.0, fz)) * 0.2
        DP.pistol(img, cc, tuple(g), tuple(fw), lw=.8)
    elif who == 'steve':
        fa = np.subtract(j['wrR'], j['elR'])
        sh = (fa[0] * fz + fa[2] * fx, -fa[1], -fa[0] * fx + fa[2] * fz)
        DP.mjolnir(img, cc, tuple(g), shaft=sh, face=(fz, 0.0, -fx))
    elif D.shot_of(t) in ('L', 'samw'):
        to = np.subtract(c.pos, g)
        to[1] *= 0.3
        n = np.array(D._aim_world(np.array(DP._unit(to)), D.ACTION['samw'][0] * 0.4))
        DP.shield(img, cc, tuple(np.asarray(g) + n * 0.09), normal=tuple(n))
    else:
        DP.shield(img, cc, (g[0] - 0.12, g[1] + 0.12, g[2] + 0.05), normal=(-1.0, 0.0, 0.35))


def holding(G, who, shot):
    """Tells the group's own flat prop which hand it is in: V2's (the hammer on the right of the picture, the shield on the left). Returns what their drawing carries itself."""
    s, F = G['s'], G['J']['F']
    ride = shot == 'coaster'                                           # V2: nothing in anyone's hands on the ride
    if who == 'gambit' and FL.KIT.get(s.get('kit'), {}).get('held'):
        F['staff'] = 'across' if shot == 'L' else 'none'               # as V2: only the line-up shows it
        return ('staff',)
    if who == 'steve' and s.get('held'):
        F['held'] = {} if ride else dict(L=dict(kind='hammer'))
        return ('hammer',)
    if who == 'samw' and s.get('held'):
        F['held'] = {} if ride else dict(R=dict(kind='shield', sq=1., along=1.) if shot in ('L', 'samw') else dict(kind='shield'))
        return ('shield',)
    if who == 'nightcrawler' and FL.KIT.get(s.get('kit'), {}).get('behind'):
        return ('tail',)
    if who == 'yelena' and (s.get('held') or FL.KIT.get(s.get('kit'), {}).get('held')):
        if s.get('held'):
            F['held'] = {} if ride else dict(L=list(s['held'].values())[0])
        return ('pistol',)
    if who == 'shangchi' and FL.KIT.get(s.get('kit'), {}).get('arm'):
        return ('rings',)
    return ()


def _rings(img, P, s, t, own):
    """V2's light round Shang-Chi's rings; its bands too, unless they are drawn on him."""
    if not own:
        return D.ring_glow(img, P, s, t)
    import kit
    SS = D.B.SS
    seg = []
    for q in 'LR':
        w, e = np.array(P.pts['wr' + q]) * SS, np.array(P.pts['el' + q]) * SS
        seg.append((tuple(w), tuple(w + (e - w) * .42)))
    kit.glow(img, seg, 230 * s * SS, (255, 150, 40), D.ring_level(t))


def _glow_staff(img, P, pl):
    """V2's light along Gambit's charged staff."""
    import dumbsday_v2_props as DP
    import kit
    SS = D.B.SS
    a, b = np.array(P.pts['handL']), np.array(P.pts['handR'])
    u, c = K.unit(b - a), (a + b) / 2
    h = .62 * pl.ppm * K.CAST[pl.kw]['size']                          # (the light fades past the rod's end)
    kit.glow(img, [(tuple((c - u * h) * SS), tuple((c + u * h) * SS))], .24 * pl.ppm * SS, DP.STAFF_GLOW, .85)


def breeze(who, t):
    """A cape or coat's hem in the battlefield's slow air, metres."""
    return .016 * math.sin(2 * math.pi * t / 3.4 + (hash_(who) % 7))


hash_ = lambda s: sum(ord(c) * (i + 1) for i, c in enumerate(s))


# ------------------------------------------------------------------------------------------------ one person at their mark
def hero(who, t, cam):
    """V2's _hero_item, its placing and its pose line for line, the kit's flat person drawn in it."""
    import cover
    x, z = D._at(who)
    sp = D.state(who, t)
    neck = 928 * D.V.M_PER_UNIT * sp.get('height', 1.75) / 1.75

    def draw(img, c):
        d = c.depth((x, neck, z))
        if d < 0.3:
            return
        (Xf, Yf), _ = c.project((x, 0.0, z))
        (Xn, Yn), _ = c.project((x, neck, z))
        s = max(1e-3, (Yf - Yn) / 928.0)
        aim = (D.DOOM_AT[0] - x, D.DOOM_AT[1] - z)
        yaw = c.yaw_of((x, 0, z), aim)
        first = D.cam_for(next(a for _, a, b in D.SHOTS if a <= t < b)).yaw_of((x, 0, z), aim)      # which drawing: settled where the shot starts, so nothing jumps as the camera creeps in
        j, hy = D.pose_of(who, t, sp)
        lens = c.yaw_of((x, 0, z), (c.pos[0] - x, c.pos[2] - z))
        shot = D.shot_of(t)
        if shot == 'L' or (who == 'samw' and shot == 'samw'):
            j, hy = D.action_pose(who, j, hy, any(ln['who'] == who and ln['start'] <= t <= ln['end'] for ln in D.LINES), lens=lens, body=yaw)
            yaw += D.ACTION[who][0]
            first += D.ACTION[who][0]
        w = melt(who, t)
        if w and shot == 'L':
            j = given_way(j, D.pose_of(who, t, sp)[0], w)
        if who == 'samw' and shot == 'samw':                          # the shield sinks as his confidence does (the beat sheet: "shield lowers a little"): it did not move at all
            j2, j3 = D._shield_up(j), dict(j)
            D.V.arm_to(j3, 'L', (-40., 330., 130.), 'down', 'fist')
            w = D._AC.ease(float(np.clip((t - D.word_at(8, 'why') - .1) / 1.1, 0, 1)))
            j = dict(j2, **{a + 'L': tuple(np.array(j2[a + 'L'], float) * (1 - w) + np.array(j3[a + 'L'], float) * w) for a in ('el', 'wr')})
        kw = who_of(who)
        pl = Place(kw, Xf, Yf, s, who)
        if Xf + 500 * s < 0 or Xf - 500 * s > 1080 or Yf - 1300 * s > 1920 or Yf + 60 * s < 0:
            return
        look = float(np.clip(((yaw if hy is None else hy) + 180) % 360 - 180, -60, 60)) / 34.
        G = posed(kw, pl, j, first, hy, face_ex(sp, look, lips(who, t)), who)
        G['J']['F']['t'] = t
        if K.CAST[kw].get('cloth'):                                    # a tail, a skirt: alive by the film's own clock
            K.CAST[kw]['cloth']([G])
        own = holding(G, who, shot)
        _ink_shadow(img, pl, G)
        before = img.copy() if who == 'nightcrawler' and not own else None
        with cover.person(img, who, c.depth((x, 1.0, z))):
            draw_flat(img, G, pl, breeze(who, t))
        P = Pts(G, pl)
        if who == 'thor':
            D.lightning(img, P.pts['handL'], s, t)
        elif who == 'shangchi':
            _rings(img, P, s, t, own)
        elif who == 'nightcrawler' and not own:
            D.nc_tail(img, before, TailPts(G, pl), s, t)
        elif who == 'gambit' and shot == 'L' and own:
            _glow_staff(img, P, pl)
        elif who == 'gambit' and shot == 'L':
            import dumbsday_v2_props as DP
            hl, hr = np.array(P.pts['handL']), np.array(P.pts['handR'])
            true = np.linalg.norm(np.subtract(j['wrR'], j['wrL'])) * D.V.M_PER_UNIT * sp.get('height', 1.75) / 1.75
            DP.staff(img, hl, hr, np.linalg.norm(hr - hl) / max(true, 1e-3))
        elif who in ('steve', 'samw', 'yelena') and not own:
            _prop(img, c, G, pl, who, j, aim, t, d)
    return ((x, 1.0, z), draw)


def doom(t):
    """V2's Doom (dumbsday_v2_doom.put): floating, his shadow on the mud below him, the kit's flat Doom in his place."""
    import cover
    import dumbsday_v2_doom as DD
    x, z = D.DOOM_AT

    def draw(img, c):
        if c.depth((x, 2.0, z)) < 0.3:
            return
        cover.at('doom', c.depth((x, 2.0, z)))
        lift = D.PLAN['PEOPLE']['doom']['y'] + DD.bob(t)
        neck = 928 * D.V.M_PER_UNIT * DD.DOOM['height'] / 1.75 + lift
        (Xn, Yn), _ = c.project((x, neck, z))
        (Xf, Yf), _ = c.project((x, lift, z))
        s = max(1e-3, (Yf - Yn) / 928.0)
        DD.shadow(img, c, x, z, lift)
        j, hy = D.pose_of('doom', t)
        kw = who_of('doom')
        pl = Place(kw, Xf, Yf, s, 'doom')
        yaw = (c.yaw_of((x, 0, z), (0., -1.)) + 180) % 360 - 180
        look = float(np.clip(yaw if hy is None else (hy + 180) % 360 - 180, -60, 60)) / 34.
        make = lambda jj, tt: posed(kw, pl, jj, yaw, hy, face_ex({}, look), 'doom')
        G = make(j, t)
        G['J']['F']['t'] = t
        cloth = K.CAST[kw].get('cloth')
        if cloth:                                                       # his cloak follows his arms late: the pictures just before this one, in this shot
            t0 = max(next(a for _, a, b in D.SHOTS if a <= t < b), t - 1.75)
            run = []
            for i in range(int(math.ceil(t0 * FPS - 1e-6)), int(round(t * FPS))):
                q = make(D.pose_of('doom', i / FPS)[0], i / FPS)
                q['J']['F']['t'] = i / FPS
                run.append(q)
            cloth(run + [G], fps=float(FPS))
        with cover.person(img, 'doom', c.depth((x, 2.0, z))):
            draw_flat(img, G, pl, breeze('doom', t) * 1.6)
    return ((x, 1.5, z), draw)


def people_at(t):
    cam = D.cam_for(t)
    if D.shot_of(t) == 'coaster':
        return []
    return [doom(t) if w == 'doom' else hero(w, t, cam) for w in HEROES + ['doom'] if w not in D.STEPS_OUT.get(D.shot_of(t), ())]


# ------------------------------------------------------------------------------------------------ the ride
def _tub(who):
    """(left, right, top) of the car's inside at this rider's seat, in dots: below its rim nothing of them comes out through its sides (Sam, 19 Dec: "Doom's cloak is clipping through the sides")."""
    import dumbsday_v2_coaster as DC
    k = [q[0] for q in DC.CP.SEATS].index(who)
    cs = DC.car_at(DC.CAR_OF[k], DC._NOW[0])
    cam = DC.CO.camera(DC.CO.car(DC._NOW[0]), DC.CP._RUN['secs'])
    a, b = (cam.P(tuple(DC.CO.car_point(cs, x, DC.CP.TOP, DC.CP.SEATS[k][2]))) for x in (-.78, .78))
    return min(a[0], b[0]), max(a[0], b[0]), (a[1] + b[1]) / 2


# hair, coats and the tail in the ride's wind (the beat sheet: "hair and capes blown back")
WINGS = ('steve', 'yelena')                                       # long hair: one soft wing of it streaming off each side of the head
FLAPS = dict(gambit=(.30, .30), nightcrawler=(.17, .16), reed=(.13, .13))      # an open coat's fronts and collar: out past the shoulder, up


def blown(S, G, who, t):
    """What the wind has hold of, flat, drawn behind them: long hair streaming off the head, a coat's fronts flying, Nightcrawler's tail up over the seat. Each flutters in its own time."""
    k, F, u, s = G['k'], G['J']['F'], G['J']['u'], G['s']
    face, a = K.face_of(s), FL._on(G, K.COLLAR)[0]
    ph = (hash_(who) % 17) * .7
    if who in FLAPS:
        out, up = FLAPS[who]
        col = K.dk(s.get('sleeve', s['top']), .82)
        for sg in (-1, 1):
            q = G['sh' + ('L' if sg > 0 else 'R')]
            w = [math.sin(t * 15 + ph + sg * 1.3 + i * 1.1) for i in range(4)]
            P = [(-.09, -.16), (-.09, .05), (.03, .09 + .01 * w[0]), (out * .55, up * .55 + .02 * w[1]), (out + .015 * w[2], up * .80 + .035 * w[3]), (out * .92, up * .45 + .03 * w[2]), (out * .55, .0 + .02 * w[1]), (.05, -.16)]
            S.shape(S.poly(FL._curve(np.array([q + np.array([sg * x, y]) * k for x, y in P]))), col, .9)
    if who == 'nightcrawler':
        skin, hip = face.P['col']['skin'], a - [0, .30 * k]
        w = [math.sin(t * 11 - i * .8 + ph) for i in range(6)]
        c = FL._curve(np.array([hip + np.array([.10 * i + .02 * w[i] * i / 5, [0, .12, .30, .46, .60, .66][i] + .03 * w[i] * i / 5]) * [k * (.95 if i < 4 else .80), k] for i in range(6)]), False)
        d = K.unit(c[-1] - c[-6])
        n = np.array([-d[1], d[0]])
        m = S.tube(c, np.interp(np.linspace(0, 1, len(c)), [0, 1], [.026, .012]) * k, end=True)
        S.poly(np.array([c[-1] + (d * x + n * y) * k for x, y in ((0, .012), (-.03, .058), (.112, 0), (-.03, -.058), (0, -.012))]), m)
        S.shape(m, skin)
    if who in WINGS:                               # only the ends lift, out and up (locks all round stood out like thorns; long ones off the top like antlers)
        ry = (130 - face.y0) * u / 2
        c, rx, m = a + [0, s.get('neck', 84) * u + ry], 118 * u, None      # the head's middle; a little inside its sides
        for sg in (-1, 1):
            w = [math.sin(t * 13 - i * .9 + ph + sg) for i in range(4)]
            P = [(.60, .55), (1.05, .42), (1.40, .16 + .03 * w[0]), (1.78 + .04 * w[1], .10 + .07 * w[1]), (2.02 + .05 * w[1], .24 + .12 * w[1]), (1.90 + .04 * w[1], -.12 + .09 * w[1]), (1.66, -.34 + .05 * w[2]),
                 (1.84 + .05 * w[2], -.40 + .10 * w[2]), (1.62 + .04 * w[2], -.66 + .08 * w[2]), (1.25, -.92 + .03 * w[2]), (.80, -1.02), (.50, -.80)]
            v = S.poly(FL._curve(np.array([c + [sg * x * rx, y * ry] for x, y in P])))
            m = v if m is None else m | v
        S.shape(m, face.P['col'].get('hair', (60, 44, 36)), .9)


def _rider(lay, cam1, X, Y, s, sp, t, yaw, j, cloths, **kw_):
    """Stands in for cloth.person inside V2's own coaster drawing: the same seat, size, springs and wind, the flat person sat in it."""
    import cloth as CL
    who = sp['name']
    kw = who_of(who)
    s = float(np.mean(s))
    pl = Place(kw, X, Y + 928 * s, s, who)
    ex = face_ex(sp)
    if who != 'doom':
        ex.update(smile=.9, jaw=.85 + .6 * ex.get('jaw', 0), wide=.7, pucker=.5 * ex.get('pucker', 0))     # screaming with joy, wider as the take is
        ex.pop('close', None)
    ex.update(brow=1.6, lids=1.35, frown=0, worry=0, grin=1. if sp.get('mask_smile') else 0.)      # Doom's mask grins on the ride
    import dumbsday_v2_coaster as DC
    G = posed(kw, pl, j, 0., None, ex, who, seated=True)
    G['J']['F'].update(wind=.30, t=DC._NOW[0])
    if K.CAST[kw].get('cloth'):
        K.CAST[kw]['cloth']([G])
        for q in 'LR' if 'cloth' in G else ():                          # sat in the car it hangs down inside the sides, whatever his arms do
            G['cloth'][q] = [0. * v for v in G['cloth'][q]]
    own = holding(G, who, 'coaster')
    if cloths:                                                          # the blown cape or cloak: V2's own cloth, behind him
        L = D.B.Local(D.SFLAT, X, Y + float(j.get('bob', 0.)) * s, s, 1) if hasattr(D.B, 'Local') else None
        if L is not None:
            red = [(c, U) for c, U in cloths if getattr(c, 'name', '') in ('cape', 'cloak', 'thor cape')]
            if red:
                lay.alpha_composite(CL.layer(red, L, 0, lay.size, 'behind', pw=max(1., 4 * s)))
    draw_flat(lay, G, pl, 0., inside=_tub(who), first=lambda S, G: blown(S, G, who, DC._NOW[0]))
    if who == 'shangchi':
        _rings(lay, Pts(G, pl), s, t, own)
    return None


def coaster_frame(tc):
    import dumbsday_v2_coaster as DC
    CL = DC.CP.CL
    DC._ready()
    was, CL.person = (CL.person, DC.CP.background), _rider
    DC.CP.background = PL.park
    try:
        return DC.frame(tc)
    finally:
        CL.person, DC.CP.background = was


# ------------------------------------------------------------------------------------------------ the film
def picture(t):
    if t >= D.BLACK_AT or D.shot_of(t) != 'coaster':
        was = D.people_at, DS.render                                    # V2's own picture (cameras, order, the robots sagging), these people and the tidied square in it
        D.people_at = people_at
        DS.render = lambda img, c, t, sag=0., people=None: PL.render(img, c, t, people, extra=DS.sentinels(t, sag))
        try:
            return D.picture(t)
        finally:
            D.people_at, DS.render = was
    import burnham
    burnham.SS = D.B.SS
    return coaster_frame(t - D.SHOTS[-1][1])


def alone(who, t):
    lay = Image.new('RGBA', (1080 * D.B.SS, 1920 * D.B.SS), (0, 0, 0, 0))
    if D.shot_of(t) == 'coaster' or t >= D.BLACK_AT:
        return lay
    import burnham
    burnham.SS = D.B.SS
    c = D.cam_for(t)
    (doom(t) if who == 'doom' else hero(who, t, c))[1](lay, c)
    return lay


def frame_image(t):
    return D.overlay(picture(t), t)


SHEET_AT = (1.5, 7.5, 15.0, 22.5, 27.0, 40.0, 50.0, 55.0, 60.5, 65.0, 71.0, 75.0)   # one picture a shot


def _still(a):
    t, full = a
    D.B.SS = 2 if full else 1
    t0 = time.time()
    im = frame_image(t).convert('RGB')
    return np.array(im), time.time() - t0


def _many(ts, full=False, n=4):
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(min(n, len(ts))) as ex:
        yield from zip(ts, ex.map(_still, [(t, full) for t in ts]))


def main():
    a = sys.argv[1:]
    if not a or a[0] not in ('stills', 'sheet', 'who', 'final'):
        print(__doc__)
    elif a[0] == 'who':
        for w in HEROES + ['doom']:
            print(f'{w:13s} {who_of(w)}' + ('' if who_of(w) != STANDIN else '   (stand-in: the group has not landed)'))
    elif a[0] == 'stills':
        os.makedirs(a[1], exist_ok=True)
        full = '--full' in a
        for t, (im, sec) in _many([float(x) for x in a[2:] if not x.startswith('--')], full, 1 if full else 4):
            Image.fromarray(im).save(os.path.join(a[1], f't{t:.2f}.jpg'), quality=90)
            print(f'{t:.2f} {D.shot_of(t)} {sec:.1f} s', flush=True)
    elif a[0] == 'sheet':
        r = [im for _, (im, _) in _many(SHEET_AT, n=3)]
        w, h = 432, 768
        o = Image.new('RGB', (6 * w, 2 * h))
        for i, im in enumerate(r):
            o.paste(Image.fromarray(im).resize((w, h), Image.LANCZOS), (i % 6 * w, i // 6 * h))
        o.save(a[1], quality=92)
    else:
        import film_engine as E
        small = '--small' in a
        SHEET[0] = 2 if small else None
        D.SUBS_IN_PICTURE = '--span' in a and '--nosubs' not in a
        E.render(NAME, a[1], size=(540, 960) if small else (1080, 1920), ss=1 if small else 2, fps=FPS, dur=D.DUR, picture=picture, overlay=D.overlay,
                 shot_of=D.shot_of, sound=D.soundtrack, write_wav=D.MA.write_wav, set_ss=lambda v: setattr(D.B, 'SS', v), crf=26 if small else 20,
                 reuse='--reuse' in a, redo=tuple(a[a.index('--redo') + 1].split(',')) if '--redo' in a else (),
                 span=(float(a[a.index('--span') + 1]), float(a[a.index('--span') + 2])) if '--span' in a else None, stamp=False if '--nostamp' in a else None)


if __name__ == '__main__':
    main()
