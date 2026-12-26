#!/usr/bin/env python3
"""MAP  places_chamber: the House of Commons as a place any film may name (Sam, 24 Dec: "House of Commons should have been built with current kits, not be a seperate invention").

IN A PLACES FILE    ## plan
                    ready: house of commons          the room, a full House on its benches, the Table and both despatch boxes (story/ready-places.txt)
                    cameras: ready                   its twelve Parliament TV cameras as views (commons-1 .. commons-12), as Sam passed them
IN A PLAN           crowd: looks at badenoch | opposition jeers .45 from "vibes" | some rise from cut -1      (film_plan; left out: the benches look at whoever speaks)
  The room was measured from the real one; our people fit it at .85 of life (Sam, 20 Dec), so on the plan the room is 1/.85 bigger and everybody stands in it at their own true size.
  Plan: x 0 the middle of the floor, minus the government's side; depth 0 the Table's door end, plus towards the Speaker (13 m), minus towards the Bar.

  commons chamber .. the room of commons_set (its shapes, painted flat), drawn for the shot's own camera and framing, kept on disk; it hands its distances to cover.nearest, so whoever stands behind a bench is hidden by it dot by dot
  full benches ..... an MP of their own on every seat nobody of the shot sits in or stands at: the two real front benches (story/commons-people.txt) and invented people nobody knows. Each is drawn once for each different moment
                     (card) and laid down by distance, part by part (flatsolid), as every other flat person is
  stands here ...... something the room's own drawing already shows (the Table, a despatch box): nothing drawn, but feet keep out of it, a hand lies on it and eyes find it by name
"""
import gc
import hashlib
import math
import os
import pickle
import sys
import time
from functools import lru_cache

import cv2
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from places_parts import kind          # noqa: E402

LIFE = .85                             # our people's share of their real size in this room (commons_set.PEOPLE)
DATA = os.path.join(HERE, 'data', 'commons_place')
PITCH = .52                            # m of bench an MP (camera 4's still)
HIP_IN = .22                           # m from the seat's front edge to the hip
CUSHION = .5                           # m: a bench's seat may be this much nearer than somebody and still not hide them: their lap lies on it, their hips sink into it
SOLES = .35                            # m: the same for a floor under somebody's shoes
CAMERA_ROOM = 1.3                      # m: nobody sits where a TV camera stands
wrap = lambda a: (a + 180) % 360 - 180                                                       # noqa: E731


def _cs():
    import commons_set as CS
    return CS


def _sm(t, a, b):
    u = min(1., max(0., (t - a) / (b - a)))
    return u * u * (3 - 2 * u)


# ================================================================================================ the camera
def lens(c, zoom=(1., 540., 960.), px=1080):
    """A view's camera as the room's own (sets.Cam, in the measured room's metres), with the film's framing in it."""
    from sets import Cam
    a, b = math.radians(c.get('facing', 0.)), math.radians(c.get('tilt', 0.))
    x, z = c.get('at', (0., 0.))
    pos = (x * LIFE, c['up'] * LIFE, z * LIFE)
    f = (math.sin(a) * math.cos(b), math.sin(b), math.cos(a) * math.cos(b))
    s, cx, cy = zoom
    return Cam(pos, tuple(p + 10 * q for p, q in zip(pos, f)), c['lens'] * s, shake=((c.get('centre', 540.) - cx) * s, (c['horizon'] - cy) * s))


def across_floor(c, zoom, w, h):
    """What turns a distance along the lens into one across the floor (the kit's own distance), for every row of a picture w x h: people are upright cards at one distance across the floor."""
    k = 1080. / w
    q = (c['horizon'] - ((np.arange(h) + .5) * k - 960.) / zoom[0] - zoom[2]) / c['lens']
    b = math.radians(c.get('tilt', 0.))
    return (math.cos(b) - q * math.sin(b)).astype(np.float32)[:, None] / LIFE


def _climb(c, zoom, w, h):
    """How much higher a line of sight gets for every metre along the lens, for every row of a picture."""
    q = (c['horizon'] - ((np.arange(h) + .5) * 1080. / w - 960.) / zoom[0] - zoom[2]) / c['lens']
    b = math.radians(c.get('tilt', 0.))
    return (math.sin(b) + q * math.cos(b)).astype(np.float32)[:, None]


def _zoom(cam):
    return tuple(round(float(v), 4) for v in (cam.z, cam.cx, cam.cy))


# ================================================================================================ the room
_ROOM = {}


@lru_cache(None)
def _print(*files):
    return hashlib.sha1(b''.join(open(os.path.join(HERE, f), 'rb').read() for f in files)).hexdigest()[:12]


