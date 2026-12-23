"""MAP  blocks_dance: flat people dancing (body kit stage 6, part 3; Sam, 23 Dec). All of it flat drawings, any build, any clothes, on the beat.

  dance(name, who, beats=16, bpm=116, late=0) -> frames facing us, 24 a second. DANCES: step (side to side, a clap), disco (the arm up and down across), dad (elbows in, fists, knees), wave (arms overhead,
                  swaying), pogo (jumping, arms up), hips (hands on hips, hips out), twirl (steps, then once round on the spot: front, side, back, side)
  pair(a, b, ...) .... two people slow dancing, side on, holding each other: a Bout-like dict (draw it with couple())
  conga(who, ...) .... a line, side on, hands on the shoulders in front, three steps and a kick: draw it with line()

A key says where hips, feet and hands are in the picture, on a beat: K(x, dip, lean, head, L, R, hL, hR). x: hips to the side, L, R: (feet to the side, lift), hands: (out, up, ahead) from the shoulder in arm
lengths, out is away from the body. The own left hand is on the right of the picture. Feet are planted between steps; the body gets to a key early and settles on it, the way people hit a beat.
"""
import numpy as np

import blocks_acts as AC
import blocks_body as B
import blocks_flat as FL
import blocks_moves as M
import blocks_poses as PO

FPS = M.FPS
SMILE = dict(mc=.13, open=.95, brow=.15)
JOY = dict(open=.9, brow=.5, mc=.16, mw=.30, mo=.35, teeth=1.3)

HANG = (.16, -.96, .10)
FRONT = (-.18, -.52, .55)                                              # hands together in front of the chest


def K(x=0., dip=.02, lean=0., head=0., L=(.09, 0.), R=(.09, 0.), hL=HANG, hR=HANG, turn=0., hips=0., eL=(.8, -.7), eR=(.8, -.7), clap=0., hipL=0., hipR=0.):
    """One key. lean: the whole trunk tips to the right of the picture (degrees); hips: the hips tip against it; e: which way the elbow points (out, up);
    clap: 1, the hands meet in front of the chest; hipL, hipR: 1, that hand is on its hip."""
    return dict(x=x, dip=dip, lean=lean, head=head, L=L, R=R, hL=hL, hR=hR, turn=turn, hips=hips, eL=eL, eR=eR, clap=clap, hipL=hipL, hipR=hipR)


def flip(d):
    """The same key the other way round."""
    return dict(d, x=-d['x'], lean=-d['lean'], head=-d['head'], hips=-d['hips'], turn=-d['turn'], L=d['R'], R=d['L'], hL=d['hR'], hR=d['hL'], eL=d['eR'], eR=d['eL'], hipL=d['hipR'], hipR=d['hipL'])


