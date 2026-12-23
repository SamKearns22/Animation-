#!/usr/bin/env python3
"""MAP  blocks_mocap: reads one recorded human movement and turns it into plain bones (building-blocks trial, job C).

The recordings are Carnegie Mellon's motion capture library ("free for all uses"), taken from the "Huge FBX Mocap
Library" on archive.org: real people with markers on. Nothing of its look is used: only how each bone turned, and when.
The files themselves stay out of the project; blocks_moves keeps only the bones of the few moments used.

  recording ....... {joint: (T,3) metres, y up}, {joint: (T,3,3) how it is turned}, {joint: its parent}, pictures a second
                    Everyone at rest stands with arms straight out, facing +z, their own left hand at +x.

    python3 source/blocks_mocap.py info FILE.fbx
    python3 source/blocks_mocap.py strip OUT.jpg FILE.fbx ...     a stick-figure strip of each, side on
"""
import re
import sys

import numpy as np

KT = 46186158000.0


def eul(x, y, z, order=0):
    """Rotation matrices (T,3,3) for degrees x, y, z; FBX order 0 = x first, then y, then z."""
    x, y, z = (np.radians(np.asarray(v, float)) for v in (x, y, z))
    o, i = np.zeros_like(x), np.ones_like(x)
    cx, sx, cy, sy, cz, sz = np.cos(x), np.sin(x), np.cos(y), np.sin(y), np.cos(z), np.sin(z)
    m = lambda *r: np.stack(r, -1).reshape(x.shape + (3, 3))
    M = {'X': m(i, o, o, o, cx, -sx, o, sx, cx), 'Y': m(cy, o, sy, o, i, o, -sy, o, cy), 'Z': m(cz, -sz, o, sz, cz, o, o, o, i)}
    a, b, c = ('XYZ', 'XZY', 'YZX', 'YXZ', 'ZXY', 'ZYX')[order]
    return M[c] @ M[b] @ M[a]


def recording(path, fps=48.0):
    s = open(path, encoding='latin1').read()
    head, takes = s.split('\nTakes:', 1)
    base, par = {}, {}
    for m in re.finditer(r'\n\tModel: "Model::([^"]+)", "Limb" \{(.*?)\n\t\}', head, re.S):
        if '"Lcl Rotation"' not in m[2]:
            continue
        g = lambda n: [float(v) for v in re.search(r'"%s", "[^"]*", "[^"]*",([^\n]+)' % n, m[2])[1].split(',')]
        base[m[1]] = dict(T=g('Lcl Translation'), R=g('Lcl Rotation'), S=g('Lcl Scaling'), order=int(g('RotationOrder')[0]), pre=g('PreRotation'))
    for a, b in re.findall(r'Connect: "OO", "Model::([^"]+)", "Model::([^"]+)"', head + takes):
        if a in base:
            par[a] = b
    bind = {}
    for n, v in re.findall(r'Node: "Model::([^"]+)"\s+Matrix: ([^\n]+)', head + takes):
        bind[n] = np.array(v.split(',')[:16], float).reshape(4, 4).T
    keys, end = {}, 0
    for m in re.finditer(r'\n\t\tModel: "Model::([^"]+)" \{(.*?)\n\t\t\}', takes, re.S):
        for ch in 'TR':
            q = re.search(r'Channel: "%s" \{(.*?)\n\t\t\t\t\}' % ch, m[2], re.S)
            for ax in 'XYZ':
                r = q and re.search(r'Channel: "%s" \{(.*?)\n\t\t\t\t\t\}' % ax, q[1], re.S)
                if not r:
                    continue
                d = np.array(re.findall(r'(-?\d+),(-?[\d.e+-]+),[LCU]', r[1]), float)
                if len(d):
                    keys[m[1], ch, ax] = (d[:, 0] / KT, d[:, 1])
                    end = max(end, d[-1, 0] / KT)
                else:
                    v = re.search(r'Default: (-?[\d.e+-]+)', r[1])
                    if v:
                        keys[m[1], ch, ax] = (np.zeros(1), np.array([float(v[1])]))
    T = np.arange(0, end + 1e-6, 1 / fps)

    def val(n, ch):
        out = []
        for k, ax in enumerate('XYZ'):
            kv = keys.get((n, ch, ax))
            if kv is None:
                out.append(np.full(len(T), base[n][ch][k]))
            else:
                v = np.degrees(np.unwrap(np.radians(kv[1]))) if ch == 'R' else kv[1]
                out.append(np.interp(T, kv[0], v))
        return out
    G = {}

    def world(n):
        if n not in G:
            t = np.stack(val(n, 'T'), -1)
            R = eul(*val(n, 'R'), base[n]['order'])
            if par.get(n) in base:
                pR, pt = world(par[n])
                G[n] = pR @ R, pt + np.einsum('tij,tj->ti', pR, t)
            else:
                G[n] = R, t
        return G[n]
    for n in base:
        world(n)
    # its units, from a person's own legs: hip to knee to ankle is 0.86 m
    leg = np.linalg.norm(base['rShin']['T']) + np.linalg.norm(base['rFoot']['T'])
    k = .86 / leg
    inv = {n: np.linalg.inv(bind[n][:3, :3]) if n in bind else np.eye(3) for n in G}
    recording.bind = {n: v[:3, 3] * k for n, v in bind.items()}
    return {n: v[1] * k for n, v in G.items()}, {n: v[0] @ inv[n] for n, v in G.items()}, par, fps


