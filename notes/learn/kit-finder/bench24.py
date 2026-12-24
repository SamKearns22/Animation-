"""The code finder on the same questions as 24 Dec 2026 (notes/archive/old-code-search-job.md): python3 notes/learn/kit-finder/bench24.py [-v]
words-24dec.json: plain questions with the files that answer them; names-24dec.json: code names chats really looked for; qs.py: the older 37."""
import json, os, sys, time
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(os.path.join(H, '..', '..', '..'))
sys.path[:0] = [os.path.join(R, 'source'), H]; os.chdir(R)
import page, qs
made = {}
for f, (_, docs) in page.index().items():
    for d in docs:
        made.setdefault(d['name'].split('.')[-1], set()).add(f'{page.label(f)}:{d["line"]}')
W = json.load(open(os.path.join(H, 'words-24dec.json'))); N = [n for n in json.load(open(os.path.join(H, 'names-24dec.json'))) if n in made]


def run(tag, Q, ok):
    t = time.time(); a = b = c = 0
    for q, ans in Q:
        h = [x[1] for x in page.find('newfilm', q, 5, 'all')]; g = [ok(x, ans) for x in h]
        a += bool(g and g[0]); b += any(g[:3]); c += any(g)
        if '-v' in sys.argv and not (g and g[0]):
            print('-' if any(g) else 'X', q[:70], '|', ' '.join(h))
    print(f'{tag}: {len(Q)} questions, right first {a}, in three {b}, in five {c}, {(time.time() - t) / len(Q):.2f} s each')


run('plain words', W, lambda x, a: x.split(':')[0] in a)
run('code names', [(n, made[n]) for n in N], lambda x, a: x in a)
run('the older 37', qs.Q1 + qs.Q2 + qs.Q3, lambda x, a: x.split(':')[0].startswith(a))
