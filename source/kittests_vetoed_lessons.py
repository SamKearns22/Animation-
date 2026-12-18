"""kittests_vetoed_lessons: the repairs from Vetoed's lessons (Sam's answers, 18 Dec; notes/vetoed-lessons-job.md).
Each test puts the old behaviour back for a moment and passes only if the old one fails and the new one holds.

    python3 source/kittests.py --names NAME
"""
import json
import os
import subprocess
import sys
import tempfile

from kittests import test  # noqa: F401  (the shared helpers stay in kittests.py)

HERE = os.path.dirname(os.path.abspath(__file__))


@test
def film_run_directly_draws_steady():
    """Fix 3 (Sam's Y, 18 Dec): Vetoed's final drew 4 frames (17.08-17.5 s) as a wide room view. Cause, proven: the
    film ran as `python3 source/vetoed.py final`, so it was the module __main__; the axe's code then said `import
    vetoed`, which loaded a SECOND copy of the film, whose top line `B.SS = body.SS = 1` put the drawing size back to
    half in the middle of the first axe frame of each of the four workers (the final draws at 2). Here a made-up film
    does the same: (a) through film_engine.one_copy the import finds the running film and the size holds; the old
    way it drops to 1; (b) a frame whose drawing size changes while it is drawn is drawn again (film_engine._frame)."""
    import film_engine as E
    bad = []
    tmp = tempfile.mkdtemp(prefix='kt-steady-')
    with open(os.path.join(tmp, 'steadyfilm.py'), 'w') as fh:
        fh.write(f'''import sys
sys.path.insert(0, {HERE!r})
import burnham as B
B.SS = 1                      # a film's top-level setting, as Vetoed's
def picture(t):
    import steadyhelper       # kit or practice code that imports the film by name
    return steadyhelper.draw(t)
if __name__ == '__main__':
    import film_engine as E
    if sys.argv[1] == 'new':
        E.one_copy(sys.modules['__main__'])
    B.SS = 2                  # the final: drawn at twice the size
    print('SIZE', picture(17.08))
''')
    with open(os.path.join(tmp, 'steadyhelper.py'), 'w') as fh:
        fh.write('def draw(t):\n    import steadyfilm\n    import burnham\n    return burnham.SS\n')
    got = {}
    for how in ('old', 'new'):
        r = subprocess.run([sys.executable, os.path.join(tmp, 'steadyfilm.py'), how], capture_output=True, text=True,
                           cwd=tmp, timeout=300)
        got[how] = next((ln.split()[1] for ln in r.stdout.splitlines() if ln.startswith('SIZE')), 'crashed: ' + r.stderr[-200:])
    if got['old'] != '1':
        bad.append(f'the old way did not show the fault (size {got["old"]})')
    if got['new'] != '2':
        bad.append(f'one_copy: the size still dropped mid-frame ({got["new"]})')
    # (b) the steady frame: a drawing that changes the size part way (first time only) is drawn again
    import burnham
    keep_job, keep_once, keep_ss = dict(E._JOB), E._frame_once, burnham.SS
    calls = []

    def once(args):
        calls.append(args)
        if len(calls) == 1:
            burnham.SS = 1                        # an import mid-frame putting the size back
        return burnham.SS
    try:
        E._JOB.clear()
        E._JOB.update(fps=12, ss=2, set_ss=lambda s: setattr(burnham, 'SS', s))
        E._frame_once = once
        burnham.SS = 2
        old = once((205, True))                   # the old _frame: drawn once, whatever happened
        calls.clear()
        E._JOB['set_ss'](2)
        new = E._frame((205, True))
    finally:
        E._JOB.clear()
        E._JOB.update(keep_job)
        E._frame_once = keep_once
        burnham.SS = keep_ss
    if old != 1:
        bad.append('the old single draw did not show the fault')
    if new != 2 or len(calls) != 2 or calls[1][1] is not False:
        bad.append(f'steady frame: size {new}, drawn {len(calls)} time(s)')
    return not bad, '; '.join(bad) or (f'run directly: size {got["old"]} the old way, {got["new"]} through one_copy; '
                                       f'a frame whose size changed mid-draw drawn again at {new}')
