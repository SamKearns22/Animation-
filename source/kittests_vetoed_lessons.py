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


@test
def pop_finder_on_every_finished_video():
    """Fix 1 (Sam's Y, 18 Dec): the bottle vanished from the posted Vetoed at 29.21 s and no tool watched the finished
    video. finish.py now runs the pop finder (popcheck.stamp) over the clean render of every video it makes, records
    it beside the video with a sheet, and prints its "Checks:" line; the send gate carries it (advice only, rule 93).
    A made-up film whose white box vanishes at 1.5 s (1.36 s delivered at 1.1x): the old finish (no finder) lists
    nothing; the new one names the vanishing box, and a smoothly moving box is not called a pop. Also the real case:
    on the posted Vetoed between 28.0 and 29.8 s the only pop is the bottle at 29.21 s."""
    import tempfile
    import popcheck
    from kittests import _finish_fake
    bad = []
    box = "drawbox=x=200:y=400:w=60:h=120:color=white:t=fill:enable='lt(t,1.5)',drawbox=x='40+40*t':y=700:w=50:h=50:color=yellow:t=fill"
    got = {}
    for how in ('old', 'new'):
        tmp = tempfile.mkdtemp(prefix=f'kt-pops-{how}-')
        keep = popcheck.stamp
        if how == 'old':
            popcheck.stamp = lambda clean, dst, speed=1.0: 'Checks: (the old finish ran no pop finder)'
        try:
            out, why = _finish_fake(tmp, vf=box)
        finally:
            popcheck.stamp = keep
        if not out:
            return False, f'{how} finish refused: {why}'
        got[how] = (popcheck.checks_line(out), popcheck.send_faults(out),
                    os.path.exists(out + popcheck.SIDE) and json.load(open(out + popcheck.SIDE))['pops'])
    line, concern, pops = got['new']
    if not pops or not any(abs(t - 1.5 / 1.1) < 0.15 and 'middle' in w for t, w, _ in pops):
        bad.append(f'the vanishing box not found: {pops}')
    if pops and any(w.startswith('bottom') for _, w, _ in pops):
        bad.append(f'the moving box called a pop: {pops}')
    if not concern or 'one frame' not in concern[0]:
        bad.append(f'the send gate did not carry it: {concern}')
    if got['old'][2] or 'DID NOT RUN' not in got['old'][0]:
        bad.append('the old finish did not show the gap')
    real, _ = popcheck.video(os.path.join(HERE, '..', 'animations', 'vetoed-vertical.mp4'), 28.0, 29.8)
    if [round(t, 1) for t, _, _ in real] != [29.2]:
        bad.append(f'posted Vetoed 28.0-29.8 s: {real} (wanted the bottle at 29.21 s alone)')
    return not bad, '; '.join(bad) or f'{line[:150]}; old: {got["old"][0][:60]}; Vetoed: {real}'
