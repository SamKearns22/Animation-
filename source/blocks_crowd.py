"""MAP  blocks_crowd: crowds of flat people (body kit stage 6, part 3; Sam, 23 Dec). Everyone is an invented person of their own (blocks_folk): build, face, hair, clothes; no two neighbours alike.

  crowd(n, what, seed, view, size, ...) ... a crowd stood in rows: dict of who stands where and does what. what: a name of DOES or a mix {'cheer': .6, 'phone': .2, ..}. view: 'front' (they face us) or 'back'
  street(n, seed, size, ...) .............. people walking past each other, each in a lane of their own, some to the left, some to the right, at their own speed
  seats(n, what, seed, size, ...) ......... rows of people sat on benches, facing us, each row higher than the one in front (a chamber, a theatre, a stand); laps and the seat's top show (SEAT, LAP), shoes out in front
  pictures(C, seconds, bg, workers) ....... the finished pictures, 12 a second. Each person is drawn once for each picture of their loop (a card) and laid down back row first, so 30 people cost little more
                                            than a few; still(C, t, bg) one picture
  DOES .................................... watch, cheer, clap, chant (a fist up on the beat), jeer (a fist shaken, shouting), phone (held up, filming), dance (any of blocks_dance), sway

Rows get smaller and higher the further off they are, as a level camera sees them; every line keeps the house pen.
"""
import math
import multiprocessing
from concurrent.futures import ProcessPoolExecutor

import cv2
import numpy as np

import blocks_acts as AC
import blocks_body as B
import blocks_dance as DA
import blocks_flat as FL
import blocks_folk as FO
import blocks_moves as M
import blocks_poses as PO
import houseline
from blocks_dance import JOY, K, SMILE, flip
from blocks_reel import CROSS

FPS = M.FPS
SEAT, LAP = .44, .40                                                  # a bench's seat (metres), and how much of a lap and of the seat's top we see (blocks_flat.TIP is .17: too little, people sat on benches looked half stood up)
SHOUT = dict(CROSS, mo=.75, mw=.30, teeth=1.3)
CHANT = dict(open=.9, brow=.3, mo=.7, mw=.22, teeth=1.)
CHEER = dict(open=.85, brow=.6, mc=.16, mw=.33, mo=.7, teeth=1.3)


def _cheer():
    a = K(.02, .045, 3, -4, (.12, 0), (.12, .02), (.42, .82, 0), (.30, .66, .1), eL=(1, .1), eR=(1, -.3), hips=-2)
    b = dict(K(.0, .0, -2, 3, (.11, 0), (.11, 0), (.30, .92, 0), (.46, .84, 0), eL=(1, .1), eR=(1, .1)), jump=.07)
    return [(0, dict(a, jump=0.)), (.5, b), (1, flip(dict(a, jump=0.))), (1.5, flip(b))], 2


def _clap():
    a = K(.015, .02, 1, 2, (.10, 0), (.10, 0), clap=1., eL=(1, -.6), eR=(1, -.6))
    b = K(-.015, .025, -1, -2, (.10, 0), (.10, 0), (.10, -.38, .55), (.10, -.38, .55), eL=(1, -.6), eR=(1, -.6))
    return [(0, a), (.5, b), (1, a), (1.5, b)], 2


def _chant():
    up = K(.02, .010, 3, -3, (.11, 0), (.11, 0), (.16, .95, .05), eL=(1, .1))
    dn = K(.0, .040, 0, 2, (.11, 0), (.11, 0), (.24, .10, .30), eL=(.6, -1))
    return [(0, up), (.5, dn), (1, up), (1.5, dn)], 2


def _jeer():
    a = K(.03, .03, 6, 7, (.13, 0), (.13, 0), (.46, .52, .25), eL=(.8, -.6), hipR=1.)
    b = K(.015, .05, 3, 4, (.13, 0), (.13, 0), (.24, .30, .45), eL=(.8, -.8), hipR=1.)
    return [(0, a), (.5, b), (1, a), (1.5, b), (2, dict(a, x=.05, lean=8)), (2.5, b), (3, a), (3.5, b)], 4


def _watch():
    a = K(.022, .012, 1, 2, (.10, 0), (.10, 0))
    b = K(-.022, .012, -1, -2, (.10, 0), (.10, 0))
    return [(0, a), (4, b)], 8


def _phone():
    a = K(.012, .012, 1, 3, (.10, 0), (.10, 0), hL=HANG_, hR=(.02, .40, .35), eR=(.7, -1))
    return [(0, a), (4, dict(a, x=-.012, head=0, hR=(.05, .43, .35)))], 8


