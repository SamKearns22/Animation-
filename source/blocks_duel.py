#!/usr/bin/env python3
"""MAP  blocks_duel: two people together (building-blocks trial, job C, part 5, Dec 2026). A trial: no film uses it.

  jolt ............ a blow's shock running through a body: the struck part first, the rest after, then it dies away
  land ............ a fist, palm or foot made to arrive exactly on the other person, for as long as they touch
  freeze .......... the drawing held a beat on the blow (both people), so the eye reads it
  SCENES .......... fight (six exchanges), shove, carry: name -> (who, frames) for each, the camera, the length

    python3 source/blocks_duel.py strip OUT.jpg NAME T0 T1 [n] [stretch]
    python3 source/blocks_duel.py clip OUTDIR NAME ...           NAME+1: with stretched drawings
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
from blocks_moves import FPS, fit, join, key, move, pose, posed   # noqa: E402

LOOSE = 'loose'


def jolt(m, at, parts, down=.30):
    """parts: {bone: (x, y, z, delay)} degrees at the worst, delay (s) after the blow."""
    for b, (x, y, z, late) in parts.items():
        def k(t, late=late):
            u = t - at - late
            return 0.0 if u <= 0 else (1 - math.exp(-u / .035)) * math.exp(-u / down) * (1 + .25 * math.cos(u * 16) * math.exp(-u / .2))
        m = m.add(b, lambda t, k=k, x=x, y=y, z=z: (x * k(t), y * k(t), z * k(t)))
    return m


def sway(m, keys, axis=0):
    """Push the whole person along by keys [(seconds, metres)] (0: across, 1: up, 2: towards us)."""
    from scipy.interpolate import PchipInterpolator
    m = m.copy()
    a, b = np.array(keys, float).T
    T = np.clip(np.arange(len(m)) / FPS, a[0], a[-1])
    m.root[:, axis] += PchipInterpolator(a, b)(T)
    return m


def land(F, who, limb, i, target, before=5, after=3, hold=0):
    """The limb ('armR', 'legL') arrives at target (wrist or ankle, or a function of the picture) at picture i."""
    for j in range(max(0, i - before), min(len(F), i + hold + after + 1)):
        u = (j - (i - before)) / before if j < i else 1.0 if j <= i + hold else 1 - (j - i - hold) / (after + 1)
        w = M.smooth(u)
        BB.reach(F[j], who, limb, target(j) if callable(target) else target, w)


def face_of(who, f):
    J = BB.joints(who, f)
    return J['H'] + J['R'][BB.B['head']] @ np.array([0, -.03, .125 * J['s']['head']]) * J['k']


def chest_of(who, f, y=.30):
    J = BB.joints(who, f)
    return BB.on_body(J, 0, y, .02)


def knuckle(who, f, sd):
    """From the wrist to the front of the fist."""
    J = BB.joints(who, f)
    return J['R'][BB.B['farm' + sd]] @ np.array([BB.SG[sd] * .10 * J['k'], 0, 0])


def freeze(casts, times, n=2):
    """Everyone holds picture t (seconds) for n more pictures, at each of times. Returns new casts and the time map."""
    idx = []
    hit = {int(round(t * FPS)) for t in times}
    for i in range(len(casts[0][1])):
        idx += [i] * (1 + (n if i in hit else 0))
    return [(w, [F[i] for i in idx]) for w, F in casts], idx


def bob(m, amount=.018, rate=2.2, until=99):
    m = m.copy()
    T = np.arange(len(m)) / FPS
    m.root[:, 1] += np.where(T < until, amount * np.sin(T * rate * 2 * np.pi), 0)
    return m


# ------------------------------------------------------------------------------------------------ the fight
def fight(a='tom', b='grey'):
    """Jab to the face. Swing: ducked. Up from the duck into the belly. Hook to the jaw: he reels back. He comes on again
    with a kick to the chest: down flat."""
    P, Q = move('punches'), move('punches2')
    P = P.turn(90 - P.yaw(58)).place(0, 0, i=58)
    Q = Q.turn(-90 - Q.yaw(56)).place(0, 0, i=56)
    t = dict(jab=1.10, swing=1.72, belly=2.12, hook=2.85, kick=5.25)
    # A: guard, jab, swing, folded over a fist, then his jaw is hit and he reels away
    A = P.retime([(2.38, 0), (2.46, .82), (2.71, t['jab']), (2.95, 1.42), (3.21, t['swing']), (3.42, 2.02), (3.47, t['hook'] - .02)])
    A = jolt(A, t['belly'], {'pelvis': (16, 0, 0, .02), 'abdomen': (30, 0, 0, 0), 'chest': (20, 8, 0, .02), 'neck': (-6, 0, 0, .06), 'head': (-10, 6, 0, .08), 'uarmR': (0, 0, 30, .04), 'uarmL': (0, 0, -26, .04)}, .55)
    A = sway(A, [(0, 0), (t['belly'], 0), (t['belly'] + .16, -.13), (t['hook'], -.15)])
    H = RR.hit_back(power=1.05, travel=.72)
    H = H.turn(90 - H.yaw(0)).cut(.42, 1.75)
    A = join(A, H, .22, turn=False)
    # and he comes back: two running steps into a kick
    K = move('kick')
    jk = [BB.joints('_rec', f) for f in fit('_rec', K)]
    k0 = int(np.argmax([max(np.linalg.norm((j['ball' + s] - j['P'])[[0, 2]]) + .6 * (j['ball' + s][1] > .7) for s in 'LR') for j in jk])) / FPS   # the leg is right out here
    kd = jk[int(k0 * FPS)]
    kf = kd['ballL'] if kd['ballL'][1] > kd['ballR'][1] else kd['ballR']
    K = K.turn(90 - math.degrees(math.atan2(*(kf - kd['P'])[[0, 2]])))
    r = RR.ahead(move('run')).turn(90).cut(.10, .52)
    A = join(A, r, .30, turn=False)
    te = len(A) / FPS
    A = join(A, K.cut(k0 - .42, 2.2).retime([(0, 0), (.42, t['kick'] - te), (.48, t['kick'] - te + .12), (2.2 - k0 + .42, t['kick'] - te + 1.5)]), .22, turn=False)
    A = A.hold(.8, 1.0).hands('fist', 'fist')
    # B: guard, head knocked back, down under the swing, belly blow, hook, follows with his eyes, then goes over
    B = Q.retime([(2.26, 0), (2.33, 1.12), (2.36, 1.36)])
    D = Q.cut(8.45, 9.70)
    B = join(B, D.retime([(0, 0), (.42, .24), (.62, .50), (.88, t['belly'] - 1.36), (1.2, t['belly'] - 1.36 + .28)]), .20, turn=False)
    U = Q.cut(10.95, 13.0)
    tb = len(B) / FPS
    B = join(B, U.retime([(0, 0), (.47, t['hook'] - tb), (.75, t['hook'] - tb + .28), (1.02, t['hook'] - tb + .8), (1.10, t['kick'] - tb + .02)]), .22, turn=False)
    B = jolt(B, t['jab'], {'neck': (-20, 10, 0, 0), 'head': (-24, 16, 6, 0), 'chest': (-12, 6, 0, .03), 'abdomen': (-8, 0, 0, .05)}, .20)
    B = bob(B, .014, 1.9, 1.0)
    A = bob(A, .014, 2.1, .8)
    B = RR.back_down(B)
    B = B.hold(max(.1, (len(A) - len(B)) / FPS + .1), 1.2).hands('fist', 'fist')
    n = min(len(A), len(B))
    A, B = A.cut(0, (n - 1) / FPS), B.cut(0, (n - 1) / FPS)
    i = {k: int(round(v * FPS)) for k, v in t.items()}
    # where they must stand for each blow to arrive: B is set by the jab, then A gives ground or closes to fit
    B = B.place(0, 0).shift([1.2, 0, .02])
    for _ in range(2):
        FA, FB = fit(a, A), fit(b, B)
        d = FA[i['jab']]
        gap = face_of(b, FB[i['jab'] - 1])[0] - (BB.joints(a, d)['wrR'] + knuckle(a, d, 'R'))[0]
        B = B.shift([-gap + .085, 0, 0])                    # far enough that the arm is nearly straight when it lands
    FB = fit(b, B)
    def off(which, who_hits, F1, F2, sd, tgt):
        w = BB.joints(who_hits, F1)['wr' + sd] + knuckle(who_hits, F1, sd)
        return tgt[0] - w[0]
    g2 = off('belly', b, FB[i['belly']], None, 'L', chest_of(a, fit(a, A)[i['belly'] - 1], .16))
    g3 = off('hook', b, FB[i['hook']], None, 'L', face_of(a, fit(a, A)[i['hook'] - 1]))
    A = sway(A, [(0, 0), (t['swing'] - .1, 0), (t['belly'], -g2 - .13), (t['hook'], -g3 - .15), (t['hook'] + .6, -g3 - .15), (4.0, -g3 - .15)])
    FA = fit(a, A)
    f = BB.joints(a, FA[i['kick']])
    g4 = chest_of(b, FB[i['kick'] - 1], .30)[0] - (f['ballL'] if f['ballL'][1] > f['ballR'][1] else f['ballR'])[0]
    A = sway(A, [(0, 0), (4.05, 0), (t['kick'] - .1, g4 + .02), (9, g4 + .02)])
    FA = fit(a, A)
    leg = 'L' if f['ballL'][1] > f['ballR'][1] else 'R'
    # the blows land
    land(FA, a, 'armR', i['jab'], face_of(b, FB[i['jab'] - 1]) - knuckle(a, FA[i['jab']], 'R'), 4, 3, 1)
    land(FB, b, 'armL', i['belly'], lambda j: chest_of(a, FA[j], .15) - knuckle(b, FB[i['belly']], 'L'), 4, 3, 2)
    land(FB, b, 'armL', i['hook'], face_of(a, FA[i['hook'] - 1]) - [0, .03, 0] - knuckle(b, FB[i['hook']], 'L'), 4, 3, 1)
    j = BB.joints(a, FA[i['kick']])
    land(FA, a, 'leg' + leg, i['kick'], chest_of(b, FB[i['kick'] - 1], .30) + (j['an' + leg] - j['ball' + leg]) - [.02, 0, 0], 4, 3, 2)
    for F, keys in ((FA, [(0, RR.CROSS), (.95, RR.EFFORT), (1.6, RR.EFFORT), (t['belly'], RR.EFFORT), (t['belly'] + .06, dict(open=1.4, brow=1, mo=.7, mw=.13)), (t['hook'] - .04, RR.PAIN), (3.4, RR.PAIN), (3.9, RR.DAZED), (4.3, RR.CROSS), (4.9, RR.EFFORT), (5.6, RR.CROSS), (6.6, dict(mc=.12, skew=.8, brow=-.3))]),
                    (FB, [(0, RR.CROSS), (1.06, RR.CROSS), (t['jab'] + .04, RR.PAIN), (1.4, RR.FRIGHT), (1.8, RR.CROSS), (2.0, RR.EFFORT), (2.9, RR.EFFORT), (3.5, dict(mc=.14, skew=1, brow=.3)), (4.6, dict(mc=.14, skew=1)), (4.9, RR.FRIGHT), (t['kick'], RR.FRIGHT), (t['kick'] + .1, RR.PAIN), (6.2, RR.PAIN), (6.8, dict(open=.04, mo=.12))])):
        Z = M.Move(np.zeros((len(F), 3)), np.repeat(np.eye(3)[None, None], M.NB, 1).repeat(len(F), 0)).mood(keys)
        for q, z in zip(F, Z.face):
            q['face'] = dict(BB.FACE, **z)
    # the winner looks down at the man on the floor, and stays looking
    X.look_at(FA, a, lambda j: BB.joints(b, FB[j])['H'], lambda j: M.smooth((j / FPS - t['kick'] - .35) / .4), 48)
    X.look_at(FB, b, lambda j: BB.joints(a, FA[j])['H'], lambda j: M.smooth((j / FPS - 3.2) / .3) * M.smooth((t['kick'] + .02 - j / FPS) / .1), 40)
    blows = [t['jab'], t['belly'], t['hook'], t['kick']]
    down = next(j for j in range(i['kick'], n) if FB[j]['root'][1] < .20)
    back = next((j for j in range(down, n) if BB.joints(b, FB[j])['N'][1] < .22), down + 5)
    cast, idx = freeze([(a, FA), (b, FB)], blows, 2)
    fight.blows = [idx.index(i[k]) for k in ('jab', 'belly', 'hook', 'kick')]
    at = lambda j: idx.index(j)
    seat = BB.joints(b, FB[down])['P'] * [1, 0, 1]
    neck = BB.joints(b, FB[back])['N'] * [1, 0, 1]

    def sound(S):
        S.feet(A.contacts, idx).feet(B.contacts, idx, .8)
        for k, q, g in zip(('jab', 'belly', 'hook', 'kick'), fight.blows, (.8, .9, 1.1, 1.2)):
            S.whoosh(q / FPS - .17, .2, g).slap(q / FPS, g if k != 'belly' else .4).thud(q / FPS, g, 95 if k != 'belly' else 70, .22)
        S.whoosh(at(i['swing']) / FPS - .14, .30, 1.3).thud(at(down) / FPS, 1.3, 60).thud(at(back) / FPS, .9, 75).scuff(at(back) / FPS + .05, .3)
    return dict(cast=cast, tall=2.75, wide=True, blows=fight.blows, up=.07, props=X.both(X.dust(seat, at(down), 8, .10), X.dust(neck, at(back), 6, .08, seed=3)), sound=sound, falls={1: [at(down)]})


# ------------------------------------------------------------------------------------------------ a shove
def shove(a='big', b='slim'):
    """Both palms to the chest: he leans his weight in, she goes back in quick steps and only just stays up."""
    top = 1.30
    ks = [(0, pose(root=(0, .94, 0), legL=(4, -2), legR=(-2, -8), armL=(4, 18), armR=(3, 16))),
          (.50, pose(root=(0, .94, 0), legL=(4, -2), legR=(-2, -8), armL=(4, 18), armR=(3, 16))),
          (.78, pose(root=(0, .88, -.10), spine=(4, -4, -8), head=(6,), legL=(24, -6), legR=(4, -30), armL=(-18, 112), armR=(-18, 112), out=(16, 16), g='flat', footR=14)),
          (.98, pose(root=(0, .86, .30), spine=(20, 24, 26), head=(4,), legL=(40, 4), legR=(-26, -38), armL=(70, 88), armR=(70, 88), out=(6, 6), g='flat', footR=36), 'in'),
          (1.12, pose(root=(0, .82, .44), spine=(28, 32, 32), head=(2,), legL=(46, -2), legR=(-34, -44), armL=(84, 88), armR=(84, 88), out=(6, 6), g='flat', footR=46), 'out'),
          (1.45, pose(root=(0, .84, .42), spine=(22, 24, 24), head=(2,), legL=(42, 0), legR=(-30, -40), armL=(66, 82), armR=(66, 82), out=(12, 12), g='soft', footR=38)),
          (2.1, pose(root=(0, .92, .34), spine=(4, 4, 4), head=(0,), legL=(20, -2), legR=(-14, -20), armL=(8, 30), armR=(6, 28), footR=16)),
          (3.2, pose(root=(0, .92, .34), spine=(3, 2, 2), head=(0,), legL=(20, -2), legR=(-14, -20), armL=(7, 28), armR=(5, 26), footR=16))]
    A = posed(ks).turn(90)
    hit = 1.00
    q = RR.hit_back(power=.62, travel=.50)
    q = q.turn(-90 - q.yaw(0))
    B = join(q.cut(0, .05).hold(hit - .10), q.cut(.40, 1.55), .15, turn=False)
    st = lambda y, sp, **k: pose(root=(0, y, 0), spine=(sp, sp + 2, sp + 4), legL=(20, -8), legR=(-18, -30), splay=(7, 7), footR=12, **k)
    own = posed([(0, st(.86, 12, head=(4,), armL=(30, 60), armR=(26, 58), out=(42, 42), g='spread')), (.30, st(.84, 16, head=(0,), armL=(36, 66), armR=(32, 62), out=(38, 38), g='spread')),
                 (.70, st(.90, 4, head=(0,), armL=(10, 50), armR=(8, 46), out=(26, 26), g='soft')), (1.05, st(.90, 5, head=(4,), armL=(-6, 34), armR=(-8, 32), out=(24, 24), g='fist')), (1.7, st(.90, 5, head=(4,), armL=(-6, 34), armR=(-8, 32), out=(24, 24), g='fist'))])
    B = join(B, own, .32)
    A = A.hold(max(0, (len(B) - len(A)) / FPS), .8)
    B = B.hold(max(0, (len(A) - len(B)) / FPS), .8)
    n = min(len(A), len(B))
    A, B = A.cut(0, (n - 1) / FPS), B.cut(0, (n - 1) / FPS)
    i = int(hit * FPS)
    FA, FB = fit(a, A), fit(b, B.place(1.2, 0))
    ja = BB.joints(a, FA[i])
    gap = chest_of(b, FB[i - 1], .33)[0] - (ja['palmL'][0] + ja['palmR'][0]) / 2
    B = B.place(1.2 - gap + .01, 0)
    FB = fit(b, B)
    for sd, z in (('L', -.075), ('R', .075)):
        def tgt(j, z=z, sd=sd):
            jb, jj = BB.joints(b, FB[j]), BB.joints(a, FA[j])
            return BB.on_body(jb, z if sd == 'L' else z, .33, .03) - np.array([.075, .02, 0]) * jj['k']
        land(FA, a, 'arm' + sd, i, tgt, 4, 4, 4)
        for j in range(i - 7, i + 14):                     # the palms come up flat before they land, and drop after
            x, y, z_ = M._limb((.25, .95, 0), (0, .2, -1.0 if sd == 'L' else 1.0))
            sg = BB.SG[sd]
            h = FA[j]['R'][BB.B['hand' + sd]]
            w = M.smooth((j - i + 8) / 6) * M.smooth((i + 14 - j) / 9)
            FA[j]['R'][BB.B['hand' + sd]] = M.expR(M.logR(np.stack([x * sg, -np.cross(x * sg, z_), z_], 1) @ h.T) * w) @ h
    for F, keys in ((FA, [(0, RR.CROSS), (.7, RR.CROSS), (1.0, RR.EFFORT), (1.4, RR.CROSS)]), (FB, [(0, RR.CALM), (.9, RR.CALM), (1.02, RR.FRIGHT), (2.0, RR.FRIGHT), (2.7, dict(RR.CROSS, brow_in=-1.2, mo=.2, teeth=1.2)), (4, dict(RR.CROSS, brow_in=-1.2))])):
        Z = M.Move(np.zeros((len(F), 3)), np.repeat(np.eye(3)[None, None], M.NB, 1).repeat(len(F), 0)).mood(keys)
        for q, z in zip(F, Z.face):
            q['face'] = dict(BB.FACE, **z)
    X.look_at(FB, b, lambda j: BB.joints(a, FA[j])['H'], lambda j: M.smooth((j / FPS - 1.9) / .4), 40)
    X.look_at(FA, a, lambda j: BB.joints(b, FB[j])['H'], lambda j: M.smooth((j / FPS - 1.2) / .4), 40)

    def sound(S):
        S.feet(A.contacts, g=1.1).feet(B.contacts, g=1.2).whoosh(i / FPS - .16, .2, .8).slap(i / FPS, .7).thud(i / FPS, .9, 85, .2)
    return dict(cast=[(a, FA), (b, FB)], tall=2.5, wide=True, blows=[i], up=.07, sound=sound)


# ------------------------------------------------------------------------------------------------ a carry
def carry(a='tall', b='nell'):
    """Carried in both arms: he leans back and walks shorter and lower under the weight; she hangs from his forearms, an arm
    round his neck, her legs swinging a beat late."""
    w = RR.ahead(move('walk')).cut(.3, 2.5)
    A = join(w, w, .3).turn(42).place(0, 0)
    A = A.retime([(0, 0), ((len(A) - 1) / FPS, (len(A) - 1) / FPS * 1.18)])
    A = A.add('pelvis', lambda t: (-5, 0, 0)).add('abdomen', lambda t: (-7, 0, 0)).add('chest', lambda t: (-4, 0, 0)).add('head', lambda t: (8, 0, 0))
    A.root[:, 1] -= .035
    FA = fit(a, A)
    n = len(FA)
    from scipy.ndimage import gaussian_filter1d
    Js = [BB.joints(a, f) for f in FA]
    yaw = np.array([math.degrees(math.atan2(*j['R'][BB.B['chest']][[0, 2], 2])) for j in Js])
    yaw = gaussian_filter1d(yaw, 5, mode='nearest')
    mid = np.array([j['at'](.22) for j in Js])
    mid[:, 1] = np.roll(mid[:, 1], 1)                      # her weight arrives a touch after his step
    mid[0] = mid[1]
    FB = []
    kb = BB.CAST[b]['size']
    late = gaussian_filter1d(np.gradient(mid[:, 1]) * FPS, 1.5)
    for i in range(n):
        Y = BB.Ry(yaw[i])
        # she lies across: her head to his left, knees over his right arm. her own front (+z) looks up and a little to him
        f = pose(root=(0, 0, 0), spine=(-84, -70, -52), head=(-26, 0, -12), legL=(108, 14 + 60 * late[i]), legR=(102, 6 + 70 * late[i]), splay=(3, 3), armL=(30, 40), armR=(40, 60), out=(16, 20), footL=34, footR=40)
        T = Y @ BB.Ry(-90)
        f['R'] = T @ f['R']
        f['root'] = mid[i] + Y @ np.array([-.14, -.02 + .012 * late[i], .32])
        FB.append(f)
    for i in range(n):
        Y = BB.Ry(yaw[i])
        jb = BB.joints(b, FB[i])
        back = jb['at'](.30) - Y @ np.array([0, .115 * kb, 0])
        kn = (jb['knL'] + jb['knR']) / 2 * .8 + jb['P'] * .2 - Y @ np.array([0, .095 * kb, 0])
        BB.reach(FA[i], a, 'armL', back + Y @ np.array([.02, -.02, .10]), pole=Y @ np.array([.5, -1, -.2]))
        BB.reach(FA[i], a, 'armR', kn + Y @ np.array([-.02, -.02, .10]), pole=Y @ np.array([-.5, -1, -.2]))
        for sd in 'LR':
            x, y, z = M._limb(Y @ np.array([BB.SG[sd] * -.1, .35, 1.0]), Y @ np.array([-BB.SG[sd], 0, 0.1]))
            FA[i]['R'][BB.B['hand' + sd]] = np.stack([x * BB.SG[sd], -np.cross(x * BB.SG[sd], z), z], 1)
            FA[i]['grip'][sd] = BB.GRIP['hold']
        ja = BB.joints(a, FA[i])
        nk = ja['N'] + Y @ np.array([-.03, .02, -.09]) * ja['k']
        near = 'L' if np.linalg.norm(jb['shL'] - nk) < np.linalg.norm(jb['shR'] - nk) else 'R'
        BB.reach(FB[i], b, 'arm' + near, nk, pole=Y @ np.array([.3, .6, .4]))
        other = 'R' if near == 'L' else 'L'
        BB.reach(FB[i], b, 'arm' + other, BB.on_body(jb, 0, .12, .05), pole=Y @ np.array([0, .3, 1]))
        FA[i]['face'].update(RR.STRAIN if (i // 30) % 3 == 1 else RR.EFFORT)
        FB[i]['face'].update(dict(mc=.1, brow=.3))
    return dict(cast=[(a, FA), (b, FB)], tall=2.4, wide=False, blows=[], up=.07, follow=True)


SCENES = dict(fight=fight, shove=shove, carry=carry)


def dressed(d, stretched=0.0):
    """The scene's joints, with stretched drawings when asked, and its sound written out: (Js, WAV or None)."""
    Js = [M.loosen(w, F) for w, F in d['cast']]
    if stretched:
        Js = [X.stretch(j, 2, stretched, d.get('falls', {}).get(n, ()), clean=[b + b % 2 for b in d['blows']]) for n, j in enumerate(Js)]
    wav = None
    if d.get('sound'):
        S = X.Sounds(len(Js[0]) / FPS)
        d['sound'](S)
        wav = S.write(f'/tmp/blocks_sound_{os.getpid()}.wav')
    return Js, wav