def frame(q, d):
    """One picture's frame from a key's numbers. Feet: the leg reaches the planted ankle; arms: the hand is where the key says."""
    k, who = q.k, q.who
    rz = lambda a: B.Rz(-a)
    y = q.up - float(d['dip']) * k
    f = M.pose(root=(d['x'] * k, y + d.get('jump', 0.) * k, 0), head=0)
    R = f['R']
    lean, hips = float(d['lean']), float(d['hips'])
    for n, a in (('pelvis', hips), ('abdomen', (hips + lean) / 2), ('chest', lean), ('clavL', lean), ('clavR', lean), ('neck', (lean + d['head']) / 2), ('head', d['head'])):
        R[B.B[n]] = rz(float(a))
    J = B.joints(who, f)
    for sd in 'LR':
        sg = B.SG[sd]
        fx, lift = [float(v) for v in d[sd]]
        pitch = float(np.clip(lift * 260, 0, 34))
        z, ay, _ = q.foot(0., pitch)
        an = np.array([sg * fx * k, ay + lift * .75 * k + d.get('jump', 0.) * k, z])
        if d.get('jump', 0.) > .02:
            pitch = min(38., 300 * d['jump'])
        h = J['hip' + sd]
        far = (q.T + q.S) * .9985
        if np.linalg.norm(an - h) > far:                               # never further than the leg is long: the heel comes up instead
            an = h + (an - h) * far / np.linalg.norm(an - h)
        R[B.B['foot' + sd]] = B.Ry(sg * 14) @ B.Rx(pitch)
        B.reach(f, who, 'leg' + sd, an, pole=np.array([sg * .34, .1, 1.]))
        hx, hy, hz = [float(v) for v in d['h' + sd]]
        S = J['sh' + sd]
        p = S + rz(lean * .5) @ np.array([sg * hx, hy, hz]) * q.arm
        if d.get('clap', 0.) > 0:
            mid = J['at'](.30)
            w = float(d['clap'])
            p = p * (1 - w) + (np.array([mid[0] + sg * q.r * 1.25, mid[1], q.fr + .10 * k])) * w
        ex, ey = d['e' + sd]
        B.reach(f, who, 'arm' + sd, p, pole=np.array([sg * float(ex), float(ey), -.15]))
        R[B.B['hand' + sd]] = R[B.B['farm' + sd]].copy()
    f['face'] = dict(B.FACE, **d.get('face', SMILE))
    a = {sd: [('hip', float(d['hip' + sd])), ('hang', 1 - float(d['hip' + sd]))] for sd in 'LR' if d.get('hip' + sd, 0.) > .01}
    if a:
        f['arms'] = a
    if abs(d.get('yaw', 0.)) > 1e-6:
        T = B.Ry(float(d['yaw']))
        c = np.array([f['root'][0], 0, f['root'][2]])
        f = dict(f, R=np.einsum('ij,njk->nik', T, f['R']), root=T @ (np.asarray(f['root']) - c) + c)
    return f


def _step():
    """Step to the side, bring the other foot in, clap; and back."""
    out = K(0, .060, 3, -3, (.24, 0), (.24, 0), (.46, -.66, .1), (.40, -.72, .1), hips=-3)
    clap = K(.18, .020, 3, 5, (.24, 0), (-.12, 0), clap=1., eL=(1, -.5), eR=(1, -.5))
    return [(0, out), (1, clap), (2, flip(out)), (3, flip(clap))], 4


def _disco():
    """The arm goes up to the sky on one side, then down across the body to the other; the hip pushes out under it."""
    up = K(.07, .030, -7, 5, (.13, 0), (.16, .045), (.62, .74, .05), hips=8, eL=(.7, -.6), hipR=1.)
    dn = K(-.07, .060, 6, -5, (.13, .045), (.16, 0), (-.42, -.62, .5), hips=-7, eL=(.8, -.7), hipR=1.)
    return [(0, up), (1, dn), (2, up), (3, dn), (4, flip(up)), (5, flip(dn)), (6, flip(up)), (7, flip(dn))], 8


def _dad():
    """Elbows in, fists going round, knees bobbing, not much else."""
    a = K(.035, .070, 4, 7, (.12, 0), (.12, .02), (.04, -.10, .25), (-.16, -.46, .3), hips=-4, eL=(.3, -1), eR=(.4, -1))
    b = K(-.035, .030, -3, -6, (.12, .02), (.12, 0), (-.16, -.46, .3), (.04, -.10, .25), hips=3, eL=(.4, -1), eR=(.3, -1))
    return [(0, a), (1, b), (2, a), (3, b)], 4


def _wave():
    """Both arms overhead, the whole body swaying under them."""
    a = K(.08, .015, 9, 4, (.12, 0), (.14, .03), (.44, .84, 0), (-.02, .92, 0), hips=-5, eL=(1, -.1), eR=(1, .2))
    return [(0, a), (2, flip(a))], 4


def _pogo():
    """Straight up and down, arms in the air."""
    dn = dict(K(0, .110, 0, 0, (.10, 0), (.10, 0), (.36, .52, .1), (.36, .52, .1), eL=(1, -.4), eR=(1, -.4)), jump=0.)
    up = dict(K(0, .0, 3, -4, (.09, 0), (.09, 0), (.28, .92, 0), (.28, .92, 0), eL=(1, .1), eR=(1, .1)), jump=.13)
    return [(0, dn), (.5, up), (1, dn), (1.5, flip(up))], 2