HANG_ = DA.HANG
DA.DANCES.update(cheer=_cheer, clap=_clap, chant=_chant, jeer=_jeer, watch=_watch, phone=_phone, sway=DA._wave)
_FACE = dict(cheer=(CHEER, JOY), clap=(SMILE, JOY), chant=(CHANT,), jeer=(SHOUT, SHOUT, CROSS), watch=({}, {}, SMILE, dict(open=.8)), phone=({}, SMILE), sway=(SMILE, JOY))
DOES = ('watch', 'cheer', 'clap', 'chant', 'jeer', 'phone', 'dance', 'sway')
_LOOSE = ('cheer', 'jeer', 'watch', 'phone', 'clap')                     # nobody does these in time with the rest
_ARMS = (None, None, None, 'folded', 'folded', 'hips', 'clasped', dict(R='carry'))


def _who_does(what, r):
    if isinstance(what, str):
        return what
    k = list(what)
    p = np.array([what[q] for q in k], float)
    return k[int(r.choice(len(k), p=p / p.sum()))]


def crowd(n=24, what='cheer', seed=1, view='front', size=(1080, 720), rows=4, tall=2.6, eye=2.5, apart=.66, bpm=120, kids=.10, foot=None, away=4.2, deep=.95, who=None):
    """n people in rows. tall: how many metres the picture's height is at the front row; eye: how high the camera is; foot: where the front row's feet are, in picture heights from the top
    (over 1: below the picture, so the front row is cut at the legs)."""
    r = np.random.default_rng(seed + 77)
    names = FO.folk(n, seed, kids)
    W, H = size
    px0 = H / tall
    foot = .97 if foot is None else foot
    hz = foot * H - eye * px0                                            # the horizon
    per, i, P = [], 0, []
    share = np.array([away + deep * j for j in range(rows)])
    share = share / share.sum()
    left = n
    for j in range(rows):
        c = int(round(n * share[j])) if j < rows - 1 else left
        c = min(c, left)
        per.append(c)
        left -= c
    for j, c in enumerate(per):
        px = px0 * away / (away + deep * j)
        x0 = -(c - 1) / 2 * apart + (apart * .25 if j % 2 else -apart * .25)
        for a in range(c):
            w = names[i]
            does = _who_does(what, r)
            kid = B.CAST[w]['size'] < .85
            if kid and does == 'phone':
                does = 'watch'
            x = x0 + a * apart + float(r.uniform(-.09, .09))
            P.append(dict(who=w, does=does, x=x, row=j, px=px, ox=W / 2, oy=hz + eye * px, view=view, face=_FACE.get(does, (JOY, SMILE))[int(r.integers(len(_FACE.get(does, (0, 0)))))],
                          late=float(r.uniform(0, 8)) if does in _LOOSE else float(r.uniform(-.09, .09)), flip=bool(r.random() < .5), still=float(r.uniform(.6, 1.05)), arms=_ARMS[int(r.integers(len(_ARMS)))] if does == 'watch' else None,
                          name=(does if does != 'dance' else str(r.choice(['step', 'disco', 'hips', 'dad', 'wave', 'pogo']))), bpm=bpm))
            i += 1
    P.sort(key=lambda p: (-p['row'], p['late'] * 7 % 1))
    return dict(kind='crowd', people=P, size=size, cast={w: B.CAST[w] for w in names}, made=FO.MADE)


def _loop(p):
    """The drawings of one person, once round: (every second picture, how many)."""
    beats = DA.DANCES[p['name']]()[1]
    F = DA.dance(p['name'], p['who'], beats=beats, bpm=p['bpm'], late=p['late'] % beats, face=p['face'], x=p['x'], yaw=180. if p['view'] == 'back' else 0., still=p['still'] if p['does'] != 'watch' else 1.)
    F = F[::2]
    n = len(F)
    if p['does'] in ('watch', 'phone'):                                  # they look about, blink and breathe; nobody is a cut-out
        r = np.random.default_rng(abs(int(p['late'] * 1e4)))
        look, at = 0., 0
        blink = int(r.integers(n))
        for i, f in enumerate(F):
            if i >= at:
                look, at = float(r.choice((-.8, 0, 0, .8))), i + int(r.integers(9, 20))
            f['face'] = dict(f['face'], lookx=look, **({'open': .04} if i % n in (blink, (blink + 1) % n) else {}))
    for f in F:
        if p['arms']:
            f['arms'] = p['arms']
        if p['does'] == 'phone':
            f['held'] = {'R': dict(kind='phone')}
            f['arms'] = {'R': 'read' if p['view'] == 'back' else 'hold'}
    return FL.track(p['who'], F, view=p['view'])


