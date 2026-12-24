"""rise.py OUT.jpg WHO:VIEW ... : the move from sat to stood, seven moments a row (blocks_poses.rise)"""
import os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + '/../../../source')
import cv2; cv2.setNumThreads(1)
import numpy as np
def one(a):
    q, u = a; w, v = q.split(':')[:2]
    import commons_flat as C, blocks_flat as FL, blocks_poses as PO
    C.ensure(w); f = PO.rise(w, C.SEAT, u, room=C.ROOM if q.count(':') > 1 else None); S = FL.Sheet((340, 520), (.12 if v == 'right' else 0, .84), 270, bg=(230, 226, 220))
    f['tip'] = .3
    g = FL.track(w, [PO.turn(f, v)], view=v)[0]; FL.shadow(S, g); S.fill(S.poly([(-2, C.SEAT), (2, C.SEAT), (2, C.SEAT - .06), (-2, C.SEAT - .06)]), (64, 128, 88)) if v == 'front' else None; FL.person(S, g); return S.done()
if __name__ == '__main__':
    import multiprocessing as mp
    from concurrent.futures import ProcessPoolExecutor
    U = (0, .15, .3, .45, .6, .8, 1); A = sys.argv[2:]
    with ProcessPoolExecutor(4, mp_context=mp.get_context('forkserver')) as ex: r = list(ex.map(one, [(q, u) for q in A for u in U]))
    cv2.imwrite(sys.argv[1], cv2.cvtColor(np.vstack([np.hstack(r[i * 7:i * 7 + 7]) for i in range(len(A))]), cv2.COLOR_RGB2BGR))
