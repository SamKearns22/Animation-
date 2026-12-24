"""False alarms of the own-arm check (flatsolid.sunk, switch) on moves Sam has passed: every act, dance, walk, fight and named gesture, front, side and back, on several builds. No drawing."""
import os, sys, collections
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'source'))
from multiprocessing import Pool
import numpy as np


def job(a):
    import blocks_flat as FL, blocks_acts as AC, blocks_dance as DA, blocks_bouts as BO, blocks_poses as PO, blocks_moves as M, flatsolid as FS
    kind, name, who, view = a
    try:
        if kind == 'act':
            d = AC.act(name, who, view); G = AC.drawn(who, d['F'], view)
        elif kind == 'dance':
            G = DA.track(name, who, view)
            G = G[1] if isinstance(G, tuple) else G
        elif kind == 'bout':
            d = BO.bout(name, *who); G = d['G'][0] + d['G'][1]
        elif kind == 'move':
            yaw = {'front': 0, 'right': 90, 'back': 180}[view]; F = [M.turned(q, yaw) for q in M.fit(who, M.move(name))]; G = FL.track(who, F, view=view)
        else:
            f = PO.turn(PO.stand(who), view); g = dict(f, arms=name); G = FL.track(who, [g], view=view)
    except Exception as e:
        return a, None, f'{type(e).__name__}: {e}'
    sunk = [(i, s) for i, g in enumerate(G) for s in FS.sunk(g)]
    sw, last = [], None
    if kind != 'bout':
        for i, g in enumerate(G):
            now = FS.switch(g)
            if last:
                sw += [(i, sd, last[sd], now[sd]) for sd in now if sd in last and now[sd] != last[sd]]
            last = now
    return a, len(G), (sunk, sw)


if __name__ == '__main__':
    import blocks_acts as AC, blocks_dance as DA, blocks_bouts as BO, blocks_poses as PO, blocks_moves as M
    J = [('act', n, w, v) for n in AC.ACTS for w in ('burnham', 'w_pear') for v in ('right',)]
    J += [('dance', n, w, v) for n in DA.DANCES for w in ('burnham', 'd_slim') for v in (None,)]
    J += [('bout', n, w, None) for n in BO.BOUTS for w in (('farage', 'burnham'),)]
    J += [('move', n, w, v) for n in M.LEARNED for w in ('burnham', 'badenoch') for v in ('front', 'right', 'back')]
    J += [('pose', n, w, v) for n in list(PO.BOTH) + ['read'] for w in ('burnham', 'badenoch', 'm_heavy') for v in ('front', 'right', 'back')]
    if 'some' in sys.argv:                                              # a quick share of the recorded moves
        J = [j for j in J if j[0] == 'move' and j[2] == 'burnham' and j[3] != 'right']
    elif len(sys.argv) > 1:
        J = [j for j in J if j[0] in sys.argv[1:]]
    n = bad = pics = 0
    with Pool(4) as p:
        for a, k, r in p.imap_unordered(job, J, chunksize=1):
            if k is None:
                print('COULD NOT', a, r[:110]); continue
            n += 1; pics += k
            sunk, sw = r
            if sunk or sw:
                bad += 1
                print(a, f'{k} pictures: sunk in {len({i for i, _ in sunk})}, worst {max([s[1] for _, s in sunk], default=0)}; changes side {sw[:4]}')
    print(f'{n} moves, {pics} pictures; {bad} moves with a line')
