#!/usr/bin/env python3
"""MAP  patriot_christmas_shove: shot 1 (The Patriot Christmas Special, 23 Dec), flat 2D: the queue, the camera still on it;
he comes in from our left barging through, the camera picks him up and keeps him in the middle until we arrive at Santa.
24 drawings a second, because the camera moves.

  X0, V, px(t) .......... where he starts, his speed (the kit's brisk walk, feet never sliding), where he is at t
  QUEUE ................. one row a grown-up: place, how he moves them ('shoulder', 'sweep', 'brush'), how far they go, which way
                          they face before / as he comes / after, their hands and faces
  KIDS .................. one row a child: before, as he comes, after; one is snatched clear by their mum
  CROWD, cam_at(t) ...... the camera: still on the front of the queue, then him in the middle (Sam, 23 Dec: note 15)
  WORDS, POINT, FACES ... the clock: a stand-in for Sam's voice, the pointing finger ("traitors"), his face beat by beat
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
X0, LANE = -9.56, 3.62               # he starts out of the picture on our left
PHASE = -.134                           # his step's own clock, set so that his right foot is behind him where shot 2 leaps
SP = M.GAITS['brisk']['sps'] * M.GAITS['brisk']['step'] * 1.78 / 1.75
END = -1.75                             # where he is when shot 2 takes over (no cut: patriot_christmas.push)
DUR = round((END - X0) / SP * 24) / 24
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
    'reel': ((-318, 60, 20), (120, 330, 130)),
    'pitch': ((-75, 235, 165), (170, 140, 200)),          # thrown forward, the arm on his side caught in close
    'pitch_near': ((-160, 140, 200), (75, 235, 165)),
    'what_far': (None, (205, 205, 130)),
    'protest': ((-105, 95, 215), None),
    'what': ((-205, 215, 130), (205, 205, 130)),
    'fist': (None, (150, -10, 175)),
    'fistL': ((-300, 30, 30), None),
    'chest': ((-60, 210, 135), None),
    'draw': ((-165, 330, 95), (110, 300, 175)),
    'clasp': ((-22, 250, 130), (22, 250, 130)),
    'cheeks': ((-60, 0, 110), (60, 0, 110)),
}


def solve(j, s, at, shape='fist'):
    """A hand to a place with the first natural elbow the drawing kit accepts (its own check, asked before drawing)."""
    import figure as F
    sg = 1 if s == 'R' else -1
    down, err = (.5 * sg, 1.0, -.25), None
    for pole in ((down, 'out') if at[1] < 120 else ('out', down)) + ('depth', 'back'):
        try:
            P.arm(j, s, at, pole, shape)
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
CROSS = dict(frown=.085, brow_up=-.03, corners=-.9, squint=.3)
ANGRY = dict(frown=.09, brow_up=-.035, mouth='v:E')
OUTRAGE = dict(frown=.08, brow_up=-.01, wide=.35, mouth='v:O')
IRKED = dict(frown=.06, brow_up=-.02, lid4=.3, corners=-.9)
OW = dict(brow_up=.045, wide=.7, mouth='v:O')
WAIT = dict(corners=-.1)

# Four families, a gap between each (note 29, Sam, 23 Dec: "more consistent family units (same race per family unless mixed race, all with
# young children)"): dad2 + kid5 | mum1 + dad1 + kid2 | mum2 + kid1 + kid4 | dad3 + mum3 + kid3. Skin and hair in the people file.
FAMILIES = (('dad2', 'kid5'), ('mum1', 'dad1', 'kid2'), ('mum2', 'kid1', 'kid4'), ('dad3', 'mum3', 'kid3'))
QUEUE = [
    # name, x, d, how, go (dx, dd) moved: + dd away from us, yaw: waiting / as he comes / knocked / after, head: as he comes / after,
    # lean at the hit (+ pitched forward), hands: comes / hit / after, faces: comes / after, see: s before the hit, back: s after it
    dict(name='dad2', x=-7.72, d=3.60, how='shoulder', go=(.62, .52), yaw=(45, 45, 45, 45), head=(0, 90), lean=24, hands=('rest', 'pitch', 'fist'), face=(WAIT, ANGRY), see=.10, back=.92),
    dict(name='mum1', x=-6.06, d=4.00, how='brush', go=(.12, .08), yaw=(45, -45, -45, 45), head=(None, 90), lean=-6, hands=('draw', 'draw', 'draw'), face=(OW, CROSS), see=.62, back=.55),
    dict(name='dad1', x=-5.30, d=3.57, how='sweep', go=(.76, .48), yaw=(45, -45, -45, 45), head=(None, 90), lean=-20, hands=('what', 'reel', 'fistL'), face=(IRKED, OUTRAGE), see=.70, back=.98),
    dict(name='mum2', x=-4.22, d=3.64, how='shoulder', go=(.70, .46), yaw=(45, -45, -45, 45), head=(None, 90), lean=-21, hands=('protest', 'fling', 'chest'), face=(CROSS, OUTRAGE), see=.80, back=.90),
    dict(name='dad3', x=-3.00, d=3.64, how='shoulder', go=(.62, .48), yaw=(45, 45, 45, 45), head=(-45, 90), lean=23, hands=('rest', 'pitch', 'what_far'), face=(IRKED, OUTRAGE), see=.55, back=.80),
    dict(name='mum3', x=-1.86, d=3.96, how='brush', go=(.14, .16), yaw=(45, 45, 45, 45), head=(-45, 90), lean=11, hands=('rest', 'clasp', 'rest'), face=(IRKED, IRKED), see=.80, back=.50),
]
KIDS = [
    dict(name='kid5', x=-8.02, d=3.10, yaw=(45, -45, 45), face=(WAIT, dict(brow_up=(.05, 0.0), wide=.5), dict(brow_up=(.05, 0.0), wide=.3, corners=-.4)), hands=('rest', 'clasp'), go=(.04, -.01)),
    dict(name='kid2', x=-6.52, d=3.62, yaw=(45, -45, 45), face=(WAIT, dict(wide=.9, brow_up=.05, mouth='v:O'), dict(corners=-1.0, brow_up=.02, tears=.8)), hands=('rest', 'rest'), go=(.03, .36), early=.60),
    dict(name='kid1', x=-4.50, d=3.10, yaw=(45, -45, 45), face=(WAIT, dict(wide=.7, brow_up=.04), dict(wide=1.0, brow_up=.055, mouth='v:O')), hands=('rest', 'cheeks'), go=(.05, -.01)),
    dict(name='kid4', x=-3.98, d=3.10, yaw=(45, -45, 45), face=(WAIT, dict(brow_up=(.05, 0.0), wide=.3, corners=-.3), dict(brow_up=(.05, 0.0), wide=.5, corners=-.5)), hands=('rest', 'rest'), go=(.05, -.01)),
    dict(name='kid3', x=-2.62, d=3.10, yaw=(45, -45, 45), face=(WAIT, dict(wide=.9, brow_up=.05), dict(wide=.9, brow_up=.05, mouth='v:O')), hands=('rest', 'clasp'), go=(.06, -.01)),
]


def hit(r):
    return when(r['x'] - (GAP + .12 if r['how'] == 'sweep' else GAP))       # a sweep is at arm's length


def step(q, a, b):
    """A foot's own move, 0 to 1 between a and b seconds after the hit, and how high it is lifted."""
    u = max(0.0, min(1.0, (q - a) / (b - a)))
    return smooth(u), math.sin(math.pi * u)


