#!/usr/bin/env python3
"""MAP  blocks_body: one body for anyone (building-blocks trial, job C, Dec 2026). A trial: no film uses it.

A solid body drawn flat, like the Birthday dancer it grew from (branch claude/birthday2-chat1, commit 1ae1f6d2b: the
one depth picture, one ink line, hands and planted feet are its ideas), but for any build, any clothes, any turn, and
moved by whole-bone turns, so a recorded real movement and a posed one are the same kind of thing.

  BONES / frame ... a FRAME is where the hips are and how each bone is turned: {root (3), R (17,3,3), grip, face}
                    at rest: standing, arms straight out, facing +z, own LEFT hand at +x, palms down. Metres, y up.
  CAST ............ the invented people: build, clothes, hair
  joints .......... every joint of a person in a frame (bones never stretch; the spine is one smooth bend)
  shapes .......... the solid pieces: body, limbs, hands with fingers, shoes, clothes, head with a face
  Loose ........... skirts, coat tails, ponytails: real little cloth, late and heavy, kept off the body
  Cam / draw ...... any camera; everyone (and any props) in one picture with one ink line; paper() lays the house look

    python3 source/blocks_body.py turn OUT.jpg [WHO ...]     each person from eight sides
"""
import ctypes
import hashlib
import math
import os
import subprocess
import sys
import tempfile

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
INK = (24, 20, 22)
rad = math.radians


def _lib():
    src = os.path.join(HERE, 'blocks_engine.c')
    so = os.path.join(tempfile.gettempdir(), f"blocks_engine_{hashlib.md5(open(src, 'rb').read()).hexdigest()[:10]}.so")
    if not os.path.exists(so):
        tmp = so + f'.{os.getpid()}'
        subprocess.run(['gcc', '-O3', '-march=native', '-ffast-math', '-shared', '-fPIC', '-o', tmp, src, '-lm'], check=True)
        os.replace(tmp, so)
    return ctypes.CDLL(so)


_L = _lib()
_c = lambda a: a.ctypes.data_as(ctypes.c_void_p)
_f, _d = ctypes.c_float, ctypes.c_double


# ------------------------------------------------------------------------------------------------ small sums
def unit(v):
    v = np.asarray(v, float)
    return v / (np.linalg.norm(v) or 1e-9)


def Rx(a):
    c, s = math.cos(rad(a)), math.sin(rad(a))
    return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])


def Ry(a):
    c, s = math.cos(rad(a)), math.sin(rad(a))
    return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])


def Rz(a):
    c, s = math.cos(rad(a)), math.sin(rad(a))
    return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])


def ortho(M):
    u, _, v = np.linalg.svd(M)
    return u @ v


def between(a, b):
    """The smallest turn that takes direction a to direction b."""
    a, b = unit(a), unit(b)
    v, c = np.cross(a, b), float(a @ b)
    if c < -.9999:
        p = unit(np.cross(a, (1, 0, 0)) if abs(a[0]) < .9 else np.cross(a, (0, 1, 0)))
        return 2 * np.outer(p, p) - np.eye(3)
    K = np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]])
    return np.eye(3) + K + K @ K / (1 + c)


def dk(c, k):
    return tuple(int(max(0, min(255, v * k))) for v in c[:3])


# ------------------------------------------------------------------------------------------------ bones and people
BONES = ['pelvis', 'abdomen', 'chest', 'neck', 'head'] + [b + s for s in 'LR' for b in ('clav', 'uarm', 'farm', 'hand', 'thigh', 'shin', 'foot')]
B = {n: i for i, n in enumerate(BONES)}
PARENT = {'pelvis': None, 'abdomen': 'pelvis', 'chest': 'abdomen', 'neck': 'chest', 'head': 'neck'}
for _s in 'LR':
    PARENT.update({'clav' + _s: 'chest', 'uarm' + _s: 'clav' + _s, 'farm' + _s: 'uarm' + _s, 'hand' + _s: 'farm' + _s, 'thigh' + _s: 'pelvis',
                   'shin' + _s: 'thigh' + _s, 'foot' + _s: 'shin' + _s})
SG = {'L': 1.0, 'R': -1.0}
GRIP = {'loose': (.32, .42, .15, .35), 'flat': (0., .02, .1, .2), 'fist': (1., 1., 0., 0.), 'point': (0., 1., 0., .15), 'spread': (.05, .08, 1., 1.),
        'soft': (.18, .32, .3, .5), 'grab': (.55, .6, .35, .7), 'hold': (.75, .8, .1, .5)}

# height up the straight body from the hip joints: half width, front, back (m)
TORSO = {
    'm': [(-.095, .055, .045, .06), (-.075, .115, .085, .10), (-.03, .158, .105, .122), (.02, .166, .108, .124), (.08, .158, .106, .108), (.14, .148, .104, .096),
          (.20, .146, .104, .094), (.27, .158, .110, .100), (.34, .172, .116, .108), (.40, .178, .110, .110), (.435, .172, .096, .104), (.465, .140, .080, .092),
          (.49, .108, .068, .080), (.515, .078, .058, .066), (.56, .056, .054, .056)],
    'f': [(-.095, .055, .045, .06), (-.075, .120, .085, .105), (-.03, .168, .100, .130), (.02, .172, .100, .130), (.08, .150, .096, .105), (.14, .122, .088, .084),
          (.20, .118, .088, .080), (.27, .132, .112, .086), (.33, .142, .134, .092), (.38, .146, .118, .094), (.425, .140, .088, .090), (.455, .114, .070, .080),
          (.485, .082, .056, .066), (.512, .058, .046, .054), (.555, .043, .042, .046)]}
TORSO['m2'] = [(-.095, .055, .045, .06), (-.075, .115, .085, .10), (-.03, .156, .103, .120), (.02, .162, .106, .120), (.08, .156, .106, .106), (.14, .150, .105, .097), (.20, .153, .107, .096), (.27, .165, .112, .102),
               (.34, .176, .114, .108), (.395, .183, .106, .110), (.425, .176, .094, .104), (.450, .156, .081, .096), (.470, .126, .070, .086), (.487, .092, .062, .076), (.505, .068, .056, .066), (.56, .056, .054, .056)]
TORSO['f2'] = [(-.095, .055, .045, .06), (-.075, .118, .085, .105), (-.03, .164, .098, .128), (.02, .166, .098, .126), (.08, .146, .095, .104), (.14, .124, .090, .086), (.20, .124, .092, .082), (.27, .140, .114, .088),
               (.33, .152, .128, .094), (.385, .158, .110, .096), (.425, .152, .088, .092), (.450, .132, .074, .084), (.470, .100, .062, .074), (.488, .070, .052, .064), (.505, .054, .046, .056), (.555, .043, .042, .046)]
MAN = dict(sex='m', size=1.0, thigh=.405, shin=.405, uarm=.285, farm=.25, shx=.168, hipx=.088, ankle=.085, wide=1., waist=1., hips=1., belly=0., limb=1., head=1.13, hand=1.05)
WOMAN = dict(MAN, sex='f', size=.94, shx=.138, hipx=.092, limb=.82, head=1.12, hand=.94)
SK = (240, 196, 164)
CAST = {
    'tom': dict(MAN, wear='tee', skin=SK, hair=(92, 62, 40), style='quiff', top=(196, 58, 48), legs=(66, 92, 140), shoe=(238, 236, 230), brow=(66, 44, 30)),
    'nell': dict(WOMAN, wear='tee', skin=(238, 188, 154), hair=(150, 74, 38), style='pony', top=(240, 196, 72), legs=(58, 76, 118), shoe=(222, 92, 84), brow=(110, 54, 30), lips=(190, 84, 80)),
    'grey': dict(MAN, wear='suit', skin=(228, 178, 144), hair=(58, 50, 48), style='side', top=(64, 74, 100), legs=(56, 65, 90), shirt=(244, 244, 242), tie=(176, 44, 52), shoe=(38, 28, 26), brow=(48, 40, 38)),
    'rose': dict(WOMAN, wear='dress', skin=(150, 98, 70), hair=(38, 28, 28), style='bob', top=(42, 128, 120), legs=(150, 98, 70), shoe=(48, 38, 44), brow=(30, 22, 22), lips=(150, 60, 62), heel=.03),
    'big': dict(MAN, wear='tee', size=1.0, wide=1.14, waist=1.42, hips=1.22, belly=.10, limb=1.2, shx=.182, hipx=.105, skin=(236, 184, 156), hair=(60, 46, 40), style='bald', top=(88, 128, 92),
                legs=(120, 104, 84), shoe=(70, 52, 40), brow=(56, 42, 36), beard=(84, 62, 48)),
    'slim': dict(WOMAN, wear='coat', size=.97, wide=.94, waist=.92, hips=.90, limb=.74, skin=(244, 206, 180), hair=(224, 188, 118), style='pony', top=(176, 62, 66), legs=(48, 46, 58), shoe=(48, 34, 32),
                 brow=(170, 132, 80), lips=(196, 88, 88)),
    'tall': dict(MAN, wear='coat', size=1.10, thigh=.42, shin=.425, wide=.95, limb=.92, head=1.05, skin=(112, 74, 54), hair=(28, 24, 26), style='crop', top=(112, 92, 72), legs=(52, 54, 62), shirt=(236, 232, 222),
                 shoe=(44, 34, 30), brow=(24, 20, 20)),
    'elder': dict(MAN, wear='cardigan', size=.93, wide=.93, waist=1.12, belly=.03, limb=.86, skin=(238, 196, 172), hair=(226, 226, 224), style='wisps', top=(96, 118, 92), legs=(134, 122, 104), shirt=(232, 228, 214),
                  shoe=(82, 62, 48), brow=(210, 210, 208), old=1., glasses=(60, 50, 46)),
    'gran': dict(WOMAN, wear='dress', size=.88, waist=1.22, hips=1.12, belly=.02, limb=.88, skin=(242, 204, 182), hair=(214, 212, 216), style='bun', top=(126, 100, 158), legs=(214, 176, 152), shoe=(92, 72, 66),
                 brow=(190, 188, 190), old=1., glasses=(96, 60, 60), lips=(188, 110, 106)),
}
CAST['len'] = dict(MAN, wear='jumper', size=.985, waist=1.08, belly=.015, skin=(234, 190, 166), hair=(150, 146, 142), style='beanie', hat=(176, 40, 44), top=(232, 222, 200), legs=(62, 66, 84), shoe=(60, 42, 32),
                   brow=(130, 126, 122), beard=(158, 154, 150), glasses=(40, 36, 34), old=1., iris=(88, 108, 126))       # the test scene's two (blocks_scene)
CAST['dot'] = dict(WOMAN, wear='jumper', size=.92, skin=(176, 120, 86), hair=(40, 28, 26), style='bob', top=(46, 118, 98), legs=(48, 46, 62), shoe=(34, 30, 34), brow=(36, 26, 24), lips=(166, 76, 74), iris=(62, 42, 30))
CAST['_rec'] = dict(CAST['tom'], thigh=.43, shin=.43, uarm=.295, farm=.247)    # the build key poses are set in (a recorded person's)
SEVEN = {                                                  # Sam's practice people (23 Dec): traced heads on this body, dressed by blocks_wear
    'burnham': dict(MAN, torso='m2', face='burnham', unit=.00089, size=.995, long=1.26, wide=1.20, waist=1.15, hips=1.08, limb=1.06, deep=1.12, thigh=.372, shin=.372, uarm=.315, farm=.276, neck=72, wear='two_piece', top=(28, 32, 52), legs=(28, 32, 52), shirt=(240, 241, 244), tie=(110, 36, 54), shoe=(34, 26, 26)),
    'badenoch': dict(WOMAN, torso='f2', face='badenoch', unit=.00090, size=.935, long=1.23, wide=1.15, waist=1.05, hips=1.06, limb=.88, deep=1.08, thigh=.374, shin=.374, uarm=.306, farm=.268, neck=74, wear='two_piece', top=(36, 42, 74), legs=(36, 42, 74), shirt=(242, 242, 244), shoe=(26, 24, 30), heel=.02),
    'farage': dict(MAN, torso='m2', face='farage', unit=.00089, size=.985, long=1.26, wide=1.18, waist=1.24, hips=1.12, belly=.014, limb=1.06, deep=1.12, thigh=.372, shin=.372, uarm=.315, farm=.276, neck=74, wear='two_piece', top=(44, 68, 112), legs=(44, 68, 112), shirt=(222, 230, 244), tie=(56, 84, 140), shoe=(92, 58, 38)),
    'thor': dict(MAN, torso='m2', face='hemsworth', unit=.00089, size=1.05, long=1.25, wide=1.31, waist=1.15, hips=1.10, limb=1.20, shx=.176, deep=1.14, thigh=.376, shin=.376, uarm=.315, farm=.276, neck=76, wear='armour', top=(50, 54, 62), legs=(42, 44, 52), cape=(136, 34, 38), metal=(170, 174, 180), shoe=(36, 33, 36)),
    'harry': dict(MAN, torso='m2', face='harry-potter', unit=.00104, size=.80, long=1.16, wide=.99, limb=.82, waist=1.04, hips=.98, deep=1.06, shx=.150, neck=58, thigh=.360, shin=.360, uarm=.300, farm=.262, wear='robe', top=(58, 38, 50), robe=(36, 34, 40), legs=(58, 58, 66), shoe=(30, 28, 30)),
    'ron': dict(MAN, torso='m2', face='ron-weasley', unit=.00104, size=.83, long=1.16, wide=1.05, limb=.90, waist=1.13, hips=1.04, deep=1.08, shx=.156, neck=56, thigh=.360, shin=.360, uarm=.300, farm=.262, wear='robe', top=(58, 38, 50), robe=(36, 34, 40), legs=(58, 58, 66), shoe=(30, 28, 30)),
    'patriot': dict(MAN, torso='m2', face='patriot', masked=True, unit=.00089, size=.985, long=1.25, wide=1.24, waist=1.44, hips=1.18, belly=.055, limb=1.15, deep=1.12, thigh=.372, shin=.372, uarm=.315, farm=.276, neck=74, wear='bomber', top=(38, 38, 44), sleeve=(62, 62, 72), legs=(82, 86, 64), shoe=(24, 22, 24)),
}
BARE = dict(patriot_bare=dict(SEVEN['patriot'], masked=False))     # The Patriot without his balaclava
for _n, _s in {**SEVEN, **BARE}.items():
    CAST[_n] = dict(style='none', skin=SK, hair=(40, 34, 32), brow=(40, 34, 32), **_s)
