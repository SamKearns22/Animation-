# Job cost cutting, F (23 Dec): today's finder on the 37 questions, in parts that run side by side; one row each to OUT.
# Run: python3 notes/learn/kit-finder/bench.py PART PARTS OUT.tsv
import sys, os, io, contextlib, time
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(here, '..', '..', '..', 'source'))
os.environ['KITTESTS_RUNNING'] = '1'                       # a trial is not a real note (page._log)
import page
exec(open(os.path.join(here, 'qs.py')).read())
part, parts, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
with open(out, 'w') as f:
    for i, (q, want) in enumerate(Q1 + Q2 + Q3, 1):
        if i % parts != part: continue
        t = time.time()
        with contextlib.redirect_stdout(io.StringIO()): r = page.find('patriots5', q, 5, 'all')
        fs = [w.split('/')[-1] for s, w, _ in r]
        hit = 1 if fs and want in fs[0].split(':')[0] else 3 if any(want in x.split(':')[0] for x in fs[:3]) else 0
        f.write(f'{i}\t{want}\t{hit}\t{time.time() - t:.1f}\t{" ".join(fs)}\n'); f.flush()