def grown(r, t):
    q = t - hit(r)
    name = r['name']
    sp, j = C.who(name)
    far = r['how'] != 'brush'
    T = .62 if far else .36                                            # how long the shove carries them
    kx, kd = keys(q, (-.02, 0.0), (T, 1.0, 'out')), keys(q, (.02, 0.0), (T * .85, 1.0))
    x, d = r['x'] + r['go'][0] * kx, r['d'] + r['go'][1] * kd
    came, knocked, after = q > -r['see'], q > .02, q > r['back'] - .12
    n = 3 if after else 2 if knocked else 1 if came else 0
    yaw = r['yaw'][n]
    head = r['head'][1] if after else None if knocked else r['head'][0] if came else None
    # feet: each stays where it is until its own step (three staggering steps, or two small ones)
    first, second = ('R', 'L') if r['lean'] < 0 else ('L', 'R')
    plan = {first: ((.00, .17, .55), (.34, .54, 1.0)), second: ((.15, .36, 1.0),)} if far else {first: ((.02, .18, 1.0),), second: ((.14, .34, 1.0),)}
    for s in 'LR':
        u, up = 0.0, 0.0
        for a, b, to in plan[s]:
            w, h = step(q, a, b)
            u, up = u + (to - u) * w, max(up, h)
        bx, bz = body_xz(yaw, r['go'][0] * (u - kx), r['go'][1] * (u - kd))
        fx, fy, fz = j['foot' + s]
        j['foot' + s] = (fx + bx, fy - (80 if far else 36) * up, fz + bz + (22 if s == 'L' else -22))
        j['toe' + s] = 16.0 * up
    j['bob'] = 4 + (26 if far else 9) * keys(q, (0, 0.0), (.16, 1.0, 'out'), (.45, .6), (.75, 0.0))
    j['lean'] = r['lean'] * keys(q, (-.02, 0.0), (.13, 1.0, 'out'), (T * .8, .72), (T + .22, -.10), (T + .42, 0.0)) + 2.5 * smooth((q - r['back']) / .25) * (name != 'mum3')
    if name == POINT[2]:                                               # the finger in her face: she leans away from it
        j['lean'] -= 7 * keys(t, (POINT[0] + .04, 0.0), (POINT[0] + .20, 1.0, 'out'), (hit(r), .6), (hit(r) + .1, 0.0))
    j['nod'] = keys(q, (0, 0.0), (.08, -2.0 if r['lean'] > 0 else 2.4, 'out'), (.45, 0.0))      # the head is left behind for a moment
    # hands: waiting, as he comes, thrown by the shove, then their own answer
    comes, thrown, own = r['hands']
    if q < 0.02:
        hands(j, name, 'rest', comes, smooth((q + r['see'] - .12) / .3))
    elif q < r['back'] - .10:
        hands(j, name, comes, thrown, keys(q, (0, 0.0), (.14, 1.0, 'out')))
    else:
        hands(j, name, thrown, own, smooth((q - r['back'] + .10) / .26))
    if q < -r['see']:
        face = WAIT
    elif q < 0:
        face = r['face'][0]
    elif not after:
        face = OW if name != POINT[2] or q < .30 else dict(wide=.9, brow_up=.055, mouth='v:U', look=0.0)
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
WORDS = [(.72, .84, 'AI'), (.84, .94, 'U'), (.94, 1.04, 'AI'), (1.08, 1.22, 'etc'), (1.22, 1.54, 'E'),       # stand-in: out of the way
         (2.40, 2.68, 'U'), (2.80, 2.96, 'E'), (2.96, 3.24, 'O'),                                              # move, traitors
         (3.84, 3.94, 'E'), (3.98, 4.06, 'E'), (4.10, 4.28, 'O'), (4.28, 4.58, 'etc')]                         # this is important