def room(c, zoom, size):
    """(the empty chamber, how far across the floor every dot of it is, which bench's seat it shows) for one camera and framing."""
    key = hashlib.sha1(repr((sorted(c.items()), zoom, size, _print('commons_set.py', 'sets.py', 'places_chamber.py'))).encode()).hexdigest()[:20]
    if key in _ROOM:
        return _ROOM[key]
    fn = os.path.join(DATA, 'rooms', key + '.npz')
    if not os.path.exists(fn):
        import body
        import sets as S
        CS = _cs()
        was, CS.B.SS = CS.B.SS, size[0] / 1080
        soft, body.SMOOTH[0] = body.SMOOTH[0], False                    # each shape is drawn alone and the nearest kept: a line's soft edge would show the bare page through it
        try:
            img = Image.new('RGBA', size, (0, 0, 0, 0))
            zb, S.ZBUF[0] = S.ZBUF[0], np.full((size[1], size[0]), np.inf, np.float32)
            try:
                S.draw_parts(img, lens(c, zoom), CS.parts(), per_pixel=True)
                z = S.ZBUF[0]
                seat = np.zeros(z.shape, np.int8)                       # which bench's leather each dot shows: side * (row + 1), 0 none
                for q in [(a, b) for a in (-1, 1) for b in range(5)]:
                    S.ZBUF[0] = np.full((size[1], size[0]), np.inf, np.float32)
                    S.draw_parts(Image.new('RGBA', size, (0, 0, 0, 0)), lens(c, zoom), CS.bench_rows({q}, seats=True), per_pixel=True)
                    seat[np.isfinite(S.ZBUF[0]) & (np.abs(z - S.ZBUF[0]) < .02)] = q[0] * (q[1] + 1)
            finally:
                S.ZBUF[0] = zb
        finally:
            CS.B.SS, body.SMOOTH[0] = was, soft
        up = c['up'] * LIFE + z * _climb(c, zoom, *size)                # how high each dot is: the floor and the benches' steps give a little too, or they cut the soles off whoever stands on them (seen from above a shoe reaches below its own foot)
        flat = np.abs(np.gradient(np.where(np.isfinite(up), up, 0.), axis=0)) < .2 * z / (c['lens'] * zoom[0] * size[0] / 1080)      # (an upright rail passes that height too: thin slices of whoever sat behind it showed through)
        for y in [0.] + [CS.SPEC['step0'] + k * CS.SPEC['rise'] for k in range(5)]:
            z = np.where((np.abs(up - y) < .004) & flat, z + SOLES * LIFE, z)
        rgb = Image.new('RGBA', size, (255, 255, 255, 255))
        rgb.alpha_composite(img)
        os.makedirs(os.path.dirname(fn), exist_ok=True)
        part = f'{fn}.{os.getpid()}.npz'
        np.savez(part, rgb=np.asarray(rgb)[..., :3], z=(z * across_floor(c, zoom, *size)).astype(np.float32), seat=seat)
        os.replace(part, fn)
    d = np.load(fn)
    if len(_ROOM) > 1:
        _ROOM.clear()
    _ROOM[key] = d['rgb'], d['z'], d['seat']
    return _ROOM[key]


@kind('commons chamber', plan=True, band=True, still=False, laid=True)
def chamber(p, img, cam, a, t):
    import cover
    c = a['piece'].view['camera']
    w, h = img.size
    rgb, z, _ = room(c, _zoom(cam.cam), (w, h))
    img.paste(Image.fromarray(rgb).convert(img.mode))
    zb = cover.depths_of(img)
    if zb is not None:
        np.minimum(zb, z, out=zb)


@kind('stands here', plan=True, band=True, laid=True)
def stands_here(p, img, cam, a, t):
    """(the room has drawn it)"""


# ================================================================================================ who sits where
@lru_cache(None)
def seats():
    """[(side, row, x, platform, z)], the measured room's metres: side -1 the government's; the gangway clear."""
    CS = _cs()
    S, out = CS.SPEC, []
    for s in (-1, 1):
        for k in range(5):
            x, y = s * (S['bench_x'] + k * S['row_d'] + .04 + HIP_IN), S['step0'] + k * S['rise']
            for z0, z1 in CS._segments():
                out += [(s, k, x, y, z0 + .1 + PITCH * (i + .5)) for i in range(int((z1 - z0 - .2) / PITCH))]
    return sorted(out, key=lambda q: (q[0], q[1], q[4]))


FRONT = ((-1, 'burnham', ('healey',), ('haigh', 'rayner', 'mahmood', 'powell')), (1, 'badenoch', ('trott',), ('burghart',)))       # (side, the leader, towards the door, towards the Speaker): 17 Dec 2026


@lru_cache(None)
def named():
    """{seat: who} of the two front benches: the leaders in their own places by their boxes, the others beside them."""
    out = {}
    for side, lead, door, spk in FRONT:
        row = [p for p in seats() if p[:2] == (side, 0)]
        i = min(range(len(row)), key=lambda k: abs(row[k][4] - _cs().SPEC['box_z']))
        out.update({row[i]: lead, **{row[i - 1 - k]: n for k, n in enumerate(door)}, **{row[i + 1 + k]: n for k, n in enumerate(spk)}})
    return out