def _hips():
    a = K(.075, .035, -5, 6, (.12, 0), (.15, .035), hipL=1., hipR=1., hips=9)
    b = dict(a, dip=.055, x=.055, hips=6)
    return [(0, a), (1, b), (2, flip(a)), (3, flip(b))], 4


def _twirl():
    """Two steps, an arm up, once round on the spot, and out of it with the arms open."""
    s = K(.10, .050, 4, -4, (.22, 0), (.04, .045), (.40, -.66, .2), (.30, -.72, .2), hips=-3)
    w = K(0, .055, 0, 0, (.10, 0), (.10, 0), (-.20, -.50, .4), (.50, -.40, .2), eL=(1, -.4), eR=(1, -.4))
    r = lambda a: dict(K(0, .012, 0, 0, (.055, 0), (.055, 0), (.10, .95, .05), eL=(1, .1), hipR=1.), yaw=a)
    e = dict(K(0, .055, 0, 0, (.17, 0), (.17, 0), (.80, .32, .1), (.80, .32, .1), eL=(.3, -1), eR=(.3, -1)), yaw=360.)
    return [(0, s), (1, flip(s)), (2, s), (2.8, w), (3.2, r(0.)), (5.7, r(360.), 'line'), (6.2, e), (7, dict(e, dip=.03)), (7.999, e), (8, dict(e, yaw=0.), 'cut')], 8


DANCES = dict(step=_step, disco=_disco, dad=_dad, wave=_wave, pogo=_pogo, hips=_hips, twirl=_twirl)


def _through(keys, n, beats, bpm, late, soft):
    """Keys on beats, over and over: the numbers of every picture."""
    names = [m for m in ('x', 'dip', 'lean', 'head', 'L', 'R', 'hL', 'hR', 'turn', 'hips', 'eL', 'eR', 'jump', 'yaw', 'clap', 'hipL', 'hipR') if any(m in q[1] for q in keys)]
    at = [q[0] for q in keys]
    V = {m: np.array([np.atleast_1d(np.asarray(q[1].get(m, 0.), float)) for q in keys]) for m in names}
    out = []
    for i in range(n):
        b = (i / FPS * bpm / 60 + late) % beats
        j = int(np.searchsorted(at, b, side='right')) - 1
        nx = (j + 1) % len(keys)
        t1 = at[nx] if nx else beats
        x = (b - at[j]) / (t1 - at[j])
        how = keys[nx][2] if len(keys[nx]) > 2 else None
        w = x if how == 'line' else 0. if how == 'cut' else float(M.smooth(np.clip((x - (1 - soft)) / soft, 0, 1)))      # he stays on the key, then goes: he is there ON the beat
        d = {m: v[j] * (1 - w) + v[nx] * w for m, v in V.items()}
        for sd in 'LR':                                                  # a foot that goes somewhere is picked up, never dragged
            far = abs(V[sd][nx][0] - V[sd][j][0])
            d[sd] = d[sd] + [0, min(.075, far * .4) * np.sin(np.pi * w)]
        out.append({m: (float(v[0]) if len(v) == 1 else v) for m, v in d.items()})
    return out


def dance(name, who, beats=16, bpm=116, late=0., soft=.72, face=None, x=0., yaw=0., still=1.):
    """late: beats ahead of the others; yaw: 180 seen from behind; still: under 1 the same dance done smaller."""
    q = AC.Q(who)
    slow = AC._slow(q)
    keys, loop = DANCES[name]()
    n = int(round(beats * 60 / bpm * FPS))
    P = _through(keys, n, loop, bpm, late, soft)
    small = float(np.clip(1.25 - .55 * (slow - 1), .55, 1.1)) if slow > 1 else 1.
    small *= still     # an older or heavy body dances the same steps, smaller
    F = []
    for i, d in enumerate(P):
        for m in ('lean', 'hips'):
            d[m] *= small
        if 'jump' in d:
            d['jump'] = max(0., d['jump']) * small
            d['dip'] *= .6 + .4 * small
        if name in ('step', 'dad', 'hips', 'disco'):                      # the knees give a little on every beat
            d['dip'] += .012 * (1 + np.cos(2 * np.pi * (i / FPS * bpm / 60 + late)))
        if yaw:
            d['yaw'] = d.get('yaw', 0.) + yaw
        d['face'] = face or (JOY if name in ('pogo', 'twirl') else SMILE)
        f = frame(q, d)
        f['root'] = np.asarray(f['root'], float) + [x, 0, 0]
        F.append(f)
    return F


