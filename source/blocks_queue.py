#!/usr/bin/env python3
"""MAP  blocks_queue: one person shoving through a line of people (The Patriot Christmas Special, Dec 2026).

  barger .......... walks hard along the line (a recorded walk, hurried, leaning in); each arm lands on the person it moves
  knocked ......... an adult hit by his weight: 'back' (reels away from us, facing him) or 'on' (pitched forward past us), then
                    steadies, turns and stares after him, each with their own size of hit, timing and answer (ANSWERS)
  pulled .......... a child drawn clear by a grown-up before he gets there, and how the child takes it (KIDS)
  barge ........... the whole line: LINE says who stands where and what happens to each
  cam ............. a side-on camera that travels with him, a little ahead

    python3 source/blocks_queue.py strip OUT.jpg [T0 T1 n]
    python3 source/blocks_queue.py clip OUT.mp4
"""
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import blocks_body as BB                          # noqa: E402
import blocks_moves as M                          # noqa: E402
import blocks_reel as RR                          # noqa: E402
import blocks_extras as X                         # noqa: E402
from blocks_duel import land, jolt                # noqa: E402
from blocks_moves import FPS, fit, join, key, move, pose, posed   # noqa: E402

PACE = 1.22                                               # how much faster than the recorded walk he goes
IRKED = dict(open=.7, squint=.3, brow=-.5, brow_in=-.7, brow_out=.5, mc=-.10, mw=.2, skew=.4)
ANGRY = dict(rage=dict(RR.FURY, mo=.55), shout=dict(RR.FURY, mo=.85, mw=.22), cross=dict(RR.CROSS, brow_in=-1.2, mc=-.16), scorn=dict(open=.55, squint=.5, brow=-.4, brow_in=-1.0, brow_out=.9, mc=-.14, mo=.18, mw=.24, teeth=1.3, skew=.8))
CRY = dict(open=.35, brow_in=1.2, brow_out=-.8, mc=-.16, mo=.55, mw=.24, squint=.4)
LOST = dict(open=1.1, brow=.4, brow_in=.7, mc=-.03, mw=.15, skew=.5)

# small stand-ins, for practice only: the real children come from the body kit
_kid = dict(size=.68, head=1.62, limb=.92, thigh=.385, shin=.375, wide=.98, hand=1.1)
BB.CAST['kid1'] = dict(BB.CAST['tom'], **_kid, style='crop', hair=(120, 78, 44), brow=(96, 62, 36), top=(66, 128, 170))
BB.CAST['kid2'] = dict(BB.CAST['nell'], **dict(_kid, size=.60, head=1.74), wear='jumper', skin=(150, 98, 70), hair=(38, 28, 28), brow=(30, 22, 22), top=(214, 120, 60), lips=(140, 60, 60))


def stand(yaw, i=0, **k):
    """Waiting in a line, weight on one leg."""
    s = 1 if i % 2 else -1
    d = dict(root=(0, .935, 0), roll=(3 * s, -2 * s), spine=(1, 2, 2), legL=(5, -3), legR=(-3, -9), armL=(4, 20), armR=(6, 24), out=(9, 10), splay=(4, 5), g='soft')
    d.update(k)
    f = pose(**d)
    Y = BB.Ry(yaw)
    return dict(f, R=Y @ f['R'])