def card(G, p):
    """One drawing on its own, see-through round it: (picture with alpha, its left edge, its top edge), sized and placed for the picture it goes into."""
    px, s = p['px'], G['s']
    c = G['J']['P'][0]
    xs = [G[j + sd][0] for j in ('hand', 'el', 'heel', 'ball') for sd in 'LR'] + [c]
    ys = [G[j + sd][1] for j in ('hand', 'el') for sd in 'LR'] + [G['sp'][-1][1] + .52 * s['size'] ** .3]
    lo, hi = min(xs) - .34, max(xs) + .34
    y1 = max(ys) + .16
    low = max(.10, .06 - min(G[j + sd][1] for j in ('heel', 'ball') for sd in 'LR'))      # room for the shoes (sat, they are out in front of the seat)
    x0, y0 = int(math.floor(p['ox'] + lo * px)), int(math.floor(p['oy'] - y1 * px))
    w, h = int(math.ceil((hi - lo) * px)) + 2, int(math.ceil((y1 + low) * px)) + 2
    at = ((x0 + w / 2 - p['ox']) / px, (p['oy'] - y0 - h / 2) / px)
    im = []
    for bg in ((0, 0, 0), (255, 255, 255)):
        S = FL.Sheet((w, h), at, px, bg=bg)
        FL.shadow(S, G)
        FL.person(S, G)
        im.append(S.done().astype(np.float32))
    a = np.clip(1 - (im[1] - im[0]).mean(-1) / 255, 0, 1)
    col = np.where(a[..., None] > .004, im[0] / np.maximum(a[..., None], .004), 0)
    return np.dstack([np.clip(col, 0, 255), a * 255]).round().astype(np.uint8), x0, y0


def lay(im, c):
    """A card laid on the picture."""
    q, x0, y0 = c
    H, W = im.shape[:2]
    h, w = q.shape[:2]
    a0, b0, a1, b1 = max(0, x0), max(0, y0), min(W, x0 + w), min(H, y0 + h)
    if a1 <= a0 or b1 <= b0:
        return
    k = q[b0 - y0:b1 - y0, a0 - x0:a1 - x0].astype(np.float32)
    al = k[..., 3:] / 255
    r = im[b0:b1, a0:a1]
    r[:] = np.round(r * (1 - al) + k[..., :3] * al).astype(np.uint8)


def _cards(job):
    """Every card one person needs (run in a helper process): a list, and which one each picture of the film uses."""
    cv2.setNumThreads(1)
    p, cast, made, want = job
    B.CAST.update(cast)
    FO.MADE.update(made)
    FL.HEADS = {}
    if p['kind'] == 'walk':
        G = _walk(p, max(want) + 1)
        return [card(G[i], p) for i in want], list(range(len(want)))
    G = _loop(p) if p['kind'] == 'crowd' else _sat(p)
    use = [i % len(G) for i in want]
    need = sorted(set(use))
    return [card(G[i], p) for i in need], [need.index(i) for i in use]


def pictures(C, seconds=4., bg=(222, 214, 200), workers=4, at=None, ):
    """The finished pictures (12 a second), or only those at the seconds in `at`. bg: a colour or a picture. C['before'](picture, row): something drawn before that row (its bench)."""
    want = [int(round(t * 12)) for t in at] if at is not None else list(range(int(round(seconds * 12))))
    W, H = C['size']
    jobs = [(dict(p, kind=C['kind']), {p['who']: C['cast'][p['who']]}, {k: v for k, v in C['made'].items() if k == C['cast'][p['who']]['face']}, want) for p in C['people']]
    if workers > 1:
        with ProcessPoolExecutor(workers, mp_context=multiprocessing.get_context('forkserver')) as ex:      # not 'fork': a helper split off after faces were built here hangs (the calling script needs its __main__ guard)
            cards = list(ex.map(_cards, jobs))
    else:
        cards = [_cards(j) for j in jobs]
    base = np.full((H, W, 3), bg, np.uint8) if not isinstance(bg, np.ndarray) else bg
    if C.get('floor') is not None:
        base = base.copy()
        base[int(C['floor'][0]):] = C['floor'][1]
    out = []
    for j in range(len(want)):
        im, row = base.copy(), None
        for p, (cs, use) in zip(C['people'], cards):
            if C.get('before') and p['row'] != row:
                C['before'](im, p['row'])
            row = p['row']
            lay(im, cs[use[j]])
        out.append(im)
    return out


