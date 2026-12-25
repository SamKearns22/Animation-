"""MAP  commons_flat: the House of Commons with the human body kit's flat people (Sam, 23 Dec: "Apply it to all aspects of the build, setting, characters, animation").

The room, the twelve cameras, the fourteen shots, their lengths, words and framings are commons_scene's and commons_set's, untouched. Every PERSON is a flat drawing (blocks_flat: front, right, left or
back, whichever their body turns to that camera), stood or sat at their true place, sized by their distance, and hidden by whatever of the room is nearer (the room's own depth, dot by dot).

  crowd ........ every seat has an MP of their own (mp(i)): suits, haircuts, faces all different; poses mixed (POSES); heads turned to whoever speaks; they blink, look about, jeer, wave papers
  view_of ...... which of the four drawings a body facing a way is, from a camera
  Cards ........ a person is drawn once for each different moment (card) and laid in; the leaders, the Speaker and the standing MPs are drawn for every picture
  room(i) ...... shot i's empty room: picture and depth, drawn once and kept (source/data/commons_flat)
  put .......... the leaders' palms are laid on the box the camera sees; the Table is in front of their bodies and under their arms

    python3 source/commons_flat.py still OUT.jpg SHOT[,SHOT..] [T|-] [Q]      one picture a shot (T seconds in; '-' the middle), side by side; Q: size, .5 for a quick look
    python3 source/commons_flat.py all OUT.mp4                          rooms, every picture (PROGRESS lines), captions
"""
import math
import os
import sys

import cv2
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import blocks_body as B                 # noqa: E402
import blocks_flat as FL                # noqa: E402
import blocks_folk as FO                # noqa: E402
import blocks_people as PE              # noqa: E402
import blocks_poses as PO               # noqa: E402
import commons_crowd as CC              # noqa: E402
import commons_scene as SC              # noqa: E402
import commons_set as CS                # noqa: E402

FPS = SC.FPS
CARDS = 20                                                               # (raise it when the crowd's drawing changes)
W, H = 1080, 1920
DATA = os.path.join(HERE, 'data', 'commons_flat')
F_ = CS.PEOPLE                                                          # everyone in this room at the share of life Sam passed (build chat 14)
ROOM = (CS.SPEC['row_d'] + CC.HIP_IN - CS.SPEC['seat_d'] - .20) / F_       # how far ahead of an MP's hips the bench in front is, in their own metres (.49)
SEAT = CS.SPEC['seat_h'] / F_                                           # the bench's seat in their own metres
wrap = lambda a: (a + 180) % 360 - 180
sm = SC._sm


# ------------------------------------------------------------------------------------------------ who
SUIT = ((34, 40, 66), (48, 50, 58), (30, 32, 40), (58, 64, 84), (70, 72, 80), (40, 46, 72))
JACKET = ((166, 44, 50), (34, 40, 66), (232, 228, 220), (36, 36, 42), (104, 50, 112), (190, 74, 122), (56, 98, 92), (74, 76, 86), (48, 92, 150), (196, 150, 64))
TIE = ((160, 36, 46), (44, 76, 152), (118, 44, 92), (58, 108, 80), (180, 140, 60), (200, 60, 60), (70, 96, 130))
BUILD = dict(m=('average', 'average', 'slim', 'stocky', 'heavy', 'older', 'athletic'), w=('straight', 'hourglass', 'slim', 'full', 'pear', 'straight'))
CUT = dict(m=('crop', 'parted', 'quiff', 'parted', 'bald', 'crop', 'curls'), w=('bob', 'long', 'tied', 'bob', 'curls', 'bun', 'long'))
_MP = {}


def mp(i):
    """The MP of seat i, an invented person nobody knows. (The neighbours along a row differ in sex, cut, colour and suit.)"""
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


def people():
    if not _MP:
        PE.cast('commons')
        order = sorted(CC.seats(), key=lambda q: (q[0], q[1], q[4]))
        names = SC.named_seats()
        for i, p in enumerate(order):
            _MP[p] = (names.get(p) or f'mp{i}', i)
    return _MP


def ensure(who):
    if who.startswith('mp'):
        mp(int(who[2:]))
    else:
        people()


# ------------------------------------------------------------------------------------------------ where the camera sees them
def view_of(cm, P, face):
    """(degrees a body at P facing `face` (x, z) is turned from this camera: 0 to us, 90 to the picture's right, 180 away; to-camera and right in the plan)"""
    c = np.array([cm.pos[0] - P[0], cm.pos[2] - P[2]])
    c /= np.linalg.norm(c) + 1e-9
    r = np.array([-c[1], c[0]])                                          # the picture's right, for a camera looking along -c
    f = np.asarray(face, float) / (np.linalg.norm(face) + 1e-9)
    return math.degrees(math.atan2(f @ r, f @ c))


VIEW = lambda a: min(FL.VIEWS, key=lambda v: abs(wrap(a - FL.VIEWS[v])))


def headed(f, view, a_head):
    """The head turned to a direction a_head (as view_of) on a body drawn `view`: as far as a neck goes. The kit draws it front or side, a smaller turn in the eyes."""
    d = float(np.clip(wrap(a_head - FL.VIEWS[view]), -80, 80))
    f['R'] = np.array(f['R'])
    f['R'][B.B['head']] = B.Ry(d) @ f['R'][B.B['head']]
    if abs(d) < 62:
        f['face'] = dict(f['face'], lookx=float(np.clip(d / 45, -1, 1)))
    return f


