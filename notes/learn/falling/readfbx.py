#!/usr/bin/env python3
"""MAP  readfbx: reads the falls in Carnegie Mellon's recordings (research for job R24, falling, 24 Dec).

The copy on archive.org that source/blocks_mocap.py reads leaves out person 90, who does the falls. This copy has them, in another file format:
  https://huggingface.co/datasets/gbionics/cmu-fbx/resolve/main/animations/90_16.fbx   (16 on the face, 17 banana skin, 18 rug pulled, 12 and 13 a flip that ends in a fall; 85_07, 85_15 a kick that ends in one)
Terms (mocap.cs.cmu.edu): may be copied, changed and used in things that are sold; the recordings themselves may not be sold.

  load(path) ........ names, parent, P (T, joints, 3) metres y up, G (T, joints, 3, 3), pictures a second
    python3 readfbx.py info FILE.fbx
    python3 readfbx.py strip OUT.jpg FILE.fbx[:from:to] ...
"""
import struct
import sys
import zlib

import numpy as np

KT = 46186158000.0


def _parse(b):
    ver = struct.unpack('<I', b[23:27])[0]
    big = ver >= 7500
    hs, fm = (25, '<QQQB') if big else (13, '<IIIB')

    def prop(o):
        t = chr(b[o])
        o += 1
        if t in 'YCIFDL':
            f = {'Y': '<h', 'C': '<?', 'I': '<i', 'F': '<f', 'D': '<d', 'L': '<q'}[t]
            n = struct.calcsize(f)
            return struct.unpack(f, b[o:o + n])[0], o + n
        if t in 'SR':
            n = struct.unpack('<I', b[o:o + 4])[0]
            v = b[o + 4:o + 4 + n]
            return (v.decode('latin1') if t == 'S' else v), o + 4 + n
        n, enc, cl = struct.unpack('<III', b[o:o + 12])
        raw = b[o + 12:o + 12 + cl]
        if enc:
            raw = zlib.decompress(raw)
        return np.frombuffer(raw, {'f': '<f4', 'd': '<f8', 'l': '<i8', 'i': '<i4', 'b': 'u1'}[t], n), o + 12 + cl

    def node(o):
        end, np_, pl, nl = struct.unpack(fm, b[o:o + hs])
        if end == 0:
            return None, o + hs
        name = b[o + hs:o + hs + nl].decode('latin1')
        o += hs + nl
        P = []
        for _ in range(np_):
            v, o = prop(o)
            P.append(v)
        C = []
        while o < end:
            c, o = node(o)
            if c is None:
                break
            C.append(c)
        return (name, P, C), end
    out, o = [], 27
    while o < len(b) - 200:
        n, o = node(o)
        if n is None:
            break
        out.append(n)
    return out


def _rot(a):
    """x first, then y, then z, degrees (..., 3)."""
    x, y, z = np.moveaxis(np.radians(a), -1, 0)
    o, i = np.zeros_like(x), np.ones_like(x)
    m = lambda *r: np.stack(r, -1).reshape(x.shape + (3, 3))
    c, s = np.cos, np.sin
    return m(c(z), -s(z), o, s(z), c(z), o, o, o, i) @ m(c(y), o, s(y), o, i, o, -s(y), o, c(y)) @ m(i, o, o, o, c(x), -s(x), o, s(x), c(x))


def load(path, fps=48.):
    top = {n[0]: n for n in _parse(open(path, 'rb').read())}
    get = lambda n, k: [c for c in n[2] if c[0] == k]
    objs, cons = top['Objects'][2], top['Connections'][2]
    models, order = {}, []
    for n in objs:
        if n[0] == 'Model':
            p = {q[1][0]: q[1][4:] for q in get(n, 'Properties70')[0][2]}
            models[n[1][0]] = dict(name=n[1][1].split('\0')[0].split('::')[-1], T=np.array(p.get('Lcl Translation', (0, 0, 0)), float), R=np.array(p.get('Lcl Rotation', (0, 0, 0)), float),
                                   S=np.array(p.get('Lcl Scaling', (1, 1, 1)), float), pre=np.array(p.get('PreRotation', (0, 0, 0)), float))
            order.append(n[1][0])
    curves = {n[1][0]: (np.asarray(get(n, 'KeyTime')[0][1][0]) / KT, np.asarray(get(n, 'KeyValueFloat')[0][1][0], float)) for n in objs if n[0] == 'AnimationCurve'}
    par, cn, cv = {}, {}, {}
    for c in cons:
        p = c[1]
        if p[0] == 'OO' and p[1] in models and p[2] in models:
            par[p[1]] = p[2]
        elif p[0] == 'OP' and p[1] in curves:
            cv.setdefault(p[2], {})[p[3]] = curves[p[1]]
        elif p[0] == 'OP' and p[2] in models:
            cn[p[1]] = (p[2], p[3])
    t1 = max(c[0][-1] for c in curves.values())
    t = np.arange(0, t1, 1 / fps)
    for i, (m, what) in cn.items():
        k = {'Lcl Translation': 'T', 'Lcl Rotation': 'R', 'Lcl Scaling': 'S'}.get(what)
        if k and i in cv:
            a = np.repeat(models[m][k][None], len(t), 0) if models[m][k].ndim == 1 else models[m][k].copy()
            for ax, (kt, kv) in cv[i].items():
                kv = np.degrees(np.unwrap(np.radians(kv))) if k == 'R' else kv
                a[:, 'XYZ'.index(ax[-1])] = np.interp(t, kt, kv)
            models[m][k] = a
    G, X, Sc = {}, {}, {}

    def world(m):
        if m in G:
            return
        q = models[m]
        ex = lambda a: np.broadcast_to(a, (len(t), 3))
        R = _rot(ex(q['pre'])) @ _rot(ex(q['R']))
        if m in par:
            world(par[m])
            p = par[m]
            X[m] = X[p] + np.einsum('tij,tj->ti', G[p], ex(q['T']) * Sc[p])
            G[m], Sc[m] = G[p] @ R, Sc[p] * ex(q['S'])
        else:
            X[m], G[m], Sc[m] = ex(q['T']).copy(), R, ex(q['S']).copy()
    for m in order:
        world(m)
    names = [models[m]['name'] for m in order]
    P = np.stack([X[m] for m in order], 1)
    return names, [order.index(par[m]) if m in par else -1 for m in order], P, np.stack([G[m] for m in order], 1), fps


