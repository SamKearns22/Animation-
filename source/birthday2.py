#!/usr/bin/env python3
"""MAP  birthday2: "Dance Losers, It's My Birthday", made again (Sam, 22 Dec 2026; the job: notes/birthday2-prompt.md).

One wide shot (Shocking Behaviour's office, its own dance lens). The four are source/dancer.py bodies danced by
source/dance_moves.py; the old film (source/birthday.py) is only read, never changed.
  the clock ....... BEAT .448, B0 .12; bars start on beats 3 mod 4; booms 19 23 27, strikes 31 32 33, held breath 34, the
                    DROP 35; the hit and the music's cut on beat 64 (drawing 691 of 24 a second)
  SPOTS, ROUTINE .. who stands where on each beat; the moves in eights
  CAUSE ........... the light string, his foot, the tree, the run; FALLS: the hit and the heap, in numbers
  STAFF ........... six of them, clapping and whooping, then frozen
  picture ......... the room, the lights, the people, the neon

    python3 source/birthday2.py sheet OUT.jpg T T T ...     stills (film seconds)
    python3 source/birthday2.py numbers                     the promises, measured
    python3 source/birthday2.py final OUT.mp4 [--small]     the whole film (--small: the animatic)
"""
import hashlib
import json
import math
import os
import pickle
import sys
import tempfile

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import birthday as OLD                          # noqa: E402  (first: it settles the kits' import order)
import cv2                                      # noqa: E402
import dance_moves as M                         # noqa: E402
import dancer as D                              # noqa: E402
import shocking as S                            # noqa: E402
import shocking_cast as SC                      # noqa: E402
import body                                     # noqa: E402
import film_engine as E                         # noqa: E402
import cover as COVER                           # noqa: E402
import mossad_audio as MA                       # noqa: E402
from PIL import Image, ImageDraw                # noqa: E402

NAME, FPS, SR = 'birthday2', 24, MA.SR
BEAT, B0, START, CUT, DUR = OLD.BEAT, OLD.B0, OLD.START, OLD.CUT, OLD.DUR
CAM = OLD.CAM
HIT = round(CUT * FPS) / FPS                     # the drawing on which Jenrick reaches Farage: the music dies on it
FOUR = ('farage', 'jenrick', 'braverman', 'tice')
ZREF, U = 3.2, D.U


def bt(n):
    return B0 + n * BEAT


# ================================================================================================ the routine
# Where each stands (X right, Z away; metres), by beat; between two entries he keeps the first.
SPOTS = {
    'farage': [(0, .08, 2.62), (11, .18, 2.68), (13, .06, 2.68), (15, .08, 2.62), (35, .04, 2.5), (39, .06, 2.62),
               (43, .12, 2.66), (44, .36, 2.92), (45, .42, 3.6), (46, .48, 3.9), (55, .50, 3.55), (56, .48, 3.2), (57, .42, 3.0), (58, .38, 2.95)],
    'jenrick': [(0, -.84, 3.15), (11, -.80, 3.2), (13, -.80, 3.2), (15, -.82, 3.15), (35, -.80, 3.05), (39, -.80, 3.15), (43, -.90, 3.15), (44, -.98, 3.35), (45, -.94, 3.45),
                (46, -.76, 3.2), (49, -.64, 3.2), (51, -.76, 3.2), (55, -.90, 3.1), (56, -.94, 2.95), (57, -.78, 2.85), (58, -.60, 2.76)],
    'braverman': [(0, .86, 3.2), (11, .74, 3.25), (13, .76, 3.2), (15, .84, 3.15), (35, .82, 3.05), (39, .80, 3.2), (43, .92, 3.3), (44, 1.0, 3.55), (45, .94, 3.25), (46, .74, 3.2),
                  (55, .96, 3.1), (56, 1.02, 3.25), (57, 1.02, 3.45), (58, .99, 3.5)],
    'tice': [(0, -.47, 3.72), (11, -.22, 3.72), (13, -.55, 3.72), (15, -.47, 3.72), (35, -.44, 3.75), (43, -.38, 3.68), (44, -.25, 3.30), (45, -.08, 2.92), (46, 0, 2.65),
             (55, -.16, 2.9), (56, -.32, 3.25), (57, -.34, 3.35), (58, -.30, 3.32)],
}
SM = dict(smooth=1)
G0 = dict(groove=0)
# (beat, pose, how). A minus is the same pose the other way round.
ROUTINE = [
    (3, 'pop_hold', {}), (4, 'point_R', {}), (5, '-point_R', {}), (6, 'crown', dict(d=.3)), (7, 'pop_R', {}), (8, '-pop_R', {}), (9, 'pop_R', {}),
    (9.5, '-pop_R', dict(d=.17)), (10, 'pop_R', dict(d=.17)),
    (11, 'sweep_R', dict(d=.34)), (12, '-brush_R', {}), (13, '-sweep_R', dict(d=.34)), (14, 'crown', dict(d=.3)),
    (15.2, 'roll_1', SM), (15.8, 'roll_2', SM), (16.3, 'roll_3', SM), (16.9, 'roll_4', SM), (17.4, 'roll_1', SM), (17.8, 'roll_2', SM), (18.2, 'roll_3', SM),
    (19, 'slam', dict(d=.19, amp=1.5)), ('ripple', 'crown', dict(d=.3)), (22.5, 'vogue_R', dict(d=.2)),
    (23, 'slam', dict(d=.22, amp=1.5)), (24, 'vogue_R', {}), (25, '-vogue_R', {}), (26, 'diva', {}),
    (27, 'drop_top', dict(d=.2)), (28, 'drop_low', dict(d=.28, amp=1.5)), (29, 'drop_rise', dict(smooth=1, d=.34)), (29.6, 'drop_flip', dict(d=.24)),
    (30.7, 'pop_hold', dict(spin=1, d=.46)),
    (31, 'punch_R', dict(d=.2)), (32, '-punch_R', dict(d=.28)), (33, 'vee', dict(d=.26, amp=1.3)), (34, 'coil', dict(smooth=1, d=.3, groove=0)),
    (35, 'vee', dict(hop=95, d=.28, amp=1.7)), (36, 'drop_low', dict(d=.3, amp=1.6)), (37, 'drop_rise', dict(smooth=1, d=.32)), (37.6, 'drop_flip', dict(d=.24)),
    (38.3, 'drop_top', dict(d=.2)),
    (39, 'whip_dn', dict(d=.26)), (40, 'whip_up', dict(d=.32)), (41, '-whip_dn', dict(d=.26)), (42, '-whip_up', dict(d=.32)),
    (43, 'kick_R', dict(d=.3)), (44, 'strut_R', dict(d=.3)), (45, '-kick_R', dict(d=.3)), (46, '-strut_R', dict(d=.3)),
    (47, 'twerk_up', dict(d=.24, groove=0)), (47.5, 'twerk_dn', dict(d=.17, groove=0)), (48, 'twerk_up', dict(d=.17, groove=0)), (48.5, 'twerk_dn', dict(d=.17, groove=0)),
    (49, '-twerk_up', dict(d=.2, groove=0)), (49.5, '-twerk_dn', dict(d=.17, groove=0)), (50, '-twerk_up', dict(d=.17, groove=0)), (50.4, '-twerk_dn', dict(d=.16, groove=0)),
    (51, 'punch_R', dict(d=.26)), (51.5, 'punch_w', {}), (52, 'punch_R', {}), (53, '-punch_R', dict(d=.3)), (53.5, '-punch_w', {}), (54, '-punch_R', {}),
    (55, 'strut_R', dict(d=.3)), (56, '-strut_R', dict(d=.3)), (57, 'pop_R', dict(spin=1, d=.44)), (58, 'diva', dict(d=.3)),
    (59, 'drop_arm', dict(hop=70, d=.32, amp=1.7)), (60, 'drop_rise', dict(smooth=1, d=.34)), (60.6, 'drop_flip', dict(d=.24)),
    (61, 'punch_R', dict(d=.2)), (62, '-punch_R', dict(d=.28)), (63, 'vee', dict(d=.26)),
]
RIPPLE = dict(jenrick=20, tice=20.5, farage=21, braverman=21.5)
CHAR = {                                         # the same steps, each their own person: the overshoot, the size of hips and chest
    'farage': dict(amp=.09, scale=dict(h_side=1.05)),
    'jenrick': dict(amp=.16, scale=dict(h_side=1.12, c_side=1.15, c_fwd=1.1)),
    'braverman': dict(amp=.06, scale=dict(h_side=1.35, h_yaw=1.15, c_yaw=1.1)),
    'tice': dict(amp=.12, scale=dict(c_side=.95)),
}
FACES = {                                        # one face in place of another, by person (Farage loves himself, Jenrick tries too hard ...)
    'farage': dict(bliss='smug', pout='pout'), 'jenrick': dict(smug='grin', pout='sing', cool='grin'), 'braverman': dict(grin='smug', sing='pout', bliss='smug'),
    'tice': dict(smug='grin', pout='grin', bliss='grin'),
}
# extra poses of this film (the trip; the staff)
P = D.pose
M.POSES.update({
    'crown': P(hh=506, hx=30, h_side=-8, h_yaw=-16, h_fwd=6, c_fwd=-8, c_yaw=20, c_side=6, cz=16, fL=(-100, 0, -18, 16, 0), fR=(100, 0, 18, 0, 0), a=(.16, .86, .1), e=(1, .1, .1), w=(-.7, .3, 0), g='soft',
               p=(0, 1, 0), nod=-10, neck=8, mood='bliss'),
    'run_1': P(M.POSES['run_1'], c_side=24, aL=(.80, .50, .1), aR=(.34, .84, .30), eR=(.8, -.2, -.3)),
    'run_2': P(M.POSES['run_2'], c_side=28, aL=(.70, -.30, .1), aR=(.50, .22, .72), eR=(.8, -.4, -.2)),
    'whip_dn': P(M.POSES['whip_dn'], hx=-34, c_side=-9, cx=-6, side=-27, nod=17, aL=(.80, -.50, .1), aR=(.90, -.05, -.2)),
    'whip_up': P(M.POSES['whip_up'], hx=48, cx=6, aL=(.80, .56, .05), aR=(.40, .88, .1)),
    'whoa_up': P(M.POSES['whoa'], a=(.34, .74, .34), e=(.8, -.4, 0)),
    'adore': P(M.POSES['point_R'], hipL=0., aL=(.0, .17, .44), aR=(.0, .17, .44), e=(.45, -1, .1), g='soft', gR='soft', w=(.1, .7, -.1), p=(-.7, 0, -.4), side=8, nod=-6, mood='smug'),
    'swipe': P(M.POSES['run_2'], c_side=16, c_yaw=30, aL=(.80, .30, .2), aR=(.62, .10, -.62), eR=(.2, -.6, -.6)),
    'ram': P(M.POSES['ram'], c_side=42, h_side=26, aL=(.9, .3, .1), aR=(.62, -.42, .56), eR=(.6, -.2, .4)),
    'caught': P(hx=-22, hz=0, hh=500, h_fwd=12, h_side=8, c_fwd=30, c_side=6, c_yaw=-10, cz=14, fL=(-96, -20, -18, 0, 0), fR=(120, 200, 8, -16, 74), kR=6,
                aL=(.86, .16, .34), aR=(.86, .30, .20), e=(.3, -.8, -.4), g='jazz', nod=16, side=6, look=.3, mood='alarm'),
    'yanked': P(hx=-52, hz=-20, hh=486, h_fwd=-10, h_side=-14, c_fwd=-14, c_side=-24, c_yaw=10, fL=(-60, -10, -16, 20, 0), fR=(236, 150, 16, -20, 96), kR=6,
                aL=(.80, -.30, -.2), aR=(.42, .88, .1), e=(.3, -.8, -.3), g='jazz', nod=-8, side=-8, mood='scared'),
    'wheel': P(hx=-24, hz=-10, hh=492, h_side=-12, h_yaw=16, c_side=-14, c_fwd=-8, c_yaw=10, fL=(-140, 10, -10, 0, 0), fR=(80, 0, 26, 30, 60), aL=(.9, -.1, .1), aR=(.5, .84, .1),
               e=(.3, -.7, -.4), g='jazz', nod=-6, side=-12, mood='scared'),
    'clap_o': P(hh=520, fL=(-85, 0, -14, 0, 0), fR=(85, 0, 14, 0, 0), a=(-.12, .02, .60), e=(1, -.3, 0), g='flat', w=(-.2, .5, 0), p=(-1, 0, 0), mood='grin'),
    'clap_c': P(hh=508, fL=(-85, 0, -14, 0, 0), fR=(85, 0, 14, 0, 0), a=(-.46, .06, .56), e=(1, -.4, 0), g='flat', w=(-.2, .6, 0), p=(-1, 0, 0), mood='grin', nod=5),
    'whoop': P(hh=528, hx=10, h_side=-6, c_side=8, fL=(-85, 0, -14, 14, 0), fR=(85, 0, 14, 0, 0), aL=(.18, .97, .1), aR=(.5, .4, .3), eL=(1, 0, -.2), eR=(.7, -.7, 0), gL='fist', gR='fist',
               nod=-8, mood='sing'),
    'whoop2': P(hh=512, hx=-10, h_side=6, c_side=-6, fL=(-85, 0, -14, 0, 0), fR=(85, 0, 14, 14, 0), aL=(.5, .72, .3), aR=(.4, .3, .4), eL=(1, -.2, -.2), eR=(.7, -.7, 0), gL='fist', gR='fist',
                nod=2, mood='grin'),
    'horror': P(hh=514, h_fwd=6, c_fwd=8, fL=(-80, 0, -14, 0, 0), fR=(80, 0, 14, 0, 0), a=(-.30, .36, .34), e=(.8, -1, 0), g='flat', w=(-.3, .8, 0), p=(-.6, 0, -.8), nod=2, mood='shock'),
})