FACE = dict(lookx=0., looky=0., open=1., brow=0., brow_in=0., brow_out=0., mw=.24, mc=.02, mo=0., teeth=0., skew=0., squint=0.)


def frame(**k):
    """A standing frame, arms hanging. Bones named in k are given as 3x3 turns."""
    R = np.repeat(np.eye(3)[None], len(BONES), 0)
    for s in 'LR':
        R[B['uarm' + s]] = Rz(-SG[s] * 82) @ Ry(-SG[s] * 10)
        R[B['farm' + s]] = Rz(-SG[s] * 84) @ Ry(-SG[s] * 24)
        R[B['hand' + s]] = Rz(-SG[s] * 84) @ Ry(-SG[s] * 24)
        R[B['foot' + s]] = Ry(SG[s] * 9)
        R[B['thigh' + s]] = Rz(SG[s] * 1.5)
        R[B['shin' + s]] = Rz(SG[s] * 1.0)
    f = dict(root=np.array([0, .895, 0.]), R=R, grip=dict(L=GRIP['loose'], R=GRIP['loose']), face=dict(FACE))
    for n, v in k.items():
        if n in B:
            f['R'][B[n]] = v
        else:
            f[n] = v
    return f


# ------------------------------------------------------------------------------------------------ the joints
YS = np.array([-.095, -.085, -.075, -.055, -.03, 0, .03, .06, .09, .12, .15, .18, .21, .24, .27, .30, .33, .36, .39, .42, .445, .465, .485, .505, .52, .535, .56])
SHY, NECKY, COLLAR = .435, .535, .505


class _At:
    """The spine's point at a height (metres up the straight body from the hip joints)."""
    def __init__(self, P, c):
        self.P, self.c = P, c

    def __call__(self, y):
        return self.P + np.array([np.interp(y, YS, self.c[:, j]) for j in range(3)])


HAND = .046                                               # a plain circle hand (Sam, 23 Dec): the films' size


def hand_r(s):
    return HAND * s['hand'] * (.55 + .45 * s['limb'])


def acting(s, f):
    """The body's own words for a feeling (FACE) in the traced head's words (blocks_face ex)."""
    c, up, io = f['mc'], f['brow'], f['brow_in']
    ex = dict(jaw=max(0., f['mo']) * .95, smile=float(np.clip((c - .02) * 6.5, -1, 1)), wide=float(np.clip((f['mw'] - .24) * 7, -.4, .9)), pucker=float(np.clip((.22 - f['mw']) * 9, 0, .8)), brow=float(np.clip(up, -.6, 1.2)),
              frown=float(np.clip(-io, 0, 1.2)), worry=float(np.clip(io, 0, 1.1)), squint=float(f['squint']), look=(float(f['lookx']), -float(f['looky'])))
    lids = max(.03, float(np.clip(f['open'], 0, 1.45)))
    if abs(lids - 1) > .02:
        ex['lids'] = lids
    if f['teeth'] > 1.2:
        ex['low_teeth'] = 1
    if f['skew']:
        ex.update(browL=ex['brow'] + .7 * f['skew'], browR=ex['brow'] - .3 * f['skew']); ex['brow'] = 0
    return {k: v for k, v in ex.items() if isinstance(v, tuple) and any(v) or not isinstance(v, tuple) and abs(v) > .02}


def joints(who, F):
    """Every joint (metres, the room) of `who` in frame F."""
    s = CAST[who] if isinstance(who, str) else who
    k, R = s['size'], F['R']
    J = dict(who=who, s=s, F=F, k=k, P=np.asarray(F['root'], float), R=R)
    Rp, Ra, Rc = R[B['pelvis']], R[B['abdomen']], R[B['chest']]
    # the spine: hips, waist and chest blocks joined by one smooth bend of constant length
    st = lambda y, a, b: float(np.clip((y - a) / (b - a), 0, 1)) ** 2 * (3 - 2 * float(np.clip((y - a) / (b - a), 0, 1)))
    Q, C = [], []
    for y in YS:
        u, v = st(y, .02, .17), st(y, .13, .31)
        Q.append(Rp if u == 0 else Rc if v == 1 else ortho((Rp * (1 - u) + Ra * u) * (1 - v) + Rc * v))
    Q = np.array(Q)
    i0 = int(np.argmin(abs(YS)))
    c = np.zeros((len(YS), 3))
    for i in range(i0 + 1, len(YS)):
        c[i] = c[i - 1] + (Q[i - 1][:, 1] + Q[i][:, 1]) / 2 * (YS[i] - YS[i - 1])
    for i in range(i0 - 1, -1, -1):
        c[i] = c[i + 1] - (Q[i + 1][:, 1] + Q[i][:, 1]) / 2 * (YS[i + 1] - YS[i])
    c = c * s.get('long', 1.)                                 # a longer trunk: everything drawn on it goes with it
    J['sp'], J['sq'] = J['P'] + c * k, Q
    at = _At(J['P'], c * k)
    J['at'] = at
    J['N'] = at(NECKY)
    J['H'] = J['N'] + (R[B['neck']] @ np.array([0, .045, .004]) + R[B['head']] @ np.array([0, .135 * s['head'], .022])) * k
    if s.get('face'):                                         # a traced head (blocks_face): A is where it turns on the neck, u one of its units
        J['u'] = u = head_unit(s) * k
        J['A'] = at(COLLAR) + R[B['neck']] @ np.array([0, s.get('neck', 84) * u, 7 * u])
        J['H'] = J['A'] + R[B['head']] @ np.array([0, 125 * u, 0])
    for sd, sg in SG.items():
        up = max(0.0, float((R[B['uarm' + sd]] @ np.array([sg, 0, 0])) @ Rc[:, 1]))        # the collar bone lifts with the arm
        sh = at(SHY) + (R[B['clav' + sd]] @ np.array([sg * s['shx'] * s['wide'], .012, -.008]) + Rc @ np.array([-sg * up * .022, up * .045 + F.get('shrug', {}).get(sd, 0.), 0])) * k
        el = sh + R[B['uarm' + sd]] @ np.array([sg * s['uarm'] * k, 0, 0])
        wr = el + R[B['farm' + sd]] @ np.array([sg * s['farm'] * k, 0, 0])
        hp = J['P'] + Rp @ np.array([sg * s['hipx'] * k, 0, 0])
        kn = hp + R[B['thigh' + sd]] @ np.array([0, -s['thigh'] * k, 0])
        an = kn + R[B['shin' + sd]] @ np.array([0, -s['shin'] * k, 0])
        Rf = R[B['foot' + sd]]
        J.update({'sh' + sd: sh, 'el' + sd: el, 'wr' + sd: wr, 'hip' + sd: hp, 'kn' + sd: kn, 'an' + sd: an,
                  'ball' + sd: an + Rf @ np.array([0, -s['ankle'] - s.get('heel', 0), .115]) * k,
                  'heel' + sd: an + Rf @ np.array([0, -s['ankle'] - s.get('heel', 0), -.055]) * k,
                  'palm' + sd: wr + R[B['hand' + sd]] @ np.array([sg * .075, -.02, 0]) * k * s['hand'] if not s.get('face') else wr + unit(wr - el) * hand_r(s) * .72 * k})
    return J


def put(F, who, sd, target, w=1.0, pole=None):
    """The middle of a circle hand at target (a grip on a prop, a cheek, a table top): the arm bends to bring it there."""
    for _ in range(3):
        J = joints(who, F)
        reach(F, who, 'arm' + sd, J['wr' + sd] + (np.asarray(target, float) - J['palm' + sd]), w, pole)
        if w < 1:
            break
    return joints(who, F)


def two(a, b, l1, l2, pole):
    """The middle joint between a and b, bent towards pole; b comes in if it is out of reach. Returns (middle, b)."""
    d = b - a
    n = np.linalg.norm(d)
    u = d / (n or 1e-9)
    m = min(max(n, abs(l1 - l2) + .02, .2 * (l1 + l2)), (l1 + l2) * .9995)
    x = (l1 * l1 - l2 * l2 + m * m) / (2 * m)
    p = np.asarray(pole, float) - u * float(np.dot(pole, u))
    if np.linalg.norm(p) < 1e-4:
        p = np.cross(u, (1, 0, 0))
    return a + u * x + unit(p) * math.sqrt(max(0.0, l1 * l1 - x * x)), a + u * m


def reach(F, who, limb, target, w=1.0, pole=None):
    """Bend a leg ('legL') or arm ('armR') so its ankle or wrist is at target (w: how much). Changes F's bones; the
    knee or elbow keeps pointing the way it did."""
    J = joints(who, F)
    s, k, sd = J['s'], J['k'], limb[-1]
    if limb[:3] == 'leg':
        a, m, e, l1, l2, b1, b2, ax = J['hip' + sd], J['kn' + sd], J['an' + sd], s['thigh'] * k, s['shin'] * k, 'thigh' + sd, 'shin' + sd, np.array([0, -1.0, 0])
        dflt = F['R'][B[b1]] @ np.array([0, 0, 1.0])
    else:
        a, m, e, l1, l2, b1, b2, ax = J['sh' + sd], J['el' + sd], J['wr' + sd], s['uarm'] * k, s['farm'] * k, 'uarm' + sd, 'farm' + sd, np.array([SG[sd], 0, 0])
        dflt = F['R'][B[b1]] @ np.array([0, 0, -1.0])
    t = e + (np.asarray(target, float) - e) * w
    if pole is None:
        bend = m - (a + e) / 2
        u = unit(e - a)
        bend = bend - u * bend.dot(u)
        g = min(1.0, np.linalg.norm(bend) / .05)
        pole = unit(bend) * g + dflt * (1 - g) if g > 0 else dflt
    m2, e2 = two(a, t, l1, l2, pole)
    for b, p, q in ((b1, a, m2), (b2, m2, e2)):
        F['R'][B[b]] = between(F['R'][B[b]] @ ax, q - p) @ F['R'][B[b]]
    return e2


# ------------------------------------------------------------------------------------------------ solid shapes
PARTS = ['none', 'top', 'seat', 'neck', 'head', 'nose', 'hair', 'earL', 'earR', 'lock', 'tail', 'collar', 'belt', 'patch', 'prop'] + [
    a + s for s in 'LR' for a in ('sleeve', 'pit', 'arm', 'cuff', 'leg', 'groin', 'shoe', 'sole', 'h0', 'h1', 'h2', 'h3', 'h4', 'h5', 'skinleg')]
PARTS += ['face', 'faceC']                                 # a traced head; faceC: in a collar, which draws a line where it meets the neck
PID = {n: i for i, n in enumerate(PARTS)}
NP = len(PARTS)
GROUP = {n: i for i, n in enumerate(PARTS)}
JUMP = {n: .03 for n in PARTS}
OWN = {n: 1.0 for n in PARTS}
for _s in 'LR':
    GROUP['pit' + _s] = GROUP['top']
    GROUP['groin' + _s] = GROUP['seat']
    for i in range(6):
        JUMP[f'h{i}{_s}'], OWN[f'h{i}{_s}'] = .010, .8
    for i in range(1, 6):
        GROUP[f'h{i}{_s}'] = GROUP['h0' + _s]
    JUMP['ear' + _s] = .008
    JUMP['sleeve' + _s] = JUMP['arm' + _s] = .022
    GROUP['skinleg' + _s] = GROUP['leg' + _s]
GROUP['nose'] = GROUP['head']
GROUP['tail'] = GROUP['top']
GROUP['patch'] = -1
JUMP.update(prop=.4, nose=.007, head=.014, hair=.014, lock=.014, collar=.012)
OWN.update(patch=0., nose=.8, face=0., faceC=.001)
CHAIN = {n: 1000 + i for i, n in enumerate(PARTS)}        # pairs that never draw a line where one simply runs into the other
for _s in 'LR':
    CHAIN['pit' + _s] = CHAIN['sleeve' + _s]
    CHAIN['groin' + _s] = CHAIN['leg' + _s]


