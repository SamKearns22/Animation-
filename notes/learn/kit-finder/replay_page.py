# R16: the 27 building questions (qs.py) through the real finder, page.find. Run: python3 notes/learn/kit-finder/replay_page.py [FILM]
import sys, os, io, contextlib
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(here, '..', '..', '..', 'source'))
import page
exec(open(os.path.join(here, 'qs.py')).read())
film = sys.argv[1] if len(sys.argv) > 1 else 'patriots5'
for name, Q in (('first 20', Q1), ('held-out 7', Q2), ('new 10 (Q3)', Q3)):
    t1 = t3 = 0
    for q, want in Q:
        with contextlib.redirect_stdout(io.StringIO()):
            r = page.find(film, q, 5, 'all')
        fs = [w.split(':')[0] for s, w, _ in r]
        h1 = bool(fs) and want in fs[0]; h3 = any(want in f for f in fs[:3]); t1 += h1; t3 += h3
        if not h3: print('  MISS', want, '|', ', '.join(fs[:3]))
    print(f'{film} {name}: top1 {t1}/{len(Q)}  top3 {t3}/{len(Q)}')
print('files reached', len(page.files(film)), 'of', len([f for f in os.listdir(page.HERE) if f.endswith('.py')]))
