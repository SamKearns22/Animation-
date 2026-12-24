#!/usr/bin/env python3
"""MAP  falltest: the rough falls of job R24 (research, 24 Dec; nothing here is in the shared tools).

  rec(who, name) ..... a recorded fall (readfbx.py) on one of our flat people: frames, 24 a second, facing +z
  look(OUT, rows) .... rows of a move, flat drawings, side on: [(label, who, F)]
Recordings are looked for in /tmp/ref (readfbx.py says where they come from)."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, '../../../source'), HERE]
import numpy as np
from PIL import Image, ImageDraw

import blocks_acts as AC
import blocks_body as B
import blocks_flat as FL
import blocks_mocap as MC
import blocks_moves as M
import readfbx as RF

FPS = 24
TAKES = {'banana': ('90_17', 1.75, 5.0), 'rug': ('90_18', .10, 2.2), 'face': ('90_16', 2.2, 4.9), 'flip': ('90_12', 2.5, 5.6)}


def recording(path, fps=48.):
    n, par, P, G, fps = RF.load(path, fps)
    ix = {a: i for i, a in enumerate(n)}
    leg = sum(np.linalg.norm(P[0, ix[a]] - P[0, ix[b]]) for a, b in (('rThigh', 'rShin'), ('rShin', 'rFoot')))
    P = P * .86 / leg
    recording.bind = {a: P[0, i] for a, i in ix.items()}
    return {a: P[1:, i] for a, i in ix.items()}, {a: np.einsum('tij,kj->tik', G[1:, i], G[0, i]) for a, i in ix.items()}, {a: n[par[i]] for a, i in ix.items() if par[i] >= 0}, fps


MC.recording = recording


def rec(who, name, raw=False):
    f, a, b = TAKES[name]
    d = M.learn(name, f'/tmp/ref/{f}.fbx', a, b)
    q = d[name + '.q'].astype(float)
    m = M.Move(d[name + '.root'], M.q2R(q / np.linalg.norm(q, axis=-1, keepdims=True)), src=f)
    if name in ('banana', 'face'):
        m = m.turn(-M.math.degrees(M.math.atan2(*(m.root[-1] - m.root[0])[[0, 2]]))) if name == 'banana' else m.turn(-m.yaw(0))
    else:
        m = m.turn(-m.yaw(0))
    m = m.place(0, 0)
    return m if raw else M.fit(who, m)


def off_mat(who, m, t0, t1, fit=True):
    """The stuntman landed on a mat: from leaving the ground (t0) to landing (t1) he falls on to the real floor, and the drop takes the longer it needs."""
    F = M.fit(who, m, plant=False)
    low = np.array([min(j[p][1] - r for p, r in PARTS) for j in (B.joints(who, f) for f in F)])
    h = float(np.median(low[int(t1 * FPS) + 6:]))
    v = max(2.5, (m.root[int(t0 * FPS) + 4, 1] - m.root[int(t1 * FPS), 1]) / max(.05, t1 - t0 - 4 / FPS))
    more = h / v
    n = (len(m) - 1) / FPS
    a, b = int(t0 * FPS), int((t1 + more) * FPS)
    m = m.retime([(0, 0), (t0, t0), (t1 + more, t1), (n + more, n)])
    x = np.clip((np.arange(len(m)) - a) / (b - a), 0, 1)
    m.root[:, 1] -= h * x ** 1.6
    print('mat', round(h, 3), 'm, the drop', round(more, 3), 's longer')
    return m


PARTS = [('P', .12), ('shL', .10), ('shR', .10), ('elL', .04), ('elR', .04), ('anL', .05), ('anR', .05)]


def look(out, rows, n=14, tall=2.1, H=300, t=None, cols=7, wide=2.0, things=()):
    k = H / tall
    pics = []
    for label, who, F in rows:
        G = AC.drawn(who, AC.face(F, 'right'), 'right')
        I = [min(int(round(x * FPS)), len(F) - 1) for x in t] if t is not None else np.linspace(0, len(F) - 1, n).round().astype(int)
        for i in I:
            c = G[i]['J']['P'][0] * .5 + G[i]['J']['at'](.4)[0] * .5
            s = FL.Sheet((int(wide * k), H), (c, tall / 2 - .10), k, bg=(222, 214, 200))
            fl = s.poly([(c - 5, 0), (c + 5, 0), (c + 5, -1), (c - 5, -1)])
            s.shape(fl, (188, 178, 162))
            for x0, x1, y in things:
                s.shape(s.poly([(x0, -.02), (x1, -.02), (x1, y), (x0, y)]), (188, 178, 162))
            FL.shadow(s, G[i])
            FL.person(s, G[i])
            im = Image.fromarray(np.asarray(s.done()))
            ImageDraw.Draw(im).text((4, 2), f'{label} {i / FPS:.2f}', fill='black')
            pics.append(im)
    w, h = pics[0].size
    W = Image.new('RGB', (w * cols, h * -(-len(pics) // cols)))
    for j, p in enumerate(pics):
        W.paste(p, (j % cols * w, j // cols * h))
    W.save(out, quality=88)


if __name__ == '__main__':
    F = rec('burnham' if len(sys.argv) < 4 else sys.argv[3], sys.argv[2])
    look(sys.argv[1], [(sys.argv[2], 'burnham' if len(sys.argv) < 4 else sys.argv[3], F)])
