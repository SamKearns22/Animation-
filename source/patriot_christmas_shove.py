#!/usr/bin/env python3
"""MAP  patriot_christmas_shove: shot 1 (The Patriot Christmas Special, 23 Dec), flat 2D: he barges along the queue side on,
the camera sliding with him, until we arrive at Santa. 24 drawings a second, because the camera moves.

  X0, V, px(t) .......... where he starts, his speed (the kit's brisk walk, feet never sliding), where he is at t
  QUEUE ................. one row a grown-up: place, how he moves them ('shoulder', 'sweep', 'brush'), how far they go, which way
                          they face before / as he comes / after, their hands and faces
  KIDS .................. one row a child: before, as he comes, after; one is snatched clear by their mum
  hit(r) ................ when he reaches somebody (his chest at theirs)
  grown(r, t) ........... a grown-up at t: waiting, looking round, knocked (two staggered steps, feet planted between), glaring
  picture(t) ............ the frame at t (the clip's own clock)

    python3 source/patriot_christmas_shove.py clip OUT.mp4 | strip OUT.jpg [T0 T1 N] | at T OUT.png
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import moves as M                       # noqa: E402
import patriot_christmas as P           # noqa: E402
import patriot_christmas_leap as L      # noqa: E402
from patriot_christmas_leap import keys, smooth, bounce    # noqa: E402

FILM, V, C = P.FILM, P.V, P.C
FPS = 24
SMOOTH_WHY = 'the camera slides along the queue: at 12 a second it judders'
U = 0.00152
X0, LANE = -8.95, 3.5
SP = M.GAITS['brisk']['sps'] * M.GAITS['brisk']['step'] * 1.78 / 1.75
DUR = 5.25
SHOTS = [('1', 0.0, DUR)]
GAP = .46                               # his chest to theirs when he meets them, metres

_setup = L._setup


def shot_of(t):
    return '1'


def px(t):
    return X0 + SP * t


def when(x):
    return (x - X0) / SP


# ------------------------------------------------------------------------------------------------ hands
def _j(name):
    return C.who(name)[1]


HANDS = {                               # (L target, R target), the body's own frame; None: hanging at the side
    'rest': (None, None),
    'fling': ((-318, 60, 20), (205, 40, 150)),
    'pitch': ((-130, 190, 215), (150, 160, 200)),
    'protest': ((-105, 95, 215), None),
    'what': ((-205, 215, 130), (205, 205, 130)),
    'fist': (None, (150, -10, 175)),
    'chest': ((-60, 210, 135), None),
    'draw': ((-165, 330, 95), (110, 300, 175)),
    'clasp': ((-22, 250, 130), (22, 250, 130)),
    'cheeks': ((-60, 0, 110), (60, 0, 110)),
}


def solve(j, s, at):
    """A hand to a place with the first natural elbow the drawing kit accepts (its own check, asked before drawing)."""
    import figure as F
    sg = 1 if s == 'R' else -1
    down, err = (.5 * sg, 1.0, -.25), None
    for pole in ((down, 'out') if at[1] < 120 else ('out', down)) + ('depth', 'back'):
        try:
            P.arm(j, s, at, pole)
            V.check_arm3(j, s, 'arm')
            return
        except F.FigureError as e:
            err = e
    raise err


def hands(j, name, a, b, u):
    """Both hands u of the way from pose a to pose b (each solved fresh, so no arm stretches)."""
    j0 = _j(name)
    for i, s in enumerate('LR'):
        p, q = HANDS[a][i], HANDS[b][i]
        rest = j0['wr' + s]
        if p is None and q is None:
            continue
        p, q = p or rest, q or rest
        at = tuple(m + (n - m) * u for m, n in zip(p, q))
        solve(j, s, at)


def body_xz(yaw, dx, dd):
    """Metres across the picture and away from us, as (x, z) in the body's own frame (facing left the drawing is flipped)."""
    deg, mirror = V.drawn_snap(yaw)
    a = math.radians(deg)
    sx, near = (-dx if mirror else dx) / U, -dd / U
    return sx * math.cos(a) - near * math.sin(a), sx * math.sin(a) + near * math.cos(a)