def still(C, t=0., bg=(222, 214, 200), workers=4):
    return pictures(C, bg=bg, workers=workers, at=[t])[0]


# ------------------------------------------------------------------------------------------------ a street
def street(n=10, seed=3, size=(1080, 720), tall=2.6, eye=2.0, seconds=4., foot=.95, away=5.5, deep=.62, kids=.08):
    """People walking past, each in a lane of their own (so nobody walks through anybody), the far ones first."""
    r = np.random.default_rng(seed + 5)
    names = FO.folk(n, seed, kids)
    W, H = size
    px0 = H / tall
    hz = foot * H - eye * px0
    P = []
    for i, w in enumerate(names):
        px = px0 * away / (away + deep * i)
        half = W / px / 2
        go = 1 if (i + int(r.integers(2))) % 2 else -1
        slow = dict(older=1.35, heavy=1.22, full=1.10, stocky=1.08).get(B.CAST[w].get('build'), 1.)
        sp = 1.15 * float(r.uniform(.92, 1.08)) / (1 + .6 * (slow - 1))
        # somewhere in the picture at the middle of the clip
        x = float(np.linspace(-.72, .72, n)[int((i * 3 + 1) % n)]) * half - go * sp * seconds / 2
        P.append(dict(who=w, row=i, px=px, ox=W / 2, oy=hz + eye * px, view='right' if go > 0 else 'left', x=x, slow=1.30 / sp * B.CAST[w]['size'] ** .5, from_=int(r.integers(0, 14))))
    P.sort(key=lambda p: -p['row'])
    return dict(kind='walk', people=P, size=size, cast={w: B.CAST[w] for w in names}, made=FO.MADE)


def _walk(p, n):
    """A walk that goes on for n pictures (12 a second)."""
    who = p['who']
    slow = float(np.clip(p['slow'], .85, 1.5))
    m = AC.looped(AC._recorded(who, 'walk').plain(), ((2 * n + 26) / FPS) / slow, lo=.8, hi=1.5)
    L = (len(m) - 1) / FPS
    m = m.retime([(0, 0), (L * slow, L)])
    F = M.tracks(who, M.fit(who, m))[p['from_']:][:2 * n:2]
    while len(F) < n:
        F.append(F[-1])
    F = [PO.turn(f, p['view']) for f in F]
    x0 = F[0]['root'][0]
    for f in F:
        f['root'] = np.asarray(f['root'], float) + [p['x'] - x0, 0, 0]
    return FL.track(who, F, view=p['view'])


# ------------------------------------------------------------------------------------------------ rows of seats
def seats(n=18, what=None, seed=9, size=(1080, 720), rows=3, tall=2.5, step=.40, apart=.62, bpm=120, suits=.6, away=6., deep=.8, foot=.93, bench=(64, 104, 74), wood=(134, 92, 60), kids=0.):
    """Rows of people sat facing us, each row on a step above the one in front. what: a mix of sit, clap, jeer, talk, cheer (arms up)."""
    r = np.random.default_rng(seed + 31)
    names = FO.folk(n, seed, kids, suits=suits)
    W, H = size
    px0 = H / tall
    P, i = [], 0
    for j in range(rows):
        c = n // rows + (1 if j < n % rows else 0)
        px = px0 * away / (away + deep * j)
        oy = foot * H - step * j * px0 * .92
        for a in range(c):
            w = names[i]
            P.append(dict(who=w, row=j, px=px, ox=W / 2, oy=oy, view='front', x=((a - (c - 1) / 2) * apart + (.16 if j % 2 else -.16) + float(r.uniform(-.05, .05))), does=_who_does(what or dict(sit=.6, jeer=.25, clap=.15), r),
                          late=float(r.uniform(0, 48)), bpm=bpm, seed=int(r.integers(1e6)), ))
            i += 1
    P.sort(key=lambda p: -p['row'])
    rows_ = {p['row']: (p['px'], p['oy']) for p in P}

    def before(im, j):
        """The bench a row sits on: its back, the wood along the top and the front of its seat."""
        px, oy = rows_[j]
        S = 3
        dk = lambda c, a: tuple(int(v * a) for v in c)
        big = cv2.resize(im, None, fx=S, fy=S, interpolation=cv2.INTER_LINEAR)
        pen = max(1, int(round(houseline.nib(px * S, S, 1.))))
        y_ = lambda h, z: h - LAP * z                                        # a height h, z ahead of the hips, as we see it from a little above
        lip = y_(SEAT, .36)
        for a, b, c in ((.92, .40, bench), (.965, .915, wood), (y_(SEAT, -.16), lip, tuple(min(255, int(v * 1.22)) for v in bench)), (lip, lip - .085, bench), (lip - .085, y_(.0, .30), dk(bench, .74))):      # back, rail, the seat's top, its front edge, the panel under it
            y0, y1 = int((oy - a * px) * S), int((oy - b * px) * S)
            cv2.rectangle(big, (-20, y0), (W * S + 20, y1), c, -1)
            for y in (y0, y1):
                cv2.line(big, (-20, y), (W * S + 20, y), FL.INK, pen, cv2.LINE_AA)
        for x in np.arange(-6, 7) * 1.10 + (.35 if j % 2 else 0):         # the seams of the padding
            q = int((W / 2 + x * px) * S)
            cv2.line(big, (q, int((oy - .915 * px) * S)), (q, int((oy - y_(SEAT, -.16) * px) * S)), FL.INK, pen, cv2.LINE_AA)
        im[:] = cv2.resize(big, (W, H), interpolation=cv2.INTER_AREA)
    return dict(kind='seats', people=P, size=size, cast={w: B.CAST[w] for w in names}, made=FO.MADE, before=before)