def answer(kind, yaw, i=0):
    """What a knocked grown-up does with the body once steady: [(seconds from steady, pose, ease)]."""
    st = lambda **k: stand(yaw, i, **k)
    if kind == 'arms':                                     # both arms thrown out: "what was that?"
        return [(.38, st(spine=(0, -4, -6), armL=(38, 78), armR=(36, 74), out=(48, 48), g='spread', head=(-6,)), 'out'), (.95, st(spine=(0, -2, -4), armL=(32, 66), armR=(30, 62), out=(42, 42), g='spread', head=(-4,))), (2.4, st(armL=(8, 30), armR=(8, 32), out=(16, 16)))]
    if kind == 'fist':                                     # a shaken fist
        k = [(.34, st(spine=(4, 6, 8), armR=(70, 142), armL=(-4, 26), out=(16, 22), gL='fist', gR='fist'), 'out')]
        for j in range(3):
            k += [(.52 + j * .32, st(spine=(6, 9, 12), armR=(80, 118), armL=(-4, 26), out=(16, 20), gL='fist', gR='fist')), (.68 + j * .32, st(spine=(4, 6, 8), armR=(72, 142), armL=(-4, 26), out=(16, 22), gL='fist', gR='fist'))]
        return k + [(2.4, st(armR=(20, 60), gR='fist', out=(12, 12)))]
    if kind == 'hips':                                     # hands on hips, chin out
        h = dict(armL=(-26, 34, -40), armR=(-26, 34, -40), out=(58, 58), g='fist')
        return [(.45, st(spine=(0, -3, -4), head=(-3, 0, 4), **h), 'out'), (1.1, st(spine=(2, 2, 4), head=(5, 0, -4), **h)), (2.4, st(spine=(0, 0, 0), **h))]
    return [(.4, st(spine=(6, 8, 10), armR=(66, 82), armL=(4, 26), out=(12, 10), gR='point'), 'out'), (1.3, st(spine=(6, 8, 10), armR=(60, 76), armL=(4, 26), out=(12, 10), gR='point')), (2.4, st(armR=(10, 34)))]   # pointing after him


def knocked(who, x, hit, total, how, n, power=.5, react='arms', face='rage', wait=62, z=0.0):
    """An adult in the line at x, struck at `hit` seconds."""
    idle = posed([(0, stand(wait, n)), (max(.1, hit), stand(wait, n, spine=(2, 3, 3)))])
    if how == 'back':
        yaw = -32 + 9 * (n % 3)
        q = RR.hit_back(power=power, travel=.42)
        q = q.turn(yaw - q.yaw(0)).cut(.42, 1.75)
        end = yaw + 74
    else:
        yaw = 20
        q = RR.ahead(move('stumble').cut(.42, 2.2)).turn(yaw)
        q.root[:, [0, 2]] *= .62
        end = 80
    m = join(idle, q, .16, turn=False)
    t1 = len(m) / FPS
    m = join(m, posed([(0, stand(end, n))] + answer(react, end, n)), .34, turn=False)
    m = m.hold(max(0, total - len(m) / FPS), .8).cut(0, total)
    m = m.place(x, z)
    T = np.arange(len(m)) / FPS                           # clear of his body before he is level with them
    m.root[:, 2] += (-.24 if how == 'back' else .16) * np.array([M.smooth((t - hit) / .24) for t in T])
    f = ANGRY[face]
    was = [(0, RR.CALM), (max(.02, hit - .95), RR.CALM), (max(.04, hit - .70), IRKED), (max(.06, hit - .04), IRKED)]
    m = m.mood(was + [(hit + .08, RR.FRIGHT), (hit + .28, RR.FRIGHT), (hit + .50, f), (total + 1, f)])
    F = fit(who, m)
    return F, t1