# ------------------------------------------------------------------------------------------------ the queue
CROSS = dict(frown=.05, brow_up=-.015, corners=-.7)
ANGRY = dict(frown=.06, brow_up=-.02, mouth='v:E')
OUTRAGE = dict(frown=.045, brow_up=.02, wide=.5, mouth='v:O')
IRKED = dict(frown=.03, lid4=.3, corners=-.8)
OW = dict(brow_up=.045, wide=.7, mouth='v:O')
WAIT = dict(corners=-.1)

QUEUE = [
    # name, x, d, how, (dx, dd) moved, yaw: waiting / as he comes / after, head as he comes, lean at the hit, hands: comes / hit / after, faces: comes / after
    dict(name='dad2', x=-7.72, d=3.56, how='shoulder', go=(.34, .40), yaw=(45, 45, 45), head=(None, 0, 90), lean=17, hands=('rest', 'pitch', 'fist'), face=(WAIT, ANGRY), see=.10, back=.62),
    dict(name='mum1', x=-6.62, d=3.90, how='brush', go=(.10, .10), yaw=(45, -45, 45), head=(None, None, 90), lean=-6, hands=('draw', 'draw', 'draw'), face=(OW, CROSS), see=.62, back=.50),
    dict(name='dad1', x=-5.42, d=3.58, how='sweep', go=(.42, .42), yaw=(45, -45, -45), head=(None, None, 45), lean=-17, hands=('what', 'fling', 'what'), face=(IRKED, OUTRAGE), see=.70, back=.70),
    dict(name='mum2', x=-4.22, d=3.62, how='shoulder', go=(.26, .36), yaw=(45, -45, 45), head=(None, None, 90), lean=-13, hands=('protest', 'fling', 'chest'), face=(CROSS, OUTRAGE), see=.80, back=.60),
    dict(name='dad3', x=-3.32, d=3.60, how='sweep', go=(.30, .42), yaw=(45, 45, 45), head=(None, -45, 90), lean=16, hands=('rest', 'pitch', 'what'), face=(IRKED, OUTRAGE), see=.55, back=.62),
    dict(name='mum3', x=-2.62, d=3.74, how='brush', go=(.16, .24), yaw=(45, 45, 45), head=(None, -45, 90), lean=9, hands=('rest', 'clasp', 'rest'), face=(IRKED, IRKED), see=.75, back=.45),
]
KIDS = [
    dict(name='kid5', x=-7.98, d=3.14, yaw=(45, -45, 45), face=(WAIT, dict(brow_up=(.05, 0.0), wide=.5), dict(brow_up=(.05, 0.0), wide=.3, corners=-.4)), hands=('rest', 'clasp'), go=(.06, -.02)),
    dict(name='kid2', x=-6.98, d=3.52, yaw=(45, -45, 45), face=(WAIT, dict(wide=.9, brow_up=.05, mouth='v:O'), dict(corners=-1.0, brow_up=.02, tears=.8)), hands=('rest', 'rest'), go=(.10, .24), early=.55),
    dict(name='kid1', x=-5.00, d=3.13, yaw=(45, -45, 45), face=(WAIT, dict(wide=.7, brow_up=.04), dict(wide=1.0, brow_up=.055, mouth='v:O')), hands=('rest', 'cheeks'), go=(.10, -.02)),
    dict(name='kid4', x=-4.02, d=3.13, yaw=(45, -45, 45), face=(WAIT, dict(brow_up=(.05, 0.0), wide=.3, corners=-.3), dict(brow_up=(.05, 0.0), wide=.5, corners=-.5)), hands=('rest', 'rest'), go=(.05, -.01)),
    dict(name='kid3', x=-2.92, d=3.15, yaw=(45, -45, 45), face=(WAIT, dict(wide=.9, brow_up=.05), dict(wide=.9, brow_up=.05, mouth='v:O')), hands=('rest', 'clasp'), go=(.08, -.02)),
]