class Mesh:
    def __init__(self):
        self.P, self.C, self.part, self.st = [], [], [], []
        self.uv, self.tex = [], []                            # painted cloth: tex is a list of pictures, uv where each corner lies on one

    def paint(self, pic):
        self.tex.append(pic)
        return len(self.tex) - 1

    def grid(self, V, col, part, closed=True, inner=None, uv=None, tex=0):
        """V (n, m, 3): rings of points. part: a name, or one a ring gap. col: one colour, or one a ring gap."""
        V = np.asarray(V, float)
        n, m = V.shape[:2]
        j = np.arange(m if closed else m - 1)
        j2 = (j + 1) % m
        a, b, c, d = V[:-1][:, j], V[:-1][:, j2], V[1:][:, j2], V[1:][:, j]
        q = np.concatenate([np.stack([a, b, c], 2), np.stack([a, c, d], 2)], 1)      # (n-1, 2j, 3, 3)
        self.P.append(q.reshape(-1, 3, 3))
        if uv is None:
            self.uv.append(np.full((len(self.P[-1]), 3, 2), -1.0, np.float32))
        else:                                                 # uv (n-1, j, 4, 2): each patch's four corners, in the picture's dots
            u = np.array(uv, np.float32)
            u[..., 0] = np.clip(u[..., 0], 0, 4095) + 4096 * tex
            self.uv.append(np.concatenate([u[:, :, [0, 1, 2]], u[:, :, [0, 2, 3]]], 1).reshape(-1, 3, 2))
        ps = part if isinstance(part, (list, tuple)) else [part] * (n - 1)
        cs = col if isinstance(col[0], (list, tuple)) else [col] * (n - 1)
        for p, c0 in zip(ps, cs):
            self.part += [PID[p]] * (2 * len(j))
            self.C.append(np.broadcast_to(np.array((tuple(c0[:3]) + tuple((inner or c0)[:3])), np.uint8), (2 * len(j), 6)))

    def tube(self, pts, r, col, part, m=18, flat=None, cap=(True, True), limb=False):
        """A tube through pts, radii r (one number, or (across, deep), each); flat: the way 'deep' points.
        limb: past its middle joint the way round is carried on from the bone above, so a limb bent square never twists or pinches."""
        pts, r = np.asarray(pts, float), np.asarray(r, float)
        r = np.stack([r, r], 1) if r.ndim == 1 else r
        T = np.gradient(pts, axis=0)
        T /= np.linalg.norm(T, axis=1, keepdims=True) + 1e-9
        ref = np.asarray(flat if flat is not None else (0, 0, 1.0), float)
        th = np.linspace(0, 2 * np.pi, m, endpoint=False)
        rings, prev = [], None
        for p, t, (ra, rb) in zip(pts, T, r):
            f = ref - t * ref.dot(t) if prev is None or flat is not None and not (limb and len(rings) > len(pts) * .3) else prev - t * prev.dot(t)
            if np.linalg.norm(f) < 1e-2:
                f = np.cross(t, (0, 1.0, 0)) if abs(t[1]) < .9 else np.cross(t, (1.0, 0, 0))
            prev = f = unit(f)
            rings.append((p, np.cross(f, t), f, ra, rb))
        ring = lambda p, g, f, ra, rb: p + np.outer(np.cos(th) * ra, g) + np.outer(np.sin(th) * rb, f)
        pr = list(part) if isinstance(part, (list, tuple)) else [part] * (len(pts) - 1)
        out, parts = [], []
        for i, q in enumerate(rings):
            if (i == 0 and cap[0]) or (i == len(rings) - 1 and cap[1]):
                p, g, f, ra, rb = q
                caps = [ring(p + T[i] * (-1 if i == 0 else 1) * min(ra, rb) * math.sin(rad(a)), g, f, ra * math.cos(rad(a)), rb * math.cos(rad(a))) for a in (89, 62, 32)]
            if i == 0 and cap[0]:
                out += caps
                parts += [pr[0]] * 3
            out.append(ring(*q))
            if i < len(rings) - 1:
                parts.append(pr[i])
            elif cap[1]:
                out += caps[::-1]
                parts += [pr[-1]] * 3
        self.grid(np.array(out), col, parts)

    def line(self, pts, w=1.0, col=INK):
        """A drawn line lying on a surface (w: against the house line)."""
        self.st.append((np.asarray(pts, float), w, col))


def bend(a, b, c, r, n=7):
    """The line a-b-c with its corner rounded."""
    r1, r2 = min(r, np.linalg.norm(b - a) * .45), min(r, np.linalg.norm(c - b) * .45)
    p, q = b + unit(a - b) * r1, b + unit(c - b) * r2
    u = np.linspace(0, 1, n)[:, None]
    m = (1 - u) ** 2 * p + 2 * u * (1 - u) * (b * .8 + (p + q) * .1) + u ** 2 * q
    s1, s2 = np.linspace(0, 1, 8)[:-1, None], np.linspace(0, 1, 8)[1:, None]
    return np.vstack([a + (p - a) * s1, m, q + (c - q) * s2])


def along(pts):
    d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(pts, axis=0), axis=1))]
    return d / d[-1]


_SMOOTH = {}


def body_ring(J, y, grow=0.0):
    """The body's cross-section at height y: centre, across, front, half width, how far to the front, to the back."""
    s, k = J['s'], J['k']
    key = s.get('torso', s['sex'])
    T = TORSO[key]
    if s.get('face'):                                         # one smooth outline, no corners
        if key not in _SMOOTH:
            from scipy.interpolate import PchipInterpolator
            _SMOOTH[key] = PchipInterpolator([t[0] for t in T], [t[1:] for t in T])
        w, f, b = (float(v) for v in _SMOOTH[key](np.clip(y, T[0][0], T[-1][0])))
    else:
        ty = [t[0] for t in T]
        w, f, b = (float(np.interp(y, ty, [t[i] for t in T])) for i in (1, 2, 3))
    wz, hz = max(0.0, 1 - abs(y - .13) / .17), max(0.0, 1 - abs(y + .01) / .13)
    cz = max(0.0, 1 - wz - hz)
    m = (wz * s['waist'] + hz * s['hips'] + cz * s['wide']) / (wz + hz + cz)
    if s.get('build'):                                         # a named build (blocks_shapes): hips, waist and chest run into one another in one easy curve, no pinch
        ease = lambda a, b0, b1: (lambda q: q * q * (3 - 2 * q))(float(np.clip((a - b0) / (b1 - b0), 0, 1)))
        m = s['hips'] + (s['waist'] - s['hips']) * ease(y, -.05, .165) + (s['wide'] - s['waist']) * ease(y, .13, .36)
    f = f * (.55 + .45 * m) + s['belly'] * max(0.0, 1 - ((y - .11) / .17) ** 2) + s['belly'] * .3 * max(0.0, 1 - ((y - .33) / .14) ** 2)
    b = b * (.55 + .45 * m)
    if 'bust' in s or 'seat' in s:                             # a build's own fullness, seen from the side (blocks_shapes): the chest in front, the seat behind
        f += s.get('bust', 0.) * math.exp(-((y - .315) / .070) ** 2)
        b += s.get('seat', 0.) * math.exp(-((y - .005) / .085) ** 2)
    c = np.array([np.interp(y, YS, J['sp'][:, j]) for j in range(3)])
    i = int(np.clip(np.searchsorted(YS, y), 1, len(YS) - 1))
    u = float(np.clip((y - YS[i - 1]) / (YS[i] - YS[i - 1]), 0, 1))
    R = ortho(J['sq'][i - 1] * (1 - u) + J['sq'][i] * u)
    return c, R[:, 0], R[:, 2], (w * m + grow) * k, (f + grow) * k, (b + grow) * k


def on_body(J, x, y, grow=0.0, back=False):
    """The point on the front (or back) of the body x metres to the person's left of the middle, at height y."""
    c, ax, az, w, f, b = body_ring(J, y, grow)
    q = min(.985, abs(x) * J['k'] / w)
    d = (1 - q ** 2.3) ** (1 / 2.3)
    return c + ax * math.copysign(q * w, x) + az * (-b * d if back else f * d)


def ring_pts(rg, th, e=.87):
    c, ax, az, w, f, b = rg
    sn, cs = np.sin(th), np.cos(th)
    X, Z = np.sign(sn) * np.abs(sn) ** e, np.sign(cs) * np.abs(cs) ** e
    return c + np.outer(X * w, ax) + np.outer(np.where(Z > 0, Z * f, Z * b), az)


def strip(m, pt, ys, xl, xr, col, part='patch', n=7, **k):
    """A patch lying on a surface: pt(x, y) between xl(y) and xr(y)."""
    V = [[pt(xl(y) + (xr(y) - xl(y)) * u, y) for u in np.linspace(0, 1, n)] for y in ys]
    m.grid(V, col, part, closed=False, **k)


# ------------------------------------------------------------------------------------------------ hands and shoes
def _hand(m, J, sd, col):
    s = J['s']
    if not s.get('fingers'):                               # Sam, 23 Dec: "we use circle hands at this time": everyone's
        import blocks_wear
        r = hand_r(s) * J['k']
        a = J['R'][B['hand' + sd]] @ np.array([SG[sd], 0, 0])
        return blocks_wear.ball(m, J['wr' + sd] + a * (r * .72), r, col, 'h0' + sd)
    k = J['k'] * s['hand'] * 1.12
    R, sg = J['R'][B['hand' + sd]], SG[sd]
    a, n, th = R @ np.array([sg, 0, 0]), R @ np.array([0, -1.0, 0]), R @ np.array([0, 0, 1.0])
    w = J['wr' + sd]
    ci, co, sp, to = J['F']['grip'][sd]
    m.tube([w - a * .012 * k, w + a * .012 * k, w + a * .045 * k, w + a * .074 * k], np.array([(.022, .017), (.028, .018), (.038, .019), (.036, .015)]) * k, col, 'h0' + sd, 14, flat=n)
    for i, (off, ln) in enumerate(((.027, .060), (.009, .066), (-.009, .061), (-.026, .049))):
        c = ci if i == 0 else co
        d = unit(a + th * (off / .027) * (.05 + .36 * sp))
        x = w + a * (.072 - abs(off) * .15) * k + th * off * k
        seg = [x - a * .012 * k, x]
        for g, l in zip((52 * c, 95 * c, 175 * c), (.4, .34, .3)):
            x = x + (d * math.cos(rad(g)) + n * math.sin(rad(g))) * ln * l * k
            seg.append(x)
        m.tube(seg, np.array([.0118, .0122, .0118, .0112, .0096]) * k, col, f'h{i + 1}{sd}', 9)
    b = w + a * .022 * k + th * .024 * k
    d = unit(a * (1 - .35 * to) + th * (.25 + 1.0 * to) + n * (.55 - .45 * to))
    d2 = unit(d + a * .35 - th * .5 * (1 - to) + n * .4 * (1 - to))
    m.tube([b - d * .010 * k, b + d * .032 * k, b + d * .038 * k + d2 * .026 * k], np.array([.0150, .0140, .0108]) * k, col, 'h5' + sd, 9)


def _shoe(m, J, sd, col):
    s, k = J['s'], J['k']
    R = J['R'][B['foot' + sd]]
    f, u, side = R[:, 2], R[:, 1], R[:, 0]
    heel = s.get('heel', 0)
    w = .92 if s['sex'] == 'f' else 1.0
    ball = J['ball' + sd]
    # toes stay flat on the floor when the heel comes up
    pitch = math.degrees(math.asin(float(np.clip(-f[1], -1, 1))))
    near = float(np.clip(1 - (ball[1] - J['F'].get('floor', 0.)) / .07, 0, 1))
    flip = float(np.clip(pitch / 40, 0, 1)) * near
    fl = unit(np.array([f[0], 0, f[2]])) if abs(f[1]) < .98 else f
    ft = unit(f * (1 - flip) + fl * flip)
    ut = np.cross(ft, side)
    pr = [(-.128, .030, .055, heel), (-.115, .040, .074, heel), (-.080, .045, .092, heel), (-.045, .046, .084, heel * .8), (-.012, .050, .062, heel * .3), (.022, .053, .050, 0), (.055, .049, .042, 0), (.078, .034, .030, 0)]
    th = np.linspace(0, 2 * np.pi, 18, endpoint=False)
    out, ln = [], []
    for y, wd, h, lift in pr:
        ff, uu = (ft, ut) if y > 0 else (f, u)
        c = ball + ff * y * k
        X, Y = np.cos(th) * wd * w, np.sin(th)
        Y = np.where(Y < 0, Y * .006, Y * h) + .006
        out.append(c + np.outer(X * k, side) + np.outer((np.maximum(Y, 0) + lift) * k, uu))
        ln.append([c + side * sg * wd * w * 1.01 * k + uu * (.021 + lift) * k for sg in (1, -1)])
    out = [out[0].mean(0) + (out[0] - out[0].mean(0)) * .05] + out + [out[-1].mean(0) + (out[-1] - out[-1].mean(0)) * .05]
    m.grid(np.array(out), col, 'shoe' + sd)
    for i in (0, 1):
        m.line([q[i] for q in ln], .55, dk(col, .55))
    if heel:
        b = ball - f * .10 * k
        m.tube([b + u * (heel + .004) * k, b + u * .004 * k], np.array([.018, .011]) * k, col, 'shoe' + sd, 8)