if __name__ == '__main__':
    if sys.argv[1] == 'info':
        n, par, P, G, fps = load(sys.argv[2])
        print(len(P) / fps, 's')
        for i, a in enumerate(n):
            if not any(w in a for w in ('Thumb', 'Index', 'Finger')):
                print(i, a, '<-', n[par[i]] if par[i] >= 0 else None, np.round(P[0, i], 2), np.round(P[len(P) // 2, i], 2))
    if sys.argv[1] == 'strip':
        from PIL import Image, ImageDraw
        rows = []
        for a in sys.argv[3:]:
            f, *w = a.split(':')
            n, par, P, G, fps = load(f)
            ix = {x: i for i, x in enumerate(n)}
            leg = sum(np.linalg.norm(P[0, ix[a]] - P[0, ix[b]]) for a, b in (('rThigh', 'rShin'), ('rShin', 'rFoot')))
            P = P / leg * .86
            P[..., 1] -= np.percentile(P[2:, [ix['lFoot'], ix['rFoot']], 1], 5) - .07
            t0, t1 = (float(w[0]), float(w[1])) if w else (.1, len(P) / fps)
            I = np.arange(int(t0 * fps), min(int(t1 * fps), len(P)), max(1, int((t1 - t0) * fps / 24)))
            d = P[I[-1], ix['hip']] - P[I[0], ix['hip']]
            fc = np.cross(P[I[0], ix['lShldr']] - P[I[0], ix['rShldr']], [0, 1, 0])
            v = np.array([fc[0], 0, fc[2]]) if np.hypot(d[0], d[2]) < .5 else np.array([d[0], 0, d[2]])
            v /= np.linalg.norm(v)
            C, H = 130, 150
            for r in range(0, len(I), 12):
                im = Image.new('RGB', (12 * C, H + 14), 'white')
                q = ImageDraw.Draw(im)
                for j, i in enumerate(I[r:r + 12]):
                    c = P[i, ix['hip']]
                    at = lambda p: (j * C + C / 2 + (p - c) @ v * 72, H - 8 - p[1] * 72)
                    q.line([(j * C, H - 8), (j * C + C, H - 8)], fill=(190, 190, 190))
                    for ch, col in (('lThigh lShin lFoot', (230, 90, 60)), ('lShldr lForeArm lHand', (230, 90, 60)), ('hip abdomen chest neck head', (0, 0, 0)), ('rThigh rShin rFoot', (30, 60, 160)), ('rShldr rForeArm rHand', (30, 60, 160))):
                        q.line([at(P[i, ix[a]]) for a in ch.split()], fill=col, width=4)
                    for sd in 'lr':
                        a = P[i, ix[sd + 'Foot']]
                        q.line([at(a), at(a + G[i, ix[sd + 'Foot']] @ G[0, ix[sd + 'Foot']].T @ np.array([0, -.05, .15]))], fill=(120, 120, 120), width=3)
                    x, y = at(P[i, ix['head']] + G[i, ix['head']] @ G[0, ix['head']].T @ np.array([0, .1, .02]))
                    q.ellipse([x - 9, y - 9, x + 9, y + 9], outline='black', width=2)
                    q.text((j * C + 4, H), f'{i / fps:.2f}', fill='black')
                q.text((4, 2), f.split('/')[-1], fill='red')
                rows.append(im)
        W = Image.new('RGB', (rows[0].width, sum(r.height for r in rows)), 'white')
        y = 0
        for r in rows:
            W.paste(r, (0, y))
            y += r.height
        W.save(sys.argv[2], quality=85)