@lru_cache(None)
def house():
    """{seat: (who, their number)}: everybody in the chamber."""
    import blocks_people as PE
    PE.cast('commons')
    return {p: (named().get(p) or f'mp{i}', i) for i, p in enumerate(seats())}


SUIT = ((34, 40, 66), (48, 50, 58), (30, 32, 40), (58, 64, 84), (70, 72, 80), (40, 46, 72))
JACKET = ((166, 44, 50), (34, 40, 66), (232, 228, 220), (36, 36, 42), (104, 50, 112), (190, 74, 122), (56, 98, 92), (74, 76, 86), (48, 92, 150), (196, 150, 64))
TIE = ((160, 36, 46), (44, 76, 152), (118, 44, 92), (58, 108, 80), (180, 140, 60), (200, 60, 60), (70, 96, 130))
BUILD = dict(m=('average', 'average', 'slim', 'stocky', 'heavy', 'older', 'athletic'), w=('straight', 'hourglass', 'slim', 'full', 'pear', 'straight'))


def mp(i):
    """The MP number i, an invented person nobody knows. (The neighbours along a row differ in sex, cut, colour and suit.)"""
    import blocks_body as B
    import blocks_folk as FO
    n = f'mp{i}'
    if n not in B.CAST:
        r = np.random.default_rng(4100 + i)
        sex = 'w' if (i * 7 + i // 10) % 5 in (1, 3) else 'm'
        for j in range(9):                                              # no hats in the chamber
            s = FO.someone(5200 + i + 3000 * j, sex=sex, build=BUILD[sex][int(r.integers(len(BUILD[sex])))], wear='suit')
            if 'beanie' not in str(FO.MADE.get(s['face'])):
                break
        c = (SUIT if sex == 'm' else JACKET)[(i * 3 + i // 7) % (6 if sex == 'm' else 10)]
        s.update(top=c, legs=c if sex == 'm' or sum(c) < 200 else (40, 42, 50), tie=TIE[(i * 5 + i // 6) % 7] if sex == 'm' else None, shirt=(238, 238, 234) if i % 3 else (214, 224, 240))
        B.CAST[n] = s
    return n


def ensure(who):
    if who.startswith('mp'):
        mp(int(who[2:]))
    else:
        house()


def seat_at(name):
    """The plan's (across, depth, platform, seat height) of somebody's own seat, for a plan that has them on it."""
    p = next(q for q, (n, _) in house().items() if n == name)
    return p[2] / LIFE, p[4] / LIFE, p[3] / LIFE, _cs().SPEC['seat_h'] / LIFE


# ================================================================================================ how the camera sees them
def view_of(cm, P, face):
    """Degrees a body at P facing `face` (x, z) is turned from this camera: 0 to us, 90 to the picture's right, 180 away."""
    c = np.array([cm.pos[0] - P[0], cm.pos[2] - P[2]])
    c /= np.linalg.norm(c) + 1e-9
    r = np.array([-c[1], c[0]])
    f = np.asarray(face, float) / (np.linalg.norm(face) + 1e-9)
    return math.degrees(math.atan2(f @ r, f @ c))


def _nearest(a):
    import blocks_flat as FL
    return min(FL.VIEWS, key=lambda v: abs(wrap(a - FL.VIEWS[v])))


def headed(f, view, a_head):
    """The head turned to a direction (as view_of) on a body drawn `view`: as far as a neck goes. The kit draws it front or side, a smaller turn in the eyes."""
    import blocks_body as B
    import blocks_flat as FL
    d = float(np.clip(wrap(a_head - FL.VIEWS[view]), -80, 80))
    f['R'] = np.array(f['R'])
    f['R'][B.B['head']] = B.Ry(d) @ f['R'][B.B['head']]
    if abs(d) < 62:
        f['face'] = dict(f['face'], lookx=float(np.clip(d / 45, -1, 1)))
    return f


def tip_of(cm, P):
    d = math.hypot(cm.pos[0] - P[0], cm.pos[2] - P[2])
    return float(np.clip((cm.pos[1] - P[1]) / max(d, .5), .28, .42))


class Shot:
    """The benches as one camera has them: who can be seen, from which side, where on the picture and how far off."""

    def __init__(self, c):
        CS = _cs()
        self.c, self.cm = c, lens(c)
        cm, H = self.cm, house()
        n = {}
        for q in H:                                                     # what drawing a seat's MP is: the one most of their side of the House is in this camera, so neighbours on a bench never differ
            (X, Y), _ = cm.project((q[2], q[3] + .7, q[4]))
            if cm.depth((q[2], q[3], q[4])) > .5 and 0 < X < 1080 and 0 < Y < 1920:
                v = _nearest(view_of(cm, (q[2], q[3], q[4]), (-q[0], 0.)))
                n.setdefault(q[0], {})[v] = n.get(q[0], {}).get(v, 0) + 1
        most = {s: max(d, key=d.get) for s, d in n.items()}
        self.sat, b = [], math.radians(c.get('facing', 0.))
        far = lambda x, z: ((x - cm.pos[0]) * math.sin(b) + (z - cm.pos[2]) * math.cos(b)) / LIFE             # noqa: E731  across the floor, in the plan's metres
        for p, (who, i) in H.items():
            s, k, x, y, z = p
            if math.hypot(x - cm.pos[0], z - cm.pos[2]) < CAMERA_ROOM or cm.depth((x, y + .5, z)) < .5:
                continue
            (X, Y), g = cm.project((x, y + .7, z))
            if not (-.6 * g < X < 1080 + .6 * g and -.9 * g < Y < 1920 + .9 * g):
                continue
            a = view_of(cm, (x, y, z), (-s, 0.))
            v = most.get(s, _nearest(a))
            v = v if abs(wrap(a - _flat().VIEWS[v])) < 64 else _nearest(a)
            h = CS.SPEC['seat_h']
            (X, Y), _ = cm.project((x, y + h, z))
            if g * LIFE > 1500 and Y - 1.06 * g * LIFE > 1920 - .30 * g * LIFE:      # on the bench under the lens itself, only the top of a huge head would poke up at the picture's foot: a TV camera shoots over it
                continue
            self.sat.append(dict(p=p, who=who, n=i, v=v, X=X, Y=Y, y0=h / LIFE, ppm=cm.project((x, y + h + .3, z))[1] * LIFE, d=far(x, z), tip=tip_of(cm, (x, y + .4, z)), at=(x / LIFE, z / LIFE)))
        self.bar = []
        for i, w in enumerate(bar()):
            how, x, y, z = w[:4]
            (X, Y), g = cm.project((x, y + .7, z))
            if cm.depth((x, 1., z)) < 2. or not (-.6 * g < X < 1080 + .6 * g and -.9 * g < Y < 1920 + .9 * g):
                continue
            h = CS.SPEC['seat_h'] if how == 'sit' else 0.
            (X, Y), _ = cm.project((x, y + h, z))
            self.bar.append(dict(p=w, who=f'mp{600 + i}', n=600 + i, bar=i, v=_nearest(view_of(cm, (x, 0, z), (0., 1.))), X=X, Y=Y, y0=h / LIFE, ppm=cm.project((x, y + (.6 if h else .8), z))[1] * LIFE, d=far(x, z),
                                 tip=tip_of(cm, (x, y + .4, z)), at=(x / LIFE, z / LIFE)))


def _flat():
    import blocks_flat as FL
    return FL


STAND = ((-1.38, -8.02, 0), (-.85, -8.10, 0), (-.30, -8.04, 0), (.24, -8.12, 0), (.76, -8.02, 0), (1.30, -8.10, 0), (-1.66, -7.60, 1), (-1.12, -7.66, 0), (-.58, -7.58, 0), (-.04, -7.68, 1), (.50, -7.60, 0), (1.05, -7.66, 1),
         (1.58, -7.58, 0))             # who crowds in at the Bar (x, z, papers in hand): two loose ranks


@lru_cache(None)
def bar():
    """The Bar end: both rows of the cross benches full, and a group stood before the doors (still 115100)."""
    CS = _cs()
    out = []
    for y, z1 in CS.CROSS:
        out += [('sit', s * float(x), y, z1 - .04 - HIP_IN) for s in (-1, 1) for x in np.arange(CS.CROSS_X + .30, CS.SPEC['wall_x'] - .3, PITCH)]
    return out + [('stand', x, 0., z, w) for x, z, w in STAND]


@lru_cache(32)
def _shot(c):
    return Shot(dict(c))


def shot(c):
    return _shot(tuple(sorted(c.items())))


# ================================================================================================ what they do
MIX = [n for n, w in (('lap', 3), ('crossed', 2), ('back', 2), ('folded', 2), ('thinking', 1), ('reading', 5), ('lap', 1)) for _ in range(w)]
SHOUT = dict(brow_in=-.5, mo=.75, mw=.30, teeth=1.3)


def pose_of(q):
    if q['who'] == 'healey':
        return 'thinking'                                               # he listens chin on hand
    if q['who'] in ('burnham', 'badenoch'):
        return 'lap'
    return MIX[(q['n'] * 7 + q['n'] // len(MIX)) % len(MIX)]


def crossed(f, who):
    """One leg over the other: the thigh across, the shin hanging clear of the floor."""
    import blocks_body as B
    k = B.CAST[who]['size']
    f['R'] = np.array(f['R'])
    J = B.joints(who, f)
    q = J['knL']
    B.reach(f, who, 'legR', np.array([q[0] + .135 * k, J['anL'][1] + .17 * k, q[2] + .13 * k]), pole=np.array([.15, 1., .35]))
    f['R'][B.B['footR']] = B.Ry(24) @ B.Rx(16)
    return f


@lru_cache(None)
def luck(who, seed):
    """What is this person's own, whatever they do: how they sit, how often they stir and blink, what they do when they join in."""
    import blocks_body as B
    ensure(who)
    r = np.random.default_rng(seed + 5)
    u = lambda *a: float(r.uniform(*a))                                                      # noqa: E731
    L = dict(lean=u(-3, 3), slump=u(0, 5), knees=u(.03, .08) if B.CAST[who]['sex'] == 'm' else 0., tuck=tuple(r.uniform(0, .08, 2)))
    return dict(L, every=2.6 + 1.6 * r.random(), off=r.random() * 4, phase=r.random(), waves=bool(r.random() < .5))


def beat(who, seed, t):
    """Held moments, never a sway: (which moment, blinking, a glance aside, the head's tilt, out of breath)."""
    L = luck(who, seed)
    n, u = divmod(t + L['off'], L['every'])
    rr = np.random.default_rng(seed * 31 + int(n))
    return int(n), u < .13, float(rr.choice((-55, 0, 0, 0, 0, 40))), int(rr.integers(3)) - 1, bool(rr.random() < .25)


def seated(who, seed, pose, view, a_head, tip, b, loud=None):
    """The frame of somebody on their bench. b: beat(). loud: (how far they have joined in 0 to 1, the arm's beat -1 to 1): from the lap up, never from one picture to the next (Sam, 24 Dec)."""
    import blocks_body as B
    import blocks_poses as PO
    L = luck(who, seed)
    _, blink, glance, bob, shut = b
    f = PO.sit(who, h=_cs().SPEC['seat_h'] / LIFE, lean=L['lean'] - (9 if pose == 'back' else 0) + (4 if pose == 'thinking' else 0), slump=L['slump'] + (4 if pose == 'back' else 0), knees=L['knees'], tuck=L['tuck'])
    f['face'], f['tip'], f['R'] = dict(B.FACE), max(tip, .34), np.array(f['R'])
    f['R'][B.B['head']] = B.Rz(2.2 * bob) @ f['R'][B.B['head']]
    if loud is not None:
        a, step = loud
        if a > .35 and not shut:
            f['face'].update(SHOUT, mo=.35 + .4 * abs(step))
        f['glide'] = True
        if L['waves']:
            f['wave'], f['held'], up = step, {'R': dict(kind='paper', tilt=22 * step, open=1)}, [('wave', a)]
        else:
            up = [('out', a * (.80 + .20 * step))]
        f['arms'] = {'R': up + [('lap', 1 - up[0][1])] if a > .01 else 'lap', 'L': 'lap'}
        headed(f, view, a_head)
    elif pose == 'reading':
        f['arms'], f['held'] = 'read', {'R': dict(kind='paper', open=1), 'L': dict(kind='paper', open=1)}
        f['R'][B.B['head']] = B.Rx(13) @ f['R'][B.B['head']]
        f['face'].update(open=.55, looky=-.6)
    else:
        if pose == 'crossed':
            crossed(f, who)
        f['arms'] = {'folded': 'folded', 'thinking': 'thinking', 'crossed': 'clasped'}.get(pose, 'lap')
        headed(f, view, a_head + glance)
    if blink:
        f['face']['open'] = .04
    return f


def doing(S, told, t):
    """[(somebody, what makes this moment of theirs differ from another)] of everybody on the benches at t. told (film_plan): look: [(from when, (x, depth))], gone: names and places (x, depth) of the shot's own people,
    acts: [dict(what jeers | rise, side, share, t0)], no: the shot's number."""
    out = []
    sides = dict(government=-1, opposition=1)
    gone = [q for q in told['gone'] if not isinstance(q, str)]
    beyond = max([((x * LIFE - S.cm.pos[0]) * S.cm.f[0] + (d * LIFE - S.cm.pos[2]) * S.cm.f[2]) / LIFE for x, d in gone] or [-9.])
    for q in S.sat + S.bar:
        if q['who'] in told['gone'] or any(math.hypot(q['at'][0] - x, q['at'][1] - d) < .33 for x, d in gone):
            continue
        n, who = q['n'], q['who']
        b = beat(who, n, t)
        look = told['look'][0][1]
        for t1, to in told['look'][1:]:
            if t > t1 + .15 + .5 * (n * .618 % 1):                      # each in their own time
                look = to
        if 'bar' in q:
            pose = ('lap', 'folded', 'reading')[q['bar'] % 3] if q['p'][0] == 'sit' else 'papers' if q['p'][4] else (None, 'folded', 'clasped', 'behind')[q['bar'] % 4]
            out.append((q, (pose, b if q['p'][0] == 'sit' else (int((t + q['bar'] * .37) % 2.9 < .13),), look, None, 0.)))
            continue
        loud, up = None, 0.
        for a in told['acts']:
            r = np.random.default_rng(n * 13 + told['no'])
            if a['side'] and sides[a['side']] != q['p'][0] or t >= a.get('t1', 1e9):
                continue
            if a['what'] == 'jeers' and who not in ('burnham', 'badenoch', 'healey') and r.random() < a['share'] and (q['v'] == 'front' or q['d'] > beyond + .9):
                late = float(r.uniform(0, .6))
                on = _sm(t, a['t0'] + late, a['t0'] + late + 1.)
                loud = (round(on, 2), round(math.sin(2 * math.pi * (t * 1.25 + luck(who, n)['phase'])) * on, 1))
            if a['what'] == 'rise' and who.startswith('mp'):
                late = float(r.uniform(0, .6))
                if r.random() < a['share']:
                    up, loud = round(float(np.clip((t - a['t0'] - 2 * late) / .8, 0, 1)), 2), 'rises'
        pose = 'lap' if loud == 'rises' else pose_of(q) if 162 < q['X'] < 918 or q['v'] == 'front' or not who.startswith('mp') else 'lap'      # at the picture's edge nobody puts a lone hand across whoever is in it
        out.append((q, (pose, b, look, None if loud == 'rises' else loud, up)))
    return out


def frame(S, q, k):
    import blocks_body as B
    import blocks_poses as PO
    pose, b, look, loud, up = k
    who, v, p = q['who'], q['v'], q['p']
    ensure(who)
    x, z = q['at'][0] * LIFE, q['at'][1] * LIFE
    a_head = view_of(S.cm, (x, 0, z), (look[0] * LIFE - x, look[1] * LIFE - z))
    if 'bar' in q and p[0] == 'stand':
        f = PO.stand(who)
        f['face'] = dict(B.FACE, open=.04 if b[0] else 1.)
        if pose == 'papers':
            f['arms'], f['held'] = 'read', {'R': dict(kind='paper'), 'L': dict(kind='paper')}
        elif pose:
            f['arms'] = pose
        return headed(f, v, a_head)
    f = seated(who, q['n'], pose, v, a_head, q['tip'], b, loud)
    if up > 0:
        CS = _cs()
        f = dict(PO.rise(who, CS.SPEC['seat_h'] / LIFE, up, room=(CS.SPEC['row_d'] + HIP_IN - CS.SPEC['seat_d'] - .20) / LIFE if p[1] else None), tip=q['tip'], face=f['face'])
        headed(f, v, a_head)
    return f


# ================================================================================================ a person as a card
def card(q, f, X, Y, ppm, size):
    """One flat drawing, see-through round it, with how much nearer (and further) than their own middle each dot of them is: (rgba, left, top, near, far), or None off the picture."""
    import blocks_body as B
    import blocks_people as PE
    import blocks_poses as PO
    import flatsolid
    FL = _flat()
    G = FL.track(q['who'], [PO.turn(f, q['v'])], view=q['v'])[0]
    y0_ = q['y0']
    P = np.array([v for a, v in G.items() if a[:2] in ('sh', 'el', 'wr', 'kn', 'an', 'he', 'ba', 'hi', 'ha') and isinstance(v, np.ndarray) and v.shape == (2,)])
    top = max(float(PO.spots(G)['crown'][1]) + .14, P[:, 1].max() + .30)
    x0, x1 = X + (P[:, 0].min() - .34) * ppm, X + (P[:, 0].max() + .34) * ppm
    a0, a1 = Y - (top - y0_) * ppm, Y - (P[:, 1].min() - .22 - y0_) * ppm
    pad = 30
    x0, a0, x1, a1 = max(-pad, int(x0)), max(-pad, int(a0)), min(size[0] + pad, int(x1) + 1), min(size[1] + pad, int(a1) + 1)
    if x1 - x0 < 3 or a1 - a0 < 3 or x1 <= 0 or a1 <= 0 or x0 >= size[0] or a0 >= size[1]:
        return None
    w, h = x1 - x0, a1 - a0
    ss = PE.FINE[0] or (3 if ppm < 420 else 2)
    at = (x0 + w / 2 - X) / ppm, (Y - a0 - h / 2) / ppm + y0_
    S = FL.Sheet((w, h), at, ppm, ss=ss)
    KEY = np.array(np.array(B.INK) + 2, np.uint8)
    S.im[:] = KEY
    S.lw = max(FL.LINE * FL.PEN * S.px, .8 * ss * size[0] / 1080)
    S.page = size[0] / 1080
    S.follow()
    FL.person(S, G)
    a = cv2.resize((S.im != KEY).any(-1).astype(np.float32), (w, h), interpolation=cv2.INTER_AREA)
    c = cv2.resize(S.im, (w, h), interpolation=cv2.INTER_AREA)
    near, far = (cv2.resize(m, (S.lab.shape[1] * 2, S.lab.shape[0] * 2), interpolation=cv2.INTER_NEAREST) for m in
                 flatsolid.zmap(G, S.lab, S.names, lambda xs, ys: np.stack([at[0] + (2 * xs + 1 - w / 2) / ppm, at[1] - (2 * ys + 1 - h / 2) / ppm], 1), 0.))
    near, far = (np.pad(m, ((0, max(0, h - m.shape[0])), (0, max(0, w - m.shape[1]))), mode='edge')[:h, :w].astype(np.float16) for m in (near, far))
    if y0_ and q['v'] == 'front':                                       # facing us, their lap lies on their own seat, which comes out as far as their knees: nothing of it shows through them (the bench ahead is further out still)
        near = np.minimum(near, np.float16(-.36 / LIFE))
    sx, sy, ex, ey = max(0, -x0), max(0, -a0), min(w, size[0] - x0), min(h, size[1] - a0)
    cut = np.s_[sy:ey, sx:ex]
    return np.dstack([c, np.round(a * 255).astype(np.uint8)])[cut], x0 + sx, a0 + sy, near[cut], far[cut]


_CARDS = {}


@lru_cache(None)
def _hand():
    """What the drawing of a card depends on: the people kit's code and the front benches' traced heads."""
    fs = sorted(f for f in os.listdir(HERE) if f.startswith('blocks_') and f.endswith('.py')) + ['places_chamber.py', 'flatsolid.py']
    h = hashlib.sha1(_print(*fs).encode())
    for n in sorted(named().values()):
        for f in ('trace.py', 'points.npy'):
            q = os.path.join(HERE, '..', 'references', 'faces', n, f)
            if os.path.exists(q):
                h.update(open(q, 'rb').read())
    h.update(open(os.path.join(HERE, '..', 'story', 'commons-people.txt'), 'rb').read())
    return h.hexdigest()[:10]


def _draw_cards(S, q, moments, zoom, size):
    """One person's cards for these moments of theirs: their head is made once for all of them."""
    import blocks_body as B
    FL = _flat()
    z, cx, cy = zoom
    u = size[0] / 1080
    ppm = q['ppm'] * z * u
    heads, FL.HEADS = FL.HEADS, {} if ppm < 300 else None
    try:
        for k in moments:                                               # (handed over one at a time: a whole shot of a big face is hundreds of megabytes)
            yield card(q, frame(S, q, k), ((q['X'] - cx) * z + 540) * u, ((q['Y'] - cy) * z + 960) * u, ppm, size)
            FL.SAME.clear()
    finally:
        FL.HEADS = heads
        B.face_of.__globals__.get('_FACES', {}).clear()                 # (big heads kept from picture to picture filled the memory)
        FL.SAME.clear()
        gc.collect()                                                    # (a made head is 68 MB and points at itself: without this they stayed, and a helper grew to 8 GB and was killed)


def cards(S, todo, zoom, size, told=None):
    """The card of each (somebody, moment): from memory, from disk, or drawn now. In a render (told['span']: the shot's pictures) whoever is missing is drawn for the whole shot at once, and the helpers
    share the row: each starts at another place in it, takes whom nobody has taken, and finds the others' on the disk."""
    import blocks_people as PE
    home = os.path.join(DATA, 'cards-' + _hand(), hashlib.sha1(repr((sorted(S.c.items()), zoom, size, PE.FINE[0])).encode()).hexdigest()[:12])
    if _CARDS.get('home') != home:
        _CARDS.clear()
        _CARDS['home'] = home
        os.makedirs(home, exist_ok=True)
    name = lambda q, k: '-'.join((q['who'], hashlib.sha1(repr((q['p'], k)).encode()).hexdigest()[:16]))      # noqa: E731
    file = lambda n: os.path.join(home, n + '.pkl')                                                           # noqa: E731
    keys = [name(q, k) for q, k in todo]
    for n in set(_CARDS) - {*keys, 'home'}:                              # only what this picture shows is kept in memory
        del _CARDS[n]

    def got(n):
        if n not in _CARDS and os.path.exists(file(n)):
            _CARDS[n] = pickle.load(open(file(n), 'rb'))
        return n in _CARDS

    def make(i):
        q, k = todo[i]
        ks = {name(q, k): k}
        for m in (all_.get(q['who'], ()) if all_ is not None else ()):
            ks.setdefault(name(q, m), m)
        ks = {n: m for n, m in ks.items() if not os.path.exists(file(n))}
        for n, c in zip(ks, _draw_cards(S, q, list(ks.values()), zoom, size)):
            pickle.dump(c, open(f'{file(n)}.{os.getpid()}', 'wb'))
            os.replace(f'{file(n)}.{os.getpid()}', file(n))
    lack = [i for i, n in enumerate(keys) if not got(n)]
    all_ = None
    if lack and told and told.get('span'):
        all_ = {}
        for t in told['span']:
            for q, k in doing(S, dict(told, gone=told['gone']), t):
                all_.setdefault(q['who'], {})[k] = 1
    at = os.getpid() * 7 % max(1, len(lack))
    wait = []
    for i in lack[at:] + lack[:at]:
        if got(keys[i]):
            continue
        if all_ is not None:
            try:
                os.close(os.open(os.path.join(home, f"{keys[i]}.taken"), os.O_CREAT | os.O_EXCL))
            except FileExistsError:
                wait.append(i)                                          # another helper is on them
                continue
        make(i)
        got(keys[i])
    t0 = time.time()
    for i in wait:
        while not got(keys[i]):
            time.sleep(.1)
            if time.time() - t0 > 90:                                   # that helper was stopped: drawn here after all
                make(i)
    return [_CARDS[n] for n in keys]


def lay(img, who, d, c, own=None):
    """A card laid on the picture: whatever is nearer stays in front of it, dot by dot, and it leaves its own distances. own: (the room's distances, where it shows the seat they sit on): the leather
    gives under them, so their lap is never cut by its flat top."""
    import cover
    im, x, y, near, far = c
    h, w = im.shape[:2]
    al = im[..., 3].astype(np.float32) / 255
    zb = cover.depths_of(img)
    if zb is not None:
        z = zb[y:y + h, x:x + w]
        give = 0. if own is None else CUSHION * (own[1][y:y + h, x:x + w] & (np.abs(z - own[0][y:y + h, x:x + w]) < .01))
        win = (al > 0) & (d + near <= z + cover.NEAR_TOL + give)
        z[win] = (d + far)[win]
        cover.shown(who, d, (x, y, x + w, y + h), z, win)
        al = al * win
    a = np.asarray(img.crop((x, y, x + w, y + h)).convert('RGB')).astype(np.float32)
    a += (im[..., :3] - a) * al[..., None]
    img.paste(Image.fromarray(np.round(a).astype(np.uint8)).convert(img.mode), (x, y))


NOBODY = dict(look=[(0., (-1.38, .83))], gone=[], acts=[], no=0)        # the room on its own: everybody in, looking at the government's box


def told_apart(view, told, t):
    """What the benches do at t, for the fingerprint of a drawing (film_plan.key)."""
    return [(q['who'], k) for q, k in doing(shot(view['camera']), told, t)]


def member(name):
    """An MP of the crowd by name (mp214), for a plan that gives them something to do; False: no such MP."""
    if not (name[:2] == 'mp' and name[2:].isdigit() and int(name[2:]) < len(seats())):
        return False
    return mp(int(name[2:]))


@kind('full benches', plan=True, band=True, still=False, laid=True, told=told_apart, member=member)
def benches(p, img, cam, a, t):
    told = (a.get('feed') or {}).get('crowd') or NOBODY
    import cover
    c = a['piece'].view['camera']
    S, (_, z, seat) = shot(c), room(c, _zoom(cam.cam), img.size)
    row = lambda p: p[0] * (p[1] + 1)                                    # noqa: E731
    _flat().SAME.clear()                                                # the last 24 big heads kept filled the memory, and a render waited for ever for a helper that had been killed (25 Dec)
    todo = sorted(doing(S, told, t), key=lambda q: -q[0]['d'])
    for (q, _), k in zip(todo, cards(S, todo, _zoom(cam.cam), img.size, told)):
        if k is not None:
            lay(img, q['who'], q['d'], k, None if 'bar' in q else (z, seat == row(q['p'])))
    zb = cover.depths_of(img)
    for x, d in [q for q in told['gone'] if not isinstance(q, str)] if zb is not None else ():
        for p in {row(p) for p in seats() if math.hypot(p[2] / LIFE - x, p[4] / LIFE - d) < .2}:      # somebody of the shot sits here: they are drawn next, and the seat gives under them too
            np.add(zb, CUSHION, out=zb, where=(seat == p) & (np.abs(zb - z) < .01))


if __name__ == '__main__':
    if sys.argv[1:2] == ['seats']:                                      # every seat, or the ones named: the plan's words for somebody on theirs
        for n in sys.argv[2:] or [w for w, _ in house().values()]:
            x, d, up, h = seat_at(n)
            print(f'{n}: at {x:.4f} {d:.4f}, up {up:.4f}   {n} sits: {h:.4f}')
    else:
        print(__doc__)