POINT = (2.80, 3.20, 'dad1')            # the finger goes out, starts back; at whom
SEES = 5.05                             # he sees the chair

# his face, beat by beat: (from, which way his head is, the face); note 13: brows, lids and eyes do it, his mouth only pushes the
# wool; the wide eye is kept for "traitors" and for the chair (note 10)
GLARE = dict(frown=.10, brow_up=-.035, sly=.45)
EFFORT = dict(frown=.11, brow_up=-.04, hate=1, squint=1.0)
SHOUT = dict(frown=.11, brow_up=-.03, wide=.45)
FACES = [(0.0, 90, GLARE), (.70, 45, dict(frown=.10, brow_up=-.03, look=.2)), (1.56, 45, dict(GLARE, look=-.7)),    # on our side of them, and one look back at the dad
         (1.90, 90, GLARE), (2.36, 90, SHOUT), (2.74, 45, dict(SHOUT, look=.7, wide=.7)), (3.30, 90, EFFORT),
         (3.80, 45, dict(frown=.05, brow_up=(.05, -.02), wide=.3, look=.35)),                                # "this is important": eyes open, fixed on where he is going (Sam, 23 Dec: "I don't like the bit where he closes his eyes as he walks")
         (4.30, 45, dict(GLARE, look=.35)), (4.52, 90, EFFORT), (4.86, 90, GLARE),
         (SEES, 90, dict(brow_up=.05, wide=.8)), (SEES + .30, 45, dict(brow_up=.06, wide=.75, look=.45, frown=-.03))]   # the chair: a child's face


def face_at(t):
    """(which way his head is, his face): each new face eased in over a tenth of a second."""
    i = max(k for k, f in enumerate(FACES) if f[0] <= t + 1e-6 or k == 0)
    t0, yaw, face = FACES[i]
    out = dict(face)
    if i:
        u, old = smooth((t - t0) / .10), FACES[i - 1][2]
        for k in ('frown', 'wide', 'sly', 'squint'):
            a, b = old.get(k, 0.0), face.get(k, 0.0)
            if a != b:
                out[k] = a + (b - a) * u
    return yaw, out