def track(name, who, view=None, **k):
    """The drawings of a dance. A twirl changes from drawing to drawing as it goes round."""
    return FL.track(who, dance(name, who, **k), view=view)


# ------------------------------------------------------------------------------------------------ two together, side on
def pair(a, b, seconds=5., bpm=84):
    """A slow dance: his hands on her waist, hers on his shoulders, close, rocking from foot to foot."""
    qa, qb = AC.Q(a), AC.Q(b)
    n = int(seconds * FPS)
    gap = qa.fr + qb.fr + .165 * (qa.k + qb.k) / 2
    out = []
    T = np.arange(n) / FPS * bpm / 60 * np.pi / 2
    for me, (q, g, X) in enumerate(((qa, 1, -gap / 2), (qb, -1, gap / 2))):
        k, sgn = q.k, 1 if me == 0 else -1
        o = qb if me == 0 else qa
        ds = []
        for t in T:
            s = np.sin(t) * sgn                                        # both go the same way in the picture
            r = .055 * k * s
            lf = max(0., -s - .45) * .10
            rf = max(0., s - .45) * .10
            L, R = q.foot(.07 * k, 200 * rf * 1.0, 0), q.foot(-.10 * k, 200 * lf, 0)
            waist = np.array([gap - o.bk * .15 + .04 * k, o.up + .10 * o.k]) - [0, 0]
            neck = np.array([gap + .02 * k, o.up + o.sh + .055 * o.k + q.r])
            rel = r                                                    # the other one rocks the same way at the same time
            p = waist if (me == 0) else neck
            p = np.array([min(p[0], .92 * q.arm), p[1]]) + [rel, 0]
            ds.append(q.key((r - .015 * k, q.up * .982 - .008 * k * abs(s)), (2 + 2.2 * s, 3 + 2.2 * s, 3 + 2.0 * s), 9 if me == 0 else -2, L, R, hL=('at', p[0], p[1], -.3, -1.), hR=('at', p[0] - .03 * k, p[1] - .02 * k, -.3, -1.)))
        F = [q.frame(d) for d in ds]
        for f in F:
            f['face'] = dict(B.FACE, open=.30, mc=.09)
        view = 'right' if g == 1 else 'left'
        F = AC.face(F, view)
        for f in F:
            f['root'] = np.asarray(f['root'], float) + [X, 0, 0]
        out.append(FL.track(q.who, F, view=view))
    return dict(G=out, n=n)


def couple(S, d, i):
    """Both, holding on: the near arm of the one behind comes over the other."""
    i %= d['n']
    for G in d['G']:
        FL.shadow(S, G[i])
    FL.person(S, dict(d['G'][1][i]))
    FL.person(S, dict(d['G'][0][i]))
    was, G = S.im.copy(), dict(d['G'][1][i])                                 # her near arm lies on his shoulder, in front of him
    FL._arm(S, G, G['near'])
    m = S.tube(np.linspace(G['sh' + G['near']], G['el' + G['near']], 14), np.full(14, .085 * G['k'])) | S.tube(np.linspace(G['el' + G['near']], G['hand' + G['near']], 14), np.full(14, .075 * G['k'])) | S.disc(G['hand' + G['near']], B.hand_r(G['s']) * G['k'] + .02)
    S.im[m <= 127] = was[m <= 127]