def spot(who, b):
    x, z = SPOTS[who][0][1:]
    for n, a, c in SPOTS[who]:
        if b >= n - .01:
            x, z = a, c
    return x, z


def at(who, x, z):
    k = D.SPEC[who]['size']
    return x / U / k, (ZREF - z) / U / k


def line_of(who):
    keys = []
    for b, n, how in ROUTINE:
        if b == 'ripple':
            b = RIPPLE[who]
        if who == 'jenrick' and b > 60.2:
            break
        q = dict(M.get(n))
        q['mood'] = FACES[who].get(q['mood'], q['mood'])
        keys.append((bt(b), q, dict(how, at=at(who, *spot(who, b)))))
    if who == 'jenrick':
        keys += CAUSE()
    else:
        keys = [k for k in keys if k[0] < REACT[who][0][0] - .02] + REACT[who]
    return M.Line(keys, BEAT, B0, amp=CHAR[who]['amp'], scale=CHAR[who]['scale'])


def _k(who, t, n, x, z, **how):
    q = dict(M.get(n))
    for f in ('look', 'mood', 'yaw'):
        if f in how:
            q[f] = how.pop(f)
    return (t, q, dict(how, at=at(who, x, z)))


SNAGGED = bt(60.6)                                 # the drawing his foot is stopped by the string
RUN = [(62.0, 'wheel', -.66, 2.86), (62.4, 'run_1', -.70, 2.88), (62.75, 'swipe', -.66, 2.93), (63.2, 'run_1', -.57, 2.93), (63.6, 'run_2', -.46, 2.94)]
RAM = (-.30, 2.95)


def CAUSE():
    """Jenrick from the last drop to the hit: the foot caught, the jerk back, the wheeling run."""
    j = 'jenrick'
    k = [_k(j, SNAGGED, 'caught', -.58, 2.78, d=.24, groove=0), _k(j, bt(61.25), 'yanked', -.55, 2.84, d=.26, groove=0)]
    k += [_k(j, bt(b), n, x, z, d=.2, groove=0) for b, n, x, z in RUN]
    k.append(_k(j, HIT, 'ram', *RAM, d=.16, groove=0))
    return k


