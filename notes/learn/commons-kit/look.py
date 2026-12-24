"""look.py OUT.jpg WHO:VIEW[:ARMS] ... [--px N] [--mid Y] [--tall M] [--sit] : the Commons people one beside another (four drawn at once). ARMS: a name of blocks_poses.STATES or BOTH."""
import os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + '/../../../source')
import cv2; cv2.setNumThreads(1)
import numpy as np
def one(a):
    q, px, mid, tall, sit = a
    import blocks_people as PE, blocks_flat as FL, blocks_poses as PO, blocks_seats as ST
    PE.cast('commons'); w, v, arms = (q.split(':') + ['', ''])[:3]; v = v or 'front'
    S = FL.Sheet((int(px * .98), int(px * tall)), (0, mid), px, bg=(230, 226, 220))
    if sit:
        sc = ST.at_seat(w, 'bench', v, arms=arms or None); ST.draw(S, sc); return S.done()
    f = PO.stand(w)
    if arms: f['arms'] = arms
    g = FL.track(w, [PO.turn(f, v)], view=v)[0]; FL.shadow(S, g); FL.person(S, g); return S.done()
if __name__ == '__main__':
    import multiprocessing as mp
    from concurrent.futures import ProcessPoolExecutor
    A = sys.argv[1:]; opt = dict(px=420, mid=.95, tall=2.0); sit = '--sit' in A; A = [x for x in A if x != '--sit']
    for k in opt:
        if '--' + k in A:
            i = A.index('--' + k); opt[k] = float(A[i + 1]); del A[i:i + 2]
    with ProcessPoolExecutor(4, mp_context=mp.get_context('forkserver')) as ex:
        r = list(ex.map(one, [(q, opt['px'], opt['mid'], opt['tall'], sit) for q in A[1:]]))
    cv2.imwrite(A[0], cv2.cvtColor(np.hstack(r), cv2.COLOR_RGB2BGR), [1, 93])
