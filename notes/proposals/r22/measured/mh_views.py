"""R22 learning step: the measured 3D body (MakeHuman, CC0) standing with arms hanging, drawn flat from every side,
the arms in their own colour, so the arm's real proportions can be measured per view. No film code changed.
python3 notes/proposals/r22/measured/mh_views.py OUTDIR"""
import json
import os
import sys
sys.path.insert(0, 'source')
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection
import mhuman as H

BODIES = {'man': dict(gender=1.0), 'woman': dict(gender=0.0),
          'heavy man': dict(gender=1.0, weight=1.0), 'heavy woman': dict(gender=0.0, weight=1.0)}
YAWS = [0, 45, 90, 135, 180]
ARM = ('upperarm', 'lowerarm', 'wrist', 'metacarpal', 'finger')


def u(a):
    a = np.asarray(a, float)
    return a / np.linalg.norm(a)


def rot_to(a, b):
    a, b = u(a), u(b)
    c = np.cross(a, b); s = np.linalg.norm(c); d = a @ b
    if s < 1e-9:
        return np.eye(3)
    k = c / s
    K = np.array([[0, -k[2], k[1]], [k[2], 0, -k[0]], [-k[1], k[0], 0]])
    return np.eye(3) + K * s + K @ K * (1 - d)


def body(shape):
    v, g = H.load_base()
    H.apply_macros(v, H.macro_values(**shape))
    sk = H.Skeleton(v)
    pose = {}
    J = {}
    for s, sg in (('L', 1), ('R', -1)):
        sh = sk.rest['upperarm01.' + s][:3, 3]; el = sk.rest['lowerarm01.' + s][:3, 3]
        wr = sk.rest['wrist.' + s][:3, 3]
        R1 = rot_to(el - sh, [sg * 0.10, -1, -0.06])          # upper arm hangs, a little out and back
        R2 = rot_to(wr - el, R1.T @ u([sg * 0.06, -1, 0.22]))  # forearm a little forward (soft elbow)
        pose['upperarm01.' + s] = R1
        pose['lowerarm01.' + s] = R2
    loc = sk.localize(pose)
    pv = sk.skin(v, loc)
    M = sk.pose_matrices(loc)
    for s in 'LR':
        for b, k in (('upperarm01', 'sh'), ('lowerarm01', 'el'), ('wrist', 'wr')):
            J[k + s] = H.bone_ends(sk, M, b + '.' + s)[0]
    J['neck'] = H.bone_ends(sk, M, 'neck01')[0]
    J['head'] = H.bone_ends(sk, M, 'head')[0]
    arm = np.zeros(len(v)); tot = np.zeros(len(v))
    for b, (idx, w) in sk.weights.items():
        tot[idx] += w
        if b.startswith(ARM):
            arm[idx] += w
    arm = arm / np.maximum(tot, 1e-9)
    faces = np.array([f for f in g['body']])
    return pv, faces, arm, J


def draw(pv, faces, arm, yaw, out, J=None):
    a = np.radians(yaw)
    R = np.array([[np.cos(a), 0, np.sin(a)], [0, 1, 0], [-np.sin(a), 0, np.cos(a)]])
    P = pv @ R.T
    tri = P[faces]
    depth = tri[:, :, 2].mean(1)
    order = np.argsort(depth)          # far first (+z toward camera)
    fa = arm[faces].mean(1)
    col = np.where(fa[:, None] > 0.5, np.array([0.80, 0.33, 0.25]), np.array([0.62, 0.70, 0.80]))
    fig = plt.figure(figsize=(4, 9), dpi=150)
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_aspect('equal'); ax.axis('off')
    ax.add_collection(PolyCollection(tri[order][:, :, :2], facecolors=col[order], edgecolors=col[order],
                                     linewidths=0.3))
    ax.set_xlim(-4.0, 4.0); ax.set_ylim(-9.0, 9.0)
    fig.savefig(out); plt.close(fig)


if __name__ == '__main__':
    od = sys.argv[1]
    joints = {}
    for name, shape in BODIES.items():
        pv, faces, arm, J = body(shape)
        joints[name] = {k: [round(float(x), 3) for x in p] for k, p in J.items()}
        joints[name]['top'] = float(pv[:, 1].max()); joints[name]['floor'] = float(pv[:, 1].min())
        for yaw in YAWS:
            draw(pv, faces, arm, yaw, os.path.join(od, f"{name.replace(' ', '_')}_{yaw}.png"))
        print(name, 'done')
    json.dump(joints, open(os.path.join(od, 'joints.json'), 'w'), indent=1)