CLIP = bt(62.75)                                 # his flung arm catches Tice
REACT = {                                        # the others see it a beat too late (Farage is busy framing his own face)
    'tice': [_k('tice', CLIP + .10, 'spun', -.30, 3.62, spin=1, d=.30, groove=0), _k('tice', bt(63.95), 'teeter', -.40, 3.98, d=.3, groove=0),
             _k('tice', HIT + .36, '-teeter', -.46, 4.02, d=.34, groove=0), _k('tice', HIT + .62, 'teeter', -.40, 3.96, d=.26, groove=0)],
    'farage': [_k('farage', bt(63), 'adore', .38, 2.95, d=.26, mood='smug'), _k('farage', bt(63.5), 'whoa_up', .38, 2.95, d=.16, groove=0)],
    'braverman': [_k('braverman', bt(62), '-punch_R', .99, 3.5, d=.28, look=-1., mood='pout'), _k('braverman', bt(63.2), 'whoa', .99, 3.5, d=.24, groove=0)],
}


# ================================================================================================ the hit and the heap
def basis(up, front):
    """A body turned so that its spine goes `up` and its chest faces `front` (x right, y up, z towards us)."""
    y = D.unit(up)
    z = np.asarray(front, float) - y * np.dot(front, y)
    z = D.unit(z)
    return np.stack([np.cross(y, z), y, z], 1)


def slerp(R, u):
    v, _ = cv2.Rodrigues(np.asarray(R, float))
    return cv2.Rodrigues(v * u)[0]


FLAIL = P(hh=470, h_fwd=14, c_fwd=-12, fL=(-150, 60, -30, 10, 110), fR=(140, 20, 34, 10, 60), aL=(.8, .55, .3), aR=(.75, .6, .2), e=(.3, -.8, -.3), g='jazz', nod=-6, mood='shock')
LIE = {
    # flat on his back along the floor, head to the right; one knee up; the arm thrown out over his head
    'farage': P(hh=525, c_side=-6, c_yaw=8, fL=(-120, 30, -30, 0, 60), fR=(70, 60, 20, 10, 190), aL=(.95, .25, .12), aR=(.5, .85, -.1), e=(.4, .2, .3), g='jazz', side=-16, nod=0, mood='shock'),
    # face down across him
    'jenrick': P(hh=515, h_fwd=-8, c_fwd=-26, c_side=10, fL=(-130, -40, -20, 30, 20), fR=(120, -90, 30, 40, 90), aL=(.62, .72, .25), aR=(.8, .45, .1), e=(.6, -.4, .1), g='jazz', nod=0, side=0, mood='scared'),
    # sat down hard behind him, legs out over his chest
    'braverman': P(hh=250, h_fwd=-6, c_fwd=16, c_side=10, fL=(-110, 330, -14, -50, 60), fR=(110, 350, 14, -50, 40), k=6, aL=(.62, -.62, -.1), aR=(.70, -.56, .2), e=(.6, -.3, -.6), g='jazz', nod=0, side=10, mood='fury'),
    # on the top: he has come down across Jenrick's back
    'tice': P(hh=300, h_fwd=6, c_fwd=14, c_side=-8, fL=(-190, 200, -30, -20, 70), fR=(150, 260, 30, -30, 60), k=10, aL=(.74, -.42, .2), aR=(.66, .5, .3), e=(.4, -.7, 0), g='jazz', nod=2, side=-10, mood='shock'),
}
# who: from, how long, spine's way, chest's way, the hips' place (x, y, z metres), extra height of the flight, turns on the way
# (settled by a search over the whole crash: least of anybody inside anybody, every face clear of every arm)
FALLS = {
    'farage': dict(t0=HIT - .5 / FPS, T=0.385, go=0.60, up=(0.892, 0.265, 0.126), front=(0.374, 1.352, 1.119), to=(0.164, 0.194, 3.478), arc=0.299),
    'jenrick': dict(t0=HIT + .5 / FPS, T=0.445, go=2.20, up=(0.72, 0.03, 0.45), front=(-0.063, -1.059, 0.599), to=(-0.201, 0.318, 3.339), arc=0.050),
    'braverman': dict(t0=HIT + .09, T=0.360, go=0.60, up=(0.279, 0.892, -0.18), front=(-0.338, 1.062, 1.087), to=(0.71, 0.123, 3.97), arc=0.217),
    'tice': dict(t0=HIT + .70, T=0.468, go=0.60, up=(-0.433, 0.809, 0.103), front=(0.196, 0.064, 0.973), to=(-0.36, 0.662, 3.651), arc=0.235),
}
for _w, _l in {
    'farage': dict(fL=(-194.0, 79.0, -38.0, 5.0, 45.0), fR=(47.0, 12.0, 30.0, 15.0, 239.0), aL=(0.8, -0.05, 0.53), aR=(0.42, 0.52, -0.45)),
    'jenrick': dict(fL=(-170.0, 127.0, -42.0, 52.0, 45.0), fR=(174.0, -58.0, 39.0, 16.0, 51.0), aL=(0.59, 0.66, 0.44), aR=(0.36, -0.49, -0.71)),
    'braverman': dict(fL=(-196.0, 316.0, -20.0, -37.0, 147.0), fR=(137.0, 377.0, 13.0, -70.0, 148.0), aL=(0.74, -0.63, -0.19), aR=(-0.12, -0.07, 0.71)),
    'tice': dict(fL=(-169.0, 209.0, -29.0, -22.0, 17.0), fR=(152.0, 275.0, 27.0, -20.0, 66.0), aL=(0.21, -0.37, -0.46), aR=(0.37, 0.17, 0.8)),
}.items():
    LIE[_w] = dict(LIE[_w], **_l)


def local(q):
    """The pose about its own hips' spot."""
    q = dict(q)
    for n in ('fL', 'fR'):
        f = q[n]
        q[n] = (f[0] - q['hx'], f[1] - q['hz']) + tuple(f[2:])
    q['hx'] = q['hz'] = 0
    return q


def blend(a, b, u):
    o = {}
    for n in a:
        if n in ('mood', 'mouth', 'lift', 'spin'):
            o[n] = b.get(n, a[n]) if u > .3 else a[n]
        elif n in b:
            o[n] = M._mix(n, a[n], b[n], min(1.08, u))
    return o


class Fall:
    def __init__(self, who, line):
        f = FALLS[who]
        self.who, self.f = who, f
        q0 = line.at(f['t0'])
        J0 = M.solve(who, q0)
        self.p0 = J0['P'].copy()
        self.yaw0 = q0.get('spin', 0)
        q0['lift'] = q0['spin'] = 0
        self.q0 = local(q0)
        x, y, z = f['to']
        self.p1 = np.array([x / U, y / U, (ZREF - z) / U])
        self.R1 = basis(f['up'], f['front'])

    def at(self, t):
        f, who = self.f, self.who
        u = max(0.0, (t - f['t0']) / f['T'])
        v = min(1.0, u)
        q = blend(self.q0, FLAIL, M.smooth(v / .45)) if v < .45 else blend(FLAIL, LIE[who], M.smooth((v - .45) / .55))
        q['mood'] = 'shock' if v < .6 else LIE[who]['mood']
        if u >= 1:
            s = (u - 1) * f['T']                          # down: the limbs slap past their place and drop back
            w = .13 * math.exp(-s / .09) * math.cos(s * 2 * math.pi / .30)
            for sd in 'LR':
                a = q['a' + sd]
                q['a' + sd] = (a[0], a[1] + w, a[2] + w * 1.2)
                b = q['f' + sd]
                q['f' + sd] = b[:4] + (b[4] + abs(w) * 220,)
            q['c_fwd'] += w * 40
            q['nod'] += w * 60
        q['lift'] = q['spin'] = 0
        R = slerp(self.R1, min(1.0, v ** .85))
        J = D.skeleton(who, {k: x for k, x in q.items() if k not in ('lift', 'spin')})
        to = self.p0 + (self.p1 - self.p0) * v ** f.get('go', .85)
        to[1] = self.p0[1] + (self.p1[1] - self.p0[1]) * v ** 1.6 + 4 * f['arc'] / U * v * (1 - v)
        if u >= 1:
            s = (u - 1) * f['T']
            to[1] += 26 * math.exp(-s / .10) * abs(math.sin(s * math.pi / .14))
        J = D.skeleton(who, {k: x for k, x in q.items() if k not in ('lift', 'spin')}, (R, J['P'], to))
        low = min((min(a[1], b[1]) - r) for a, b, r in D.capsules(J, 0, ZREF).values())
        if low < 0:                                      # nobody goes through the floor
            J = D.skeleton(who, {k: x for k, x in q.items() if k not in ('lift', 'spin')}, (R, D.skeleton(who, {k: x for k, x in q.items() if k not in ('lift', 'spin')})['P'],
                                                                                                   to + np.array([0, -low / U, 0])))
        J['spin'] = 0
        return q, J