def tip_of(cm, P):
    d = math.hypot(cm.pos[0] - P[0], cm.pos[2] - P[2])
    return float(np.clip((cm.pos[1] - P[1]) / max(d, .5), .28, .42))


# ------------------------------------------------------------------------------------------------ a person as a card
KEY = np.array(np.array(B.INK) + 2, np.uint8)


def card(who, f, view, X, Y, y0_, ppm, q=1., hook=None, arms=False):
    """One drawing, see-through round it: (rgba, left, top, where the forearms are). Their own point (0, y0_) lands on the picture's dot (X, Y); ppm: dots to one of their metres; q: the picture's size (1: 1080 wide)."""
    G = f if 'hipL' in f else FL.track(who, [PO.turn(f, view)], view=view)[0]
    X, Y, ppm = X * q, Y * q, ppm * q
    w_, h_ = int(W * q), int(H * q)
    P = np.array([v for a, v in G.items() if a[:2] in ('sh', 'el', 'wr', 'kn', 'an', 'he', 'ba', 'hi', 'ha') and isinstance(v, np.ndarray) and v.shape == (2,)])
    top = max(float(PO.spots(G)['crown'][1]) + .14, P[:, 1].max() + .30)
    x0, x1 = X + (P[:, 0].min() - .34) * ppm, X + (P[:, 0].max() + .34) * ppm
    a0, a1 = Y - (top - y0_) * ppm, Y - (P[:, 1].min() - .22 - y0_) * ppm
    pad = 30
    x0, a0, x1, a1 = max(-pad, int(x0)), max(-pad, int(a0)), min(w_ + pad, int(x1) + 1), min(h_ + pad, int(a1) + 1)
    if x1 - x0 < 3 or a1 - a0 < 3 or x1 <= 0 or a1 <= 0 or x0 >= w_ or a0 >= h_:
        return None
    w, h = x1 - x0, a1 - a0
    ss = 3 if ppm < 420 else 2
    S = FL.Sheet((w, h), ((x0 + w / 2 - X) / ppm, (Y - a0 - h / 2) / ppm + y0_), ppm, ss=ss)
    S.im[:] = KEY
    S.lw = max(FL.LINE * FL.PEN * S.px, .8 * ss)
    if hook:
        hook(S, G)
    FL.person(S, G)
    a = cv2.resize((S.im != KEY).any(-1).astype(np.float32), (w, h), interpolation=cv2.INTER_AREA)
    c = cv2.resize(S.im, (w, h), interpolation=cv2.INTER_AREA)
    m = None
    if arms:
        m = S.mask()
        k, r = G['k'], B.hand_r(G['s']) * G['k']
        for sd in arms:
            if sd in G.get('arm', {}):
                S.tube(np.linspace(G['el' + sd], G['wr' + sd], 10), np.linspace(.056, .040, 10) * k, m)      # inside the sleeve's own edge: no rim of jacket round it
                S.disc(G['hand' + sd], r + .0015, m)
        m = cv2.resize(m, (w, h), interpolation=cv2.INTER_AREA) > 100
    sx, sy = max(0, -x0), max(0, -a0)
    ex, ey = min(w, w_ - x0), min(h, h_ - a0)
    out = np.dstack([c, np.round(a * 255).astype(np.uint8)])[sy:ey, sx:ex]
    return out, x0 + sx, a0 + sy, None if m is None else m[sy:ey, sx:ex]


def reach(cm, p, c, q):
    """How far from the lens each dot of a seated or rising MP is, seen from the side: his front is nearer the bench ahead, his head nearer a high camera than his feet. (One distance for all of him let
    hands, papers and whole bodies come through the bench in front: Sam, 24 Dec, the last shot.) None: he faces us, and his knees' distance does for all of him."""
    X, Y, ppm, d, v, _ = place(cm, p)
    if v not in ('right', 'left') or c is None:
        return d
    h, w = c[0].shape[:2]
    fwd = ((np.arange(w) + c[1] + .5) / q - X) / ppm * (1 if v == 'right' else -1) * F_
    up = CS.SPEC['seat_h'] + (Y - (np.arange(h) + c[2] + .5) / q) / ppm * F_
    s, _, x, yp, z = p
    f, o = cm.f, cm.pos
    return ((x - s * fwd - o[0]) * f[0])[None] + ((yp + up - o[1]) * f[1])[:, None] + (z - o[2]) * f[2] - .10


def ahead(cm, p, bench):
    """The dots of the room that show a bench in front of an MP's own (Sam, 24 Dec: "individuals clip through the bench"): it lies over him, whatever he does behind it, as one flat drawing over another.
    Not when the lens is on his side of it."""
    s, k, x = p[:3]
    if k == 0 or bench is None or cm.pos[0] * s > CS.SPEC['bench_x'] + (k - 1) * CS.SPEC['row_d']:
        return None
    b = bench * s
    return (b > 0) & (b <= k)


