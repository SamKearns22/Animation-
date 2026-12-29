#!/usr/bin/env python3
"""MAP  bodyaudit: how true the flat people's bodies are, standing, front, three-quarter, side and back, beside measured real people (Sam, 29 Dec). It draws nothing for a film and changes nothing.

  measure(who, view) ... one person drawn by the real kit, each piece kept as it is painted; sizes in metres (heights from the floor), and how the pieces join
  VIEWS ................ front, turn (turned a little in), side, back
  real numbers ......... references/anatomy (README.md there: where they come from). Everything is a share of the SHOULDER HEIGHT, so our big heads (Sam's choice) do not spoil the body's score

    python3 notes/learn/body-kit/bodyaudit.py measure OUT.json [WHO,WHO..]      every build (about a minute)
    python3 notes/learn/body-kit/bodyaudit.py table IN.json                     each size beside the real one: % too big (+) or small (-), * = outside 5 to 95 real people in 100
    python3 notes/learn/body-kit/bodyaudit.py joins IN.json                     neck, shirt to trousers, the three-quarter view beside the front
    python3 notes/learn/body-kit/bodyaudit.py torn [WHO,WHO..]                  the far arm's cut edge when turned in, cm (0.3 or less cannot be seen)
What it found on 29 Dec: notes/body-audit-job.md
"""
import json
import os
import sys

H = os.path.dirname(os.path.abspath(__file__))
R = H + '/../../..'
sys.path[:0] = [R + '/source', H]
import cv2                               # noqa: E402
cv2.setNumThreads(1)
import numpy as np                       # noqa: E402
import blocks_body as B                  # noqa: E402
import blocks_flat as FL                 # noqa: E402
import blocks_shapes as SH               # noqa: E402
import rustic                            # noqa: E402

VIEWS = dict(front=('front', 0), turn=('front', 1), side=('right', 0), back=('back', 0))
W, HT, TALL = 560, 1130, 2.26            # 500 dots a metre: 2 mm each
BG = (1, 254, 3)