def pulled(who, x, z, at, total, n, take='shock'):
    """A child drawn back out of the way at `at` seconds, then how they take it."""
    st = lambda yaw, **k: stand(yaw, n, **k)
    e = {'shock': dict(armL=(20, 120), armR=(18, 116), out=(26, 26), g='spread', head=(-10, 0, 0)), 'cry': dict(armL=(40, 150), armR=(38, 148), out=(10, 10), g='fist', head=(14, 0, 0), spine=(4, 8, 10)),
         'lost': dict(armL=(6, 40), armR=(4, 22), out=(14, 10), head=(-8, 0, 16))}[take]
    m = posed([(0, st(58)), (at, st(58)), (at + .16, st(40, spine=(-6, -10, -10), armL=(40, 60), armR=(40, 60), out=(34, 34), g='spread')), (at + .42, st(48, spine=(-2, -4, -4), armL=(20, 50), armR=(18, 46), out=(26, 26))),
               (at + .85, st(74, **e)), (max(at + 1.0, total), st(82, **e))])
    m = m.place(x, z)
    T = np.arange(len(m)) / FPS
    u = np.array([M.smooth((t - at) / .36) for t in T])
    m.root[:, 2] -= .34 * u
    m.root[:, 0] += .10 * u
    m.root[:, 1] += .05 * np.sin(np.pi * np.clip((T - at) / .36, 0, 1))
    f = dict(shock=RR.FRIGHT, cry=CRY, lost=LOST)[take]
    return fit(who, m.mood([(0, RR.SMILE), (at - .1, RR.SMILE), (at + .1, RR.FRIGHT), (at + .8, RR.FRIGHT), (at + 1.2, f), (total + 1, f)]), plant=False)[:int(total * FPS)]


# who stands where (x along the line), which side they go ('back' from us, 'on' past us) or a child pulled clear, and how they take it
LINE = [dict(who='grey', face='shout', x=0.0, how='back', power=.55, react='arms'), dict(who='kid1', x=.62, z=-.12, take='shock'), dict(who='rose', face='cross', x=1.15, how='back', power=.42, react='point'),
        dict(who='tall', face='rage', x=2.05, z=.50, how='on', react='fist'), dict(who='kid2', x=2.75, z=-.16, take='cry'), dict(who='slim', face='scorn', x=3.25, how='back', power=.62, react='hips'), dict(who='elder', face='shout', x=4.15, how='back', power=.4, react='fist')]