def lay(rgb, z, c, d, seat=None, tz=None, over=None):
    """A card laid into the picture where nothing of the room is nearer than d. seat: the depth of the bench they sit on (their lap lies on it); tz: the Table's depth, in front of the body but under the arms."""
    if c is None:
        return
    im, x, y, arm = c[:4]
    h, w = im.shape[:2]
    r, zz = rgb[y:y + h, x:x + w], z[y:y + h, x:x + w]
    if seat is not None:
        ok = ~SC._hidden(d, zz, seat[y:y + h, x:x + w])
    else:
        ok = d <= zz + SC.TOL
    if tz is not None:
        ok &= (tz[y:y + h, x:x + w] >= d) | arm
        ok |= arm & np.isfinite(tz[y:y + h, x:x + w])
    if over is not None:
        ok &= ~over[y:y + h, x:x + w]
    al = (im[..., 3:].astype(np.float32) / 255) * ok[..., None]
    r[:] = np.round(r * (1 - al) + im[..., :3] * al).astype(np.uint8)


# ------------------------------------------------------------------------------------------------ the empty room
def room(i, q=1.):
    """Shot i's room: rgb, z (everything), znt (without the Table), tz (the Table alone), seats {(side, row): depth of the leather}."""
    os.makedirs(DATA, exist_ok=True)
    fn = os.path.join(DATA, f'room{i:02d}.npz')
    if not os.path.exists(fn):
        CS.B.SS = 1
        SC.S.B.SS = 1
        cm = SC.shot_cam(i)
        r, rz = SC._zdraw(cm, SC._room_parts())
        t, tz = SC._zdraw(cm, CS.table_parts())
        rgb = np.full((H, W, 3), 255, np.uint8)
        SC._over(rgb, None, r, r[..., 3] > 0)
        tz = np.where(t[..., 3] > 0, tz, np.inf)
        SC._over(rgb, None, t, tz < rz)
        d = dict(rgb=rgb, z=np.minimum(rz, tz).astype(np.float32), znt=rz.astype(np.float32), tz=np.where(tz < rz, tz, np.inf).astype(np.float32))
        for s in (-1, 1):
            for k in range(5):
                sz = SC.own_seat(cm, s, k)
                if np.isfinite(sz).any():
                    d[f'seat{s}_{k}'] = sz.astype(np.float32)
        ben = np.zeros((H, W), np.int8)                                  # which bench each dot of the room shows: side * (row + 1), 0 none
        for s in (-1, 1):
            for k in range(5):
                bz = SC._zdraw(cm, CS.bench_rows({(s, k)}) + CS.bench_end_posts({(s, k)}))[1]
                ben[np.isfinite(bz) & (bz <= d['z'] + 1e-3)] = s * (k + 1)
        d['bench'] = ben
        np.savez(fn + '.part.npz', **d)
        os.replace(fn + '.part.npz', fn)
    d = np.load(fn)
    d = {k: d[k] for k in d.files}
    if q != 1:
        size = (int(W * q), int(H * q))
        d = {k: cv2.resize(v, size, interpolation=cv2.INTER_AREA if k == 'rgb' else cv2.INTER_NEAREST) for k, v in d.items()}
    return d


# ------------------------------------------------------------------------------------------------ the benches
POSES = {'upright': 'lap', 'legs crossed': 'crossed', 'leaning back': 'back', 'arms folded': 'folded', 'chin on hand': 'thinking'}
SHOUT = dict(brow_in=-.5, mo=.75, mw=.30, teeth=1.3)
LOUD = {8: ((1, .45), 1.1), 9: ((-1, .5), .4)}                          # shots whose benches join in: (which side, how many of them), from how many seconds in. 9: hers wave their papers; 10: his jeer with him


def crossed(f, who, view):
    """One leg over the other: the thigh across, the shin hanging clear of the floor."""
    s, k = B.CAST[who], B.CAST[who]['size']
    f['R'] = np.array(f['R'])
    J = B.joints(who, f)
    k_ = J['knL']
    an = np.array([k_[0] + .135 * k, J['anL'][1] + .17 * k, k_[2] + .13 * k])
    B.reach(f, who, 'legR', an, pole=np.array([.15, 1., .35]))
    f['R'][B.B['footR']] = B.Ry(24) @ B.Rx(16)
    return f


# (shot, person): both feet on the floor (no crossed leg) and this much further back (metres), so that no shoe stands at the tip of a speaker's nose or chin (Sam's v6, looked at 24 Dec)
FEET_BACK = {(5, 'mp22'): .20, (5, 'mp21'): .16}


