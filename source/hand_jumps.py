"""python3 source/hand_jumps.py [LIMIT] [SHOTS]  (a shot: up to a minute; 9, 10 and 14 each on their own)
The House of Commons scene (commons_flat): every hand and elbow of everybody who acts, picture by picture (12 a second), a helper a shot: a move of more than LIMIT metres (.22) between two pictures is a jump, not a movement (Sam, 24 Dec: the Speaker's arms)"""
import os, sys
from itertools import islice
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
def snapped(f):
    """The fault itself, for the kit test: each hand at whichever place weighs most, no way between."""
    return dict(f, arms={s: max(v, key=lambda q: q[1])[0] if isinstance(v, list) else v for s, v in f['arms'].items()}) if isinstance(f.get('arms'), dict) else f
def scan(a, snap=False):
    """(shot, limit) -> [(second, shot, who, how far)]"""
    i, limit = a
    import commons_flat as C, commons_scene as SC, blocks_flat as FL, blocks_poses as PO
    C.people(); got, bad, was, keys = {}, [], {}, {}
    def hands(who, f, view, *_, **__):
        G = FL.track(who, [PO.turn(snapped(f) if snap else f, view)], view=view)[0]; got[who] = [G[j + s].copy() for j in ('hand', 'el') for s in 'RL']; return None
    card, C.card = C.card, hands; cm = SC.shot_cam(i); crowd = C.seen(i) if i in C.LOUD or i == len(SC.SHOTS) - 1 else ()
    T = [(k + .5) / 12 for k in range(int(round(SC.secs() * 12))) if SC.shot_at((k + .5) / 12) == i]
    if i == len(SC.SHOTS) - 1: crowd = list(islice((p for p in crowd if C.people()[p][0].startswith('mp') and C.moment(cm, i, p, T[-1], True)[2][0] == 'up'), 4))      # the last shot: those who get up
    else: crowd = list(islice((p for p in crowd if len({C.moment(cm, i, p, g, True)[2][2:] for g in (T[0], T[-3], T[-1])}) > 1), 9))      # whose arms ever move; nine of them tell
    for g in T:
        got.clear()
        for kind, w in C.acting(i, cm, g):
            if kind == 'speaker': C.speaker(cm, g, 1.)
            else: dict(box=C.leader, stand=C.standing, heckle=C.heckler)[kind](w, cm, g, 1.)
        for p in crowd:
            who = C.people()[p][0]; f, v, key = C.moment(cm, i, p, g, True)
            still = key if key[0] == 'up' else tuple(key[2:])
            if keys.get(who) == still and who in was: got[who] = was[who]
            else: hands(who, f, v)
            keys[who] = still
        for who, h in got.items():
            d = max(np.linalg.norm(x - y) for x, y in zip(h, was[who])) if who in was else 0
            if d > limit: bad.append((round(g, 2), i + 1, who, round(float(d), 2)))
        was = dict(got)
    C.card = card
    return bad
def film(limit=.22, shots=range(14)):
    import multiprocessing as mp
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(4, mp_context=mp.get_context('forkserver')) as ex: return sorted(sum(ex.map(scan, [(i, limit) for i in shots]), []))
if __name__ == '__main__':
    r = film(float(sys.argv[1]) if len(sys.argv) > 1 else .22, [int(s) - 1 for s in sys.argv[2].split(',')] if len(sys.argv) > 2 else range(14))
    for b in r: print('%.2f s, shot %d: %s, %.2f m in one picture' % b)
    print(len(r), 'jumps')