# ------------------------------------------------------------------------------------------------ the head
# in half-heights of the head (y -1 chin, +1 crown): half width, front, back
HEAD = np.array([(-1.03, .20, .52, .16), (-.98, .34, .69, .04), (-.86, .50, .765, -.12), (-.68, .62, .725, -.36), (-.54, .655, .765, -.48), (-.42, .69, .755, -.58), (-.28, .71, .725, -.68), (-.15, .725, .72, -.74), (.08, .74, .695, -.84), (.28, .74, .735, -.87), (.40, .74, .725, -.88),
                 (.60, .705, .69, -.86), (.76, .63, .61, -.77), (.88, .51, .49, -.63), (.97, .35, .33, -.46), (1.03, .18, .15, -.28), (1.05, .02, .0, -.1)])
HH = .142                                                 # half the head's height, metres
EX = 2.35


class Head:
    """The head's surface: pt(az, y) round it, at(x, y) straight onto the face; lift pushes out from it."""
    def __init__(self, J):
        s = J['s']
        self.c, self.R, self.k = J['H'], J['R'][B['head']], J['k'] * HH * s['head']
        self.w = (.93 if s['sex'] == 'f' else 1.0) * (1 + .5 * s['belly'])
        self.jaw = J['F']['face'].get('mo', 0) * .16
        self.sex = s['sex']
        self.view = J.get('view')

    def prof(self, y):
        w, f, b = (float(np.interp(y, HEAD[:, 0], HEAD[:, i])) for i in (1, 2, 3))
        if self.sex == 'f' and y < -.3:
            w *= 1 - .16 * min(1, (-.3 - y) / .6)
        return w * self.w, f, b

    def out(self, x, y, z):
        if y < -.35:
            y -= self.jaw * min(1, (-.35 - y) / .35)
        return self.c + self.R @ np.array([x, y, z]) * self.k

    def pt(self, az, y, lift=0.0):
        w, f, b = self.prof(y)
        c, d = (f + b) / 2, (f - b) / 2
        s, q = math.sin(az), math.cos(az)
        e = 2 / EX
        t = float(np.clip((y - .5) / .55, 0, 1))
        a = lift * math.cos(t * math.pi / 2)
        return self.out(math.copysign(abs(s) ** e, s) * (w + a), y + lift * math.sin(t * math.pi / 2), c + math.copysign(abs(q) ** e, q) * (d + a))

    def at(self, x, y, lift=.012):
        w, f, b = self.prof(y)
        q = min(.97, abs(x) / w)
        return self.out(x, y, (f + b) / 2 + (f - b) / 2 * (1 - q ** EX) ** (1 / EX) + lift)


def _hairline(style, a):
    """How far down the hair comes, going round from the front (a: degrees from straight ahead)."""
    a = abs(a)
    T = {'quiff': [(0, .70), (28, .66), (48, .56), (62, .34), (74, .10), (84, -.06), (92, .06), (108, .05), (125, -.35), (180, -.52)],
         'side': [(0, .68), (30, .70), (50, .58), (64, .34), (76, .06), (86, -.10), (94, .04), (108, .05), (125, -.38), (180, -.55)],
         'crop': [(0, .60), (35, .60), (54, .56), (62, .30), (76, .08), (86, .0), (94, .08), (108, .10), (125, -.30), (180, -.46)],
         'pony': [(0, .70), (25, .66), (48, .46), (66, .20), (80, .0), (90, .10), (106, .08), (125, -.40), (180, -.62)],
         'bun': [(0, .66), (25, .64), (48, .46), (66, .20), (80, .0), (90, .10), (106, .08), (125, -.38), (180, -.58)],
         'bob': [(0, .52), (30, .50), (46, .36), (56, .0), (64, -.62), (90, -.82), (180, -.88)],
         'wisps': [(0, 1.0), (62, .96), (74, .42), (86, .02), (94, .10), (108, .08), (125, -.34), (180, -.50)],
         'beanie': [(0, .50), (50, .46), (62, .22), (76, .02), (86, -.06), (94, .06), (108, .05), (125, -.34), (180, -.50)],
         'bald': [(0, 1.2), (180, 1.2)]}[style]
    return float(np.interp(a, [t[0] for t in T], [t[1] for t in T]))


def _head(m, J):
    s, face = J['s'], J['F']['face']
    h = Head(J)
    skin, hair = s['skin'], s['hair']
    ys = np.r_[HEAD[:, 0]]
    ys = np.sort(np.r_[ys, (ys[:-1] + ys[1:]) / 2])
    az = np.linspace(-np.pi, np.pi, 44, endpoint=False)
    V = [[h.pt(a, y) for a in az] for y in ys]
    m.grid(V + [[np.mean(V[-1], 0)] * len(az)], skin, 'head')      # closed at the crown
    for sg, nm in ((1, 'earL'), (-1, 'earR')):                       # ears
        w = h.prof(.0)[0]
        V = []
        for u in np.linspace(0, 1, 7):
            r = math.sin(math.pi * min(.98, .04 + u * .94)) ** .6
            for_y = -.24 + .50 * u
            V.append([h.out(sg * (w - .05 + .13 * r * (.62 + .38 * math.sin(t)) + (u - .4) * .06), for_y + 0 * t, -.10 + .15 * r * math.cos(t) - (u - .5) * .08) for t in np.linspace(0, 2 * np.pi, 12, endpoint=False)])
        m.grid(V, skin, nm)
        m.line([h.out(sg * (w + .085), y, -.06 + z) for y, z in ((.13, .05), (.16, -.04), (.06, -.11), (-.08, -.07))], .5, dk(skin, .62))
    big = 1.0 if s['sex'] == 'm' else .78                             # the nose
    old = s.get('old', 0)
    zb = h.prof(.2)[1]
    N = [(.20, .0, .035), (.04, .055, .062), (-.10, .125, .088), (-.20, .165 + .03 * old, .105), (-.265, .11, .088)]
    V = []
    for y, z, r in N:
        V.append([h.out(math.cos(t) * r * 1.05 * big, y, zb - .02 + max(-.05, (z + math.sin(t) * r * .55) * big)) for t in np.linspace(0, 2 * np.pi, 14, endpoint=False)])
    V.append([V[-1][0] * 0 + np.mean(V[-1], 0)] * 14)
    m.grid(V, skin, 'nose')
    sk = dk(skin, .60)
    for sg in (1, -1):
        m.line([h.out(sg * .115 * big, -.15, zb + .02), h.out(sg * .128 * big, -.215, zb + .03), h.out(sg * .085 * big, -.265, zb + .06)], .62, sk)
    m.line([h.out(x * big, -.268 + .012 * (1 - (x / .06) ** 2), zb + .125 * big) for x in (-.06, -.03, 0, .03, .06)], .62, sk)
    _face(m, h, s, face)
    _hair(m, h, J, s)
    if s.get('beard'):
        T = [(0, -.70), (20, -.68), (34, -.50), (60, -.40), (80, -.18), (100, -.30), (112, -.62)]
        aa = np.linspace(-112, 112, 41)
        top = np.interp(abs(aa), [t[0] for t in T], [t[1] for t in T])
        m.grid([[h.pt(rad(a), t + (-1.0 - t) * u, .015 + .05 * math.sin(math.pi * min(1, .15 + u * .8))) for a, t in zip(aa, top)] for u in np.linspace(0, 1, 7)], s['beard'], 'patch', closed=False)
    if s.get('glasses'):
        g = s['glasses']
        for sg in (1, -1):
            m.line([h.at(sg * .34 + .235 * math.cos(t), .05 + .165 * math.sin(t), .07) for t in np.linspace(0, 2 * np.pi, 22)], .9, g)
            m.line([h.at(sg * .57, .08, .07), h.pt(sg * rad(62), .10, .05), h.pt(sg * rad(84), .10, .05)], .9, g)
        m.line([h.at(-.105, .09, .09), h.at(0, .13, .12), h.at(.105, .09, .09)], .9, g)


def _face(m, h, s, f):
    skin = s['skin']
    fem = s['sex'] == 'f'
    dark = dk(skin, .60)
    for sg in (1, -1):
        op = f.get('open' + ('L' if sg > 0 else 'R'), f['open'])
        cx, cy, hw, hh = sg * .335, .05, .158 if not fem else .162, (.100 if not fem else .112) * min(1.45, op)
        lo = .078 * (1 - .75 * f['squint']) * min(1.0, .25 + .75 * op) * (1.12 if op > 1.1 else 1)
        X = np.linspace(-1, 1, 15)
        up = cy + hh * np.sqrt(np.maximum(0, 1 - X ** 2)) ** .9 + .012 * X * sg
        dn = cy - lo * np.sqrt(np.maximum(0, 1 - X ** 2)) ** .9 + .012 * X * sg
        if op > .08:
            m.grid([[h.at(cx + x * hw, a + (b - a) * v, .012) for x, a, b in zip(X, dn, up)] for v in np.linspace(0, 1, 5)], (250, 248, 244), 'patch', closed=False)
            r = .078
            ix, iy = cx + f['lookx'] * .085, cy + .010 + f['looky'] * .055
            for rr, col, lf in ((r, s.get('iris', (74, 58, 44)), .018), (r * .52, (18, 14, 16), .022)):
                xs = np.linspace(-1, 1, 11)
                q = []
                for v in np.linspace(-1, 1, 7):
                    row = []
                    for x in xs:
                        px = ix + x * rr
                        ph = math.sqrt(max(0, 1 - x * x)) * rr
                        a, b = np.interp(px, cx + X * hw, dn), np.interp(px, cx + X * hw, up)
                        row.append(h.at(px, float(np.clip(iy + v * ph, a, b)), lf))
                    q.append(row)
                m.grid(q, col, 'patch', closed=False)
        m.line([h.at(cx + x * hw * 1.04, a, .03) for x, a in zip(X, up if op > .08 else dn)], 1.25 if fem else 1.0)
        if fem and op > .08:
            m.line([h.at(cx + sg * hw * 1.0, cy + .03, .03), h.at(cx + sg * hw * 1.28, cy + .085, .03)], 1.1)
        if op > .08:
            m.line([h.at(cx + x * hw, a, .03) for x, a in zip(X, dn)], .45, dark)
        if op > .3 and not fem:
            m.line([h.at(cx + x * hw * .95, a + .045, .02) for x, a in zip(X[3:-2], up[3:-2])], .4, dark)
        if s.get('old'):
            m.line([h.at(cx + x * hw * .8, a - .06 - .02 * (1 - x * x), .02) for x, a in zip(X, dn)], .45, dark)
        by = cy + .215 + .10 * f['brow'] + .035 * (op - 1)
        q = [(.105, by + .11 * f['brow_in'] - .015), (.24, by + .035 + .06 * f['brow_in'] + .02 * f['brow_out']), (.40, by + .035 + .06 * f['brow_out']), (.53, by - .035 + .10 * f['brow_out'])]
        P = np.array([h.at(sg * x, y, .03) for x, y in q])
        u = np.linspace(0, 1, 12)
        P = np.stack([np.interp(u, np.linspace(0, 1, 4), P[:, i]) for i in range(3)], 1)
        m.line(P, 2.3 if not fem else 1.45, s['brow'])
    # the mouth: seen from the side it slides round towards us, as a cartoonist draws it
    v = h.R.T @ h.view if h.view is not None else np.array([0, 0, 1.0])
    tn = math.atan2(v[0], v[2])
    ta = min(abs(tn), math.pi - abs(tn))
    sl = math.copysign(.22 * max(0.0, math.sin(min(ta, 1.6))) ** 2.2, tn)
    w, c, o, sk = f['mw'], f['mc'], f['mo'], f['skew']
    X = np.linspace(-1, 1, 17)
    my = -.52
    mid = my - c * .5 + c * np.abs(X) ** 1.7 * 1.3 + sk * X * .06
    rise, drop = .075 * o, (.30 * o)
    bow = np.sqrt(np.maximum(0, 1 - X ** 2))
    up, dn = mid + rise * bow, mid - drop * bow ** .8
    at = lambda x, y, l=.016: h.at(sl + x * w, y + (h.jaw * .5 if y < -.5 else 0), l)
    if s.get('lips'):
        t = .034
        for a, b in ((up, up + t * bow * (1 - .25 * np.exp(-(X / .16) ** 2))), (dn, dn - t * 1.25 * bow)):
            m.grid([[at(x, p + (q - p) * v, .012) for x, p, q in zip(X, a, b)] for v in (0, .5, 1)], s['lips'], 'patch', closed=False)
    if o > .04:
        m.grid([[at(x, a + (b - a) * v, .010) for x, a, b in zip(X, dn, up)] for v in np.linspace(0, 1, 5)], (92, 30, 34), 'patch', closed=False)
        if f['teeth'] > 0:
            m.grid([[at(x * .92, b - (b - a) * min(.42, .10 / max(.05, o) * f['teeth']) * v - .004, .015) for x, a, b in zip(X, dn, up)] for v in (0, 1)], (248, 246, 240), 'patch', closed=False)
        if o > .35:
            m.grid([[at(x * .62, a + (b - a) * (.05 + .22 * v * (1 - x * x)), .014) for x, a, b in zip(X, dn, up)] for v in (0, 1)], (206, 98, 96), 'patch', closed=False)
        m.line([at(x, y, .022) for x, y in zip(X, up)], .8)
        m.line([at(x, y, .022) for x, y in zip(X, dn)], .8)
    else:
        m.line([at(x, y, .022) for x, y in zip(X, up)], .95)
        if not s.get('lips'):
            m.line([h.at(sl + x * w * .42, my - .085 - .5 * c + .012 * x * x, .02) for x in np.linspace(-1, 1, 7)], .45, dark)
    ln = max(s.get('old', 0), .9 * min(1, max(0, c * 4)), .7 * min(1, o))
    if ln > .3:                                              # the lines from nose to mouth: age, a grin, a shout
        for sg in (1, -1):
            m.line([h.at(sg * x, y, .02) for x, y in ((.17, -.22), (.24, -.32), (.28 + .3 * max(0, w - .24), -.44))], .5, dark)
    if s.get('old') or f['brow'] > .8:
        for y in (.52, .62):
            m.line([h.at(x, y + .015 * math.sin(x * 9), .02) for x in np.linspace(-.3, .3, 9)], .42, dark)