def seated(who, seed, pose, t, view, a_head, tip, loud=None, talk=None, back=0.):
    """The frame of somebody on their bench at a moment t, and what makes it differ from the last (its key)."""
    r = np.random.default_rng(seed + 5)
    s = B.CAST[who]
    f = PO.sit(who, h=SEAT, lean=float(r.uniform(-3, 3)) - (9 if pose == 'back' else 0) + (4 if pose == 'thinking' else 0), slump=float(r.uniform(0, 5)) + (4 if pose == 'back' else 0),
               knees=float(r.uniform(.03, .08)) if s['sex'] == 'm' else 0., tuck=tuple(back + r.uniform(0, .08, 2)))
    f['face'] = dict(B.FACE)
    f['tip'] = max(tip, .34)
    # they blink, glance away and back, and shift: held moments, never a sway
    beat, off = 2.6 + 1.6 * r.random(), r.random() * 4
    n, u = divmod(t + off, beat)
    blink = u < .13
    rr = np.random.default_rng(seed * 31 + int(n))
    glance = float(rr.choice((-55, 0, 0, 0, 0, 40)))
    bob = int(rr.integers(3)) - 1
    shut = loud and (rr.random() < .25)                                 # out of breath: the mouth shuts, the arm stays up
    f['R'] = np.array(f['R'])
    f['R'][B.B['head']] = B.Rz(2.2 * bob) @ f['R'][B.B['head']]
    key = (int(n), blink)
    if loud is not None:                                                # he joins in: from his lap up, never from one picture to the next (Sam, 24 Dec: the Speaker's arms)
        step = round(math.sin(2 * math.pi * (t * 1.25 + r.random())) * loud, 1)
        a = round(loud, 2)
        if loud > .35 and not shut:
            f['face'].update(SHOUT, mo=.35 + .4 * abs(step))
        f['glide'] = True
        if r.random() < .5:
            f['wave'], f['held'], up = step, {'R': dict(kind='paper', tilt=22 * step, open=1)}, [('wave', a)]
        else:
            up = [('out', a * (.80 + .20 * step))]
        f['arms'] = {'R': up + [('lap', 1 - up[0][1])] if a > .01 else 'lap', 'L': 'lap'}
        headed(f, view, a_head)
        if blink:
            f['face']['open'] = .04
        return f, key + (a, step, bool(shut))
    if pose == 'reading':
        f['arms'], f['held'] = 'read', {'R': dict(kind='paper', open=1), 'L': dict(kind='paper', open=1)}
        f['R'][B.B['head']] = B.Rx(13) @ f['R'][B.B['head']]
        f['face'].update(open=.55, looky=-.6)
    else:
        if pose == 'crossed' and not back:
            crossed(f, who, view)
        f['arms'] = {'folded': 'folded', 'thinking': 'thinking', 'crossed': 'clasped'}.get(pose, 'lap')
        headed(f, view, a_head + glance)
    if blink:
        f['face']['open'] = .04
    if talk:
        f['ex'] = talk
        key += (tuple(sorted((k, round(v, 2)) for k, v in talk.items())),)
    return f, key


def pose_of(p, i):
    n = CC.pose_for(i)
    w = people()[p][0]
    if w == 'healey':
        return 'thinking'                                               # he listens chin on hand (the plan)
    if w in ('burnham', 'badenoch'):
        return 'lap'
    return 'reading' if 'reading' in n else POSES.get(n, 'lap')


def face_dir(p):
    return (-p[0], 0.)                                                  # they face each other across the floor


_SIDE = {}


def drawn(cm, p):
    """What drawing a seat's MP is: the one most of their side of the House is in this camera, so neighbours on a bench never differ, unless their own turn is far from it."""
    k = (tuple(cm.pos), round(cm.focal), p[0])
    a = view_of(cm, (p[2], p[3], p[4]), face_dir(p))
    if k not in _SIDE:
        n = {}
        for q in people():
            (X, Y), _ = cm.project((q[2], q[3] + .7, q[4]))
            if q[0] == p[0] and cm.depth((q[2], q[3], q[4])) > .5 and 0 < X < W and 0 < Y < H:
                v = VIEW(view_of(cm, (q[2], q[3], q[4]), face_dir(q)))
                n[v] = n.get(v, 0) + 1
        _SIDE[k] = max(n, key=n.get) if n else VIEW(a)
    v = _SIDE[k]
    return v if abs(wrap(a - FL.VIEWS[v])) < 64 else VIEW(a)


def place(cm, p):
    """(X, Y of the seat under their hips, dots to one of their metres, depth, what drawing, tip) of a seat"""
    s, k, x, yp, z = p
    v = drawn(cm, p)
    (X, Y), _ = cm.project((x, yp + CS.SPEC['seat_h'], z))
    ppm = cm.project((x, yp + CS.SPEC['seat_h'] + .3, z))[1] * F_
    d = cm.depth((x - s * (.36 if v == 'front' else 0.), yp + .4, z)) - (.12 if v in ('right', 'left') else 0)
    return X, Y, ppm, d, v, tip_of(cm, (x, yp + .4, z))


def kept(name, a, make):
    """A job's cards, kept on disk: drawn again only when CARDS (raise it when the crowd's drawing changes) or the job is another."""
    import hashlib
    import pickle
    d = os.path.join(DATA, 'cards')
    os.makedirs(d, exist_ok=True)
    moved = [(k, v) for k, v in sorted(FEET_BACK.items()) if k[0] == a[0]]                # a shot's own feet are part of what its cards are kept under
    fn = os.path.join(d, f"{name}-{a[0]:02d}-{hashlib.md5(repr((CARDS, a) + ((moved,) if moved else ())).encode()).hexdigest()[:16]}.pkl")
    if os.path.exists(fn):
        return pickle.load(open(fn, 'rb'))
    r = make(a)
    pickle.dump(r, open(fn + f'.{os.getpid()}', 'wb'))
    os.replace(fn + f'.{os.getpid()}', fn)
    return r