BONES = [('hip', 'abdomen'), ('abdomen', 'chest'), ('chest', 'neck'), ('neck', 'head'), ('chest', 'lCollar'), ('lCollar', 'lShldr'), ('lShldr', 'lForeArm'),
         ('lForeArm', 'lHand'), ('chest', 'rCollar'), ('rCollar', 'rShldr'), ('rShldr', 'rForeArm'), ('rForeArm', 'rHand'), ('hip', 'lThigh'), ('lThigh', 'lShin'),
         ('lShin', 'lFoot'), ('hip', 'rThigh'), ('rThigh', 'rShin'), ('rShin', 'rFoot')]


def strip(out, files, n=14, cell=150):
    from PIL import Image, ImageDraw
    im = Image.new('RGB', (n * cell, len(files) * (cell + 14)), 'white')
    d = ImageDraw.Draw(im)
    for r, f in enumerate(files):
        P, R, par, fps = recording(f)
        T = len(P['hip'])
        # side on: across the way it mostly travels, or across the way the body faces at the start
        v = P['hip'][-1] - P['hip'][0]
        v[1] = 0
        if np.linalg.norm(v) < .8:
            v = R['hip'][T // 2] @ np.array([0, 0, 1.0])
        v[1] = 0
        v /= np.linalg.norm(v)
        d.text((4, r * (cell + 14)), f'{f.split("/")[-1][:-4]}  {T / fps:.1f}s', fill='black')
        for i in range(n):
            t = int(i / (n - 1) * (T - 1))
            c = P['hip'][t]
            q = lambda p: (i * cell + cell / 2 + (p - c) @ v * cell * .5, (r + 1) * (cell + 14) - 6 - p[1] * cell * .5)
            for a, b in BONES:
                far = a.startswith('l') or b.startswith('l')
                d.line([q(P[a][t]), q(P[b][t])], fill=(230, 90, 60) if far else (30, 60, 160), width=3)
            for sd in 'lr':
                a, R0 = P[sd + 'Foot'][t], R[sd + 'Foot'][t]
                d.line([q(a), q(a + R0 @ np.array([0, -.05, .14]))], fill=(0, 0, 0), width=3)
            h = P['head'][t] + R['head'][t] @ np.array([0, .1, 0])
            x, y = q(h)
            rr = .1 * cell * .5
            d.ellipse([x - rr, y - rr, x + rr, y + rr], outline='black', width=2)
            nx = q(h + R['head'][t] @ np.array([0, 0, .16]))
            d.line([(x, y), nx], fill='black', width=2)
    im.save(out, quality=88)


if __name__ == '__main__':
    if sys.argv[1] == 'strip':
        strip(sys.argv[2], sys.argv[3:])
    else:
        P, R, par, fps = recording(sys.argv[2])
        n = len(P['hip'])
        print(n / fps, 's')
        for k in P:
            if not re.search('Thumb|Index|Mid|Ring|Pinky', k):
                print(k, '<-', par.get(k), 'rest', np.round(recording.bind[k] - recording.bind.get(par[k], 0), 3), 'at', np.round(P[k][0], 2), np.round(P[k][n // 2], 2))
