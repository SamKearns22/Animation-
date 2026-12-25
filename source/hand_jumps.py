"""python3 source/hand_jumps.py FILM [LIMIT] [SHOT,SHOT..]
Any film with a plan (story/FILM-plan.txt): every hand and elbow of everybody who acts, picture by picture (12 a second), as film_plan has them at that moment, a helper a shot: a move of more than LIMIT metres (.22)
between two pictures is a jump, not a movement (Sam, 24 Dec: the Speaker's arms). Shots by name. (A fall or a blow is quick on purpose: look before changing one.)"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np                 # noqa: E402

FPS = 12


def scan(a):
    """(film, shot's name, limit) -> [(second, shot, who, how far)]"""
    import blocks_flat as FL
    import film_plan
    name, shot, limit = a
    F, bad, was = film_plan.Film(name), [], {}
    for t in ((k + .5) / FPS for k in range(int(F.dur * FPS))):
        if F.shot(t)['name'] != shot:
            continue
        now = {}
        for p in F.state(t)['people']:
            if p['f'].get('tipped'):
                continue
            G = FL.track(p['who'], [p['f']], view=p['view'])[0]
            now[p['who']] = p['view'], [G[j + s].copy() for j in ('hand', 'el') for s in 'RL']
        for w, (view, h) in now.items():
            if w in was and was[w][0] == view:                          # (turned to another side: another drawing, not a jump)
                d = max(float(np.linalg.norm(x - y)) for x, y in zip(h, was[w][1]))
                if d > limit:
                    bad.append((round(t, 2), shot, w, round(d, 2)))
        was = now
    return bad


def film(name, limit=.22, shots=None):
    import film_engine
    import film_plan
    shots = shots or [s['name'] for s in film_plan.Film(name).D['shots']]
    with film_engine.Helpers() as ex:
        return sorted(sum(ex.map(scan, [(name, s, limit) for s in dict.fromkeys(shots)]), []))


if __name__ == '__main__':
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    r = film(a[0], float(a[1]) if len(a) > 1 else .22, a[2].split(',') if len(a) > 2 else None)
    for b in r:
        print('%.2f s, shot %s: %s, %.2f m in one picture' % b)
    print(len(r), 'jumps')
