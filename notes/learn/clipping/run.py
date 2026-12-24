"""What the checks say of each staged second. python3 notes/learn/clipping/run.py [names]   (about 40 s; pictures in /tmp/clipping)"""
import os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H, os.path.join(H, '..', '..', '..', 'source')]
import clip_probe as F, cover, world


def one(n):
    i = F.NAMES.index(n)
    ts = [i + v / 12 for v in ((4, 5, 6, 7) if n == 'swap' else (3, 6))]
    c, blind = cover.cover_faults(F, ts, pool=False)
    w, wb, ran = world.stamp_lines(F, ts)
    got = {'cover': c, 'THROUGH': [x for x in w if ' THROUGH' in x], 'OWN': [x for x in w if ' OWN' in x], 'blind': blind + wb, 'other': [x for x in w if ' THROUGH' not in x and ' OWN' not in x]}
    want = F.WANT[n]
    ok = bool(got[want]) if want else not any(got.values())
    return n, ok, want, {k: v for k, v in got.items() if v}


if __name__ == '__main__':
    from multiprocessing import Pool
    os.makedirs('/tmp/clipping', exist_ok=True)
    N = sys.argv[1:] or F.NAMES
    with Pool(4) as p:
        for n, ok, want, got in p.imap(one, N):
            print('RIGHT' if ok else 'WRONG', n, '(wants', want, ')', {k: [q[:170] for q in v[:3]] + [len(v)] for k, v in got.items()})