def conga(folk, seconds=6., bpm=116, speed=None):
    """One behind the other, hands on the shoulders in front, one two three KICK. folk[0] leads."""
    Q = [AC.Q(w) for w in folk]
    n = int(seconds * FPS)
    k0 = np.mean([q.k for q in Q])
    st = .29 * k0                                                      # a step
    beat = 60 / bpm
    G, x = [], 0.
    for j, q in enumerate(Q):
        k = q.k
        if j:
            x -= Q[j - 1].bk + q.arm * .80 - .02 * k + .04
        # feet: a step a beat, L R L then R kicks, then R L R then L kicks
        def feet(t):
            """(ankle ahead of the start, height, pitch) of each foot and the middle at t beats."""
            pos = {'L': 0., 'R': 0.}
            b, who_, out = 0, 'L', None
            bb = int(np.floor(t))
            for b in range(bb + 1):
                c = b % 8
                kick = c in (3, 7)
                sd = 'LRLRRLRL'[c]
                u = min(1., (t - b) / .72) if b == bb else 1.
                u = float(M.smooth(u))
                a = pos[sd]
                if not kick:
                    z = max(pos.values()) + (st if c not in (4, 0) else st * .6)
                    if b < bb or u >= 1:
                        pos[sd] = z
                    else:
                        out = sd, a + (z - a) * u, .055 * np.sin(np.pi * u), 20 * np.sin(np.pi * u)
                elif b == bb:
                    h = np.sin(np.pi * min(1., (t - b)))
                    out = sd, a + .46 * h + .02, .34 * h, -20 * h
                else:
                    pos[sd] = a + .06
            if out:
                sd, z, h, p = out
                pos = dict(pos, **{sd: (z, h, p)})
            return {s_: (v if isinstance(v, tuple) else (v, 0., 0.)) for s_, v in pos.items()}
        F = []
        mids = []
        for i in range(n):
            f_ = feet(i / FPS / beat)
            mids.append(np.mean([min(v[0], 9) if v[1] < .10 else None or min(f_['L'][0], f_['R'][0]) for v in f_.values()]))
        from scipy.ndimage import gaussian_filter1d
        mids = gaussian_filter1d(np.array(mids), 3.5, mode='nearest')
        for i in range(n):
            t = i / FPS / beat
            f_ = feet(t)
            L, R = [(lambda v: (v[0] + q.foot(0, max(v[2], 0))[0], q.foot(0, max(v[2], 0))[1] + v[1] * k, v[2]))(f_[s_]) for s_ in 'LR']
            c = 3 if int(t) % 4 == 3 else 0
            lean = -7 * np.sin(np.pi * (t % 1)) if c else 3
            hip = (mids[i] - .01, q.up * .984 - .010 * k * (1 + np.cos(2 * np.pi * t)))
            if j:
                o = Q[j - 1]
                X0 = G[j - 1][i]['at_sh']
                p = (X0[0] - x - .035 * k, X0[1] + .045 * o.k + q.r * .4)
                h = dict(hL=('at', p[0], p[1], -.2, -1), hR=('at', p[0] - .02, p[1] - .012, -.2, -1))
            else:
                s = np.sin(np.pi * t)
                h = dict(hL=(60 + 26 * s, 128 + 20 * s), hR=(60 - 26 * s, 128 - 20 * s))
            d = q.key(hip, (lean * .5, lean, lean), -2, L, R, **h)
            f = q.frame(d)
            f['face'] = dict(B.FACE, **(JOY if (j + int(t) // 4) % 2 else SMILE))
            F.append(f)
        F = AC.face(F, 'right')
        for f in F:
            f['root'] = np.asarray(f['root'], float) + [x, 0, 0]
        T = FL.track(q.who, F, view='right')
        for g in T:
            g['at_sh'] = g['shR'] + np.array([-.02, .02]) * q.k
        G.append(T)
    return dict(G=G, n=n)


def line(S, d, i):
    """The conga: the last one first, so that hands lie on the shoulders in front."""
    i = min(i, d['n'] - 1)
    for G in d['G']:
        FL.shadow(S, G[i])
    for G in d['G']:
        FL.person(S, dict(G[i]))