def moment(cm, i, p, t, key=False):
    """What the MP of seat p does at a moment t of shot i: (the frame, which drawing[, what makes it differ from another])."""
    who, n = people()[p]
    ensure(who)
    X, _, _, d, v, tip = place(cm, p)
    t0 = SC.start(i)
    look = SC.focus(SC.SHOTS[i][2])
    ah = view_of(cm, (p[2], p[3], p[4]), (look[0] - p[2], look[1] - p[4]))
    L = LOUD.get(i)
    r = np.random.default_rng(n * 13 + i)
    joins = bool(L and L[0][0] == p[0] and r.random() < L[0][1] and (v == 'front' or d > cm.depth((p[0] * abs(p[2]), .8, SC.seat_of('burnham')[4])) + .8) and not (who in ('burnham', 'badenoch', 'healey')))
    late = float(r.uniform(0, .6))
    bobs = i == len(SC.SHOTS) - 1 and r.random() < .09 and who.startswith('mp')      # the last shot: the next MPs get up to catch his eye
    pose = 'lap' if bobs else pose_of(p, n) if .15 * W < X < .85 * W or v == 'front' or not who.startswith('mp') else 'lap'         # somebody at or past the picture's edge does not put a lone hand across whoever is in it
    f, k = seated(who, n, pose, t, v, ah, tip, loud=float(sm(t - t0, L[1] + late, L[1] + late + 1.)) if joins else None, back=FEET_BACK.get((i, who), 0.))
    u = float(np.clip((t - t0 - .9 - 2 * late) / .8, 0, 1)) if bobs else 0.
    if u > 0:
        f, k = dict(PO.rise(who, SEAT, u, room=ROOM if p[1] else None), tip=tip, face=f['face']), ('up', round(u, 2), k[1])
        headed(f, v, ah)
    return (f, v, k) if key else (f, v)


def crowd_job(a):
    return kept('mp', a, _crowd_job)


def bar_job(a):
    return kept('bar', a, _bar_job)


def _crowd_job(a):
    """One MP through a whole shot: (their cards, which one each picture uses, the depth, the bench)."""
    cv2.setNumThreads(1)
    i, p, times, q = a
    who, n = people()[p]
    ensure(who)
    cm = SC.shot_cam(i)
    X, Y, ppm, d, v, tip = place(cm, p)
    FL.HEADS = {} if ppm * q < 300 else None
    cards, use = {}, []
    for t in times:
        f, _, key = moment(cm, i, p, t, True)
        if key not in cards:
            cards[key] = card(who, f, v, X, Y, SEAT, ppm, q)
        use.append(key)
    B.face_of.__globals__.get('_FACES', {}).clear()
    FL.SAME.clear()
    keys = list(cards)
    return p, [cards[k] for k in keys], [keys.index(k) for k in use], d


def seen(i):
    """The seats whose MPs shot i can show."""
    cm = SC.shot_cam(i)
    skip = SC.empty_seats(i)
    out = []
    for p in people():
        if p in skip or CC.near_camera(p, cm) or cm.depth((p[2], p[3] + .5, p[4])) < .5:
            continue
        (X, Y), k = cm.project((p[2], p[3] + .7, p[4]))
        if -.6 * k < X < W + .6 * k and -.9 * k < Y < H + .9 * k:
            out.append(p)
    return out


# ------------------------------------------------------------------------------------------------ everybody who acts
_LIPS = {}


def lips(name, ws):
    import blocks_speech as BS
    if name not in _LIPS:
        G, cur = [], []
        for w in sorted(ws):
            if cur and w[0] - cur[-1][1] > .45:
                G.append(cur)
                cur = []
            cur.append(w)
        _LIPS[name] = [BS.Lips(c, None) for c in G + ([cur] if cur else [])]
    return _LIPS[name]


def saying(name, ws, t):
    for L in lips(name, ws):
        if L.span[0] - .3 < t < L.span[1] + .4:
            ex, talk = L.at(t)
            ex['jaw'] = min(1.2, ex.get('jaw', 0) * 1.35)
            return {k: v for k, v in ex.items() if abs(v) > .02}, talk
    return {}, 0.


def life(f, t, seed, talk=0.):
    """Breath, a blink, a small nod on the words: the head and chest of anybody standing or sat."""
    f['R'] = np.array(f['R'])
    f['face'] = dict(f['face'])
    b = math.sin(2 * math.pi * t / 4 + seed)
    f['R'][B.B['chest']] = B.Rx(.4 * b) @ f['R'][B.B['chest']]
    a = 2.4 * math.sin(2.1 * t + seed) * (.35 + .65 * talk)
    f['R'][B.B['head']] = B.Rz(a) @ B.Rx(2.2 * talk * math.sin(2 * math.pi * 1.6 * t + seed)) @ f['R'][B.B['head']]
    if (t + seed * .7) % 3.3 < .13:
        f['face']['open'] = .04
    return f