def _hair(m, h, J, s):
    st, col = s['style'], s['hair']
    if st == 'bald':
        return
    A = np.linspace(-180, 180, 49)
    V, U = [], np.sin(np.linspace(0, 1, 15) * np.pi / 2)
    for a in A[:-1]:
        lo = _hairline(st, a)
        row = [h.pt(rad(a), lo + .015, -.02)]
        for u in U:
            y = lo + (1.05 - lo) * u
            th = .035 + .075 * min(1, u * 3)
            if st == 'quiff':
                th += .15 * max(0, math.cos(rad(a * .9))) ** 2 * math.sin(math.pi * min(1, u * .62 + .1)) * (1.3 if a > 0 else .75) * (1 - u ** 3)
            elif st == 'side':
                th += .07 * max(0, math.cos(rad(a - 35))) * math.sin(math.pi * min(1, u * .7)) * (1 - u ** 3)
            elif st == 'bob':
                th += .09 * (1 - u) * min(1, max(0, (abs(a) - 45) / 25)) + .03
            elif st in ('crop', 'wisps', 'beanie'):
                th *= .62
            elif st in ('pony', 'bun'):
                th *= .8
            row.append(h.pt(rad(a), y, th))
        V.append(row)
    V = np.transpose(np.array(V), (1, 0, 2))
    m.grid(V, col, 'hair')
    if st == 'beanie':                                        # a knitted hat pulled down over the hair: crown, then a turned-up band
        hc, az = s['hat'], np.linspace(-np.pi, np.pi, 44, endpoint=False)
        m.grid([[h.pt(a, y, .15 + .05 * math.sin(math.pi * min(1, (y - .4) / .7))) for a in az] for y in np.linspace(.42, 1.05, 11)] + [[h.pt(0, 1.05, .19) * 0 + np.mean([h.pt(a, 1.05, .19) for a in az], 0)] * 44], hc, 'lock')
        lo = lambda a: .36 - .16 * (1 - math.cos(a)) / 2
        m.grid([[h.pt(a, lo(a) + .30 * v, .15 + .09 * math.sin(math.pi * (.15 + .7 * v))) for a in az] for v in np.linspace(0, 1, 6)], dk(hc, .84), 'tail')
        for a in np.radians(np.arange(-170, 180, 20)):
            m.line([h.pt(a, lo(a) + .30 * v, .25) for v in (.12, .5, .88)], .45, dk(hc, .58))
    if st in ('quiff', 'side'):
        for a0, a1 in ((14, 46), (-6, 24), (-28, -2)):
            m.line([h.pt(rad(a0 + (a1 - a0) * u), .80 + .20 * u - .12 * u * u, .24 - .06 * u if st == 'quiff' else .19) for u in np.linspace(0, 1, 7)], .5, dk(col, .62))
    if st in ('pony', 'bun'):
        for a in (-150, -120, 120, 150):
            m.line([h.pt(rad(a * (1 - .0 * u)), -.2 + .9 * u, .10) for u in np.linspace(0, 1, 7)], .5, dk(col, .66))
    if st == 'bun':
        c = h.out(0, .55, -1.02)
        th = np.linspace(0, 2 * np.pi, 14, endpoint=False)
        r = .30 * h.k
        m.grid([[c + h.R @ np.array([math.cos(t) * math.sin(p), math.sin(t) * math.sin(p), -math.cos(p) * .8]) * r for t in th] for p in np.linspace(.05, math.pi - .05, 9)], col, 'lock')
    if st == 'pony':
        c = h.out(0, .52, -.90)
        m.tube([c, c - h.R[:, 2] * .07 * h.k * 1.6], np.array([.13, .13]) * h.k, s['top'], 'lock', 10)
    for x in (J.get('loose') or {}).get('ropes', []):
        pts = smooth_line(x['x'])
        u = np.linspace(0, 1, len(pts))
        r = np.interp(u, *x['prof']) * x['r']
        m.tube(pts, np.stack([r, r * .75], 1), x['col'], 'lock', 12)
        m.line(pts[2:-2] + h.R[:, 0] * 0, .01)


def smooth_line(x, n=3):
    p = np.vstack([2 * x[0] - x[1], x, 2 * x[-1] - x[-2]])
    out = []
    for i in range(1, len(p) - 2):
        a, b, c, d = p[i - 1:i + 3]
        for u in np.linspace(0, 1, n, endpoint=False):
            out.append(.5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (3 * b - a - 3 * c + d) * u ** 3))
    return np.array(out + [x[-1]])


# ------------------------------------------------------------------------------------------------ the whole person
TH = np.linspace(-np.pi, np.pi, 40, endpoint=False)
WEAR = {                                                 # the top's hem, how thick, how long the sleeves
    'tee': dict(hem=-.035, grow=.014, sleeve=.52, vneck=0), 'suit': dict(hem=.09, grow=.022, sleeve=1.0, vneck=1, skirt=.27, open=1), 'dress': dict(hem=.10, grow=.008, sleeve=.34, vneck=0, skirt=.50, flare=.11),
    'coat': dict(hem=.10, grow=.030, sleeve=1.0, vneck=1, skirt=.62, open=1, flare=.05), 'cardigan': dict(hem=-.05, grow=.02, sleeve=1.0, vneck=1), 'jumper': dict(hem=-.07, grow=.020, sleeve=1.0, vneck=0),
    'two_piece': dict(hem=.09, grow=.020, sleeve=1.0, vneck=1, skirt=.245, open=1, flare=.012), 'robe': dict(hem=-.05, grow=.020, sleeve=1.0, vneck=1, skirt=.80, open=1, gap=40, flare=.10, **{'from': .10}),
    'armour': dict(hem=-.062, grow=.022, sleeve=0, vneck=0), 'bomber': dict(hem=-.075, grow=.026, sleeve=1.0, vneck=0)}


def shapes(J, view=None):
    """The person's solid pieces. view: the way to the camera (the far arm and leg are drawn a shade darker)."""
    if J['s'].get('face'):
        import blocks_wear
        J['view'] = view
        return blocks_wear.dress(J, view)
    s, k, R = J['s'], J['k'], J['R']
    J['view'] = view
    W = WEAR[s['wear']]
    m = Mesh()
    top, legs, skin = s['top'], s['legs'], s['skin']
    far = {}
    for a, b in (('hip', 'leg'), ('sh', 'arm')):
        d = 0.0 if view is None else float((J[a + 'L'] - J[a + 'R']) @ view) / (np.linalg.norm(J[a + 'L'] - J[a + 'R']) + 1e-9)
        for sd in 'LR':
            far[b + sd] = 1 - .17 * min(1, max(0, -d * SG[sd] - .45) / .35)
    bare = s['wear'] == 'dress'
    # hips and legs
    m.grid([ring_pts(body_ring(J, y, .004 if not W.get('skirt') else -.016), TH) for y in YS[:12]], top if bare else legs, 'seat')
    lk = s['limb']
    for sd, sg in SG.items():
        H, Kn, A = J['hip' + sd], J['kn' + sd], J['an' + sd]
        c = dk(legs, far['leg' + sd])
        up = R[B['foot' + sd]][:, 1]
        end = A - up * (.02 if not bare else .03) * k
        path = bend(H + (J['P'] - H) * .10 + J['sq'][5][:, 1] * .01 * k, Kn, end, .055 * k)
        t = along(path)
        if bare:
            r = np.interp(t, [0, .2, .42, .5, .56, .70, .92, 1], [.088, .078, .058, .054, .052, .056, .036, .036])
        else:
            r = np.interp(t, [0, .12, .3, .46, .53, .62, .8, .93, 1], [.090, .092, .083, .069, .066, .066, .060, .056, .060])
        r = r * k * (.35 + .65 * lk) * (.7 + .3 * s['hips']) * (np.interp(t, [0, .3, .5], [.86, .92, 1]) if W.get('skirt') else 1)
        m.tube(path, r, c, ['groin' + sd if u < .13 else 'leg' + sd for u in t[:-1]], 22, cap=(True, False))
        _shoe(m, J, sd, dk(s['shoe'], far['leg' + sd]))
        if not bare:                                          # the outside seam, and folds behind a bent knee
            fr = R[B['thigh' + sd]]
            bendk = math.degrees(math.acos(float(np.clip(unit(Kn - H) @ unit(A - Kn), -1, 1))))
            if bendk > 35:
                bk = -unit(unit(A - Kn) - unit(Kn - H)) * -1.0
                q = unit(A - Kn) - unit(Kn - H)
                bk = unit(q)
                sdv = unit(np.cross(bk, unit(A - H)))
                for w_, l_ in ((1, .034), (-1, .034)):
                    m.line([Kn + bk * (.062 * lk) * k * .72 + sdv * w_ * .035 * k * u + (Kn - H) / np.linalg.norm(Kn - H) * (-.022 * k * u) for u in np.linspace(.4, 1.5, 5)], .55, dk(c, .55))
    # the top
    g, hem = W['grow'], W['hem']
    ys = np.r_[hem, [y for y in YS if hem + .008 < y < (.470 if s['wear'] == 'jumper' else .488)], .512 if W['vneck'] else .480 if s['wear'] == 'jumper' else .492]
    m.grid([ring_pts(body_ring(J, y, g + (.006 if y < hem + .03 and not W.get('skirt') else 0)), TH) for y in ys], top, 'top')
    for sd, sg in SG.items():
        S, E, Wr = J['sh' + sd], J['el' + sd], J['wr' + sd]
        c, cs = dk(top, far['arm' + sd]), dk(skin, .5 + .5 * far['arm' + sd])
        inn = J['at'](SHY - .015)
        S0 = S + unit(inn - S) * .03 * k
        fa = unit(Wr - E)
        path = bend(S0, E, Wr - fa * .012 * k, .042 * k)
        t = along(path)
        L = W['sleeve']
        ra = np.interp(t, [0, .15, .35, .5, .62, .85, 1], [.054, .056, .050, .045, .044, .034, .027]) * k * (.3 + .7 * lk)
        if L < 1:
            m.tube(path, ra, cs, 'arm' + sd, 18)
            n = max(3, int(np.searchsorted(t, L * .5)) + 1)
            m.tube(path[:n], ra[:n] + np.linspace(.009, .012, n) * k, c, ['pit' + sd if u < .13 else 'sleeve' + sd for u in t[:n - 1]], 20, cap=(True, False))
        else:
            rs = np.interp(t, [0, .15, .35, .5, .6, .85, 1], [.062, .066, .060, .056, .054, .047, .047]) * k * (.3 + .7 * lk) * (1.08 if s['wear'] == 'coat' else 1)
            m.tube(path, rs, c, ['pit' + sd if u < .16 else 'sleeve' + sd for u in t[:-1]], 20, cap=(True, False))
            cu = s.get('shirt', top)
            m.tube([Wr - fa * .035 * k, Wr + fa * .004 * k], np.array([.037, .037]) * k * (.4 + .6 * lk), cu if s['wear'] == 'suit' else c if s['wear'] == 'jumper' else cs, 'cuff' + sd, 14)
        be = math.degrees(math.acos(float(np.clip(unit(E - S) @ fa, -1, 1))))
        if be > 45 and L == 1:
            q = unit(fa - unit(E - S))
            sdv = unit(np.cross(q, unit(Wr - S)))
            for w_ in (1, -1):
                m.line([E + q * .045 * k + sdv * w_ * .032 * k * u - unit(E - S) * .02 * k * u for u in np.linspace(.3, 1.4, 5)], .5, dk(c, .6))
        _hand(m, J, sd, cs)
    # neck
    N, H = J['N'], J['H']
    Rh = R[B['head']]
    nr = .057 if s['sex'] == 'm' else .043
    nr = nr * k * (.6 + .4 * s['wide']) * (1 + 1.2 * s['belly'])
    if not W['vneck'] and s['wear'] != 'jumper':              # bare skin between the neckline and the neck
        m.grid([ring_pts(body_ring(J, y, g * max(0, 1 - (y - .484) / .03)), TH) for y in (.484, .492, .502, .512, .524, .54)], dk(skin, .97), 'neck')
    m.tube([J['at'](.46), J['at'](.525), H + Rh @ np.array([0, -.075, -.028]) * k, H + Rh @ np.array([0, -.03, -.03]) * k], np.array([nr * 1.05, nr, nr * .98, nr * .98]), dk(skin, .93), 'neck', 18)
    _clothes(m, J, s, W)
    n0 = len(m.st)
    _head(m, J)
    m.st[n0:] = [(a, -w, c) for a, w, c in m.st[n0:]]       # a face's lines shrink with the face (a small face never clogs)
    return _loose_sheets(m, J)