def barge(a='patriot', line=LINE, start=-1.9, total=4.6):
    """Returns the cast's frames, and when each person is met."""
    w = RR.ahead(move('walk'))
    c = w.cut(.3, 2.5)
    m = join(join(join(c, c, .3), c, .3), c, .3).turn(90)
    m = m.retime([(0, 0), (len(m) / FPS, len(m) / FPS / PACE)]).push(1.28, win=1.4)
    beat = lambda t: math.sin(t * 2 * math.pi * .93 * PACE)
    m = m.add('pelvis', lambda t: (3, 0, 0)).add('abdomen', lambda t: (6, 0, 0)).add('chest', lambda t: (6, 0, 0)).add('head', lambda t: (-9, 0, 0))
    m = m.cut(0, total).place(start, .20)
    FA = fit(a, m)
    n = len(FA)
    X0 = np.array([f['root'][0] for f in FA])
    met = {}
    cast = []
    for j, p in enumerate(line):
        i = int(np.argmax(X0 > p['x'] - .50))
        t = i / FPS
        met[j] = i
        if 'take' in p:
            F = pulled(p['who'], p['x'], p['z'], max(.2, t - .42), total + .1, j, p['take'])
        else:
            F, _ = knocked(p['who'], p['x'], t, total + .1, p['how'], j, p.get('power', .5), p['react'], p['face'], z=p.get('z', 0.0))
        X.look_at(F, p['who'], lambda q: BB.joints(a, FA[min(q, n - 1)])['H'], (lambda q, t=t: M.smooth((q / FPS - t - .05) / .35)) if 'take' in p else (lambda q, t=t: max(M.smooth((q / FPS - t + .95) / .3) * M.smooth((t + .02 - q / FPS) / .12), M.smooth((q / FPS - t - .28) / .3))), 74)
        cast.append((p['who'], F[:n]))
    for j, p in enumerate(line):                          # his hands on them
        if 'take' in p:
            continue
        F, i = cast[j][1], met[j]
        sd = 'L' if p['how'] == 'back' else 'R'
        near = p['how'] == 'on'

        def tgt(q, F=F, w=p['who'], near=near):
            jb = BB.joints(w, F[min(q, n - 1)])
            jj = BB.joints(a, FA[min(q, n - 1)])
            p_ = (jb['shL'] + jb['shR']) / 2 * .5 + min((jb['shL'], jb['shR'], jb['elL'], jb['elR']), key=lambda v: np.linalg.norm(v - jj['P'])) * .5
            p_[1] = min(p_[1], jj['shL'][1] - .10)
            d = p_ - jj['sh' + ('R' if near else 'L')]
            return p_ - d / (np.linalg.norm(d) + 1e-9) * .10
        land(FA, a, 'arm' + sd, i, tgt, 7, 8, 5)
        for q in range(max(0, i - 6), min(n, i + 14)):     # the shoulder goes in behind the hand
            u = M.smooth((q - i + 6) / 6) * M.smooth((i + 14 - q) / 9)
            R = BB.Ry((14 if sd == 'L' else -14) * -u)
            for b in ('abdomen', 'chest', 'clavL', 'clavR'):
                FA[q]['R'][BB.B[b]] = R @ FA[q]['R'][BB.B[b]]
    # a grown-up's hand on the child beside them, drawing them back
    for j, p in enumerate(line):
        if 'take' not in p:
            continue
        g = next((v for v in (j + 1, j - 1) if v < len(line) and 'take' not in line[v]), None)
        if g is None:
            continue
        i = met[j]
        who, F = cast[g]
        lo, hi = max(0, i - 14), min(n, (met[g] if g > j else i + 10))
        for q in range(lo, hi):
            jk, jp = BB.joints(p['who'], cast[j][1][q]), BB.joints(who, F[q])
            s = 'R' if np.linalg.norm(jp['shR'] - jk['N']) < np.linalg.norm(jp['shL'] - jk['N']) else 'L'
            u = M.smooth((q - lo) / 5) * M.smooth((hi - q) / 4)
            BB.reach(F[q], who, 'arm' + s, (jk['shL'] + jk['shR']) / 2 + [0, .05, .06], u)
    fa = M.Move(np.zeros((n, 3)), np.repeat(np.eye(3)[None, None], M.NB, 1).repeat(n, 0)).mood([(0, RR.CROSS), (total, RR.CROSS)]).face
    for f, z in zip(FA, fa):
        f['face'] = dict(BB.FACE, **z)
    return dict(cast=[(a, FA)] + cast, met=met, x=X0)


def cam(d, i, size=(540, 960), tall=3.0, ss=2, ahead=.02):
    from scipy.ndimage import gaussian_filter1d
    x = gaussian_filter1d(d['x'], 8, mode='nearest')[i] + ahead
    return BB.Cam((x, 1.28, 7.5), (x, 1.0, 0), tall, size, ss)


def main(a):
    d = barge()
    n = len(d['cast'][0][1])
    if a[0] == 'strip':
        from PIL import Image
        t0, t1, k = (float(v) for v in a[2:5]) if len(a) > 4 else (.3, n / FPS - .1, 12)
        idx = [min(n - 1, int(round(t * FPS))) for t in np.linspace(t0, t1, int(k))]
        Js = [M.loosen(w, F) for w, F in d['cast']]
        ims = []
        for i in idx:
            C = cam(d, i, (420, 560), 2.75)
            ims.append(BB.small(M._pic(C, [j[i] for j in Js], [], None), C.ss))
        im = Image.new('RGB', (1680, 560 * -(-len(ims) // 4)))
        for q, v in enumerate(ims):
            im.paste(v, (q % 4 * 420, q // 4 * 560))
        im.save(a[1], quality=88)
        print('met at', {LINE[k]['who']: round(v / FPS, 2) for k, v in d['met'].items()}, 'pictures', idx)
    else:
        print(M.play(a[1], d['cast'], lambda i: cam(d, i)), 'seconds')


if __name__ == '__main__':
    main(sys.argv[1:]) if len(sys.argv) > 2 else print(__doc__)