class Rec(FL.Sheet):
    """The kit's own page, but every piece's shape is kept with the name of the step that drew it."""
    def shape(self, m, col, w=1., hide=None, clip=None, soft=None):
        f = sys._getframe(1).f_code.co_name
        q = m if clip is None else m & clip
        self.kept.append((f, (cv2.resize(q, (self.W // self.ss, self.H // self.ss), interpolation=cv2.INTER_AREA) > 127), tuple(int(c) for c in col[:3])))
        super().shape(m, col, w, hide, clip, soft)


def stand(who, view):
    v, t = VIEWS[view]
    f = B.frame()
    J = B.joints(who, f)
    f['root'] = f['root'] - [0, min(J['ballL'][1], J['ballR'][1], J['heelL'][1], J['heelR'][1]), 0]
    f['R'] = np.einsum('ij,njk->nik', B.Ry(FL.VIEWS[v]), f['R'])
    if t:
        f['turned'] = t
    return FL.track(who, [f])[0]


def draw(who, view):
    rustic.ON[0] = False
    G = stand(who, view)
    S = Rec((W, HT), (G['J']['P'][0], TALL / 2 - .06), HT / TALL, bg=BG)
    S.kept = []
    S.follow()
    FL.person(S, G)
    lab = S.labels()
    return G, S, {n: lab == i + 1 for i, n in enumerate(S.names)}, S.done()


def measure(who, view):
    G, S, L, im = draw(who, view)
    px, k = S.px / S.ss, G['k']
    row = lambda y: int(round(HT / 2 - (y - S.at[1]) * px))
    colx = lambda x: int(round(W / 2 + (x - S.at[0]) * px))
    yof = lambda r: S.at[1] + (HT / 2 - r) / px
    xof = lambda c: S.at[0] + (c - W / 2) / px

    def run(m, y, x=None):
        """(left, right) metres of the stretch of m at height y holding x; without x the whole spread"""
        c = np.nonzero(m[row(y)])[0]
        if not len(c):
            return None
        if x is not None:
            g = np.split(c, np.nonzero(np.diff(c) > 2)[0] + 1)
            c = min(g, key=lambda q: 0 if q[0] <= colx(x) <= q[-1] else min(abs(q[0] - colx(x)), abs(q[-1] - colx(x))))
        return xof(c[0]), xof(c[-1] + 1)
    wid = lambda r: None if r is None else r[1] - r[0]

    def across(m, p, d):
        """how wide a limb is at p, square to its own direction d"""
        n = np.array([-d[1], d[0]])
        t = np.arange(-.16, .16, .001)
        q = np.array([[row(p[1] + n[1] * a), colx(p[0] + n[0] * a)] for a in t])
        on = m[np.clip(q[:, 0], 0, HT - 1), np.clip(q[:, 1], 0, W - 1)]
        i = len(t) // 2
        if not on[i]:
            return None
        a = i
        while a > 0 and on[a - 1]:
            a -= 1
        b = i
        while b < len(t) - 1 and on[b + 1]:
            b += 1
        return float(t[b] - t[a])
    kept = lambda n: [m for f, m, c in S.kept if f == n]
    legs, torso, arms = kept('_legs'), np.logical_or.reduce(kept('_torso')), kept('_arm')
    legs = legs[:2]
    both = legs[0] | legs[1]
    whole = np.any(im != BG, 2) & (np.abs(im.astype(int) - BG).sum(2) > 60)
    M = dict(who=who, view=view, k=k)
    head = L['head']
    ys = np.nonzero(head.any(1))[0]
    F = B.face_of(G['s'])
    u = G['J']['u']
    A = G['A']
    M['crown'], M['chin'] = yof(ys[0]), float(A[1] + (130 - F.y1) * u)
    M['head_h'] = M['crown'] - M['chin']
    hb = G['head_box']
    M['head_w'] = hb[2] - hb[0]
    # shoulder tops as drawn (the point of the shoulder: acromion), the hanging arm's joints
    top = []
    for sd in 'LR':
        c = np.nonzero((torso | np.logical_or.reduce(arms))[:, colx(G['sh' + sd][0])])[0]
        top.append(yof(c[0]))
    M['shoulder'] = float(np.mean(top))
    for n in ('sh', 'el', 'wr', 'hip', 'kn', 'an'):
        M[n + '_y'] = [float(G[n + sd][1]) for sd in 'LR']
        M[n + '_x'] = [float(G[n + sd][0]) for sd in 'LR']
    r_h = B.hand_r(G['s']) * k
    M['hand_d'], M['fingertip'] = 2 * r_h, [float(G['hand' + sd][1] - r_h) for sd in 'LR']
    M['uarm'] = [float(np.linalg.norm(G['el' + sd] - G['sh' + sd])) for sd in 'LR']
    M['farm'] = [float(np.linalg.norm(G['wr' + sd] - G['el' + sd])) for sd in 'LR']
    M['thigh'] = [float(np.linalg.norm(G['kn' + sd] - G['hip' + sd])) for sd in 'LR']
    M['shin'] = [float(np.linalg.norm(G['an' + sd] - G['kn' + sd])) for sd in 'LR']
    M['collar'] = float(FL._on(G, B.COLLAR)[0][1])
    M['hip_y0'] = float(G['J']['P'][1])
    hem = yof(np.nonzero(torso.any(1))[0][-1] + 1)
    M['hem'] = hem
    near = G['near']
    seq = [near] if G['side'] else ['L', 'R']
    # limbs, square to the bone
    skin = [m for (f, m, c) in S.kept if f == '_arm']
    limb = np.logical_or.reduce(skin)
    W_ = {n: [] for n in ('uarm_w', 'elbow_w', 'farm_w', 'wrist_w', 'thigh_w', 'knee_w', 'calf_w', 'ankle_w')}
    for sd in seq:
        Sh, E, Wr, Hp, K, An = (G[n + sd] for n in ('sh', 'el', 'wr', 'hip', 'kn', 'an'))
        mine = [m for m in skin if m[row(E[1]), colx(E[0])] or m[row((Sh[1] + E[1]) / 2), colx((Sh[0] + E[0]) / 2)]]
        mm = np.logical_or.reduce(mine) if mine else limb
        dn, up = B.unit(E - Sh), B.unit(Wr - E)
        W_['uarm_w'].append(across(mm, Sh + (E - Sh) * .5, dn))
        W_['elbow_w'].append(across(mm, E - dn * .01, dn))
        W_['farm_w'].append(max([across(mm, E + (Wr - E) * q, up) or 0 for q in (.15, .22, .3, .4)]))
        W_['wrist_w'].append(across(mm, E + (Wr - E) * .97, up))
        # the leg that holds this knee
        lm = max(legs, key=lambda m: m[row(K[1]), max(0, colx(K[0]) - 20):colx(K[0]) + 20].sum()) if not G['side'] else legs[1]
        dt, ds = B.unit(K - Hp), B.unit(An - K)
        W_['thigh_w'].append(max([across(lm, Hp + (K - Hp) * q, dt) or 0 for q in (.2, .25, .3)]))
        W_['knee_w'].append(across(lm, K, dt))
        W_['calf_w'].append(max([across(lm, K + (An - K) * q, ds) or 0 for q in (.2, .28, .36)]))
        W_['ankle_w'].append(across(lm, K + (An - K) * .92, ds))
    M.update({n: [q for q in v if q] for n, v in W_.items()})
    # the trunk
    cx = lambda y: float(FL._on(G, y)[0][0])
    ty = lambda y: float(FL._on(G, y)[0][1])
    M['chest_w'] = wid(run(torso, ty(.33), cx(.33)))
    wst = [(wid(run(torso, ty(y), cx(y))), ty(y)) for y in np.linspace(.08, .24, 17)]
    M['waist_w'], M['waist_y'] = min(wst)
    M['belly_w'] = max(wst)[0]
    body = torso | both
    hp = [(wid(run(body, y, G['J']['P'][0])) or 0, y) for y in np.linspace(G['hipL'][1] - .07 * k, G['hipL'][1] + .05 * k, 13)]
    M['hips_w'], M['hips_y'] = max(hp)
    M['shoulders_w'] = max(wid(run(torso | np.logical_or.reduce(arms), y)) for y in np.linspace(M['shoulder'] - .16, M['shoulder'] - .02, 15))
    M['joint_w'] = abs(G['shL'][0] - G['shR'][0])
    M['hipjoint_w'] = abs(G['hipL'][0] - G['hipR'][0])
    # where shirt and trousers meet: how far the shirt stands out beyond the legs, each side (+ out)
    a, b = run(torso, hem + .008, cx(0)), run(both, hem - .012)
    if a and b:
        M['hem_step'] = [b[0] - a[0], a[1] - b[1]]                  # left, right in the picture; side on: back, front
    # crotch: where daylight, or the line between the legs, starts
    if not G['side']:
        c = None
        for y in np.arange(M['hip_y0'] + .03, M['kn_y'][0], -.002):
            q = both[row(y)]
            e = np.nonzero(q)[0]
            if len(e) and (~q[e[0]:e[-1]]).any():
                c = y
                break
        M['daylight'] = c                                            # the top of the gap between the legs (the shirt may hide it)
        q = legs[0] & legs[1]
        M['thighs_overlap'] = float(np.nonzero(q.any(1))[0][-1] - np.nonzero(q.any(1))[0][0]) / px if q.any() else 0.
    # neck
    r_ = [run(whole & ~torso, y, A[0]) for y in np.linspace(M['collar'] + .012 * k, M['chin'] - .004, 6)] if M['chin'] - M['collar'] > .02 else []
    M['neck_gap'] = M['chin'] - M['collar']
    M['neck_w0'] = 2 * FL._neck_w(G) * k
    if G.get('throat') is not None and G['side']:
        fr, bk = (np.asarray(q) for q in G['throat'][:2])
        y0, y1 = max(fr[:, 1].min(), bk[:, 1].min()), min(fr[:, 1].max(), bk[:, 1].max())
        at = lambda q, y: float(np.interp(y, q[np.argsort(q[:, 1]), 1], q[np.argsort(q[:, 1]), 0]))
        yy = np.linspace(y0, y1, 9)
        f_, b_ = np.array([at(fr, y) for y in yy]), np.array([at(bk, y) for y in yy])
        M['neck_side'] = dict(y=yy.tolist(), front=f_.tolist(), back=b_.tolist())
        M['neck_d'] = float(np.min(abs(f_ - b_)))
        mid = (f_ + b_) / 2
        M['neck_lean'] = float(np.degrees(np.arctan2((mid[-1] - mid[0]) * G['face'], yy[-1] - yy[0])))
    if G['side']:
        g = G['face']
        M['chest_d'], M['waist_d'] = wid(run(torso, ty(.30), cx(.30))), min(wid(run(torso, ty(y), cx(y))) for y in np.linspace(.08, .22, 15))
        M['seat_d'] = max(wid(run(body, y, G['J']['P'][0])) for y in np.linspace(G['hipR'][1] - .06 * k, G['hipR'][1] + .06 * k, 9))
        M['legseat_d'] = max(wid(run(both, y)) for y in np.linspace(G['hipR'][1] - .10 * k, G['hipR'][1] - .02 * k, 9))
        prof = {}
        for n, y in dict(chest=ty(.33), waist=M['waist_y'], seat=G['hipR'][1], under=hem - .012, thigh=G['hipR'][1] - .15 * k, knee=G['knR'][1], calf=G['knR'][1] - .11 * k, ankle=G['anR'][1] + .02 * k).items():
            r = run(body, y, G['J']['P'][0])
            prof[n] = [y, r[0], r[1]] if r else None
        M['profile'] = prof
        e = F.P.get('ear', dict(y=30, z=-118))
        import blocks_side as SD
        hr = head[row(A[1] + (130 - 20) * u)]
        q = np.nonzero(hr)[0]
        M['head_back'], M['head_front'] = xof(q[0]), xof(q[-1] + 1)
        M['A'] = [float(A[0]), float(A[1])]
        if 'neck_side' in M and 'shape' in e:                        # the neck's angle as doctors take it: from the bone at the back of the collar up to the ear, against the level (real adults 49 degrees, give or take 7)
            yc, n = ty(.514), M['neck_side']
            c7 = [float(np.interp(yc, n['y'], n['back'])), yc]
            ey = [q[1] for q in e['shape']]
            ear = [float(A[0] + (e.get('z', -118) + 90) * u * g), float(A[1] + (130 - (min(ey) + max(ey)) / 2) * u)]
            M['c7'], M['ear'], M['neck_angle'] = c7, ear, float(np.degrees(np.arctan2(ear[1] - c7[1], (ear[0] - c7[0]) * g)))
        M['u'] = u
        fr_ = [G['heelR'], G['ballR']]
        M['foot'] = [float(fr_[0][0]), float(fr_[1][0])]
    sh = kept('_shoe')
    if sh:
        q = np.nonzero(sh[0].any(0))[0]
        M['shoe'] = [xof(q[0]), xof(q[-1] + 1)]
    # daylight shut in where none should be: scraps of background walled in by the person
    n, l_, st, ce = cv2.connectedComponentsWithStats((~whole).astype(np.uint8), connectivity=4)
    M['holes'] = [[float(st[i, 4]) / px ** 2 * 1e4, xof(ce[i][0]), yof(ce[i][1]), int(st[i, 2]), int(st[i, 3])] for i in range(1, n) if st[i, 0] > 0 and st[i, 1] > 0 and st[i, 0] + st[i, 2] < W and st[i, 1] + st[i, 3] < HT and st[i, 4] > 3]
    n, _, st, _ = cv2.connectedComponentsWithStats(whole.astype(np.uint8), connectivity=8)
    M['pieces'] = int((st[1:, 4] > 20).sum())
    return M


avg = lambda v: float(np.mean(v)) if v is not None and np.size(v) else float('nan')
# name in people.json, view, ours, what clothes may add (cm, least and most)
SIZES = [('collar', 'front', lambda q: q['collar'], 0, 0), ('elbow', 'front', lambda q: avg(q['el_y']), 0, 0), ('wrist', 'front', lambda q: avg(q['wr_y']), 0, 0), ('fingertip', 'front', lambda q: avg(q['fingertip']), 0, 0),
         ('hip', 'front', lambda q: avg(q['hip_y']), 0, 0), ('knee', 'front', lambda q: avg(q['kn_y']), 0, 0), ('upperarm', 'front', lambda q: avg(q['uarm']), 0, 0), ('forearm', 'front', lambda q: avg(q['farm']), 0, 0),
         ('shoulders', 'front', lambda q: q['shoulders_w'], 1, 3), ('chest', 'front', lambda q: q['chest_w'], 1, 4), ('waist', 'front', lambda q: q['waist_w'], 1, 5), ('hips', 'front', lambda q: q['hips_w'], 1, 4),
         ('chest_d', 'side', lambda q: q['chest_d'], 1, 3), ('waist_d', 'side', lambda q: q['waist_d'], 1, 5), ('seat_d', 'side', lambda q: q['seat_d'], 1, 4), ('neck', 'front', lambda q: q['neck_w0'], -1, 1), ('neck', 'side', lambda q: q.get('neck_d'), -1, 1),
         ('arm', 'front', lambda q: avg(q['uarm_w']), 0, 3), ('forearm_w', 'front', lambda q: avg(q['farm_w']), -.5, 0), ('wrist_w', 'front', lambda q: avg(q['wrist_w']), -1, .5), ('thigh', 'front', lambda q: avg(q['thigh_w']), 0, 2.5),
         ('thigh', 'side', lambda q: avg(q['thigh_w']), 0, 3), ('knee_w', 'front', lambda q: avg(q['knee_w']), 0, 3), ('calf', 'front', lambda q: avg(q['calf_w']), 0, 4), ('foot', 'side', lambda q: q['shoe'][1] - q['shoe'][0], 1.5, 4),
         ('hand_w', 'front', lambda q: q['hand_d'], 0, 0), ('head_w', 'front', lambda q: q['head_w'], 0, 0), ('stature', 'front', lambda q: q['crown'], 0, 0)]


def real():
    return json.load(open(R + '/references/anatomy/people.json'))


def table(rows):
    D, P = {(q['who'], q['view']): q for q in rows}, real()
    who = [w for w in P if (w, 'front') in D]
    print('%-18s' % '% off, *: outside', *['%7s' % w[2 if w[1] == '_' else 0:][:7] for w in who])
    for n, v, f, a, b in SIZES:
        c = []
        for w in who:
            r = P[w].get(n)
            if not r:
                c.append('      .')
                continue
            x, cm = f(D[w, v]) / D[w, 'front']['shoulder'], .01 * P[w]['stature'][1] / P[w]['height']       # a centimetre on a real one, as a share of the shoulder height
            c.append('%6.0f%s' % (100 * (x / (r[1] + (a + b) / 2 * cm) - 1), '*' if x < r[0] + a * cm or x > r[2] + b * cm else ' '))
        print('%-18s' % f'{n} ({v})', *c)


def joins(rows):
    D = {(q['who'], q['view']): q for q in rows}
    print('who          | throat cm | neck to ear, degrees from level (real 49) | shirt beyond the legs, cm: front L R, side back front | three-quarter beside front: shoulders chest hips | loose pieces')
    for w in dict.fromkeys(q['who'] for q in rows):
        f, t, s = (D[w, v] for v in ('front', 'turn', 'side'))
        st = lambda q: ' '.join('%4.1f' % (100 * x) for x in q.get('hem_step', []))
        print('%-12s | %4.1f | %5.1f | %s, %s | %.2f %.2f %.2f | %d' % (w, 100 * f['neck_gap'], s.get('neck_angle', float('nan')), st(f), st(s), *[t[k] / f[k] for k in ('shoulders_w', 'chest_w', 'hips_w')], max(D[w, v]['pieces'] for v in VIEWS) - 1))


def torn(a):
    """The far arm of someone turned in is painted over the body only inside a circle round the shoulder (blocks_flat._person): where the circle cuts the arm there is an edge with no pen line. Its length, cm."""
    who, t = a
    VIEWS['turn'] = ('front', t)
    G, S, L, im = draw(who, 'turn')
    far = FL.arms_behind(G)
    if not len(far):
        return who, t, 0.
    px, sd, ink = S.px / S.ss, list(far)[0], im.astype(int).sum(2) < 150
    c, r, arm, body = G['sh' + sd] + [0, -.004 * G['k']], .24 * G['k'], L['arm' + sd], L['body']
    at = lambda th, q: (int(round(HT / 2 - (c[1] + np.sin(th) * q - S.at[1]) * px)), int(round(W / 2 + (c[0] + np.cos(th) * q - S.at[0]) * px)))
    n = sum(1 for th in np.linspace(0, 2 * np.pi, 2400) if arm[at(th, r - .006)] and body[at(th, r + .006)] and not any(ink[at(th, r + e)] for e in np.linspace(-.006, .006, 9)))
    return who, t, round(n * 2 * np.pi / 2400 * r * 100, 1)


def job(a):
    try:
        return measure(*a)
    except Exception as e:
        import traceback
        return dict(who=a[0], view=a[1], error=traceback.format_exc()[-400:])


if __name__ == '__main__':
    from concurrent.futures import ProcessPoolExecutor
    if sys.argv[1] == 'measure':
        who = sys.argv[3].split(',') if len(sys.argv) > 3 else list(SH.STAND_INS)
        with ProcessPoolExecutor(4) as ex:
            r = list(ex.map(job, [(w, v) for w in who for v in VIEWS]))
        json.dump(r, open(sys.argv[2], 'w'))
        print(len(r), 'drawings measured;', [(q['who'], q['view'], q['error']) for q in r if 'error' in q][:3])
    elif sys.argv[1] in ('table', 'joins'):
        dict(table=table, joins=joins)[sys.argv[1]](json.load(open(sys.argv[2])))
    elif sys.argv[1] == 'torn':
        who = sys.argv[2].split(',') if len(sys.argv) > 2 else list(SH.STAND_INS)
        with ProcessPoolExecutor(4) as ex:
            print(*ex.map(torn, [(w, t) for w in who for t in (1, -1)]))