def _loose_sheets(m, J):
    for sh in (J.get('loose') or {}).get('sheets', []):
        V = sh['x']
        m.grid(V, sh['col'], 'tail', closed=sh['closed'], inner=sh.get('in') or dk(sh['col'], .62), uv=sh.get('uv'), tex=sh.get('tex', 0))
        for cidx in sh['lines']:
            m.line(V[:, cidx], .5, dk(sh['col'], .62))
        if not sh['closed']:
            m.line(V[:, 0], .9)
            m.line(V[:, -1], .9)
    return m


def blocks_wear_open(s):
    return s['wear'] == 'armour' or (s['wear'] == 'two_piece' and not s.get('tie'))


_FACES = {}


def face_of(s):
    """The person's traced head (built once)."""
    key = (s['face'], bool(s.get('masked')), tuple(sorted(s.get('tint', {}).items())))      # tint: the same head with other hair or skin colours (invented people only)
    if key not in _FACES:
        import blocks_face
        P = blocks_face.load(*key[:1], masked=key[1])
        P['col'] = {**P['col'], **s.get('tint', {})}
        _FACES[key] = blocks_face.Face(P)
    return _FACES[key]


HEAD_TALL = .335                                                       # an adult's head, crown to chin, metres at size 1: the seven people's size Sam picked ("Definitely 1", 23 Dec)


def broad(s):
    """How broad a build is beside the average of its sex (1): two parts shoulders and chest to one part waist and hips."""
    sh, wa, hi = (.166, 1.17, 1.10) if s['sex'] == 'f' else (.1966, 1.13, 1.06)
    return .65 * s['shx'] * s['wide'] / sh + .35 * (s['waist'] / wa + s['hips'] / hi) / 2


def head_unit(s):
    """How big a traced head is drawn: metres to one of its units. A person file's own 'unit' stands (the seven, The Patriot, children). A named build (blocks_shapes) gives none: its head
    is measured from the face it wears and grows with the body under it, so nobody broad has a tiny head (Sam, 23 Dec: "these people have tiny heads")."""
    if s.get('unit'):
        return s['unit']
    F = face_of(s)
    return HEAD_TALL * max(.98, broad(s) ** .45) / float(np.clip(F.y1 - F.y0, 325, 385))       # clip: a tall hat or a big head of hair does not shrink the face


FLIP = np.array([1.0, -1.0, 1.0])


def on_head(J, X):
    """Points of the traced head (its own units) out in the room."""
    return J['A'] + ((np.asarray(X, float) - (0, 130, -90)) * FLIP * J['u']) @ J['R'][B['head']].T


def _neck(J):
    """One skin from inside the jaw down into the collar: its top turns with the head, its foot with the chest, and it bends evenly between."""
    s, u = J['s'], J['u']
    F = face_of(s)
    n = F.P['neck']
    t = np.linspace(-np.pi, np.pi, 48, endpoint=False)
    sn, cs = np.sin(t), np.cos(t)
    # the jaw's own line, from the chin round to the nape, a little inside the head so that the head always covers it
    az = np.array([0, 20, 40, 62, 84, 104, 125, 150, 180.0])
    y1 = F.y1
    yj = np.array([y1 - 9, y1 - 14, y1 - 30, y1 - 62, 88, 62, 78, 92, 98.0])
    y = np.interp(np.abs(np.degrees(t)), az, yj)
    hw, ze, zb = F.hw(np.minimum(y, y1 - 4)), F.ze(np.minimum(y, y1 - 4)), F.zb(np.clip(y, F.y0, 112))
    front = np.abs(np.degrees(t)) < 90
    x = np.where(front, np.sign(sn) * np.minimum(hw * .95, np.abs(np.tan(np.clip(t, -1.5, 1.5))) * 110), sn * hw * .95)
    z = np.where(front, F.ze(np.minimum(y, y1 - 4)) + 2, ze - (ze - zb) * np.abs(cs) * .95)
    z = np.where(np.abs(np.degrees(t)) < 20, np.maximum(z, -20), z)
    jaw = np.stack([x, y, z], 1)
    rings = [on_head(J, jaw * (.7, 1, .8) - (0, 45, 20)), on_head(J, jaw)]
    if F.knit or not F.P.get('hair'):                         # wool, or a bald head, runs from the head on down the neck without a step
        b = np.clip((np.abs(np.degrees(t)) - 80) / 40, 0, 1)[:, None]
        ys_ = F.P.get('skull_to', 112) - (2 if F.knit else 6)                    # behind, exactly the head's own wool where the head stops
        w_, e_, z_, g_ = float(F.hw(ys_)), float(F.ze(ys_)), float(F.zb(ys_)), F.knit['thick'] if F.knit else 0.
        nape = np.stack([sn * w_ * (1 - .30 * np.abs(cs)) * (1 + g_ / max(w_, 30)), 0 * sn + ys_, e_ + (z_ - e_) * np.abs(cs) * (1 + g_ / 150)], 1)
        rings.append(on_head(J, jaw * (1 - b) + nape * b))
    # the neck itself
    foot = n['foot'] + 30                                         # its foot ends inside the chest, out of sight
    Rh, Rc = J['R'][B['head']], J['sq'][-3]
    top = y1 - 22
    ys = np.linspace(top, foot, 9)
    c0, c1 = on_head(J, (0, top - 8, (n['front'] + n['back']) / 2)), J['at'](COLLAR - (foot - 214) * u / J['k'])
    tan0, tan1 = -Rh[:, 1], -Rc[:, 1]
    L = np.linalg.norm(c1 - c0)
    for i, yy in enumerate(ys):
        v = i / (len(ys) - 1)
        w = v * v * (3 - 2 * v)
        R = ortho(Rh * (1 - w) + Rc * w)
        h = ((2 * v ** 3 - 3 * v ** 2 + 1) * c0 + (v ** 3 - 2 * v ** 2 + v) * L * tan0 + (3 * v ** 2 - 2 * v ** 3) * c1 + (v ** 3 - v ** 2) * L * tan1)
        wd = n['w'] * (1 + n.get('flare', .12) * w + .04 * (1 - w)) * u
        dp = (n['front'] - n['back']) / 2 * u
        rings.append(h + np.outer(sn * wd, R[:, 0]) + np.outer(cs * dp, R[:, 2]))
    return np.array(rings)


def _lay_head(cam, J, zb, ib, cb, pid, line):
    """The traced head laid into the picture at its true depth, so hands, props and collars pass in front of it or behind it."""
    F, u, A = face_of(J['s']), J['u'], J['A']
    d = A - cam.at
    M = cam.M @ between(cam.M[2], d).T
    turn = lambda R: (M @ R) * np.outer((1, -1, -1), FLIP)
    px, py, z = cam.pts(A)
    dist = float(np.linalg.norm(d))
    scale = u * cam.foc / z
    Q = _neck(J)
    Q = ((Q - A) @ (M * np.array([[1.], [-1.], [-1.]])).T) / u + np.array([0, 130, -90.0])     # the neck as the head's painter sees it
    im, near, box = F.layer(turn(J['R'][B['head']]), scale, {**acting(J['s'], J['F']['face']), **J['F'].get('ex', {})}, turn(J['sq'][-3]), line, (px, py), Q)
    x0, y0 = int(round(px + (box[0] - 0) * scale)), int(round(py + (box[1] - 130) * scale))
    h, w = im.shape[:2]
    a0, b0, a1, b1 = max(0, x0), max(0, y0), min(cam.W, x0 + w), min(cam.H, y0 + h)
    if a1 <= a0 or b1 <= b0:
        return
    hairy = F.hairy[b0 - y0:b1 - y0, a0 - x0:a1 - x0]
    im, near = im[b0 - y0:b1 - y0, a0 - x0:a1 - x0], near[b0 - y0:b1 - y0, a0 - x0:a1 - x0]
    Z = np.where(near > -9000, z - (near + 90) * u, 1e9).astype(np.float32)
    if F.P.get('hair') and F.shells[0]['ys'][-1] > F.y1 + 20:    # long hair lies on the shoulders, never in them
        low = np.clip((np.arange(len(Z)) / scale + (y0 - 0) * 0 + box[1] + (b0 - y0) / scale - F.y1) / 25, 0, 1)[:, None]
        Z = Z - (low * .075 * J['k'] * hairy).astype(np.float32)
    zr, ir, cr = zb[b0:b1, a0:a1], ib[b0:b1, a0:a1], cb[b0:b1, a0:a1]
    al = im[..., 3].astype(np.float32) / 255
    on = (Z < zr) & (al > 0)
    k = (al * on)[..., None]
    cr[:] = np.round(cr * (1 - k) + im[..., :3] * k).astype(np.uint8)
    hard = on & (al > .5)
    zr[hard], ir[hard] = Z[hard], pid


def _clothes(m, J, s, W):
    """What is drawn on the clothes: necklines, shirt front, lapels, tie, seams, belt, pockets."""
    k, g, top = J['k'], W['grow'], s['top']
    seam = dk(top, .66)
    fr = lambda l=.004: (lambda x, y: on_body(J, x, y, g + l))
    bk = lambda x, y: on_body(J, x, y, g + .004, True)
    if s['wear'] in ('tee', 'dress'):
        n = .070 if s['sex'] == 'm' else .066
        d = .055 if s['wear'] == 'tee' else .085
        yy = np.linspace(-1, 1, 15)
        # the neckline: skin above it, a line along it
        lo = lambda x: .492 - d * (1 - (x / n) ** 2) ** .8 if abs(x) < n else .492
        xs = np.linspace(-n, n, 15)
        m.grid([[on_body(J, x, lo(x) + (.494 - lo(x)) * v, g + .003) for x in xs] for v in np.linspace(0, 1, 5)], dk(s['skin'], .97), 'neck', closed=False)
        m.line([on_body(J, x, lo(x), g + .006) for x in xs], .8)
    if s['wear'] == 'jumper':                                 # a ribbed crew neck, a rib at the hem
        nk = (.060 if s['sex'] == 'm' else .047) * k * (.6 + .4 * s['wide']) * (1 + 1.2 * s['belly'])
        up = J['sq'][-3]
        cr = lambda y, r: J['at'](y) + r * nk * (np.outer(np.sin(TH), up[:, 0]) + np.outer(np.cos(TH), up[:, 2]))
        m.grid([ring_pts(body_ring(J, .474, g + .006), TH)] + [cr(y, r) for y, r in ((.494, 1.52), (.508, 1.34), (.522, 1.22), (.532, 1.14))], dk(top, .92), 'collar')
        rg = body_ring(J, W['hem'] + .035, g + .004)
        r0 = ring_pts(rg, np.linspace(-np.pi, np.pi, 33))
        m.line(r0, .5, seam)
        for sd in 'LR':
            m.line([J['wr' + sd] - unit(J['wr' + sd] - J['el' + sd]) * .045 * k + J['R'][B['farm' + sd]] @ np.array([0, math.cos(t), math.sin(t)]) * .047 * k * (.4 + .6 * s['limb']) for t in np.linspace(0, 2 * np.pi, 14)], .5, seam)
    if W['vneck']:
        sh = s.get('shirt', (240, 238, 232))
        bot = {'suit': .20, 'coat': .30, 'cardigan': .22}[s['wear']]
        half = lambda y: .064 * max(0.0, (y - bot) / (.515 - bot)) ** .8 + .001
        ys = np.linspace(bot, .53, 13)
        strip(m, fr(.004), ys, lambda y: -half(y), half, sh, 'collar')
        nk = .060 if s['sex'] == 'm' else .047                # the shirt's collar band, round the neck
        up = J['sq'][-3][:, 1]
        c0, wd_ = J['at'](.50), nk * k * (.6 + .4 * s['wide']) * (1 + 1.2 * s['belly'])
        m.tube([c0 + up * v * k - J['sq'][-3][:, 2] * v * .3 * k for v in (-.012, .0, .014, .026)], np.array([1.25, 1.18, 1.12, 1.08]) * wd_, sh, 'collar', 22, cap=(False, False))
        if s.get('tie'):
            wd = lambda y: .010 + .017 * (1 - min(1, abs(y - .27) / .17)) if y < .455 else .017
            strip(m, fr(.010), np.linspace(bot, .485, 12), lambda y: -min(half(y), wd(y)), lambda y: min(half(y), wd(y)), s['tie'], n=5)
            m.line([fr(.012)(x, .462) for x in (-.013, 0, .013)], .6, dk(s['tie'], .55))
        else:
            m.line([fr(.01)(0, y) for y in np.linspace(bot + .03, .50, 6)], .5, dk(sh, .6))
        for sg in (1, -1):
            m.line([fr(.008)(sg * half(y), y) for y in ys], .95)
            if s['wear'] != 'cardigan':                     # lapels
                lw = .052 if s['wear'] == 'suit' else .066
                L = [(half(bot) * sg, bot), (sg * (half(.40) + lw * .92), .385), (sg * (half(.42) + lw), .412), (sg * (half(.43) + lw * .55), .422), (sg * (half(.46) + lw * .75), .452), (sg * .066, .515)]
                m.line([fr(.007)(*p) for p in L], .75)
            # the shirt collar's points
            m.line([fr(.012)(sg * x, y) for x, y in ((.006, .492), (.034, .458), (.050, .478), (.056, .515))], .6, dk(sh, .5))
        m.line([fr(.007)(.0, y) for y in np.linspace(W['hem'], bot, 6)], .95)
        if s['wear'] == 'cardigan':
            for y in (.02, .09, .16):
                p = fr(.010)(-.012, y)
                m.line([p, p + J['R'][B['chest']][:, 0] * .002], 1.6, dk(top, .5))
        else:
            for y in ((bot - .025,) if s['wear'] == 'suit' else (bot - .03, bot - .11)):
                p = fr(.010)(-.014, y)
                m.line([p, p + J['R'][B['chest']][:, 0] * .003], 2.0, dk(top, .45))
        m.line([bk(0, y) for y in np.linspace(W['hem'], .47, 10)], .5, seam)
    if s['wear'] == 'suit':
        m.line([fr(.007)(x, .355 + .02 * (x - .07)) for x in (.075, .115)], .6, seam)
    if s['wear'] == 'tee':
        lc = dk(s['legs'], .62)                               # jeans: back pockets
        for sg in (1, -1):
            q = [on_body(J, sg * x, y, .008, True) for x, y in ((.035, -.02), (.038, -.075), (.07, -.09), (.10, -.07), (.105, -.018))]
            m.line(q, .5, lc)