def hit(r):
    return when(r['x'] - GAP)


def step(q, a, b):
    """A foot's own move, 0 to 1 between a and b seconds after the hit, and how high it is lifted."""
    u = max(0.0, min(1.0, (q - a) / (b - a)))
    return smooth(u), math.sin(math.pi * u)


def grown(r, t):
    q = t - hit(r)
    name = r['name']
    sp, j = C.who(name)
    k = keys(q, (-.02, 0.0), (.34, 1.0, 'out'))                        # the shove itself: fast away, then steadying
    x, d = r['x'] + r['go'][0] * k, r['d'] + r['go'][1] * k
    came, after = q > -r['see'], q > r['back'] - .12
    yaw = r['yaw'][2] if after else r['yaw'][1] if came else r['yaw'][0]
    head = r['head'][2] if after else r['head'][1] if came else r['head'][0]
    # feet: each stays where it is until its own step
    big = 1.0 if r['how'] != 'brush' else .5
    first, second = ('R', 'L') if r['lean'] < 0 else ('L', 'R')
    for s, (a, b) in ((first, (.02, .20)), (second, (.16, .38))):
        u, up = step(q, a, b)
        # how far this foot is behind (or ahead of) where the body has got to
        ex, ed = r['go'][0] * (u - k), r['go'][1] * (u - k)
        bx, bz = body_xz(yaw, ex, ed)
        fx, fy, fz = j['foot' + s]
        j['foot' + s] = (fx + bx, fy - 70 * up * big, fz + bz + (22 if s == 'L' else -22))
        j['toe' + s] = 14.0 * up
    j['bob'] = 16 * big * bounce(q, .16, 1.6) + 4
    lean = r['lean'] * keys(q, (-.02, 0.0), (.10, 1.0, 'out'), (.30, .75), (.62, -.12), (.85, 0.0))
    j['lean'] = lean + 2.5 * smooth((q - r['back']) / .25) * (1 if name != 'mum3' else 0)
    j['nod'] = keys(q, (0, 0.0), (.08, -1.6 if r['lean'] > 0 else 2.0, 'out'), (.35, 0.0))
    # hands: waiting, as he comes, thrown by the shove, then their own answer
    comes, thrown, own = r['hands']
    if q < 0:
        hands(j, name, 'rest', comes, smooth((q + r['see'] - .12) / .3))
    elif q < r['back'] - .10:
        hands(j, name, comes, thrown, keys(q, (0, 0.0), (.12, 1.0, 'out')))
    else:
        hands(j, name, thrown, own, smooth((q - r['back'] + .10) / .30))
    if q < -r['see']:
        face = WAIT
    elif q < 0:
        face = r['face'][0]
    elif q < r['back'] - .15:
        face = OW
    else:
        face = r['face'][1]
        if face.get('mouth') and (q * 5.2) % 1 > .62:                  # shouting after him, not one held shape
            face = dict(face, mouth='v:AI')
    return P.stand(name, x, d, yaw, 0.0, j, head_yaw=head, **face)


def child(r, t):
    m = next(g for g in QUEUE if abs(g['x'] - r['x']) == min(abs(h['x'] - r['x']) for h in QUEUE))
    h = when(r['x'] - .30)
    e = r.get('early', .16)
    q = t - h
    k = keys(q, (-e, 0.0), (-e + .30, 1.0, 'out'))
    x, d = r['x'] + r['go'][0] * k, r['d'] + r['go'][1] * k
    sp, j = C.who(r['name'])
    came, after = q > -.62, q > .34
    yaw = r['yaw'][2] if after else r['yaw'][1] if came else r['yaw'][0]
    j['lean'] = -7 * keys(q, (-e, 0.0), (-e + .16, 1.0, 'out'), (.45, .5), (.9, 0.0))
    j['bob'] = 10 * keys(q, (-e, 0.0), (-e + .14, 1.0, 'out'), (.5, .3), (.9, 0.0))
    u = smooth((q + e) / .26)
    if r.get('early'):                                                  # snatched back: small quick feet
        w = max(0.0, 1 - abs((q + e) / .30 * 2 - 1))
        j['footL'] = (j['footL'][0], j['footL'][1] - 40 * w, j['footL'][2] + 30 * w)
    hands(j, r['name'], *r['hands'], u)
    face = r['face'][2] if q > .20 else r['face'][1] if came else r['face'][0]
    return P.stand(r['name'], x, d, yaw, 0.0, j, **face)