def patriot(t):
    sp, _ = C.who('patriot')
    j = M.gait(sp, t + PHASE, 'brisk')
    lean, reach, side, nod = 7.0, 0.0, 0.0, 0.0
    for r in QUEUE:
        q = t - hit(r)
        if r['how'] == 'shoulder':                                      # he drops the shoulder into it
            a = keys(q, (-.26, 0.0), (0.0, 1.0, 'in'), (.12, .9), (.45, 0.0))
            lean += 10 * a
            nod += 1.4 * a
            side = max(side, a)
        elif r['how'] == 'sweep':                                       # an arm on the chest, then swept aside
            reach = max(reach, keys(q, (-.30, 0.0), (-.02, 1.0), (.20, 1.0), (.52, 0.0)))
            lean += 5 * keys(q, (-.2, 0.0), (0.0, 1.0), (.4, 0.0))
            if -.30 < q < .52:
                out = keys(q, (0.0, 0.0), (.22, 1.0, 'out'))
                aim = (128 + 30 * out, 150 + 25 * out, 262 - 45 * out)
    j['lean'] = lean
    j['nod'] = nod - 1.6 * keys(t, (3.76, 0.0), (3.92, 1.0), (4.5, 1.0), (4.62, 0.0))      # chin up: "this is important"
    if reach > 0:
        w = j['wrR']
        solve(j, 'R', tuple(m + (n - m) * reach for m, n in zip(w, aim)))
    if side > 0:                                                        # the near arm tucked across his front, the shoulder leads
        w = j['wrL']
        solve(j, 'L', tuple(m + (n - m) * side for m, n in zip(w, (-96, 235, 150))))
    if POINT[0] - .12 < t < POINT[1] + .22:                             # the accusing finger: thrown out straight, one jab, back
        k = keys(t, (POINT[0] - .12, 0.0), (POINT[0] + .06, 1.0, 'out'), (POINT[1], 1.0), (POINT[1] + .22, 0.0))
        jab = keys(t, (POINT[0] + .10, 0.0), (POINT[0] + .18, 1.0), (POINT[0] + .27, 0.0, 'out'))
        far = L._reach('L', 1.0, .60, -.04, .995 - .05 * jab)
        w = j['wrL']
        solve(j, 'L', tuple(m + (n - m) * k for m, n in zip(w, far)), 'point' if k > .35 else 'fist')
    yaw, face = face_at(t)
    m = next((s for a, b, s in WORDS if a <= t < b), None)
    if m:
        face['mouth'] = 'v:' + m
    elif t > SEES + .30:
        face['mouth'] = 'v:O'                                           # a small breath in
    return P.stand('patriot', px(t), LANE, 90, 0.0, j, head_yaw=yaw if yaw != 90 else None, **face)


def waiting(t):
    """Santa smiling for the next child, with no idea (note 11: no shock before the landing in shot 2); she sees him coming."""
    return [L.santa(t - when(L.X0) + L.UP),                            # shot 2's own Santa: one shot, so one man
            P.elf(look=-1.0 if t > 4.8 else -.2, wide=.35 + .5 * smooth((t - 4.8) / .15))]


CROWD = -7.05                           # the middle of the first people in the queue
CATCH = 1.1                             # how long the camera takes to get up to his speed


def cam_at(t):
    """Still on the crowd; as he barges past its middle it moves off with him, and from then on he is the middle."""
    t0 = when(CROWD) - CATCH / 2                                       # it gathers speed evenly, so it is exactly on him at the end
    q = t - t0
    if q <= 0:
        return CROWD
    if q < CATCH:
        u = q / CATCH
        return CROWD + SP * CATCH * (u ** 3 - u ** 4 / 2)              # its speed eases from 0 to his
    return px(t)


def cam_on(t):
    """The one camera of shots 1 and 2 (Sam, 23 Dec: no cut), t running on from shot 1's clock: him in the middle, then the lap."""
    q = t - when(L.X0) + L.UP                                          # shot 2's own clock
    if q <= L.UP - .12:
        return cam_at(t)
    return L.cam_at(q)


def actors(t):
    """Everybody, always: the picture itself leaves out whoever is out of it (patriot_christmas.in_sight; note 24)."""
    return [grown(r, t) for r in QUEUE] + [child(r, t) for r in KIDS] + [patriot(t)] + waiting(t)


def picture(t):
    return P.frame(P.push(t), actors(t), at=cam_on(t))


if __name__ == '__main__':
    L.main(sys.modules['__main__'], sys.argv)