# ------------------------------------------------------------------------------------------------ cloth and hair
RODS = [('hipL', 'hipR', .122), ('hipL', 'knL', .094), ('hipR', 'knR', .094), ('knL', 'anL', .060), ('knR', 'anR', .060), ('spine0', 'spine1', .115), ('spine1', 'spine2', .125),
        ('H-', 'H+', .118), ('shL', 'elL', .050), ('shR', 'elR', .050), ('elL', 'wrL', .042), ('elR', 'wrR', .042), ('shL', 'shR', .085)]


def rods(J):
    """The body as rounded rods (from, to, radius)."""
    s, k = J['s'], J['k']
    J = dict(J, spine0=J['at'](.03), spine1=J['at'](.18), spine2=J['at'](.38))
    up = J['R'][B['head']]
    if s.get('face'):
        J['H-'], J['H+'] = on_head(J, (0, 78, -88)), on_head(J, (0, -82, -92))
    else:
        J['H-'], J['H+'] = J['H'] + up @ np.array([0, -.04, -.012]) * k, J['H'] + up @ np.array([0, .045, -.012]) * k
    out = []
    for a, b, r in RODS:
        q = s['limb'] if a[:2] in ('sh', 'el', 'kn') or b[:2] == 'kn' else s['waist'] if a == 'spine0' else s['hips'] if a == 'hipL' else s['head'] if a == 'H-' else s['wide']
        f = np.zeros(3)
        if a.startswith('spine'):                         # a round rod inside an oval trunk sits a little forward or back
            r = r * .92
        if a == 'H-' and s.get('face'):
            out.append((J[a], J[b], 118 * J['u']))
            continue
        out.append((J[a] + f, J[b] + f, r * k * (.35 + .65 * q)))
    return out