def leader(a, cm, g, q):
    """The PM or the Leader of the Opposition at their box: both palms laid on the box the camera sees, weight on them when leaning, reading or looking up, the hand that makes the point."""
    who, side = a.name, a.side
    P = (a.stand[0], 0., a.stand[1])
    ang = view_of(cm, P, (-side, 0.))
    v = VIEW(ang)
    up, lean = a._share('up', g), a._share('lean', g)
    palms = max([sm(g, t, t + .65) * (1 - sm(g, t + 1.6, t + 2.3)) for t in a.k.get('palms', [])] or [0.])
    point, sweep = a._share('point', g), a._share('sweep', g)
    ex, talk = saying(who, a.k['words'], g)
    f = PO.stand(who)
    tilt = 7. + 12. * lean * (1 - .7 * max(palms, 0))
    f['R'] = np.array(f['R'])
    for m, s_ in (('abdomen', .45), ('chest', 1.), ('neck', .8 - .3 * up), ('head', .75 - .75 * up)):
        if m in B.B:
            f['R'][B.B[m]] = B.Rx(tilt * s_) @ f['R'][B.B[m]]
    f['R'][B.B['head']] = B.Rx(13 * (1 - up)) @ f['R'][B.B['head']]
    life(f, g, 1.3 if side < 0 else 2.7, talk)
    f['face'].update(looky=-.7 * (1 - up), open=f['face'].get('open', 1.) * (.62 + .38 * up))
    f['ex'] = ex
    smile = a._share('smile', g)
    if smile:
        f['ex'] = dict(ex, smile=max(ex.get('smile', 0), .55 * smile))
    (Xf, Yf), _ = cm.project(P)
    ppm = cm.project((P[0], .9 * F_, P[2]))[1] * F_
    y_ = 1.0                                                            # hung from the middle of the body, so its size on the picture is its distance, whatever the camera's height
    (X, Y), _ = cm.project((P[0], y_ * F_, P[2]))
    hp = a.hands_px(cm)
    put = {sd: ((hp[o][0] - X) / ppm, y_ + (Y - hp[o][1]) / ppm) for sd, o in (('R', 'L'), ('L', 'R'))}
    f['put'], f['glide'] = put, 'ahead'
    on = lambda w, name: [('put', 1 - w), (name, w)] if w > .01 else 'put'
    f['arms'] = {'R': on(max(palms, point, sweep), 'open' if palms >= max(point, sweep) else 'raise' if point > sweep else 'aside'), 'L': on(palms, 'open')}
    to = SC.focus('kb' if side < 0 else 'pm')
    if v != 'back':
        headed(f, v, view_of(cm, P, (to[0] - P[0], to[1] - P[2] + (0 if v == 'front' else 0))) if up > .5 else ang)
    c = card(who, f, v, X, Y, y_, ppm, q, arms='RL')
    return c, cm.depth((P[0], 1., P[2]))


def standing(a, cm, g, q):
    """An MP on their feet at their own seat: a paper in one hand, the other making the point; rising at the start of their turn and settled by the time the shot is on them."""
    p = a.seat()
    s, k, _, yp, _ = p
    x, _, z = a.where()
    who = people()[p][0]
    ensure(who)
    P = (x, yp, z)
    v = VIEW(view_of(cm, P, face_dir(p)))
    f = PO.stand(who)
    ex, talk = saying(a.who, a.words, g)
    life(f, g, 4.1, talk)
    f['ex'] = ex
    w = sm(g, a.span[0] + .8, a.span[0] + 1.3) * (1 - sm(g, a.span[1] - .6, a.span[1]))
    f['arms'] = {'L': 'read', 'R': [('hang', 1 - w), ('open', w)] if w > .01 else 'hang'}
    f['held'], f['glide'] = {'L': dict(kind='paper')}, True
    to = SC.focus('speaker')
    headed(f, v, view_of(cm, P, (to[0] - x, to[1] - z)))
    (X, Y), _ = cm.project((x, yp + 1.0 * F_, z))
    ppm = cm.project((x, yp + 1.0 * F_, z))[1] * F_
    return card(who, f, v, X, Y, 1.0, ppm, q), cm.depth((x, yp + .85, z))


T_UP, T_STAND, T_DOWN = SC.T_SPK_UP, SC.T_SPK_STAND, SC.start(13) - .1
CHAIR_SEAT = .80


def speaker(cm, g, q):
    """The Speaker: reads in his chair, looks up to call the PM; stands for "Order", his hand out over the floor, sits again."""
    who = 'speaker'
    a = SC.actors()['speaker']
    P = (0., .45, SC.CHAIR[1] + .31)
    v = VIEW(view_of(cm, P, (0., -1.)))
    h = .36 / F_ + .0
    u = float(np.clip((g - T_STAND) / 1.0, 0, 1)) * (1 - float(np.clip((g - T_DOWN) / 1.0, 0, 1)))
    f = PO.rise(who, h, u)
    ws = SC.words('The Prime Minister.', SC.start(1) + .9) if not hasattr(a, 'words') else a.words
    ex, talk = saying(who, ws, g)
    up = max(sm(g, T_UP, T_UP + .5) * (1 - sm(g, SC.start(3), SC.start(3) + .5)), sm(g, T_STAND - .3, T_STAND + .1))
    f = dict(f, R=np.array(f['R']))
    life(f, g, .4, talk)
    if u <= 0:
        f['tip'] = max(.28, tip_of(cm, P))
    down = max(sm(g, T_UP, T_UP + .8) * (1 - sm(g, SC.start(3), SC.start(3) + .8)), sm(g, T_STAND - .28, T_STAND + .45))      # his papers go down into his lap, in both hands, as he looks up
    if u < .5:
        f['glide'] = True
        f['arms'] = 'read' if down <= .01 else 'lap' if down >= .99 else {sd: [('read', 1 - down), ('lap', down)] for sd in 'LR'}
        f['held'] = {sd: dict(kind='paper', two=1) for sd in 'LR'} if down < .99 else {}
    f['R'][B.B['head']] = B.Rx(13 * (1 - up)) @ f['R'][B.B['head']]
    f['face'].update(looky=-.7 * (1 - up), open=f['face'].get('open', 1.) * (.6 + .4 * up))
    o = sm(g, T_STAND + 1.0, T_STAND + 1.6) * (1 - sm(g, T_STAND + 3.0, T_STAND + 3.6))
    if u >= 1:
        f['glide'] = True
        f['arms'] = {'R': [('hang', 1 - o), ('aside', o)] if o > .01 else 'hang', 'L': 'hang'}
    f['ex'] = ex
    floor = .80 - .36                                                    # the step his chair stands on
    y_ = .36 / F_
    (X, Y), _ = cm.project((0., floor + .36, P[2]))
    ppm = cm.project((0., floor + .6, P[2]))[1] * F_
    return card(who, f, v, X, Y, y_, ppm, q), cm.depth((0., 1., SC.CHAIR[1] - .05))