# ------------------------------------------------------------------------------------------------ The Patriot
WORDS = [(.30, .42, 'AI'), (.42, .52, 'U'), (.52, .62, 'AI'), (.66, .80, 'etc'), (.80, 1.12, 'E'),           # stand-in: out of the way
         (2.02, 2.32, 'U'), (2.42, 2.58, 'E'), (2.58, 2.86, 'O'),                                              # move, traitors
         (3.36, 3.46, 'E'), (3.50, 3.58, 'E'), (3.62, 3.80, 'O'), (3.80, 4.10, 'etc')]                         # this is important


def patriot(t):
    sp, _ = C.who('patriot')
    j = M.gait(sp, t, 'brisk')
    lean, reach, side = 7.0, 0.0, 0.0
    for r in QUEUE:
        q = t - hit(r)
        if r['how'] == 'shoulder':                                      # he drops the shoulder into it
            a = keys(q, (-.26, 0.0), (0.0, 1.0, 'in'), (.12, .9), (.45, 0.0))
            lean += 10 * a
            side = max(side, a)
        elif r['how'] == 'sweep':                                       # an arm on the chest, then swept aside
            reach = max(reach, keys(q, (-.30, 0.0), (-.02, 1.0), (.20, 1.0), (.52, 0.0)))
            lean += 5 * keys(q, (-.2, 0.0), (0.0, 1.0), (.4, 0.0))
            if -.30 < q < .52:
                out = keys(q, (0.0, 0.0), (.22, 1.0, 'out'))
                aim = (-128 - 30 * out, 150 + 25 * out, 262 - 45 * out)
    j['lean'] = lean
    if reach > 0:
        w = j['wrL']
        solve(j, 'L', tuple(m + (n - m) * reach for m, n in zip(w, aim)))
    if side > 0:                                                        # the near arm tucked across his front, the shoulder leads
        w = j['wrL']
        solve(j, 'L', tuple(m + (n - m) * side for m, n in zip(w, (-96, 235, 150))))
    face = dict(frown=.05, brow_up=-.02)
    m = next((s for a, b, s in WORDS if a <= t < b), None)
    if m:
        face['mouth'] = 'v:' + m
    if t > 4.45:                                                        # he sees him
        face = dict(brow_up=.035, wide=.55 * smooth((t - 4.45) / .15))
    return P.stand('patriot', px(t), LANE, 90, 0.0, j, **face)


def waiting(t):
    """Santa smiling for the next child, then he sees what is coming; so does she."""
    s = smooth((t - 4.62) / .16)
    return [P.santa_sits(smile=.6 * (1 - s), corners=.5 - .9 * s, brow_up=.04 + .015 * s, wide=.3 + .6 * s, look=-1.0, mouth='v:O' if s > .8 else None, lean=-4 - 3 * s),
            P.elf(look=-1.0 if t > 4.4 else -.2, wide=.35 + .5 * smooth((t - 4.4) / .15))]


def cam_at(t):
    """A little ahead of him; at the end it lets the chair in."""
    return px(t) + .17 + .07 * smooth((t - 3.6) / 1.4)


def actors(t):
    c = cam_at(t)
    got = [grown(r, t) for r in QUEUE if abs(r['x'] - c) < 2.4] + [child(r, t) for r in KIDS if abs(r['x'] - c) < 2.2]
    return got + [patriot(t)] + (waiting(t) if c > -3.1 else [])


def picture(t):
    return P.frame('side', actors(t), at=cam_at(t))


if __name__ == '__main__':
    L.main(sys.modules['__main__'], sys.argv)