class Loose:
    """A person's skirt, coat tails and ponytail, stepped through time: step(J, t) -> what shapes() draws."""
    def __init__(self, who, floor=0.0):
        self.s = CAST[who] if isinstance(who, str) else who
        self.floor, self.x, self.t = floor, None, None

    def _pins(self, J):
        s, k = self.s, J['k']
        W = WEAR[s['wear']]
        out = []
        if W.get('skirt'):
            for i in (0, 1):
                out.append(ring_pts(body_ring(J, W.get('from', W['hem']) + .012 - .03 * i, W['grow'] + .004 + .006 * i), self.th))
        if s.get('cape'):
            out += list(self._cape(J))
        if s['style'] == 'pony':
            h = Head(J)
            out.append(np.array([h.out(0, .52, -.98), h.out(0, .50, -1.16)]))
        return np.vstack(out) if out else np.zeros((0, 3))

    def _cape(self, J):
        g = WEAR[self.s['wear']]['grow']
        return [ring_pts(body_ring(J, .447, g + .012), self.tc), ring_pts(body_ring(J, .405, g + .024), self.tc)]

    def start(self, J):
        s, k = self.s, J['k']
        W = WEAR[s['wear']]
        self.items, X, pin, lk, rest, soft, skip, fall = [], [], [], [], [], [], [], []
        n0 = 0
        self.th = np.zeros(0)
        if W.get('skirt'):
            nc, op = 28, W.get('open')
            gp = W.get('gap', 3)
            self.th = np.linspace(rad(gp), rad(360 - gp), nc) if op else np.linspace(0, 2 * np.pi, nc, endpoint=False)
            nr = max(5, int(W['skirt'] / .055))
            step = W['skirt'] / (nr - 1)
            rows = []
            fl = W.get('flare', .02)
            for i in range(nr):
                u = max(0, i - 1) / (nr - 2)
                if i < 2:
                    rows.append(ring_pts(body_ring(J, W.get('from', W['hem']) + .012 - .03 * i, W['grow'] + .004 + .006 * i), self.th))
                else:
                    hm = W.get('from', W['hem'])
                    y = max(-.02, hm - .02 - step * (i - 1))
                    c, ax, az, w, f, b = body_ring(J, y, W['grow'] + .010 + fl * u)
                    down = min(0, (hm - .02 - step * (i - 1)) + .02)
                    rows.append(ring_pts((c + J['sq'][5][:, 1] * down * k, ax, az, w, f, b), self.th, .95))
            V = np.array(rows)
            idx = np.arange(nr * nc).reshape(nr, nc) + n0
            X.append(V.reshape(-1, 3))
            pin += [1] * (2 * nc) + [0] * ((nr - 2) * nc)
            def link(a, b, so):
                a, b = np.ravel(a), np.ravel(b)
                P = V.reshape(-1, 3)
                for p, q in zip(a, b):
                    lk.append((p, q))
                    rest.append(np.linalg.norm(P[p - n0] - P[q - n0]))
                    soft.append(so)
            link(idx[:-1], idx[1:], 1.0)
            if op:
                link(idx[:, :-1], idx[:, 1:], .8)
                link(idx[:, :-2], idx[:, 2:], .12)
                link(idx[:-1, :-1], idx[1:, 1:], .25)
            else:
                link(idx, np.roll(idx, -1, 1), .8)
                link(idx, np.roll(idx, -2, 1), .15)
                link(idx[:-1], np.roll(idx, -1, 1)[1:], .25)
            link(idx[:-2], idx[2:], .10 if s['wear'] == 'dress' else .3)
            fall += [0.0 if i < 2 else (.62 if s['wear'] == 'dress' else .5) * step * (i - 1) * k for i in range(nr) for _ in range(nc)]
            skip += [0b1111100000000] * (nr * nc)              # a skirt ignores the arms and head
            hm = W.get('from', W['hem'])
            self.items.append(('sheet', n0, nr, nc, not op, s.get('robe', s['top']), ([] if s.get('face') else [nc // 2]) if op else [2, 9, 17, 24], self.th, [hm + .012 - .03 * i if i < 2 else hm - .02 - step * (i - 1) for i in range(nr)]))
            n0 += nr * nc
        if s.get('cape'):                                     # hung from the back of the shoulders to the calves
            nc, nr, drop = 24, 17, 1.12
            self.tc = np.linspace(rad(93), rad(267), nc)
            step = drop / (nr - 2)
            back = -J['sq'][-3][:, 2]
            rows = list(self._cape(J))
            for i in range(2, nr):
                u = (i - 1) / (nr - 2)
                rows.append(rows[1] + (rows[1] - rows[1].mean(0)) * .30 * u + np.array([0, -step * (i - 1), 0]) * k + back * (.05 + .10 * u) * k)
            V = np.array(rows)
            idx = np.arange(nr * nc).reshape(nr, nc) + n0
            X.append(V.reshape(-1, 3))
            pin += [1] * (2 * nc) + [0] * ((nr - 2) * nc)
            P = V.reshape(-1, 3)
            for a, b, so in ((idx[:-1], idx[1:], 1.0), (idx[:, :-1], idx[:, 1:], .7), (idx[:, :-2], idx[:, 2:], .1), (idx[:-1, :-1], idx[1:, 1:], .2), (idx[:-2], idx[2:], .2)):
                for p, q in zip(np.ravel(a), np.ravel(b)):
                    lk.append((p, q))
                    rest.append(np.linalg.norm(P[p - n0] - P[q - n0]))
                    soft.append(so)
            fall += [0.0] * (2 * nc) + [.012] * ((nr - 2) * nc)     # and never comes round in front of him (_hang)
            skip += [0b0111110000000] * (nr * nc)
            self.items.append(('sheet', n0, nr, nc, False, s['cape'], [5, 9, 14, 18], None, None))
            n0 += nr * nc
        if s['style'] == 'pony':
            n, L = 9, .30 * k
            p = self._pins(J)[-2:]
            d = unit(np.array([0, -1, 0]) + (p[1] - p[0]) * 6)
            P = np.vstack([p, [p[1] + d * L * (i + 1) / (n - 2) for i in range(n - 2)]])
            X.append(P)
            pin += [1, 1] + [0] * (n - 2)
            for i in range(n - 1):
                lk.append((n0 + i, n0 + i + 1))
                rest.append(np.linalg.norm(P[i + 1] - P[i]))
                soft.append(1.0)
            for i in range(n - 2):
                lk.append((n0 + i, n0 + i + 2))
                rest.append(np.linalg.norm(P[i + 1] - P[i]) + np.linalg.norm(P[i + 2] - P[i + 1]))
                soft.append(.10)
            skip += [0b0000000000111] * n
            fall += [0.0] * n
            self.items.append(('rope', n0, n, s['hair'], .052 * k * s['head']))
            n0 += n
        self.n = n0
        if not n0:
            return
        self.x = np.vstack(X).astype(np.float64).copy()
        self.o = self.x.copy()
        self.pin, self.lk = np.array(pin, np.int32), np.array(lk, np.int32)
        self.rest, self.soft, self.skip = np.array(rest, np.float64), np.array(soft, np.float64), np.array(skip, np.int32)
        self.fall = np.array(fall, np.float64)

    def _back(self, J):
        """The trunk as it is really drawn, its oval back and flanks with the clothes on, for a cape to lie on: nothing pokes through when he bends."""
        g = WEAR[self.s['wear']]['grow'] + .006
        C = []
        for y in (-.055, .06, .17, .28, .40):
            c, ax, az, w, _, b = body_ring(J, y, g)
            r = min(b, w * .6)
            C.append([(c + ax * x * (w - r) - az * (b - r), r) for x in (-1, 0, 1)])
        return [(p[i][0], q[i][0], (p[i][1] + q[i][1]) / 2) for p, q in zip(C, C[1:]) for i in range(3)]

    def _hang(self, J):
        W = WEAR[self.s['wear']]
        if self.s.get('cape'):                                # the plane a cape stays behind: through the spine, facing the way the hips and chest do
            f = unit(J['R'][B['chest']][:, 2] + J['R'][B['pelvis']][:, 2])
            return np.r_[J['at'](.25), unit(f * [1, .35, 1])].astype(np.float64)
        return np.r_[J['at'](W.get('from', W['hem']) - .02), J['sq'][5][:, 1]].astype(np.float64)

    def _full(self, J):
        """The pinned points' places, in the full list."""
        P = np.zeros((self.n, 3))
        P[self.pin == 1] = self._pins(J)
        return P

    def step(self, J, t):
        caps = np.array([np.r_[a, b, r] for a, b, r in rods(J) + (self._back(J) if self.s.get('cape') else [])])
        if self.t is None:
            self.start(J)
            self.t = t
            if self.n:
                self.p0, self.c0, self.h0 = self._full(J), caps, self._hang(J)
                self._run(self.p0, caps, .8, self.h0)
        elif t > self.t and self.n:
            self._run(self._full(J), caps, t - self.t, self._hang(J))
        self.t = t
        J['loose'] = self.out()
        return J['loose']

    def _run(self, p1, c1, T, h1):
        n = max(1, int(round(T * 300)))
        _L.cloth(self.n, _c(self.x), _c(self.o), _c(self.pin), _c(self.p0), _c(p1), len(self.lk), _c(self.lk), _c(self.rest), _c(self.soft), len(c1), _c(self.c0), _c(c1), n, _d(T / n), _d(4.0), _d(9.81),
                 _d(self.floor), _d(.010), 6, _c(self.skip), _c(self.fall), _c(self.h0), _c(h1))
        self.p0, self.c0, self.h0 = p1, c1, h1

    def out(self):
        d = dict(sheets=[], ropes=[])
        for it in self.items if self.n else []:
            if it[0] == 'sheet':
                _, a, nr, nc, cl, col, ln, th, ys = it
                d['sheets'].append(dict(x=self.x[a:a + nr * nc].reshape(nr, nc, 3).copy(), closed=cl, col=col, lines=ln, th=th, ys=ys))
            else:
                _, a, n, col, r = it
                d['ropes'].append(dict(x=self.x[a:a + n].copy(), col=col, r=r, prof=([0, .12, .3, .6, .85, 1], [.62, .85, 1, .9, .55, .12])))
        return d


# ------------------------------------------------------------------------------------------------ the picture
class Cam:
    """at: where it stands; to: what it looks at; lens: how tall the picture is, in metres, at `to`."""
    def __init__(self, at, to, tall, size, ss=2):
        self.at, self.to, self.w, self.h, self.ss = np.asarray(at, float), np.asarray(to, float), size[0], size[1], ss
        z = unit(self.to - self.at)
        x = unit(np.cross(z, (0, 1.0, 0)))
        self.M = np.stack([x, np.cross(x, z), z])
        self.d = float(np.linalg.norm(self.to - self.at))
        self.foc = self.d * size[1] / tall * ss
        self.W, self.H = size[0] * ss, size[1] * ss

    def pts(self, P):
        q = (np.asarray(P, float) - self.at) @ self.M.T
        z = np.maximum(q[..., 2], .05)
        return np.stack([self.W / 2 + self.foc * q[..., 0] / z, self.H / 2 - self.foc * q[..., 1] / z, z], -1)

    @classmethod
    def round(cls, to, yaw, tall, size, away=6.0, up=.12, ss=2):
        """Looking at `to` from yaw degrees round to the person's left side (0: the front), `up` of the way higher."""
        to = np.asarray(to, float)
        return cls(to + np.array([math.sin(rad(yaw)) * away, up * away, math.cos(rad(yaw)) * away]), to, tall, size, ss)


def told(who, face, body, solid):
    """Rule 38 (flat 2D, front on): the film's checks, when they are running, are told who was drawn, how far their face and body are off the lens
    (degrees), and whether it was this solid body. Without this the checks never saw the kit's people (Sam, 23 Dec)."""
    p = sys.modules.get('posecheck')
    if p is not None:
        p.kit_person(who if isinstance(who, str) else who.get('name', 'someone'), float(face), float(body), solid)


def draw(cam, people, bg=(226, 220, 208), props=(), line=1.0, floor=None, shadow=True):
    """Everyone in one picture (RGB, at cam.ss times the size). people: joints from joints() (with J['loose']); props:
    Mesh objects. bg: a colour or a picture that size. floor: (colour, y) a flat floor with a horizon."""
    for J in people:
        d = cam.at - J['P']
        c = math.degrees(math.atan2(d[0], d[2])) if np.hypot(d[0], d[2]) > 1e-6 else 0.
        a = [(math.degrees(math.atan2(-J['R'][B[b]][2, 0], J['R'][B[b]][0, 0])) - c + 180) % 360 - 180 for b in ('head', 'chest')]
        told(J['who'], a[0], a[1], True)
    import flat2d                                          # Statement Three: solids never reach a film or Sam unseen
    flat2d.drawn(len(people), any(p['s'].get('fingers') for p in people if isinstance(p, dict) and 's' in p))
    W, H = cam.W, cam.H
    zb = np.full((H, W), 1e9, np.float32)
    ib = np.zeros((H, W), np.int32)
    cb = np.empty((H, W, 3), np.uint8)
    cb[:] = bg
    if floor:
        far = cam.pts(cam.at + np.array([cam.M[2][0], 0, cam.M[2][2]]) * 60 - np.array([0, cam.at[1] - floor[1], 0]))
        cb[int(np.clip(far[1], 0, H)):] = floor[0]
    n = NP * (len(people) + len(props)) + 1
    grp, chn, jmp, own = np.zeros(n, np.int32), np.zeros(n, np.int32), np.ones(n, np.float32), np.zeros(n, np.float32)
    marks = []
    view = unit(cam.at - cam.to)
    pics = []
    for i, p in enumerate(list(people) + list(props)):
        m = p if isinstance(p, Mesh) else shapes(p, view)
        if not isinstance(p, Mesh) and p.get('warp'):          # a stretched drawing (blocks_extras)
            p['warp'](m)
        base = i * NP
        S = cam.pts(np.concatenate(m.P))
        S[..., 2] -= getattr(m, 'near', 0.)                    # a held prop is laid over the hand that holds it
        C = np.concatenate(m.C)
        A = (S[:, 1, 0] - S[:, 0, 0]) * (S[:, 2, 1] - S[:, 0, 1]) - (S[:, 2, 0] - S[:, 0, 0]) * (S[:, 1, 1] - S[:, 0, 1])
        col = np.where((A > 0)[:, None], C[:, :3], C[:, 3:]).astype(np.uint8)
        if shadow and not isinstance(p, Mesh) and floor:
            _shadow(cam, p, cb, floor)
        S32, part = S.reshape(-1, 9).astype(np.float32), np.array(m.part, np.int32) + base
        uv = None
        if m.tex:
            if not pics:
                ub, vb = np.full((H, W), -1, np.float32), np.zeros((H, W), np.float32)
            uv = np.concatenate(m.uv)
            uv[..., 0] = np.where(uv[..., 0] < 0, -1, uv[..., 0] + 4096 * len(pics))
            pics += m.tex
        if uv is None and pics:
            uv = np.full((len(S32), 3, 2), -1, np.float32)
        if uv is None:
            _L.raster(len(S32), _c(S32), _c(np.ascontiguousarray(col)), _c(part), W, H, _c(zb), _c(ib), _c(cb), None, None, None)
        else:
            uv = np.ascontiguousarray(uv.reshape(-1, 6).astype(np.float32))
            _L.raster(len(S32), _c(S32), _c(np.ascontiguousarray(col)), _c(part), W, H, _c(zb), _c(ib), _c(cb), _c(uv), _c(ub), _c(vb))
        for nm, j in PID.items():
            grp[base + j], chn[base + j], jmp[base + j], own[base + j] = base + GROUP[nm] if GROUP[nm] >= 0 else -1, base + CHAIN[nm], JUMP[nm], OWN[nm]
        marks += [(cam.pts(a) - [0, 0, getattr(m, 'near', 0.)], w, c) for a, w, c in m.st]
    if pics:                                                 # what is painted on the cloth
        _painted(pics, ub, vb, cb)
    ppm = cam.foc / cam.d                                    # pixels a metre: the line keeps to the figure's size, within limits
    traced = any(not isinstance(p, Mesh) and p['s'].get('face') for p in people)
    r = float(np.clip(.0052 * ppm, .9 * cam.ss, 2.1 * cam.ss)) * line if not traced else float(np.clip(.00115 * ppm, .62 * cam.ss, 2.0 * cam.ss)) * line      # the house's thin even line
    for i, p in enumerate(people):
        if not isinstance(p, Mesh) and p['s'].get('face'):
            _lay_head(cam, p, zb, ib, cb, i * NP + PID['face' if blocks_wear_open(p['s']) else 'faceC'], 2 * r)
    inner = np.ones(n, np.float32)                           # a small hand keeps its outline but not a line round every finger
    thin = float(np.clip(.0040 * ppm / r, .0, 1))
    for nm, j in PID.items():
        if nm[0] == 'h' and nm[1:2].isdigit():
            inner[j::NP] = thin if thin > .30 else 0
            own[j::NP] = 1 if traced else np.where(own[j::NP] > 0, float(np.clip(.0062 * ppm / r, .50, OWN[nm])), 0)
    if marks:
        P = np.concatenate([a for a, _, _ in marks]).astype(np.float32)
        brk = np.concatenate([np.r_[1, np.zeros(len(a) - 1)] for a, _, _ in marks]).astype(np.uint8)
        rr = np.concatenate([np.full(len(a), max(.45 * cam.ss, w * r * .8) if w > 0 else max(.28 * cam.ss, -w * min(r * .8, .0062 * ppm))) for a, w, _ in marks]).astype(np.float32)
        cc = np.concatenate([np.tile(np.array(c[:3], np.uint8), (len(a), 1)) for a, _, c in marks])
        _L.strokes(len(P), _c(P), _c(brk), _c(rr), _c(cc), _f(.012), W, H, _c(zb), _c(ib), _c(cb))
    ys, xs = np.nonzero(ib)
    if len(ys):
        x0, x1, y0, y1 = max(0, xs.min() - 8), min(W, xs.max() + 9), max(0, ys.min() - 8), min(H, ys.max() + 9)
        _L.ink(W, H, int(x0), int(y0), int(x1), int(y1), _c(zb), _c(ib), _c(cb), _c(grp), _c(chn), _c(jmp), _c(own), _c(inner), _f(r), _f(r * (.72 if not traced else .9)), _c(np.array(INK, np.uint8)))
    draw.ids, draw.depth = ib, zb
    return cb


def _painted(pics, ub, vb, cb):
    import cv2
    ys, xs = np.nonzero(ub >= 0)
    if not len(ys):
        return
    u, v = ub[ys, xs], vb[ys, xs]
    t = (u / 4096).astype(int)
    for i in np.unique(t):
        k = t == i
        n = int(k.sum())
        w = 4096
        q = np.zeros((2, (n + w - 1) // w * w), np.float32)
        q[0, :n], q[1, :n] = u[k] - 4096 * i, v[k]
        o = cv2.remap(pics[i], q[0].reshape(-1, w), q[1].reshape(-1, w), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE).reshape(-1, 3)[:n]
        cb[ys[k], xs[k]] = o


def _shadow(cam, J, cb, floor):
    """One soft flat shadow on the floor: under everything near it, smaller and fainter as the person leaves the ground."""
    import cv2
    y = floor[1] + .002
    P = []
    low = min(min(a[1], b[1]) - r for a, b, r in rods(J))
    low = min(low, *(J[n + sd][1] for n in ('heel', 'ball') for sd in 'LR'))
    up = max(0.0, low - y)
    th = np.linspace(0, 2 * np.pi, 14)
    ring = lambda p, q: [(p[0] + math.cos(t) * q, y, p[2] + math.sin(t) * q) for t in th]
    for a, b, r in rods(J):
        for u in (0, .5, 1):
            p = a + (b - a) * u
            if p[1] - r - low < .30:
                P += ring(p, r * 1.25)
    for sd in 'LR':
        for n in ('heel', 'ball'):
            if J[n + sd][1] - low < .22:
                P += ring(J[n + sd], .075)
    P += ring(J['P'], .16)
    S = cam.pts(np.array(P))
    if (S[:, 2] < .3).any():
        return
    c = S[:, :2].mean(0)
    k = 1 / (1 + up * 1.2)
    h = cv2.convexHull(((S[:, :2] - c) * k + c).astype(np.float32)).astype(np.int32)
    m = np.zeros(cb.shape[:2], np.uint8)
    cv2.fillConvexPoly(m, h, 255)
    hit = m > 0
    cb[hit] = (cb[hit] * (1 - .20 * k)).astype(np.uint8)


def small(cb, ss=2):
    from PIL import Image
    im = Image.fromarray(cb)
    return im.resize((im.width // ss, im.height // ss), Image.BOX) if ss > 1 else im


def paper(im):
    """The house look: laid on paper (the shared tool, unchanged)."""
    import house_look
    return house_look.apply(im)


def turnsheet(out, whos, F=None, yaws=(0, 45, 90, 135, 180, 225, 270, 315), size=(230, 480)):
    from PIL import Image
    im = Image.new('RGB', (size[0] * len(yaws), size[1] * len(whos)))
    for r, w in enumerate(whos):
        J = joints(w, F or frame())
        dy = min(J['ballL'][1], J['ballR'][1], J['heelL'][1], J['heelR'][1])
        f = dict(J['F'], root=J['P'] - [0, dy, 0])
        J = joints(w, f)
        Loose(w).step(J, 0)
        for c, y in enumerate(yaws):
            cam = Cam.round((0, .93, 0), y, 2.15, size)
            im.paste(small(draw(cam, [J], floor=((200, 192, 178), 0.))), (c * size[0], r * size[1]))
    im.save(out, quality=90)


if __name__ == '__main__':
    if sys.argv[1:2] == ['turn']:
        turnsheet(sys.argv[2], sys.argv[3:] or ['tom', 'nell'])
    else:
        print(__doc__)