def heckler(a, cm, g, q):
    p = SC.seat_of(a.seat_name)
    X, Y, ppm, d, v, tip = place(cm, p)
    ex, talk = saying('heckle', a.words, g)
    to = SC.focus(a.to)
    f, _ = seated('burnham', 3, 'lap', g, v, view_of(cm, (p[2], 0, p[4]), (to[0] - p[2], to[1] - p[4])), tip, talk=ex or None)
    w = sm(g, a.words[0][0] - .15, a.words[0][0] + .1) * (1 - sm(g, a.words[-1][1] + .1, a.words[-1][1] + .5))
    if w > .01:
        f['arms'] = {'R': [('lap', 1 - w), ('out', w)], 'L': 'lap'}
        f['face'].update(brow_in=-.4)
    return card('burnham', f, v, X, Y, SEAT, ppm, q), d, p


# ------------------------------------------------------------------------------------------------ the Bar end (camera 1)
def _bar_job(a):
    """The MPs at the doors: two rows of cross benches full, a group standing at the Bar."""
    cv2.setNumThreads(1)
    i, n, w, times, q = a
    kind, x, yp, zz = w[:4]
    cm = SC.shot_cam(i)
    who = mp(600 + n)
    ang = view_of(cm, (x, 0, zz), (0., 1.))
    v, to = VIEW(ang), SC.focus(SC.SHOTS[i][2])
    ah = view_of(cm, (x, 0, zz), (to[0] - x, to[1] - zz))
    FL.HEADS = {}
    cards, use = {}, []
    for t in times:
        if kind == 'sit':
            f, key = seated(who, 600 + n, ('lap', 'folded', 'reading')[n % 3], t, v, ah, tip_of(cm, (x, yp + .4, zz)))
            (X, Y), _ = cm.project((x, yp + CS.SPEC['seat_h'], zz))
            ppm, y_, d = cm.project((x, yp + .6, zz))[1] * F_, SEAT, cm.depth((x, yp + .36, zz + .26))
        else:
            f, key = PO.stand(who), (int((t + n * .37) % 2.9 < .13),)
            f['face'] = dict(B.FACE, open=.04 if key[0] else 1.)
            f['arms'] = 'read' if w[4] else (None, 'folded', 'clasped', 'behind')[n % 4]
            f['held'] = {'R': dict(kind='paper'), 'L': dict(kind='paper')} if w[4] else {}
            if not f['arms']:
                f.pop('arms')
            headed(f, v, ah)
            (X, Y), _ = cm.project((x, 0., zz))
            ppm, y_, d = cm.project((x, .8, zz))[1] * F_, 0., cm.depth((x, 1., zz))
        if key not in cards:
            cards[key] = card(who, f, v, X, Y, y_, ppm, q)
        use.append(key)
    keys = list(cards)
    B.face_of.__globals__.get('_FACES', {}).clear()
    return w, [cards[k] for k in keys], [keys.index(k) for k in use], d


def bar_people():
    S_ = CS.SPEC
    who = []
    for k, (yp, z1) in enumerate(CS.CROSS):
        zs = z1 - .04 - CC.HIP_IN
        for s in (-1, 1):
            for x in np.arange(CS.CROSS_X + .30, S_['wall_x'] - .3, CC.PITCH):
                who.append(('sit', s * float(x), yp, zs))
    return who + [('stand', x, 0., zz, pap, deg) for x, zz, pap, deg in SC.BAR_STAND]


# ------------------------------------------------------------------------------------------------ a shot
def acting(i, cm, g):
    """[(kind, person)] who is drawn for every picture of this moment."""
    A = SC.actors()
    out = [('box', a) for k, a in A.items() if k in ('pm', 'kb') and a.on(g)]
    out += [('stand', A[k]) for k in ('leader', 'backbencher') if A[k].on(g) and i in (11, 12)]
    if A['heckle'].on(g):
        out.append(('heckle', A['heckle']))
    if cm.depth((0., 1., SC.CHAIR[1])) > .3:
        out.append(('speaker', None))
    return out