# ================================================================================================ the staff
STAFF_AT = [(0, .60, 5.3), (1, 1.12, 5.9), (2, 1.75, 5.2), (4, -1.45, 6.2), (3, -.86, 6.0), (5, -.36, 6.6), (6, .16, 7.2), (7, 1.62, 7.0)]
SANTA = (0, 2, 3, 7)


def _staff_head(i):
    base = OLD.staff(i)

    def head(img, p, sp, t, hx, hy):
        s = dict(base, mood='amazed' if sp['mood'] == 'shock' else 'grin', santa=i in SANTA)
        body.HEADS['staff'](img, p, s, 0.0, hx, hy)
        x, y = p.at(26, 66)
        c = img.getpixel((min(img.width - 1, max(0, int(x))), min(img.height - 1, max(0, int(y)))))[:3]
        p.ell(0, 50, 30, 15, c, None)
        SC.rest_mouth(p, dict(sp, mood=sp['mood']), 0, 44, (190, 90, 96), 24)
        if sp['mood'] == 'shock':
            for sg in (-1, 1):
                p.ell(sg * 37, -29, 16, 15, (250, 250, 250), D.INK, 2.0)
                p.ell(sg * 37, -28, 5.5, 5.5, (40, 30, 30), None)
    return head


def _staff_torso(img, p, sp, t):
    p.poly([(-30, 0), (30, 0), (26, 60), (0, 226), (-26, 60)], sp['shirt'], D.INK, 1.6)
    c = D.dk(sp['jacket'], 1.25)
    for sg in (-1, 1):
        p.poly([(sg * 30, 0), (sg * 58, 22), (sg * 52, 92), (0, 232), (sg * 12, 120)], c, D.INK, 1.6)
    if sp['tie']:
        p.poly([(-9, 6), (9, 6), (13, 120), (0, 190), (-13, 120)], sp['tie'], D.INK, 1.4)


def staff_people():
    rng = np.random.default_rng(4)
    suits = [(120, 40, 62), (44, 50, 66), (58, 74, 66), (70, 60, 92), (52, 58, 74), (96, 72, 52), (40, 66, 88), (84, 84, 92)]
    for i, X, Z in STAFF_AT:
        sp = OLD.staff(i)
        skin = tuple(sp.get('skin', (240, 200, 176)))[:3]
        j = suits[i % len(suits)]
        D.register(f'staff{i}', dict(D.SPEC['jenrick'], size=(.93, .99, 1.0, .92, .98, 1.02, .95, 1.0)[i % 8], skin=skin, jacket=j, trousers=D.dk(j, .85), shirt=(240, 240, 238),
                                     tie=None if i in (0, 3, 6) else (170, 40, 50), cuff=(240, 240, 238), sh=92, chest=.94, waist=.92), _staff_head(i), _staff_torso)