def _sat(p, n=48):
    """One person sat, 4 seconds round: settled, looking about, or on at somebody."""
    who, r = p['who'], np.random.default_rng(p['seed'])
    s = B.CAST[who]
    open_ = float(r.uniform(.03, .09)) if s['sex'] == 'm' else float(r.uniform(-.01, .02))      # knees apart, each their own way
    f0 = PO.sit(who, h=SEAT, lean=float(r.uniform(-4, 3)), slump=float(r.uniform(0, 6)), knees=open_, tuck=tuple(r.uniform(0, .10, 2)))
    f0['tip'] = LAP
    does = p['does']
    q = AC.Q(who)
    rest = [dict(L='lap', R='lap'), 'folded', dict(L='lap', R='chin'), 'clasped'][int(r.choice(4, p=(.45, .25, .10, .20)))]
    look, at, blink = 0., 0, int(r.integers(n))
    F = []
    for i in range(n):
        t = i / 12 + p['late'] / 12
        f = dict(f0, R=np.array(f0['R']), root=np.array(f0['root'], float), face=dict(B.FACE))
        b = 2 * math.pi * t * p['bpm'] / 60
        lean = 1.2 * math.sin(2 * math.pi * i / n + p['late'])
        for m, a in (('chest', lean), ('head', lean * 1.8), ('neck', lean * 1.4)):
            f['R'][B.B[m]] = B.Rz(-a) @ f['R'][B.B[m]]
        if i >= at:
            look, at = float(r.choice((-.9, 0, 0, .9))), i + int(r.integers(9, 20))
        f['face'].update(lookx=look, **({'open': .04} if i in (blink, (blink + 1) % n) else {}))
        if does == 'sit':
            f['arms'] = rest
        elif does in ('jeer', 'cheer', 'clap'):
            J = B.joints(who, f)
            w = .5 + .5 * math.cos(b)
            for sd in 'LR':
                S_, sg = J['sh' + sd], B.SG[sd]
                if does == 'clap':
                    mid = J['at'](.27)
                    tgt = np.array([mid[0] + sg * (q.r * 1.2 + .13 * q.k * (1 - w)), mid[1], S_[2] + .30 * q.k])
                elif does == 'cheer' or sd == 'R':
                    tgt = S_ + np.array([sg * (.40 - .16 * w), .45 + .42 * w, .15]) * q.arm
                else:
                    continue
                B.reach(f, who, 'arm' + sd, tgt, pole=np.array([sg, -.5, -.1]))
                f['R'][B.B['hand' + sd]] = f['R'][B.B['farm' + sd]].copy()
            f['arms'] = {} if does != 'jeer' else dict(L='lap')
            f['face'].update(SHOUT if does == 'jeer' else SMILE if does == 'clap' else CHEER)
            f['face']['mo'] = f['face'].get('mo', 0) * (.55 + .45 * abs(math.sin(b / 2 + 1)))
        f['root'][0] += p['x']
        F.append(f)
    return FL.track(who, F, view='front')