def picture(a):
    """One picture: the room, then everybody from the far end of the room to the lens."""
    cv2.setNumThreads(1)
    i, g, q, crowd, out = a
    people()                                                            # (a helper new to the job knows nobody yet)
    R = _room(i, q)
    cm = SC.shot_cam(i)
    rgb, z = R['rgb'].copy(), R['z']
    mps = lambda p: len(p) == 5 and p[0] in (-1, 1)
    A_ = {}
    ahead_ = lambda p: A_.setdefault((p[0], p[1]), ahead(cm, p, R['bench']))
    todo = [(d, c, z, R.get(f'seat{p[0]}_{p[1]}') if mps(p) else None, None, reach(cm, p, c, q) if mps(p) else d, ahead_(p) if mps(p) else None) for p, c, d in crowd]
    for kind, w in acting(i, cm, g):
        if kind == 'box':
            c, d = leader(w, cm, g, q)
            todo.append((d, c, R['znt'], None, R['tz'], d, None))
        elif kind == 'stand':
            c, d = standing(w, cm, g, q)
            p = w.seat()
            todo.append((d, c, z, R.get(f'seat{p[0]}_{p[1]}'), None, d, ahead_(p)))
        elif kind == 'heckle':
            c, d, p = heckler(w, cm, g, q)
            todo.append((d, c, z, R.get(f'seat{p[0]}_{p[1]}'), None, reach(cm, p, c, q), ahead_(p)))
        else:
            c, d = speaker(cm, g, q)
            todo.append((d, c, z, None, None, d, None))
    FL.SAME.clear()                                                     # (big heads kept from picture to picture filled the memory: a render was killed half way)
    for _, c, zz, seat, tz, d, over in sorted(todo, key=lambda t: -t[0]):
        lay(rgb, zz, c, d, seat, tz, over)
    if out is None:
        return rgb
    import house_look
    from PIL import Image
    house_look.for_sam(Image.fromarray(rgb)).save(out)
    return out


_R = {}


def _room(i, q):
    if (i, q) not in _R:
        _R.clear()
        _R[i, q] = room(i, q)
    return _R[i, q]


def shot_cards(ex, i, times, q):
    """Every seated MP's cards for these moments: a list for each moment of (seat, card, depth)."""
    jobs = [ex.submit(crowd_job, (i, p, times, q)) for p in seen(i)]
    if SC.SHOTS[i][0] == 1:
        jobs += [ex.submit(bar_job, (i, n, w, times, q)) for n, w in enumerate(bar_people()) if SC.shot_cam(i).depth((w[1], 1., w[3])) > 2]
    R = [j.result() for j in jobs]
    return [[(p, cs[use[k]], d) for p, cs, use, d in R if cs[use[k]] is not None] for k in range(len(times))]


def pool():
    import multiprocessing as mp_
    from concurrent.futures import ProcessPoolExecutor
    return ProcessPoolExecutor(4, mp_context=mp_.get_context('forkserver'))


def still(out, shots, t=None, q=1.):
    from PIL import Image
    fs = []
    with pool() as ex:
        list(ex.map(room, shots))
        J = []
        for i in shots:
            g = SC.start(i) + (SC.SHOTS[i][1] * .55 if t is None else t)
            J.append(ex.submit(picture, (i, g, q, shot_cards(ex, i, [g], q)[0], f'{out}.{i}.png')))
        fs = [j.result() for j in J]
    im = [np.array(Image.open(f)) for f in fs]
    Image.fromarray(np.hstack(im)).save(out, quality=90)
    for f in fs:
        os.remove(f)
    return out


def film(out, shots=None, size='720:1280', q=2 / 3):
    """Every picture of every shot (12 a second), PROGRESS as it goes (Sam, 20 Dec: renders must report)."""
    import subprocess
    import time
    shots = list(range(len(SC.SHOTS))) if shots is None else shots
    tmp = os.path.join(DATA, 'frames')
    os.makedirs(tmp, exist_ok=True)
    ks = {i: [k for k in range(int(round(SC.secs() * FPS))) if SC.shot_at((k + .5) / FPS) == i] for i in shots}
    total, done, told, t0 = sum(len(v) for v in ks.values()), 0, 0, time.time()
    with pool() as ex:
        list(ex.map(room, shots))
        print('rooms drawn, %.0f s' % (time.time() - t0), flush=True)
    for i in shots:
        with pool() as ex:                                               # new helpers for every shot: what a shot leaves in memory goes with it
            times = [(k + .5) / FPS for k in ks[i]]
            C = shot_cards(ex, i, times, q)
            for _ in ex.map(picture, [(i, g, q, c, f'{tmp}/f{k:04d}.png') for k, g, c in zip(ks[i], times, C)], chunksize=4):
                done += 1
                p = 100 * done // total
                if p // 5 > told:
                    told = p // 5
                    print('PROGRESS %d%% (%d of %d drawings, %.0f s)' % (p, done, total, time.time() - t0), flush=True)
    every = [k for k in range(int(round(SC.secs() * FPS))) if os.path.exists(f'{tmp}/f{k:04d}.png')]      # some shots drawn again: the others' pictures are the ones already there
    lst = os.path.join(tmp, 'list.txt')
    open(lst, 'w').write(''.join(f"file 'f{k:04d}.png'\nduration {1 / FPS:.6f}\n" for k in every))
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-i', lst, '-r', str(FPS), '-c:v', 'libx264', '-crf', '20', '-pix_fmt', 'yuv420p', '-vf', 'scale=' + size, '-movflags', '+faststart', out], check=True)
    return out


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['still']:
        print(still(a[1], [int(v) - 1 for v in a[2].split(',')], float(a[3]) if len(a) > 3 and a[3] != '-' else None, float(a[4]) if len(a) > 4 else 1.))
    elif a[:1] in (['film'], ['all']):
        clean = os.path.join(DATA, 'clean.mp4')
        film(clean, [int(v) - 1 for v in a[2].split(',')] if len(a) > 2 else None)
        import finish
        finish.burn_subtitles(SC, clean, a[1])
        print('done', a[1], flush=True)
    else:
        print(__doc__)