def staff_line(i, X, Z):
    who = f'staff{i}'
    k = D.SPEC[who]['size']
    a = dict(at=(X / U / k, (ZREF - Z) / U / k))
    keys, b = [(bt(3), M.get('clap_o'), a)], 4
    while b < 63.9:
        if ((b - 3) // 4 + i) % 3 == 2:                    # a bar of whooping, fist in the air, in turn
            n = ('whoop' if (b % 2 == 0) == (i % 2 == 0) else 'whoop2')
            n = '-' + n if i % 2 else n
            keys.append((bt(b), M.get(n), dict(a, d=.26)))
        else:
            keys.append((bt(b), M.get('clap_c'), dict(a, d=.16)))
            keys.append((bt(b + .5), M.get('clap_o'), dict(a, d=.18)))
        b += 1
    o = dict(M.get('clap_o'), mood='shock')
    keys += [(HIT, o, dict(a, d=.16, groove=0))]          # frozen mid-clap
    if i % 3 == 1:                                         # then one hand after another comes up to a mouth
        keys.append((HIT + 1.25 + .16 * i, M.get('horror'), dict(a, d=.5, smooth=1, groove=0)))
    return who, M.Line(keys, BEAT, B0 + .02 * (i % 3 - 1), amp=.1)


# ================================================================================================ everybody, on every drawing
def words():
    """When the song is singing (film seconds): the four mouth it."""
    with open(os.path.join(os.path.dirname(HERE), 'music', 'beat-up-chanels-slayyyter.words.json')) as f:
        return [(a, b) for a, b, _ in json.load(f)['words']]


FIRST = round(START * FPS)
LAST = int(math.ceil(DUR * FPS)) + 1
_TR = None


def _mood(who, line, W):
    def f(t, q):
        m = q['mood']
        if t >= bt(60.2) and who == 'jenrick' or t > bt(63.6) or m in ('alarm', 'scared', 'shock'):
            return dict(mood=m)
        on = any(a - .03 <= t < max(b - .05, a + .12) for a, b in W)
        if on and m in ('grin', 'smug', 'bliss', 'cool', 'sing'):
            return dict(mood='sing')
        if m == 'sing':
            return dict(mood='grin' if who != 'braverman' else 'pout')
        return {}
    return f


def tracks():
    """{who: [render() person for every drawing]}: solved once, in time order (hair, ties), kept beside the code's print."""
    global _TR
    if _TR is not None:
        return _TR
    staff_people()
    h = hashlib.md5()
    for f in ('birthday2.py', 'dance_moves.py', 'dancer.py'):
        with open(os.path.join(HERE, f), 'rb') as fh:
            h.update(fh.read())
    path = os.path.join(tempfile.gettempdir(), f'birthday2-{h.hexdigest()[:12]}.pkl')
    if os.path.exists(path):
        with open(path, 'rb') as fh:
            _TR = pickle.load(fh)
        return _TR
    ts = [i / FPS for i in range(FIRST, LAST)]
    W, out = words(), {}
    for j, who in enumerate(FOUR):
        ln = line_of(who)
        out[who] = M.track(who, Joined(who, ln), ts, seed=j + 1, moods=_mood(who, ln, W))
    for i, X, Z in STAFF_AT:
        who, ln = staff_line(i, X, Z)
        out[who] = M.track(who, ln, ts, seed=20 + i)
    for tr in out.values():
        for p in tr:
            p['X'], p['Z'] = 0.0, ZREF
    with open(path + f'.{os.getpid()}', 'wb') as fh:
        pickle.dump(out, fh)
    os.replace(path + f'.{os.getpid()}', path)
    _TR = out
    return out


class Joined:
    """A dance line that becomes a fall."""
    def __init__(self, who, line):
        self.line, self.fall, self.beat = line, Fall(who, line), line.beat

    def at(self, t):
        if t < self.fall.f['t0']:
            return self.line.at(t)
        q, J = self.fall.at(t)
        q['_J'] = J
        return q


_solve = M.solve


def _solve2(who, q, spot=(0., 0.)):
    q = dict(q)
    J = q.pop('_J', None)
    return J if J is not None else _solve(who, q, spot)


M.solve = _solve2


def people_at(t, staff=True):
    i = min(LAST - 1, max(FIRST, int(round(t * FPS)))) - FIRST
    tr = tracks()
    return [dict(tr[w][i]) for w in tr if staff or w in FOUR]


# ================================================================================================ the neon sign
A_ = lambda cx, cy, rx, ry, a, b, n=14: [(cx + rx * math.cos(math.radians(a + (b - a) * i / n)), cy + ry * math.sin(math.radians(a + (b - a) * i / n))) for i in range(n + 1)]
GL = {                                           # each letter as bent glass: lines in a box 1 wide, 1 high
    'D': [[(0, 0), (.42, 0)] + A_(.42, .5, .52, .5, -90, 90) + [(0, 1), (0, 0)]],
    'A': [[(0, 1), (.46, 0), (.54, 0), (1, 1)], [(.20, .64), (.80, .64)]],
    'N': [[(0, 1), (0, 0), (.96, 1), (.96, 0)]],
    'C': [A_(.52, .5, .50, .5, -52, -308, 24)],
    'E': [[(.86, 0), (0, 0), (0, 1), (.86, 1)], [(0, .49), (.70, .49)]],
    'L': [[(0, 0), (0, 1), (.82, 1)]],
    'O': [A_(.5, .5, .5, .5, -90, 270, 32)],
    'S': [A_(.48, .26, .44, .26, -25, -270, 18) + A_(.48, .75, .46, .25, -90, 155, 18)],
    'R': [[(0, 1), (0, 0), (.50, 0)] + A_(.50, .27, .40, .27, -90, 90) + [(0, .54)], [(.46, .54), (.94, 1)]],
    'I': [[(.5, 0), (.5, 1)]],
    'T': [[(0, 0), (1, 0)], [(.5, 0), (.5, 1)]],
    'M': [[(0, 1), (.06, 0), (.5, .66), (.94, 0), (1, 1)]],
    'Y': [[(0, 0), (.5, .50), (1, 0)], [(.5, .50), (.5, 1)]],
    'B': [[(0, 0), (.48, 0)] + A_(.48, .24, .36, .24, -90, 90) + [(0, .48)], [(.48, .48)] + A_(.48, .74, .44, .26, -90, 90) + [(0, 1), (0, 0)]],
    'H': [[(0, 0), (0, 1)], [(.94, 0), (.94, 1)], [(0, .48), (.94, .48)]],
    "'": [[(.5, 0), (.5, .24)]],
    ',': [[(.5, .94), (.34, 1.2)]],
}
WIDE = {'I': .24, "'": .22, ',': .28, ' ': .42, 'M': 1.16}
ROWS = [('DANCE LOSERS,', 86, 142), ("IT'S MY BIRTHDAY", 284, 122)]
BOARD = (32, 48, 1048, 440)
NEON = [(255, 48, 178), (40, 226, 255), (255, 214, 40), (170, 84, 255)]


def _rows():
    out = []
    for txt, y, h in ROWS:
        w, gap = h * .56, h * .215
        tot = sum((WIDE.get(c, 1) * w if c != ' ' else WIDE[' '] * w) + gap for c in txt) - gap
        k = min(1.0, 950 / tot)
        x, row = 540 - tot * k / 2, []
        for i, c in enumerate(txt):
            cw = WIDE.get(c, 1) * w * k
            row.append((i, c, [[(x + px * cw, y + py * h) for px, py in s] for s in GL.get(c, [])]))
            x += cw + gap * k
        out.append(row)
    return out


LOSERS = range(6, 12)


def neon_on(t, li, i):
    """0..1: how brightly letter i of line li burns."""
    ph = ((t - B0) % BEAT) / BEAT
    n = int((t - B0) / BEAT)
    if t < HIT - 1e-6:
        return (1.0 if (n + li) % 2 == 0 else .60) if ph < .5 else .82
    u = t - HIT
    keep = li == 0 and i in LOSERS
    f = lambda s: (math.sin(u * 61 + s) + math.sin(u * 97 + 2 * s)) > (-.2 if keep else .15)
    if u < .75:
        return .9 if f(li * 2 + (i // 3)) else .16
    if keep:
        return .22 if .95 < u < 1.02 or 1.30 < u < 1.42 else .95
    die = 1.0 + .13 * ((i * 7 + li * 3) % 5)               # the rest go out letter by letter
    return 0.0 if u > die else (.7 if f(i) else .1)


_NEON = {}


def neon(bg, t, k):
    """The sign over them: a dark board hung on wires, letters of glass tube; the light it throws lands on the ceiling.
    bg: the picture (float array), changed in place."""
    H, W = bg.shape[:2]
    y1 = int(620 * k)
    if ('base', k) not in _NEON:
        m = Image.new('RGBA', (W, y1), (0, 0, 0, 0))
        d = ImageDraw.Draw(m)
        for x in (190, 890):
            d.line([(x * k, 0), (x * k, BOARD[1] * k)], fill=(40, 40, 46, 255), width=max(2, int(4 * k)))
        d.rounded_rectangle([v * k for v in BOARD], int(26 * k), fill=(20, 15, 30, 255), outline=(8, 6, 12, 255), width=max(2, int(7 * k)))
        b = BOARD
        d.rounded_rectangle([(b[0] + 13) * k, (b[1] + 13) * k, (b[2] - 13) * k, (b[3] - 13) * k], int(16 * k), outline=(52, 42, 70, 255), width=max(1, int(3 * k)))
        _NEON['base', k] = np.array(m).astype(np.float32)
    base = _NEON['base', k]
    al = base[..., 3:] / 255
    bg[:y1] = bg[:y1] * (1 - al) + base[..., :3] * al
    n = int((t - B0) / BEAT)
    glow = np.zeros((y1, W, 3), np.uint8)
    tubes = []
    for li, row in enumerate(_rows()):
        col = NEON[(n // 4 + li * 2 + (n % 4 == 3) * 0 + (n // 2 % 2) * 1) % 4] if t < HIT - 1e-6 else NEON[(int((HIT - .01 - B0) / BEAT) // 4 + li * 2) % 4]
        for i, c, st in row:
            on = neon_on(t, li, i)
            for s in st:
                tubes.append((np.array([[(x * k * 16, y * k * 16) for x, y in s]]).round().astype(np.int32), col, on))
    tw = 17 * k
    for s, col, on in tubes:
        cv2.polylines(glow, s, False, tuple(int(v * on) for v in col), max(1, int(tw * 1.7)), cv2.LINE_AA, 4)
    q = 4                                                 # the glow, soft: worked small
    g = cv2.resize(glow, (W // q, y1 // q), interpolation=cv2.INTER_AREA).astype(np.float32)
    g = cv2.GaussianBlur(g, (0, 0), 7 * k) * .75 + cv2.GaussianBlur(g, (0, 0), 20 * k) * 1.0
    g = cv2.resize(g, (W, y1))
    fade = np.clip((y1 - np.arange(y1)) / (90 * k), 0, 1)[:, None, None]
    bg[:y1] = 255 - (255 - bg[:y1]) * (1 - np.clip(g * fade, 0, 235) / 255)
    lay = np.ascontiguousarray(np.clip(bg[:y1], 0, 255).astype(np.uint8))
    for s, col, on in tubes:
        dead = np.array((74, 66, 88))
        c = dead + (np.array(col) - dead) * on
        cv2.polylines(lay, s, False, (10, 7, 16), int(round(tw + 6 * k)), cv2.LINE_AA, 4)
        cv2.polylines(lay, s, False, tuple(int(v) for v in c), max(2, int(round(tw))), cv2.LINE_AA, 4)
        w = np.array(col) + (255 - np.array(col)) * .80
        c2 = c * (1 - on) + w * on if on > .3 else c * 1.12
        cv2.polylines(lay, s, False, tuple(int(min(255, v)) for v in c2), max(1, int(round(tw * .42))), cv2.LINE_AA, 4)
    bg[:y1] = lay


# ================================================================================================ the light string and the tree
TREE = (-1.34, 4.7)
TIE_UP = .42                                     # how high up the tree the string is tied on (m)
XM = OLD._XM


def foot_at(t):
    """The front of his right ankle, where the string is hooked (room metres)."""
    p = [x for x in people_at(t, False) if x['J']['who'] == 'jenrick'][0]
    J = p['J']
    return D.to_world(J['anR'] - J['fuR'] * 22 + J['ffR'] * 34, p['X'], p['Z'])


LIE_STRING = ((-1.20, .02, 4.25), (-1.10, .02, 3.7), (-1.03, .02, 3.2), (-.93, .02, 2.74), (-.76, .02, 2.52), (-.50, .02, 2.46), (-.33, .02, 2.38), (-.36, .02, 2.1), (-.42, .02, 1.7))


def string_path(t):
    """[(room points, bulb number)]: the light string from the tree over the open floor in front of Jenrick to a socket at
    the front. His foot lifts it into a peak; the slack runs out; then it is one straight line from the tree to his ankle,
    the loose end dragged after him."""
    tie = np.array([TREE[0] + .10 + math.sin(tree_lean(t)) * TIE_UP, TIE_UP, TREE[1] - .12])
    lie = [np.array(p) for p in LIE_STRING]
    if t < SNAGGED - .09:
        return [(smooth3([tie] + lie), 0)]
    a = foot_at(t)
    if t < SNAGGED + .001:
        a = a * 1.0
        a[1] = min(a[1], .02 + max(0, t - SNAGGED + .09) / .09 * .2)
    v = M.smooth((t - SNAGGED - .04) / .22)                   # the slack runs out
    old = [tie] + lie[:5] + [(lie[4] + a) / 2 * np.array([1, 0, 1]) + np.array([0, (a[1] + .02) * .42, 0]), a]
    n = len(old) - 1
    slack = 0.0 if t < HIT + .3 else .05
    new = [tie + (a - tie) * i / n - np.array([0, slack * math.sin(math.pi * i / n), 0]) for i in range(n + 1)]
    up = [x + (y - x) * v for x, y in zip(old, new)]
    d = min(1.0, max(0.0, (t - SNAGGED) / .8))
    end = [a, (a + lie[6]) / 2 * np.array([1, 0, 1]) + np.array([0, max(.02, a[1] * .38), .02])] + [np.array([p[0] + (a[0] + .55) * .35 * d, .02, p[2]]) for p in lie[6:]]
    return [(smooth3(up), 0), (smooth3(end), 11)]


def smooth3(p, n=6):
    p = [np.asarray(x, float) for x in p]
    p = [2 * p[0] - p[1]] + p + [2 * p[-1] - p[-2]]
    out = []
    for i in range(1, len(p) - 2):
        a, b, c, d = p[i - 1:i + 3]
        for j in range(n):
            u = j / n
            out.append(.5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (3 * b - a - 3 * c + d) * u ** 3))
    return np.array(out + [p[-2]])


def tree_lean(t):
    """Radians towards the dancers: a lurch as his foot is caught, a second as he bolts, then it hangs there, held."""
    if t < SNAGGED:
        return 0.0
    u = t - SNAGGED
    a = .20 * (1 - math.exp(-u / .07)) + .13 * math.exp(-u / .30) * math.sin(u * 13)
    u2 = t - bt(62.3)
    if u2 > 0:
        a += .07 * (1 - math.exp(-u2 / .12)) + .06 * math.exp(-u2 / .3) * math.sin(u2 * 14)
    u3 = t - HIT
    if u3 > 0:
        a += .05 * math.exp(-u3 / .4) * math.sin(u3 * 12)
    return a


def flicker(t, n):
    """The lights on the string and the tree stutter while it is yanked."""
    return SNAGGED <= t < SNAGGED + .7 and int((t - SNAGGED) * 24 + n * 1.7) % 3 != 0


def lit(t, n):
    return ((int((t - B0) / BEAT) + n) % 2 == 0 or t >= HIT) and not flicker(t, n)


def tree(d, k, t):
    X, Z = TREE
    x, y = CAM.pt(X, Z)
    x, y, h = x * k, y * k, CAM.foc / Z * 2.42 * k
    a = tree_lean(t)
    ca, sa = math.cos(a), math.sin(a)
    R = lambda px, py: (x + px * h * ca + py * h * sa, y - py * h * ca + px * h * sa)
    ink = (20, 36, 28)
    lw = max(2, int(3 * k))
    d.ellipse([x - .24 * h, y - .035 * h, x + .24 * h, y + .035 * h], fill=(60, 52, 78))
    d.polygon([R(-.045, 0), R(.045, 0), R(.045, .14), R(-.045, .14)], fill=(110, 76, 50), outline=ink)
    tiers = [(.10, .48, .30), (.28, .68, .245), (.46, .84, .185), (.64, .97, .125)]
    for j, (b, tp, hw) in enumerate(tiers):
        pts = [R(0, tp)]
        pts += [R(hw * .5, b + (tp - b) * .42), R(hw, b)]
        for s in range(5, -6, -2):
            pts += [R(hw * s / 6, b - .028), R(hw * (s - 1) / 6, b + .006)]
        pts += [R(-hw, b), R(-hw * .5, b + (tp - b) * .42)]
        d.polygon(pts, fill=(30, 126, 64) if j % 2 == 0 else (36, 142, 74))
        d.line(pts + [pts[0]], fill=ink, width=lw, joint='curve')
    rng = np.random.default_rng(5)
    for n in range(30):
        b, tp, hw = tiers[n % 4]
        v = rng.uniform(.05, .72)
        px, py = rng.uniform(-1, 1) * hw * (1 - v) * .86, b + (tp - b) * v
        c = XM[n % 5] if lit(t, n) else tuple(int(v_ * .45) for v_ in XM[n % 5])
        cx, cy = R(px, py)
        r = .019 * h
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=c, outline=ink, width=max(1, int(1.6 * k)))
    cx, cy = R(0, .985)
    pts = [(cx + (.07 if i % 2 == 0 else .03) * h * math.sin(i * math.pi / 5 + a), cy - (.07 if i % 2 == 0 else .03) * h * math.cos(i * math.pi / 5 + a)) for i in range(10)]
    d.polygon(pts, fill=(255, 214, 64), outline=ink)


def string(img, k, W3, t, off=0):
    """The string of lights drawn along W3 (room points): a white flex, dark edged, with fat coloured bulbs."""
    P2 = CAM_ARR(W3) * k
    d = ImageDraw.Draw(img)
    sc = [tuple(p) for p in P2]
    d.line(sc, fill=(24, 22, 30), width=max(4, int(11 * k)), joint='curve')
    d.line(sc, fill=(248, 246, 238), width=max(2, int(6 * k)), joint='curve')
    L = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(W3, axis=0), axis=1))])
    for n, s in enumerate(np.arange(.10, L[-1], .19)):
        x, y = np.interp(s, L, P2[:, 0]), np.interp(s, L, P2[:, 1])
        z = np.interp(s, L, W3[:, 2])
        r = 40 / z * k
        c = XM[(n + off) % 5] if lit(t, n + off) else tuple(int(v * .5) for v in XM[(n + off) % 5])
        d.ellipse([x - r, y - r * 1.05, x + r, y + r * 1.05], fill=c, outline=(24, 22, 30), width=max(1, int(2.4 * k)))
        d.ellipse([x - r * .5, y - r * .6, x - r * .05, y - r * .15], fill=(255, 255, 255))


def CAM_ARR(W3):
    z = np.maximum(W3[:, 2], .3)
    return np.stack([540 + CAM.foc * W3[:, 0] / z, 820 + CAM.foc * (1.6 - W3[:, 1]) / z], 1)


# ================================================================================================ the picture
SS = 1
_BG = {}
WASH = S.WASH


def set_ss(v):
    global SS
    SS = v
    OLD.set_ss(v)


def beat_env(t):
    ph = ((t - B0) % BEAT)
    return math.exp(-ph / .13)


def static_room(k):
    if k not in _BG:
        img = S.room(CAM).convert('RGBA').copy()
        OLD.reform_sign(img)
        d = ImageDraw.Draw(img)
        for n in range(14):
            x = (760 + n * 21) * k
            d.line([(x, 470 * k), (x + 10 * k, 458 * k)], fill=XM[n % 5], width=max(2, int(5 * k)))
        d.ellipse([1020 * k, 440 * k, 1068 * k, 488 * k], outline=(30, 120, 60), width=max(2, int(8 * k)))
        _BG[k] = img
    return _BG[k]


def fairy(d, k, t):
    for x0, x1 in ((-20, 540), (540, 1100)):
        pts = [(x0 + (x1 - x0) * u / 24, 700 + 46 * math.sin(math.pi * u / 24)) for u in range(25)]
        d.line([(x * k, y * k) for x, y in pts], fill=(30, 30, 34), width=max(1, int(3 * k)))
        for n, (x, y) in enumerate(pts[1:-1:2]):
            c = XM[n % 5] if lit(t, n) else tuple(int(v * .45) for v in XM[n % 5])
            d.ellipse([(x - 7) * k, (y + 2) * k, (x + 7) * k, (y + 20) * k], fill=c, outline=(30, 30, 34))


def lights(a, t, k, e, spots):
    """The office lights down, beams sweeping, pools on the floor, all brighter on the beat; never a white-out."""
    H, W = a.shape[:2]
    n = int((t - B0) / BEAT)
    c = np.array(WASH[(n // 2) % 4], np.float32)
    drop = t >= bt(35) - .01
    held = bt(33.75) <= t < bt(35) - .01                  # the held breath: the room goes nearly dark
    dim = np.array((.40, .35, .52)) * (.55 if held else 1.0)
    a *= (dim + c / 255 * (.10 + .10 * e) * (0 if held else 1))[None, None]
    lay = np.zeros((H // 2, W // 2, 3), np.uint8)
    q = k / 2
    pw = 0 if held else (.44 if drop else .32) + .42 * e
    for i in range(7):
        cx = (90 + 150 * i)
        ang = math.sin((t - B0) * math.pi / (2 * BEAT) + i * 1.05) * (.42 if drop else .26) + (i - 3) * -.05
        ln, w = 1700, 78
        bx, by = cx + math.sin(ang) * ln, 500 + math.cos(ang) * ln
        col = np.array(WASH[(i + n) % 4]) * pw * .62
        tmp = np.zeros_like(lay)
        cv2.fillConvexPoly(tmp, (np.array([(cx - 8, 500), (cx + 8, 500), (bx + w, by), (bx - w, by)]) * q * 16).astype(np.int32), tuple(float(v) for v in col), cv2.LINE_AA, 4)
        lay = cv2.add(lay, tmp)
    for i, (X, Z) in enumerate(spots):
        x, y = CAM.pt(X, Z)
        r = .62 * CAM.foc / Z
        tmp = np.zeros_like(lay)
        cv2.ellipse(tmp, (int(x * q), int(y * q)), (int(r * q), int(r * .30 * q)), 0, 0, 360, tuple(float(v * (.10 if held else .40 + .45 * e)) for v in WASH[(i + n // 2 + 1) % 4]), -1, cv2.LINE_AA)
        lay = cv2.add(lay, tmp)
    g = cv2.resize(lay, (W, H)).astype(np.float32)
    a[:] = 255 - (255 - a) * (1 - g / 255)


def shadows(a, people, k):
    lay = np.zeros((a.shape[0] // 2, a.shape[1] // 2), np.uint8)
    q = k / 2
    for p in people:
        J = p['J']
        for n, r, s in (('ballL', 78, .5), ('ballR', 78, .5), ('P', 190, .34), ('T0', 170, .3), ('H', 120, .26)):
            v = J[n]
            if n in ('T0', 'H') and v[1] > 500:
                continue
            w = D.to_world(np.array([v[0], 0, v[2] - (10 if n[0] == 'b' else 0)]), p['X'], p['Z'])
            x, y = CAM.pt(w[0], w[2])
            f = CAM.foc * U / w[2]
            h = max(0.0, 1 - max(0, v[1]) / (120 if n[0] == 'b' else 1500 if J['P'][1] > 380 else 420))
            tmp = np.zeros_like(lay)
            cv2.ellipse(tmp, (int(x * q), int(y * q)), (max(1, int(r * f * q)), max(1, int(r * .30 * f * q))), 0, 0, 360, int(255 * s * h), -1, cv2.LINE_AA)
            lay = np.maximum(lay, tmp)
    m = cv2.resize(lay, (a.shape[1], a.shape[0])).astype(np.float32)[..., None] / 255
    a *= 1 - m


def rim(rgb, ib, t, e, k):
    """Coloured light on the edges of the people, from the two sides, hardest on the beat; faces only touched."""
    n = int((t - B0) / BEAT)
    who = np.where(ib > 0, (ib - 1) // D.NP + 1, 0).astype(np.int16)
    head = np.isin((ib - 1) % D.NP, (D.PID['head'],)) & (ib > 0)
    out = rgb.astype(np.float32)
    r = max(2, int(7 * k))
    for sg, c in ((1, WASH[(n + 1) % 4]), (-1, WASH[(n + 3) % 4])):
        sh = np.zeros_like(who)
        if sg > 0:
            sh[r // 3:, r:] = who[:-(r // 3) or None, :-r]
        else:
            sh[r // 3:, :-r] = who[:-(r // 3) or None, r:]
        m = ((who > 0) & (sh != who)).astype(np.float32) * (.42 + .5 * e)
        m[head] *= .45
        m = m[..., None]
        out = out * (1 - m) + (np.array(c, np.float32) * .75 + 64) * m
    return out


def picture(t, only=None):
    k = float(SS)
    img = static_room(k).copy()
    d = ImageDraw.Draw(img)
    fairy(d, k, t)
    tree(d, k, t)
    on = t < HIT - 1e-6
    S.ring_lights(img, CAM, S.song_clock(t) if on else None)
    ppl = people_at(t)
    four = [p for p in ppl if p['J']['who'] in FOUR]
    a = np.array(img.convert('RGB')).astype(np.float32)
    e = beat_env(t) if on else 0.0
    if on:
        lights(a, t, k, e, [(p['J']['P'][0] * U, ZREF - p['J']['P'][2] * U) for p in four])
    neon(a, t, k)
    shadows(a, ppl, k)
    bg = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    path = string_path(t)
    q = 2 if SS == 1 else 1                               # people are drawn at twice the size and brought down
    H, W = a.shape[:2]
    back, front = split_string(path, t)
    for s, off in back:
        string(bg, k, s, t, off)
    cam = D.Cam(scale=k * q)
    cb, ib, _ = D.render((W * q, H * q), cam, ppl, t)
    if on:
        fc = rim(cb, ib, t, e, k * q)
        c = np.array(WASH[(int((t - B0) / BEAT) // 2) % 4], np.float32)
        held = bt(33.75) <= t < bt(35) - .01
        far = ib > D.NP * 4                                # the staff stand in the dark behind
        w4 = .12 if held else .07
        fc = np.where(far[..., None], fc * (.42 if held else .66) + c * .10, fc * ((.74 if held else .95) - w4) + c * w4)
        fc = np.clip(fc, 0, 255)
    else:
        fc = cb.astype(np.float32)
    cover = (ib != 0)[..., None].astype(np.float32)
    if q == 2:
        rs = lambda m: cv2.resize(m, (W, H), interpolation=cv2.INTER_AREA)
        col, cov = rs(fc * cover), rs(cover)[..., None]
    else:
        col, cov = fc * cover, cover
    out = np.asarray(bg).astype(np.float32) * (1 - cov) + col
    done_ = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).convert('RGBA')
    if COVER.REC[0] is None:
        im = done_
    else:                                                 # the clipping check is watching: everybody laid down one by one, far to
        im = bg.convert('RGBA')                           # near, each at their own depth (the picture comes out the same)
        w = np.where(ib[::q, ::q] > 0, (ib[::q, ::q] - 1) // D.NP, -1)
        for i in sorted(range(len(ppl)), key=lambda i: ppl[i]['J']['P'][2]):
            with COVER.person(im, ppl[i]['J']['who'], float(ZREF - ppl[i]['J']['P'][2] * U)):
                im.paste(done_, (0, 0), Image.fromarray(((w == i) * 255).astype(np.uint8)))
        im.paste(done_, (0, 0))
    for s, off in front:
        string(im, k, s, t, off)
    u = (t - SNAGGED) * FPS
    if -.01 < u < 5:                                      # four drawings of comic snap where the string stops his foot
        x, y = CAM_ARR(foot_at(t)[None])[0] * k
        d = ImageDraw.Draw(im)
        r0, r1 = (44 + 9 * u) * k, (92 + 15 * u) * k
        for a_ in (-160, -112, -64, -16, 32):
            c, s_ = math.cos(math.radians(a_)), math.sin(math.radians(a_))
            d.line([(x + r0 * c, y + r0 * s_), (x + r1 * c, y + r1 * s_)], fill=(20, 16, 26), width=max(4, int(15 * k)))
            d.line([(x + r0 * c, y + r0 * s_), (x + r1 * c, y + r1 * s_)], fill=(255, 236, 90), width=max(2, int(8 * k)))
    return im


def split_string(path, t):
    """What of the string lies behind the people and what crosses in front of Jenrick's leg: by its depth beside his foot."""
    if len(path) == 1:
        return path, []
    z = foot_at(t)[2] + .10
    back, front = [], []
    for w, off in path:
        near = w[:, 2] < z
        if t >= HIT + .3:
            near[:] = False
        c = int(np.argmax(near)) if near.any() else len(w)
        if off:                                          # the loose end starts at his foot
            (front if near.any() else back).append((w, off))
            continue
        if c > 0:
            back.append((w[:c + 1], off))
        if c < len(w) - 1:
            front.append((w[c:], off + int(np.linalg.norm(np.diff(w[:c + 1], axis=0), axis=1).sum() / .19)))
    return back, front


THANKS = OLD.THANKS


def thanks(img):
    k = img.size[0] / 1080
    f = OLD._font(int(60 * k))
    d = ImageDraw.Draw(img)
    x0, y0, x1, y1 = f.getbbox(THANKS)
    d.text(((img.size[0] - x1 + x0) / 2 - x0, 1430 * k - y0), THANKS, font=f, fill=(255, 255, 255), stroke_width=max(2, int(6 * k)), stroke_fill=(16, 12, 26))


def overlay(img, t):
    img = img.convert('RGBA')
    thanks(img)
    return img


SHOTS = [('dance', 0.0, DUR)]


def shot_of(t):
    return 'dance'


def caption_at(t):
    return None


def cam_for(t):
    return OLD.CAM3D


def frame_image(t):
    return overlay(picture(t), t)


def sheet(out, times, w=400, crop=None):
    from multiprocessing import Pool
    tracks()
    with Pool(4) as p:
        ims = p.map(_one, times)
    if crop:
        ims = [m.crop(crop) for m in ims]
    h = int(w * ims[0].height / ims[0].width)
    n = min(5, len(ims))
    s = Image.new('RGB', (w * n, (h + 26) * ((len(ims) + n - 1) // n)), (20, 20, 20))
    for i, (t, m) in enumerate(zip(times, ims)):
        x, y = i % n * w, i // n * (h + 26)
        s.paste(m.resize((w, h), Image.LANCZOS), (x, y + 26))
        ImageDraw.Draw(s).text((x + 6, y + 4), f'{t:.2f}s  beat {(t - B0) / BEAT:.2f}', fill=(255, 255, 255), font_size=16)
    s.save(out, quality=90)
    print(out, s.size)


def _one(t):
    set_ss(1)
    return frame_image(t).convert('RGB')


# ================================================================================================ the sound
def soundtrack(stems=False):
    """The song, cut dead on the hit; then only bodies landing, a baubled tree shivering, and the sign's last buzz."""
    n = int((DUR + .3) * SR)
    mix = np.zeros(n)
    song = OLD.load_song()
    s1 = min(len(song), int(HIT * SR))
    seg = song[:s1].copy() * .9
    f = int(.006 * SR)
    seg[-f:] *= np.linspace(1, 0, f)
    mix[:len(seg)] += seg
    rng = np.random.default_rng(21)

    def add(x, t, g=1.0):
        i = int(t * SR)
        x = x[:max(0, n - i)]
        mix[i:i + len(x)] += x * g
    add(OLD.thud(rng, .8), HIT, 1.0)
    for w, h in (('jenrick', .9), ('farage', 1.15), ('braverman', .8), ('tice', .85)):
        add(OLD.thud(rng, h), FALLS[w]['t0'] + FALLS[w]['T'])
    for i in range(16):                                   # baubles, shivering
        t = np.arange(int(.12 * SR)) / SR
        add(np.sin(2 * np.pi * rng.uniform(3000, 5200) * t) * np.exp(-t * 60) * .035, HIT + .10 + rng.uniform(0, .9))
    t = np.arange(int((DUR - HIT - .05) * SR)) / SR         # the sign: a mains buzz that gutters with the letters
    buzz = np.sign(np.sin(2 * np.pi * 100 * t)) * .5 + np.sin(2 * np.pi * 200 * t) * .4
    env = np.array([np.mean([neon_on(HIT + v, li, i) for li, i in ((0, 1), (0, 8), (1, 2), (1, 9))]) for v in np.arange(0, DUR - HIT, 1 / 48)])
    add(buzz * np.interp(t, np.arange(len(env)) / 48, env) * .022, HIT + .02)
    end = int(DUR * SR)
    mix, g = MA.master(mix, end)
    mix[end:] = 0
    return (mix, mix * 0, mix) if stems else mix


# ================================================================================================ the promises, measured
def numbers():
    tr = tracks()
    ts = [i / FPS for i in range(FIRST, LAST)]
    N = {}
    for who in FOUR:
        ln = line_of(who)
        end = bt(60) if who == 'jenrick' else CLIP - .3 if who == 'tice' else bt(63.5)
        b, hits = 4, []
        for v, n, how in ROUTINE:
            v = RIPPLE[who] if v == 'ripple' else v
            if v >= 4 and v == int(v) and not how.get('smooth') and bt(v) < end - .2 and v not in (58,):
                hits.append(bt(v))
        r = M.measure(who, ln, bt(4), end, hits)
        N[who] = r
        print(who, 'length change %', round(max(r['bones'].values()) * 100, 3), '| planted foot slide cm', round(r['slide'], 2), '| fastest cm/drawing', round(r['fastest']))
        late = [(round((h - B0) / BEAT, 1), round(x * 1000)) for h, x in zip(hits, r['land']) if abs(x) > 1.05 / FPS]
        print('   hits', len(hits), 'off by more than a drawing (ms):', late)
        print('   bars (chest turn, hips turn, weight):', [(b_[0], round(b_[1]), round(b_[2]), round(b_[3], 1), round(b_[4], 1)) for b_ in r['bars'] if b_[1] < 25 or b_[2] < 12 or b_[4] - b_[3] < .25] or 'every bar turns and shifts')
    print('clipping:')
    import collections
    c = collections.defaultdict(list)
    for i, t in enumerate(ts):
        ppl = [(w, tr[w][i]['J'], 0, ZREF) for w in FOUR]
        for a, p, b, o, g in D.clashes(ppl):
            c[a, p, b, o].append(((t - B0) / BEAT, g * 100))
    for k_, v in sorted(c.items(), key=lambda z: -max(g for _, g in z[1]))[:40]:
        w = max(v, key=lambda z: z[1])
        print('  ', *k_, f'{len(v)} drawings, beats {v[0][0]:.1f}-{v[-1][0]:.1f}, worst {w[1]:.1f} cm at beat {w[0]:.2f} (t {bt(w[0]):.2f})')


def _faces(t):
    ppl = [p for p in people_at(t, False)]
    cam = D.Cam(scale=.5)
    size = (540, 960)
    _, ib, _ = D.render(size, cam, ppl, t)
    out = {}
    for i, p in enumerate(ppl):
        _, ia, _ = D.render(size, cam, [dict(p)], t)
        full = (ia == D.PID['head'])
        # what of the face lies inside the frame's width at all
        c = cam.pts(D.to_world(p['J']['H'], p['X'], p['Z']))
        r = 105 * U * 700 / c[2]
        inside = min(1.0, max(0.0, (min(540, c[0] + r) - max(0, c[0] - r)) / (2 * r)))
        out[p['J']['who']] = float((full & (ib == D.PID['head'] + i * D.NP)).sum() / max(1, full.sum())) * inside
    return out


def faces():
    """How much of each face is seen: the share of drawings on which at least 85% of it is clear."""
    from multiprocessing import Pool
    tracks()
    ts = [i / FPS for i in range(FIRST, LAST, 4)]
    with Pool(4) as p:
        F = p.map(_faces, ts)
    for w in FOUR:
        d = [(t, f[w]) for t, f in zip(ts, F) if t < bt(62)]
        bad = [round((t - B0) / BEAT, 1) for t, f in d if f < .85]
        print(w, f'clear {100 * sum(f >= .85 for _, f in d) / len(d):.0f}% of the dance; mean {100 * np.mean([f for _, f in d]):.0f}%; in the heap at the end {F[-1][w] * 100:.0f}%; hidden at beats', bad)


def main():
    a = sys.argv[1:]
    if a[0] == 'sheet':
        crop = tuple(int(v) for v in a[a.index('--crop') + 1].split(',')) if '--crop' in a else None
        ts = [float(x) for x in a[2:] if x.replace('.', '').isdigit()]
        sheet(a[1], ts, crop=crop)
    elif a[0] == 'numbers':
        if 'faces' not in a:
            numbers()
        if 'body' not in a:
            faces()
    elif a[0] == 'final':
        small = '--small' in a
        tracks()
        E.render(NAME, a[1], size=(720, 1280) if small else (1080, 1920), ss=1 if small else 2, fps=FPS, dur=DUR,
                 picture=picture, overlay=overlay, shot_of=shot_of, sound=soundtrack, write_wav=MA.write_wav, set_ss=set_ss, crf=21 if small else 18,
                 stamp=False if '--nostamp' in a else None,
                 span=(float(a[a.index('--span') + 1]), float(a[a.index('--span') + 2])) if '--span' in a else (START, DUR))


if __name__ == '__main__':
    main()