def cam_of(d, size, ss=2, shake=True):
    from scipy.ndimage import gaussian_filter1d
    X = np.array([[f['root'] for f in F] for _, F in d['cast']])
    c = X.mean(0)
    n = len(c)
    if d.get('follow'):
        x, z = gaussian_filter1d(c[:, 0], 12, mode='nearest'), gaussian_filter1d(c[:, 2], 12, mode='nearest')
    else:
        # everyone from heads to feet stays in the picture, also when one is lying down
        E = np.array([[p[0] for w, F in d['cast'] for j in (BB.joints(w, F[i]),) for p in (j['H'], j['ballL'], j['ballR'])] for i in range(n)])
        x, z = gaussian_filter1d((E.min(1) + E.max(1)) / 2, 16, mode='nearest'), np.full(n, 0.)
    y = np.full(n, d['tall'] * (.36 if d.get('falls') else .40))
    if shake:
        for b in d['blows']:
            for q in range(6):
                if b + q < n:
                    x[b + q] += .035 * (-1) ** (q // 2) * (1 - q / 6)
                    y[b + q] += .02 * (-1) ** ((q + 2) // 2) * (1 - q / 6)
    return lambda i: BB.Cam.round((x[i], y[i], z[i]), d.get('yaw', 4), d['tall'], size, away=8, up=d['up'], ss=ss)


if __name__ == '__main__':
    a = sys.argv[1:]
    from PIL import Image
    if a[:1] == ['strip']:
        d = SCENES[a[2]]()
        n = int(a[5]) if len(a) > 5 else 16
        L = len(d['cast'][0][1])
        for w, F in d['cast']:
            print(w, round(L / FPS, 1), M.check(w, F))
        Js, _ = dressed(d, float(a[6]) if len(a) > 6 else 0)
        sz = (330, 300)
        C = cam_of(d, sz)
        im = Image.new('RGB', (sz[0] * 6, sz[1] * -(-n // 6)))
        for c, t in enumerate(np.linspace(float(a[3]), min(float(a[4]), (L - 1) / FPS), n)):
            i = int(t * FPS)
            im.paste(BB.small(M._pic(C(i), [j[i] for j in Js], d['props'](i) if d.get('props') else [], None)), (c % 6 * sz[0], c // 6 * sz[1]))
        im.save(a[1], quality=88)
    elif a[:1] == ['clip']:
        for nm in a[2:]:
            nm, _, k = nm.partition('+')                       # 'fight+1': with stretched drawings
            d = SCENES[nm]()
            Js, wav = dressed(d, float(k or 0))
            M.play(os.path.join(a[1], f'{nm}{"-stretched" if k else ""}.mp4'), d['cast'], cam_of(d, (960, 720)), props=d.get('props'), Js=Js, sound=wav)
            print(nm, 'done')
    else:
        print(__doc__)
