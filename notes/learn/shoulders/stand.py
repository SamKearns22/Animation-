"""Look at shoulders and arms: stand.py OUT.jpg who:view[:arms][:t1|t-1] ...   who: K (Christmas Preach's letters) or any blocks_body.CAST name; view front|right|left|back; arms as in blocks_poses ('hips', 'folded', 'R=pocket+L=hang');
t1/t-1: turned in. Env: CW, CH (cell), CY, TALL (metres shown), N (across), MEAS=1 prints the measures the references were taken by (notes: references/shoulders/README.md)."""
import os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H + '/../../../source', H]
import cv2; cv2.setNumThreads(1)
import numpy as np, blocks_body as B, blocks_flat as FL, blocks_poses as PO, blocks_people as BP
from PIL import Image
from concurrent.futures import ProcessPoolExecutor
E = lambda k, d: type(d)(os.environ.get(k, d))
FILM = E('FILM', 'christmas_preach')
def cell(a):
    q = a.split(':'); C = BP.cast(FILM); who, v = q[0], q[1]
    who = C.get(who, who) if isinstance(C, dict) else who
    f = PO.stand(who); f["root"] = f["root"] + [E("DX", 0.), 0, 0]; f['R'] = np.einsum('ij,njk->nik', B.Ry(FL.VIEWS[v]), f['R'])
    for x in q[2:]:
        if x in ('t1', 't-1'): f['turned'] = int(x[1:])
        elif x[:3] == 'as=': f['accuse_as'] = int(x[3:])
        elif x[:3] == 'at=': f['point'] = {'R': tuple(float(v) for v in x[3:].split(','))}
        elif '=' in x: f['arms'] = dict(p.split('=') for p in x.split('+'))
        elif x: f['arms'] = x
    G = FL.track(who, [f], view=v)[0]
    W, HH, T = E('CW', 420), E('CH', 720), E('TALL', 1.95)
    S = FL.Sheet((W, HH), (G["J"]["P"][0] - E("DX", 0.), E('CY', .93)), HH / T, bg=(222, 214, 200)); FL.shadow(S, G); FL.person(S, G)
    if E('MEAS', 0) and v == 'front':
        k = G['k']; c = G['sp'][:, 0].mean()
        print(a, 'k %.3f' % k, 'half: joint %.3f' % (abs(G['shR'][0] - c) / k), 'elbow %.3f wrist %.3f' % (abs(G['elR'][0] - c) / k, abs(G['wrR'][0] - c) / k), 'torso', [(y, round(FL._w(G, y)[0], 3)) for y in (.42, .36, .3, .2, .13, .05, -.03)], 'y sh %.2f wr %.2f' % (G['shR'][1], G['wrR'][1]), 'arm', round((G['s']['uarm'] + G['s']['farm']), 3), {n: G['s'].get(n) for n in ('shx', 'wide', 'waist', 'hips', 'limb', 'arms', 'build')})
    return np.array(B.paper(Image.fromarray(S.done())))
if __name__ == '__main__':
    with ProcessPoolExecutor(4) as ex: r = list(ex.map(cell, sys.argv[2:]))
    n = min(E('N', 6), len(r)); r += [np.full_like(r[0], 200)] * (-len(r) % n)
    Image.fromarray(np.vstack([np.hstack(r[i:i + n]) for i in range(0, len(r), n)])).save(sys.argv[1], quality=92)
